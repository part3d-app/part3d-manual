---
title: Slot
description: Turn a line or a chain of lines and arcs into a slot with rounded ends.
icon: 💊
pro: false
featurebase_id: "6372149"
---

# Slot

Slot builds a slot with rounded ends around lines and arcs you already drew in a [Sketch](../../02-concepts/sketches/index.md). The lines you pick become the slot's center line, drawn as dashed construction lines.

## When to use it

Use Slot for elongated holes: a slot for a screw to slide in, a track, or a curved groove. Draw a line (or lines and arcs) where the middle of the slot runs, then let Slot add the walls and round ends.

## Make a Slot

1. Draw the lines and arcs that make the middle of the slot. They must join end to end in one chain with no branches. See [Line](../line/index.md) and [Arc](../arc/index.md).

2. While you edit a sketch, tap the wrench icon at the top of the sidebar to show the sketch Tools, then tap **Slot**.

   ![The Slot Tool in the sidebar](images/slot-01-open-tool.png)

3. The step bar says **Tap lines and arcs to slot**. With the Pencil, tap each line or arc of the chain. Tap one again to leave it out. The step bar counts what you picked, and a dashed preview shows the slot.

   ![Three lines picked, with the slot's outline previewed](images/slot-02-preview.png)

4. Tap **Apply**.

   ![The slot, with its width shown as a diameter](images/slot-03-result.png)

The slot is added around the chain, and the lines you picked become construction lines. The Tool stays open for the next slot. Tap **✕** to close it.

## Options

Slot has no options on its bar. A new slot's width is one fifth of the shortest line or arc in the chain, rounded down to a round number (1, 2 or 5 times a power of ten), and smaller if the chain's bends need it. It is held by one value, named **Slot1** for the first slot in the sketch, **Slot2** for the next, and so on. The slot's width shows next to its round end, for example **Ø5**. To change the width, tap that value and enter a new one, as in [Constraints](../../02-concepts/constraints/index.md).

If you picked edges before opening the Tool, they are the starting chain.

## Common problems

The step bar tells you why a chain can't be slotted, and **Apply** stays greyed out until it can:

- **Pick a line or arc to slot:** nothing is picked yet.
- **Only lines and arcs can be slotted:** you picked a circle or an ellipse.
- **Slots can't be made on a curve like this:** you picked a [Spline](../spline/index.md).
- **Edges must form one open chain:** the edges close on themselves into a loop.
- **Edges must form one chain without branches:** three or more picked edges meet at one point.
- **Edges must connect end to end:** one of the edges touches no other. Draw them so their ends meet.
- **Pick one chain at a time:** the picked edges make more than one chain.
- **The chain is too tight for a slot:** the bends are too sharp for any width. Use a gentler arc.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
