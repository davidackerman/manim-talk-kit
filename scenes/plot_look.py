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
from manim import DOWN, LEFT, Line, Rectangle, Text, VGroup, config

# --- looks -------------------------------------------------------------------
# One look is chosen for a render with the environment variable TALK_LOOK (default: plotter).
# A scene never names a colour itself, so the same scene renders in every look.
#   ground, lines and lettering, secondary lettering, thin rules
LOOKS = {
    "plotter": ("#000000", "#ffffff", "#b8b8b8", "#808080"),  # a 1960s computer plot
    "blueprint": ("#103e75", "#f4f8ff", "#b9d0ee", "#7fa3d1"),  # white line on drafting blue
    "slate": ("#0f1b2d", "#e9eff5", "#a3b4c6", "#62768d"),  # dark navy, softer white
}
LOOK = os.environ.get("TALK_LOOK", "plotter")
if LOOK not in LOOKS:
    raise SystemExit(f"TALK_LOOK={LOOK!r}: choose one of {', '.join(LOOKS)}")

# --- palette -----------------------------------------------------------------
BG, FG, MUTED, HAIR = LOOKS[LOOK]
FIXED = "#ff40ff"  # image data only: the reference image
MOVING = "#00e060"  # image data only: the image compared with it (white where they agree)

# --- type --------------------------------------------------------------------
NAMES = "Michroma"  # titles and names of things
NUMBERS = "Courier Prime"  # numbers, units, captions

FONT_DIR = os.environ.get("PLOT_FONT_DIR") or os.path.join(os.path.dirname(__file__), "..", "deck", "fonts")
for _f in sorted(glob.glob(os.path.join(FONT_DIR, "*.ttf"))):
    manimpango.register_font(_f)

config.background_color = BG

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
    """A name or a title, in Michroma."""
    return _text(s, size, NAMES, color, **kw)


def number(s: str, size: float = 24, color: str = FG, **kw) -> Text:
    """A number with its unit, or a caption, in Courier Prime."""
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
