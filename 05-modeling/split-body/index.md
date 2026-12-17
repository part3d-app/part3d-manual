---
title: Split Body
description: Cut a solid into separate pieces at a plane or a face.
icon: 🔪
pro: false
featurebase_id: "2722319"
---

# Split Body

Split Body cuts one or more solids at a plane or a face, and adds a Split Feature to the History. Every piece on both sides is kept, and each becomes a solid of its own.

![A block split into a top piece and a bottom piece](images/split-body-05-result.png)

## When to use it

Use Split Body to cut a part in two so it prints flat, to make a lid and a base from one shape, or to separate the piece you want to keep from the rest. After the split you can move, hide, color or delete each piece. For a cut that removes material, use [Extrude](../extrude/index.md) with **Result** set to **Cut** or [Boolean](../boolean/index.md) instead.

You need a solid and something to cut at: an Origin Plane, a [Construction Plane](../../02-concepts/planes/index.md), or a face of a solid.

## Create a Split Body

1. In the sidebar, tap the wrench icon to show the **Tools** tab, then tap **Split Body**. It is greyed out until the Document has a solid.

   ![The Split Body Tool in the sidebar](images/split-body-01-open-tool.png)

2. The **Split Body** panel opens and asks you to **Select Solids**. With the Pencil, tap the solid to cut. A tap anywhere on a solid picks all of it. You can pick more than one solid, and they are all cut at the same plane. The field counts them, for example **1 Solid**.

   ![The solid to tap](images/split-body-02-select-solid.png)

3. The panel now asks you to **Select A Plane Or Face**. The Origin Planes appear in the view, and so do your Construction Planes. Tap the plane to cut at. Here it is the green Construction Plane, halfway up the block: tap it where no other plane or solid is in the way.

   ![The Construction Plane to tap](images/split-body-03-select-plane.png)

4. Check the preview: each piece has its own color. Tap **Apply**.

   ![The preview with the two pieces](images/split-body-04-preview.png)

The solid is split, and the Split is added to the History.

![A block split into a top piece and a bottom piece](images/split-body-05-result.png)

## Options

- **Solids** are the solids to cut. Tap the field's **×** to clear them and pick again.
- **Plane or face** is where to cut. A plane cuts all the way through, with no edge. A face can be flat or curved. Tap the field's **×** to pick another.
- **Trim To Face** shows when you cut at a face. Off (the default), the face's surface is extended past its edges, as if it were a plane, so the cut goes all the way through the solid. On, the cut uses only the face itself. For a face that can't be extended, such as a freeform one, it stays on and says "This face can't be extended."

To change a Split later, open it from the [History](../../02-concepts/features-and-history/index.md).

## Common problems

- **"No intersection found. The selected geometry does not intersect with any solid.":** the plane or face doesn't pass through the solid. Pick another plane, or move the Construction Plane into the solid.
- **Apply stays greyed out:** pick at least one solid and a plane or face.
- **Split Body is greyed out in the sidebar:** the Document needs a solid.
- **The cut is only the size of the face:** **Trim To Face** is on. Turn it off to extend the face through the solid.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
