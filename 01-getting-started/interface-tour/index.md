---
title: Interface Tour
description: What each part of the Editor is for, and where to find things.
icon: 🗺️
pro: false
featurebase_id: "4114100"
---

# Interface Tour

The Editor is where you build a Document. Your model is in the middle, and the controls sit around it.

![The Editor with its five areas numbered](images/interface-tour-01-overview.png)

1. **Toolbar:** the Document itself: save, export, undo, settings.
2. **Parameters:** named values you can reuse across the model.
3. **View History:** the Document's planes, sketches, solids and Features.
4. **Sidebar:** the Tools you build with.
5. **View controls:** how you look at the model.

## Toolbar

From left to right:

- **Back to Gallery** closes the Document and shows all your Documents.
- **The Document's name:** tap it to rename the Document.
- **Save Document**
- **Send to Slicer** opens your model in a 3D printing app.
- **Export File** and **Import File** (importing needs Pro).
- **Undo** and **Redo**
- **Copy** and **Paste**, for sketches.
- **Open Settings**, for units, appearance and keyboard shortcuts.
- **Show Help** opens this manual.

A **Rebuild All** button (a wrench) joins them only when something in the Document needs attention.

## Sidebar

The sidebar has two tabs. The pencil shows **Features**: Create Sketch, and what makes and finishes solids, such as Extrude and Fillet. The wrench shows **Tools**: what moves, copies, combines and drills solids, such as Transform, Boolean and Hole.

![The wrench, which shows the Tools tab](images/interface-tour-02-tools-tab.png)

A greyed-out Tool has nothing to work on yet. Extrude, for example, needs a sketch first. A star marks a Tool that needs Pro.

Tap the small arrow at the bottom of the sidebar to fold it to icons and make room for your model.

## Panels

When you open a Tool, its panel appears on the right. It asks what to work on, shows the Tool's settings, and ends with **Cancel** and **Apply**. Nothing is added to your Document until you tap **Apply**.

![The Hole panel](images/interface-tour-03-panel.png)

## Planes, Sketches, Solids and History

Tap **View History** (the layers icon) to see what the Document is made of. It has four tabs:

![Going through the four tabs](images/interface-tour-document-tree.gif)

- **Planes:** the Origin Planes and your Construction Planes.
- **Sketches:** every sketch, and the Feature that uses it.
- **Solids:** your solids and Groups. Tap the eye to hide or show one.
- **History:** your Features in the order you added them. Tap one, then **Edit**, to change it. See [Features and the History](../../02-concepts/features-and-history/index.md).

## View controls

The bar at the bottom changes how you see the model, never the model itself. From left to right: the view selector, **Fit to View**, **Snap To Grid**, the origin gizmo, and **Lock Camera**. [Navigating](../../03-navigating/navigating/index.md) explains how to move around.

> [!TIP]
> Lost sight of your model? Tap **Fit to View** to bring everything back on screen.

## While you edit a sketch

Opening a sketch changes the controls around it. The sidebar shows the drawing Tools, and the sketch bar appears at the top with **Discard** and **Finish Sketch**. The file buttons in the toolbar come back when you finish.

![Finish Sketch in the sketch bar](images/interface-tour-04-sketch.png)

## What's next

- [Getting Started](../getting-started/index.md) builds a first part, step by step.
- [Navigating](../../03-navigating/navigating/index.md) covers turning, panning and zooming.

> [!NOTE]
> **On Mac:** the same areas are in the same places; click wherever this page says tap. Save, Undo and Redo are in the menu bar too.
