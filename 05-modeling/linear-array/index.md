---
title: Linear Array
description: Repeat solids or Features in a row, or a grid, at a spacing and count you choose.
icon: 🔢
pro: true
featurebase_id: "0100876"
---

# Linear Array

> [!IMPORTANT]
> **Pro:** Linear Array is part of Part3D Pro.

Linear Array repeats solids, or Features such as holes, along a line, and adds a Linear Array Feature to the History. Each copy is called an Instance, and the original counts as the first one.

> [!NOTE]
> This page is about arrays of **solids and Features**. To repeat shapes inside a sketch, see [Linear Array (Sketch)](../../04-sketching/linear-array/index.md).

## When to use it

Use Linear Array for a row of equal posts, ribs or holes at an even spacing, or a grid of them. For copies around a point, use [Circular Array](../circular-array/index.md). For one copy at any place, use [Clone](../clone/index.md).

## Make a Linear Array

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Linear Array**.

   ![The Linear Array Tool in the sidebar](images/linear-array-01-open-tool.png)

2. The **Linear Array** panel opens with **Repeat** set to **Solids**, and asks you to **Select Solids**. With the Pencil, tap the solid to repeat. The field shows its name, for example **Solid 1**.

   ![The solid to tap](images/linear-array-02-select-solid.png)

3. A preview appears at once, with the defaults: along the **X Axis**, **Count** 3 and **Spacing** 20 mm.

   ![The preview, with Count and Spacing under Direction](images/linear-array-03-preview.png)

4. Tap the **Count** value, enter `4`, and tap **Set 4**. Change **Spacing** the same way. Spacing is the distance from one Instance to the next, measured between the same points of each.

   ![Setting the Count on the numpad](images/linear-array-04-set-count.png)

5. Tap **Apply**.

   ![The four Instances](images/linear-array-06-result.png)

The Instances are added as new solids, and the Linear Array is added to the History.

## Options

- **Repeat** is **Solids** or **Features**. With **Features**, you tap a face that a Feature made, and the array repeats that Feature (a hole, say) instead of a whole solid. It repeats only Extrudes, Extruded Cuts, Holes, Threads and Revolutions made before it.
- **Direction** is the line the Instances run along. It starts as the **X Axis**. Tap its field and pick the **X**, **Y** or **Z** axis, or tap a straight edge, a flat face or a sketch line in the canvas. The arrows button next to the field flips the direction. Tap the field's **×** to clear it.
- **Count** is how many Instances there are, the original included. It must be a whole number of 1 or more.
- **Spacing** is the distance between Instances, in the Document's units.
- **Second Direction** turns the row into a grid. It adds a second line, starting as the **Y Axis**, with its own **Count** (2) and **Spacing** (20 mm).

  ![Second Direction on: a grid of four by two](images/linear-array-05-second-direction.png)

- **Merge Solids**, under **More**, decides what happens when an Instance touches another solid. On, the default, they fuse into one. Off, each stays a solid of its own. It shows for arrays of solids only.

To change a Linear Array later, open it from the [History](../../02-concepts/features-and-history/index.md). **Count** and **Spacing** can come from a [Parameter](../../02-concepts/parameters/index.md).

## Common problems

- **Apply stays greyed out:** pick something to repeat, a direction, a whole **Count** of 1 or more, and a **Spacing** that isn't 0.
- **The Instances overlap:** raise **Spacing**. With **Merge Solids** on, overlapping Instances fuse into one solid.
- **The row runs the wrong way:** tap the arrows button next to **Direction**.
- **"An Array repeats only Extrudes, Extruded Cuts, Holes, Threads and Revolutions made before it.":** you picked a Feature the array can't repeat, or one that comes after it in the History.
- **"The Axis is gone: its line, edge or face no longer exists. Pick a new Axis.":** the edge or face you chose as the direction was removed by an earlier change. Pick the direction again.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set a value, click it and type the number; there is no numpad.
