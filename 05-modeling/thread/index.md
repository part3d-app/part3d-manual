---
title: Thread
description: Cut an internal screw thread into a solid at the sketch points you choose.
icon: 🔩
pro: false
featurebase_id: "5269014"
---

# Thread

> [!WARNING]
> **Experimental:** Thread is heavy for the app to compute and still experimental. It can slow the app down or fail, so save your Document before you use it. The first time you open the Tool, it shows a warning that you must accept.

Thread cuts a threaded hole, the kind a screw or bolt turns into, at each sketch point you pick, and adds a Thread Feature to the History. You don't drill a hole first: Thread drills the hole and cuts the thread in it.

![A block with a threaded hole](images/thread-06-result.png)

## When to use it

Use Thread for a part that a screw or bolt will turn into, when a plain hole is not enough. For a smooth hole, use [Hole](../hole/index.md). Threads take longer to build than plain holes, so use them only where the part needs them.

Like Hole, Thread needs a solid and a sketch with at least one point, ideally a sketch on the face you want to thread.

## Create a Thread

1. In the sidebar, tap the wrench icon to show the **Tools** tab, then tap **Thread**. It is greyed out until the Document has a solid and a sketch.

   ![The Thread Tool in the sidebar](images/thread-01-open-tool.png)

2. The **Thread Tool Warning** opens. Read it, save your work if you need to, then tap **I Understand, Continue**. The app remembers this on your device, so the next time the Tool opens straight to its panel.

   ![The warning and its Continue button](images/thread-02-warning.png)

3. The **Thread** panel opens and asks you to **Select Points**. With the Pencil, tap a sketch point. The field counts them, for example **1 Sketch Point**. A blue arrow at each point shows which way the thread goes, toward the side that has material. Tap the arrow, or tap **Flip All**, to turn it around.

   ![A sketch point picked, with its arrow](images/thread-03-select-points.png)

4. Tap the **Nominal Diameter** value to open the numpad, enter `8`, and tap **Set 8 mm**. For the standard metric sizes (3, 4, 5, 6, 8, 10, 12, 16, 20 and 24 mm), the pitch under **More** is set to match.

   ![Setting the Nominal Diameter on the numpad](images/thread-04-set-diameter.png)

5. Tap **More** to see the **Pitch**, **Class**, **Depth** and **Hand**. The defaults suit most threads. Check the preview, then tap **Apply**.

   ![More open, showing the thread's settings](images/thread-05-more.png)

The thread is cut, and the Thread is added to the History.

![A block with a threaded hole](images/thread-06-result.png)

## Options

- **Nominal Diameter** is the size of the screw that fits, such as 8 mm for an M8. It starts at 6 mm.
- **Pitch** (under **More**) is the distance between the crests of the thread. It starts at 1 mm, and follows the Nominal Diameter for standard metric sizes. You can change it afterward.
- **Class** is the thread's tolerance class: **6H** (the default) or **4H**.
- **Depth** is **Through** (the default), which threads the whole way through the solid, or **Blind**, which stops at a **Depth** you set (10 mm to start).
- **Hand** is **Right** (the default) for a thread that tightens clockwise, or **Left**.
- **Flip All** turns every thread around. A negative **Depth** does the same.

To change a Thread later, open it from the [History](../../02-concepts/features-and-history/index.md). To drive a size from a value you can reuse, see [Parameters](../../02-concepts/parameters/index.md).

> [!TIP]
> With a keyboard, press **W** to open Thread when no sketch is being edited.

## Common problems

- **"Nothing to drill at 2 points — Flip them or move them":** those points have no material in the direction their arrow shows. Tap **Flip All**, or move the points onto the solid.
- **"Blind thread requires a positive depth":** with **Depth** set to **Blind**, give the **Depth** a value above zero.
- **"No intersection found. The selected geometry does not intersect with any solid.":** the thread at that point doesn't meet a solid. Move the point onto the solid.
- **Apply stays greyed out:** pick at least one point, and give **Nominal Diameter** and **Pitch** values above zero.
- **The app slows down or the Thread takes a long time:** threads are heavy. Use as few as you can, and add them as the last Features.
- **The Thread shows a warning when you edit it later:** "N of this Feature's points can't be found anymore. Pick them again." The sketch points it used were deleted. Pick the points again.

> [!NOTE]
> **On Mac:** click wherever this page says tap. To set **Nominal Diameter**, click the value and type the number; there is no numpad.
