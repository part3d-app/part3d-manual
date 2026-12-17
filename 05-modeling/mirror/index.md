---
title: Mirror
description: Copy a solid as a mirror image across a plane or a face.
icon: 🪞
pro: true
featurebase_id: "3229223"
---

# Mirror

> [!IMPORTANT]
> **Pro:** Mirror is part of Part3D Pro.

Mirror makes a copy of one or more solids as a mirror image across a plane or a flat face, and adds a Mirror Feature to the History. The original stays where it is.

> [!NOTE]
> This page is about mirroring **solids**. To mirror shapes inside a sketch, see [Mirror (Sketch)](../../04-sketching/mirror-sketch/index.md).

## When to use it

Use Mirror for parts that are symmetrical: model one half, then mirror it across the middle. It is also how you make a left and a right version of the same part. For several equal copies in a row or a ring, use [Linear Array](../linear-array/index.md) or [Circular Array](../circular-array/index.md). To move a solid without copying it, use [Transform](../transform/index.md).

## Mirror a solid

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Mirror**.

   ![The Mirror Tool in the sidebar](images/mirror-01-open-tool.png)

2. The **Mirror** panel opens and asks you to **Select Solids**. With the Pencil, tap the solid to copy. The field shows its name, for example **Solid 2**. Tap more solids to mirror them together.

   ![The solid to tap](images/mirror-02-select-solid.png)

3. The next field, **Select A Plane Or Face**, is now ready, and the Origin Planes show. Tap one of them, or tap a flat face of any solid. Here, the face of the wall nearest the peg. The field shows what you picked, for example **Selected Face**.

   ![The face to mirror across](images/mirror-03-select-face.png)

4. A preview of the copy appears on the far side of the plane or face. Check it, then tap **Apply**.

   ![The preview, ready to apply](images/mirror-04-preview.png)

The copy is added as a new solid, and the Mirror is added to the History.

![The peg and its mirror image, either side of the wall](images/mirror-05-result.png)

## Options

- **Select Solids** are the solids to copy. Tap the field's **×** to clear them.
- **Select A Plane Or Face** is the mirror. It can be an Origin Plane, a [Construction Plane](../construction-plane/index.md) or a flat face. A curved face can't be used. Tap its **×** to pick another.
- **Merge Solids** decides what happens when the copy touches another solid. On, which is the default, they fuse into one solid. Off, the copy stays a solid of its own.

If you hid some solids, the panel says how many are left out (for example **1 hidden solids excluded**).

To change a Mirror later, open it from the [History](../../02-concepts/features-and-history/index.md).

## Common problems

- **Apply stays greyed out:** pick both a solid and a plane or face.
- **The copy lands inside the original, or on the wrong side:** the copy is as far behind the mirror as the original is in front of it. Pick a different plane or face, or move the solid first with [Transform](../transform/index.md).
- **The copy and the original became one solid:** they touch, and **Merge Solids** is on. Turn it off to keep them apart.
- **You can't pick a face:** only flat faces work as a mirror.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
