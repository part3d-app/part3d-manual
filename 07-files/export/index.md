---
title: Export and Send to Slicer
description: Save your solids as STL, STEP or OBJ files, or send them to your slicer for printing.
icon: 📤
pro: false
featurebase_id: "8059779"
---

# Export and Send to Slicer

Export writes your solids to a file another program can open. Send to Slicer sends them straight to a slicer on your computer, for 3D printing.

> [!IMPORTANT]
> **Pro:** STL at the **Coarse** resolution is free. The **Medium** and **Fine** resolutions, and the **STEP** and **OBJ** formats, are part of Part3D Pro. Choosing one without Pro opens the Pro plans. Their cards and options show a star.

## When to use it

Use Export to hand a part to a 3D printer's software (STL), another CAD program (STEP, which keeps true curves), or a rendering app (OBJ). Use Send to Slicer when the slicer runs on a computer on the same network and you don't want to move files by hand.

## Export a file

1. In the toolbar, tap **Export File**, the arrow going out of a tray.

   ![The Export File button in the toolbar](images/export-01-export-file.png)

2. In the **Export** dialog, pick a **Format**: **STL**, **STEP** or **OBJ**.

   ![The Export dialog on STL](images/export-02-dialog.png)

3. Set the options for that format (below). Under **Bodies**, check that the solids you want are on.

4. Tap **Export STL...** (or STEP, or OBJ). On iPad, the share sheet opens so you can save the file to Files, send it by AirDrop or open it in another app. On Mac, choose where to save it. The file is named after the Document.

An STL export shows a progress box; the other formats show a short message at the top, and **STEP file exported successfully.** when done. If you cancel, you see **Export cancelled.**

## Formats

| Format | Good for | What it stores | Pro |
|---|---|---|---|
| **STL** | 3D printing and slicers | A mesh of triangles | Coarse is free |
| **STEP** | CAD exchange, keeps true curves | The exact geometry, with names and colors | Yes |
| **OBJ** | Rendering and 3D apps | A mesh of triangles | Yes |

## Options

![The STEP options: only Units](images/export-03-step.png)

- **Resolution** (STL and OBJ) sets how finely curves are cut into triangles: **Coarse**, **Medium** or **Fine**. A finer mesh follows curves more closely and makes a bigger file. Without Pro, only **Coarse** can be chosen. With Pro, it starts on **Medium**.
- **Units** is **mm** or **in**, and starts as the Document's unit (the row tells you, for example **Document is in mm**). The file is written in the unit you pick.
- **Encoding** (STL only) is **Binary**, which is smaller, or **ASCII**, which is text. Most slicers read both; use **Binary** unless a program asks for ASCII.
- **Bodies** lists your solids as chips. Tap a chip to put that solid in the file or leave it out. **All** and **None** switch every solid at once. The bottom of the dialog counts the bodies that will be written. The dialog starts with the solids you have selected, or, if none are selected, every solid that is shown. Hidden solids are left out unless you turn them on.

STEP has no Resolution, because it keeps the exact shape.

Faces as flat drawings are a separate export: see [Face to SVG](../../05-modeling/face-to-svg/index.md).

## Send to Slicer

Send to Slicer uses a small app on your computer, **Part3D Bridge**, which receives the model and hands it to your slicer. You pair your iPad or Mac with a Bridge once, then send as often as you like.

1. Install Part3D Bridge on your computer, from **part3d.app/bridge**, and start it. Your iPad or Mac and the computer must be on the same network.
2. In the toolbar, tap **Send to Slicer**.

   ![The Send to Slicer button in the toolbar](images/export-04-slicer-button.png)

3. The first time, the dialog says **No paired devices**. Tap **+ Add New Bridge**. Part3D scans for Bridges on your network (**Scanning for bridges on your network...**). Tap yours under **Select a bridge to pair with your device**. You see **Successfully paired with** and its name.

   ![The Send to Slicer dialog before any Bridge is paired](images/export-05-slicer-dialog.png)

4. Under **Paired Devices**, tap the Bridge to send. Each one shows **Online** or **Offline**. A progress box shows the export and the upload; tap **Cancel** to stop. When it is done, the model is in the slicer on your computer.

To forget a Bridge, tap the trash icon on its row (**Remove bridge**).

Send to Slicer sends every solid in the Document, as an STL. Part3D chooses the resolution for you: **Fine** with Pro, **Coarse** without.

## Common problems

- **Export opens the Pro plans:** you chose STEP, OBJ, or a resolution above **Coarse** without Pro. Pick STL and **Coarse**, or [become Pro](../../08-app/pro/index.md).
- **The Export button is greyed out:** no body is on. Turn at least one chip on, or tap **All**.
- **Failed to export STEP file.** (or STL, OBJ): the file couldn't be made or saved. Try again, or try another place to save it.
- **The model has the wrong size in the other program:** check **Units** in the Export dialog, and the units the other program expects.
- **The Bridge shows Offline, or Part3D says "Couldn't reach the Bridge. Check that it's running and on the same network.":** start Part3D Bridge, and check both devices are on the same network.
- **"This Part3D Bridge is out of date.":** the Bridge shows **Update required**. Install the latest version from part3d.app/bridge.
- **"The Bridge no longer accepts this device. Pair it again.":** remove the Bridge and add it again with **+ Add New Bridge**.
- **"The model is too large to send (over 50 MB).":** use Export instead, and open the STL in your slicer.

> [!NOTE]
> **On Mac:** click wherever this page says tap. Export asks where to save the file in a save window.
