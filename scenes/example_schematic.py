"""An example schematic in the plotter look: a chain of three stages whose results are kept.

Step 1: every stage runs once. Step 2: the last stage's setting changes and only it runs again;
the slow stage's picture and counter stay exactly as they were.

    python render_steps.py example_schematic.py ExampleSchematic ../deck/steps/schematic
"""

from manim import DOWN, RIGHT, UP, Create, FadeIn, FadeOut, Indicate, LaggedStart, Scene, VGroup, linear

from plot_look import *
from schematic import *

TOP = 0.85  # height of the row of boxes: the slide's title and caption sit above
PICTURES = -0.85  # height of the row of pictures
SIDE = 1.9  # of a picture
BODIES = [(-0.45, 0.4, 0.42, 0.3), (0.5, 0.25, 0.3, 0.42), (0.1, -0.55, 0.5, 0.26)]  # centre and half-axes, picture half-widths


class ExampleSchematic(Scene):
    def construct(self):
        labels, widths = ["source", "slow stage", "threshold"], [1.9, 2.4, 2.3]
        boxes, arrows, xs = chain(labels, widths, -5.0, 5.0, TOP)
        at = [RIGHT * x + UP * PICTURES for x in xs]
        frames = [picture_frame(c, SIDE) for c in at]
        pictures, counters, ran = {}, {}, [0, 0, 0]

        def picture(kind: str, c, size: float = 1.0) -> VGroup:
            """A drawn stand-in for a stage's output: outlines, soft hatching, or outlined and hatched."""
            k, g = SIDE / 2, VGroup()
            for cx, cy, a, b in BODIES:
                p, a, b = c + RIGHT * cx * k + UP * cy * k, a * k * size, b * k * size
                if kind == "source":
                    g.add(oval(p, a, b, width=1.5))
                elif kind == "slow":
                    g.add(oval_hatch(p, a * 1.25, b * 1.25, gap=0.16, width=1.2), oval_hatch(p, a * 0.8, b * 0.8, gap=0.055))
                else:
                    g.add(oval(p, a, b, width=3), oval_hatch(p, a, b, gap=0.09))
            return g

        def run(i: int, new, work: float = 0.3, show: float = 0.3):
            """Stage ``i`` runs: its box is hatched while it works, then its picture and counter are the new ones."""
            lines = hatch(boxes[i].get_center(), widths[i], 0.7)
            self.play(LaggedStart(*[Create(ln) for ln in lines], lag_ratio=0.5, rate_func=linear), run_time=work)
            ran[i] += 1
            out = [FadeOut(pictures[i])] if i in pictures else []
            if i > 0:  # the source is read, not computed: no counter
                count = counter(ran[i]).move_to(at[i] + DOWN * (SIDE / 2 + 0.45))
                out += [FadeIn(count)] + ([FadeOut(counters[i])] if i in counters else [])
                counters[i] = count
            self.play(FadeIn(new), FadeOut(lines), *out, run_time=show)
            pictures[i] = new

        self.add(VGroup(*boxes), arrows, VGroup(*frames))  # what stands there before the first press

        self.next_section("every stage runs once")
        self.wait(0.3)
        run(0, picture("source", at[0]), work=0.3)
        run(1, picture("slow", at[1]), work=2.0, show=0.5)  # the slow one takes visibly longer
        run(2, picture("threshold", at[2]), work=0.3)
        self.wait(0.8)

        self.next_section("a new threshold")
        self.play(Indicate(boxes[2], color=FG, scale_factor=1.12), run_time=0.7)  # what was changed
        run(2, picture("threshold", at[2], 0.7), work=0.5, show=0.5)
        self.wait(0.4)
        # the point of the step: the slow stage did not run. Its picture and its counter are pointed at, unchanged.
        self.play(Indicate(VGroup(frames[1], pictures[1]), color=FG, scale_factor=1.07),
                  Indicate(counters[1], color=FG, scale_factor=1.15), run_time=1.2)
        self.wait(0.8)
