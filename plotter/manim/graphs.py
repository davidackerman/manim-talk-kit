"""Pieces for graphs in the plotter look: bars on a time axis, shaded by hatching.

    from plot_look import *
    from graphs import *
"""

from __future__ import annotations

import numpy as np
from manim import DOWN, LEFT, RIGHT, UP, Line, Rectangle, VGroup

from plot_look import FG, STROKE, name, number
from schematic import hatch


class TimeAxis:
    """Where a value sits along a horizontal axis ``length`` wide, centred on x = 0, at height ``y``."""

    def __init__(self, length: float, lo: float, hi: float, y: float = 0.0):
        self.length, self.lo, self.hi, self.y = length, lo, hi, y

    def x(self, value: float) -> float:
        return -self.length / 2 + self.length * (value - self.lo) / (self.hi - self.lo)


def bar(axis: TimeAxis, start: float, stop: float, y: float, height: float = 0.32) -> VGroup:
    """A span of time from ``start`` to ``stop``: a hatched bar between two upright end marks."""
    x0, x1 = axis.x(start), axis.x(stop)
    centre = np.array([(x0 + x1) / 2, y, 0.0])
    inset = min(0.06, (x1 - x0) / 4)
    body = Rectangle(width=x1 - x0 - 2 * inset, height=height, stroke_color=FG, stroke_width=1.5).move_to(centre)
    ends = VGroup(*[Line(RIGHT * x + UP * (y - height), RIGHT * x + UP * (y + height), stroke_width=STROKE * 1.6, color=FG)
                    for x in (x0, x1)])
    return VGroup(body, hatch(centre, x1 - x0 - 2 * inset, height, gap=0.09), ends)


def bar_label(what: str, value: str, under: VGroup, size: float = 22) -> VGroup:
    """A bar's name with its number below it, set under the bar's left end."""
    g = VGroup(name(what, size), number(value, size)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    return g.next_to(under, DOWN, buff=0.25).align_to(under, LEFT).shift(RIGHT * 0.1)


__all__ = ["TimeAxis", "bar", "bar_label"]
