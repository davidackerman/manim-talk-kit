"""More kinds of clip in the plotter look, all on made-up data.

    python render_steps.py example_extra.py ExampleSearch ../deck/steps/search
    python render_steps.py example_extra.py ExampleScroll ../deck/steps/scroll
    python render_steps.py example_extra.py ExampleZoom ../deck/steps/zoom
    python render_steps.py example_extra.py ExampleTurn ../deck/steps/turn
    python render_steps.py example_extra.py ExampleMorph ../deck/steps/morph
"""

import numpy as np
from manim import (RESAMPLING_ALGORITHMS, DOWN, LEFT, RIGHT, UP, Circle, Create, DashedLine, Dot, FadeIn, ImageMobject, Line, Rectangle,
                   Scene, Square, ValueTracker, VGroup, VMobject, always_redraw, linear)
from scipy.ndimage import affine_transform, gaussian_filter, map_coordinates
from scipy.spatial import cKDTree

from pictures import *
from plot_look import *
from plot_look import HAIR
from schematic import hatch


def shown(rgb, width, height, at, smooth=True) -> ImageMobject:
    im = ImageMobject(rgb)
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["cubic" if smooth else "nearest"])
    im.stretch_to_fit_width(width).stretch_to_fit_height(height)
    return im.move_to(at)


def grey(a) -> np.ndarray:
    """One image in [0, 1] as white on black."""
    return np.repeat((np.clip(a, 0, 1) * 255).astype(np.uint8)[..., None], 3, -1)


class ExampleSearch(Scene):
    """An exhaustive search: a block is tried at every offset in a window, and a map of the scores
    fills in beside it, with a ring on the best so far."""

    def construct(self):
        fixed = tissue((120, 120), 40, radius=(7, 13), seed=2)
        moving = np.roll(fixed, (4, -6), (0, 1)) * 0.8 + 0.1 * np.random.default_rng(0).random(fixed.shape)
        block, reach = 32, 10
        r0 = c0 = 44
        offsets = [(dy, dx) for dy in range(-reach, reach + 1, 2) for dx in range(-reach, reach + 1, 2)]
        n = int(np.sqrt(len(offsets)))
        want = moving[r0 : r0 + block, c0 : c0 + block]
        score = np.array([np.corrcoef(want.ravel(), fixed[r0 + dy : r0 + dy + block, c0 + dx : c0 + dx + block].ravel())[0, 1] for dy, dx in offsets])
        best = np.array([int(np.argmax(score[: k + 1])) for k in range(len(score))])  # the best so far, known beforehand

        side, px = 3.6, 3.6 / (block + 2 * reach)
        win_c, map_c = np.array([-1.6, -1.2, 0.0]), np.array([3.4, -1.2, 0.0])
        window = shown(grey(fixed[r0 - reach : r0 + block + reach, c0 - reach : c0 + block + reach]), side, side, win_c, smooth=False)
        patch = shown(grey(want), block * px, block * px, np.array([-5.2, -1.2, 0.0]), smooth=False)
        cell = side / n
        cells = VGroup(*[Square(cell, stroke_width=0, fill_color=FG, fill_opacity=0).move_to(map_c + RIGHT * (i % n - (n - 1) / 2) * cell + DOWN * (i // n - (n - 1) / 2) * cell) for i in range(len(offsets))])
        level = (score - score.min()) / (score.max() - score.min())  # stretched to its own range: the bar says what the ends are
        k = ValueTracker(0)
        cells.add_updater(lambda g: [c.set_fill(opacity=float(level[i]) if i < k.get_value() else 0) for i, c in enumerate(g)])

        def now():
            return min(int(k.get_value()), len(offsets) - 1)

        box = always_redraw(lambda: Square(block * px, stroke_color=FG, stroke_width=4).move_to(win_c + RIGHT * offsets[now()][1] * px + DOWN * offsets[now()][0] * px))
        ring = always_redraw(lambda: VGroup(Circle(cell * 0.42, stroke_color=BG, stroke_width=7), Circle(cell * 0.42, stroke_color=FG, stroke_width=2.5)).move_to(cells[best[now()]]))
        bar = VGroup(*[Rectangle(width=side / 40, height=0.16, stroke_width=0, fill_color=FG, fill_opacity=i / 39).move_to(map_c + DOWN * (side / 2 + 0.35) + RIGHT * (i - 19.5) * side / 40) for i in range(40)])
        ends = VGroup(number(f"{score.min():.2f}", 20, MUTED).next_to(bar, LEFT, buff=0.15), number(f"{score.max():.2f}", 20, MUTED).next_to(bar, RIGHT, buff=0.15))
        labels = VGroup(name("block", 20).next_to(patch, UP, buff=0.2), name("search window", 20).next_to(window, UP, buff=0.2).align_to(window, LEFT),
                        name("score at each offset", 20).move_to(map_c + UP * (side / 2 + 0.33), aligned_edge=DOWN).align_to(map_c + LEFT * side / 2, LEFT))
        self.add(window, patch, labels, frame(side, side, ticks=0).move_to(win_c), frame(side, side, ticks=0).move_to(map_c), Square(block * px, stroke_color=FG, stroke_width=2).move_to(patch), bar, ends)

        self.next_section("every offset")
        self.add(cells, box, ring)
        self.play(k.animate.set_value(len(offsets)), run_time=6.0, rate_func=linear)
        self.remove(box)
        dy, dx = offsets[best[-1]]
        self.play(Create(Square(block * px, stroke_color=FG, stroke_width=4).move_to(win_c + RIGHT * dx * px + DOWN * dy * px)), run_time=0.5)  # the block, where it matched best
        self.wait(0.6)


class ExampleScroll(Scene):
    """Slices of a stack on the left, a measure of each on the right. A cursor on the chart follows
    the slice shown; the slices past the threshold are hatched."""

    def construct(self):
        vol = tissue((48, 150, 150), 260, radius=(8, 14), seed=6)
        for z in range(27, 34):  # a run of slices out of focus
            vol[z] = gaussian_filter(vol[z], 1.2 + 1.6 * np.sin(np.pi * (z - 26) / 8))
        sharp = np.array([np.abs(np.diff(s, axis=0)).mean() + np.abs(np.diff(s, axis=1)).mean() for s in vol])
        limit = 0.6 * np.median(sharp)
        bad = np.where(sharp < limit)[0]

        pic_c, side = np.array([-3.6, -1.2, 0.0]), 4.0
        W, H, c = 6.0, 3.2, np.array([2.8, -1.0, 0.0])
        top = sharp.max() * 1.15

        def at(z, v):
            return c + RIGHT * (z / (len(vol) - 1) - 0.5) * W + UP * (v / top - 0.5) * H

        box = frame(W, H).move_to(c)
        trace = VMobject(stroke_color=FG, stroke_width=3).set_points_as_corners([at(z, v) for z, v in enumerate(sharp)])
        line = DashedLine(at(0, limit), at(len(vol) - 1, limit), stroke_color=MUTED, stroke_width=2, dash_length=0.12)
        x0, x1 = at(bad[0] - 0.5, 0)[0], at(bad[-1] + 0.5, 0)[0]
        band = hatch(np.array([(x0 + x1) / 2, c[1], 0.0]), x1 - x0, H, gap=0.11, color=HAIR)
        words = VGroup(name("sharpness", 20).next_to(box, UP, buff=0.2).align_to(box, LEFT), number("slice", 20, MUTED).next_to(box, DOWN, buff=0.2).align_to(box, RIGHT),
                       number("threshold", 18, MUTED).next_to(line, UP, buff=0.08).align_to(box, RIGHT).shift(LEFT * 0.15))
        picture = shown(grey(vol[0]), side, side, pic_c)
        edge = frame(side, side, ticks=0).move_to(pic_c)
        self.add(picture, edge, box, words[1])

        self.next_section("the measure")
        self.play(Create(trace), FadeIn(words[0]), run_time=2.0, rate_func=linear)
        self.play(Create(line), FadeIn(words[2]), run_time=0.6)
        self.play(*[Create(b) for b in band], run_time=0.8)
        self.wait(0.5)

        self.next_section("through the slices")
        tag = VGroup(name("slice", 20), number("0", 20)).arrange(RIGHT, buff=0.2).next_to(edge, UP, buff=0.2).align_to(edge, LEFT)
        self.add(tag)
        for z in range(len(vol)):
            self.remove(picture, *[m for m in self.mobjects if getattr(m, "cursor", False)])
            picture = shown(grey(vol[z]), side, side, pic_c)
            mark = VGroup(Line(at(z, 0), at(z, sharp[z]), stroke_color=HAIR, stroke_width=1.5), Dot(at(z, sharp[z]), radius=0.08, color=FG))
            mark.cursor = True
            tag[1].become(number(str(z), 20).move_to(tag[1], aligned_edge=LEFT))
            thick = frame(side, side, ticks=0).move_to(pic_c).set_stroke(width=8 if z in bad else 3)
            thick.cursor = True
            self.add(picture, thick, mark)
            self.wait(1 / 7.5)
        self.wait(0.6)


class ExampleZoom(Scene):
    """A zoom from the whole image into a small box, at a steady rate, sharp at every scale. Far
    out, the whole image is averaged down; close in, the part around the box is drawn again four
    times finer, and the view blends from one to the other."""

    def construct(self):
        cells = nuclei((1600, 1600), 2600, radius=(9, 17), seed=8)
        target, small, fine, reach = np.array([1010.0, 590.0]), 100.0, 4, 360
        far, near = render(cells, (1600, 1600)), render(cells, (2 * reach * fine,) * 2, origin=target - reach, scale=fine)
        levels = [two_colour(far, np.roll(far, (3, 2), (0, 1))), two_colour(near, np.roll(near, (3 * fine, 2 * fine), (0, 1)))]
        side, c, out = 4.8, np.array([0.0, -0.9, 0.0]), 520
        soft = {}

        def view(e):  # e from 0 (everything) to 1 (the box)
            width = 1600 * (small / 1600) ** e
            mid = np.array([800.0, 800.0]) + (target - 800) * (1 - (1 - e) ** 2)
            rows, cols = np.meshgrid(mid[0] + (np.arange(out) / out - 0.5) * width, mid[1] + (np.arange(out) / out - 0.5) * width, indexing="ij")
            each = width / out  # image pixels under one screen pixel
            key = round(each * 2) / 2
            if key not in soft:  # far out, average what a screen pixel covers
                soft[key] = levels[0] if key <= 1 else np.stack([gaussian_filter(ch, key / 2.5) for ch in np.moveaxis(levels[0], -1, 0)], -1)
            got = np.stack([map_coordinates(ch, [rows, cols], order=1) for ch in np.moveaxis(soft[key], -1, 0)], -1)
            inside = np.abs(mid - target).max() + width / 2 < reach - 2
            mix = float(np.clip((1.3 - each) / 0.5, 0, 1)) if inside else 0.0
            if mix > 0:
                close = np.stack([map_coordinates(ch, [(rows - target[0] + reach) * fine, (cols - target[1] + reach) * fine], order=1) for ch in np.moveaxis(levels[1], -1, 0)], -1)
                got = (1 - mix) * got + mix * close
            return shown(got.astype(np.uint8), side, side, c), width

        edge = frame(side, side, ticks=0).move_to(c)
        k = side / 1600
        mark = Square(small * k, stroke_color=FG, stroke_width=3).move_to(c + RIGHT * (target[1] - 800) * k + UP * (800 - target[0]) * k)
        picture, width = view(0.0)
        label = VGroup(name("width", 20), number("1600 pixels", 20)).arrange(RIGHT, buff=0.2).next_to(edge, DOWN, buff=0.25).align_to(edge, LEFT)
        self.add(picture, edge, label)

        self.next_section("where")
        self.play(Create(mark), run_time=0.8)
        self.wait(0.4)

        self.next_section("zoom in")
        self.remove(mark)
        n = 60
        for f in range(1, n + 1):
            self.remove(picture, label[1])
            picture, width = view(f / n)
            label[1].become(number(f"{width:.0f} pixels", 20).move_to(label[1], aligned_edge=LEFT))
            self.add(picture, edge, label[1])
            self.wait(1 / 15)
        self.wait(0.6)


class ExampleTurn(Scene):
    """A volume drawn as the brightest value along each line of sight, in a wire box, turning."""

    def construct(self):
        vol = tissue((90, 90, 150), 110, radius=(6, 10), seed=9) ** 1.5  # depth, rows, columns
        size, out = np.array(vol.shape, float), (200, 200, 200)
        c, unit = np.array([0.0, -1.2, 0.0]), 5.4 / 200  # screen units a voxel

        def turned(yaw, pitch=22.0):
            a, b = np.radians(yaw), np.radians(pitch)
            ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])  # about the rows axis (depth, row, column)
            rx = np.array([[np.cos(b), -np.sin(b), 0], [np.sin(b), np.cos(b), 0], [0, 0, 1]])
            return rx @ ry

        def drawn(yaw):
            R = turned(yaw)
            back = R.T  # where an output voxel comes from
            seen = affine_transform(vol, back, offset=size / 2 - back @ (np.array(out) / 2), output_shape=out, order=1).max(0)
            g = [shown(grey(seen), 200 * unit, 200 * unit, c)]
            corners = np.array([[z, y, x] for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]) * size / 2
            far = corners[np.argmax((corners @ R.T)[:, 0])]
            for i in range(8):
                for j in range(i + 1, 8):
                    if (corners[i] != corners[j]).sum() == 1:
                        p, q = R @ corners[i], R @ corners[j]
                        behind = (corners[i] == far).all() or (corners[j] == far).all()
                        g.append(Line(c + RIGHT * p[2] * unit + DOWN * p[1] * unit, c + RIGHT * q[2] * unit + DOWN * q[1] * unit,
                                      stroke_width=1.0 if behind else 2.5, color=HAIR if behind else FG))
            return g

        now = drawn(-30)
        self.add(*now)

        self.next_section("turning")
        n = 90
        for f in range(1, n + 1):
            self.remove(*now)
            t = f / n
            now = drawn(-30 + 360 * t * t * (3 - 2 * t))
            self.add(*now)
            self.wait(1 / 15)
        self.wait(0.6)


class ExampleMorph(Scene):
    """A strip of image data bent into a question mark, the texture carried along with it."""

    def construct(self):
        Wc, Hc, wide, long_ = 900, 520, 54, 660
        strip = two_colour(*(lambda f: (f, moved(f, 3.0)))(tissue((wide, long_), 170, radius=(6, 11), seed=12))).astype(np.float32)

        def along(points, n):  # n points evenly spaced along a run of points
            points = np.asarray(points, float)
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(points, axis=0).T))]
            s = np.linspace(0, d[-1], n)
            return np.c_[np.interp(s, d, points[:, 0]), np.interp(s, d, points[:, 1])]

        cx, cy, r = 450.0, 185.0, 95.0
        arc = [(cx + r * np.cos(t), cy + r * np.sin(t)) for t in np.linspace(np.pi, 2 * np.pi + np.pi / 3, 60)]
        pieces = [  # the part of the strip (from, to, as fractions of its length), and the path it ends on
            (0.00, 0.84, along(arc + [(cx, cy + 135), (cx, cy + 190)], 500)),
            (0.84, 0.90, along([(cx, cy + 190), (cx, cy + 225)], 40)),  # the gap: fades as it bends
            (0.90, 1.00, along([(cx, cy + 225), (cx, cy + 290)], 60)),  # the dot
        ]
        x0, y0 = (Wc - long_) / 2, Hc / 2
        rows, cols = np.mgrid[0:Hc, 0:Wc]
        where = np.c_[cols.ravel(), rows.ravel()].astype(float)

        def bent(e):
            out = np.zeros((Hc * Wc, 3), np.float32)
            for i, (a, b, path) in enumerate(pieces):
                s = np.linspace(a, b, len(path))
                p = (1 - e) * np.c_[x0 + s * long_, np.full(len(s), y0)] + e * path
                tangent = np.gradient(p, axis=0)
                step = np.hypot(*tangent.T)
                tangent /= step[:, None]
                dist, idx = cKDTree(p).query(where)
                rel = where - p[idx]
                across = rel[:, 0] * -tangent[idx, 1] + rel[:, 1] * tangent[idx, 0]
                ahead = (rel * tangent[idx]).sum(1)
                ends = (idx == 0) | (idx == len(p) - 1)  # past either end of the piece there is nothing
                ok = (np.abs(across) < wide / 2 - 1) & (dist < wide / 2) & ~(ends & (np.abs(ahead) > step[idx]))
                col = np.clip((s[idx] + ahead / step[idx] * (s[1] - s[0])) * long_, 0, long_ - 1)[ok]
                row = (across[ok] + wide / 2)
                value = np.stack([map_coordinates(strip[..., ch], [row, col], order=1) for ch in range(3)], -1)
                out[ok] = np.maximum(out[ok], value * ((1 - e) if i == 1 else 1))
            return shown(np.clip(out, 0, 255).reshape(Hc, Wc, 3).astype(np.uint8), Wc / 100, Hc / 100, np.array([0.0, -1.3, 0.0]))

        now = bent(0.0)
        self.add(now)

        self.next_section("bent")
        n = 54
        for f in range(1, n + 1):
            self.remove(now)
            t = f / n
            now = bent(t * t * t * (t * (6 * t - 15) + 10))
            self.add(now)
            self.wait(1 / 15)
        self.wait(0.8)
