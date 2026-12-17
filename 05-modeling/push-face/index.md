---
title: Push Face
description: Push a flat face of a solid out to add material, or in to remove it.
icon: ⬆️
pro: true
featurebase_id: "8789541"
---

# Push Face

> [!IMPORTANT]
> **Pro:** Push Face is part of Part3D Pro.

Push Face moves one or more faces of a solid straight along their normal, which is the direction pointing out of the solid, and adds a Push Face Feature to the History. A positive **Distance** pushes the face out and adds material. A negative one pushes it in and cuts material away. The solid's other faces stretch or shrink to follow.

## Push Face or Offset Face?

The two Tools sound alike but do different jobs:

- **Push Face moves a face.** The solid gets taller, longer, or shallower. Its volume changes.
- **[Offset Face](../offset-face/index.md) draws an outline inside a face.** The face is split into a border and a smaller inner face, and the solid's shape does not change at all.

They work well together. Use Offset Face to make a smaller face inside a bigger one, then Push Face that inner face out for a raised pad, or in for a pocket.

## When to use it

Use Push Face to make a solid taller or shorter after the fact, to raise a pad, or to sink a pocket without drawing a Sketch. For shapes you draw yourself, [Extrude](../extrude/index.md) is the better Tool.

## Push a face

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Push Face**.

   ![The Push Face Tool in the sidebar](images/push-face-01-open-tool.png)

2. The **Push Face** panel opens and asks you to **Select Faces**. With the Pencil, tap the face to push. The field changes to **1 Face**. You can tap more faces of the same solid, and each is pushed by the same distance.

   ![The face to tap](images/push-face-02-select-face.png)

3. Tap the **Distance** value, enter `5`, and tap **Set 5 mm**. Distance starts at 1 mm.

   ![Setting the Distance on the numpad](images/push-face-03-set-distance.png)

4. A preview shows where the face goes. You can also drag the arrow on the face. Check it, then tap **Apply**.

   ![The preview, ready to apply](images/push-face-04-preview.png)

The face is pushed out, and the Push Face is added to the History.

![The block, 5 mm taller](images/push-face-05-result.png)

## Options

- **Faces** are the faces to push. They must all be on one solid: tapping a face of another solid starts the selection again on that one. Tap the field's **×** to clear them.
- **Distance** is how far the faces move, in the Document's units. Positive pushes out, negative pushes in. It can't be 0.

To change a Push Face later, open it from the [History](../../02-concepts/features-and-history/index.md). **Distance** can come from a [Parameter](../../02-concepts/parameters/index.md).

## Common problems

- **Apply stays greyed out:** pick at least one face.
- **"This couldn't be completed due to geometry constraints":** the push can't be built. One case is the round wall of a hole, which Push Face doesn't support yet. Try a smaller **Distance**, or a different face.
- **"One or more parameters are invalid":** **Distance** is 0. Enter a value other than 0.
- **A face is pushed the wrong way:** change the sign of **Distance**.
- **You want a smaller face to push, not the whole face:** use [Offset Face](../offset-face/index.md) first.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Distance**, click the value and type the number; there is no numpad.
