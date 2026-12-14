# Styles

The deck plays any clip, so a talk can be in any style. Three are in this repository, each as
example scenes to copy from. A fourth, used for narrated films, is shown as pictures.

## The usual Manim style

[`scenes/classic.py`](scenes/classic.py). What Manim does out of the box, and what
3Blue1Brown's videos look like: a black ground, its own blues, teals, greens and yellows,
filled shapes with gradients, smooth curves, LaTeX lettering, cameras that move, real 3-D.
The scenes were written for this kit; none is copied from a 3Blue1Brown video.

| | | |
|---|---|---|
| ![The area under a curve](looks/gallery/classic_graph.gif) | ![A matrix moves the plane](looks/gallery/classic_transform.gif) | ![A neural network](looks/gallery/classic_network.gif) |
| ![Waves that add up](looks/gallery/classic_fourier.gif) | ![A surface in 3-D](looks/gallery/classic_surface.gif) | ![Four points on a sphere](looks/gallery/classic_sphere.gif) |
| ![A double pendulum](looks/gallery/classic_pendulum.gif) | ![A flow](looks/gallery/classic_field.gif) | ![Chance adds up](looks/gallery/classic_galton.gif) |

Good for mathematics and for anything where the shapes themselves are the subject. Needs a
LaTeX install.

## An explainer-video style

[`scenes/explainer.py`](scenes/explainer.py). Inspired by Adom Industries' YouTube video
["Claude made this radio… but does it work?"](https://www.youtube.com/results?search_query=Adom+Industries+Claude+made+this+radio+but+does+it+work).

| | |
|---|---|
| ![A pipeline](looks/gallery/explainer_chain.gif) | ![A comparison](looks/gallery/explainer_compare.gif) |

| | |
|---|---|
| Ground | navy `#0b1a33` deepening to `#0e2a55` |
| Lettering | `#eaf1f8`, softer `#9db0c6`, dim `#4f6682` |
| The one colour | teal `#3ddbd0`, for whatever is being talked about now |
| Panels | filled `#12284c`, round corners, a small label in the corner |
| Fonts | Poppins (words), IBM Plex Mono (numbers and labels) |
| Devices | a row of stages with the current one lit; pill tags; a plot with its peak named; the real thing in a panel beside the diagram |

Good for a process with stages and a few numbers.

## A 1960s plotter style

`scenes/example_*.py`, with helpers in `plot_look.py`, `schematic.py`, `graphs.py`, `solids.py`
and `pictures.py`. White line drawings on black, after computer plots of the 1960s. Made for a
talk about microscopy software, so its examples are about image data.

| | |
|---|---|
| ![A viewer and a chunked dataset](looks/gallery/viewer.gif) | ![Image data on a box](looks/gallery/volume.gif) |

| | |
|---|---|
| Ground | black `#000000` |
| Lines and lettering | white `#ffffff`, grey `#b8b8b8` for secondary |
| Colour | image data only: magenta `#ff40ff`, green `#00e060` |
| Fonts | Michroma (names), Courier Prime (numbers) |
| Shapes | square corners, nothing filled, hatching for shading |
| Highlight | none: a thicker line, or hatching |

## Film

Shown here as pictures only; its code is not in this repository. Made for a pair of narrated films about a registration pipeline. Dark blue-grey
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

## Starting a new style

1. Write a scene the way you want it to look. Nothing in the deck or in `render_steps.py`
   depends on the helpers here.
2. Keep the top fifth of the frame empty and cut the scene into steps with
   `self.next_section`.
3. Give its slide a `data-look` and add a line for it at the top of the CSS in
   `deck/index.html` (ground colour and two fonts), so the slide's title matches the clip.
4. Decide what a highlight is and use only that, and decide what colour means and use it for
   nothing else.
