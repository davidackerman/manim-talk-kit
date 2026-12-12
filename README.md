# manim-talk-kit

A way to put animations into slides. The animations are made with
[Manim](https://www.manim.community/), the Python library behind 3Blue1Brown's videos, and cut
into steps. The deck is one HTML file: it plays one step per key press, so the speaker sets the
pace, and the same file holds ordinary slides and slides with buttons and sliders. How it looks
is a choice: a colour scheme and a drawing style, picked separately, or Manim's own style.

**[Open the example deck](https://davidackerman.github.io/manim-talk-kit/deck/)** (arrow keys or
space; press `l` to change the look).

| | |
|---|---|
| [`scenes/`](scenes/) | The Manim helpers and the example animations. |
| [`deck/`](deck/) | The template deck and the rendered clips it plays. |
| [LOOKS.md](LOOKS.md) | The looks, with pictures and colours, and how to add one. |
| [HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) | How each kind of figure is done, how a clip is timed to what is said, and the deck's controls. |
| [AGENTS.md](AGENTS.md) | Notes to give an AI coding assistant (Claude Code, for one) if you want it to write the animations. |

## How it works

1. An animation is a Manim scene: Python that says what is drawn and what moves. The helpers in
   `scenes/` give every scene the same colours, fonts, arrows and hatching, so a scene only
   says what happens.
2. A scene is cut into steps (`self.next_section`). `render_steps.py` renders each step to a
   short video and saves the frame it ends on.
3. The deck plays one step per key press and holds on that frame until the next press.
4. A progress bar along the bottom edge is optional per slide. It shows how far the clip has
   played, and dragging it scrolls through the clip, forward or back. Give a slide the class
   `progress` to keep it on screen; without it the bar shows only when the pointer is over it.

## Install

```bash
git clone https://github.com/davidackerman/manim-talk-kit
cd manim-talk-kit
pip install -r requirements.txt     # Manim Community and SciPy
```

Manim needs Python 3.9 or later; its own [install page](https://docs.manim.community/en/stable/installation.html)
covers conda and the system libraries some platforms need. No LaTeX is needed: all lettering is
Pango text. The deck needs nothing installed: open `deck/index.html` in a browser.

```bash
cd scenes
python render_steps.py example_scene.py Example ../deck/steps/example --draft   # a quick test render
```

## How this differs from Manim Slides

[Manim Slides](https://github.com/jeertmans/manim-slides) is the established tool for presenting
Manim animations, and it can export to HTML, PowerPoint and PDF. This kit does not use it. Here
the steps are plain Manim sections, rendered by a small script, and played by a deck that is one
hand-editable HTML file, which also holds ordinary slides (text, tables, numbers), slides with
buttons and sliders, and the looks. If you want PowerPoint output or an existing Manim Slides
workflow, use Manim Slides; the helpers in `scenes/` work in any Manim scene.

## Looks

A look has two parts, chosen separately: a **colour scheme** (colours and ground) and a
**drawing style** (how boxes, ovals, shading and lettering are drawn). No scene names a colour,
a font or a way of drawing, so one scene renders in every pairing:

![One scene in four colour schemes and three drawing styles](deck/grid.png)

| Colour scheme | |
|---|---|
| `plotter` | white on black, no other colour |
| `blueprint` | white on blue drafting paper with its grid |
| `explainer` | navy that deepens downward, one teal for what is active; inspired by Adom Industries' explainer videos |
| `chalkboard` | chalk white on a green board, yellow chalk for what is active |

| Drawing style | |
|---|---|
| `plot` | as a pen plotter draws: square outlines, ovals of straight strokes, shading by hatching |
| `solid` | filled round-cornered panels, smooth ovals, shading by a fill |
| `hand` | drawn by hand: outlines that wobble, scribbled shading, hand lettering |

Four pairings have names, and the example deck has every clip in each (`l` goes through them):

| Plotter (plotter, plot) | Blueprint (blueprint, hand) |
|---|---|
| ![White lines on black](looks/plotter.gif) | ![Hand drawing on blue grid paper](looks/blueprint.gif) |
| **Explainer** (explainer, solid) | **Chalkboard** (chalkboard, hand) |
| ![Solid shapes on navy with teal](looks/explainer.gif) | ![Chalk on a green board](looks/chalkboard.gif) |

```bash
cd scenes
sh render_examples.sh explainer      # every example in a named look, into deck/steps-explainer
TALK_PALETTE=chalkboard TALK_STYLE=solid python render_steps.py my_scene.py MyScene ../deck/steps/my_scene
```

Open the deck with `?look=blueprint`, `?look=explainer` or `?look=chalkboard` at the end of the
address. [LOOKS.md](LOOKS.md) has the colours and fonts and how to add a scheme or a style.

### Manim's own style

Nothing ties a clip to these looks. `scenes/style_classic.py` has three scenes written the way
Manim is usually used: filled shapes, smooth curves, its own colours, LaTeX lettering and the
3-D camera. A slide can carry its own look (`<section data-look="classic">`), so one deck can
mix them.

| | | |
|---|---|---|
| ![The area under a curve](looks/gallery/classic_graph.gif) | ![A matrix moving the plane](looks/gallery/classic_transform.gif) | ![A surface in 3-D](looks/gallery/classic_surface.gif) |
| The area under a curve | A matrix moving the plane | A surface, the camera going round it |

These need a LaTeX install; the other scenes do not.

## What the examples show

Each is a slide in the template deck and a scene you can copy. They are shown here in a mix of
the four named looks; every one renders in any colour scheme and drawing style.

| | |
|---|---|
| **A schematic**: stages, arrows, what each produces, how often each ran | **A viewer**: a chunked dataset, a view that pans and zooms, chunks computed where it looks |
| ![A schematic](looks/gallery/schematic.gif) | ![A viewer](looks/gallery/viewer.gif) |
| **A volume**: image data on the front, top and side, stepped through plane by plane | **Blocks**: a slab cut into blocks and pulled apart, the ones being worked on hatched, then drawn as outlines |
| ![A volume](looks/gallery/volume.gif) | ![Blocks](looks/gallery/solid.gif) |
| **A timing graph**: spans of time as hatched bars | **A drawing in place of data**: a dashed outline settling onto a solid one |
| ![A timing graph](looks/gallery/timeline.gif) | ![A drawing in place of data](looks/gallery/drawn.gif) |
| **A deformation on data**: arrows first, then the tissue moves along them, with a number that follows | **A deformation in 3-D**: arrows through the box's projection, then applied |
| ![A deformation on data](looks/gallery/deform.gif) | ![A deformation in 3-D](looks/gallery/deform3d.gif) |
| **A search**: every offset scored, a map filling in, a ring on the best so far | **Slices and a measure**: a chart cursor that follows the slice shown, a threshold, a hatched band |
| ![A search](looks/gallery/search.gif) | ![Slices and a measure](looks/gallery/scroll.gif) |
| **A zoom that stays sharp**: from 1600 pixels wide to 100 | **A volume, turning**: brightest value along each line of sight, in a wire box |
| ![A zoom that stays sharp](looks/gallery/zoom.gif) | ![A volume, turning](looks/gallery/turn.gif) |
| **A plot**: a curve in a tick-marked frame | |
| ![A plot](looks/gallery/example.gif) | |

The deck also has slides you can touch: buttons that switch a picture, a slider that sets a
threshold, and tiles whose motion you pick. Those are in the
[example deck](https://davidackerman.github.io/manim-talk-kit/deck/#pick).

[HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) says how each kind is done.

### Rules

For every look:

- One idea per press: a clip is cut into steps, and the slide holds on the last frame of each
  until the next press, so the pace follows the speaker.
- Few words. If the picture carries the meaning, leave the caption out. Label every number and
  show it once.
- A mark means one thing everywhere. Dashed means asked for, hatched means being computed, a
  picture means done.
- "Kept, not recomputed" is shown by leaving a thing exactly as it was while its neighbours
  change, then pointing at it once.
- Schematics: a row of named boxes joined by arrows, and under each box a small framed drawing
  of what that stage produces.
- 3-D figures are drawn flat in an oblique view: the front face true to scale, the top and one
  side leaning back, edges drawn over the data.
- Image data keeps its own colours: magenta (`#ff40ff`) for one image, green (`#00e060`) for the
  image compared with it, so they show white where they agree.

For the plotter look only (plotter colours, plot style; the others relax these):

- Black ground, white lines and lettering. Grey (`#b8b8b8`) for what is secondary, darker grey
  (`#9a9a9a`) for numbers that are there for reference.
- No glow, no gradients, no accent colour. Colour appears only in image data.
- Two fonts, both free (SIL Open Font License): **Michroma** for titles and the names of things,
  **Courier Prime** for numbers, units, captions and body text.
- Plots have a frame with tick marks. Boxes and the arrows between them are one weight (3), ticks
  and hatching a thinner one (1.5).
- Nothing is filled. Shading is hatching, all at one slant (10° off vertical).
- One arrowhead between boxes: solid, narrow, three long to one wide. Displacements over image
  data are thin strokes with an open head.

### Try it

Open `deck/index.html` in a browser. From a file it works as it is; to share it, put the
`deck` folder on any web server.

| Key | Does |
|---|---|
| → ↓ space Enter, or a click | next step, line or slide |
| ← ↑ Backspace | back |
| `[` `]` | previous or next slide, skipping steps |
| Home, End | first, last slide |
| `l` | the next look |
| `f` | full screen |
| `n` | speaker notes |
| `p` | black the screen, and bring it back |
| `r` | replay the step |
| `k` | pause or resume the clip or movie |
| `,` `.` | skip back or forward in it |

The bar along the bottom edge shows how far the clip has played, and seeks. It appears when the
pointer is over it; give a slide the class `progress` to keep it on screen.

### Make a deck

Copy `deck/` and edit `index.html`. Each `<section>` is a slide; the file has one example
of each kind:

- a title slide;
- lines that appear one press at a time (`class="frag"`);
- a stepped clip (`class="clipslide"`, with its steps and captions listed in `STEPS` in the script);
- two big numbers, a table, labelled rows;
- a long movie such as a screen recording (`<video class="demo">`, commented out in the file);
- slides you can touch: buttons that switch a picture, a slider that sets a threshold, tiles that
  move (a `<canvas>` and a few lines of script each, in the same look);
- speaker notes in `<aside hidden>`.

The slide is 1920 × 1080 and scales to the window, so sizes in the CSS are slide pixels. `LAST`
in the script names the talk's last slide: the counter shows "n / its number", and slides after
it are backup.

### Make a clip

Needs [Manim Community](https://www.manim.community/) 0.19 or later (`pip install manim`, or
conda-forge), and SciPy for `pictures.py`. No LaTeX: all lettering is Pango text.

```bash
cd scenes
python render_steps.py example_scene.py Example ../deck/steps/example          # 1920x1080, 30 fps
python render_steps.py example_scene.py Example ../deck/steps/example --draft  # 1280x720, 15 fps
```

| File | What it gives |
|---|---|
| `plot_look.py` | the colour schemes and drawing styles, and the one chosen (`TALK_LOOK`, or `TALK_PALETTE` and `TALK_STYLE`); the fonts, registered from `deck/fonts` so they need not be installed; `name()` and `number()` for lettering; `frame()` for a plot frame with ticks; `axis()` for a labelled axis |
| `schematic.py` | `stage_box()`, `link()` (the arrow), `vector()` (a thin open-headed arrow with a dark edge, for displacements over image data), `chain()` (a row of boxes with arrows), `picture_frame()`, `hatch()`, `oval()`, `oval_hatch()`, `counter()` |
| `graphs.py` | `TimeAxis`, `bar()` (a hatched span of time), `bar_label()` |
| `solids.py` | `box()` (an oblique box), `block_lines()` (cuts into blocks), `front_face()`, `face_picture()`, `near_faces()` and `volume_box()` (a volume's data on the front, top and side), `box_hatch()` (hatching on all three faces) |
| `pictures.py` | image data: `two_colour()` (two images as magenta and green), `outlines()` (data as level lines), `unit()` (contrast for real data), `coarse()` (a lower resolution), and `tissue()`, `field()`, `warped()` and `moved()` (made-up nuclei and a made-up deformation to try a figure with), `nuclei()` and `render()` (the same nuclei drawn at any scale) |
| `example_scene.py` | a curve in a plot frame, two steps |
| `example_schematic.py` | three stages whose results are kept, two steps |
| `example_more.py` | `ExampleTimeline` (bars over a seconds axis), `ExampleSolid` (a slab cut into blocks that are pulled apart and hatched, then drawn as outlines), `ExampleVolume` (data on three faces, stepped through), `ExampleViewer` (a chunked dataset and a viewer that pans and zooms) |
| `example_deform.py` | `ExampleDrawn` (drawn outlines, fixed solid and moving dashed: a rigid fit, a coarse solve and block fits in one press), `ExampleDeform` (the same on image data, with arrows and a correlation) and `ExampleDeform3D` (on a volume) |
| `style_classic.py` | `ClassicGraph`, `ClassicTransform`, `ClassicSurface`: scenes in Manim's own style |
| `example_extra.py` | `ExampleSearch`, `ExampleScroll`, `ExampleZoom`, `ExampleTurn` |
| `render_examples.sh` | renders every example in one look |
| `render_steps.py` | renders a scene and writes what the deck plays: `step_00.png` (held before the first press), then `step_NN.mp4` and `step_NN.png` (the frame it ends on) for each step |

Each `self.next_section("...")` in a scene starts a step.

Then list the steps under the slide's id in `STEPS`:

```js
const STEPS = {
  clip: [
    {clip: 'steps/example/step_01.mp4', pre: 'Shown before the first press.', says: 'Shown with step 1.'},
    {clip: 'steps/example/step_02.mp4', says: 'Shown with step 2.'},
    {clip: 'steps/example/step_03.mp4', says: 'Appears 0.8 s into step 3.', at: 0.8},
  ],
};
```

Leave the top fifth of the frame empty in a clip: the slide's title and caption sit there.

### The waiting animation

`svg/earth_moon.svg` is the Earth, the Moon and a spacecraft on a figure-eight between
them, with a word that ticks three dots: something to leave on screen while a live demo loads.
It is one SVG that animates by itself, with no script. `earth_moon.py` draws it (the continents
are a few dozen hand-placed points, projected); paste the SVG into a slide as the template does.

A screen recording is converted for a movie slide with

```bash
ffmpeg -i recording.mov -vf "fps=30,scale=1920:-2" -c:v libx264 -crf 20 -movflags +faststart -an movie.mp4
```

### Things learned

- Draft at 1280 × 720 and 15 fps, and render at 1080p only when the content has settled: it is
  about four times the work.
- At 30 fps, check each step's length against the draft: an animation that counts frames (stepping
  through stored pictures, say) runs twice as fast unless it counts time.
- Match a step's length to what is said over it. A step that waits on the speaker is fine; a
  pause inside a step is dead air.
- A caption that describes something late in a step should wait for it (`at`).
- Show a number once and say what it measures. Two numbers side by side read as a comparison
  whether or not one was meant, so say what each was measured on.

## Licence

The code is under the BSD 3-Clause licence ([LICENSE](LICENSE)). The fonts keep their own, below.

## Fonts

`deck/fonts` holds Michroma, Courier Prime, Architects Daughter, Poppins, IBM Plex Mono and
Patrick Hand under the SIL Open Font License 1.1
(`OFL.md` there has the copyright lines and the licence).

## How these were made

[HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md): the tools (Manim, the library behind 3Blue1Brown's
animations), where the plotter look comes from, how the 3-D figures are drawn, the deck's tricks,
and the requests that were typed to get them.
