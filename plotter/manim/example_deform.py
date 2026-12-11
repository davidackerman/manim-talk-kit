"""A deformation shown two ways in the plotter look: as a drawing that stands in for data, and
on image data. Both show the arrows first and then apply them.

    python render_steps.py example_deform.py ExampleDrawn ../deck/steps/drawn
    python render_steps.py example_deform.py ExampleDeform ../deck/steps/deform
    python render_steps.py example_deform.py ExampleDeform3D ../deck/steps/deform3d
"""

import numpy as np
from manim import DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Group, ImageMobject, LaggedStart, Scene, ValueTracker, VGroup, VMobject, always_redraw, linear

from scipy.ndimage import map_coordinates

from pictures import *
from plot_look import *
from schematic import link
from solids import *


def strokes(lines, color, width=3.0) -> VGroup:
    """Runs of straight strokes, as a plotter draws: each an array of points."""
    return VGroup(*[VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([np.array([x, y, 0.0]) for x, y in ln]) for ln in lines])


class ExampleDrawn(Scene):
    """No data: a drawing stands in for it. One shape is fixed; a second copy is turned, shifted
    and bent. It settles onto the first in one press: the turn comes out, then the bend, with arrows for the bend."""

    def construct(self):
        centre = np.array([0.0, -0.8, 0.0])
        box = frame(9.0, 4.6).move_to(centre)

        # the drawing: an outline, three ovals inside it, one of them hatched
        def edge(t):
            return 1.75 + 0.22 * np.sin(3 * t + 0.4) + 0.12 * np.sin(5 * t)

        turn = np.linspace(0, 2 * np.pi, 49)
        lines = [np.c_[1.25 * edge(turn) * np.cos(turn), edge(turn) * np.sin(turn)]]
        for cx, cy, a, b in [(-1.0, 0.45, 0.5, 0.36), (0.75, 0.55, 0.42, 0.3), (0.1, -0.7, 0.62, 0.34)]:
            t = np.linspace(0, 2 * np.pi, 15)
            lines.append(np.c_[cx + a * np.cos(t), cy + b * np.sin(t)])
        for x in np.linspace(-0.4, 0.6, 7):  # hatching in the third oval, 10 degrees off vertical
            half = 0.34 * np.sqrt(max(0.0, 1 - ((x - 0.1) / 0.62) ** 2)) * 0.85
            lines.append(np.array([[x - 0.176 * half, -0.7 - half], [x + 0.176 * half, -0.7 + half]]))
        lines = [np.c_[np.interp(np.linspace(0, 1, 4 * len(ln)), np.linspace(0, 1, len(ln)), ln[:, 0]),
                       np.interp(np.linspace(0, 1, 4 * len(ln)), np.linspace(0, 1, len(ln)), ln[:, 1])] for ln in lines]  # more points, so a stroke can bend

        def bend(p):  # the deformation, in screen units
            return np.c_[0.38 * np.sin(1.3 * p[:, 1] + 0.5), 0.32 * np.sin(1.1 * p[:, 0])]

        rigid, bent = ValueTracker(1.0), ValueTracker(1.0)  # how much of the turn and of the bend is left

        def placed(p):
            q = p + bent.get_value() * bend(p)
            a = np.radians(14) * rigid.get_value()
            q = q @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
            return q + rigid.get_value() * np.array([0.9, 0.35]) + centre[:2]

        fixed = strokes([ln + centre[:2] for ln in lines], FIXED)
        moving = always_redraw(lambda: strokes([placed(ln) for ln in lines], MOVING))
        key = VGroup(number("fixed", 22, FIXED), number("moving", 22, MOVING)).arrange(RIGHT, buff=0.35)
        key.next_to(box, DOWN, buff=0.3).align_to(box, LEFT)
        self.add(box, fixed, key[0])

        self.next_section("a second copy")
        self.play(LaggedStart(*[Create(m) for m in strokes([placed(ln) for ln in lines], MOVING)], lag_ratio=0.1), FadeIn(key[1]), run_time=1.6)
        self.clear()
        self.add(box, fixed, moving, key)
        self.wait(0.4)

        self.next_section("settled")  # one press: the turn comes out, and the bend follows before the turn has finished
        grid = np.array([[x, y] for y in np.arange(-1.4, 1.5, 0.7) for x in np.arange(-2.0, 2.1, 0.8)])
        grid = grid[np.hypot(grid[:, 0] / 1.25, grid[:, 1]) < edge(np.arctan2(grid[:, 1], grid[:, 0] / 1.25)) - 0.15]

        def arrows():  # the bend that is left, once the turn is nearly out
            g = VGroup()
            fade = float(np.clip((0.25 - rigid.get_value()) / 0.25, 0, 1))
            for p, d in zip(grid, bent.get_value() * bend(grid)):
                if fade > 0 and np.hypot(*d) > 0.06:
                    g.add(link(np.array([*(p + d + centre[:2]), 0.0]), np.array([*(p + centre[:2]), 0.0]), width=2.0, length=0.13).set_opacity(fade))
            return g

        def ease(x):
            x = float(np.clip(x, 0, 1))
            return x * x * (3 - 2 * x)

        t = ValueTracker(0.0)
        rigid.add_updater(lambda m: m.set_value(1 - ease(t.get_value() / 0.55)))
        bent.add_updater(lambda m: m.set_value(1 - ease((t.get_value() - 0.4) / 0.6)))
        live = always_redraw(arrows)
        self.add(rigid, bent, live)
        self.play(t.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        self.remove(live, moving)
        self.add(strokes([ln + centre[:2] for ln in lines], FG))  # where the two agree, the line is white
        self.wait(0.6)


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

        self.next_section("the arrows")
        times = 4  # arrows are drawn this many times their length, and the frame says so
        unit_ = W / fixed.shape[1]
        at = [(r_, c_) for r_ in range(30, 300, 60) for c_ in range(30, 480, 60)]

        def arrows(part):
            g = VGroup()
            for r_, c_ in at:
                tail = centre + RIGHT * (c_ * unit_ - W / 2) + UP * (H / 2 - r_ * unit_)
                d = (RIGHT * by[1][r_, c_] + DOWN * by[0][r_, c_]) * unit_ * times * part
                if np.linalg.norm(d) > 0.06:
                    g.add(link(tail, tail + d, width=2.5, length=0.17))
            return g

        drawn = arrows(1.0)
        scale = number(f"arrows x {times}", 22, MUTED).move_to(side + DOWN * 0.6, aligned_edge=LEFT)
        self.play(LaggedStart(*[FadeIn(a) for a in drawn], lag_ratio=0.04), FadeIn(scale), run_time=1.2)
        self.wait(0.5)

        self.next_section("applied")
        n = 30
        for k in range(1, n + 1):
            part = 1 - k / n
            self.remove(im, drawn, value)
            (im, r), drawn = picture(part), arrows(part)
            value = reading(r)
            self.add(im, box, drawn, value)
            self.wait(1 / 15)
        self.play(FadeOut(scale), run_time=0.3)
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

        def arrows(part):
            g = VGroup()
            for zz, rr, cc in starts:
                f = by[:, zz, rr, cc] * times * part
                tail = spot(zz, rr, cc)
                head = spot(zz + f[0], rr + f[1], cc + f[2])
                if np.linalg.norm(head - tail) > 0.07:
                    g.add(link(tail, head, width=2.5, length=0.17))
            return g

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
        drawn = arrows(1.0)
        scale = number(f"arrows x {times}", 22, MUTED).move_to(side + UP * 0.2, aligned_edge=LEFT)
        self.play(LaggedStart(*[FadeIn(a) for a in drawn], lag_ratio=0.04), FadeIn(scale), run_time=1.2)
        self.wait(0.7)
        n = 36
        for k in range(1, n + 1):
            t = k / n
            part = 1 - t * t * (3 - 2 * t)
            self.remove(picture, drawn, value)
            (picture, score), drawn = faces(part), arrows(part)
            value = reading(score)
            self.add(picture, edges, drawn, value)
            self.wait(1 / 15)
        self.play(FadeOut(scale), run_time=0.3)
        self.wait(0.6)
