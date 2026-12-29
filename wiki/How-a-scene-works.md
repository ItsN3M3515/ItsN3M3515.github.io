# How a scene works

Every scene page uses the same player, `assets/scene.js`, and the same shared stylesheets. The page itself only holds its drawings, texts and numbers.

| File in `assets/` | What it does |
| --- | --- |
| `site.css` | Colours, text, links and buttons |
| `scene.css` | Tabs, steps and text panels |
| `stage.css` | The machines and the wires between them |
| `closeups.css` | The shapes of the drawing beside each text |
| `animations.css` | Every animation, by name |
| `scene-<page>.css` | What happens in each step of that page |

## Player

- A step stays open for as long as its text takes to read: 2 seconds for the drawing, then 238 words per minute.
- Pause, the arrow keys and the space bar work on every page.
- Clicking a machine pauses the scene and shows its details. Escape closes them.
- With reduced motion turned on in the system, nothing moves and the scene starts paused.
- Without JavaScript, every step is listed below the drawing.

`scene.js` writes the step number to `data-step`. The stylesheets do the rest, so a new scene needs new HTML and one small stylesheet of its own, not new JavaScript.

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
