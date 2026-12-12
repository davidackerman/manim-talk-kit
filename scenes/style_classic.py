"""Scenes in Manim's own style: filled shapes, smooth curves, its colours, LaTeX lettering and
the 3-D camera. Nothing here uses the looks in plot_look.py. Needs a LaTeX install.

    python render_steps.py style_classic.py ClassicGraph ../deck/styles/classic_graph
    python render_steps.py style_classic.py ClassicTransform ../deck/styles/classic_transform
    python render_steps.py style_classic.py ClassicSurface ../deck/styles/classic_surface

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
