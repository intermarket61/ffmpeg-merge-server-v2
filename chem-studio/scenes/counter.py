"""Number roll. Render: manim -qh scenes/counter.py Counter"""
from library import *


class Counter(Scene):
    def construct(self):
        self.camera.background_color = B.BLACK
        v = ValueTracker(0)
        num = always_redraw(lambda: Text(f"{v.get_value():.3f} × 10²³", font=B.FONT, font_size=56,
                                         color=B.CYAN).move_to(UP * 0.3))
        sub = label("molecules in 18 grams of water", B.MUTED).next_to(num, DOWN, buff=0.4)
        self.add(num, sub)
        self.play(v.animate.set_value(6.022), run_time=2.2, rate_func=rush_from)
        self.wait(1.0)
