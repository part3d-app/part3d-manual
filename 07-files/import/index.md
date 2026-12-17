---
title: Import
description: Bring in STEP and STL files, and see what each kind of file becomes.
icon: 📥
pro: true
featurebase_id: "3592017"
---

# Import

Import File brings a part made in another program into your Document. A **STEP** file becomes solids you can model on. An **STL** file becomes a see-through reference mesh to model against.

> [!IMPORTANT]
> **Pro:** Import File is part of Part3D Pro. Without Pro, tapping it opens the Pro plans, and its icon has a star.

## When to use it

Use Import File to add a purchased part, a part from a colleague's CAD program, or a scan, so you can measure it, cut into it, or design something that fits it. To bring in a flat drawing or a picture instead, use the sketch imports (see below).

## What each file becomes

| File | What you get | Pro |
|---|---|---|
| STEP (`.step`, `.stp`) | Solids, added as one **External Shape** step in the [History](../../02-concepts/features-and-history/index.md) | Yes |
| STL (`.stl`) | A [reference mesh](../../05-modeling/reference-meshes/index.md): drawn see-through, snapped to, never a solid | Yes |
| SVG | Sketch geometry, or a drawing to trace, inside a Sketch: [Import SVG as geometry](../../04-sketching/import-svg-as-geometry/index.md), [Import SVG](../../04-sketching/import-svg/index.md) | See those pages |
| PNG, JPG, WebP | A picture to trace, inside a Sketch: [Import Image](../../04-sketching/import-image/index.md) | See that page |
| `.part3d` | A Part3D Document: open it from the [Gallery](../gallery/index.md), not with Import File | No |

Import File accepts STEP and STL only. Other formats, such as OBJ or 3MF, can't be imported.

## Import a file

1. In the toolbar, tap **Import File**, the arrow going into a tray.

   ![The Import File button in the toolbar](images/import-01-import-file.png)

2. Choose the file. On iPad this is the Files app; on Mac, a file window.

3. Wait while Part3D reads it. A box shows the progress (**Reading STEP file...**, **Importing geometry...**, **Processing shapes...**). Tap **Cancel** to stop, and the Document stays as it was.

The solids appear in the Document. The Solids tab lists them under the names the file gave them. Solids with no name are called **Imported Shape**, with a number when there are several.

![Three imported solids in the Solids tab](images/import-02-solids.png)

## What a STEP file keeps

- **Every body** in the file comes in, as one step: undo removes them all together.
- **Names and colors**, including colors on single faces, are kept.
- **Assemblies** become Groups. A file with more than one body gets a Group named after the file, with a Group inside it for each sub-assembly. A file with one body makes no Group.

The imported solids are exact, like solids you built, so Fillet, Hole, Boolean and the other Tools work on them. The **External Shape** step itself can't be edited: choosing Edit on it shows **You cannot edit imported shapes.** Delete the solid, or undo, to remove it.

## What an STL file keeps

An STL is only a mesh of triangles, with no true curves or faces, so it can't be a solid. It is added as a reference mesh, listed under **Reference Meshes** in the Solids tab. See [Reference Meshes](../../05-modeling/reference-meshes/index.md) for what you can do with it.

## Limits and messages

- A STEP file over **50 MB** is refused: **The file is too large. The maximum size is 50 MB.**
- An STL file over **250 MB** is refused.
- An STL with more than **1,000,000** triangles is refused: **The STL file has too many triangles. The maximum is 1,000,000: simplify the mesh and import it again.**
- A file with nothing to import is refused: **The file has no valid geometry to import.**
- Any other failure shows **Failed to import file.**

Cancelling the file picker or the import shows no message.

## Common problems

- **Tapping Import File opens the Pro plans:** you don't have Pro yet.
- **The file isn't offered in the picker:** only `.step`, `.stp` and `.stl` files are. Convert other formats in your CAD program first.
- **The part imported as a see-through mesh, not a solid:** it was an STL. Export a STEP from your CAD program to get solids.
- **The file has no valid geometry:** the file holds no solid Part3D can read. Check it opens in another CAD program, or export it again.
- **A big assembly is too large:** export only the parts you need, or simplify the mesh.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
