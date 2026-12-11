"""The silent mascot: an electron. Two expressions, three actions. Never speaks.
Render the demo: manim -qh scenes/mascot.py MascotDemo"""
from library import *


class Electron(VGroup):
    """A cyan particle with a face. `mood` is "curious" or "alarmed"."""

    def __init__(self, radius=0.32, mood="curious", **kwargs):
        super().__init__(**kwargs)
        self.r = radius
        self.body = Circle(radius=radius, color=B.CYAN, fill_opacity=1, stroke_width=0)
        self.halo = Circle(radius=radius * 1.6, color=B.CYAN, fill_opacity=B.GLOW_OPACITY, stroke_width=0)
        self.spec = Circle(radius=radius * 0.22, color=WHITE, fill_opacity=0.7, stroke_width=0)
        self.spec.move_to(self.body.get_center() + np.array([-radius * 0.4, radius * 0.4, 0]))
        self.charge = Text("−", font=B.FONT, font_size=int(radius * 70), color=B.BLACK, weight=BOLD)
        self.charge.move_to(self.body.get_center() + DOWN * radius * 0.42)
        self.eyes = self._eyes(mood)
        self.add(self.halo, self.body, self.spec, self.charge, self.eyes)
        self.mood = mood

    def _eyes(self, mood):
        r = self.r
        dx, dy = r * 0.34, r * 0.12
        if mood == "alarmed":
            # wide eyes, tiny pupils, raised inner brows
            whites = VGroup(*[Circle(radius=r * 0.26, color=B.WHITE, fill_opacity=1, stroke_width=0)
                              .move_to(self.body.get_center() + np.array([s * dx, dy, 0])) for s in (-1, 1)])
            pupils = VGroup(*[Dot(radius=r * 0.07, color=B.BLACK)
                              .move_to(self.body.get_center() + np.array([s * dx, dy + r * 0.02, 0])) for s in (-1, 1)])
            brows = VGroup(*[Line(ORIGIN, RIGHT * r * 0.3, color=B.BLACK, stroke_width=3)
                             .rotate(s * 0.5).move_to(self.body.get_center() + np.array([s * dx, dy + r * 0.40, 0]))
                             for s in (-1, 1)])
            return VGroup(whites, pupils, brows)
        # curious: round eyes looking slightly up-right
        whites = VGroup(*[Circle(radius=r * 0.22, color=B.WHITE, fill_opacity=1, stroke_width=0)
                          .move_to(self.body.get_center() + np.array([s * dx, dy, 0])) for s in (-1, 1)])
        pupils = VGroup(*[Dot(radius=r * 0.1, color=B.BLACK)
                          .move_to(self.body.get_center() + np.array([s * dx + r * 0.05, dy + r * 0.05, 0])) for s in (-1, 1)])
        return VGroup(whites, pupils)

    def set_mood(self, mood):
        """Swap the face in place. Use inside scene.play(Transform(e.eyes, ...)) or just call and re-add."""
        new = self._eyes(mood)
        self.remove(self.eyes)
        self.eyes = new
        self.add(self.eyes)
        self.mood = mood
        return self

    # --- actions: each returns an animation (or a list) for scene.play ---
    def ride(self, path, run_time=1.5):
        """Travel along a path (a bond, an orbit, the zoom ladder). Linear, like the model's idle motion."""
        return MoveAlongPath(self, path, run_time=run_time, rate_func=linear)

    def flinch(self):
        """Startled hop: the activation hill, a bond breaking, heat arriving."""
        return Succession(
            self.animate(run_time=0.12).shift(UP * 0.25).scale(1.08),
            self.animate(run_time=0.18).shift(DOWN * 0.25).scale(1 / 1.08),
        )

    def settle(self):
        """Relief: a bond formed, the reaction is done. A slow sink and a soft halo pulse."""
        return Succession(
            self.animate(run_time=0.5, rate_func=smooth).shift(DOWN * 0.08),
            self.halo.animate(run_time=0.4).scale(1.25).set_opacity(0.15),
            self.halo.animate(run_time=0.4).scale(0.8).set_opacity(B.GLOW_OPACITY),
        )

    def idle(self):
        """Breathing loop for long holds. Attach with scene.add(updater) or play a few cycles."""
        return Succession(
            self.body.animate(run_time=0.9, rate_func=there_and_back).scale(1.03),
            self.body.animate(run_time=0.9, rate_func=there_and_back).scale(1.03),
        )


class MascotDemo(Scene):
    def construct(self):
        self.camera.background_color = B.BLACK
        e = Electron(mood="curious").shift(LEFT * 3)
        cap = caption("Meet the electron. It never talks. It reacts.", "It reacts", B.CYAN)
        self.play(FadeIn(e, scale=0.5, run_time=B.T_IN), FadeIn(cap))
        self.wait(0.4)

        # ride a bond
        bondline = Line(LEFT * 3, RIGHT * 3, color=B.WHITE, stroke_width=6)
        self.play(Create(bondline, run_time=0.8))
        self.play(e.ride(bondline, run_time=1.6))

        # alarmed at the hill
        e2 = Electron(mood="alarmed").move_to(e)
        hill = reaction_curve(Axes(x_range=[0, 10], y_range=[0, 6], x_length=6, y_length=2.4).shift(UP * 1.6)).set_stroke(opacity=0.6)
        cap2 = caption("Heat arrives. Alarmed.", "Alarmed", B.AMBER)
        swap_caption(self, cap, cap2, extra_in=[Transform(e, e2), Create(hill, run_time=1.0)])
        self.play(e.flinch())
        self.wait(0.3)

        # settle when the bond forms
        e3 = Electron(mood="curious").move_to(e)
        cap3 = caption("A bond forms. Settled.", "Settled", B.GREEN)
        swap_caption(self, cap2, cap3, extra_in=[Transform(e, e3), FadeOut(hill)])
        self.play(e.settle())
        self.wait(0.8)
