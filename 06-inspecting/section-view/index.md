---
title: Section View
description: Cut the model open with a plane so you can look inside.
icon: 🔪
pro: false
featurebase_id: "4103600"
---

# Section View

Section View slices through your solids with a plane and hides one side, so you can see the inside: the walls of a shell, a hole's depth, how Features meet. It only changes how you look at the model. It doesn't add a Feature to the History, and it isn't saved in the Document.

## When to use it

Use Section View to check a cavity, a hole that goes part of the way, or the thickness of a wall. To make a real cut that stays in the model, use a Feature instead, such as [Extrude](../../05-modeling/extrude/index.md) with **Result** set to **Cut**.

## Turn on Section View

1. Tap the view selector in the bar at the bottom of the screen to open the bar of views, then tap **Section**.

   ![The Section switch in the bar of views](images/section-view-01-open-section.png)

2. The model is cut, and the **Section View** panel opens. It starts on the Front plane, through the middle of your solids, and hides the half nearest the isometric camera. A gizmo appears on the plane. The cut faces are hatched.

   ![The Section View panel, with the model cut open](images/section-view-02-panel.png)

## Move and turn the plane

3. Tap the **Move** value to open the numpad, enter a distance and tap **Set**. The plane slides along its own normal by that many millimetres.

   ![Setting Move on the numpad](images/section-view-03-set-move.png)

   ![The plane moved: a thinner slice remains](images/section-view-04-moved.png)

4. To turn the plane, enter degrees in **Rotate (°)** for **X**, **Y** or **Z**. Or drag the blue arrow on the gizmo to move the plane and its rings to turn it.

5. Tap **Flip Direction** to hide the other side instead.

## Place the plane on a face

6. Tap the field at the top of the panel, which reads **Select A Plane Or Face** before a plane is chosen and the plane's name after. Then tap a flat face of a solid, or a plane. The section plane sits on it, with **Move** and **Rotate (°)** back at 0 and **Flip Direction** off.

   ![The plane placed on the upright's face](images/section-view-05-face.png)

## Close the panel

Tap **Done** (or the **✕** of the panel) to close the panel and keep the cut. A small chip appears at the top right, beside the Document tree button.

![The Section View chip](images/section-view-06-chip.png)

Tap its scissors to open the panel again, or its **✕** to turn Section View off. **Turn Off** in the panel does the same. You can also tap **Section** in the bar of views again.

## Options

- The reference field: the plane or face the section plane is placed on.
- **Move**: how far the plane is from its reference, along its normal.
- **Rotate (°)**: turns about the plane's own X, Y and Z.
- **Flip Direction**: which side is cut away.

When you turn Section View off and on again, the plane is where you left it. Opening another Document starts without a section.

## Common problems

- **The face field doesn't pick:** while a Feature or a sketch is open, a tap belongs to that Feature. Finish it first.
- **The panel closed by itself:** opening a Feature or a sketch closes it. The chip stays, so tap its scissors to open it again.
- **Tapping the model did nothing:** tap the field at the top of the panel first, then a face or a plane. Edges don't place the section plane.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Move**, click the value and type the number; there is no numpad.
