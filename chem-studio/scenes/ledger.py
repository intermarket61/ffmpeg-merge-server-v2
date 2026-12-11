"""The energy ledger, the term-by-term equation and the keyword caption.
Render: manim -qh scenes/ledger.py Ledger"""
from library import *


class Ledger(Scene):
    def construct(self):
        self.camera.background_color = B.TINT_WARM

        ax, labels = energy_axes()
        ax.shift(UP * 0.4)
        labels[0].next_to(ax.x_axis, DOWN, buff=0.2)
        labels[1].next_to(ax.y_axis, LEFT, buff=0.2)
        self.play(Create(ax, run_time=1.0), FadeIn(labels))

        # draw-on curve, the model channel's signature move
        curve = reaction_curve(ax)
        self.play(Create(curve, run_time=B.T_DRAW))

        # activation energy marker, dashed, cyan
        x_peak = 4.2
        y0 = curve.underlying_function(0.5)
        y1 = curve.underlying_function(x_peak)
        ea = VGroup(
            DashedLine(ax.c2p(0.5, y0), ax.c2p(x_peak, y0), color=B.CYAN, stroke_width=2),
            DashedLine(ax.c2p(x_peak, y0), ax.c2p(x_peak, y1), color=B.CYAN, stroke_width=2),
            label("Ea", B.CYAN).next_to(ax.c2p(x_peak, (y0 + y1) / 2), RIGHT, buff=0.15),
        )
        cap = caption("The hill is the price of the reaction.", "the price", B.CYAN)
        self.play(Create(ea, run_time=0.8), FadeIn(cap))
        self.wait(B.T_HOLD)

        # catalyst: the same curve, lower hill, in green
        cat = reaction_curve(ax, peak=3.6, color=B.GREEN)
        cap2 = caption("A catalyst does not push. It lowers the hill.", "lowers the hill", B.GREEN)
        swap_caption(self, cap, cap2, extra_out=[FadeOut(ea)], extra_in=[Transform(curve, cat, run_time=1.2)])
        self.wait(B.T_HOLD)

        # equation, term by term, live term in accent
        self.play(FadeOut(VGroup(ax, labels, curve, cap2)))
        terms = ["2H₂", "+", "O₂", "→", "2H₂O"]
        colors = [B.WHITE, B.MUTED, B.CYAN, B.MUTED, B.AMBER]
        eq = VGroup(*[Text(t, font=B.FONT, font_size=48, weight=BOLD, color=c) for t, c in zip(terms, colors)])
        eq.arrange(RIGHT, buff=0.4)
        for part in eq:
            self.play(FadeIn(part, shift=UP * 0.15, run_time=0.35))
            self.wait(0.15)
        cap3 = caption("Breaking bonds costs energy. Forming them releases it.", "releases it", B.AMBER)
        self.play(FadeIn(cap3))
        self.wait(1.0)
