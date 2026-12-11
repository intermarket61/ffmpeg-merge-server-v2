"""Reusable building blocks. Scenes compose these; they never draw raw shapes."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from manim import *
import brand as B


def glow(mobj, color, scale=1.35):
    """Soft halo behind a mobject: the model channel's 30% accent glow."""
    halo = mobj.copy().set_fill(color, opacity=B.GLOW_OPACITY).set_stroke(width=0)
    halo.scale(scale)
    return halo


def atom(symbol, pos=ORIGIN):
    """A CPK-coloured ball with a specular highlight, no outline."""
    r = B.RADIUS[symbol]
    ball = Circle(radius=r, color=B.CPK[symbol], fill_opacity=1, stroke_width=0).move_to(pos)
    spec = Circle(radius=r * 0.28, color=WHITE, fill_opacity=0.55, stroke_width=0)
    spec.move_to(pos + np.array([-r * 0.35, r * 0.35, 0]))
    return VGroup(ball, spec)


def bond(a, b, width=6):
    return Line(a.get_center(), b.get_center(), color=B.WHITE, stroke_width=width)


def water(center=ORIGIN, scale=1.0):
    """H2O at the real 104.5 degree angle. Correct geometry is a credibility signal."""
    o = atom("O", center)
    ang = np.deg2rad(104.5 / 2)
    d = 1.0 * scale
    h1 = atom("H", center + d * np.array([-np.sin(ang), -np.cos(ang), 0]))
    h2 = atom("H", center + d * np.array([np.sin(ang), -np.cos(ang), 0]))
    return VGroup(bond(o[0], h1[0]), bond(o[0], h2[0]), h1, h2, o).scale(scale, about_point=center)


def caption(text, highlight=None, color=B.AMBER):
    """A spoken caption. `highlight` is the phrase the narrator is on; it takes the accent."""
    t2c = {highlight: color} if highlight else {}
    t = Text(text, font=B.FONT, font_size=B.SIZE_CAPTION, color=B.WHITE, line_spacing=1.1, t2c=t2c)
    if t.width > 10:
        t.scale_to_fit_width(10)
    return t.to_edge(DOWN, buff=0.7)


def swap_caption(scene, old, new, extra_out=(), extra_in=(), run_time=None):
    """Captions never crossfade over each other: out first, then in. Pass other animations alongside."""
    rt = run_time or B.T_IN
    scene.play(FadeOut(old, run_time=rt * 0.5), *extra_out)
    scene.play(FadeIn(new, run_time=rt * 0.5), *extra_in)


def label(text, color=B.MUTED):
    return Text(text, font=B.FONT, font_size=B.SIZE_LABEL, color=color)


def title_card(text, underline_word=None):
    """Chapter card in the serif-question thumbnail voice: white, red underline on the key noun."""
    t = Text(text, font=B.FONT, font_size=B.SIZE_TITLE, weight=BOLD, color=B.WHITE)
    g = VGroup(t)
    if underline_word and underline_word in text:
        start = text.replace(" ", "").index(underline_word.replace(" ", ""))
        end = start + len(underline_word.replace(" ", ""))
        sub = t[start:end]
        ul = Line(sub.get_corner(DL), sub.get_corner(DR), color=B.RED, stroke_width=7).shift(DOWN * 0.12)
        g.add(ul)
    return g


def energy_axes():
    """The energy ledger: a reaction-progress axis that lives in the frame and builds up."""
    ax = Axes(x_range=[0, 10, 10], y_range=[0, 6, 6], x_length=7, y_length=3.8,
              axis_config={"color": B.MUTED, "stroke_width": 1.5, "include_ticks": False,
                           "include_tip": True, "tip_width": 0.15, "tip_height": 0.15})
    xl = label("reaction progress").next_to(ax.x_axis, DOWN, buff=0.2)
    yl = label("energy").rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.2)
    return ax, VGroup(xl, yl)


def reaction_curve(ax, start=2.0, peak=5.2, end=1.0, color=B.AMBER):
    def f(x):
        # smooth hump: start level, rise to the transition state, fall to products
        return start + (peak - start) * np.exp(-((x - 4.2) ** 2) / 2.2) * (1 if x < 4.2 else 1) \
            - (start - end) * (0.5 * (1 + np.tanh((x - 6.5) * 1.6)))
    return ax.plot(f, x_range=[0.4, 9.6], color=color, stroke_width=3)
