---
title: Hole
description: Drill round holes into a solid at the sketch points you choose.
icon: 🕳️
pro: false
featurebase_id: "5283885"
---

# Hole

Hole drills a round hole into a solid at each sketch point you pick, and adds a Hole Feature to the History. It can be a plain hole, a hole of a set depth, or a hole with a countersink or a counterbore for a screw head.

![The block with two counterbored holes](images/hole-06-result.png)

## When to use it

Use Hole for screw and bolt holes, pegs' sockets and any round hole whose place you can mark with a point. You don't draw a circle for each one: you put a point in a sketch, and Hole does the rest. For a hole of any other shape, draw it in a sketch and use [Extrude](../extrude/index.md) with **Result** set to **Cut**.

Hole needs a solid and a sketch with at least one point. The best place for the points is a sketch on the face you want to drill, as in [Getting Started](../../01-getting-started/getting-started/index.md). Finish the sketch before you open Hole.

## Create a Hole

1. In the sidebar, tap the wrench icon to show the **Tools** tab, then tap **Hole**. It is greyed out until the Document has a solid and a sketch.

   ![The Hole Tool in the sidebar](images/hole-01-open-tool.png)

2. The **Hole** panel opens and asks you to **Select Points**. With the Pencil, tap each sketch point you want to drill. The field counts them, for example **2 Sketch Points**. Tap a point again to leave it out.

   ![One of the sketch points to tap](images/hole-02-select-points.png)

   A blue arrow appears at each point. It shows which way the hole goes, toward the side that has material. If a hole points the wrong way, tap its arrow, or tap **Flip All** to turn every hole around.

3. Tap the **Diameter** value to open the numpad, enter `8`, and tap **Set 8 mm**. The preview shows the new size.

   ![Setting the Diameter on the numpad](images/hole-03-set-diameter.png)

4. A new Hole is **Through**: it goes all the way through the solid. To change that, tap **More** and pick another **Type**.

   ![More open, showing the Type](images/hole-04-more.png)

5. For a screw head to sit in the hole, set **Type** to **Counterbore**. Its extra fields are **Bore Diameter** and **Bore Depth**. Check the preview, then tap **Apply**.

   ![The Counterbore fields](images/hole-05-counterbore.png)

The holes are drilled, and the Hole is added to the History.

![The block with two counterbored holes](images/hole-06-result.png)

## Options

- **Diameter** is how wide the hole is. It starts at 6 mm. Besides the numpad, you can nudge it with the arrows next to the value.
- **Type** (under **More**) is the shape of the hole:
  - **Through** (the default) goes all the way through the solid.
  - **Blind** stops at a **Depth** you set. The depth starts at 10 mm.
  - **Countersink** opens a cone at the top for a flat-head screw. Set the cone's **Angle** (90° to start) and its **Diameter** (10 mm to start), and the **Depth** of the hole.
  - **Counterbore** opens a wider, flat-bottomed bore at the top. Set the **Bore Diameter** (10 mm to start) and the **Bore Depth** (3 mm to start), and the **Depth** of the whole hole.
- **Flip All** turns every hole around. A negative **Depth** does the same thing.
- The **Select Points** field counts the points picked. Tap its **×** to clear them and pick again.

To change a Hole later, open it from the [History](../../02-concepts/features-and-history/index.md). To drive a size from a value you can reuse, see [Parameters](../../02-concepts/parameters/index.md).

> [!TIP]
> With a keyboard, press **O** to open Hole when no sketch is being edited.

## Common problems

- **"Nothing to drill at 2 points — Flip them or move them":** those points have no material in the direction their arrow shows. Tap **Flip All**, or move the points onto the solid.
- **A warning under the fields, such as "Counterbore diameter (8.0mm) must be larger than hole diameter (8.0mm)":** the sizes don't make a hole. For a Countersink or Counterbore, the wider **Diameter** must be larger than the hole's **Diameter**, and a Counterbore's **Bore Depth** must be less than the **Depth**. A Blind, Countersink or Counterbore needs a **Depth** above zero, and a Countersink's **Angle** must be between 0° and 180°. **Apply** works again once the warning is gone.
- **Apply stays greyed out:** pick at least one point and give **Diameter** a value above zero.
- **Hole is greyed out in the sidebar:** the Document needs a solid and a sketch to take points from.
- **The Hole shows a warning when you edit it later:** "N of this Feature's points can't be found anymore. Pick them again." The sketch points it used were deleted. Pick the points again.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Diameter**, click the value and type the number; there is no numpad.
