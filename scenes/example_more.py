"""More examples in the plotter look: a timing graph, and two 3-D figures with image data on them.

    python render_steps.py example_more.py ExampleTimeline ../deck/steps/timeline
    python render_steps.py example_more.py ExampleSolid ../deck/steps/solid
    python render_steps.py example_more.py ExampleVolume ../deck/steps/volume
    python render_steps.py example_more.py ExampleViewer ../deck/steps/viewer
"""

import numpy as np
from manim import RESAMPLING_ALGORITHMS, DOWN, LEFT, RIGHT, UP, Create, DashedVMobject, FadeIn, FadeOut, Group, ImageMobject, LaggedStart, Line, Rectangle, Scene, Square, VGroup, linear

from graphs import *
from pictures import *
from plot_look import *
from plot_look import HAIR
from schematic import hatch
from solids import *


class ExampleTimeline(Scene):
    """Spans of time as hatched bars over a seconds axis: each drawn at the pace of its length."""

    def construct(self):
        t = TimeAxis(10.0, 0, 100)
        ruler = axis(10.0, [0, 20, 40, 60, 80, 100], unit="seconds").shift(DOWN * 2.2)
        spans = [("setup", 0, 20), ("first pass", 20, 62), ("each view", 62, 80)]
        self.add(ruler, name("this way", 26).move_to(RIGHT * t.x(0) + UP * 1.3, aligned_edge=-RIGHT))

        for k, (what, start, stop) in enumerate(spans, 1):
            self.next_section(what)
            b = bar(t, start, stop, 0.2)
            self.play(Create(b[2][0]), run_time=0.2)
            self.play(Create(b[0]), LaggedStart(*[Create(ln) for ln in b[1]], lag_ratio=0.5), Create(b[2][1]),
                      run_time=0.4 + (stop - start) / 25, rate_func=linear)
            self.play(FadeIn(bar_label(what, f"{stop - start} s", b)), run_time=0.4)
            self.wait(0.5)


class ExampleSolid(Scene):
    """A slab of image data cut into blocks. The blocks are pulled apart, so each shows its own
    front, top and side; the ones being worked on are hatched on every face; then the same data
    drawn as outlines."""

    def construct(self):
        w, h, d, nx, ny = 7.0, 2.6, 1.4, 4, 2
        at = np.array([-0.35, -1.2, 0.0])
        bw, bh, gap = w / nx, h / ny, 1.15

        fixed = tissue((64, 120, 320), 800, radius=(7, 13), seed=4)  # depth, rows, columns
        moving = moved(fixed, 5.0)
        rows, cols = fixed.shape[1] // ny, fixed.shape[2] // nx

        def pictured(f, m, width, height, c, drawn=False):
            faces = [two_colour(a, b, drawn) for a, b in zip(near_faces(f), near_faces(m))]
            return volume_box(faces, width, height, d, c)

        def home(i, j):  # the centre of a block's front face in the slab
            return at + RIGHT * (-w / 2 + bw * (i + 0.5)) + UP * (-h / 2 + bh * (j + 0.5))

        def apart(i, j):  # how far it is pulled out
            return RIGHT * gap * (i - (nx - 1) / 2) + UP * gap * (j - (ny - 1) / 2)

        def block(i, j, drawn=False):
            part = (slice(None), slice((ny - 1 - j) * rows, (ny - j) * rows), slice(i * cols, (i + 1) * cols))
            return pictured(fixed[part], moving[part], bw, bh, home(i, j), drawn)

        slab = box(w, h, d, at)
        self.add(slab)

        self.next_section("the data")
        picture = pictured(fixed, moving, w, h, at).set_opacity(0)
        self.add(picture, slab)  # the picture comes up under the edges, which stay on
        self.play(picture.animate.set_opacity(1), run_time=1.0)
        key = VGroup(number("fixed", 22, FIXED), number("moving", 22, MOVING)).arrange(RIGHT, buff=0.35)
        key.move_to(at + DOWN * (h / 2 + gap / 2 + 0.45) + LEFT * (w / 2 + 1.5 * gap), aligned_edge=LEFT)
        self.play(FadeIn(key), run_time=0.5)
        self.wait(0.5)

        self.next_section("cut into blocks")
        cuts = block_lines(w, h, d, nx, ny, at)
        self.play(LaggedStart(*[Create(c) for c in cuts], lag_ratio=0.15), run_time=1.4)
        self.wait(0.5)

        self.next_section("pulled apart")
        # a block above or to the right is in front of its neighbour's top or side: drawn after it
        order = [(i, j) for j in range(ny) for i in range(nx)]
        blocks = {c: Group(block(*c), box(bw, bh, d, home(*c))) for c in order}
        self.remove(picture, slab, cuts, *cuts)
        self.add(*[blocks[c] for c in order])
        self.play(*[blocks[c].animate.shift(apart(*c)) for c in order], run_time=1.6)
        self.wait(0.5)

        self.next_section("the blocks in view")
        marks = Group()
        for c in [(1, 0), (2, 0), (2, 1)]:
            p = home(*c) + apart(*c)
            lines = box_hatch(bw, bh, d, p)
            edge = box(bw, bh, d, p, stroke=6)
            self.play(LaggedStart(*[Create(ln) for ln in lines], lag_ratio=0.2, rate_func=linear), run_time=0.6)
            self.play(Create(edge), lines.animate.set_stroke(opacity=0.45), run_time=0.35)
            marks.add(lines, edge)
        count = VGroup(number("3 of 8", 24), name("blocks", 24)).arrange(RIGHT, buff=0.2)
        count.move_to(at + UP * (h / 2 + gap / 2 + BACK[1] * d + 0.4) + LEFT * (w / 2 + 1.5 * gap), aligned_edge=LEFT)
        self.play(FadeIn(count), run_time=0.4)
        self.wait(0.6)

        self.next_section("drawn")
        self.play(FadeOut(marks), FadeOut(count), run_time=0.5)
        lined = {c: block(*c, drawn=True).shift(apart(*c)).set_opacity(0) for c in order}
        for c in order:  # each outline picture goes under its own block's edges
            blocks[c].remove(blocks[c][1])
            self.add(lined[c], box(bw, bh, d, home(*c) + apart(*c)))
        self.play(*[blocks[c][0].animate.set_opacity(0) for c in order], *[lined[c].animate.set_opacity(1) for c in order], run_time=1.2)
        self.wait(0.6)


class ExampleVolume(Scene):
    """A volume with its data on all three faces; planes are taken off the front, one at a time."""

    def construct(self):
        w, h, d = 6.0, 3.6, 3.0
        at = np.array([-0.8, -1.5, 0.0])
        nz = 100
        fixed = tissue((nz, 144, 240), 700, radius=(8, 15), seed=7)
        moving = moved(fixed, 5.0)

        def drawn(k):  # the volume from plane k back: a shallower box, its front face further away
            deep = d * (nz - k) / nz
            c = at + BACK * d * k / nz
            faces = [two_colour(f, m) for f, m in zip(near_faces(fixed[k:]), near_faces(moving[k:]))]
            return Group(volume_box(faces, w, h, deep, c), box(w, h, deep, c))

        whole = box(w, h, d, at, hidden=True)  # the three edges behind are under the data
        near = box(w, h, d, at)  # the rest are in front of it, and drawn over it
        self.add(whole)

        self.next_section("the data")
        now = drawn(0)
        self.play(FadeIn(now), run_time=1.0)
        self.add(near)
        key = VGroup(number("fixed", 22, FIXED), number("moving", 22, MOVING)).arrange(RIGHT, buff=0.35)
        self.play(FadeIn(key.next_to(whole, DOWN, buff=0.35).align_to(whole, LEFT)), run_time=0.5)
        self.wait(0.5)

        self.next_section("through the planes")
        label = VGroup(name("plane", 24), number("0", 24)).arrange(RIGHT, buff=0.2).next_to(whole, UP, buff=0.3).align_to(whole, LEFT)
        self.play(FadeIn(label), run_time=0.3)
        for k in range(1, 61):
            self.remove(now, label[1])
            now = drawn(k)
            label[1].become(number(str(k), 24).move_to(label[1], aligned_edge=LEFT))
            self.add(now, label[1], near)
            self.wait(1 / 15)  # counts time, so 30 fps and 15 fps play at one pace
        self.wait(0.6)


class ExampleViewer(Scene):
    """A chunked dataset on the left and a viewer of it on the right. A chunk in view is asked
    for (dashed), computed (hatched), then holds its data. The view pans: only the chunks new to
    it are computed. The view zooms in: the same place is computed again at a finer level."""

    def construct(self):
        nx, ny, side, px = 9, 4, 0.7, 100
        corner = np.array([-6.6, -3.0, 0.0])  # the grid's bottom left
        panel_c, PW, PH = np.array([3.5, -1.6, 0.0]), 5.4, 3.6

        fixed = tissue((ny * px, nx * px), 150, radius=(14, 26), seed=11)
        sharp = two_colour(fixed, moved(fixed, 7.0))
        rough = coarse(sharp, 10)
        shown = np.zeros_like(sharp)  # what has been computed so far, as the dataset holds it
        view = [1.0, 1.0, 3.0, 2.0]  # left, bottom, width, height, in chunks

        def cell(x, y, s):  # the centre of a square of the grid, on the dataset
            return corner + RIGHT * side * (x + s / 2) + UP * side * (y + s / 2)

        def seen(x, y, s):  # the same square in the viewer, and its side there
            k = PW / view[2]
            return panel_c + RIGHT * ((x + s / 2 - view[0]) * k - PW / 2) + UP * ((y + s / 2 - view[1]) * k - PH / 2), s * k

        grid = VGroup(
            *[Line(corner + RIGHT * side * i, corner + RIGHT * side * i + UP * side * ny, stroke_width=1.5, color=HAIR) for i in range(nx + 1)],
            *[Line(corner + UP * side * j, corner + UP * side * j + RIGHT * side * nx, stroke_width=1.5, color=HAIR) for j in range(ny + 1)],
        )
        fine = VGroup()
        panel = Rectangle(width=PW, height=PH, stroke_color=FG, stroke_width=5).move_to(panel_c)
        frame_ = Rectangle(width=1, height=1, stroke_color=FG, stroke_width=5)
        tag = name("view", 20)
        pictures = Group()

        def refresh():
            """Draw the dataset and the viewer again from ``shown`` and ``view``."""
            self.remove(*pictures)
            pictures.remove(*pictures)
            whole = ImageMobject(shown)
            whole.stretch_to_fit_width(nx * side).stretch_to_fit_height(ny * side).move_to(corner + RIGHT * nx * side / 2 + UP * ny * side / 2)
            r0, r1 = int(round((ny - view[1] - view[3]) * px)), int(round((ny - view[1]) * px))
            c0, c1 = int(round(view[0] * px)), int(round((view[0] + view[2]) * px))
            part = ImageMobject(shown[r0:r1, c0:c1])
            part.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
            part.stretch_to_fit_width(PW).stretch_to_fit_height(PH).move_to(panel_c)
            pictures.add(whole, part)
            frame_.stretch_to_fit_width(view[2] * side).stretch_to_fit_height(view[3] * side).move_to(cell(view[0], view[1], 0) + RIGHT * view[2] * side / 2 + UP * view[3] * side / 2)
            tag.next_to(frame_, DOWN, buff=0.12).align_to(frame_, LEFT)
            self.add(*pictures)
            self.add(grid, fine, frame_, panel, tag)  # lines over the pictures

        done = VGroup(name("computed", 22), number("0", 22)).arrange(RIGHT, buff=0.25)
        done.next_to(grid, UP, buff=0.3).align_to(grid, RIGHT)
        total = 0

        def compute(squares, source):
            nonlocal total
            asked = VGroup(*[DashedVMobject(Square(side * s * 0.82, stroke_color=FG, stroke_width=3), num_dashes=12).move_to(cell(x, y, s)) for x, y, s in squares])
            self.play(LaggedStart(*[Create(a) for a in asked], lag_ratio=0.3), run_time=0.7)
            self.wait(0.25)
            for a, (x, y, s) in zip(asked, squares):
                at, k = seen(x, y, s)
                lines = VGroup(hatch(cell(x, y, s), side * s, gap=0.1), hatch(at, k, gap=0.16))
                self.play(FadeOut(a), LaggedStart(*[Create(ln) for ln in [*lines[0], *lines[1]]], lag_ratio=0.2, rate_func=linear), run_time=0.45)
                r0, r1 = int(round((ny - y - s) * px)), int(round((ny - y) * px))
                c0, c1 = int(round(x * px)), int(round((x + s) * px))
                shown[r0:r1, c0:c1] = source[r0:r1, c0:c1]
                total += 1
                self.remove(done[1])
                done[1].become(number(str(total), 22).move_to(done[1], aligned_edge=LEFT))
                refresh()
                self.add(done[1], lines)
                self.play(FadeOut(lines), run_time=0.25)

        def glide(to, seconds=1.2):
            start, n = list(view), int(seconds * 15)
            for f in range(1, n + 1):
                t = f / n
                t = t * t * (3 - 2 * t)
                view[:] = [a + (b - a) * t for a, b in zip(start, to)]
                refresh()
                self.wait(1 / 15)

        self.add(grid, name("dataset", 22).next_to(grid, UP, buff=0.3).align_to(grid, LEFT))

        self.next_section("a view")
        refresh()
        self.remove(frame_, panel, tag)
        self.play(Create(frame_), Create(panel), FadeIn(tag), FadeIn(done), FadeIn(name("viewer", 22).next_to(panel, UP, buff=0.3).align_to(panel, LEFT)), run_time=0.9)
        self.wait(0.4)

        self.next_section("its chunks")
        compute([(i, j, 1) for j in (2, 1) for i in (1, 2, 3)], rough)
        self.wait(0.5)

        self.next_section("pan")
        glide([2.0, 1.0, 3.0, 2.0])
        compute([(4, 2, 1), (4, 1, 1)], rough)
        self.wait(0.5)

        self.next_section("zoom in")
        glide([2.5, 1.5, 1.5, 1.0])
        lo, top = cell(2.5, 1.5, 0), cell(4.0, 2.5, 0)
        fine.add(*[Line(lo + RIGHT * side * i / 2, lo + RIGHT * side * i / 2 + UP * side, stroke_width=1.5, color=HAIR) for i in (1, 2)],
                 Line(lo + UP * side / 2, lo + UP * side / 2 + RIGHT * side * 1.5, stroke_width=1.5, color=HAIR))
        self.play(Create(fine), run_time=0.5)
        compute([(2.5 + i / 2, 1.5 + j / 2, 0.5) for j in (1, 0) for i in (0, 1, 2)], sharp)
        self.wait(0.6)
