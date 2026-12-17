---
title: Loft
description: Join two or more shapes with a smooth solid that changes from one to the next.
icon: 🔺
pro: false
featurebase_id: "4601569"
---

# Loft

> [!WARNING]
> **Experimental:** Loft is marked **Experimental** in the sidebar. It can fail on some combinations of shapes, so save your Document before you use it.

Loft builds a solid that passes through two or more profiles, changing from the shape of one into the shape of the next, and adds a Loft Feature to the History. Two squares of different sizes at different heights make a tapered block.

![A square block that narrows toward the top](images/loft-06-result.png)

## When to use it

Use Loft for shapes that change along their length: a bottle that narrows to a neck, a funnel, a tapered leg, or a handle that goes from a round grip to a flat end. For a shape of one size along its whole length, use [Extrude](../extrude/index.md). To follow a curved path instead, use [Sweep](../sweep/index.md).

Each profile is a closed shape in its own sketch, on its own plane. Draw them one above the other, with the same kind of shape in each.

## Create a Loft

1. In the sidebar, tap **Loft**. If you don't see it, tap the pencil icon at the top of the sidebar to show the Features tab. It is listed with the label **Experimental**.

   ![The Loft Tool in the sidebar](images/loft-01-open-tool.png)

2. The **Loft** panel opens and asks you to **Select Profile 1**. With the Pencil, tap inside the first shape. The row changes to **Profile 1 — Sketch 1**, with the name of its sketch.

   ![The first profile to tap](images/loft-02-first-profile.png)

3. The panel now asks you to **Select Profile 2**. Tap inside the second shape. Pick the profiles in order, from one end to the other. To add more, keep tapping: each new profile makes a new row.

   ![The second profile to tap](images/loft-03-second-profile.png)

4. A preview of the solid appears as soon as two profiles are picked. Leave **Result** on **Join**, or tap **More** to set how the Loft leaves the first and last profile.

   ![The preview, with More below it](images/loft-04-preview.png)

5. Tap **Apply**.

   ![More open, showing the Start Condition and End Condition](images/loft-05-more.png)

The solid is created, and the Loft is added to the History.

![A square block that narrows toward the top](images/loft-06-result.png)

## Options

- **Profile** rows are the shapes the Loft passes through, in order. A profile can be a closed shape of a sketch, or a flat face of a solid. Tap a row's **×** to remove it.
- **Add profile** adds a row after the one you are on, when that row is already filled.
- **Result** says what happens where the new solid meets existing solids:
  - **Join** (the default) joins it to any solid it touches,
  - **New Solid** keeps it a separate solid,
  - **Cut** removes it from the solids it passes through. It shows only when the Document already has a solid.
- **Start Condition** and **End Condition** (under **More**) say how the surface leaves the first and the last profile:
  - **None** (the default) lets the surface go straight between the profiles,
  - **Normal to profile** makes it leave at a right angle to the profile,
  - **Tangent to profile** makes it leave smoothly from the solid whose face the profile is.
- **Start Magnitude** and **End Magnitude** show once a condition is not **None**. They set how strongly the condition pulls the surface. They start at 1.

To change a Loft later, open it from the [History](../../02-concepts/features-and-history/index.md).

## Common problems

- **Apply stays greyed out:** a Loft needs at least two profiles.
- **"This isn't supported on loft solids with mismatched profiles (e.g. square and circle). Use matching profile shapes for compatibility.":** use the same kind of shape in every profile, for example a square and a smaller square.
- **"Every section of a loft needs the same number of holes. Pick sections that all have holes, or none.":** if one profile has a hole inside it, every profile needs the same number of holes.
- **"This couldn't be completed due to geometry constraints":** the profiles are too different or too far apart to join smoothly. Try profiles that are closer in shape, or set **Start Condition** and **End Condition** back to **None**.
- **Tapping a shape picks nothing:** the shape isn't closed. Edit its sketch and close every gap.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
