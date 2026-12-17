---
title: Chamfer
description: Cut a flat bevel along the edges of a solid.
icon: 📐
pro: false
featurebase_id: "4146449"
---

# Chamfer

Chamfer cuts a flat, angled face along the edges of a solid, and adds a Chamfer Feature to the History. It removes the sharp corner without rounding it.

![The block with three chamfered edges](images/chamfer-05-result.png)

## When to use it

Use Chamfer to ease the sharp edges of a part you'll hold, to lead a screw or a pin into a hole, or to make a flat bevel that is easy to machine or print. For a smooth round instead of a flat bevel, use [Fillet](../fillet/index.md).

Add chamfers late. They depend on the edges the earlier Features made, so a part is easier to change when its bevels come last.

## Create a Chamfer

1. In the sidebar, tap **Chamfer**. If you don't see it, tap the pencil icon at the top of the sidebar to show the Features tab.

   ![The Chamfer Tool in the sidebar](images/chamfer-01-open-tool.png)

2. The **Chamfer** panel opens and asks you to **Select Edges**. With the Pencil, tap each edge you want to bevel. The field counts them, for example **3 Edges**. Tap an edge again to leave it out.

   ![One of the edges to tap](images/chamfer-02-select-edges.png)

3. Leave **Type** on **Equal Distance**, which cuts the same distance into both faces of each edge. The other types are under Options.

   ![The Type field](images/chamfer-03-type.png)

4. Tap the **Distance** value to open the numpad, enter `3`, and tap **Set 3 mm**.

   ![Setting the Distance on the numpad](images/chamfer-04-set-distance.png)

5. Check the preview of the bevelled edges, then tap **Apply**.

The edges are bevelled, and the Chamfer is added to the History.

![The block with three chamfered edges](images/chamfer-05-result.png)

> [!TIP]
> To bevel every edge of a face at once, tap the face instead of its edges. Tap it again to deselect them all.

## Options

- **Edges** are the edges to bevel. They must all be on one solid: tapping an edge of another solid starts the selection again on that one. Tap the field's **×** to clear them.
- **Type** is how the bevel is measured:
  - **Equal Distance** (the default) cuts **Distance** into both faces.
  - **Two Distances** cuts **Distance** into one face and **Second Distance** into the other.
  - **Distance and Angle** cuts **Distance** into one face, and leans the bevel at an **Angle** from that face. The angle starts at 45° and goes up to 90°.
- **Distance** is the size of the cut, in the Document's units. It starts at 1 mm. Besides the numpad, you can nudge it with the arrows next to the value, or drag the arrow on the model. Every edge in one Chamfer gets the same size; for different sizes, add another Chamfer.
- **Flip Faces** (for **Two Distances** and **Distance and Angle**) measures each edge from its other face. Use it when the long side of the bevel is on the wrong face.

To change a Chamfer later, open it from the [History](../../02-concepts/features-and-history/index.md). To drive its distance from a value you can reuse, see [Parameters](../../02-concepts/parameters/index.md).

> [!TIP]
> With a keyboard, press **C** to open Chamfer when no sketch is being edited.

## Common problems

- **"The angle is too wide for these edges: their faces meet at too shallow a corner. Use a smaller angle, or Equal Distance.":** lower the **Angle**, or change **Type** to **Equal Distance**.
- **"This couldn't be completed due to geometry constraints":** the **Distance** is usually too large for the space around the edge. Try a smaller one.
- **"Its faces meet tangentially at this edge, and it couldn't be cut there. Try another edge, or a Fillet.":** the edge is where two smooth faces blend, so there is no corner to cut. Leave that edge out.
- **Apply stays greyed out:** pick at least one edge. With **Two Distances**, **Second Distance** must be more than zero.
- **The Chamfer fails after you change an earlier Feature:** the edges it cut may be gone or too short now. Edit the Chamfer from the History, then pick the edges again or lower the **Distance**.
- **You want to bevel a corner of a sketch, not a solid:** use the sketch Tool, [Fillet (Sketch)](../../04-sketching/fillet-sketch/index.md), which rounds it.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Distance**, click the value and type the number; there is no numpad.
