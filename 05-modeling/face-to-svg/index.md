---
title: Face to SVG
description: Save the outline of a flat face as an SVG file for laser cutting, CNC or drawings.
icon: 📐
pro: true
featurebase_id: "8323516"
---

# Face to SVG

> [!IMPORTANT]
> **Pro:** Face to SVG is part of Part3D Pro.

Face to SVG saves the outline of one flat face of a solid as an SVG file, a drawing format that laser cutters, CNC software and vector editors open. Unlike most Tools it adds no Feature to the History: it only exports a file, and the Document doesn't change.

## When to use it

Use Face to SVG to get a flat shape out of your model: the profile of a plate to laser cut, a template to print, or a face to trace in a drawing. To trace an SVG inside a Sketch, see [Import SVG](../../04-sketching/import-svg/index.md). To export the whole solid instead, see [Export](../../07-files/export/index.md).

## Export a face

1. In the sidebar, tap the wrench icon to show the Tools tab, then tap **Face to SVG**.

   ![The Face to SVG Tool in the sidebar](images/face-to-svg-01-open-tool.png)

2. The **Face to SVG** panel opens and asks you to **Select A Face**. With the Pencil, tap the flat face to export. The field changes to **1 Face**. Only one face is used: tapping another replaces the first.

   ![The face to tap](images/face-to-svg-02-select-face.png)

3. The panel shows a **Preview** of the face's outline. Use the **−** and **+** buttons to zoom, and **Fit** to scale the drawing back to fill the preview.

   ![The preview of the face's outline](images/face-to-svg-03-preview.png)

4. Tap **Apply**. The file is named `face_export_` followed by the date and time. On iPad, the share sheet opens so you can save it to Files, AirDrop it or send it to another app. On Mac, a save panel opens where you choose the name and the place.

   ![Apply, which exports the SVG](images/face-to-svg-04-apply.png)

## Options

Face to SVG has one choice to make: the face. Tap the field's **×** to pick another. **Apply** stays greyed out until the preview shows an outline.

## Common problems

- **Apply stays greyed out:** pick a face first, and wait for the **Preview** to appear.
- **"Selected face is not flat. Only planar faces are supported.":** the face is curved. Pick a flat face.
- **No file appears after Apply:** on Mac, **Cancel** in the save panel exports nothing. Tap **Apply** again and choose a place.

> [!NOTE]
> **On Mac:** click wherever this page says tap. **Apply** opens a save panel instead of the share sheet.
