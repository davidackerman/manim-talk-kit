"""Scenes in the usual Manim style, the one 3Blue1Brown's videos have: coloured filled shapes,
smooth curves, LaTeX lettering, moving cameras, 3-D and simulations. Needs a LaTeX install.
The subjects are familiar ones; the scenes were written for this kit, not copied from a video.

    python render_steps.py classic.py ClassicGraph ../deck/steps/classic_graph
    python render_steps.py classic.py ClassicTransform ../deck/steps/classic_transform
    python render_steps.py classic.py ClassicNetwork ../deck/steps/classic_network
    python render_steps.py classic.py ClassicFourier ../deck/steps/classic_fourier
    python render_steps.py classic.py ClassicSurface ../deck/steps/classic_surface
    python render_steps.py classic.py ClassicSphere ../deck/steps/classic_sphere
    python render_steps.py classic.py ClassicPendulum ../deck/steps/classic_pendulum
    python render_steps.py classic.py ClassicField ../deck/steps/classic_field
    python render_steps.py classic.py ClassicGalton ../deck/steps/classic_galton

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


class ClassicPendulum(Scene):
    """A simulation: a double pendulum, then a second one started a hundredth of a radian away."""

    def construct(self):
        g, dt, T = 9.8, 1 / 600, 11.0

        def step(s):
            a, b, wa, wb = s
            d = a - b
            den = 3 - np.cos(2 * d)
            return np.array([
                wa, wb,
                (-3 * g * np.sin(a) - g * np.sin(a - 2 * b) - 2 * np.sin(d) * (wb**2 + wa**2 * np.cos(d))) / den,
                2 * np.sin(d) * (2 * wa**2 + 2 * g * np.cos(a) + wb**2 * np.cos(d)) / den,
            ])

        def solve(a0):
            s, out = np.array([a0, 2.2, 0.0, 0.0]), []
            for _ in range(int(T / dt) + 1):
                out.append(s[:2].copy())
                k1 = step(s); k2 = step(s + dt / 2 * k1); k3 = step(s + dt / 2 * k2); k4 = step(s + dt * k3)
                s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            return np.array(out)

        pivot, L = np.array([0, 0.2, 0]), 1.6
        t = ValueTracker(0)

        def joints(sol, time):
            a, b = sol[min(int(time / dt), len(sol) - 1)]
            p1 = pivot + L * np.array([np.sin(a), -np.cos(a), 0])
            return p1, p1 + L * np.array([np.sin(b), -np.cos(b), 0])

        def pendulum(sol, colour):
            def arms():
                p1, p2 = joints(sol, t.get_value())
                return VGroup(Line(pivot, p1, stroke_width=5), Line(p1, p2, stroke_width=5),
                              Dot(p1, radius=0.09), Dot(p2, radius=0.13, color=colour)).set_z_index(2)

            def trail():
                now = t.get_value()
                pts = [joints(sol, s)[1] for s in np.arange(max(0, now - 2.5), now + 1e-9, 1 / 120)]
                line = VMobject(stroke_color=colour, stroke_width=3)
                if len(pts) > 1:
                    line.set_points_smoothly(pts) if len(pts) < 4 else line.set_points_as_corners(pts)
                return line

            return always_redraw(trail), always_redraw(arms)

        one = solve(2.0)
        two = solve(2.01)
        trail1, arms1 = pendulum(one, BLUE)

        self.next_section("one pendulum")
        self.play(FadeIn(Dot(pivot, radius=0.07, color=GREY).set_z_index(3)), FadeIn(arms1), run_time=0.8)
        self.add(trail1)
        self.play(t.animate.set_value(6), run_time=6, rate_func=linear)

        self.next_section("a second one, almost the same")
        self.play(t.animate.set_value(0), run_time=1.2)
        trail2, arms2 = pendulum(two, YELLOW)
        note = MathTex(r"\Delta\theta = 0.01", color=YELLOW).move_to(RIGHT * 5.0 + DOWN * 0.2)
        self.add(trail2, arms2, trail1, arms1)
        self.play(Write(note), run_time=0.8)
        self.play(t.animate.set_value(10.5), run_time=10.5, rate_func=linear)
        self.wait(0.3)


class ClassicField(Scene):
    """A simulation: a vector field as arrows, then points carried along it."""

    def construct(self):
        def flow(p):
            y = p[1] + 0.7
            return np.array([y, -np.sin(p[0] * 1.2) - 0.25 * y, 0])

        field = ArrowVectorField(flow, x_range=[-6.3, 6.3, 0.7], y_range=[-3.3, 1.9, 0.65], length_func=lambda n: 0.5 * sigmoid(n))

        self.next_section("a field")
        self.play(LaggedStartMap(FadeIn, field, lag_ratio=0.004), run_time=2.0)
        self.wait(0.4)

        self.next_section("points carried along it")
        rng = np.random.default_rng(3)
        dots = VGroup(*[Dot([x, y, 0], radius=0.07, color=YELLOW) for x, y in zip(rng.uniform(-6, 6, 36), rng.uniform(-3.1, 1.7, 36))])
        trails = VGroup(*[TracedPath(d.get_center, stroke_color=YELLOW, stroke_width=2.5, dissipating_time=0.9) for d in dots])
        self.play(field.animate.set_opacity(0.35), FadeIn(dots, scale=0.5), run_time=0.8)
        self.add(trails)

        def move(m, dt):
            for d in m:
                p = d.get_center()
                for _ in range(4):
                    p = p + flow(p) * dt / 4 * 0.9
                d.move_to(p)

        dots.add_updater(move)
        self.wait(8)
        dots.remove_updater(move)
        self.wait(0.3)


class ClassicGalton(Scene):
    """A simulation: balls fall through rows of pegs and pile up as a bell curve."""

    def construct(self):
        rows, n, dx, dy, top, floor = 8, 200, 0.62, 0.4, 1.7, -3.6
        hop, gap, fall, per, pitch = 0.16, 0.04, 0.55, 4, 0.135
        rng = np.random.default_rng(138)

        pegs = VGroup(*[Dot([(i - r / 2) * dx, top - r * dy, 0], radius=0.05, color=GREY_B) for r in range(rows) for i in range(r + 1)])
        walls = VGroup(*[Line([(k - rows / 2 - 0.5) * dx, floor, 0], [(k - rows / 2 - 0.5) * dx, top - rows * dy + 0.1, 0], stroke_width=2, color=GREY)
                         for k in range(rows + 2)], Line([-(rows / 2 + 0.5) * dx, floor, 0], [(rows / 2 + 0.5) * dx, floor, 0], stroke_width=2, color=GREY))

        counts, paths = np.zeros(rows + 1, int), []
        for k in range(n):
            xs = np.concatenate([[0.0], np.cumsum(rng.choice([-0.5, 0.5], rows))]) * dx
            b = int(round(xs[-1] / dx + rows / 2))
            c = counts[b]; counts[b] += 1
            rest = np.array([xs[-1] + (c % per - (per - 1) / 2) * pitch, floor + 0.08 + (c // per) * pitch, 0])
            paths.append((k * gap, xs, rest))

        def place(k, now):
            start, xs, rest = paths[k]
            tau = now - start
            if tau < 0:
                return None
            r = int(tau / hop)
            if r < rows:
                u = tau / hop - r
                return np.array([xs[r] + (xs[r + 1] - xs[r]) * u, top + 0.12 - (r + u) * dy + 0.12 * 4 * u * (1 - u), 0])
            u = min(1.0, (tau - rows * hop) / fall)
            leave = np.array([xs[-1], top + 0.12 - rows * dy, 0])
            return leave + (rest - leave) * np.array([u, u * u, 0])

        t = ValueTracker(0)
        balls = VGroup(*[Dot(radius=0.06, color=BLUE_C) for _ in range(n)])

        def update(m):
            now = t.get_value()
            for k, d in enumerate(m):
                p = place(k, now)
                d.set_opacity(0 if p is None else 1)
                if p is not None:
                    d.move_to(p)

        update(balls)
        balls.add_updater(update)

        self.next_section("pegs")
        self.play(FadeIn(pegs, lag_ratio=0.05), Create(walls), run_time=1.5)
        self.add(balls)
        self.wait(0.3)

        self.next_section("balls fall, left or right at each peg")
        end = (n - 1) * gap + rows * hop + fall
        self.play(t.animate.set_value(end), run_time=end, rate_func=linear)
        balls.remove_updater(update)
        self.wait(0.3)

        self.next_section("the pile is a bell curve")
        sd = np.sqrt(rows) / 2 * dx
        bell = FunctionGraph(lambda x: floor + 0.08 + n * dx * np.exp(-x * x / (2 * sd * sd)) / (sd * np.sqrt(2 * np.pi)) / per * pitch,
                             x_range=[-(rows / 2 + 0.5) * dx, (rows / 2 + 0.5) * dx], color=YELLOW, stroke_width=5)
        law = MathTex(r"\frac{1}{\sigma\sqrt{2\pi}}\,e^{-x^2/2\sigma^2}", color=YELLOW).move_to(RIGHT * 4.8 + DOWN * 1.6)
        self.play(Create(bell), run_time=1.4)
        self.play(Write(law), run_time=1.0)
        self.wait(0.6)
