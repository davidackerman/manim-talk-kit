# Looks

A look has two parts, chosen separately. Both are set in `scenes/plot_look.py`, and no scene
names a colour, a font or a way of drawing, so one scene renders in every pairing.

![One scene in four colour schemes and three drawing styles](deck/grid.png)

## Colour schemes (`TALK_PALETTE`)

| | Ground | Lines | Active | Panel fill |
|---|---|---|---|---|
| `plotter` | black `#000000` | `#ffffff` | the line colour | `#1c1c1c` |
| `blueprint` | `#1a4a8f` with a grid | `#f2f7ff` | the line colour | `#2659a6` |
| `explainer` | `#0b1a33` deepening to `#0e2a55` | `#eaf1f8` | teal `#3ddbd0` | `#16305a` |
| `chalkboard` | green `#22382d` | `#f3f0e4` | yellow `#f2d16b` | `#2f4b3c` |

"Active" is the colour of shading, which marks what is running now. Image data keeps its own
colours in every scheme: magenta for one image, green for the other, on black.

The explainer scheme is inspired by Adom Industries' explainer videos ("Claude made this radio…
but does it work?"). It takes the palette and the feel; that video's row of stage icons and its
pill tags are not built.

## Drawing styles (`TALK_STYLE`)

| | Boxes | Ovals | Shading | Names | Numbers |
|---|---|---|---|---|---|
| `plot` | square outlines, plot frames with ticks | straight strokes | slanted hatching | Michroma | Courier Prime |
| `solid` | filled round-cornered panels | smooth | a fill | Poppins | IBM Plex Mono |
| `hand` | outlines that wobble | wobbly | scribbled hatching | Architects Daughter | Patrick Hand |

The style changes what `outline()`, `stage_box()`, `framed()`, `hatch()`, `oval()` and
`oval_hatch()` in `scenes/schematic.py` draw. Hatching over image data on a 3-D box stays as
lines in every style, since a fill would hide the data.

## Named looks (`TALK_LOOK`)

| Look | Colour scheme | Drawing style |
|---|---|---|
| `plotter` | plotter | plot |
| `blueprint` | blueprint | hand |
| `explainer` | explainer | solid |
| `chalkboard` | chalkboard | hand |

The deck has every example clip in these four (`deck/steps/` for plotter, `deck/steps-<look>/`
for the others), and its slides follow: `?look=explainer` in the address, or the `l` key.

| | |
|---|---|
| ![Plotter](looks/plotter.gif) | ![Blueprint](looks/blueprint.gif) |
| ![Explainer](looks/explainer.gif) | ![Chalkboard](looks/chalkboard.gif) |

## Manim's own style

`scenes/style_classic.py` uses none of the above: filled shapes, smooth curves, Manim's colours,
LaTeX lettering and the 3-D camera. Its slides carry `data-look="classic"`, which gives them a
black ground and a serif face whatever look the rest of the deck is in.

| | | |
|---|---|---|
| ![The area under a curve](looks/gallery/classic_graph.gif) | ![A matrix moving the plane](looks/gallery/classic_transform.gif) | ![A surface in 3-D](looks/gallery/classic_surface.gif) |

## Film

Not one of the looks above: it has its own code and is shown here as pictures only. Made for a pair of narrated films about a registration pipeline. Dark blue-grey
ground, rounded filled panels, one amber colour for whatever the film is talking about now. For
a film that plays by itself with a narrator.

| | |
|---|---|
| ![A grid of blocks over an image](looks/film/blocks.png) | ![A search window and a correlation surface](looks/film/search.png) |
| ![Arrows coloured by confidence](looks/film/arrows.png) | ![Three passes side by side](looks/film/passes.png) |

| | |
|---|---|
| Ground | `#10131a`; panels `#1b2030`, lit panel `#273049` |
| Lettering | `#e6eaf2`, grey `#8a94a6` for secondary |
| Highlight | amber `#f5b942` for the title and the thing in focus |
| Good and bad | teal `#5eead4`, red `#fb7185` |
| The two images | red `#e8556d`, green `#4ade80` |
| Fonts | Ubuntu (text), Source Code Pro (numbers) |
| Shapes | rounded panels, thick round-capped strokes |

What it does that the plotter look does not: a title and two lines of explanation on every
frame, a list of stages down the side with the current one lit, colour used to carry meaning
(confidence, good, bad). It reads well without a speaker. With a speaker it is too many words.

The images in these frames are synthetic, and the numbers on them are measured on that synthetic
pair by the real matching code.

## Two earlier palettes, tried and not used

Both were drafts of the talk before the plotter look, with the same scenes.

| | Early slate | Early black |
|---|---|---|
| Ground | `#16212E` | `#000000` |
| Lettering | `#EEF2F5`, grey `#A9B7C4` | white, grey `#a0a0a0` |
| Highlight | yellow `#FFD166` | yellow `#ffd166` |
| The two images | magenta, green | magenta, green |
| Font | IBM Plex Sans | Nimbus Sans (a Helvetica) |
| Shapes | square, hairlines `#3A4A5C` | square panels `#161616` |

They were dropped because a yellow highlight on a dark ground is what most generated slides look
like.

## Adding a colour scheme, a style or a look

- **A colour scheme:** add an entry to `PALETTES` in `scenes/plot_look.py` (ground, lines,
  secondary, thin rules, active, panel fill, and a backdrop: none, `grid` or `gradient`).
- **A drawing style:** add an entry to `STYLES` (its two fonts; put the files in `deck/fonts`),
  and a branch for it in the helpers in `scenes/schematic.py`.
- **A named look:** add the pairing to `LOOKS`, then a `[data-look=...]` line with the same
  colours and fonts to the CSS in `deck/index.html`, and the name to `LOOKS` in its script.
  `sh scenes/render_examples.sh <name>` renders every example into `deck/steps-<name>/`.
- `python looks/make_grid.py` redraws the grid above.

Decide what a highlight is and use only that, and decide what colour means and use it for
nothing else.
