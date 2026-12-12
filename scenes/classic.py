"""Scenes in the usual Manim style, the one 3Blue1Brown's videos have: coloured filled shapes,
smooth curves, LaTeX lettering, moving cameras and 3-D. Needs a LaTeX install.

    python render_steps.py classic.py ClassicGraph ../deck/steps/classic_graph
    python render_steps.py classic.py ClassicTransform ../deck/steps/classic_transform
    python render_steps.py classic.py ClassicNetwork ../deck/steps/classic_network
    python render_steps.py classic.py ClassicFourier ../deck/steps/classic_fourier
    python render_steps.py classic.py ClassicSurface ../deck/steps/classic_surface
    python render_steps.py classic.py ClassicSphere ../deck/steps/classic_sphere

As everywhere in this kit, each ``self.next_section`` is one key press in the deck, and the top
fifth of the frame is left for the slide's title.
"""

import numpy as np
from manim import *


class ClassicGraph(Scene):
    """The area under a curve: rectangles that get thinner, then the area and its integral."""

    def construct(self):
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 3, 1], x_length=8.5, y_length=4.2,
                  axis_config={"include_numbers": True, "font_size": 28}).shift(DOWN * 1.0 + LEFT * 1.2)

        def f(x):
            return 0.15 * x**3 - 0.9 * x**2 + 1.5 * x + 0.8

        curve = ax.plot(f, x_range=[0, 4], color=BLUE)
        label = MathTex("f(x)", color=BLUE).next_to(ax.c2p(4, f(4)), UP, buff=0.15)

        self.next_section("the curve")
        self.play(Create(ax), run_time=1.0)
        self.play(Create(curve), Write(label), run_time=1.4)
        self.wait(0.5)

        self.next_section("rectangles")
        def bars(dx):
            return ax.get_riemann_rectangles(curve, x_range=[0.5, 3.5], dx=dx, color=(TEAL, GREEN), fill_opacity=0.75, stroke_width=min(1.0, 8 * dx))

        rects = bars(0.5)
        width = MathTex(r"\Delta x = 0.5").move_to(RIGHT * 5.0 + DOWN * 1.4)
        self.play(Create(rects), Write(width), run_time=1.2)
        for dx in (0.25, 0.1, 0.04):
            self.play(Transform(rects, bars(dx)), Transform(width, MathTex(rf"\Delta x = {dx}").move_to(width)), run_time=1.0)
        self.wait(0.5)

        self.next_section("the area")
        area = ax.get_area(curve, x_range=(0.5, 3.5), color=(TEAL, GREEN), opacity=0.75)
        integral = MathTex(r"\int_{0.5}^{3.5} f(x)\,dx").move_to(width)
        self.play(FadeOut(rects), FadeIn(area), ReplacementTransform(width, integral), run_time=1.2)
        self.add(curve)
        self.play(Indicate(integral, color=YELLOW), run_time=0.9)
        self.wait(0.6)


class ClassicTransform(Scene):
    """A matrix as a movement of the whole plane: the grid and the two basis vectors go with it."""

    def construct(self):
        still = NumberPlane(x_range=[-10, 10], y_range=[-6, 6], background_line_style={"stroke_color": GREY_D, "stroke_width": 1, "stroke_opacity": 0.6},
                            axis_config={"stroke_color": GREY_C, "stroke_width": 1})
        plane = NumberPlane(x_range=[-10, 10], y_range=[-6, 6], background_line_style={"stroke_color": BLUE_D, "stroke_width": 2, "stroke_opacity": 0.8})
        plane.prepare_for_nonlinear_transform()
        centre = DOWN * 0.8
        VGroup(still, plane).shift(centre)

        def arrows(m):
            return VGroup(Arrow(centre, centre + np.array([m[0][0], m[1][0], 0.0]), buff=0, color=GREEN, stroke_width=7),
                          Arrow(centre, centre + np.array([m[0][1], m[1][1], 0.0]), buff=0, color=RED, stroke_width=7))

        def matrix(m):
            t = MathTex(r"\begin{bmatrix}" + f"{m[0][0]:g} & {m[0][1]:g}" + r"\\" + f"{m[1][0]:g} & {m[1][1]:g}" + r"\end{bmatrix}")
            return VGroup(BackgroundRectangle(t, fill_opacity=0.85, buff=0.2), t).move_to(LEFT * 5.2 + UP * 1.2)

        eye = [[1, 0], [0, 1]]
        ij = arrows(eye)
        shown = matrix(eye)

        self.next_section("the plane")
        self.add(still)
        self.play(Create(plane), run_time=1.4)
        self.play(GrowArrow(ij[0]), GrowArrow(ij[1]), FadeIn(shown), run_time=0.9)
        self.wait(0.4)

        done = np.eye(2)
        for title, m in (("a shear", [[1, 1], [0, 1]]), ("then a turn", [[0, -1], [1, 0]])):
            self.next_section(title)
            done = np.array(m) @ done
            target = [[float(done[0][0]), float(done[0][1])], [float(done[1][0]), float(done[1][1])]]
            self.play(plane.animate.apply_matrix(m, about_point=centre), Transform(ij, arrows(target)),
                      Transform(shown, matrix(target)), run_time=2.2)
            self.wait(0.6)


class ClassicSurface(ThreeDScene):
    """A surface in 3-D with the camera moving round it, and a point rolling downhill on it."""

    def construct(self):
        def f(u, v):
            return 0.6 * np.sin(u) * np.cos(v) + 0.07 * (u * u + v * v) - 0.5

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-1.5, 1.5, 1], x_length=6, y_length=6, z_length=3)
        surface = Surface(lambda u, v: axes.c2p(u, v, f(u, v)), u_range=[-3, 3], v_range=[-3, 3], resolution=(26, 26),
                          fill_opacity=0.85, checkerboard_colors=[BLUE_D, BLUE_E], stroke_color=BLUE_A, stroke_width=0.5)
        self.set_camera_orientation(phi=64 * DEGREES, theta=-55 * DEGREES, zoom=1.0, frame_center=[0, 0, 1.1])

        self.next_section("the surface")
        self.play(Create(axes), run_time=1.0)
        self.play(Create(surface), run_time=2.2)
        self.wait(0.4)

        self.next_section("round it")
        self.move_camera(theta=35 * DEGREES, run_time=4.0)
        self.wait(0.4)

        self.next_section("downhill")
        p = np.array([-2.7, -0.4])
        pts = []
        for _ in range(260):  # follow the slope down in small steps
            pts.append(axes.c2p(p[0], p[1], f(*p) + 0.05))
            g = np.array([0.6 * np.cos(p[0]) * np.cos(p[1]) + 0.14 * p[0], -0.6 * np.sin(p[0]) * np.sin(p[1]) + 0.14 * p[1]])
            p = p - 0.09 * g
        path = VMobject(stroke_color=YELLOW, stroke_width=5).set_points_smoothly(pts[::6])
        dot = Dot3D(pts[0], radius=0.09, color=YELLOW)
        self.play(FadeIn(dot), run_time=0.4)
        self.play(MoveAlongPath(dot, path), Create(path), run_time=3.2, rate_func=smooth)
        self.wait(0.6)


class ClassicNetwork(Scene):
    """A small neural network: layers of neurons, weights as coloured lines, a signal passing through."""

    def construct(self):
        rng = np.random.default_rng(4)
        sizes = [7, 5, 5, 3]
        xs = np.linspace(-4.2, 4.2, len(sizes))
        layers = [VGroup(*[Circle(radius=0.2, stroke_color=WHITE, stroke_width=2.5, fill_color=WHITE, fill_opacity=0)
                           .move_to([x, (k - (n - 1) / 2) * 0.62 - 0.9, 0]) for k in range(n)]) for x, n in zip(xs, sizes)]
        weights = [rng.normal(0, 1, (len(a), len(b))) for a, b in zip(layers, layers[1:])]
        edges = [VGroup(*[Line(p.get_right(), q.get_left(), stroke_width=1.0 + 2.2 * min(1, abs(w[i][j])), stroke_opacity=0.25 + 0.5 * min(1, abs(w[i][j])),
                               color=BLUE if w[i][j] > 0 else RED) for i, p in enumerate(a) for j, q in enumerate(b)])
                 for a, b, w in zip(layers, layers[1:], weights)]

        self.next_section("the network")
        self.play(LaggedStart(*[GrowFromCenter(n) for layer in layers for n in layer], lag_ratio=0.04), run_time=1.4)
        self.play(LaggedStart(*[Create(e) for group in edges for e in group], lag_ratio=0.01), run_time=2.0)
        self.wait(0.4)

        self.next_section("a signal passes through")
        act = rng.uniform(0, 1, sizes[0])
        self.play(*[n.animate.set_fill(opacity=float(a)) for n, a in zip(layers[0], act)], run_time=0.8)
        for k, w in enumerate(weights):
            flashes = [ShowPassingFlash(e.copy().set_stroke(YELLOW, width=3, opacity=1), time_width=0.4) for e in edges[k]]
            act = 1 / (1 + np.exp(-(act @ w) * 1.6))
            self.play(LaggedStart(*flashes, lag_ratio=0.01), run_time=1.1)
            self.play(*[n.animate.set_fill(opacity=float(a)) for n, a in zip(layers[k + 1], act)], run_time=0.5)
        self.wait(0.3)

        self.next_section("the answer")
        best = int(np.argmax(act))
        box = SurroundingRectangle(layers[-1][best], color=YELLOW, buff=0.12)
        label = MathTex(rf"{act[best]:.2f}", color=YELLOW).next_to(box, RIGHT, buff=0.25)
        self.play(Create(box), Write(label), run_time=0.9)
        self.wait(0.6)


class ClassicFourier(Scene):
    """Sine waves that add up to a square wave, then circles turning on circles that draw a shape."""

    def construct(self):
        colours = [BLUE, TEAL, GREEN, YELLOW]
        odd = [1, 3, 5, 7]
        left, width = -6.2, 5.2

        def wave(k, y, amp=0.42):
            return FunctionGraph(lambda x: amp * 4 / (np.pi * k) * np.sin(k * (x - left) * 2 * np.pi / width), x_range=[left, left + width, 0.01]).shift(UP * y)

        def total(n, y):
            return FunctionGraph(lambda x: sum(1.0 * 4 / (np.pi * k) * np.sin(k * (x - left) * 2 * np.pi / width) for k in odd[:n]),
                                 x_range=[left, left + width, 0.01], color=WHITE).shift(UP * y)

        ys = [1.6, 0.6, -0.4, -1.4]
        waves = [wave(k, y).set_color(c) for k, y, c in zip(odd, ys, colours)]
        rules = VGroup(*[Line([left, y, 0], [left + width, y, 0], stroke_width=1, color=GREY) for y in ys])
        sum_y = -1.0
        axis = Line([0.9, sum_y, 0], [0.9 + width, sum_y, 0], stroke_width=1, color=GREY)
        shifted = lambda g: g.shift(RIGHT * (0.9 - left))
        shown = shifted(total(1, sum_y))
        plus = MathTex(r"\sin x + \tfrac{1}{3}\sin 3x + \tfrac{1}{5}\sin 5x + \cdots", font_size=38).move_to([0.9 + width / 2, 1.4, 0])

        self.next_section("one wave")
        self.play(Create(rules[0]), Create(waves[0]), run_time=1.2)
        self.play(Create(axis), TransformFromCopy(waves[0], shown), run_time=1.0)
        self.wait(0.3)

        self.next_section("add more")
        self.play(Write(plus), run_time=1.0)
        for n in (2, 3, 4):
            self.play(Create(rules[n - 1]), Create(waves[n - 1]), run_time=0.8)
            self.play(Transform(shown, shifted(total(n, sum_y))), run_time=0.8)
        self.wait(0.5)

        self.next_section("circles on circles")
        self.play(*[FadeOut(m) for m in (*waves, rules, axis, shown, plus)], run_time=0.6)
        # turning arrows placed tip to tail; the last tip draws the curve
        terms = [(1, 1.5, 0.0), (-2, 0.75, 0.6), (3, 0.42, 1.2), (-5, 0.24, 0.3)]  # turns per loop, length, start angle
        centre = np.array([0.0, -0.9, 0.0])
        t = ValueTracker(0.0)

        def tips(v):
            p, out = centre.copy(), [centre.copy()]
            for f, r, a in terms:
                p = p + r * np.array([np.cos(f * v + a), np.sin(f * v + a), 0.0])
                out.append(p.copy())
            return out

        def arms():
            pts = tips(t.get_value())
            g = VGroup()
            for (f, r, a), p, q, c in zip(terms, pts, pts[1:], colours):
                g.add(Circle(radius=r, stroke_color=c, stroke_width=1.5, stroke_opacity=0.5).move_to(p), Line(p, q, stroke_width=3, color=c))
            return g

        machine = always_redraw(arms)
        trace = VMobject(stroke_color=YELLOW, stroke_width=4)
        trace.add_updater(lambda m: m.set_points_as_corners([tips(v)[-1] for v in np.linspace(0, t.get_value(), max(2, int(200 * t.get_value() / TAU) + 2))]))
        self.play(FadeIn(machine), run_time=0.6)
        self.add(trace)
        self.play(t.animate.set_value(TAU), run_time=7.0, rate_func=linear)
        trace.clear_updaters()
        self.wait(0.6)


class ClassicSphere(ThreeDScene):
    """Four points on a sphere and the solid they span, with the camera going round."""

    def construct(self):
        sphere = Surface(lambda u, v: 2.2 * np.array([np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)]), u_range=[0, TAU], v_range=[0.001, PI - 0.001],
                         resolution=(24, 16), fill_opacity=0.18, checkerboard_colors=[BLUE_E, BLUE_E], stroke_color=BLUE_B, stroke_width=0.6)
        ang = [(0.4, 0.5), (2.6, 1.0), (4.4, 1.3), (1.5, 2.5)]
        pts = [2.2 * np.array([np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)]) for u, v in ang]
        dots = VGroup(*[Dot3D(p, radius=0.07, color=YELLOW) for p in pts])
        faces = VGroup(*[Polygon(pts[a], pts[b], pts[c], stroke_color=YELLOW, stroke_width=2, fill_color=BLUE_B, fill_opacity=0.35)
                         for a, b, c in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))])
        self.set_camera_orientation(phi=68 * DEGREES, theta=-40 * DEGREES, zoom=0.95, frame_center=[0, 0, 0.9])

        self.next_section("a sphere")
        self.play(Create(sphere), run_time=2.0)
        self.wait(0.3)

        self.next_section("four points")
        self.play(LaggedStart(*[FadeIn(d, scale=3) for d in dots], lag_ratio=0.3), run_time=1.4)
        self.play(LaggedStart(*[DrawBorderThenFill(f) for f in faces], lag_ratio=0.25), run_time=2.0)
        self.wait(0.3)

        self.next_section("round it")
        self.move_camera(theta=80 * DEGREES, run_time=5.0)
        self.wait(0.5)
