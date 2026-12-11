"""A deformation shown three ways in the plotter look: as a drawing that stands in for data, on an
image, and on a volume.

    python render_steps.py example_deform.py ExampleDrawn ../deck/steps/drawn
    python render_steps.py example_deform.py ExampleDeform ../deck/steps/deform
    python render_steps.py example_deform.py ExampleDeform3D ../deck/steps/deform3d
"""

import numpy as np
from manim import DOWN, LEFT, RIGHT, UP, FadeIn, FadeOut, GrowFromPoint, ImageMobject, LaggedStart, Line, Rectangle, Scene, Square, VGroup, VMobject

from scipy.ndimage import map_coordinates

from pictures import *
from plot_look import *
from schematic import vector
from solids import *


CENTRE = np.array([0.0, -1.4])  # of the fixed drawing
LONG, HALF = 10.6, 0.56  # the band's length and half its thickness
AS_FOUND = np.array([0.55, 2.15])  # where the moving drawing's middle starts, from the fixed one's; it is also turned half round
CELL = 0.8
VIEW = (-2.4, 2.4, -1.2, 1.2)  # where the blocks are fitted, about the fixed drawing's middle: left, right, bottom, top


def drawing():
    """An invented band of tissue: its outline (closed), jagged above and smooth below, and small
    closed contours inside it. Each is an array of points."""
    rng = np.random.default_rng(7)
    u = np.linspace(0, 1, 620)
    x = (u - 0.5) * LONG
    mid = 0.42 * np.sin(2 * np.pi * (u * 1.15 + 0.08)) + 0.12 * np.sin(2 * np.pi * u * 2.6)
    taper = (1 - np.abs(2 * u - 1) ** 10) ** 0.5  # round ends
    knots = np.linspace(0, 1, 70)
    ragged = np.interp(u, knots, rng.uniform(-0.09, 0.11, len(knots)))
    upper = mid + (HALF * (1 + 0.18 * np.sin(2 * np.pi * u * 3.3)) + ragged) * taper
    lower = mid - HALF * (1 + 0.12 * np.sin(2 * np.pi * (u * 2.1 + 0.3))) * taper
    outline = np.concatenate([np.stack([x, upper], 1), np.stack([x, lower], 1)[::-1]]) + CENTRE
    blobs = []
    for i, ub in enumerate(np.linspace(0.07, 0.93, 17)):
        ub += rng.uniform(-0.012, 0.012)
        c = np.array([(ub - 0.5) * LONG, np.interp(ub, u, mid) + (0.22 if i % 2 else -0.2) + rng.uniform(-0.05, 0.05)]) + CENTRE
        t = np.linspace(0, 2 * np.pi, 44, endpoint=False)
        r = rng.uniform(0.12, 0.17) * (1 + 0.16 * np.sin(2 * t + rng.uniform(0, 6)) + 0.08 * np.sin(3 * t + rng.uniform(0, 6)))
        blobs.append(c + np.stack([r * np.cos(t) * rng.uniform(1.0, 1.35), r * np.sin(t)], 1))
    return outline, blobs


def bends():
    """Four displacements, the longest wave first, as functions of a point: what a coarse-to-fine
    fit takes out, one after another."""
    rng = np.random.default_rng(3)
    out = []
    for wave, size in ((9.0, 0.24), (5.0, 0.15), (2.8, 0.1), (1.7, 0.065)):
        ph = rng.uniform(0, 2 * np.pi, 4)
        out.append(lambda p, wave=wave, size=size, ph=ph: size * np.stack(
            [0.55 * np.sin(2 * np.pi * p[:, 0] / wave + ph[0]) * np.cos(1.3 * p[:, 1] + ph[1]), np.sin(2 * np.pi * p[:, 0] / wave + ph[2]) * np.cos(0.9 * p[:, 1] + ph[3])], 1))
    return out


def strokes(pts, on=0, off=0, closed=True, width=3.0, color=FG) -> VMobject:
    """A line through the points, solid, or in dashes of ``on`` points with ``off`` between. The
    dashes are runs of the shape's own points, so they stay put on the shape as it bends."""
    if closed:
        pts = np.concatenate([pts, pts[:1]])
    runs = [pts] if not on else [pts[i : i + on + 1] for i in range(0, len(pts) - 1, on + off)]
    m = VMobject(stroke_color=color, stroke_width=width)
    for run in runs:
        if len(run) > 1:
            run = np.concatenate([run, np.zeros((len(run), 1))], 1)
            m.start_new_path(run[0])
            m.add_points_as_corners(run[1:])
    return m


class ExampleDrawn(Scene):
    """No data: two drawn outlines of the same band, the fixed one solid and the moving one dashed.
    In one press the moving one turns and shifts as a stiff piece, bends in four stages from coarse
    to fine, and its small contours settle block by block from the middle of the view outward."""

    def construct(self):
        outline, blobs = drawing()
        waves = bends()
        rng = np.random.default_rng(11)
        off = [rng.uniform(0.1, 0.14) * np.array([np.cos(a), np.sin(a)]) for a in rng.uniform(0, 2 * np.pi, len(blobs))]  # each small contour's own misfit
        state = {"turn": 1.0, "bend": [1.0] * 4, "off": [1.0] * len(blobs)}

        def moved_(pts, extra=0.0):
            q = pts + sum(w * f(pts) for w, f in zip(state["bend"], waves)) + extra
            a = state["turn"] * np.pi
            R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
            return (q - CENTRE) @ R.T + CENTRE + state["turn"] * AS_FOUND

        def moving():
            return VGroup(strokes(moved_(outline), 6, 4, width=2.6), *[strokes(moved_(b, s * d), 3, 2, width=2.6) for b, s, d in zip(blobs, state["off"], off)])

        fixed = VGroup(strokes(outline), *[strokes(b, width=2.4) for b in blobs])
        key = VGroup()
        for i, (word, dash) in enumerate((("moving", True), ("fixed", False))):
            w = number(word, 22)
            w.move_to(RIGHT * (5.6 - w.width / 2 - i * 3.1) + UP * -3.45)
            a = w.get_left() + LEFT * 0.95
            key.add(w, strokes(np.linspace(a[:2], a[:2] + [0.75, 0], 16), *((3, 2) if dash else (0, 0)), closed=False, width=2.6 if dash else 3.0))
        now = moving()
        self.add(fixed, now, key)

        def ease(x):
            x = float(np.clip(x, 0, 1))
            return x * x * x * (x * (6 * x - 15) + 10)

        x0, x1, y0, y1 = VIEW[0] + CENTRE[0], VIEW[1] + CENTRE[0], VIEW[2] + CENTRE[1], VIEW[3] + CENTRE[1]
        grid = VGroup(*[Line([x, y0, 0], [x, y1, 0], stroke_width=1.5, color=MUTED) for x in np.arange(x0 + CELL, x1 - 1e-6, CELL)],
                      *[Line([x0, y, 0], [x1, y, 0], stroke_width=1.5, color=MUTED) for y in np.arange(y0 + CELL, y1 - 1e-6, CELL)],
                      Rectangle(width=x1 - x0, height=y1 - y0, stroke_width=2.5, stroke_color=FG).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0]))
        cols, rows = int(round((x1 - x0) / CELL)), int(round((y1 - y0) / CELL))
        cells = sorted(((r, c) for r in range(rows) for c in range(cols)), key=lambda rc: (abs(rc[1] - (cols - 1) / 2) + abs(rc[0] - (rows - 1) / 2), rc))  # from the middle outward
        centres = [b.mean(0) for b in blobs]
        inside = [[i for i, p in enumerate(centres) if (p >= [x0 + c * CELL, y0 + r * CELL]).all() and (p < [x0 + (c + 1) * CELL, y0 + (r + 1) * CELL]).all()] for r, c in cells]
        words = {k: name(k, 24).move_to(LEFT * 5.6 + UP * -3.4, aligned_edge=LEFT) for k in ("rigid fit", "coarse solve", "block fits")}

        self.next_section("registered")  # one press: each stage starts before the one before it has finished
        seconds, word, mark = 10.0, None, None
        n = int(seconds * 15)
        for f in range(1, n + 1):
            t = f / n
            state["turn"] = 1 - ease(t / 0.36)
            for k in range(4):
                state["bend"][k] = 1 - ease((t - 0.30 - 0.09 * k) / 0.17)
            at = (t - 0.74) / 0.24 * len(cells)  # which block is being fitted, as a number that runs through them
            for j, members in enumerate(inside):
                for i in members:
                    state["off"][i] = 1 - ease(at - j)
            want = "rigid fit" if t < 0.33 else "coarse solve" if t < 0.72 else "block fits"
            if want != word:
                if word:
                    self.remove(words[word])
                word = want
                self.add(words[word])
            if t >= 0.70 and grid not in self.mobjects:
                self.add(grid)
            if mark is not None:
                self.remove(mark)
                mark = None
            if 0 <= at < len(cells):
                r, c = cells[int(at)]
                mark = Square(CELL, stroke_width=3.5, stroke_color=FG).move_to([x0 + (c + 0.5) * CELL, y0 + (r + 0.5) * CELL, 0])
                self.add(mark)
            self.remove(now)
            now = moving()
            self.add(now)
            self.wait(1 / 15)
        self.wait(0.8)


class ExampleDeform(Scene):
    """The same on image data: two images that do not line up, the arrows of the deformation
    between them, and the deformation applied a part at a time, with a number that follows it."""

    def construct(self):
        centre = np.array([-1.2, -0.85, 0.0])
        W, H = 7.2, 4.5
        fixed = tissue((300, 480), 70, radius=(16, 30), seed=3)
        by = field(fixed.shape, 9.0, seed=5)
        moving = warped(fixed, by)

        def picture(part):  # the moving image with ``part`` of the deformation still in it
            now = moving if part == 1 else warped(fixed, by, part)
            im = ImageMobject(two_colour(fixed, now))
            im.stretch_to_fit_width(W).stretch_to_fit_height(H)
            return im.move_to(centre), float(np.corrcoef(fixed.ravel(), now.ravel())[0, 1])

        box = frame(W, H).move_to(centre)
        key = VGroup(number("fixed", 22, FIXED), number("moving", 22, MOVING)).arrange(RIGHT, buff=0.35)
        key.next_to(box, DOWN, buff=0.3).align_to(box, LEFT)
        side = centre + RIGHT * (W / 2 + 0.6)
        label = name("correlation", 22).move_to(side + UP * 1.0, aligned_edge=LEFT)

        def reading(value):
            return number(f"{value:.2f}", 40).next_to(label, DOWN, buff=0.2).align_to(label, LEFT)

        self.add(box)

        self.next_section("the two images")
        im, r = picture(1.0)
        im.set_opacity(0)
        self.add(im, box)
        value = reading(r)
        self.play(im.animate.set_opacity(1), FadeIn(key), FadeIn(label), FadeIn(value), run_time=1.0)
        self.wait(0.5)

        self.next_section("arrows, then applied")  # one press, as the 3-D one
        times = 4  # arrows are drawn this many times their length, and the frame says so
        unit_ = W / fixed.shape[1]
        at = [(r_, c_) for r_ in range(30, 300, 60) for c_ in range(30, 480, 60)]

        drawn = VGroup()
        for r_, c_ in at:
            tail = centre + RIGHT * (c_ * unit_ - W / 2) + UP * (H / 2 - r_ * unit_)
            d = (RIGHT * by[1][r_, c_] + DOWN * by[0][r_, c_]) * unit_ * times
            if np.linalg.norm(d) > 0.14:
                drawn.add(vector(tail, tail + d))
        scale = number(f"arrows x {times}", 22, MUTED).move_to(side + DOWN * 0.6, aligned_edge=LEFT)
        self.play(*[GrowFromPoint(a, a[0].get_start()) for a in drawn], FadeIn(scale), run_time=1.3)
        self.wait(0.9)  # the arrows alone, before anything moves
        # the arrows stay where they are, fainter: the tissue is the thing to watch
        self.play(drawn.animate.set_stroke(opacity=0.4), run_time=0.3)
        n = 30
        for k in range(1, n + 1):
            t = k / n
            self.remove(im, value)
            im, r = picture(1 - t * t * (3 - 2 * t))
            value = reading(r)
            self.add(im, box, drawn, value)
            self.wait(1 / 15)
        self.play(FadeOut(scale), FadeOut(drawn), run_time=0.4)
        self.wait(0.6)


class ExampleDeform3D(Scene):
    """The same in 3-D: a made-up volume and a deformed copy on the three faces of a box, the
    deformation as 3-D arrows drawn through the box's own projection, then applied in one go."""

    def construct(self):
        w, h, d = 6.0, 3.6, 3.0
        at = np.array([-1.6, -1.25, 0.0])
        fixed = tissue((100, 144, 240), 700, radius=(8, 15), seed=7)  # depth, rows, columns
        nz, ny, nx = fixed.shape
        by = field(fixed.shape, 7.0, seed=3)
        u = w / nx  # screen units a voxel across the front

        # the three faces that show, as the voxels they are made of
        z, r, c = np.arange(nz, dtype=np.float32), np.arange(ny, dtype=np.float32), np.arange(nx, dtype=np.float32)
        planes = [np.meshgrid([0.0], r, c, indexing="ij"), np.meshgrid(z, [0.0], c, indexing="ij"), np.meshgrid(z, r, [nx - 1.0], indexing="ij")]
        shapes = [(ny, nx), (nz, nx), (nz, ny)]
        flow = [[map_coordinates(f, pl, order=1) for f in by] for pl in planes]  # the field on each face

        def faces(part):
            out, both = [], []
            for pl, fl, shape, flip in zip(planes, flow, shapes, (False, False, True)):
                a = map_coordinates(fixed, pl, order=1).reshape(shape)
                b = map_coordinates(fixed, [g + part * f for g, f in zip(pl, fl)], order=1, mode="nearest").reshape(shape)
                both.append((a.ravel(), b.ravel()))
                out.append(two_colour(a.T if flip else a, b.T if flip else b))
            score = float(np.corrcoef(np.concatenate([a for a, _ in both]), np.concatenate([b for _, b in both]))[0, 1])
            return volume_box(out, w, h, d, at), score

        def spot(zz, rr, cc):  # a voxel, where the box's projection puts it
            return at + RIGHT * (cc - nx / 2) * u + UP * (ny / 2 - rr) * u + BACK * d * zz / nz

        times = 4
        starts = [(0, rr, cc) for rr in range(24, ny, 48) for cc in range(24, nx, 48)] + [(zz, 0, cc) for zz in (33, 66) for cc in range(24, nx, 48)] + [(zz, rr, nx - 1) for zz in (33, 66) for rr in range(24, ny, 48)]

        drawn = VGroup()
        for zz, rr, cc in starts:
            f = by[:, zz, rr, cc] * times
            tail = spot(zz, rr, cc)
            head = spot(zz + f[0], rr + f[1], cc + f[2])
            if np.linalg.norm(head - tail) > 0.14:
                drawn.add(vector(tail, head, width=1.8 if zz == 0 else 1.4))  # thinner on the faces that lean away

        edges = box(w, h, d, at)
        key = VGroup(number("fixed", 22, FIXED), number("moving", 22, MOVING)).arrange(RIGHT, buff=0.35)
        key.next_to(edges, DOWN, buff=0.3).align_to(edges, LEFT)
        side = at + RIGHT * (w / 2 + BACK[0] * d + 0.6)
        label = name("correlation", 22).move_to(side + UP * 1.6, aligned_edge=LEFT)

        def reading(value):
            return number(f"{value:.2f}", 40).next_to(label, DOWN, buff=0.2).align_to(label, LEFT)

        self.add(edges)

        self.next_section("two volumes")
        picture, score = faces(1.0)
        picture.set_opacity(0)
        value = reading(score)
        self.add(picture, edges)
        self.play(picture.animate.set_opacity(1), FadeIn(key), FadeIn(label), FadeIn(value), run_time=1.0)
        self.wait(0.5)

        self.next_section("arrows, then applied")  # one press
        scale = number(f"arrows x {times}", 22, MUTED).move_to(side + UP * 0.2, aligned_edge=LEFT)
        self.play(*[GrowFromPoint(a, a[0].get_start()) for a in drawn], FadeIn(scale), run_time=1.3)
        self.wait(0.9)  # the arrows alone, before anything moves
        self.play(drawn.animate.set_stroke(opacity=0.4), run_time=0.3)
        n = 36
        for k in range(1, n + 1):
            t = k / n
            part = 1 - t * t * (3 - 2 * t)
            self.remove(picture, value)
            picture, score = faces(part)
            value = reading(score)
            self.add(picture, edges, drawn, value)
            self.wait(1 / 15)
        self.play(FadeOut(scale), FadeOut(drawn), run_time=0.4)
        self.wait(0.6)
