"""The zoom ladder: kitchen, glass, drop, molecule, bond, electron, then the title.
Same six stops, same timing, every video. Render: manim -qh scenes/opener.py Opener"""
from library import *
from mascot import Electron


class Opener(Scene):
    def construct(self):
        self.camera.background_color = B.TINT_COLD

        # 1. kitchen scale: a glass of water, thin white strokes
        glass = VGroup(
            RoundedRectangle(width=1.6, height=2.4, corner_radius=0.12, color=B.WHITE, stroke_width=2),
            Rectangle(width=1.5, height=1.5, color=B.CYAN, fill_opacity=0.18, stroke_width=0).shift(DOWN * 0.4),
        )
        cap = caption("Every glass of water is holding a question.", "holding a question", B.CYAN)
        self.play(Create(glass[0], run_time=B.T_DRAW), FadeIn(glass[1], run_time=B.T_IN), FadeIn(cap))
        self.wait(B.T_HOLD)

        # 2. drop
        drop = Circle(radius=0.9, color=B.CYAN, stroke_width=2, fill_opacity=0.08)
        self.play(FadeOut(glass, scale=6), FadeIn(drop, scale=0.15), run_time=0.9)

        # 3. molecule (real 104.5 degree geometry)
        mol = water(scale=2.0)
        cap2 = caption("Down here, it is two kinds of atom and one angle.", "one angle", B.AMBER)
        self.play(FadeOut(drop, scale=6), FadeIn(mol, scale=0.15), FadeOut(cap), run_time=0.9)
        self.play(FadeIn(cap2, run_time=B.T_IN * 0.5))
        self.wait(B.T_HOLD)

        # 4. bond
        b = mol[0].copy().set_color(B.CYAN).set_stroke(width=12)
        self.play(Create(b, run_time=B.T_DRAW))

        # 5. electron on the bond, idle orbit
        e = Electron(radius=0.2).move_to(b.get_start())
        self.play(FadeIn(e, scale=0.4, run_time=0.3))
        self.play(e.ride(b, run_time=1.2))
        self.play(e.settle())

        # 6. title card with the red underline
        self.play(FadeOut(VGroup(mol, b, e, cap2), run_time=B.T_IN))
        title = title_card("Why is water wet?", "wet?")
        self.play(FadeIn(title[0], shift=UP * 0.2, run_time=B.T_IN))
        if len(title) > 1:
            self.play(Create(title[1], run_time=0.5))
        self.wait(1.2)
