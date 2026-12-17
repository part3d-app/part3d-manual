---
title: Keyboard Shortcuts
description: Every keyboard shortcut in Part3D, by area, on Mac and on iPad with a keyboard.
icon: ⌨️
pro: false
featurebase_id: "1119203"
---

# Keyboard Shortcuts

Part3D works fully with touch, the Pencil or a mouse. A keyboard makes the common steps faster: a letter opens a Tool, and a few ⌘ keys save, undo and copy.

On a Mac the shortcuts also appear next to their items in the menu bar, in the **Model** and **Sketch** menus. On an iPad with a keyboard, hold **⌘** to see the list.

![The Shortcuts tab of Settings](images/keyboard-shortcuts-01-tab.png)

To see them inside the Editor, press **?** (Shift and /), or open **Settings** and tap the **Shortcuts** tab. The list is read only: you can't change a key.

## How the letters work

The Tools' letters have no modifier: press **E** and Extrude opens, press **E** again and it closes. Three rules decide when they work:

- They wait while you type in a text field, so a letter types the letter.
- With **no sketch open**, a letter opens a modeling Tool.
- **While a sketch is open**, the same letters open sketch Tools instead. **E** is Extrude in a Document and Ellipse in a sketch. The modeling letters wait until you finish the sketch.

A Tool that needs Pro asks for Pro when you press its letter, as tapping it does. See [Part3D Pro](../pro/index.md).

## Global

These work everywhere, even while you type in a dialog.

| Action | Mac | iPad keyboard |
|---|---|---|
| Save | ⌘S | ⌘S |
| Undo | ⌘Z | ⌘Z |
| Redo | ⇧⌘Z | ⇧⌘Z |
| Copy | ⌘C | ⌘C |
| Paste | ⌘V | ⌘V |

**Copy** and **Paste** copy sketch geometry. In a text field they copy and paste its text, together with **⌘X** (Cut) and **⌘A** (Select All).

## Interface

| Action | Key |
|---|---|
| Cancel: close the open Tool, or the open sketch Tool's step, without applying | Esc |
| Show Keyboard Shortcuts | ? |

Esc also closes dialogs such as Settings.

## Modeling

Active when no sketch is open.

| Tool | Key |
|---|---|
| Group the solids picked in the Document tree | ⌘G |
| Create Sketch | S |
| Extrude | E |
| Extrude (Cut) | X |
| Revolution | R |
| Fillet | F |
| Chamfer | C |
| Shell | H |
| Transform | T |
| Clone | D |
| Boolean | B |
| Hole | O |
| Construction Plane | P |
| Thread | W |

Extrude (Cut) opens Extrude with its result set to cut. Loft, Sweep, Mirror, the arrays, Split Body, Push Face, Offset Face and Face to SVG have no letter.

## Sketching

Active while you edit a sketch.

**Drawing Tools**

| Tool | Key |
|---|---|
| Line | L |
| Rectangle | R |
| Polygon | G |
| Circle | C |
| Ellipse | E |
| Arc | A |
| Point | P |

Spline, Text, Slot, the arrays, Mirror, Trim, Fillet, Offset and Project have no letter.

**Acting on the selection.** With sketch geometry selected and no Tool open, these keys add a constraint or change the selection:

| Action | Key |
|---|---|
| Horizontal | H |
| Vertical | V |
| Equal | = |
| Tangent | T |
| Parallel | B |
| Construction | Q |

![The Sketching and Modeling groups of the Shortcuts tab](images/keyboard-shortcuts-02-scrolled.png)

**Editing**

| Action | Key |
|---|---|
| Delete the selection | Backspace or Delete (⌫ or ⌦) |
| Apply Step: the blue button of the open Tool's step bar | Return |
| Cancel the Tool, or its last step | Esc |

Delete works when no Tool is open.

## The app

These belong to the app, not the Editor.

| Action | Mac | iPad keyboard |
|---|---|---|
| New Document | ⌘N | ⌘N |
| Open a Document | ⌘O | ⌘O |
| Close the Document | The window's own Close | ⌘W |
| Show Gallery | ⇧⌘1 | none |

## Common problems

- **A letter does nothing:** a text field has the keyboard (press Esc or tap away), or you are in a sketch and the letter belongs to a modeling Tool, or the other way round.
- **The wrong Tool opens:** several letters are shared. **C** is Chamfer in a Document and Circle in a sketch.
- **A Tool opens the store instead:** it needs Pro.
- **A key shows in a menu but is greyed out:** its Tool has nothing to work on yet, or no sketch is open.

> [!NOTE]
> **On Mac:** press the shortcut with the Editor window in front. **On iPad:** the shortcuts need a hardware keyboard.
