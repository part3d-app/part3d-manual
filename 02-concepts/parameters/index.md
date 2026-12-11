---
title: Parameters
description: Name a value once, use it in dimensions and Features, and work Parameters out from other Parameters.
icon: 🔣
pro: false
featurebase_id: "2905113"
---

# Parameters

A **Parameter** is a value with a name, such as `wall = 2` or `width = 60`. Give a dimension or a Feature's field a Parameter instead of a number, and it takes the Parameter's value. Change the Parameter, and everything that uses it changes too: the Sketch, every Feature built from it, and the model.

Use them for the sizes that matter to the design, the ones you'll want to change later: a wall thickness, a screw's diameter, the width of a box.

## The Parameters panel

Tap the **braces button** in the toolbar, beside View History, to open the **Parameters** panel. It lists the Document's Parameters, grouped by kind, with each one's name and value. Type in **Filter by name...** to find one in a long list.

To add one, tap **Add Parameter**, then:

1. Pick its kind: **Length**, **Angle** or **Number**.
2. Type a name, or keep the one it suggests, such as `length_1`.
3. Type its value, and tap **Create**.

Lengths are in millimeters and angles in degrees. A Number has no unit: use it for a count or a scale factor. A Parameter's kind can't change once it's made, and a field only offers Parameters of its own kind: a hole's diameter offers Lengths, a revolution's angle offers Angles.

To change a Parameter, tap its name to rename it, or its value to type a new one. Renaming is safe: everything that uses it keeps using it under the new name.

## Using a Parameter

Number fields have a **braces button** at their end, in a sketch's dimensions and in a Feature's panel. Tap it to:

- **Pick a Parameter**: the field takes its value, and follows it from now on.
- **Promote To Parameter**: make a new Parameter from the field's current value and use it here. The quickest way to make one: set a dimension to 60, promote it, then rename the new Parameter to `width`.
- **Unlink**: go back to a plain number. The field keeps the value it had.

On a keyboard, you can also type `$` in a dimension's value: a list of Parameters shows, filtered as you type the name. Pick one with the arrow keys and Return, or tap it.

To see what uses a Parameter, tap the number at the end of its row in the panel: that's how many places use it. The row opens and lists each dimension, Feature field and other Parameter that takes its value.

## Parameters made from other Parameters

A Parameter's value can be an **equation** over other Parameters, instead of a number. Type it as its value:

| Parameter | Value | Works out to |
|---|---|---|
| `width` | `60` | 60 |
| `wall` | `2` | 2 |
| `inner` | `width - 2 * wall` | 56 |
| `half` | `inner / 2` | 28 |

Change `width` to 80, and `inner` becomes 76 and `half` 38. Everything that uses any of them follows. In the panel, a value worked out from an equation shows in *italics*, and holding the pointer over it shows the equation.

What an equation can use:

- Numbers, such as `2` or `0.5`
- The names of other Parameters, as they're written in the panel. Upper or lower case doesn't matter
- `+`, `-`, `*` and `/`, and parentheses: `(width - wall) / 2`
- A minus in front of a value: `-offset`

A name made only of letters, numbers and `_`, starting with a letter, is typed as it is: `wall_2`. A name with spaces or other characters goes in braces: `{wall thickness} * 2`. While typing, `$` lists the Parameters to pick from, and writes the name the right way for you.

Kinds can mix: a Number can scale a Length, as in `width * scale`.

Part3D refuses an equation that can't work out, and says why:

- A name that no Parameter has
- A Parameter that uses itself, directly or through others: `a = b + 1` and `b = a * 2`
- A division by zero
- A typo, such as `width * * 2`

### Equations in a dimension

You can type an equation straight into a dimension's value too, such as `width / 2`. It's worked out when you apply it, and the dimension keeps the **number**: it won't follow `width` later. For a dimension that should always be half of `width`, make a Parameter `half = width / 2` and pick it in the dimension.

A Feature's field takes a number or a Parameter, not an equation: make a Parameter for the equation and pick it there.

## Deleting a Parameter

Tap the number at the end of its row in the panel, then **Delete Parameter**. If anything uses it, Part3D says how many places, and **Delete and Keep Values** turns each of them into a plain number with the value it had, so the model doesn't move.

## What's next

- [Constraints](../constraints/index.md) explains the dimensions that Parameters drive.
- [Features and the History](../features-and-history/index.md) explains how a changed value flows through the model.
