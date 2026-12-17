---
title: Revolution
description: Spin a Sketch Face around an axis to make a round solid.
icon: 🌀
pro: false
featurebase_id: "2026565"
---

# Revolution

Revolution spins a closed Sketch Face around a straight line, the Axis, and the space it sweeps becomes a solid. It adds a Revolution Feature to the History. A profile drawn beside an axis turns into a bobbin, a vase, a wheel or a ring.

![A bobbin made by revolving a profile all the way around](images/revolution-05-result.png)

## When to use it

Use Revolution for parts that are round around a centre line: turned parts, bottles, knobs, pulleys and bowls. For a part with straight walls, use [Extrude](../extrude/index.md). To carry a shape along a curved path instead of around an axis, use [Sweep](../sweep/index.md).

Draw the profile on a plane that contains the Axis, for example the Front plane with the Axis running up. Draw the profile on one side of the Axis only, beside it or touching it, never across it.

## Create a Revolution

1. In the sidebar, tap **Revolution**. If you don't see it, tap the pencil icon at the top of the sidebar to show the Features tab.

   ![The Revolution Tool in the sidebar](images/revolution-01-open-tool.png)

2. The **Revolution** panel opens and asks you to **Select Sketch Face**. Tap inside the closed profile. The field changes to **1 Sketch Face** and a preview appears.

   ![The profile to tap](images/revolution-02-select-profile.png)

3. The **Axis** field asks you to **Tap A Line, Edge Or Face**. If the profile's sketch has exactly one construction line, as in this example, it is used as the Axis for you, and the field shows **Sketch Line**. Otherwise tap a line of the sketch, an edge of a solid, or a round face such as the side of a cylinder.

   ![The Axis field, filled with the sketch's construction line](images/revolution-03-axis.png)

4. Tap the **Angle** value to open the numpad, enter `360`, and tap **Set 360 °**. The default of 90° turns only a quarter of the way.

   ![Setting the Angle on the numpad](images/revolution-04-set-angle.png)

5. Leave **Result** on **Join**, check the preview, then tap **Apply**.

The solid is created, and the Revolution is added to the History.

![A bobbin made by revolving a profile all the way around](images/revolution-05-result.png)

## Options

- **Sketch Face** is the profile to spin. You can pick more than one face from the same sketch. Tap its **×** to clear it.
- **Axis** is the line to spin around. It can be a line of the profile's sketch (a construction line works well, because it doesn't become part of the profile), an edge of a solid, or a round face. While the Axis field is active, **X**, **Y** and **Z** buttons also let you use a world axis. Tap the field's **×** to pick another.
- **End Condition** is how far it spins:
  - **Blind** (the default) turns by the **Angle**, from above 0° up to 360°. It starts at 90°.
  - **Up to Face** turns until it reaches a face you pick (**Select Target Face**), and an **Offset** angle goes past it, or short of it when negative. It shows once the Document has a solid.
- **Result** says what happens where the new solid meets existing solids:
  - **Join** (the default) joins it to any solid it touches,
  - **New Solid** keeps it a separate solid,
  - **Cut** removes it from the solids it passes through, for grooves and round pockets. It shows only when the Document already has a solid.
- Under **More**, **Flip** turns the other way round the Axis, and **Both Sides** (Blind only) turns half the **Angle** each way from the sketch.

To change a Revolution later, open it from the [History](../../02-concepts/features-and-history/index.md). To drive its angle from a value you can reuse, see [Parameters](../../02-concepts/parameters/index.md).

> [!TIP]
> With a keyboard, press **R** to open Revolution when no sketch is being edited.

## Common problems

- **"The Axis passes through the profile. Pick an Axis beside the profile or along its edge.":** the profile crosses the Axis, so it would fold into itself. Move the profile to one side of the Axis, or pick another Axis.
- **"A Revolution turns about a line: pick a straight edge, a line in its sketch, or a cylinder.":** what you picked isn't a line. Pick a straight line or edge, or a round face.
- **"The Axis is gone: its line, edge or face no longer exists. Pick a new Axis.":** an earlier change removed it. Edit the Revolution from the History and pick the Axis again.
- **Apply stays greyed out:** pick a Sketch Face and an Axis, and make sure **Angle** is more than 0° and at most 360°.
- **Tapping the sketch picks nothing:** the profile isn't closed. Edit the sketch and close every gap.
- **The solid turned the wrong way:** turn on **Flip** under **More**, or drag the arrow in the preview the other way.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Angle**, click the value and type the number; there is no numpad.
