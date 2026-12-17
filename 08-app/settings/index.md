---
title: Settings
description: Every setting in the Editor, what it changes, and its default.
icon: ⚙️
pro: false
featurebase_id: "6787168"
---

# Settings

Settings change how the Editor looks, moves and measures. Nothing here changes your model's shape. Open Settings from the Editor's toolbar.

![The Open Settings button in the toolbar](images/settings-01-open.png)

Tap **Open Settings** (the gear icon). The dialog has six tabs: **Document**, **General**, **View**, **Sketch**, **Model** and **Shortcuts**. It opens on **View**. Tap the **×** or outside the dialog to close it.

Most settings belong to you, not to a Document: they stay the same in every Document and in every window. The exception is **Units**, which is saved in the Document. A few switches only apply to the window you have open. Each one is marked below.

## Document

![The Document tab](images/settings-02-document.png)

The group is called **Saved In** followed by the Document's name, because this is the one setting a Document keeps.

- **Units** (**mm** or **in**): the unit the Editor shows and accepts for lengths. The default is **mm**. A new Document, and an older one that has no unit saved, start in millimeters.

Units work per Document. If you switch Bracket to inches, Bracket opens in inches next time, and a Document you leave in millimeters stays in millimeters. There is no setting for a default unit across all Documents.

Part3D always stores lengths in millimeters. Changing **Units** only changes how lengths are shown and typed, so nothing in the model moves or rounds. The change also moves **Snap Step** to the nearest step of the new unit, and the zoom limits in **View** read in the new unit. Changing the unit doesn't mark the Document as unsaved. It is saved the next time you save.

## General

![The General tab](images/settings-02-general.png)

**Subscription**

- **Part3D Pro**: shows your plan. Without Pro it says **Unlock every Pro feature.** and has a **Become Pro** button that opens the store. With Pro it says **Pro is active.** and has a **Manage Subscription** button. See [Part3D Pro](../pro/index.md).

**Dimensions**

- **Circle Dimensions** (**⌀** or **R**): whether a circle's dimension shows its diameter or its radius. Default **⌀**.
- **Decimal Places** (1 to 4): how many decimals a length shows, in millimeters and in decimal inches. Default 2. An example under the row shows the result, such as **12.35 mm**. This only changes what is displayed: the stored value is never rounded.
- **Angle Decimal Places** (1 to 4): the same for angles, such as **12.35°**. Default 2.
- **Number Entry** (**Automatic**, **Keyboard** or **Numpad**): how you type a number into a field. **Keyboard** uses the keyboard, **Numpad** uses Part3D's on-screen numpad. **Automatic**, the default, types on the keyboard when a hardware keyboard is connected, and uses the numpad otherwise. The choice is made each time you open a field, so connecting a keyboard takes effect on the next field.

**Interface**

- **Module Tools As Icons Only**: shows the tools in the sidebar as icons, without their names. Default off.
- **Show Sketches In History**: lists each sketch's steps among the Features in the History tab. Default on.

**Privacy**

- **Share Usage Data**: sends anonymous data about how Part3D is used, to help improve the app. Default on. Turn it off and nothing is sent.

## View

![The View tab](images/settings-02-view.png)

**Colors**

- **Editor Palette** (**Default**, **Graphite**, **Blueprint**, **Light** or **Custom**): the colors of the Editor. Default **Default**.

Pick **Custom** to make your own. Choose **Light** or **Dark** as the base, then change individual colors, grouped as **Canvas** (**Background**, **Minor Grid**, **Major Grid**), **Sketch** (**Geometry**, **Unconstrained**, **Sketch Fill**, **Selection**) and **Solid** (**Solid Face**). **Reset** clears your colors and goes back to the Default palette.

**Viewport**

- **Shaded With Edges**: draws the solids' faces as well as their edges. Default on. Off shows only the edges. It applies to the window you have open.
- **Show Origin Gizmo**: the axes drawn at the origin. Default on.
- **Fit Origin Planes To View**: when you zoom in, the Origin Planes (Top, Front and Right) shrink so they show whole. Default on. Off keeps them a fixed size.

**Movement**

- **Smooth Camera Movement**: view changes stay animated. Default on.
- **Reset View After Sketching**: leaving a sketch turns the camera back to the Isometric view around the solids. Default on.
- **Fit Sketch When Opening**: opening a sketch zooms to what is drawn in it and its dimensions. Default on. Off opens it at a fixed zoom around its origin.
- **Pan Speed** (0.5× to 3×, in steps of 0.25): at 1×, the model stays under the pointer. Default 2×.
- **Zoom Speed** (0.25× to 2×, in steps of 0.25): how fast pinching, scrolling and zoom drags zoom. Default 1×.
- **Closest Zoom**: how much the view shows, top to bottom, zoomed all the way in. It goes from 0.01 mm to 10 mm. Default 1 mm.
- **Farthest Zoom**: how much the view shows, top to bottom, zoomed all the way out. It goes from 500 mm to 100 m. Default 2 m (2000 mm). In inches these read in inches and feet.

**Behavior**

- **Lock Orbit**: stops the camera from orbiting. Default off. It applies to the window you have open, and is the same as the **Lock Camera** button in the view controls.
- **Projection** (**Perspective** or **Orthographic**): how the 3D view is drawn. Default **Orthographic**. While a sketch is open the row is greyed out, with the note **Sketches always use orthographic.**
- **Field Of View**: the perspective camera's field of view, 20° to 90° in steps of 5. Default 45°. Greyed out with **Only applies to Perspective.** while the projection is orthographic.

## Sketch

![The Sketch tab](images/settings-02-sketch.png)

**Grid**

- **Show Grid**: the grid under a sketch. Default on.
- **Snap To Grid**: drags in a sketch round to the grid. Default off. It applies to the window you have open, and starts off again whenever a Document opens.
- **Snap Step**: the distance snapping rounds to. In millimeters the choices are 0.1, 1, 5 and 10. In inches they are 1/16", 1/8", 1/4", 1/2" and 1". Default 1 mm.

**Drawing**

- **Auto Constraints**: adds constraints as you draw. Default on.
- **Auto Dimensions**: adds dimensions as you draw. Default off.
- **Arc Direction** (**Counter-clockwise** or **Clockwise**): which way the Arc Tool turns from where the drag starts to where it ends, which decides the side the arc bulges to. Default **Counter-clockwise**.

**Snap Step**, **Snap To Grid**, **Auto Constraints** and **Auto Dimensions** apply to the window you have open and are not kept with your other settings.

## Model

![The Model tab](images/settings-02-model.png)

**Tools**

- **Project From Part** (**Edges** or **Faces**): what the sketch Tool **Project from Solid** takes from a solid. Default **Edges**. See [Project from Solid](../../04-sketching/project-from-solid/index.md).

## Shortcuts

The **Shortcuts** tab lists every keyboard shortcut. See [Keyboard Shortcuts](../keyboard-shortcuts/index.md).

## Common problems

- **Projection or Field Of View is greyed out:** a sketch is open, and sketches are always orthographic. Finish the sketch to change them. Field Of View only matters in Perspective.
- **Snap To Grid is off again in a new Document:** it starts off every time a Document opens.
- **Lengths show fewer decimals than you typed:** **Decimal Places** only rounds what is displayed. The Document keeps what you typed.
- **A Document opens in millimeters when you expected inches:** **Units** is saved per Document. Open it and choose **in** under **Document**.
- **Zoom stops before you reach the part:** raise or lower **Closest Zoom** and **Farthest Zoom**.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set a number, click the field and type it; there is no numpad.
