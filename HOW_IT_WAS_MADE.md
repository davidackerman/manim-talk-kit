# How it was made

Notes on the tools, the tricks and the requests behind the plotter look. The [README](README.md)
has the rules of the look and how to use the files; this is the story of how they came about.

## Tools

Every animation is a Manim scene: a Python class that says what is drawn and what moves. Manim
renders it to video. The slides only play those videos.

| For | Tool |
|---|---|
| Animations | [Manim Community](https://www.manim.community/) 0.20, the community edition of the library Grant Sanderson wrote for [3Blue1Brown](https://www.3blue1brown.com/). Python scenes, rendered to MP4. |
| Lettering | Pango text only, no LaTeX. Fonts: Michroma and Courier Prime. |
| Pictures on 3-D figures | NumPy and Pillow, before Manim sees them. |
| Slides | One HTML file with a small script. No slide framework. |
| Cutting clips into steps | Manim sections (`--save_sections`), then PyAV for the still frames. |
| Screen recordings | ffmpeg. |
| Writing the code | Claude Code, from requests like the ones [below](#the-requests). |

Everything installs from conda-forge or pip. Nothing needs a GPU.

## The look

The reference was [VIEW-1108](https://aaronsb.github.io/view1108/), a recreation of NASA's VIEW
program plotting the Earth and Moon on a UNIVAC 1108. What was taken from it:

- white strokes on black, as a plotter or a vector screen draws them;
- curves as runs of straight strokes (an oval is a 14-sided polygon);
- shading by hatching, never by filling;
- tick-marked frames around plots;
- lettering of the era: a wide technical face for names, a typewriter face for numbers.

What was left out on purpose: glow, bloom, scan lines, amber or green phosphor. They read as a
"retro" filter. The plain version reads as a figure.

Colour is kept for real image data, magenta for one image and green for the other, so that the
data is the only coloured thing on any slide.

## A small vocabulary

The same few marks mean the same thing in every clip, so the audience learns them once.

| Mark | Means |
|---|---|
| dashed outline | asked for, not computed yet |
| hatching drawn in | being computed now |
| a picture | computed |
| a thing left untouched while its neighbours change | kept, not computed again |
| "ran 2 times" under a box | how often a stage has run |
| thick rectangle | what the viewer is looking at |
| thin grey grid | chunks |

`ExampleViewer` and `ExampleSchematic` show all of them.

## Image data in a clip

The pictures of data in the stepped slides are made the same way every time (`pictures.py`).

1. **Compute first, draw second.** A separate script runs the real algorithm on a real crop and
   saves every stage as an array: the two images before, after the coarse fit, after the fine
   fit. The scene only shows saved arrays. Nothing is drawn to look right.
2. **Contrast.** Each image is scaled to 0–1 between two percentiles (`unit`), as a viewer's
   contrast setting does. Use one pair of limits for all stages of one image, or a change of
   contrast reads as a change in the data.
3. **Two colours.** One image in magenta, the other in green, added (`two_colour`). Where they
   line up the picture is white; where they do not, the two colours show side by side. This
   also works for colour-blind viewers.
4. **Into Manim** as an `ImageMobject`. Cubic resampling for a smooth picture, nearest when the
   pixels are the point (a coarse level).
5. **Lines over it.** Frames, block cuts and hatching are added after the picture, so they sit
   on top.
6. **A step is a swap.** Going from "before" to "after" is a cross-fade between two saved
   pictures, or a short run of saved pictures shown one after another at a fixed time each.
7. **Outlines, if wanted** (`outlines`): blur the image a little, find where it crosses two
   levels, and draw those lines. It looks plotted by hand. The talk kept the real pixels and
   had this as an alternative.

The examples here use made-up nuclei (`tissue`, and `moved` for a second image that does not
line up), so the folder holds no one's data.

## Drawings in place of data, and deformations

Some steps are clearer without data. `ExampleDrawn` has none, and no colour either. It is the
talk's registration drawing: an invented band of tissue, jagged above and smooth below, with
small closed contours inside. The fixed one is a solid line and the moving one is dashed. A
shape is a list of points joined by straight strokes, and a transform is a function applied to
the points, so the drawing is made again for every frame.

- **Rigid fit:** the moving drawing starts turned half round and off to one side, and comes
  over as one stiff piece.
- **Coarse solve:** four bends are taken out, the longest wave first.
- **Block fits:** a grid appears over the view, and the small contours settle one block at a
  time, from the middle outward. Outside the view they stay slightly off.

It runs in one press, each stage starting before the last has finished, with the stage's name
at the lower left. The dashes are runs of the shape's own points and not a dash pattern, so they
stay put on the shape as it bends.

`ExampleDeform` is the same on images. The order is always arrows first, then the result:

1. Show the two images, not lined up.
2. Draw the displacement as arrows on a coarse grid. If they are drawn longer than they are,
   say by how much ("arrows x 4").
3. Apply the deformation a part at a time (a run of saved pictures), shrinking the arrows with
   it, and let one number follow along.

A deformed grid was tried and dropped: arrows say where things go, a bent grid does not.

One press or several: `ExampleDrawn` runs in one press. `ExampleDeform` gives each stage its own
press. Use one press when the stages are not each worth a sentence.

`ExampleDeform3D` is the same on a volume. The three faces are slices of a real 3-D array, read
through the field. Each arrow is a 3-D vector whose two ends go through the box's projection, so
an arrow pointing into the box leans up and to the right, as depth does.

## A viewer that pans and zooms

`ExampleViewer` is the pattern for "what a viewer such as Neuroglancer asks for". One array
holds what has been computed so far. The dataset on the left shows all of it; the viewer on the
right shows the part inside the view rectangle, enlarged. Panning or zooming changes four
numbers (left, bottom, width, height) and both pictures are drawn again each frame. Computing a
chunk copies its pixels into the array: block-averaged for a coarse level, as they are for a
fine one.

## More kinds of clip

These came from going back through three sets of animations (the talk, an earlier pair of
narrated films, and a set of slides about image-quality checks) and rebuilding the ones worth
keeping on made-up data. Each is a scene in `example_extra.py`.

| Kind | How |
|---|---|
| **A search and its map of scores** | One square per offset. One number, animated from 0 to the count, turns on the squares below it, moves the candidate box, and places the ring. The best-so-far for every step is worked out beforehand, so nothing is searched while drawing. The map is stretched to its own range, and a bar gives its two ends. |
| **Slices and a measure of each** | A chart of one number per slice with a dashed threshold and hatching over the slices past it. Stepping through the slices swaps the picture and moves a dot and drop line on the chart. |
| **A zoom that stays sharp** | The width in view shrinks by the same factor every frame, so the zoom looks steady. Far out, the whole image is averaged down. Close in, the part around the box exists four times finer, and the view blends to it before the coarse one runs out of pixels. A zoom is only as sharp as the finest level you have. |
| **A volume, turning** | For each frame the volume is resampled at the new angle and the brightest value along each line of sight is kept. The box's corners go through the same rotation; the edges at the far corner are thin and grey. |
| **Data bent into a shape** | Each pixel of the strip has two numbers: how far along and how far across. The path is blended from a straight line to the shape, and each frame every screen pixel finds its nearest point on the path and reads the strip there. |

Not rebuilt here, but done the same way and worth knowing:

- **A list of stages with the current one marked**, and a cost table with a bar per row: boxes
  and text at fixed column positions, no table object.
- **A blink comparison**: two pictures swapped in place under fixed reference lines, so a shift
  shows as movement against the lines.
- **A grid of patches with a verdict**: cells outside the object dimmed, flagged cells outlined.
- **A tile layout**: tile rectangles scaled to the frame, overlaps drawn as their intersections.
- **Blending weights at a seam**: one trapezoid per block, crossing where blocks overlap.
- **A token moving along an arrow**: a small box follows the arrow's path and shrinks on the way.
- **Timings replayed**: each batch's animation lasts as long as the batch was measured to take,
  times a stated speed-up.
- **Equations in slides**: typeset in the HTML with KaTeX, not in the clip.

## 3-D figures

There is no 3-D renderer. Every 3-D figure is a flat drawing in an oblique view: the front face
is drawn true to scale and depth goes up and to the right at half scale (`BACK` in `solids.py`).
A box is nine lines.

**Data on all three faces** (`volume_box`). Take three slices of the volume: its first plane for
the front, its first row for the top, its last column for the side. Shear each onto its face
with an affine transform in Pillow, paste the three into one picture, and hand Manim that picture.
Then draw the box's edges over it. To step through a volume, cut the faces again from the planes
that are left and draw a shallower box.

**A whole volume that is mostly empty.** Faces show nothing when the tissue is in the middle.
The talk drew those as a maximum projection instead: every plane is placed where the oblique view
puts it and the brightest value along each line of sight is kept. (Not in this folder; it is
`scipy.ndimage.affine_transform` per plane and `np.maximum`.)

**Arrows.** A 3-D displacement goes through the same projection as the box, so it lands in the
right place on the drawing. Small displacements are drawn longer than they are, and the frame says
by how much.

Things that mattered:

- The face that shows the data best should face the viewer. A tilted view looked better and read
  worse.
- A thin volume drawn to scale is a sliver. Say so, or draw its depth at a stated scale.
- Zoom until a misalignment is visible as magenta and green side by side. At low zoom
  everything looks white.

## Timing a clip to what is said

A clip that runs at its own pace leaves the speaker waiting or rushing. These are paced to
speech.

1. Write the line you will say over each step, as you would say it.
2. Estimate its length: about 2.5 words a second, or read it aloud against a clock.
3. Give the step that length as a target. Its animations are sized to end at about that time,
   and no later.
4. End every step on a short hold (0.8 s), so the last frame is settled before the press.
5. `render_steps.py` prints each step's length. Compare it with the line, and change the
   animation or the line.

The step, not the clock, ends the sentence: the slide holds on the last frame until the next
press, so a slow sentence costs nothing. A pause inside a step cannot be fixed while speaking,
so there are none.

The narrated films ([below](#a-second-look-narrated-films)) go one further and take the length
from the recorded sentence itself.

## The deck

Each slide is a `<section>`. A clip slide plays one step of its clip per key press and holds on
the last frame, so the pace is the speaker's.

- **Stills between steps.** Each step has a PNG of the frame it ends on. The slide shows the PNG
  and swaps in the video only when the step plays. This avoids a flash of the previous clip
  on each press.
- **Nothing plays by itself.** A slide waits for a press before its first step.
- **A cue for the speaker.** A small grey arrow at the bottom right appears when a step has
  finished and the next press will play the next one. Two arrows mean the next press leaves
  the slide.
- **The bar along the bottom.** Optional: a slide with the class `progress` keeps it on screen.
  On other slides, move the pointer to the bottom edge and a thin bar shows how far
  the clip or movie has played. Click or drag it to seek. `k` pauses and resumes, `,` and `.`
  skip back and forward, `r` replays the step.
- **Captions belong to steps.** Each step has its own line of text, and a line can wait for a
  moment inside the step (`at`).
- **Lines one press at a time.** `class="frag"` on any element.
- **Slides you can touch.** Buttons, sliders and a canvas, drawn in the same look: a selected
  button is hatched. A slider keeps the arrow keys only while it is held. The three examples are
  buttons that switch a picture, a slider that sets a threshold over a grid of patches, and rows
  of tiles where a button picks the kind of motion (shift, lean, turn, stretch, bend), another
  its direction, and others pull the tiles apart or play it.
- **Fixed size.** The slide is 1920 × 1080 and is scaled to the window, so nothing reflows on a
  projector.

## Tricks

- Draft at 720p and 15 fps. Render at 1080p and 30 fps when the content has settled.
- Anything that counts frames runs twice as fast at twice the frame rate. Count time.
- Typeset small text large and scale it down, or Pango spaces the letters unevenly.
- Check a font with real strings. Some lose their word spaces in Manim.
- Place things from measured widths, not from hand-typed coordinates.
- Put pictures in first and lines last, so edges are drawn over data.
- Leave the top fifth of a clip empty for the slide's title and caption.
- One arrowhead, one hatch slant, two line weights. Variety reads as meaning.
- An arrow needs an obvious tail and head, and a label if it is scaled.
- Look at the last frame of every step before calling a clip done. Overlaps hide at low
  resolution.

## The requests

The code was written by Claude Code. These are the kinds of requests that shaped it, lightly
tidied. Most are corrections after seeing a draft, which is where the look came from.

**The look**

- "I'm wondering about a retro style, like this thing I saw of the Moon landing" (with the
  VIEW-1108 link).
- "I want the font to be 60s computer style, like they would have had for the Moon landing."
- "I don't want bloom per se, just the old-school NASA computer font and rendering style."
- "I don't want the yellow colours."
- "I like the hand-drawn, rough computer lines."
- "If you find a NASA style guide from the 60s it could help with arrow styles."
- "Is the font of the slides matching the font of the videos?"

**Clips**

- "It would be better if I have to press next to go to the next one, rather than having one long
  video."
- "For a member of the audience, imagine they don't know what's going on. Have a title, and when
  each thing happens say what's happening in words."
- "Say how many times things happen."
- "You can make them lower resolution at first."
- "Make sure which way arrowheads point is correct."
- "Label it as arrows scaled by X."
- "The grid being deformed is ugly. Show arrows for the deformation, then see it applied."
- "It transitions, then seems to stop, then snaps to a new image."
- "This animation is too fast by maybe a factor of two."
- "Make sure the order and layout make sense."

**3-D**

- "Do a version where everything is 3-D. I want all the 2-D images to show the actual 3-D data."
- "I like the cube, but I want the face we were looking at facing us, since that showed it well."
- "It's hard to tell in the 3-D ones that they aren't aligned. Maybe zoom in more."
- "Try a region where there's more data. This one is mostly empty."

**Words**

- "Too many words everywhere."
- "Make the title bigger so it stands apart from the line that says what's happening."
- "Don't make every title the same shape."
- "Label every number."

**The deck**

- "Make sure videos don't start playing right away on a slide."
- "I need a hint, when I'm presenting, that the slide is ready for the next video. Maybe a little
  arrow somewhere."
- "Can you make the videos scrollable and pausable?"
- "When pressing next, the previous movie pops up for a split second."
- "Have each line appear when I click next."
- "Show a spaceship going from Earth to Moon while the live demo loads."

**After the talk, for these examples**

- "It isn't clear that the data is on all sides of the box."
- "I don't like the looks of that data."
- "Show changing views, like Neuroglancer."
- "There's nothing on that slide" (before the first press).

What worked: point at a reference, ask for a low-resolution draft, look at it, and say what is
confusing in plain words. Ask for one change at a time when the change is about meaning.

## A second look: narrated films

An earlier pair of films used a different look (dark blue-grey panels, one amber highlight;
pictures in [LOOKS.md](LOOKS.md)) and a narrator instead of a speaker. The method, in short:

- **The recording is the clock.** The script is a list of sentences. Each is spoken by a
  text-to-speech model ([Chatterbox](https://github.com/resemble-ai/chatterbox)) and its length is
  written to a file. A scene plays a sentence, runs its animations, and holds until the sentence
  ends. Rewording a line re-times the film.
- **Cues inside a sentence** are fractions of its length, so a visual lands on the word that
  names it even after a re-record.
- **Subtitles** are written from the same script on every render.
- **Check the sound.** Manim drops a sound without warning when it skips a cached animation. A
  small script samples the audio under every subtitle and fails on silence.

The voice in those films was cloned from a recording of a colleague. A cloned voice needs the
speaker's consent wherever it is published, so no audio is in this folder.

## The title slide

Least important, so last. The deck opens black. The first press fades the title up (`poweron` in
the CSS, 1.2 s), with no flashing. `p` blacks the screen again at any time.
