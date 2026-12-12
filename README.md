# manim-talk-kit

Animations in slides. The animations are made with [Manim](https://www.manim.community/), the
Python library behind 3Blue1Brown's videos, and cut into steps. The deck is one HTML file that
plays one step per key press, so the speaker sets the pace. The same file holds ordinary slides
and slides with buttons and sliders.

The animations can look like anything Manim can draw. The three styles below are samples, not
the limit.

**[Open the example deck](https://davidackerman.github.io/manim-talk-kit/deck/)** (arrow keys or space).

| | |
|---|---|
| [`scenes/`](scenes/) | The example animations and the helpers they use. |
| [`deck/`](deck/) | The template deck and the clips it plays. |
| [LOOKS.md](LOOKS.md) | The styles in more detail, and how to start a new one. |
| [HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) | How each kind of figure is done. |
| [AGENTS.md](AGENTS.md) | Notes for an AI coding assistant. |

## How it works

1. An animation is a Manim scene: Python that says what is drawn and what moves.
2. The scene is cut into steps (`self.next_section`). `render_steps.py` renders each step to a
   short video and saves the frame it ends on.
3. The deck plays one step per key press and holds on that frame until the next press.
4. A bar along the bottom shows how far the clip has played, and dragging it scrolls through
   the clip. It is optional: the class `progress` on a slide keeps it on screen, otherwise it
   shows only under the pointer.

## Slides you can use

A slide can also be a small program in the same look: a `<canvas>` and a few lines of script.

|  |  |  |
|---|---|---|
| [![Buttons](looks/interactive/pick.png)](https://davidackerman.github.io/manim-talk-kit/deck/#pick) | [![A slider](looks/interactive/slide.png)](https://davidackerman.github.io/manim-talk-kit/deck/#slide) | [![Tiles](looks/interactive/prisms.png)](https://davidackerman.github.io/manim-talk-kit/deck/#prisms) |
| **Buttons** that switch the picture | **A slider** that sets a threshold, with a live count | **Tiles** whose motion and amount you pick |

Click one to try it.

## Install

```bash
git clone https://github.com/davidackerman/manim-talk-kit
cd manim-talk-kit
pip install -r requirements.txt     # Manim Community and SciPy
cd scenes
python render_steps.py example_scene.py Example ../deck/steps/example --draft   # a test render
```

Manim needs Python 3.9 or later; its [install page](https://docs.manim.community/en/stable/installation.html)
covers the system libraries. LaTeX is needed only for `classic.py`. The deck needs nothing
installed: open `deck/index.html` in a browser.

## Using it with an AI coding assistant

The kit was written with one (Claude Code) and is laid out so an assistant can use it:
[AGENTS.md](AGENTS.md) holds the render commands, which example to start from, and the rules.

- **In this repo.** Clone it and start the assistant in the folder. Claude Code, Codex, Cursor
  and others read `AGENTS.md` (or `CLAUDE.md`, which points to it) without being told.
- **From another project.** Give it the link:

  > Clone https://github.com/davidackerman/manim-talk-kit and read its AGENTS.md. Then make a
  > deck about *my topic*, in the explainer style, with one slide that has a slider.

- **Requests that work** name the picture and the presses: "a schematic of these four stages,
  one per press", "show the fit improving over three presses", "a new style like *this
  screenshot*". Ask for drafts first, look at them, then ask for the full render.

The assistant needs to be able to run Python and write files. To check its own work it can open
the deck in a headless browser and look at screenshots.

## How this differs from Manim Slides

[Manim Slides](https://github.com/jeertmans/manim-slides) is the established tool for presenting
Manim animations, and exports to HTML, PowerPoint and PDF. This kit does not use it: the steps
are plain Manim sections, and the deck is one hand-editable HTML file that also holds ordinary
slides and slides with buttons and sliders. If you want PowerPoint output, use Manim Slides.

## Styles

The deck does not care how a clip was drawn. These three are samples to copy from, and a new
style is a new scene file ([LOOKS.md](LOOKS.md)). Every picture below is a slide in the example
deck.

### The usual Manim style

Coloured shapes, smooth curves, LaTeX lettering, moving cameras and 3-D, as in 3Blue1Brown's
videos. Scenes in [`scenes/classic.py`](scenes/classic.py). Needs a LaTeX install.

|  |  |  |
|---|---|---|
| ![The area under a curve](looks/gallery/classic_graph.gif) | ![A matrix moves the plane](looks/gallery/classic_transform.gif) | ![A neural network](looks/gallery/classic_network.gif) |
| **The area under a curve**: rectangles that get thinner, then the integral | **A matrix moves the plane**: the grid and the basis vectors follow it | **A neural network**: weights as coloured lines, a signal passing through |
| ![Waves that add up](looks/gallery/classic_fourier.gif) | ![A surface in 3-D](looks/gallery/classic_surface.gif) | ![Four points on a sphere](looks/gallery/classic_sphere.gif) |
| **Waves that add up**: sines to a square wave, then circles on circles drawing a curve | **A surface in 3-D**: the camera goes round it, a point rolls downhill | **Four points on a sphere**: the solid they span, the camera going round |

### An explainer-video style

A navy ground that deepens downward, solid round-cornered panels, one teal for whatever is being
talked about, a row of stages with the current one lit, pill tags. Inspired by the YouTube
video "Claude made this radio… but does it work?" by Adom Industries. Scenes in [`scenes/explainer.py`](scenes/explainer.py).

|  |  |
|---|---|
| ![A pipeline](looks/gallery/explainer_chain.gif) | ![A comparison](looks/gallery/explainer_compare.gif) |
| **A pipeline**: the stage being talked about lit, a plot with its peak named, the data beside it | **A comparison**: two cards with a bar and a number each |

### A 1960s plotter style

White line drawings on black, like the computer plots of the 1960s (NASA's mission graphics, for
one), with colour only in image data. Made for a talk about microscopy software, so the examples are about image data: volumes,
chunks, viewers, registration. Scenes in `scenes/example_*.py`, with helpers for the drawing.

|  |  |  |
|---|---|---|
| ![A schematic](looks/gallery/schematic.gif) | ![A viewer](looks/gallery/viewer.gif) | ![A volume](looks/gallery/volume.gif) |
| **A schematic**: stages, arrows, what each produces, how often each ran | **A viewer**: a chunked dataset, a view that pans and zooms, chunks computed where it looks | **A volume**: image data on the front, top and side, stepped through plane by plane |
| ![Blocks](looks/gallery/solid.gif) | ![A timing graph](looks/gallery/timeline.gif) | ![A drawing in place of data](looks/gallery/drawn.gif) |
| **Blocks**: a slab cut into blocks and pulled apart, then drawn as outlines | **A timing graph**: spans of time as hatched bars | **A drawing in place of data**: a dashed outline settling onto a solid one |
| ![A deformation on data](looks/gallery/deform.gif) | ![A deformation in 3-D](looks/gallery/deform3d.gif) | ![A search](looks/gallery/search.gif) |
| **A deformation on data**: arrows first, then the tissue moves along them | **A deformation in 3-D**: arrows through the box's projection, then applied | **A search**: every offset scored, a map filling in |
| ![Slices and a measure](looks/gallery/scroll.gif) | ![A zoom that stays sharp](looks/gallery/zoom.gif) | ![A volume, turning](looks/gallery/turn.gif) |
| **Slices and a measure**: a chart cursor that follows the slice shown | **A zoom that stays sharp**: from 1600 pixels wide to 100 | **A volume, turning**: brightest value along each line of sight |
| ![A plot](looks/gallery/example.gif) |  |  |
| **A plot**: a curve in a tick-marked frame |  |  |

[HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) says how each kind is done.

### Rules

For every style:

- One idea per press: a clip is cut into steps, and the slide holds on the last frame of each
  until the next press, so the pace follows the speaker.
- Few words. If the picture carries the meaning, leave the caption out. Label every number and
  show it once.
- A mark means one thing everywhere in a talk.
- Leave the top fifth of the frame empty: the slide's title and caption go there.
- A slide's ground colour and fonts should match its clip (`data-look` on the slide).

The plotter style has rules of its own (line weights, hatching, fonts): see
[LOOKS.md](LOOKS.md) and [AGENTS.md](AGENTS.md).

### Try it

Open `deck/index.html` in a browser. From a file it works as it is; to share it, put the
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

### Make a deck

Copy `deck/` and edit `index.html`. Each `<section>` is a slide; the file has one example
of each kind:

- a title slide;
- lines that appear one press at a time (`class="frag"`);
- a stepped clip (`class="clipslide"`, with its steps and captions listed in `STEPS` in the script);
- two big numbers, a table, labelled rows;
- a long movie such as a screen recording (`<video class="demo">`, commented out in the file);
- slides you can use: buttons, a slider, tiles that move;
- speaker notes in `<aside hidden>`.

The slide is 1920 × 1080 and scales to the window, so sizes in the CSS are slide pixels. `LAST`
in the script names the talk's last slide: the counter shows "n / its number", and slides after
it are backup.

### Make a clip

```bash
cd scenes
python render_steps.py example_scene.py Example ../deck/steps/example          # 1920x1080, 30 fps
python render_steps.py example_scene.py Example ../deck/steps/example --draft  # 1280x720, 15 fps
```

| File | What it gives |
|---|---|
| `render_steps.py` | renders a scene into what the deck plays: `step_00.png`, then `step_NN.mp4` and `step_NN.png` for each step |
| `classic.py` | the usual Manim style: six scenes |
| `explainer.py` | the explainer style: two scenes and its helpers (`words`, `mono`, `pill`, `panel`, `icon`) |
| `example_*.py` | the plotter style: thirteen scenes |
| `plot_look.py`, `schematic.py`, `graphs.py`, `solids.py`, `pictures.py` | plotter helpers: lettering and plot frames, boxes and arrows, timing bars, oblique boxes, image data ([AGENTS.md](AGENTS.md) lists each function) |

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

### Extras

`svg/earth_moon.svg` is a waiting animation (the Earth, the Moon, a spacecraft between them)
to leave on screen while a live demo loads: one SVG, no script. A screen recording becomes a
movie slide with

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

`deck/fonts` holds Michroma, Courier Prime, Poppins and IBM Plex Mono under the SIL Open Font License 1.1
(`OFL.md` there has the copyright lines and the licence).
