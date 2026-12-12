# Notes for an AI coding assistant

If you use an AI coding assistant (Claude Code or similar) to write the animations, point it at
this file first. It says where to start, the rules of the drawings, the steps and the checks. A
person can follow it too.

## What you are making

- **Clips** are Manim Community scenes (`pip install manim`, 0.19 or later; no LaTeX). One
  scene is one slide's animation. Each `self.next_section("...")` starts a step, and a step is
  what one key press plays.
- **The deck** is `deck/index.html`: one HTML file, no build. It plays each step's video
  and holds on its last frame until the next press.
- **`render_steps.py`** turns a scene into the files the deck wants.

```bash
cd scenes
python render_steps.py my_scene.py MyScene ../deck/steps/my_scene --draft   # 720p, 15 fps
python render_steps.py my_scene.py MyScene ../deck/steps/my_scene           # 1080p, 30 fps
```

A look is a colour scheme and a drawing style (see [LOOKS.md](LOOKS.md)), chosen with `TALK_LOOK`
(plotter, blueprint, explainer, chalkboard) or `TALK_PALETTE` and `TALK_STYLE`. A named look's
clips go in `deck/steps-<look>/`. Never name a colour or a font in a scene, and draw boxes,
ovals and shading with `outline()`, `stage_box()`, `oval()` and `hatch()` from `schematic`, so the
scene renders in every look. For a scene in Manim's own style (filled shapes, LaTeX, the 3-D
camera) start from `style_classic.py` and give its slide `data-look="classic"`.

```bash
TALK_LOOK=blueprint python render_steps.py my_scene.py MyScene ../deck/steps-blueprint/my_scene
```

Then add a `<section id="my_scene" class="clipslide">` (copy one from the template) and list the
steps under that id in `STEPS` in the deck's script.

## Start from an example

Do not start from a blank scene. Find the nearest example and change it.

| The request is about | Start from |
|---|---|
| a pipeline, stages, what is cached, what runs again | `example_schematic.py` |
| how long things take | `example_more.py`, `ExampleTimeline` |
| a curve or a measurement | `example_scene.py` |
| chunks, tiles, a viewer, what is computed where you look | `example_more.py`, `ExampleViewer` |
| a 3-D volume, blocks of it | `example_more.py`, `ExampleVolume`, `ExampleSolid` |
| registration, alignment, a deformation | `example_deform.py` (drawn, on an image, on a volume) |
| a search, a score map | `example_extra.py`, `ExampleSearch` |
| a stack of slices and a number per slice | `example_extra.py`, `ExampleScroll` |
| zooming in | `example_extra.py`, `ExampleZoom` |
| turning a volume | `example_extra.py`, `ExampleTurn` |
| buttons, a slider, something to play with | the `pick`, `slide` and `prisms` slides in the deck |

Import the helpers; do not restate colours or fonts in a scene.

```python
from plot_look import *      # BG FG MUTED HAIR FIXED MOVING, name(), number(), frame(), axis()
from schematic import *      # stage_box, link, vector, chain, picture_frame, hatch, oval, counter
from graphs import *         # TimeAxis, bar, bar_label
from solids import *         # box, block_lines, front_face, near_faces, volume_box, box_hatch
from pictures import *       # tissue, nuclei, render, field, warped, moved, unit, two_colour, outlines, coarse
```

## Rules of the drawings

These hold in every look. The look supplies the colours, fonts, ground and corners.

1. Use the look's colours by name: `FG` for lines and lettering, `MUTED` for what is secondary,
   `ACCENT` for what is active now. Never pick a colour to make one thing stand out.
2. Image data keeps its own colours: one image magenta (`FIXED`), the other green (`MOVING`),
   white where they agree.
3. Shading comes from `hatch()` and `oval_hatch()`: hatching or a fill, as the style decides.
4. Two line weights: 3 for boxes, arrows and frames; 1.5 for ticks, hatching and grid lines.
5. Two arrows: `link()` (solid narrow head) between boxes, `vector()` (thin, open head, dark edge)
   for displacements over image data. Arrows grow from the tail, go faint, stay put while the
   data moves, then fade out, all in one press.
6. Lettering: `name()` for names and titles, `number()` for numbers, units and captions.
7. Curves are runs of straight strokes. Dashes are runs of the shape's own points.
8. 3-D with image data is the oblique view in `solids.py`. Manim's 3-D camera is for scenes in
   its own style (`style_classic.py`).
9. Leave the top fifth of the frame empty. The slide's title and caption go there.

## What the marks mean

Use these and nothing else for the same ideas.

| Mark | Means |
|---|---|
| dashed outline | asked for, or the thing that moves |
| solid outline | the thing that stays |
| hatching being drawn | being computed now |
| a picture | computed |
| untouched while its neighbours change | kept, not computed again |
| "ran 2 times" | how often a stage has run |
| thick rectangle | what is being looked at |
| thin grey grid | chunks or blocks |

## How to build a clip

1. **Write the spoken line for each step first.** One idea per step. If a step needs two
   sentences, it is two steps.
2. **Pace each step to its line**, about 2.5 words a second. End each step on a 0.5 to 0.8 s
   hold. No pause inside a step.
3. **Before the first press the frame must not be empty.** Add what stands there throughout
   before the first `next_section`.
4. **Compute, then draw.** Run the real algorithm (or a made-up one from `pictures.py`) ahead of
   the animation, keep the results as arrays, and show them. Do not draw something to look right.
5. **Anything that redraws per frame** steps with `self.wait(1 / 15)` in a loop, so it runs at
   the same pace at 15 and 30 fps.
6. **Pictures first, lines last,** so edges sit on top of data. When a picture fades in, add it
   under the lines and animate its opacity; `FadeIn` puts it on top and the lines blink.
7. **Label every number and show it once.** If arrows are drawn longer than they are, say by
   how much on the frame.
8. **Draft, look, then render.** Render with `--draft`, open the last frame of every step
   (`step_NN.png`), fix overlaps and anything cut off at the edges, and only then render at
   1080p.

## Words

- Few. If the picture says it, leave the caption empty (`says: ''`).
- Plain. Say what happens, in the order it happens. No "X, but Y", no tallies ("2 more to go"),
  no titles that are all the same shape.
- A newcomer should be able to follow every frame.

## Slides without a clip

The template has one of each: lines that appear one per press (`class="frag"`), two big numbers,
a table, labelled rows, a movie, buttons, a slider, a canvas. Copy the section and change the
text. The progress bar along the bottom is optional per slide: a slide with `class="progress"` keeps it
on screen, and dragging it scrolls through the clip. Add it where the speaker may want to go back
over part of a clip; leave it off elsewhere.

## Checks before you say it is done

- Every step's last frame looked at, at the final resolution.
- Nothing within 0.3 units of the frame's edge.
- No colour outside image data.
- The deck's script still parses (`node --check` on the script block).
- You have said plainly what you did not check, for example that you did not open the deck in a
  browser.

## Requests that work

People get good results by asking like this. If a request is vaguer, ask for the missing piece
or pick the nearest example and say which.

- "Make a clip that shows [what happens], one step per press. Start from
  [example]. Draft at low resolution first."
- "The audience does not know [the system]. Each step should say what is happening in a few
  words."
- "Show how many times each stage runs."
- "Show the arrows first, then apply them. Label the arrow scale."
- "Use made-up data from `pictures.py`."
- "This is confusing: [what]. Fix that and nothing else."
- "Too many words. Cut the captions to what the picture does not already say."
