---
title: Measure
description: Read the length, area, distance, angle or volume of what you select.
icon: 📐
pro: false
featurebase_id: "2800922"
---

# Measure

Measure is always on. Select something on a solid and a small readout at the bottom right of the screen shows its size. There is no Tool to open and nothing to apply.

## When to use it

Use Measure to check a part against what you meant to make: how long an edge is, how big a hole is, the angle between two faces, or how much material a solid has. To set a size that the model must keep, use a [Constraint](../../02-concepts/constraints/index.md) or a [Parameter](../../02-concepts/parameters/index.md) instead; Measure only reads.

## Measure something

1. With no Tool open, tap an edge of a solid with the Pencil. The edge is highlighted, and the readout shows its **Length**. A round edge, such as a hole's, also shows its **Diameter**. An arc that isn't a full circle shows its **Radius** instead.

   ![An edge of a hole picked, with its Length and Diameter](images/measure-01-edge.png)

2. Tap a face instead (tap the edge again to deselect it first). The readout shows its **Area** and its **Perimeter**, the length all the way around it.

   ![A face picked, with its Area and Perimeter](images/measure-02-face.png)

3. Tap a second face. The readout now measures between the two. For faces that are not parallel it shows the **Angle** between them.

   ![Two faces picked, with the Angle between them](images/measure-03-two-faces.png)

4. To measure a whole solid, open the Document tree with the layers button at the top right, open its **Solids** tab and tap the solid. The readout shows its **Volume** and its surface **Area**.

   ![A solid picked in the tree, with its Volume and Area](images/measure-04-solid.png)

Tap empty space to clear the selection and the readout goes away.

## What it can measure

| You pick | The readout shows |
|---|---|
| One edge | **Length**, and **Diameter** or **Radius** for a round edge |
| One face | **Area** and **Perimeter** |
| Two edges or two faces that are parallel | **Distance**, with **ΔX**, **ΔY** and **ΔZ**, how far apart they are along each axis |
| Two edges or two faces that are not parallel | **Angle** |
| An edge and a face | **Distance**, with **ΔX**, **ΔY** and **ΔZ** |
| One solid in the tree | **Volume** and **Area** |

The two things you pick can be on different solids. Values use the Document's units, which you can change in [Settings](../../08-app/settings/index.md).

## Options

Measure has no options. The readout sits in the bottom right corner and can't be tapped.

## Common problems

- **No readout appears:** it only shows for one or two picks (an edge, a face, two of the same, or an edge and a face). Three picks show nothing. Tap empty space and start again.
- **The readout disappeared while I was working:** it hides while a sketch or a modeling Tool is open. Close it and select again.
- **Nothing shows for a hidden solid:** picks on a solid you have hidden don't count. Show it first.

> [!NOTE]
> **On Mac:** click wherever this page says tap.
