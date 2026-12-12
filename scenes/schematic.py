"""Pieces for schematics in the plotter look: a chain of stage boxes with arrows between them,
a picture under each stage, hatching for "running now" and for shading, a counter under a stage.

Nothing is filled with colour or grey. Shading is hatching; emphasis is line weight or a brief
``Indicate``; "kept, not recomputed" is a thing left exactly as it was while its neighbours change.

    from plot_look import *
    from schematic import *
"""

from __future__ import annotations

import numpy as np
from manim import DOWN, RIGHT, UP, Ellipse, Line, Polygon, Rectangle, RoundedRectangle, Square, VGroup, VMobject

from plot_look import ACCENT, BG, FG, MUTED, PANEL, STYLE, name, number

BOX = 3.0  # line weight of boxes and the arrows between them
THIN = 1.5  # ticks, hatching
SLANT = 10  # degrees off vertical of every hatch line, so all hatching reads as one texture


def _rng(*values) -> np.random.Generator:
    """Random numbers that depend only on where and how big a thing is, so that a shape drawn
    again for the next frame wobbles the same way."""
    return np.random.default_rng(abs(hash(tuple(round(float(v), 2) for v in values))) % (2**32))


def outline(width: float, height: float, centre=(0.0, 0.0, 0.0), weight: float = BOX, panel: bool = True) -> VMobject:
    """A rectangle in the look's style: a plain one (plot), a filled round-cornered panel
    (solid), or one drawn by hand, its sides a little off straight (hand)."""
    centre = np.asarray(centre, dtype=float)
    if STYLE == "solid":
        r = min(0.14, width / 4, height / 4)
        m = RoundedRectangle(corner_radius=r, width=width, height=height, stroke_color=FG, stroke_width=weight * 0.6)
        return m.set_fill(PANEL, opacity=1.0 if panel else 0.0).move_to(centre)
    if STYLE == "hand":
        rng = _rng(width, height, *centre)
        w, h = width / 2, height / 2
        pts = []
        for (x0, y0), (x1, y1) in (((-w, h), (w, h)), ((w, h), (w, -h)), ((w, -h), (-w, -h)), ((-w, -h), (-w, h))):
            for t in np.linspace(0, 1, 7)[:-1]:
                pts.append(np.array([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 0.0]) + np.append(rng.normal(0, 0.014, 2), 0))
        pts.append(pts[0] + np.array([0.03, -0.02, 0.0]))  # the pen does not quite close the shape
        return VMobject(stroke_color=FG, stroke_width=weight).set_points_smoothly(pts).shift(centre)
    return Rectangle(width=width, height=height, stroke_color=FG, stroke_width=weight).move_to(centre)


def stage_box(label: str, width: float, height: float = 0.7, size: float = 24) -> VGroup:
    """A stage of a pipeline: a box in the look's style with its name inside, shrunk to fit."""
    box = outline(width, height)
    text = name(label, size)
    if text.width > width - 0.25:
        text.scale_to_fit_width(width - 0.25)
    return VGroup(box, text.move_to(box))


def link(tail, head, width: float = BOX, length: float = 0.21) -> VGroup:
    """The arrow from one box to the next: a shaft of the boxes' weight and a solid narrow head,
    three long to one wide. Every arrow in a deck should come from here, so the heads match."""
    tail, head = np.asarray(tail, dtype=float), np.asarray(head, dtype=float)
    u = (head - tail) / np.linalg.norm(head - tail)
    side = np.array([-u[1], u[0], 0.0]) * length / 6
    return VGroup(
        Line(tail, head - u * length * 0.8, stroke_width=width, color=FG),
        Polygon(head, head - u * length + side, head - u * length - side, stroke_width=0, fill_color=FG, fill_opacity=1),
    )


def vector(tail, head, width: float = 1.8, halo: float = 2.0) -> VGroup:
    """An arrow for a displacement drawn over image data, as a plotter draws one: a stroke and an
    open head of two short strokes, each over a dark copy of itself so that it shows on bright
    tissue. Its first part starts at the tail: ``v[0].get_start()``."""
    tail, head = np.asarray(tail, dtype=float), np.asarray(head, dtype=float)
    n = np.linalg.norm(head - tail)
    u = (head - tail) / n
    barb = min(0.09 + 0.02 * width, 0.5 * n)
    strokes = [(tail, head)]
    for a in (150, -150):
        c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
        strokes.append((head, head + barb * np.array([c * u[0] - s * u[1], s * u[0] + c * u[1], 0])))
    return VGroup(*[Line(p, q, stroke_width=width + halo, color=BG) for p, q in strokes],
                  *[Line(p, q, stroke_width=width, color=FG) for p, q in strokes])


def chain(labels: list[str], widths: list[float], left: float, right: float, y: float, height: float = 0.7):
    """Stage boxes spread from ``left`` to ``right`` at height ``y`` with arrows between them.
    Returns (boxes, arrows, the x of each box)."""
    gap = (right - left - sum(widths)) / (len(labels) - 1)
    xs = [left + sum(widths[:i]) + i * gap + widths[i] / 2 for i in range(len(labels))]
    boxes = [stage_box(s, w, height).move_to(RIGHT * x + UP * y) for s, w, x in zip(labels, widths, xs)]
    arrows = VGroup(*[
        link(RIGHT * (xs[i] + widths[i] / 2 + 0.08) + UP * y, RIGHT * (xs[i + 1] - widths[i + 1] / 2 - 0.08) + UP * y)
        for i in range(len(labels) - 1)
    ])
    return boxes, arrows, xs


def framed(m, every: float = 0.25, tick: float = 0.07) -> VGroup:
    """A frame about ``m``: in the plot style a thin rectangle with short ticks pointing out
    along its edges, in the others a panel or a hand-drawn box."""
    w, h, c = m.width, m.height, m.get_center()
    if STYLE != "plot":
        return VGroup(outline(w, h, c, weight=THIN))
    g = VGroup(Rectangle(width=w, height=h, stroke_color=FG, stroke_width=THIN).move_to(c))
    for k in range(1, int(w / every - 1e-6) + 1):
        x = c[0] - w / 2 + k * every
        for y, d in ((c[1] - h / 2, DOWN), (c[1] + h / 2, UP)):
            g.add(Line(RIGHT * x + UP * y, RIGHT * x + UP * y + d * tick, stroke_width=THIN, color=FG))
    for k in range(1, int(h / every - 1e-6) + 1):
        y = c[1] - h / 2 + k * every
        for x, d in ((c[0] - w / 2, -RIGHT), (c[0] + w / 2, RIGHT)):
            g.add(Line(RIGHT * x + UP * y, RIGHT * x + UP * y + d * tick, stroke_width=THIN, color=FG))
    return g


def picture_frame(centre, side: float) -> VGroup:
    """The framed square under a stage that holds a drawing of its output."""
    return framed(Square(side).move_to(centre), every=side / 8)


def line_hatch(centre, w: float, h: float | None = None, gap: float = 0.1, width: float = THIN, color: str = ACCENT, rough: float = 0.0) -> VGroup:
    """Slanted parallel lines across a rectangle. ``rough`` moves their ends about, as a hand would."""
    h = w if h is None else h
    centre = np.asarray(centre, dtype=float)
    t = np.tan(np.radians(SLANT))
    reach = w / 2 + t * h / 2
    rng = _rng(w, h, *centre)
    g = VGroup()
    for x0 in np.linspace(-reach, reach, max(1, int(2 * reach / gap)) + 2)[1:-1]:
        lo, hi = max(-h / 2, (-w / 2 - x0) / t), min(h / 2, (w / 2 - x0) / t)
        if hi - lo > 1e-3:
            j = rng.normal(0, rough, 4) if rough else np.zeros(4)
            g.add(Line(centre + RIGHT * (x0 + t * lo + j[0]) + UP * (lo + abs(j[1])), centre + RIGHT * (x0 + t * hi + j[2]) + UP * (hi - abs(j[3])),
                       stroke_width=width, color=color))
    return g


def hatch(centre, w: float, h: float | None = None, gap: float = 0.1, width: float = THIN, color: str = ACCENT) -> VGroup:
    """Shading across a rectangle, in the look's style: slanted lines (plot), scribbled lines
    (hand), or a fill made of upright strips (solid). Drawn in piece by piece with
    ``LaggedStart(*[Create(l) for l in hatch(...)])`` it says "this is running now"."""
    h = w if h is None else h
    if STYLE == "solid":
        centre = np.asarray(centre, dtype=float)
        n = max(2, int(w / gap))
        return VGroup(*[Rectangle(width=w / n * 1.02, height=h, stroke_width=0, fill_color=color, fill_opacity=0.4)
                        .move_to(centre + RIGHT * (-w / 2 + (k + 0.5) * w / n)) for k in range(n)])
    return line_hatch(centre, w, h, gap, width, color, rough=0.2 * gap if STYLE == "hand" else 0.0)


def oval(centre, a: float, b: float, width: float = 2.5, sides: int = 14, color: str = FG) -> VMobject:
    """An oval in the look's style: a closed run of straight strokes (plot), a smooth one
    (solid), or one drawn by hand."""
    centre = np.asarray(centre, dtype=float)
    if STYLE == "solid":
        return Ellipse(width=2 * a, height=2 * b, stroke_color=color, stroke_width=width).move_to(centre)
    ts = np.linspace(0, 2 * np.pi, sides + 1)
    if STYLE == "hand":
        rng = _rng(a, b, *centre)
        r = 1 + rng.normal(0, 0.035, sides + 1)
        pts = [centre + RIGHT * a * r[i] * np.cos(t) + UP * b * r[i] * np.sin(t) for i, t in enumerate(ts + 0.25)]
        return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(pts)
    pts = [centre + RIGHT * a * np.cos(t) + UP * b * np.sin(t) for t in ts]
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)


def oval_hatch(centre, a: float, b: float, gap: float = 0.08, width: float = THIN, color: str = ACCENT) -> VGroup:
    """Shading clipped to an oval: a filled object, a mask, a probability (denser is higher).
    Hatching in the plot and hand styles, a fill in the solid one (fainter for a wider gap)."""
    centre = np.asarray(centre, dtype=float)
    if STYLE == "solid":
        return VGroup(Ellipse(width=2 * a, height=2 * b, stroke_width=0, fill_color=color, fill_opacity=float(np.clip(0.045 / gap, 0.2, 0.75))).move_to(centre))
    t = np.tan(np.radians(SLANT))
    g = VGroup()
    for x0 in np.arange(-a - t * b, a + t * b, gap):
        # the line x = x0 + t y meets the oval where (x / a)^2 + (y / b)^2 = 1
        qa, qb, qc = (t / a) ** 2 + 1 / b**2, 2 * t * x0 / a**2, (x0 / a) ** 2 - 1
        disc = qb * qb - 4 * qa * qc
        if disc > 1e-6:
            v0, v1 = (-qb - np.sqrt(disc)) / (2 * qa), (-qb + np.sqrt(disc)) / (2 * qa)
            g.add(Line(centre + RIGHT * (x0 + t * v0) + UP * v0, centre + RIGHT * (x0 + t * v1) + UP * v1,
                       stroke_width=width, color=color))
    return g


def counter(times: int, size: float = 22, color: str = FG):
    """The line under a stage that says how often it has run."""
    return number(f"ran {times} time" + ("" if times == 1 else "s"), size, color)


__all__ = [n for n in dir() if not n.startswith("_") and n not in ("annotations", "np", "FG", "MUTED", "ACCENT", "BG", "PANEL", "STYLE", "name", "number")]
