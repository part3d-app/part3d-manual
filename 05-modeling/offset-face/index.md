---
title: Offset Face
description: Draw a smaller copy of a flat face inside it, to push, cut or mark out later.
icon: ⬛
pro: true
featurebase_id: "2730527"
---

# Offset Face

> [!IMPORTANT]
> **Pro:** Offset Face is part of Part3D Pro.

Offset Face draws an outline inside a flat face of a solid, a set distance in from its edges, and adds an Offset Face Feature to the History. The face is split into two: a border, and a smaller inner face. The solid keeps exactly the same shape.

## Offset Face or Push Face?

The two Tools sound alike but do different jobs:

- **Offset Face splits a face.** Nothing moves. It only makes a new, smaller face inside the old one.
- **[Push Face](../push-face/index.md) moves a face** along its normal, so the solid gets taller or shallower.

Offset Face is the first half of a common job: make a smaller face, then Push Face it. Pushed out, the inner face becomes a raised pad. Pushed in, it becomes a pocket with a wall around it.

## When to use it

Use Offset Face to make a pocket or a boss with an even wall around it, such as the tray of a box lid or a recess for a label, without drawing a Sketch. It works on flat faces only.

## Offset a face

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Offset Face**.

   ![The Offset Face Tool in the sidebar](images/offset-face-01-open-tool.png)

2. The **Offset Face** panel opens and asks you to **Select A Face**. With the Pencil, tap the flat face to work on. The field changes to **1 Face**. Only one face is used: tapping another replaces the first.

   ![The face to tap](images/offset-face-02-select-face.png)

3. Tap the **Offset** value, enter `4`, and tap **Set 4 mm**. Offset starts at 1 mm.

   ![Setting the Offset on the numpad](images/offset-face-03-set-offset.png)

4. A preview shows the new outline, 4 mm in from the edges. You can also drag the arrow on the face. Check it, then tap **Apply**.

   ![The preview, ready to apply](images/offset-face-04-preview.png)

The face is split, and the Offset Face is added to the History.

![The top face with its inner face](images/offset-face-05-result.png)

## Make a pocket

To sink the inner face, open [Push Face](../push-face/index.md) next, tap the inner face, and enter a negative **Distance**, for example `-3`. The old border stays as a wall around it.

![Pushing the inner face in by 3 mm](images/offset-face-06-push-preview.png)

![The finished pocket](images/offset-face-07-pocket.png)

## Options

- **Face** is the face to work on. Tap the field's **×** to pick another. Changing the face puts **Offset** back to 1 mm.
- **Offset** is how far in from the face's edges the new outline sits, in the Document's units. It starts at 1 mm and can't be below 0.

To change an Offset Face later, open it from the [History](../../02-concepts/features-and-history/index.md). **Offset** can come from a [Parameter](../../02-concepts/parameters/index.md).

## Common problems

- **"Selected face is not flat. Only planar faces are supported.":** Offset Face works on flat faces only. Pick a flat one.
- **"One or more parameters are invalid":** **Offset** is 0. Enter a value above 0.
- **"This couldn't be completed due to geometry constraints":** the outline can't be built. Try a smaller **Offset**.
- **Nothing seems to change after Apply:** that is how it works. The solid keeps its shape. Use [Push Face](../push-face/index.md) on the inner face to change it.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Offset**, click the value and type the number; there is no numpad.
