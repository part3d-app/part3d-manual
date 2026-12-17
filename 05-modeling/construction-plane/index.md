---
title: Construction Plane
description: Add a plane at any height or angle, from a plane or a flat face, to sketch on.
icon: ✈️
pro: false
featurebase_id: "3881295"
---

# Construction Plane

Construction Plane adds a new plane to the Document, placed relative to an Origin Plane, another Construction Plane or a flat face, and adds it to the History. You can then start a [Sketch](../../02-concepts/sketches/index.md) on it.

## When to use it

Use a Construction Plane when none of the Origin Planes or solid faces is where you need a Sketch: a plane halfway up a part, a plane tilted at an angle, or a plane to one side of a hole. For what planes are and how Sketches use them, see [Planes](../../02-concepts/planes/index.md).

## Add a Construction Plane

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Construction Plane**.

   ![The Construction Plane Tool in the sidebar](images/construction-plane-01-open-tool.png)

2. The **Construction Plane** panel opens and asks you to **Select A Plane Or Face**. The Origin Planes show. With the Pencil, tap one of them, or tap a flat face of a solid. Here, the top face of the block. The field shows what you picked, for example **Selected Face**.

   ![The face to tap](images/construction-plane-02-select-face.png)

3. A preview of the new plane appears, 10 mm from the face along its normal. Under **Move**, tap **X**, **Y** or **Z** to place it: **Z** is the distance away from the face, **X** and **Y** slide it along the face. Under **Rotate (°)**, turn it about each axis. You can also drag the gizmo's arrows and rings.

   ![The preview of the plane, with the gizmo](images/construction-plane-03-preview.png)

4. Tap **More** to flip the plane's direction or give it a name, then tap **Apply**.

   ![Flip Direction and Name under More](images/construction-plane-04-options.png)

The plane is added, and the Construction Plane is added to the History. It shows with the Origin Planes in the Planes tab.

![The new Construction Plane above the block](images/construction-plane-05-result.png)

## Options

- **Select A Plane Or Face** is what the new plane is placed from. Tap the field's **×** to pick another.
- **Move** is the distance in the Document's units along the reference's X, Y and normal (its direction straight out of the face or plane). It starts at 0, 0 and 10.
- **Rotate (°)** is the turn in degrees about X, then Y, then Z. It starts at 0.
- **Flip Direction**, under **More**, reverses the plane's normal, so the plane faces the other way.
- **Name**, under **More**, is the name shown in the Planes tab. Leave it empty and the plane gets a name of its own, such as **Construction Plane 1**.

A Sketch on a Construction Plane follows the plane if you change it later: open it from the [History](../../02-concepts/features-and-history/index.md) and change **Move** or **Rotate (°)**.

> [!TIP]
> With a keyboard, press **P** to open Construction Plane when no sketch is being edited.

## Common problems

- **Apply stays greyed out:** pick a plane or a face first.
- **"Selected face is not flat. Only planar faces are supported.":** a curved face can't be a reference. Pick a flat face or a plane.
- **"The face this plane was on no longer exists. Pick a face or a plane.":** an earlier change removed the face the plane was placed from. Edit the plane from the History and pick a new reference.
- **The plane is on the wrong side of the face:** use **Flip Direction** under **More**.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set a value, click it and type the number; there is no numpad.
