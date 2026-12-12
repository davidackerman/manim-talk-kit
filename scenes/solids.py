"""Pieces for 3-D figures in the plotter look, drawn flat in an oblique view: a box is its front
face with the top and one side leaning back, so front faces stay true to scale and can carry a picture.

    from plot_look import *
    from solids import *
"""

from __future__ import annotations

import numpy as np
from manim import RIGHT, UP, ImageMobject, Line, Polygon, VGroup

from pictures import two_colour
from plot_look import ACCENT, FG

BACK = np.array([0.5, 0.5, 0.0])  # where one unit of depth goes on screen: up and to the right, at half scale


def box(width: float, height: float, depth: float, at=(0.0, 0.0, 0.0), stroke: float = 3.0, hidden: bool = False) -> VGroup:
    """A box seen from the front, a little above and to the right. ``at`` is the centre of its
    front face. The edges you could see are drawn; ``hidden`` adds the three behind, thinner."""
    c = np.asarray(at, dtype=float)
    w, h, d = RIGHT * width / 2, UP * height / 2, BACK * depth
    f = [c - w - h, c + w - h, c + w + h, c - w + h]  # front face, counter-clockwise from bottom left
    b = [p + d for p in f]
    seen = [(f[0], f[1]), (f[1], f[2]), (f[2], f[3]), (f[3], f[0]),  # front
            (f[3], b[3]), (f[2], b[2]), (f[1], b[1]),  # the three that lean back
            (b[3], b[2]), (b[2], b[1])]  # top's back edge, side's back edge
    g = VGroup(*[Line(p, q, stroke_width=stroke, color=FG) for p, q in seen])
    if hidden:
        g.add(*[Line(p, q, stroke_width=stroke / 2.5, color=FG) for p, q in ((f[0], b[0]), (b[0], b[1]), (b[0], b[3]))])
    return g


def front_face(width: float, height: float, at=(0.0, 0.0, 0.0)) -> Polygon:
    """The outline of a box's front face alone, for hatching, indicating or cutting it into blocks."""
    c = np.asarray(at, dtype=float)
    w, h = RIGHT * width / 2, UP * height / 2
    return Polygon(c - w - h, c + w - h, c + w + h, c - w + h, stroke_color=FG, stroke_width=3.0)


def block_lines(width: float, height: float, depth: float, nx: int, ny: int, at=(0.0, 0.0, 0.0), stroke: float = 1.5) -> VGroup:
    """The cuts that divide a box into ``nx`` by ``ny`` blocks, carried over its top and its side."""
    c = np.asarray(at, dtype=float)
    d = BACK * depth
    g = VGroup()
    for i in range(1, nx):
        x = -width / 2 + width * i / nx
        lo, hi = c + RIGHT * x - UP * height / 2, c + RIGHT * x + UP * height / 2
        g.add(Line(lo, hi, stroke_width=stroke, color=FG), Line(hi, hi + d, stroke_width=stroke, color=FG))
    for j in range(1, ny):
        y = -height / 2 + height * j / ny
        lo, hi = c - RIGHT * width / 2 + UP * y, c + RIGHT * width / 2 + UP * y
        g.add(Line(lo, hi, stroke_width=stroke, color=FG), Line(hi, hi + d, stroke_width=stroke, color=FG))
    return g


def face_picture(rgb: np.ndarray, width: float, height: float, at=(0.0, 0.0, 0.0)) -> ImageMobject:
    """A picture laid on a box's front face. Add it before the box, so the edges are drawn over it."""
    im = ImageMobject(rgb)
    im.stretch_to_fit_width(width).stretch_to_fit_height(height)
    return im.move_to(np.asarray(at, dtype=float))


def near_faces(volume: np.ndarray) -> list:
    """The three faces of a volume (depth, rows, columns) that the oblique view shows: its first
    plane as the front, its first row as the top and its last column as the side."""
    return [volume[0], volume[:, 0, :], volume[:, :, -1].T]


def volume_box(faces, width: float, height: float, depth: float, at=(0.0, 0.0, 0.0), sharp: int = 160) -> ImageMobject:
    """Pictures on all three faces of a box, as one image. ``faces``: the front (rows down, columns
    across), the top (rows going away, columns across) and the side (rows down, columns going away),
    each RGB bytes of any size; ``near_faces`` cuts them from a volume. Each is sheared onto its
    face with an affine transform, so the front stays true and the other two lean back. ``sharp``
    is pixels a screen unit. Add it before ``box(...)`` with the same numbers, so the edges are
    drawn over it."""
    from PIL import Image

    s = float(sharp)
    across, down = np.array([width * s, 0.0]), np.array([0.0, height * s])
    back = np.array([BACK[0], -BACK[1]]) * depth * s  # picture rows run downward
    corner = np.array([0.0, -back[1]])  # the front face's top left corner
    W, H = int(np.ceil(across[0] + back[0])), int(np.ceil(down[1] - back[1]))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for face, (o, u, v) in zip(faces, [(corner, across, down), (corner, across, back), (corner + across, back, down)]):
        h, w = face.shape[:2]
        inv = np.linalg.inv(np.array([u / w, v / h]).T)  # picture = o + M (column, row)
        c = -inv @ o
        coeff = (inv[0, 0], inv[0, 1], c[0], inv[1, 0], inv[1, 1], c[1])
        im = Image.fromarray(face).convert("RGBA").transform((W, H), Image.AFFINE, coeff, Image.BICUBIC)
        mask = Image.new("L", (w, h), 255).transform((W, H), Image.AFFINE, coeff, Image.NEAREST)
        out.paste(im, (0, 0), mask)
    im = ImageMobject(np.asarray(out))
    im.stretch_to_fit_width(W / s).stretch_to_fit_height(H / s)
    return im.move_to(np.asarray(at, dtype=float) + RIGHT * back[0] / s / 2 + UP * -back[1] / s / 2)



def box_hatch(width: float, height: float, depth: float, at=(0.0, 0.0, 0.0), gap: float = 0.12) -> VGroup:
    """Hatching over all three faces of a box that show, so the whole block reads as being worked
    on and not only its front."""
    from schematic import line_hatch as hatch  # lines in every style: a fill would hide the data

    c = np.asarray(at, dtype=float)
    w, h = RIGHT * width / 2, UP * height / 2
    g = VGroup(*hatch(c, width, height, gap=gap))
    reach = float(np.linalg.norm(BACK)) * depth  # how long the leaning edges are on screen
    for flat, place in (
        (hatch((0, 0, 0), width, reach, gap=gap), lambda p: c - w + h + RIGHT * (p[0] + width / 2) + BACK * depth * (p[1] / reach + 0.5)),
        (hatch((0, 0, 0), reach, height, gap=gap), lambda p: c + w - h + BACK * depth * (p[0] / reach + 0.5) + UP * (p[1] + height / 2)),
    ):
        for ln in flat:
            g.add(Line(place(ln.get_start()), place(ln.get_end()), stroke_width=ln.get_stroke_width(), color=ACCENT))
    return g


__all__ = ["BACK", "box", "front_face", "block_lines", "two_colour", "face_picture", "near_faces", "volume_box", "box_hatch"]
