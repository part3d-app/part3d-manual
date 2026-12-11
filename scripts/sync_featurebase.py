#!/usr/bin/env python3
"""Sync the manual into Featurebase's Help Center, one way: the repo overwrites Featurebase.

Each page's `featurebase_id` frontmatter maps it to its article; each folder's `_collection.md`
maps it to its collection. A page without an id gets a new article in its folder's collection,
and its id is written back into the page (the workflow commits it). Article order and
visibility are managed in Featurebase and left alone.

    FEATUREBASE_API_KEY=... scripts/sync_featurebase.py --changed-since <sha>
    FEATUREBASE_API_KEY=... scripts/sync_featurebase.py --all
    scripts/sync_featurebase.py --all --dry-run            # no key needed; prints what it would do
    scripts/sync_featurebase.py --html 02-concepts/parameters/index.md   # one page's HTML

Standard library only.
"""

import argparse
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Images by the pushed commit, not `main`: GitHub caches a `main` URL for 5 minutes, so a screenshot
# replaced under the same name would reach Featurebase as the old one. Off CI, `main`.
RAW = f"https://raw.githubusercontent.com/part3d-app/part3d-manual/{os.environ.get('GITHUB_SHA') or 'main'}/"
ARTICLE_URL = "https://part3d.featurebase.app/en/help/articles/"
API = "https://do.featurebase.app/v2/help_center"
COLLECTION_FILE = "_collection.md"


# MARK: - Pages


class Page:
    def __init__(self, path, collection):
        self.path = path
        self.rel = os.path.relpath(path, ROOT)
        self.folder = os.path.dirname(path)
        self.collection = collection
        self.meta, self.body = read_frontmatter(path)

    @property
    def id(self):
        return self.meta.get("featurebase_id", "")

    def set_id(self, article_id):
        """Writes the article's id into the page's frontmatter."""
        self.meta["featurebase_id"] = article_id
        text = open(self.path, encoding="utf-8").read()
        line = f'featurebase_id: "{article_id}"'
        if re.search(r"^featurebase_id:.*$", text, re.M):
            text = re.sub(r"^featurebase_id:.*$", line, text, count=1, flags=re.M)
        else:
            end = text.index("\n---", 3)
            text = text[:end] + "\n" + line + text[end:]
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(text)


def read_frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        sys.exit(f"{os.path.relpath(path, ROOT)}: no frontmatter")
    meta = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip('"')
    return meta, text[m.end():]


def load():
    """The collections (folder → id) and the pages, in folder order."""
    collections, pages = {}, []
    for top in sorted(os.listdir(ROOT)):
        folder = os.path.join(ROOT, top)
        collection_file = os.path.join(folder, COLLECTION_FILE)
        if not os.path.isfile(collection_file):
            continue
        meta, _ = read_frontmatter(collection_file)
        if not meta.get("featurebase_id"):
            sys.exit(f"{top}/{COLLECTION_FILE}: no featurebase_id. Create the collection in Featurebase and add its id.")
        collections[folder] = meta["featurebase_id"]
        for sub in sorted(os.listdir(folder)):
            page = os.path.join(folder, sub, "index.md")
            if os.path.isfile(page):
                pages.append(Page(page, meta["featurebase_id"]))
    return collections, pages


# MARK: - Markdown to Featurebase HTML


def slug(title):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", title.lower())).strip("-")


class Converter:
    """The manual's markdown (what scripts/check-manual.mjs in the app repo allows) to HTML.

    Links to other pages become their article's URL, images their public URL in this repo,
    which Featurebase copies. The page's `# Title` is dropped: Featurebase shows the title.
    """

    LINK = re.compile(r'(!?)\[([^\]]*)\]\((?:<([^>]+)>|([^)\s]+))(?:\s+"[^"]*")?\)|`([^`]+)`')

    def __init__(self, pages_by_path):
        self.pages = pages_by_path

    def convert(self, page):
        self.page = page
        return self.blocks(page.body.splitlines())

    def url(self, target):
        path, _, fragment = target.partition("#")
        if not path:
            return "#" + fragment
        absolute = os.path.normpath(os.path.join(self.page.folder, path))
        linked = self.pages.get(absolute)
        if linked is None:
            sys.exit(f"{self.page.rel}: link to {target}, which is no page")
        url = ARTICLE_URL + f"{linked.id}-{slug(linked.meta['title'])}"
        return url + ("#" + fragment if fragment else "")

    def inline(self, s):
        out, pos = [], 0
        for m in self.LINK.finditer(s):
            out.append(emphasis(html.escape(s[pos:m.start()], quote=False)))
            bang, text, angled, plain, code = m.groups()
            if code is not None:
                out.append(f"<code>{html.escape(code, quote=False)}</code>")
            elif bang:
                image = os.path.normpath(os.path.join(self.page.folder, angled or plain))
                src = RAW + os.path.relpath(image, ROOT).replace(os.sep, "/")
                out.append(f'<img src="{html.escape(src)}" alt="{html.escape(text)}">')
            else:
                target = angled or plain
                href = target if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) else self.url(target)
                out.append(f'<a href="{html.escape(href)}">{emphasis(html.escape(text, quote=False))}</a>')
            pos = m.end()
        out.append(emphasis(html.escape(s[pos:], quote=False)))
        return "".join(out)

    def paragraph(self, lines):
        text = " ".join(line.strip() for line in lines)
        if re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", text):
            return self.inline(text)
        return f"<p>{self.inline(text)}</p>"

    def blocks(self, lines):
        out, i = [], 0
        while i < len(lines):
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            fence = re.match(r"\s{0,3}(`{3,}|~{3,})", line)
            if fence:
                code, i = [], i + 1
                while i < len(lines) and not lines[i].strip().startswith(fence.group(1)):
                    code.append(lines[i])
                    i += 1
                i += 1
                out.append(f"<pre><code>{html.escape(chr(10).join(code), quote=False)}</code></pre>")
                continue
            if line.startswith("# "):
                i += 1
                continue
            m = re.match(r"(#{2,6}) (.*)", line)
            if m:
                level = len(m.group(1))
                out.append(f"<h{level}>{self.inline(m.group(2))}</h{level}>")
                i += 1
                continue
            if line.startswith(">"):
                quoted = []
                while i < len(lines) and lines[i].startswith(">"):
                    quoted.append(re.sub(r"^> ?", "", lines[i]))
                    i += 1
                # A callout's marker ([!NOTE], [!TIP]…) has no Featurebase equivalent: a quote it is.
                quoted = [q for q in quoted if not re.match(r"\s*\[![A-Za-z]+\]\s*$", q)]
                out.append(f"<blockquote>{self.blocks(quoted)}</blockquote>")
                continue
            if line.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append([cell.strip() for cell in lines[i].strip().strip("|").split("|")])
                    i += 1
                head = rows[0]
                body = [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
                table = "<table><thead><tr>" + "".join(f"<th>{self.inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                table += "".join("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in r) + "</tr>" for r in body)
                out.append(table + "</tbody></table>")
                continue
            if re.match(r"(\d+\.|[-*]) ", line):
                html_list, i = self.list(lines, i)
                out.append(html_list)
                continue
            chunk = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#{1,6} |>|\||(\d+\.|[-*]) |\s{0,3}(`{3,}|~{3,}))", lines[i]):
                chunk.append(lines[i])
                i += 1
            out.append(self.paragraph(chunk))
        return "".join(out)

    def list(self, lines, i):
        ordered = re.match(r"\d+\.", lines[i]) is not None
        items, width = [], 0
        while i < len(lines):
            line = lines[i]
            m = re.match(r"(\d+\.|[-*]) (.*)", line)
            if m and (m.group(1)[-1] == ".") == ordered:
                items.append([m.group(2)])
                width = len(m.group(1)) + 1
                i += 1
            elif line.startswith("  ") or (not line.strip() and i + 1 < len(lines) and (lines[i + 1].startswith("  ") or re.match(r"(\d+\.|[-*]) ", lines[i + 1]))):
                indent = min(width, len(line) - len(line.lstrip(" ")))
                items[-1].append(line[indent:] if line.strip() else "")
                i += 1
            else:
                break
        tag = "ol" if ordered else "ul"
        rendered = []
        for item in items:
            inner = self.blocks(item)
            if inner.startswith("<p>") and inner.endswith("</p>") and inner.count("<p>") == 1:
                inner = inner[3:-4]
            rendered.append(f"<li>{inner}</li>")
        return f"<{tag}>{''.join(rendered)}</{tag}>", i


def emphasis(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)


# MARK: - Featurebase


def request(method, path, payload=None):
    key = os.environ.get("FEATUREBASE_API_KEY")
    if not key:
        sys.exit("FEATUREBASE_API_KEY is not set")
    data = json.dumps(payload).encode() if payload is not None else None
    for attempt in range(4):
        req = urllib.request.Request(API + path, data=data, method=method, headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        })
        try:
            with urllib.request.urlopen(req, timeout=120) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(2 ** attempt * 5)
                continue
            sys.exit(f"{method} {path}: HTTP {error.code}: {error.read().decode(errors='replace')[:500]}")
    return None


def changed_pages(pages, since):
    """The pages whose folder (text or images) changed since `since`; all of them if it's unknown."""
    if not since or set(since) == {"0"}:
        return list(pages)
    if subprocess.run(["git", "cat-file", "-e", f"{since}^{{commit}}"], cwd=ROOT, capture_output=True).returncode != 0:
        print(f"{since} is not in the history: syncing every page")
        return list(pages)
    names = subprocess.run(["git", "diff", "--name-only", since, "HEAD"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.split()
    changed = {os.path.join(ROOT, name) for name in names}
    return [p for p in pages if any(c == p.path or c.startswith(p.folder + os.sep) for c in changed)]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    which = parser.add_mutually_exclusive_group(required=True)
    which.add_argument("--all", action="store_true", help="sync every page")
    which.add_argument("--changed-since", metavar="SHA", help="sync the pages changed since this commit, and new pages")
    which.add_argument("--html", metavar="PAGE", help="print one page's HTML and stop")
    parser.add_argument("--dry-run", action="store_true", help="print what would be synced; call nothing")
    args = parser.parse_args()

    _, pages = load()
    converter = Converter({p.path: p for p in pages})

    if args.html:
        page = next((p for p in pages if p.path == os.path.abspath(args.html) or p.rel == args.html), None)
        if page is None:
            sys.exit(f"no page {args.html}")
        print(converter.convert(page))
        return

    targets = pages if args.all else changed_pages(pages, args.changed_since)
    new = [p for p in pages if not p.id]
    targets += [p for p in new if p not in targets]

    # New articles first, as drafts, so every page's links can name them.
    for page in new:
        if args.dry_run:
            print(f"create  {page.rel}")
            page.meta["featurebase_id"] = "NEW"
            continue
        created = request("POST", "/articles", {"title": page.meta["title"], "parentId": page.collection, "state": "draft"})
        page.set_id(created["id"])
        print(f"created {page.rel} → {created['id']}")

    for page in targets:
        body = converter.convert(page)
        if args.dry_run:
            print(f"update  {page.rel} ({page.id}, {len(body)} characters)")
            continue
        request("PATCH", f"/articles/{page.id}", {
            "title": page.meta["title"],
            "description": page.meta["description"],
            "icon": {"type": "emoji", "value": page.meta["icon"]},
            "parentId": page.collection,
            "body": body,
            "state": "live",
        })
        print(f"synced  {page.rel} ({page.id})")

    if not targets:
        print("No page changed.")


if __name__ == "__main__":
    main()
