---
title: Clone
description: Make a copy of a solid, set beside it or turned, that can follow the original.
icon: 📑
pro: false
featurebase_id: "4957848"
---

# Clone

Clone makes a copy of one or more solids, placed where you choose, and adds a Clone Feature to the History. The original stays where it is.

## When to use it

Use Clone when you need a second part like the first: a matching bracket, a spare to try a change on, or a copy turned to another side. By default the copy is **Linked** to the original, so changing the original changes the copy too. To move a solid without copying it, use [Transform](../transform/index.md). For many equal copies at an even spacing, use [Linear Array](../linear-array/index.md) or [Circular Array](../circular-array/index.md). For a mirror image, use [Mirror](../mirror/index.md).

## Clone a solid

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Clone**.

   ![The Clone Tool in the sidebar](images/clone-01-open-tool.png)

2. The **Clone** panel opens and asks you to **Select A Solid**. With the Pencil, tap the solid to copy. The field shows its name, for example **Solid 1**. Tap more solids to copy them together.

   ![The solid to tap](images/clone-02-select-solid.png)

3. The copy appears in a preview, already beside the original. Its **Offset** starts at the solid's width plus 10 mm along X, so the two don't overlap. Change **Offset** to put the copy elsewhere, or drag the gizmo's arrows. To turn the copy, use **Rotate (°)** or the gizmo's rings.

   ![The preview of the copy, with the gizmo](images/clone-03-preview.png)

4. Tap **More** to choose how the copy relates to the original (see **Link** below), then tap **Apply**.

   ![The Link choice under More](images/clone-04-options.png)

The copy is added as a new solid, and the Clone is added to the History.

![The original and its copy side by side](images/clone-05-result.png)

## Options

- **Offset** is how far the copy sits from the original along the world X, Y and Z axes, in the Document's units.
- **Rotate (°)** is how far the copy turns, in degrees, about X, then Y, then Z. The copy turns about the centre of the solids' box, then moves by **Offset**.
- **Link**, under **More**, is **Linked** or **Detached**. **Linked** is the default: the copy is rebuilt from the original, so editing the original changes the copy. **Detached** keeps the shape the original had when you tapped **Apply**, and later changes to the original leave it alone. **Link** shows only when you copy solids.

To change a Clone later, open it from the [History](../../02-concepts/features-and-history/index.md).

> [!TIP]
> With a keyboard, press **D** to open Clone when no sketch is being edited.

## Common problems

- **Apply stays greyed out:** pick at least one solid.
- **The copy overlaps the original:** change **Offset** so the copy sits clear of it.
- **I changed the original and the copy didn't follow:** the Clone is **Detached**. Open it from the History and set **Link** to **Linked**.
- **"1 of this Feature's solids can't be found anymore. Pick them again.":** an earlier Feature changed and a solid this Clone copies is gone. Pick the solid again in the panel.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set a value, click it and type the number; there is no numpad.
