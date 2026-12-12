# manim-talk-kit

A kit for scientific talks made with [Manim](https://www.manim.community/) (the library behind
3Blue1Brown's videos): looks, helpers, example scenes on made-up data, and a slide deck that is
one HTML file and plays one step per key press. It is written so that a coding agent can build
a talk from it: see [AGENTS.md](AGENTS.md). No slides from any real talk are in here.

**[Open the example deck](https://davidackerman.github.io/manim-talk-kit/plotter/deck/)** (arrow keys or space; every clip in it is in `plotter/deck/steps`).

| | |
|---|---|
| [`plotter/`](plotter/) | The look with code and a template deck: white line drawings on black, as a 1960s computer plot. Colour only in image data. |
| [LOOKS.md](LOOKS.md) | The plotter look beside the earlier ones, with pictures and palettes, and how to make a new one. |
| [AGENTS.md](AGENTS.md) | Instructions a coding agent can follow to make a clip or a deck in this look: where to start, the rules, the steps, the checks, and requests that work. |
| [HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) | Tools, how each kind of figure is done, timing a clip to what is said, the deck's controls, and the requests given to Claude Code. |

## How it works

1. An animation is a [Manim](https://www.manim.community/) scene: Python that says what is drawn and
   what moves. The helpers in `plotter/manim` give every scene the same colours, fonts, arrows and
   hatching, so a scene only says what happens.
2. A scene is cut into steps (`self.next_section`). `render_steps.py` renders each step to a short
   video and saves the frame it ends on.
3. The deck, one HTML file, plays one step per key press and holds on that frame, so the speaker
   sets the pace.
4. A progress bar along the bottom edge is optional per slide. It shows how far the clip has
   played, and dragging it scrolls through the clip, forward or back. Give a slide the class
   `progress` to keep it on screen; without it the bar shows only when the pointer is over it.
5. The scenes were written by Claude Code from plain requests. [AGENTS.md](AGENTS.md) is what to
   hand an agent so it does the same; [HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) has the requests.

## The plotter look

What the examples show, each a slide in the template deck and a scene you can copy:

| | |
|---|---|
| **A schematic**: stages, arrows, what each produces, how often each ran | **A viewer**: a chunked dataset, a view that pans and zooms, chunks computed where it looks |
| ![Three stages with a drawing under each](plotter/deck/steps/schematic/step_02.png) | ![A dataset grid and a viewer panel](plotter/deck/steps/viewer/step_04.png) |
| **A volume**: image data on the front, top and side, stepped through plane by plane | **Blocks**: a slab cut into blocks and pulled apart, the ones being worked on hatched on every face |
| ![Image data on three faces of a box](plotter/deck/steps/volume/step_01.png) | ![A slab of image data cut into blocks](plotter/deck/steps/solid/step_04.png) |
| **Outlines**: the same data drawn as a plotter would | **A timing graph**: spans of time as hatched bars |
| ![Image data as level lines](plotter/deck/steps/solid/step_05.png) | ![Hatched bars over a seconds axis](plotter/deck/steps/timeline/step_03.png) |
| **A drawing in place of data**: a dashed outline settling onto a solid one | **A deformation on data**: arrows first, then applied, with a number that follows it |
| ![A dashed outline over a solid one, with a grid of blocks](plotter/deck/steps/drawn/step_01.png) | ![Image data with displacement arrows](plotter/deck/steps/deform/step_02.png) |
| **A search**: every offset scored, a map filling in, a ring on the best so far | **Slices and a measure**: a chart cursor that follows the slice shown, a threshold, a hatched band |
| ![A block, a window and a map of scores](plotter/deck/steps/search/step_01.png) | ![A slice beside a chart with a cursor](plotter/deck/steps/scroll/step_02.png) |
| **A zoom that stays sharp**: from 1600 pixels wide to 100 | **A volume, turning**: brightest value along each line of sight, in a wire box |
| ![A zoomed view of image data](plotter/deck/steps/zoom/step_02.png) | ![A volume in a wire box](plotter/deck/steps/turn/step_01.png) |
| **A deformation in 3-D**: arrows through the box's projection, then applied | **A plot**: a curve in a tick-marked frame |
| ![A box of image data with arrows](plotter/deck/steps/deform3d/step_01.png) | ![A curve in a plot frame](plotter/deck/steps/example/step_02.png) |

[HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) says how each kind is done.

### Rules

- Black ground, white lines and lettering. Grey (`#b8b8b8`) for what is secondary, darker grey
  (`#9a9a9a`) for numbers that are there for reference.
- No glow, no gradients, no accent colour. Colour appears only in real image data: magenta
  (`#ff40ff`) for one image, green (`#00e060`) for the image compared with it, so they show white
  where they agree.
- Two fonts, both free (SIL Open Font License): **Michroma** for titles and the names of things,
  **Courier Prime** for numbers, units, captions and body text.
- Plots have a frame with tick marks. Boxes and the arrows between them are one weight (3), ticks
  and hatching a thinner one (1.5).
- Nothing is filled. Shading is hatching, all at one slant (10° off vertical): drawn into a box it
  means "running now", inside an outline it means a filled object.
- One arrowhead between boxes: solid, narrow, three long to one wide. Displacements over image
  data are thin strokes with an open head.
- Schematics: a row of named boxes joined by arrows, and under each box a small framed drawing of
  what that stage produces. Drawings are stand-ins made of plotter strokes (ovals as polygons,
  hatching), and the notes say so.
- "Kept, not recomputed" is shown by leaving a thing exactly as it was while its neighbours change,
  then pointing at it once.
- 3-D figures are drawn flat in an oblique view: the front face true to scale, the top and one side
  leaning back. Image data goes on the front face; edges are drawn over it.
- Dashed means asked for, hatched means being computed, a picture means done.
- Few words. If the picture carries the meaning, leave the caption out. Label every number and
  show it once.
- One idea per press: a clip is cut into steps, and the slide holds on the last frame of each
  until the next press, so the pace follows the speaker.

### Try it

Open `plotter/deck/index.html` in a browser. From a file it works as it is; to share it, put the
`deck` folder on any web server.

| Key | Does |
|---|---|
| → ↓ space Enter, or a click | next step, line or slide |
| ← ↑ Backspace | back |
| `[` `]` | previous or next slide, skipping steps |
| Home, End | first, last slide |
| `f` | full screen |
| `n` | speaker notes |
| `p` | black the screen, and bring it back |
| `r` | replay the step |
| `k` | pause or resume the clip or movie |
| `,` `.` | skip back or forward in it |

The bar along the bottom edge shows how far the clip has played, and seeks. It appears when the
pointer is over it; give a slide the class `progress` to keep it on screen.

### Make a deck

Copy `plotter/deck/` and edit `index.html`. Each `<section>` is a slide; the file has one example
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
cd plotter/manim
python render_steps.py example_scene.py Example ../deck/steps/example          # 1920x1080, 30 fps
python render_steps.py example_scene.py Example ../deck/steps/example --draft  # 1280x720, 15 fps
```

| File | What it gives |
|---|---|
| `plot_look.py` | the palette; the two fonts, registered from `deck/fonts` so they need not be installed; `name()` and `number()` for lettering; `frame()` for a plot frame with ticks; `axis()` for a labelled axis |
| `schematic.py` | `stage_box()`, `link()` (the arrow), `vector()` (a thin open-headed arrow with a dark edge, for displacements over image data), `chain()` (a row of boxes with arrows), `picture_frame()`, `hatch()`, `oval()`, `oval_hatch()`, `counter()` |
| `graphs.py` | `TimeAxis`, `bar()` (a hatched span of time), `bar_label()` |
| `solids.py` | `box()` (an oblique box), `block_lines()` (cuts into blocks), `front_face()`, `face_picture()`, `near_faces()` and `volume_box()` (a volume's data on the front, top and side), `box_hatch()` (hatching on all three faces) |
| `pictures.py` | image data: `two_colour()` (two images as magenta and green), `outlines()` (data as level lines), `unit()` (contrast for real data), `coarse()` (a lower resolution), and `tissue()`, `field()`, `warped()` and `moved()` (made-up nuclei and a made-up deformation to try a figure with), `nuclei()` and `render()` (the same nuclei drawn at any scale) |
| `example_scene.py` | a curve in a plot frame, two steps |
| `example_schematic.py` | three stages whose results are kept, two steps |
| `example_more.py` | `ExampleTimeline` (bars over a seconds axis), `ExampleSolid` (a slab cut into blocks that are pulled apart and hatched, then drawn as outlines), `ExampleVolume` (data on three faces, stepped through), `ExampleViewer` (a chunked dataset and a viewer that pans and zooms) |
| `example_deform.py` | `ExampleDrawn` (drawn outlines, fixed solid and moving dashed: a rigid fit, a coarse solve and block fits in one press), `ExampleDeform` (the same on image data, with arrows and a correlation) and `ExampleDeform3D` (on a volume) |
| `example_extra.py` | `ExampleSearch`, `ExampleScroll`, `ExampleZoom`, `ExampleTurn` |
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

`plotter/svg/earth_moon.svg` is the Earth, the Moon and a spacecraft on a figure-eight between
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

`plotter/deck/fonts` holds Michroma and Courier Prime under the SIL Open Font License 1.1
(`OFL.md` there has the copyright lines and the licence).

## How these were made

[HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md): the tools (Manim, the library behind 3Blue1Brown's
animations), where the look comes from, how the 3-D figures are drawn, the deck's tricks, and the
kinds of requests that were given to Claude Code to make them.
