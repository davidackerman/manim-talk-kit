"""Scenes in the style of an explainer video: a navy ground that deepens downward, solid
round-cornered panels, one teal for whatever is being talked about, a row of stages across the
top with the current one lit, pill tags, a clean sans and a monospace. Inspired by Adom
Industries' explainer videos. No LaTeX needed.

    python render_steps.py explainer.py ExplainerChain ../deck/steps/explainer_chain
    python render_steps.py explainer.py ExplainerCompare ../deck/steps/explainer_compare

Each ``self.next_section`` is one key press in the deck.
"""

import glob
import os

import manimpango
import numpy as np
from manim import *

from pictures import tissue, two_colour

for _f in glob.glob(os.path.join(os.path.dirname(__file__), "..", "deck", "fonts", "*.ttf")):
    manimpango.register_font(_f)

TOP, LOW = "#0b1a33", "#0e2a55"  # the ground, from the top of the frame to the bottom
INK, SOFT, DIM, TEAL, PANEL = "#eaf1f8", "#9db0c6", "#4f6682", "#3ddbd0", "#12284c"
config.background_color = TOP


def words(s, size=30, color=INK, font="Poppins", **kw):
    """Text typeset large and scaled down, which keeps the letter spacing even at small sizes."""
    return Text(s, font=font, font_size=size * 6, color=color, **kw).scale(1 / 6)


def mono(s, size=20, color=SOFT):
    return words(s, size, color, font="IBM Plex Mono")


def ground():
    top, low = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], dtype=float) for c in (TOP, LOW))
    t = np.linspace(0, 1, 270)[:, None, None]
    im = ImageMobject(np.repeat(((1 - t) * top + t * low).astype(np.uint8), 4, axis=1))
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["linear"])
    return im.stretch_to_fit_width(config.frame_width + 0.02).stretch_to_fit_height(config.frame_height + 0.02).set_z_index(-100)


def pill(s, color=TEAL):
    text = mono(s, 18, color)
    return VGroup(RoundedRectangle(corner_radius=0.21, width=text.width + 0.5, height=0.42, stroke_color=color, stroke_width=1.5,
                                   fill_color=color, fill_opacity=0.12), text)


def panel(width, height, at, label):
    box = RoundedRectangle(corner_radius=0.18, width=width, height=height, stroke_color=DIM, stroke_width=1.2, fill_color=PANEL, fill_opacity=1).move_to(at)
    tag = mono(label, 15).move_to(box.get_corner(UL) + RIGHT * 0.25 + DOWN * 0.25, aligned_edge=UL)
    return VGroup(box, tag)


def icon(kind, state):
    """A stage of the chain: a ring with a small drawing in it. state: 'next', 'now' or 'done'."""
    c = {"next": DIM, "now": TEAL, "done": INK}[state]
    ring = Circle(radius=0.38, stroke_color=c, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.16 if state == "now" else 0)
    line = dict(stroke_color=c, stroke_width=2.2)
    if kind == "acquire":  # a lens
        g = VGroup(Circle(radius=0.12, **line).shift(UP * 0.04 + LEFT * 0.04), Line([0.05, -0.05, 0], [0.17, -0.17, 0], **line))
    elif kind == "stitch":  # tiles
        g = VGroup(*[Square(0.14, **line).move_to([x, y, 0]) for x in (-0.09, 0.09) for y in (-0.09, 0.09)])
    elif kind == "align":  # two frames, one off the other
        g = VGroup(RoundedRectangle(corner_radius=0.03, width=0.24, height=0.24, **line).shift(LEFT * 0.05 + UP * 0.05),
                   RoundedRectangle(corner_radius=0.03, width=0.24, height=0.24, **line).shift(RIGHT * 0.05 + DOWN * 0.05))
    elif kind == "segment":  # an outline
        g = VGroup(Ellipse(width=0.34, height=0.24, **line).rotate(0.4), Dot(radius=0.03, color=c))
    else:  # measure: bars
        g = VGroup(*[Line([x, -0.14, 0], [x, -0.14 + h, 0], **line) for x, h in ((-0.12, 0.12), (0.0, 0.28), (0.12, 0.2))])
    return VGroup(ring, g)


class ExplainerChain(Scene):
    """A pipeline as a row of stages with the current one lit, a headline, a plot with its peak
    named, and the real thing beside the plot."""

    def construct(self):
        self.add(ground())
        kinds = ["acquire", "stitch", "align", "segment", "measure"]
        xs = np.linspace(-4.6, 4.6, len(kinds))
        y = 1.75

        def stage(i, state):
            return icon(kinds[i], state).move_to([xs[i], y, 0])

        icons = [stage(i, "next") for i in range(len(kinds))]
        wires = VGroup(*[Line([a + 0.46, y, 0], [b - 0.46, y, 0], stroke_color=DIM, stroke_width=2) for a, b in zip(xs, xs[1:])])
        names = VGroup(*[mono(k, 16).move_to([x, y - 0.62, 0]) for k, x in zip(kinds, xs)])

        def light(now):
            return [Transform(icons[i], stage(i, "done" if i < now else "now" if i == now else "next")) for i in range(len(kinds))]

        headline = words("Only the part you look at is computed", 34, t2c={"computed": TEAL}).move_to([-5.9, 0.35, 0], aligned_edge=LEFT)

        self.next_section("the chain")
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in icons], lag_ratio=0.12), Create(wires), FadeIn(names), run_time=1.4)
        self.play(*light(0), run_time=0.5)
        self.play(Write(headline), run_time=1.2)
        self.wait(0.4)

        self.next_section("where the work is")
        x1, x2, by = xs[1] - 0.45, xs[2] + 0.45, y - 0.92
        bracket = VMobject(stroke_color=TEAL, stroke_width=2).set_points_as_corners([[x1, by + 0.1, 0], [x1, by, 0], [x2, by, 0], [x2, by + 0.1, 0]])
        note = mono("runs when asked for", 15, TEAL).next_to(bracket, DOWN, buff=0.1)
        left = panel(6.4, 2.75, [-2.75, -2.25, 0], "match score")
        ox, oy, pw, ph = -5.4, -3.2, 5.3, 1.75
        axes = VGroup(Line([ox, oy, 0], [ox + pw, oy, 0], stroke_color=DIM, stroke_width=1.5), Line([ox, oy, 0], [ox, oy + ph, 0], stroke_color=DIM, stroke_width=1.5))
        u = np.linspace(0, 1, 160)
        score = 0.82 * np.exp(-((u - 0.62) / 0.07) ** 2) + 0.1 + 0.035 * np.sin(31 * u) + 0.03 * np.sin(57 * u + 1)
        curve = VMobject(stroke_color=INK, stroke_width=3).set_points_smoothly([[ox + pw * a, oy + ph * b, 0] for a, b in zip(u, score)])
        self.play(*light(2), run_time=0.6)
        self.play(Create(bracket), FadeIn(note), run_time=0.7)
        self.play(FadeIn(left, shift=UP * 0.2), Create(axes), run_time=0.7)
        self.play(Create(curve), run_time=1.6)
        self.wait(0.4)

        self.next_section("the result")
        k = int(np.argmax(score))
        peak = np.array([ox + pw * u[k], oy + ph * score[k], 0])
        dot = Dot(peak, radius=0.07, color=TEAL)
        label = mono("peak 0.82", 17, TEAL).move_to(peak + LEFT * 1.5 + UP * 0.05)
        leader = Line(label.get_right() + RIGHT * 0.08, peak + LEFT * 0.12, stroke_color=TEAL, stroke_width=1.5)
        right = panel(4.6, 2.75, [3.35, -2.25, 0], "on the data")
        data = tissue((150, 300), 40, radius=(12, 22), seed=5)
        picture = ImageMobject(two_colour(data, data))
        picture.stretch_to_fit_width(4.1).stretch_to_fit_height(2.05).move_to([3.35, -2.42, 0])
        pills = VGroup(pill("cached"), pill("3 chunks"), pill("0.4 s")).arrange(RIGHT, buff=0.2).move_to([-5.9, -0.3, 0], aligned_edge=LEFT)
        self.play(*light(4), FadeOut(bracket), FadeOut(note), run_time=0.6)
        self.play(FadeIn(dot, scale=2.5), Create(leader), FadeIn(label), run_time=0.8)
        self.play(FadeIn(right, shift=UP * 0.2), FadeIn(picture), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in pills], lag_ratio=0.25), run_time=0.9)
        self.wait(0.6)


class ExplainerCompare(Scene):
    """Two cards with a bar and a number each: the old way and the new one."""

    def construct(self):
        self.add(ground())
        scale = 0.125  # screen units per second

        def card(yc, title, color):
            box = RoundedRectangle(corner_radius=0.2, width=11.2, height=1.75, stroke_color=DIM, stroke_width=1.2, fill_color=PANEL, fill_opacity=1).move_to([0, yc, 0])
            return VGroup(box, words(title, 24, color).move_to(box.get_corner(UL) + RIGHT * 0.4 + DOWN * 0.4, aligned_edge=UL))

        def bar(yc, value, color):
            w = max(0.36, value.get_value() * scale)
            return RoundedRectangle(corner_radius=0.18, width=w, height=0.36, stroke_width=0, fill_color=color, fill_opacity=1).move_to([-5.2 + w / 2, yc - 0.38, 0])

        def reading(yc, value, color):
            w = max(0.36, value.get_value() * scale)
            return mono(f"{value.get_value():.0f} s", 26, color).move_to([-5.2 + w + 0.25, yc - 0.38, 0], aligned_edge=LEFT)

        a, b = ValueTracker(0.0), ValueTracker(0.0)
        cards = [card(0.55, "whole volume first", SOFT), card(-1.65, "only what is in view", TEAL)]

        self.next_section("two ways")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.3), run_time=1.2)
        self.wait(0.3)

        self.next_section("the old way")
        bar_a, num_a = always_redraw(lambda: bar(0.55, a, DIM)), always_redraw(lambda: reading(0.55, a, SOFT))
        self.add(bar_a, num_a)
        self.play(a.animate.set_value(42), run_time=3.0, rate_func=linear)
        self.wait(0.3)

        self.next_section("the new way")
        bar_b, num_b = always_redraw(lambda: bar(-1.65, b, TEAL)), always_redraw(lambda: reading(-1.65, b, TEAL))
        self.add(bar_b, num_b)
        self.play(b.animate.set_value(6), run_time=0.9, rate_func=linear)
        tag = pill("7x sooner").scale(1.3).move_to([3.9, -2.03, 0])
        self.play(FadeIn(tag, scale=1.4), run_time=0.6)
        self.wait(0.6)
