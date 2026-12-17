---
title: Fillet
description: Round the edges of a solid with a radius you choose.
icon: 🧱
pro: false
featurebase_id: "2246031"
---

# Fillet

Fillet rounds the edges of a solid, and adds a Fillet Feature to the History. An outside edge becomes a smooth round; an inside corner is filled with a curve.

![A Fillet from start to finish: pick the edges, set the Radius, apply](images/fillet-overview.gif)

## When to use it

Use Fillet to take the sharpness off a part you'll hold, to round the corners of a plate, or to strengthen an inside corner where two walls meet. For a flat, angled edge instead of a round one, use **Chamfer**.

Add fillets late. They depend on the edges the earlier Features made, so a part is easier to change when its rounding comes last.

## Create a Fillet

1. In the sidebar, tap **Fillet**. If you don't see it, tap the pencil icon at the top of the sidebar to show the Features tab.

   ![The Fillet Tool in the sidebar](images/fillet-01-open-tool.png)

2. The **Fillet** panel opens and asks you to **Select Edges**. With the Pencil, tap each edge you want to round. The field counts them, for example **3 Edges**. Tap an edge again to leave it out.

   ![One of the edges to tap](images/fillet-02-select-edges.png)

3. Tap the **Radius** value to open the numpad, enter `4`, and tap **Set 4 mm**.

   ![Setting the Radius on the numpad](images/fillet-03-set-radius.png)

4. Check the preview of the rounded edges, then tap **Apply**.

   ![The preview, ready to apply](images/fillet-04-preview.png)

The edges are rounded, and the Fillet is added to the History.

![The block with three rounded edges](images/fillet-05-result.png)

> [!TIP]
> To round every edge of a face at once, tap the face instead of its edges. Tap it again to deselect them all.

## Options

- **Edges** are the edges to round. They must all be on one solid: tapping an edge of another solid starts the selection again on that one. Tap the field's **×** to clear it.
- **Radius** is the size of the round, in the Document's units. It starts at 1 mm. Besides the numpad, you can nudge it with the arrows next to the value, or drag the blue arrow on the model. Every edge in one Fillet gets the same radius; for different sizes, add another Fillet.

To change a Fillet later, open it from the [History](../../02-concepts/features-and-history/index.md). To drive its radius from a value you can reuse, see [Parameters](../../02-concepts/parameters/index.md).

> [!TIP]
> With a keyboard, press **F** to open Fillet when no sketch is being edited.

## Common problems

- **"This couldn't be completed due to geometry constraints":** the radius is usually too large for the space around the edge. Try a smaller **Radius**.
- **Some edges work and others don't:** round them in separate Fillets, so each can have its own **Radius**.
- **Apply stays greyed out:** pick at least one edge.
- **The Fillet fails after you change an earlier Feature:** the edges it rounded may be gone or too short now. Edit the Fillet from the History, then pick the edges again or lower the **Radius**.
- **You want to round a corner of a sketch, not a solid:** use the sketch Tool, [Fillet (Sketch)](../../04-sketching/fillet-sketch/index.md).

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Radius**, click the value and type the number; there is no numpad.
