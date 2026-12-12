"""The look for Manim scenes: line art on a plain ground. The default, plotter, is white on black,
as a computer plot filmed from a screen; LOOKS below has the others.

Colour is kept for image data. Everything drawn (lines, axes, lettering) is white or grey.
Text is Pango ``Text``, so no LaTeX install is needed.

    from plot_look import *

    class MyScene(Scene):
        def construct(self):
            self.next_section("first press")
            self.play(Create(frame(6, 3)))
"""

from __future__ import annotations

import glob
import os

import manimpango
import numpy as np
from manim import RESAMPLING_ALGORITHMS, DOWN, LEFT, ImageMobject, Line, Rectangle, Scene, Text, VGroup, config

# --- looks -------------------------------------------------------------------
# One look is chosen for a render with the environment variable TALK_LOOK (default: plotter).
# A scene never names a colour or a font itself, so the same scene renders in every look.
LOOKS = {
    # a 1960s computer plot: white line on black, square corners, nothing but line
    "plotter": dict(bg="#000000", fg="#ffffff", muted="#b8b8b8", hair="#808080", accent="#ffffff",
                    names="Michroma", numbers="Courier Prime", corner=0.0, backdrop=None),
    # a blueprint: white line on blue drafting paper with its grid, hand lettering
    "blueprint": dict(bg="#1a4a8f", fg="#f2f7ff", muted="#bcd3f2", hair="#86a9dc", accent="#f2f7ff",
                      names="Architects Daughter", numbers="Architects Daughter", corner=0.0, backdrop="grid"),
    # an explainer video: navy that deepens downward, one teal for what is active, round corners
    "explainer": dict(bg="#0b1a33", fg="#eaf1f8", muted="#9db0c6", hair="#4f6682", accent="#3ddbd0",
                      names="Poppins", numbers="IBM Plex Mono", corner=0.14, backdrop="gradient"),
    # a chalkboard: chalk white on dark green, yellow chalk for what is active, chalk lettering
    "chalkboard": dict(bg="#22382d", fg="#f3f0e4", muted="#c4cbbd", hair="#7f9486", accent="#f2d16b",
                       names="Caveat Brush", numbers="Patrick Hand", corner=0.0, backdrop=None),
}
LOOK = os.environ.get("TALK_LOOK", "plotter")
if LOOK not in LOOKS:
    raise SystemExit(f"TALK_LOOK={LOOK!r}: choose one of {', '.join(LOOKS)}")
_L = LOOKS[LOOK]

# --- palette -----------------------------------------------------------------
BG, FG, MUTED, HAIR = _L["bg"], _L["fg"], _L["muted"], _L["hair"]
ACCENT = _L["accent"]  # what is active now (hatching); the line colour itself in a look with no accent
CORNER = _L["corner"]  # the radius of a stage box's corners; 0 is square
GROUND_BELOW = "#0e2a55"  # explainer: the ground's colour at the bottom of the frame
FIXED = "#ff40ff"  # image data only: the reference image
MOVING = "#00e060"  # image data only: the image compared with it (white where they agree)

# --- type --------------------------------------------------------------------
NAMES = _L["names"]  # titles and names of things
NUMBERS = _L["numbers"]  # numbers, units, captions

FONT_DIR = os.environ.get("PLOT_FONT_DIR") or os.path.join(os.path.dirname(__file__), "..", "deck", "fonts")
for _f in sorted(glob.glob(os.path.join(FONT_DIR, "*.ttf"))):
    manimpango.register_font(_f)

config.background_color = BG


# --- backdrop ----------------------------------------------------------------
def backdrop():
    """What lies behind everything in this look: nothing, drafting-paper grid, or a gradient."""
    kind = _L["backdrop"]
    w, h = config.frame_width, config.frame_height
    if kind == "grid":  # a fine grid every quarter unit, a stronger line every whole unit, through the centre
        g = VGroup()
        for step, opacity in ((0.25, 0.10), (1.0, 0.26)):
            n = int(w / 2 / step) + 1
            for k in range(-n, n + 1):
                if step == 0.25 and k % 4 == 0:
                    continue
                x = k * step
                g.add(Line([x, -h / 2, 0], [x, h / 2, 0], stroke_width=1.0, color=FG, stroke_opacity=opacity))
                if abs(x) <= h / 2:
                    g.add(Line([-w / 2, x, 0], [w / 2, x, 0], stroke_width=1.0, color=FG, stroke_opacity=opacity))
        return g.set_z_index(-1000)
    if kind == "gradient":
        top, low = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], dtype=float) for c in (BG, GROUND_BELOW))
        t = np.linspace(0, 1, 270)[:, None, None]
        rows = np.repeat(((1 - t) * top + t * low).astype(np.uint8), 4, axis=1)
        im = ImageMobject(rows)
        im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["linear"])
        im.stretch_to_fit_width(w + 0.02).stretch_to_fit_height(h + 0.02)
        return im.set_z_index(-1000)
    return None


_plain_setup = Scene.setup


def _setup(self):  # every scene starts on the look's backdrop, without the scene saying so
    _plain_setup(self)
    b = backdrop()
    if b is not None:
        self.add(b)


Scene.setup = _setup

# Pango rounds glyph advances at small sizes, which spaces letters unevenly. Typeset larger and
# scale down: the same size on screen, with the font's own spacing. Pango also wraps a line wider
# than the render surface, so the surface is widened for the line while it is typeset.
_SHARP = 8


def _text(s: str, size: float, font: str, color: str, **kw) -> Text:
    longest = max(len(line) for line in s.split("\n")) or 1
    saved = config.pixel_width
    config.pixel_width = max(saved, int(longest * size * _SHARP * 1.2) + 1000)
    try:
        t = Text(s, font_size=size * _SHARP, font=font, color=color, **kw)
    finally:
        config.pixel_width = saved
    return t.scale(1 / _SHARP)


def name(s: str, size: float = 26, color: str = FG, **kw) -> Text:
    """A name or a title, in the look's face for names."""
    return _text(s, size, NAMES, color, **kw)


def number(s: str, size: float = 24, color: str = FG, **kw) -> Text:
    """A number with its unit, or a caption, in the look's face for numbers."""
    return _text(s, size, NUMBERS, color, **kw)


# --- drawing -----------------------------------------------------------------
STROKE = 3.0


def frame(width: float, height: float, ticks: int = 3, tick: float = 0.12, color: str = FG) -> VGroup:
    """A plot frame: a rectangle with ``ticks`` inward tick marks on every side."""
    box = Rectangle(width=width, height=height, stroke_color=color, stroke_width=STROKE)
    marks = VGroup()
    for k in range(1, ticks + 1):
        x = -width / 2 + width * k / (ticks + 1)
        y = -height / 2 + height * k / (ticks + 1)
        for sy in (-1, 1):
            a = np.array([x, sy * height / 2, 0.0])
            marks.add(Line(a, a - np.array([0.0, sy * tick, 0.0]), stroke_color=color, stroke_width=STROKE))
        for sx in (-1, 1):
            a = np.array([sx * width / 2, y, 0.0])
            marks.add(Line(a, a - np.array([sx * tick, 0.0, 0.0]), stroke_color=color, stroke_width=STROKE))
    return VGroup(box, marks)


def axis(length: float, values: list[float], unit: str = "", color: str = FG) -> VGroup:
    """A horizontal axis from ``values[0]`` to ``values[-1]`` with a labelled tick at each value."""
    lo, hi = values[0], values[-1]
    line = Line(LEFT * length / 2, -LEFT * length / 2, stroke_color=color, stroke_width=STROKE)
    g = VGroup(line)
    for v in values:
        x = -length / 2 + length * (v - lo) / (hi - lo)
        t = Line(np.array([x, 0.0, 0.0]), np.array([x, 0.14, 0.0]), stroke_color=color, stroke_width=STROKE)
        lab = number(f"{v:g}", 20, MUTED).next_to(t, DOWN, buff=0.22)
        g.add(t, lab)
    if unit:
        g.add(number(unit, 20, MUTED).next_to(line, DOWN, buff=0.75).align_to(line, -LEFT))
    return g


__all__ = [n for n in dir() if not n.startswith("_")]
