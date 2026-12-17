---
title: Circular Array
description: Repeat solids or Features around an axis, over a full turn or part of one.
icon: 🔄
pro: true
featurebase_id: "7194711"
---

# Circular Array

> [!IMPORTANT]
> **Pro:** Circular Array is part of Part3D Pro.

Circular Array repeats solids, or Features such as holes, around an axis, and adds a Circular Array Feature to the History. Each copy is called an Instance, and the original counts as the first one.

> [!NOTE]
> This page is about arrays of **solids and Features**. To repeat shapes inside a sketch, see [Circular Array (Sketch)](../../04-sketching/circular-array/index.md).

## When to use it

Use Circular Array for bolt holes around a flange, spokes, fins or teeth. For copies in a row, use [Linear Array](../linear-array/index.md).

## Make a Circular Array

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Circular Array**.

   ![The Circular Array Tool in the sidebar](images/circular-array-01-open-tool.png)

2. The **Circular Array** panel opens with **Repeat** set to **Solids**, and asks you to **Select Solids**. With the Pencil, tap the solid to repeat. The field shows its name, for example **Solid 1**.

   ![The solid to tap](images/circular-array-02-select-solid.png)

3. A preview appears at once, with the defaults: around the **Z Axis**, **Count** 4 and **Sweep (°)** 360. The Instances sit evenly round a full turn.

   ![The preview: four Instances round the Z axis](images/circular-array-03-preview.png)

4. Tap the **Sweep (°)** value, enter `180`, and tap **Set 180 °**. The Instances now spread over half a turn, the last one at the end of the sweep.

   ![Setting the Sweep on the numpad](images/circular-array-04-set-sweep.png)

5. Check the preview, then tap **Apply**.

   ![The preview over 180 degrees, ready to apply](images/circular-array-05-sweep-preview.png)

The Instances are added as new solids, and the Circular Array is added to the History.

![The four Instances over half a turn](images/circular-array-06-result.png)

## Options

- **Repeat** is **Solids** or **Features**. With **Features**, you tap a face that a Feature made, and the array repeats that Feature (a hole, say) instead of a whole solid. It repeats only Extrudes, Extruded Cuts, Holes, Threads and Revolutions made before it.
- **Axis** is the line the Instances turn about. It starts as the **Z Axis**. Tap its field and pick the **X**, **Y** or **Z** axis, or tap a straight edge, a flat face (its axis) or a round face such as a cylinder in the canvas. The arrows button next to the field turns the Instances the other way. Tap the field's **×** to clear it.
- **Count** is how many Instances there are, the original included. It must be a whole number of 1 or more.
- **Sweep (°)** is the angle the Instances spread over. At 360 they are spaced evenly round a full turn, so the last one stops a step short of the first. Below 360, the first Instance is the original and the last sits at the end of the sweep. It can be more than 0 and at most 360.
- **Merge Solids**, under **More**, decides what happens when an Instance touches another solid. On, the default, they fuse into one. Off, each stays a solid of its own. It shows for arrays of solids only.

To change a Circular Array later, open it from the [History](../../02-concepts/features-and-history/index.md). **Count** and **Sweep (°)** can come from a [Parameter](../../02-concepts/parameters/index.md).

## Common problems

- **Apply stays greyed out:** pick something to repeat, an **Axis**, a whole **Count** of 1 or more, and a **Sweep (°)** above 0 and at most 360.
- **The Instances go round the wrong point:** the **Axis** decides the centre. Pick the axis through the middle you want.
- **The Instances turn the wrong way:** tap the arrows button next to **Axis**.
- **"An Array repeats only Extrudes, Extruded Cuts, Holes, Threads and Revolutions made before it.":** you picked a Feature the array can't repeat, or one that comes after it in the History.
- **"The Axis is gone: its line, edge or face no longer exists. Pick a new Axis.":** the edge or face you chose as the axis was removed by an earlier change. Pick the axis again.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set a value, click it and type the number; there is no numpad.
