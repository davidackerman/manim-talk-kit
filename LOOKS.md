# Looks

The method is the same for every look: scenes in [Manim](https://www.manim.community/), one
shared file of colours, fonts and helpers, and nothing in a scene that names a colour itself.
Changing the look is changing that one file.

## Plotter

The look in [`plotter/`](plotter/), with code and a template deck. White line drawings on black,
after computer plots of the 1960s. For a talk given live, one step per press.

| | |
|---|---|
| ![A viewer and a chunked dataset](plotter/deck/steps/viewer/step_04.png) | ![Image data on a box](plotter/deck/steps/volume/step_01.png) |

| | |
|---|---|
| Ground | black `#000000` |
| Lines and lettering | white `#ffffff`, grey `#b8b8b8` for secondary |
| Colour | image data only: magenta `#ff40ff`, green `#00e060` |
| Fonts | Michroma (names), Courier Prime (numbers) |
| Shapes | square corners, nothing filled, hatching for shading |
| Highlight | none: a thicker line, or hatching |

## Film

The first look, made for a pair of narrated films about a registration pipeline. Dark blue-grey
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

## Two more palettes, tried and not used

Both were drafts of the talk before the plotter look, with the same scenes.

| | Slate | Black |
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

1. Copy `plotter/manim/plot_look.py` and change the colours and the two fonts.
2. Decide what a highlight is (a colour, a weight, hatching) and use only that.
3. Decide what colour means, and use it for nothing else.
4. Render the examples and look at them side by side with a slide's CSS, so that clip and slide
   match in ground colour and fonts.
