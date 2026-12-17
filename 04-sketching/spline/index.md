---
title: Spline
description: Draw a smooth curve in a Sketch, in one stroke or through points you tap.
icon: 〰️
pro: false
featurebase_id: "6523295"
---

# Spline

Spline draws a smooth, flowing curve in a [Sketch](../../02-concepts/sketches/index.md). The curve passes through a few points, called fit points. Draw the curve in one stroke and Part3D places them for you, or place each one yourself.

## When to use it

Use Spline for shapes that aren't lines, arcs or circles: the outline of a handle, a wave, a freehand logo. For a plain bend, [Arc](../arc/index.md) is simpler, and it can be held with exact values.

## Draw a Spline

1. While you edit a sketch, tap **Spline** in the sidebar. If you don't see the drawing Tools, tap the pencil icon at the top of the sidebar.

   ![The Spline Tool in the sidebar](images/spline-01-open-tool.png)

2. The step bar at the top of the canvas shows **Draw** and **Through Points**. **Draw** is selected, and the bar says **Draw the curve**.

   ![The Spline step bar with Draw and Through Points](images/spline-02-options.png)

3. With **Draw**, press with the Pencil where the curve starts, drag along the shape you want, and lift. The curve shows while you drag. When you lift, Part3D fits a smooth Spline through a few points along your stroke. To make a closed shape, lift the Pencil near where you started: the Spline closes on its first point.

4. With **Through Points**, tap where each fit point goes. A dashed curve runs through the points, and on to the pointer. The step bar counts the points, for example **4**.

   ![Four fit points placed, with the dashed curve through them](images/spline-03-place-points.png)

5. Tap **Apply**. You can also tap the last point again, or press **Enter**. The Spline is drawn through the points.

   ![The finished Spline](images/spline-04-result.png)

The Tool stays open, so you can draw another Spline. Tap **✕** in the step bar to close it.

## Options

- **Draw** (the default) makes the Spline from one stroke. Very short strokes draw nothing.
- **Through Points** makes the Spline from the points you tap. **Apply** stays greyed out until you have placed two points. Changing to **Draw** while you have points placed throws those points away.

Spline has no keyboard shortcut. To change the curve afterwards, drag one of its points, or add [Constraints](../../02-concepts/constraints/index.md) to it as you would to any shape.

## Common problems

- **Nothing was drawn:** the stroke was too short, or you used a finger. A finger only turns the view; draw with the Pencil. See [Navigating](../../03-navigating/navigating/index.md).
- **The curve isn't where I expected:** in **Draw**, Part3D simplifies your stroke to a few points, so a wobbly stroke gives a smooth curve that only follows it loosely. Use **Through Points** to control each point.
- **Apply is greyed out:** place at least two fit points.
- **The Spline can't be used with another Tool:** some Tools refuse Splines. [Slot](../slot/index.md), for example, says **Slots can't be made on a curve like this**.

> [!NOTE]
> **On Mac:** click and drag with the mouse instead of the Pencil, and click for each fit point in **Through Points**.
