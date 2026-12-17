---
title: Shell
description: Hollow out a solid, leaving walls of an even thickness.
icon: 📦
pro: true
featurebase_id: "2906901"
---

# Shell

> [!IMPORTANT]
> **Pro:** Shell is part of Part3D Pro.

Shell hollows out a solid and adds a Shell Feature to the History. You pick the faces to leave open, and the rest of the solid becomes a wall of an even thickness.

![A block shelled open at the top](images/shell-05-result.png)

## When to use it

Use Shell to turn a solid block into a box, a cup or a case without drawing the inside. It also saves material when you print the part. Pick one face to make a box that is open on that side, or several faces to open it on several sides.

Add the shell after the shape is ready, so the inside follows the outside.

## Create a Shell

1. In the sidebar, tap **Shell**. If you don't see it, tap the pencil icon at the top of the sidebar to show the Features tab. Without Pro, the row has a star and a tap asks you to go Pro.

   ![The Shell Tool in the sidebar](images/shell-01-open-tool.png)

2. The **Shell** panel opens and asks you to **Select Faces**. With the Pencil, tap each face you want to open. The field counts them, for example **1 Face**. Tap a face again to leave it out.

   ![The top face, tapped to open it](images/shell-02-select-face.png)

3. Tap the **Thickness** value to open the numpad and enter the wall thickness. A negative number grows the wall inward, so the outside of the part keeps its size. A positive number grows it outward. It starts at -0.2 mm, and the minus sign stays when you type over it: enter `2` and tap **Set -2 mm** for a 2 mm wall inside the part. To make it positive, tap the minus key before the digit.

   ![Setting the Thickness on the numpad](images/shell-03-set-thickness.png)

4. Tap **More** to show **Join**, which sets how the walls meet at the corners. The default, **Intersection**, suits most parts. Check the preview, then tap **Apply**.

   ![More open, showing Join](images/shell-04-join.png)

The solid is hollowed, and the Shell is added to the History.

![A block shelled open at the top](images/shell-05-result.png)

## Options

- **Faces** are the faces to leave open. They must all be on one solid: tapping a face of another solid starts the selection again on that one. Tap the field's **×** to clear them.
- **Thickness** is the wall thickness, in the Document's units. A negative value grows the walls inward and a positive value outward. A value closer to zero than 0.01 mm isn't accepted. Besides the numpad, you can nudge it with the arrows next to the value, or drag the arrow on the model.
- **Join** (under **More**) is how the walls meet where two faces make a corner: **Intersection** (the default), **Arc** or **Tangent**. If the default gives a result you don't like, try another one.

To change a Shell later, open it from the [History](../../02-concepts/features-and-history/index.md). To drive its thickness from a value you can reuse, see [Parameters](../../02-concepts/parameters/index.md).

> [!TIP]
> With a keyboard, press **H** to open Shell when no sketch is being edited.

## Common problems

- **"This couldn't be completed due to geometry constraints":** the walls don't fit, usually because the **Thickness** is larger than a thin part of the solid. Try a smaller **Thickness**, try another **Join**, or open another face.
- **Apply stays greyed out:** pick at least one face to open, and give **Thickness** a value farther from zero than 0.01 mm.
- **The part got bigger:** **Thickness** is positive, which grows the walls outward. Enter a negative number to grow them inward.
- **The Shell fails after you change an earlier Feature:** the faces it opened may be gone. Edit the Shell from the History and pick the faces again. The panel warns when faces can't be found.
- **Shell is greyed out in the sidebar:** the Document needs a solid.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Thickness**, click the value and type the number, such as `-2`; there is no numpad.
