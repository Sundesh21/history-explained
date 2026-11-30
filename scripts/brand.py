"""Channel artwork: profile picture (800x800) and YouTube banner (2560x1440).

    manim render -s -r 800,800  scripts/brand.py Avatar
    manim render -s -r 2560,1440 scripts/brand.py Banner
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pipeline.style import *  # noqa: E402,F401,F403

CH = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "channel.json")))


def logo_mark(size=3.0):
    """Amber file folder with a rewind arrow: 'the files on where things came from'."""
    w, h = size, size * 0.74
    body = RoundedRectangle(corner_radius=0.12 * size, width=w, height=h, stroke_width=0,
                            fill_color=ACCENT, fill_opacity=1)
    tab = RoundedRectangle(corner_radius=0.08 * size, width=w * 0.42, height=h * 0.3, stroke_width=0,
                           fill_color=ACCENT, fill_opacity=1)
    tab.move_to(body.get_corner(UL) + RIGHT * w * 0.21 + UP * h * 0.06)
    back = VGroup(tab, body)
    front = RoundedRectangle(corner_radius=0.1 * size, width=w, height=h * 0.8, stroke_width=0,
                             fill_color="#FFC85A", fill_opacity=1).move_to(body).shift(DOWN * h * 0.1)
    c = front.get_center()
    r = h * 0.25            # ring centre-line radius
    t = h * 0.075           # ring / hand thickness
    a0, sweep = PI * 0.45, TAU * 0.74
    ring = AnnularSector(inner_radius=r - t / 2, outer_radius=r + t / 2, start_angle=a0, angle=sweep,
                         stroke_width=0, fill_color=BG, fill_opacity=1, arc_center=c)
    ae = a0 + sweep
    end = c + r * np.array([np.cos(ae), np.sin(ae), 0])
    tangent = np.array([-np.sin(ae), np.cos(ae), 0])   # counter-clockwise = rewind
    radial = np.array([np.cos(ae), np.sin(ae), 0])
    head = Polygon(end + tangent * t * 2.0, end + radial * t * 1.35, end - radial * t * 1.35,
                   stroke_width=0, fill_color=BG, fill_opacity=1)
    arc = VGroup(ring, head)
    hand1 = RoundedRectangle(corner_radius=t / 2, width=t, height=r * 0.72, stroke_width=0,
                             fill_color=BG, fill_opacity=1).move_to(c + UP * (r * 0.36 - t / 2))
    hand2 = RoundedRectangle(corner_radius=t / 2, width=r * 0.56, height=t, stroke_width=0,
                             fill_color=BG, fill_opacity=1).move_to(c + RIGHT * (r * 0.28 - t / 2))
    hub = Dot(c, radius=t * 0.62, color=BG)
    return VGroup(back, front, arc, hand1, hand2, hub)


def faint_network(width, height, seed=11):
    nodes, edges = mesh(5, 11, width=width, height=height, color=BLUE_C, r=0.05, seed=seed)
    for e in edges.values():
        e.set_stroke(BLUE_C, 1.5, 0.12)
    for n in nodes.values():
        n.set_opacity(0.18)
    return VGroup(*edges.values(), *nodes.values())


class Avatar(Scene):
    def construct(self):
        self.camera.background_color = BG
        mark = logo_mark(5.4)
        side = config.frame_width * min(config.pixel_width, config.pixel_height) / config.pixel_width
        mark.scale_to_fit_width(side * 0.6).move_to(ORIGIN).shift(DOWN * side * 0.01)
        self.add(mark)


class Banner(Scene):
    def construct(self):
        self.camera.background_color = BG
        fw, fh = config.frame_width, config.frame_height
        self.add(faint_network(fw * 0.98, fh * 0.9))
        # timeline across the safe area
        line = Line(LEFT * fw * 0.5, RIGHT * fw * 0.5, color=ACCENT, stroke_width=3).set_opacity(0.35)
        line.shift(DOWN * 1.45)
        years = VGroup()
        for x, yr in zip(np.linspace(-5.4, 5.4, 7), ["1837", "1876", "1903", "1947", "1969", "1991", "2007"]):
            d = Dot([x, -1.45, 0], radius=0.07, color=ACCENT)
            t = label(yr, 20, MUTED).next_to(d, DOWN, buff=0.12)
            years.add(d, t)
        self.add(line, years)

        mark = logo_mark(1.9)
        name = Text(CH["name"].upper(), font=TITLE_FONT, font_size=118, color=INK)
        tag = label("The hidden history behind the tech you use every day", 30, MUTED)
        sched = label("New episodes  ·  Mon  ·  Wed  ·  Fri", 26, ACCENT, BOLD)
        text = VGroup(name, tag, sched).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        group = VGroup(mark, text).arrange(RIGHT, buff=0.55).move_to(UP * 0.15)
        # keep inside YouTube's safe area (1546x423 px of 2560x1440)
        safe_w = fw * 1546 / 2560 * 0.94
        if group.width > safe_w:
            group.scale_to_fit_width(safe_w)
        self.add(group)
