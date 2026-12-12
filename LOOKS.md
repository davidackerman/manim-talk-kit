# Looks

A look is its colours, fonts, ground and corner style. They are set in one place for the scenes
(`LOOKS` in `scenes/plot_look.py`) and one place for the deck (the `:root` lines at the top of
the CSS in `deck/index.html`). No scene names a colour or a font itself, so every scene renders
in every look.

| Look | Ground | Lines | Active | Names | Numbers | Corners |
|---|---|---|---|---|---|---|
| plotter | black `#000000` | `#ffffff` | the line colour | Michroma | Courier Prime | square |
| blueprint | `#1a4a8f` with a grid | `#f2f7ff` | the line colour | Architects Daughter | Architects Daughter | square |
| explainer | `#0b1a33` deepening to `#0e2a55` | `#eaf1f8` | teal `#3ddbd0` | Poppins | IBM Plex Mono | round |
| chalkboard | green `#22382d` | `#f3f0e4` | yellow `#f2d16b` | Caveat Brush | Patrick Hand | square |

"Active" is the colour of hatching, which marks what is running now. Image data keeps its own
colours in every look: magenta for one image, green for the other, on black.

Pick a look for a render with `TALK_LOOK=blueprint`, and for the deck with `?look=blueprint` in
the address or the `l` key. A look's clips are in `deck/steps-<look>/`; the plotter look's are in
`deck/steps/`.

## Plotter

The default. White line drawings on black,
after computer plots of the 1960s. For a talk given live, one step per press.

| | |
|---|---|
| ![A viewer and a chunked dataset](deck/steps/viewer/step_04.png) | ![Image data on a box](deck/steps/volume/step_01.png) |

| | |
|---|---|
| Ground | black `#000000` |
| Lines and lettering | white `#ffffff`, grey `#b8b8b8` for secondary |
| Colour | image data only: magenta `#ff40ff`, green `#00e060` |
| Fonts | Michroma (names), Courier Prime (numbers) |
| Shapes | square corners, nothing filled, hatching for shading |
| Highlight | none: a thicker line, or hatching |

## Blueprint

White line on blue drafting paper: a fine grid with a stronger line every fourth, and hand
lettering. The grid is behind every scene and every slide, and lines up between them.

| | |
|---|---|
| ![Three stages on blue grid paper](deck/steps-blueprint/schematic/step_02.png) | ![A viewer and a chunked dataset on blue grid paper](deck/steps-blueprint/viewer/step_04.png) |

## Explainer

After the look of explainer videos such as Adom Industries' "Claude made this radio… but does it
work?": a navy ground that deepens downward, one teal for whatever is active, round-cornered
boxes, a clean sans for names and a monospace for numbers. It borrows that video's palette and
feel; the signal-chain row of icons and the pill tags it uses are not built.

| | |
|---|---|
| ![Three stages on navy with teal hatching](deck/steps-explainer/schematic/step_02.png) | ![A viewer and a chunked dataset on navy](deck/steps-explainer/viewer/step_04.png) |

## Chalkboard

Chalk white on a dark green board, yellow chalk for whatever is active, chalk lettering.

| | |
|---|---|
| ![Three stages in chalk](deck/steps-chalkboard/schematic/step_02.png) | ![A viewer and a chunked dataset on a green board](deck/steps-chalkboard/viewer/step_04.png) |

## Film

Not one of the four above: it has its own code and is shown here as pictures only. Made for a pair of narrated films about a registration pipeline. Dark blue-grey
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

## Making a new look

1. Add an entry to `LOOKS` in `scenes/plot_look.py`: colours, the two fonts, the corner radius
   and the backdrop (none, `grid` or `gradient`). Put new font files in `deck/fonts`.
2. Add a `:root[data-look=...]` line with the same values to the CSS in `deck/index.html`, and
   the name to `LOOKS` in its script.
3. `sh scenes/render_examples.sh <name>` renders every example into `deck/steps-<name>/`.
4. Open the deck with `?look=<name>` and look at clip and slide together.

For more than that (filled shapes, other arrowheads, a new backdrop), change the helpers in
`scenes/`. Decide what a highlight is and use only that, and decide what colour means and use it
for nothing else.
