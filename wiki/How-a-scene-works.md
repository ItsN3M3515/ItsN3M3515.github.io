# How a scene works

Every scene page uses the same two files, `assets/scene.js` and `assets/scene.css`. The page itself only holds its drawings, texts and numbers.

## Player

- A step stays open for as long as its text takes to read: 2 seconds for the drawing, then 238 words per minute.
- Pause, the arrow keys and the space bar work on every page.
- Clicking a machine pauses the scene and shows its details. Escape closes them.
- With reduced motion turned on in the system, nothing moves and the scene starts paused.
- Without JavaScript, every step is listed below the drawing.

`scene.js` writes the step number to `data-step`. The stylesheet does the rest, so a new scene needs new HTML and a few CSS rules, not new JavaScript.

## Drawings

A shape means the same on every page.

| Shape | Meaning |
| --- | --- |
| Thin line | Time |
| Thick bar | A duration, or an amount with its number beside it |
| Upright mark | A moment, or the result of a check |
| Blocks | Data |
| Rising line | A count |
| Green | Passed or powered |
| Amber | Failed or refused |
