"""Vertical Shorts template (1080x1920). Same tokens, same library, portrait frame.
Render: manim -qh -r 1080,1920 scenes/shorts.py ShortTemplate
Safe zones: the top 12% carries the channel name on YouTube, the bottom 22% carries the title,
buttons and progress bar. Keep anything that matters inside the middle 66%."""
from library import *
from mascot import Electron

# Manim keeps the landscape frame even for a vertical pixel size, so declare the portrait frame here.
# Pixel size still comes from the CLI: -r 1080,1920 for delivery, -r 270,480 for a fast preview.
config.frame_height = 16.0
config.frame_width = 9.0


class ShortTemplate(Scene):
    HOOK = "Why is water wet?"            # 3 to 5 words, the question
    PAYOFF = "It is one angle: 104.5°"    # the answer, shown last
    KEYWORD = "104.5°"

    def construct(self):
        self.camera.background_color = B.BLACK
        fh, fw = config.frame_height, config.frame_width   # vertical: fh > fw
        safe_top = fh / 2 - fh * 0.14
        safe_bottom = -fh / 2 + fh * 0.22

        # hook at the top of the safe zone, in the serif-question voice with the red underline
        hook = title_card(self.HOOK, self.HOOK.split()[-1])
        hook.scale_to_fit_width(fw * 0.88)
        hook.move_to(np.array([0, safe_top - hook.height / 2 - 0.1, 0]))
        self.play(FadeIn(hook, shift=DOWN * 0.2, run_time=B.T_IN))

        # hero: the molecule, large, in the upper middle
        mol = water(scale=2.0).shift(UP * 1.4)
        self.play(FadeIn(mol, scale=0.3, run_time=B.T_IN))

        # mascot rides the bond
        e = Electron(radius=0.3).move_to(mol[0].get_start())
        self.play(FadeIn(e, scale=0.4, run_time=0.3))
        self.play(e.ride(mol[0], run_time=1.2))
        self.play(e.flinch())

        # payoff: big caption, two lines if needed, just above the Shorts UI zone
        pay = Text(self.PAYOFF, font=B.FONT, font_size=44, color=B.WHITE, weight=BOLD,
                   t2c={self.KEYWORD: B.AMBER}, line_spacing=1.0)
        if pay.width > fw * 0.9:
            pay.scale_to_fit_width(fw * 0.9)
        pay.move_to(np.array([0, safe_bottom + pay.height / 2 + 0.2, 0]))
        self.play(FadeIn(pay, shift=UP * 0.15, run_time=B.T_IN))
        self.play(e.settle())
        self.wait(1.2)
