---
title: Sweep
description: Move a shape along a path to make a pipe, a rail or a handle.
icon: 🪈
pro: true
featurebase_id: "6418111"
---

# Sweep

> [!IMPORTANT]
> **Pro:** Sweep is part of Part3D Pro.

Sweep moves a closed shape (the profile) along a line or curve (the path), and the space it passes through becomes a solid. It adds a Sweep Feature to the History. A circle swept along a bent line makes a pipe.

![A pipe made by sweeping a circle along a bent path](images/sweep-05-result.png)

## When to use it

Use Sweep for anything that follows a route: pipes, cables, handles, rails and frames. The shape stays the same along the way. To change the shape between two ends, use [Loft](../loft/index.md). To spin a shape around a straight axis, use [Revolution](../revolution/index.md).

You need two sketches. One holds the profile: a closed shape. The other holds the path: lines and arcs that touch end to end. Put the profile on a plane that crosses the start of the path, for example a path along the X axis and a circle on the plane the path is perpendicular to.

## Create a Sweep

1. In the sidebar, tap **Sweep**. If you don't see it, tap the pencil icon at the top of the sidebar to show the Features tab. Without Pro, the row has a star and a tap asks you to go Pro.

   ![The Sweep Tool in the sidebar](images/sweep-01-open-tool.png)

2. The **Sweep** panel opens and asks you to **Select Profiles**. With the Pencil, tap inside the shape to sweep. The field changes to **1 Profile**, and the panel moves on to the path.

   ![The profile to tap](images/sweep-02-select-profile.png)

3. The panel now asks you to **Select Path**. Tap each curve of the path, in any order. The field counts them, for example **2 Curves**. Tap a curve again to leave it out.

   ![One of the path's curves to tap](images/sweep-03-select-path.png)

4. A preview of the solid appears as soon as there is a profile and a path. Leave **Result** on **Join**, check the preview, then tap **Apply**.

   ![The preview of the pipe](images/sweep-04-preview.png)

The solid is created, and the Sweep is added to the History.

![A pipe made by sweeping a circle along a bent path](images/sweep-05-result.png)

## Options

- **Profiles** are the shapes to sweep. They can be closed shapes of sketches or flat faces of solids, and you can pick more than one. Tap the field's **×** to clear them.
- **Path** is the route they follow. It must be curves of one sketch that form one connected chain. Tap the field's **×** to clear it.
- **Result** says what happens where the new solid meets existing solids:
  - **Join** (the default) joins it to any solid it touches,
  - **New Solid** keeps it a separate solid,
  - **Cut** removes it from the solids it passes through, to carve a channel. It shows only when the Document already has a solid.

To change a Sweep later, open it from the [History](../../02-concepts/features-and-history/index.md).

## Common problems

- **"The path must be one connected chain":** the curves you picked have a gap, a branch or an overlap. The panel draws the curves at fault in red. Fix the sketch so the curves meet end to end, or pick only the ones that do.
- **"The path bends too tightly for this profile":** the profile is wider than the bend allows, so the solid folds through itself. The panel shows how far the profile reaches. Make the profile smaller, or make the bend wider.
- **"The profile lies along the path. Sketch it on a plane that crosses the path":** the profile's plane must cut across the path, not run along it.
- **Apply stays greyed out:** pick at least one profile and a path that is one connected chain.
- **Tapping the profile picks nothing:** the shape isn't closed. Edit its sketch and close every gap.
- **The Sweep fails after you change an earlier Feature:** the profile or path may have changed. Edit the Sweep from the History and pick them again. The panel warns when a profile or a path curve can't be found.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
