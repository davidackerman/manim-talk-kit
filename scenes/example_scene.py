"""An example clip in the plotter look, in two steps: one ``next_section`` per press.

    python render_steps.py example_scene.py Example ../deck/steps/example
"""

import numpy as np
from manim import DOWN, LEFT, RIGHT, UP, Create, FadeIn, ParametricFunction, Scene, Write

from plot_look import *


class Example(Scene):
    def construct(self):
        box = frame(8.0, 3.6).shift(UP * 0.5)
        ax = axis(8.0, [0, 20, 40, 60, 80], unit="seconds").next_to(box, DOWN, buff=0.5)

        self.add(box, ax)  # there before the first press, so the slide is not empty

        self.next_section("the curve")

        def point(t: float) -> np.ndarray:
            x = -3.6 + 7.2 * t
            y = 1.3 * np.exp(-(((t - 0.62) / 0.11) ** 2)) + 0.12 * np.sin(31 * t) * (1 - t) - 0.9
            return box.get_center() + np.array([x, y, 0.0])

        curve = ParametricFunction(point, t_range=[0, 1, 0.004], stroke_color=FG, stroke_width=STROKE)
        self.play(Create(curve), run_time=2.5, rate_func=lambda t: t)
        self.wait(0.3)

        self.next_section("the label")
        peak = point(0.62)
        label = name("peak", 24).move_to(peak + UP * 0.45 + LEFT * 1.3)
        value = number("50 s", 24).next_to(label, DOWN, buff=0.15).align_to(label, LEFT)
        self.play(Write(label), run_time=0.8)
        self.play(FadeIn(value, shift=RIGHT * 0.1), run_time=0.6)
        self.wait(0.5)
