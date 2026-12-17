---
title: Boolean
description: Combine, trim or intersect solids with Union, Intersection and Difference.
icon: ➕
pro: false
featurebase_id: "2826631"
---

# Boolean

Boolean combines two or more solids into one, and adds a Boolean Feature to the History. **Union** fuses them, **Intersection** keeps only what they share, and **Difference** cuts one set of solids out of another.

![The first solid with the second one cut out of it](images/boolean-05-result.png)

## When to use it

Use Boolean when you have separate solids that must become one part: fuse a boss onto a base, keep only the overlap of two shapes, or cut a shaped notch with another solid. For a cut shaped like a sketch, [Extrude](../extrude/index.md) with **Result** set to **Cut** is quicker.

Boolean needs at least two solids in the Document, so it is greyed out in the sidebar until then. Solids made with **New Solid**, or that don't touch, stay separate until you combine them here.

## Create a Boolean

1. In the sidebar, tap the wrench icon to show the **Tools** tab, then tap **Boolean**.

   ![The Boolean Tool in the sidebar](images/boolean-01-open-tool.png)

2. The **Boolean** panel opens with **Union** selected. Pick the operation first, **Union**, **Intersection** or **Difference**, because changing it clears the solids you picked.

3. For **Union** or **Intersection**, the panel asks you to **Select Solids**. With the Pencil, tap each solid. A tap anywhere on a solid picks all of it, and another tap leaves it out.

   ![The first solid to tap](images/boolean-02-select-solids.png)

   The field counts the solids, and the preview shows the result.

   ![A Union with 2 Solids picked](images/boolean-03-operation.png)

4. For **Difference**, the panel asks for a **Target**, the solid to cut into, and **Tools**, the solids that are cut out of it. Tap the target first, then the tool.

   ![A Difference with a Target and a Tool picked](images/boolean-04-difference.png)

5. Check the preview, then tap **Apply**.

The solids are combined, and the Boolean is added to the History.

![The first solid with the second one cut out of it](images/boolean-05-result.png)

## Options

- **Union** fuses the solids into one. They must touch or overlap.
- **Intersection** keeps only the volume the solids share.
- **Difference** removes the **Tools** from the **Target**.
- With a Union, the panel may suggest a Group instead: "To move, copy or mirror these solids together, group them instead of uniting them." Tap **Group Instead** to make a Group of the solids without fusing them, and close the Tool. If the solids you picked are already a Group, the panel says so.

To change a Boolean later, open it from the [History](../../02-concepts/features-and-history/index.md).

## Common problems

- **"The selected solids do not overlap. Union requires solids that intersect to fuse them.":** a Union needs solids that touch or overlap. Move them together, or use **Group Instead** to keep them as separate solids that move together.
- **Boolean is greyed out in the sidebar:** the Document has fewer than two solids.
- **Apply stays greyed out:** pick at least two solids. For a **Difference**, that is one **Target** and at least one **Tool**.
- **The picks disappeared:** changing the operation clears the solids. Pick them again.
- **The wrong solid was cut:** in a **Difference**, the first solid you tap is the **Target**. Tap the **×** of the **Target** field to clear the picks, and start again in the right order.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
