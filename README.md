# manim-talk-kit

Animations in slides. The animations are made with [Manim](https://www.manim.community/), the
Python library behind 3Blue1Brown's videos, and cut into steps. The deck is one HTML file that
plays one step per key press, so the speaker sets the pace. The same file holds ordinary slides
and slides with buttons and sliders.

**[Open the example deck](https://davidackerman.github.io/manim-talk-kit/deck/)** (arrow keys or space).

## How it works

1. An animation is a Manim scene: Python that says what is drawn and what moves.
2. The scene is cut into steps (`self.next_section`). `render_steps.py` renders each step to a
   short video and saves the frame it ends on.
3. The deck plays one step per key press and holds on that frame until the next press.

## Interactive slides

A slide can also be a small program, drawn in the same look as the clips: a `<canvas>` and a
few lines of script in the deck file.

<table>
<tr>
<td width="33%" valign="top"><a href="https://davidackerman.github.io/manim-talk-kit/deck/#pick"><img src="looks/interactive/pick.gif" alt="Buttons" width="100%"></a><br><b>Buttons</b> that switch the picture</td>
<td width="33%" valign="top"><a href="https://davidackerman.github.io/manim-talk-kit/deck/#slide"><img src="looks/interactive/slide.gif" alt="A slider" width="100%"></a><br><b>A slider</b> that sets a threshold, with a live count</td>
<td width="33%" valign="top"><a href="https://davidackerman.github.io/manim-talk-kit/deck/#prisms"><img src="looks/interactive/prisms.gif" alt="Tiles" width="100%"></a><br><b>Tiles</b> whose motion and amount you pick</td>
</tr>
</table>

Click one to try it.

## Styles

These three are samples, not the limit: the deck plays any clip, so an animation can look like
anything Manim can draw. Every picture below is a slide in the example deck.

All the example scenes were written for this kit, and their data is made up. None is copied
from a 3Blue1Brown video or from anyone else's code.

### The usual Manim style

What Manim does out of the box, and the look of 3Blue1Brown's videos: coloured shapes, smooth
curves, LaTeX lettering, moving cameras, 3-D and simulations. The subjects are familiar ones
(an integral, a Fourier series, a double pendulum), drawn fresh in that style. Scenes in
[`scenes/classic.py`](scenes/classic.py). Needs a LaTeX install.

<table>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/classic_graph.gif" alt="The area under a curve" width="100%"><br><b>The area under a curve</b>: rectangles that get thinner, then the integral</td>
<td width="33%" valign="top"><img src="looks/gallery/classic_transform.gif" alt="A matrix moves the plane" width="100%"><br><b>A matrix moves the plane</b>: the grid and the basis vectors follow it</td>
<td width="33%" valign="top"><img src="looks/gallery/classic_network.gif" alt="A neural network" width="100%"><br><b>A neural network</b>: weights as coloured lines, a signal passing through</td>
</tr>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/classic_fourier.gif" alt="Waves that add up" width="100%"><br><b>Waves that add up</b>: sines to a square wave, then circles on circles drawing a curve</td>
<td width="33%" valign="top"><img src="looks/gallery/classic_surface.gif" alt="A surface in 3-D" width="100%"><br><b>A surface in 3-D</b>: the camera goes round it, a point rolls downhill</td>
<td width="33%" valign="top"><img src="looks/gallery/classic_sphere.gif" alt="Four points on a sphere" width="100%"><br><b>Four points on a sphere</b>: the solid they span, the camera going round</td>
</tr>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/classic_pendulum.gif" alt="A double pendulum" width="100%"><br><b>A double pendulum</b>: a simulation, then a second one started almost the same</td>
<td width="33%" valign="top"><img src="looks/gallery/classic_field.gif" alt="A flow" width="100%"><br><b>A flow</b>: a vector field, then points carried along it</td>
<td width="33%" valign="top"><img src="looks/gallery/classic_galton.gif" alt="Chance adds up" width="100%"><br><b>Chance adds up</b>: balls through rows of pegs, piling into a bell curve</td>
</tr>
</table>

### An explainer-video style

A navy ground that deepens downward, solid round-cornered panels, one teal for whatever is being
talked about, a row of stages with the current one lit, pill tags. Inspired by Adom
Industries' YouTube video ["Claude made this radio… but does it work?"](https://www.youtube.com/results?search_query=Adom+Industries+Claude+made+this+radio+but+does+it+work). Scenes in [`scenes/explainer.py`](scenes/explainer.py).

<table>
<tr>
<td width="50%" valign="top"><img src="looks/gallery/explainer_chain.gif" alt="A pipeline" width="100%"><br><b>A pipeline</b>: the stage being talked about lit, a plot with its peak named, the data beside it</td>
<td width="50%" valign="top"><img src="looks/gallery/explainer_compare.gif" alt="A comparison" width="100%"><br><b>A comparison</b>: two cards with a bar and a number each</td>
</tr>
</table>

### A 1960s plotter style

White line drawings on black, like the computer plots of the 1960s (NASA's mission graphics, for
one), with colour only in image data. Made for a talk about microscopy software, so the
examples are about image data. Scenes in `scenes/example_*.py`, with helpers for the drawing.

<table>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/schematic.gif" alt="A schematic" width="100%"><br><b>A schematic</b>: stages, arrows, what each produces, how often each ran</td>
<td width="33%" valign="top"><img src="looks/gallery/viewer.gif" alt="A viewer" width="100%"><br><b>A viewer</b>: a chunked dataset, a view that pans and zooms, chunks computed where it looks</td>
<td width="33%" valign="top"><img src="looks/gallery/volume.gif" alt="A volume" width="100%"><br><b>A volume</b>: image data on the front, top and side, stepped through plane by plane</td>
</tr>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/solid.gif" alt="Blocks" width="100%"><br><b>Blocks</b>: a slab cut into blocks and pulled apart, then drawn as outlines</td>
<td width="33%" valign="top"><img src="looks/gallery/timeline.gif" alt="A timing graph" width="100%"><br><b>A timing graph</b>: spans of time as hatched bars</td>
<td width="33%" valign="top"><img src="looks/gallery/drawn.gif" alt="A drawing in place of data" width="100%"><br><b>A drawing in place of data</b>: a dashed outline settling onto a solid one</td>
</tr>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/deform.gif" alt="A deformation on data" width="100%"><br><b>A deformation on data</b>: arrows first, then the tissue moves along them</td>
<td width="33%" valign="top"><img src="looks/gallery/deform3d.gif" alt="A deformation in 3-D" width="100%"><br><b>A deformation in 3-D</b>: arrows through the box's projection, then applied</td>
<td width="33%" valign="top"><img src="looks/gallery/search.gif" alt="A search" width="100%"><br><b>A search</b>: every offset scored, a map filling in</td>
</tr>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/scroll.gif" alt="Slices and a measure" width="100%"><br><b>Slices and a measure</b>: a chart cursor that follows the slice shown</td>
<td width="33%" valign="top"><img src="looks/gallery/zoom.gif" alt="A zoom that stays sharp" width="100%"><br><b>A zoom that stays sharp</b>: from 1600 pixels wide to 100</td>
<td width="33%" valign="top"><img src="looks/gallery/turn.gif" alt="A volume, turning" width="100%"><br><b>A volume, turning</b>: brightest value along each line of sight</td>
</tr>
<tr>
<td width="33%" valign="top"><img src="looks/gallery/example.gif" alt="A plot" width="100%"><br><b>A plot</b>: a curve in a tick-marked frame</td>
<td width="33%"></td>
<td width="33%"></td>
</tr>
</table>

### Your own style

A new style is a new scene file in plain Manim, plus a few lines of CSS for the slide's ground
colour and fonts. [LOOKS.md](LOOKS.md) says how.

## Quick start

```bash
git clone https://github.com/davidackerman/manim-talk-kit
cd manim-talk-kit
pip install -r requirements.txt     # Manim Community 0.19 or later, and SciPy
```

Manim needs Python 3.9 or later; its [install page](https://docs.manim.community/en/stable/installation.html)
covers the system libraries. LaTeX is needed only for `classic.py`.

The deck needs nothing installed: open `deck/index.html` in a browser. It works offline, and
from a file; to share it, put the `deck` folder on any web server.

### Keys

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

## Make a deck

Copy `deck/` and edit `index.html`. Each `<section>` is a slide; the file has one example
of each kind:

- a title slide;
- lines that appear one press at a time (`class="frag"`);
- a stepped clip (`class="clipslide"`, with its steps and captions listed in `STEPS` in the script);
- two big numbers, a table, labelled rows;
- a long movie such as a screen recording (`<video class="demo">`, commented out in the file);
- interactive slides: buttons, a slider, tiles that move;
- speaker notes in `<aside hidden>`.

The slide is 1920 × 1080 and scales to the window, so sizes in the CSS are slide pixels. `LAST`
in the script names the talk's last slide: the counter shows "n / its number", and slides after
it are backup.

### The progress bar (optional)

A bar along the bottom edge shows how far a clip has played, and dragging it scrolls through
the clip. It is off by default: it appears only when the pointer is over the bottom edge. To
keep it on screen for a slide, add the class `progress` to that slide. The example deck does
this on one slide only.

## Make a clip

Write a scene, starting from the example nearest to what you want. Each
`self.next_section("...")` in it starts a step. Then render it:

```bash
cd scenes
python render_steps.py example_scene.py Example ../deck/steps/example          # 1920x1080, 30 fps
python render_steps.py example_scene.py Example ../deck/steps/example --draft  # 1280x720, 15 fps
```

| File | What it gives |
|---|---|
| `render_steps.py` | renders a scene into what the deck plays: `step_00.png`, then `step_NN.mp4` and `step_NN.png` for each step |
| `classic.py` | the usual Manim style: nine scenes |
| `explainer.py` | the explainer style: two scenes and its helpers (`words`, `mono`, `pill`, `panel`, `icon`) |
| `example_*.py` | the plotter style: thirteen scenes |
| `plot_look.py`, `schematic.py`, `graphs.py`, `solids.py`, `pictures.py` | plotter helpers: lettering and plot frames, boxes and arrows, timing bars, oblique boxes, image data ([AGENTS.md](AGENTS.md) lists each function) |

Then list the steps under the slide's id in `STEPS` in the deck file. `says` is the caption for
a step, `pre` the caption before the first press, and `at` delays a caption by that many
seconds:

```js
const STEPS = {
  clip: [
    {clip: 'steps/example/step_01.mp4', pre: 'Shown before the first press.', says: 'Shown with step 1.'},
    {clip: 'steps/example/step_02.mp4', says: 'Shown with step 2.'},
    {clip: 'steps/example/step_03.mp4', says: 'Appears 0.8 s into step 3.', at: 0.8},
  ],
};
```

## Using it with an AI coding assistant

The kit was written with one (Claude Code). [AGENTS.md](AGENTS.md) holds what an assistant
needs: the render commands, which example to start from, the rules, and requests that work.

- **In this repo:** clone it and start the assistant in the folder. Claude Code, Codex, Cursor
  and others read `AGENTS.md` (or `CLAUDE.md`, which points to it) without being told.
- **From another project:** give it the link.

  > Clone https://github.com/davidackerman/manim-talk-kit and read its AGENTS.md. Then make a
  > deck about *my topic*, in the explainer style, with one slide that has a slider.

Ask for drafts first, look at them, then ask for the full render.

## Tips

- One idea per press.
- Few words. If the picture carries the meaning, leave the caption out.
- Show a number once and say what it measures. Two numbers side by side read as a comparison,
  so say what each was measured on.
- A mark means one thing everywhere in a talk.
- Leave the top fifth of a clip empty: the slide's title and caption go there.
- Match a step's length to what is said over it. A caption about something late in a step
  should wait for it (`at`).
- Draft at 720p and 15 fps; render at 1080p only when the content has settled. It is about four
  times the work.

The plotter style has rules of its own (line weights, hatching, fonts): see [LOOKS.md](LOOKS.md)
and [AGENTS.md](AGENTS.md).

## Extras

`svg/earth_moon.svg` is a waiting animation (the Earth, the Moon, a spacecraft between them)
to leave on screen while a live demo loads: one SVG, no script. A screen recording becomes a
movie slide with

```bash
ffmpeg -i recording.mov -vf "fps=30,scale=1920:-2" -c:v libx264 -crf 20 -movflags +faststart -an movie.mp4
```

## What is in the repo

| | |
|---|---|
| [`scenes/`](scenes/) | The example animations and the helpers they use. |
| [`deck/`](deck/) | The template deck and the clips it plays. |
| [LOOKS.md](LOOKS.md) | The styles in more detail, and how to start a new one. |
| [HOW_IT_WAS_MADE.md](HOW_IT_WAS_MADE.md) | How each kind of figure is done. |
| [AGENTS.md](AGENTS.md) | Notes for an AI coding assistant. |

## How this differs from Manim Slides

[Manim Slides](https://github.com/jeertmans/manim-slides) is the established tool for presenting
Manim animations, and exports to HTML, PowerPoint and PDF. This kit does not use it: the steps
are plain Manim sections, and the deck is one hand-editable HTML file that also holds ordinary
slides and interactive ones. If you want PowerPoint output, use Manim Slides.

## Licence

The code is under the BSD 3-Clause licence ([LICENSE](LICENSE)). The fonts in `deck/fonts`
(Michroma, Courier Prime, Poppins, IBM Plex Mono) are under the SIL Open Font License 1.1;
`OFL.md` there has the copyright lines.
