---
title: Transform
description: Move, turn or scale a solid by exact amounts, or by dragging a gizmo.
icon: 🧭
pro: false
featurebase_id: "9799522"
---

# Transform

Transform moves, turns or scales one or more solids, and adds a Transform Feature to the History. The solid keeps its shape; only where it sits, or how big it is, changes.

![The block, moved along X](images/transform-04-result.png)

## When to use it

Use Transform to put a solid where you want it: to slide a part clear of another, to stand it on a different face, or to scale it up or down. To keep the original and make a second one, use [Clone](../clone/index.md) instead.

## Move a solid

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Transform**.

   ![The Transform Tool in the sidebar](images/transform-01-open-tool.png)

2. The **Transform** panel opens and asks you to **Select A Solid**. With the Pencil, tap the solid in the canvas. The field shows its name, for example **Solid 1**, and a gizmo appears on it. Tap more solids to move them together.

   ![The solid to tap](images/transform-02-select-solid.png)

3. Under **Move**, tap the **X** value to open the numpad, enter `30`, and tap **Set 30 mm**. The solid slides along X as you set it. **Y** and **Z** work the same way.

   ![The solid moved, ready to apply](images/transform-03-move.png)

4. Tap **Apply**.

   ![The solid in its new place](images/transform-04-result.png)

The solid moves, and the Transform is added to the History.

> [!TIP]
> To move or turn by hand, drag the gizmo: an arrow slides the solid along its axis, a ring turns it. The fields change as you drag, so you can finish with exact numbers.

## Options

- **Move** is how far the solid goes along the world X, Y and Z axes, in the Document's units. It starts at 0.
- **Rotate (°)** is how far the solid turns, in degrees, about X, then Y, then Z. It starts at 0.
- **Scale**, under **More**, is the factor the solid grows by. 1 keeps its size, 2 doubles it, 0.5 halves it. It must be more than 0. It starts at 1.

A solid turns and scales about the centre of the box that holds it. The order is always the same: first the scale, then the turn, then the move.

To change a Transform later, open it from the [History](../../02-concepts/features-and-history/index.md). To drive a value from something you can reuse, see [Parameters](../../02-concepts/parameters/index.md).

> [!TIP]
> With a keyboard, press **T** to open Transform when no sketch is being edited.

## Common problems

- **Apply stays greyed out:** pick at least one solid. A **Scale** of 0 or less also keeps it greyed out.
- **The solid turned about the wrong point:** it turns about the centre of its box, not the origin. Move it after turning, or use the move fields.
- **"1 of this Feature's solids can't be found anymore. Pick them again.":** an earlier Feature changed and a solid this Transform moved is gone. Pick the solid again in the panel.
- **You want a copy and keep the original:** use [Clone](../clone/index.md).

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set a value, click it and type the number; there is no numpad.
