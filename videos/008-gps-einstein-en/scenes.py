from pipeline.style import *  # noqa: F401,F403

EARTH_C = "#1F5F8B"
LAND_C = "#2E8B57"
PANEL_C = "#2B5FA8"
GOLD = "#C9A227"


# ---------- local building blocks ----------
def pill(text, color=ACCENT, size=28, fg=BG):
    t = label(text, size, fg, BOLD)
    box = RoundedRectangle(corner_radius=0.18, width=t.width + 0.5, height=t.height + 0.3,
                           stroke_width=0, fill_color=color, fill_opacity=1)
    return VGroup(box, t.move_to(box))


def card(lines, w=5.4, color=ACCENT):
    txt = VGroup(*[label(s, sz, c, wt) for s, sz, c, wt in lines]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    box = RoundedRectangle(corner_radius=0.15, width=max(w, txt.width + 0.6), height=txt.height + 0.6,
                           stroke_color=color, stroke_width=3, fill_color=PANEL, fill_opacity=1)
    txt.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.3)
    return VGroup(box, txt)


def stamp(text, color=RED_C, size=100, angle=0.12):
    t = title(text, size, color)
    box = SurroundingRectangle(t, color=color, buff=0.15, stroke_width=8)
    return VGroup(t, box).rotate(angle)


def year_title(text, size=80, color=INK):
    return title(text, size, color).to_edge(UP, buff=0.35)


def cross(m, color=RED_C, w=8, s=1.0):
    return VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(color, w).scale(0.35 * s).move_to(m)


def tick(color=GREEN_C, s=1.0):
    return VMobject(color=color, stroke_width=9).set_points_as_corners(
        [LEFT * 0.35 + UP * 0.02, DOWN * 0.3 + LEFT * 0.05, RIGHT * 0.45 + UP * 0.45]).scale(s)


def fit(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def satellite(s=1.0, body=GOLD):
    b = RoundedRectangle(corner_radius=0.06, width=0.7, height=0.7, stroke_color=INK, stroke_width=2,
                         fill_color=body, fill_opacity=1)
    pl = Rectangle(width=1.2, height=0.42, stroke_color=INK, stroke_width=2, fill_color=PANEL_C, fill_opacity=1)
    grid_l = VGroup(*[Line(UP * 0.21, DOWN * 0.21, stroke_width=1, color=INK).shift(RIGHT * (i * 0.3 - 0.45))
                      for i in range(4)])
    left = VGroup(pl, grid_l).next_to(b, LEFT, buff=0.12)
    right = left.copy().next_to(b, RIGHT, buff=0.12)
    arms = VGroup(Line(left.get_right(), b.get_left()), Line(b.get_right(), right.get_left())).set_stroke(INK, 3)
    dish = Arc(radius=0.22, start_angle=PI * 1.15, angle=PI * 0.7, color=INK, stroke_width=3).next_to(b, DOWN, buff=0.02)
    g = VGroup(arms, left, right, b, dish).scale(s)
    g.body = b
    return g


def sputnik(s=1.0):
    ball = Circle(radius=0.45, stroke_color=INK, stroke_width=2, fill_color="#B8BCC6", fill_opacity=1)
    shine = Circle(radius=0.12, stroke_width=0, fill_color=WHITE, fill_opacity=0.6).move_to(ball).shift(UL * 0.18)
    ants = VGroup(*[Line(ORIGIN, rotate_vector(LEFT * 1.6, a)).shift(rotate_vector(LEFT * 0.4, a))
                    for a in [-0.35, -0.12, 0.12, 0.35]]).set_stroke(INK, 2)
    return VGroup(ants, ball, shine).scale(s)


def earth(r=1.5):
    e = Circle(radius=r, stroke_color=BLUE_C, stroke_width=3, fill_color=EARTH_C, fill_opacity=1)
    land = VGroup(
        Ellipse(width=r * 0.8, height=r * 0.55, stroke_width=0, fill_color=LAND_C, fill_opacity=1).move_to(e).shift(LEFT * r * 0.3 + UP * r * 0.35),
        Ellipse(width=r * 0.55, height=r * 0.9, stroke_width=0, fill_color=LAND_C, fill_opacity=1).move_to(e).shift(RIGHT * r * 0.35 + DOWN * r * 0.2),
        Ellipse(width=r * 0.4, height=r * 0.3, stroke_width=0, fill_color=LAND_C, fill_opacity=1).move_to(e).shift(LEFT * r * 0.45 + DOWN * r * 0.5),
    )
    g = VGroup(e, land)
    g.disc = e
    return g


def phone(s=1.0, dot=True):
    body = RoundedRectangle(corner_radius=0.18, width=1.2, height=2.2, stroke_color=INK, stroke_width=3,
                            fill_color=PANEL, fill_opacity=1)
    screen = RoundedRectangle(corner_radius=0.08, width=1.0, height=1.8, stroke_width=0, fill_color="#1E3350",
                              fill_opacity=1).move_to(body)
    roads = VGroup(Line(LEFT * 0.5 + UP * 0.3, RIGHT * 0.5 + UP * 0.1), Line(LEFT * 0.2 + UP * 0.9, RIGHT * 0.1 + DOWN * 0.9),
                   Line(LEFT * 0.5 + DOWN * 0.5, RIGHT * 0.5 + DOWN * 0.3)).set_stroke(MUTED, 3).move_to(screen)
    g = VGroup(body, screen, roads)
    g.screen = screen
    if dot:
        d = VGroup(Circle(radius=0.22, stroke_width=0, fill_color=BLUE_C, fill_opacity=0.3),
                   Circle(radius=0.11, stroke_color=WHITE, stroke_width=2, fill_color=BLUE_C, fill_opacity=1)).move_to(screen)
        g.add(d)
        g.dot = d
    return g.scale(s)


def atom_clock(s=1.0, color=ACCENT):
    box = RoundedRectangle(corner_radius=0.12, width=1.8, height=1.3, stroke_color=color, stroke_width=4,
                           fill_color=PANEL, fill_opacity=1)
    cs = title("Cs", 54, color).move_to(box).shift(UP * 0.12)
    orb = VGroup(Ellipse(width=1.3, height=0.4, stroke_color=color, stroke_width=2),
                 Ellipse(width=1.3, height=0.4, stroke_color=color, stroke_width=2).rotate(PI / 3),
                 Ellipse(width=1.3, height=0.4, stroke_color=color, stroke_width=2).rotate(-PI / 3)).move_to(box).set_opacity(0.4)
    g = VGroup(box, orb, cs).scale(s)
    return g


def toggle(on=False, s=1.0):
    track = RoundedRectangle(corner_radius=0.35, width=1.6, height=0.7, stroke_color=INK, stroke_width=3,
                             fill_color=GREEN_C if on else "#3A4458", fill_opacity=1)
    knob = Circle(radius=0.27, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(track)
    knob.shift(RIGHT * 0.45 if on else LEFT * 0.45)
    g = VGroup(track, knob).scale(s)
    g.track, g.knob = track, knob
    return g


def clock_face(s=1.0, color=INK):
    c = Circle(radius=0.8, stroke_color=color, stroke_width=5, fill_color=PANEL, fill_opacity=1)
    ticks = VGroup(*[Line(UP * 0.62, UP * 0.75, stroke_width=4, color=color).rotate(i * PI / 6, about_point=ORIGIN)
                     for i in range(12)])
    hand = Line(ORIGIN, UP * 0.6, stroke_width=6, color=ACCENT)
    pin = Dot(ORIGIN, radius=0.07, color=color)
    g = VGroup(c, ticks, hand, pin).scale(s)
    g.hand = hand
    return g


def waves(center, n=3, r0=0.4, step=0.35, color=ACCENT, angle=None, start=None):
    if angle is None:
        return VGroup(*[Circle(radius=r0 + i * step, color=color, stroke_width=4).move_to(center) for i in range(n)])
    return VGroup(*[Arc(radius=r0 + i * step, start_angle=start, angle=angle, color=color, stroke_width=4,
                        arc_center=center) for i in range(n)])


def submarine(s=1.0):
    hull = RoundedRectangle(corner_radius=0.3, width=3.0, height=0.6, stroke_width=0, fill_color="#5A6478", fill_opacity=1)
    tower = RoundedRectangle(corner_radius=0.08, width=0.6, height=0.45, stroke_width=0, fill_color="#5A6478",
                             fill_opacity=1).next_to(hull, UP, buff=-0.05).shift(LEFT * 0.3)
    mast = Line(tower.get_top(), tower.get_top() + UP * 0.35, color=INK, stroke_width=3)
    return VGroup(hull, tower, mast).scale(s)


def jet(s=1.0, color=INK):
    body = Polygon([1.2, 0, 0], [-1.0, 0.12, 0], [-1.0, -0.12, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    wing = Polygon([0.2, 0, 0], [-0.4, 0.9, 0], [-0.6, 0.9, 0], [-0.3, 0, 0], [-0.6, -0.9, 0], [-0.4, -0.9, 0],
                   stroke_width=0, fill_color=color, fill_opacity=1)
    tail = Polygon([-0.8, 0, 0], [-1.1, 0.4, 0], [-1.2, 0.4, 0], [-1.05, 0, 0], [-1.2, -0.4, 0], [-1.1, -0.4, 0],
                   stroke_width=0, fill_color=color, fill_opacity=1)
    return VGroup(body, wing, tail).scale(s)


def person(color=INK, h=1.4):
    head = Circle(radius=h * 0.16, stroke_width=0, fill_color=color, fill_opacity=1)
    body = RoundedRectangle(corner_radius=h * 0.15, width=h * 0.5, height=h * 0.55, stroke_width=0,
                            fill_color=color, fill_opacity=1)
    head.next_to(body, UP, buff=0.06)
    return VGroup(head, body)


def big_num(text, unit, color=ACCENT, size=110):
    n = title(text, size, color)
    u = label(unit, 30, INK, BOLD).next_to(n, DOWN, buff=0.1)
    return VGroup(n, u)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        date = year_title("JUNE 23, 1977", 84)
        self.play(AddTextLetterByLetter(date), run_time=1.0)
        stars = VGroup(*[Dot([x, y, 0], radius=0.025, color=MUTED) for x, y in
                         [(-4, 1.8), (-2.7, 0.4), (-3.6, -1.2), (3.9, 1.5), (2.8, -0.4), (4.2, -1.6), (-1.0, 1.6), (1.4, 2.0)]])
        self.add(stars)
        self.cue("satellite")
        sat = satellite(1.3).move_to(DOWN * 3.5)
        self.play(sat.animate.move_to(UP * 0.4), run_time=1.6, rate_func=smooth)
        nm = pill("NTS-2", ACCENT, 32).next_to(sat, DOWN, buff=0.35)
        self.play(FadeIn(nm, shift=UP * 0.2))
        self.cue("cesium")
        self.play(FadeOut(nm), sat.animate.scale(0.7).move_to(LEFT * 2.6 + UP * 0.3))
        ac = atom_clock(1.1).move_to(RIGHT * 1.6 + UP * 0.5)
        cap = label("first cesium clock in space", 28, ACCENT, BOLD).next_to(ac, DOWN, buff=0.25)
        self.play(FadeIn(ac, scale=0.6), FadeIn(cap))
        self.cue("switch")
        sw = toggle(False, 1.0).move_to(RIGHT * 1.6 + DOWN * 1.6)
        self.play(FadeOut(cap), FadeIn(sw, shift=UP * 0.2))
        self.play(Indicate(sw, color=ACCENT, scale_factor=1.15))
        self.cue("Einstein")
        q = title("EINSTEIN?", 72, RED_C).move_to(LEFT * 2.6 + DOWN * 1.6)
        self.play(FadeIn(q, scale=1.3))
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        ph = phone(1.5).move_to(UP * 0.4)
        self.play(FadeIn(ph, shift=UP * 0.3))
        self.cue("Without")
        trail = VGroup()
        start = ph.dot.get_center()
        for i, d in enumerate([RIGHT * 0.15 + UP * 0.25, RIGHT * 0.2 + UP * 0.2, RIGHT * 0.25 + UP * 0.1]):
            g = ph.dot.copy().set_opacity(0.3)
            trail.add(g)
            self.add(g)
            self.play(ph.dot.animate.shift(d), run_time=0.5)
        self.cue("ten kilometres")
        km = title("+10 KM", 90, RED_C).move_to(RIGHT * 3.0 + UP * 0.6)
        per = label("every day", 32, INK, BOLD).next_to(km, DOWN, buff=0.1)
        self.play(FadeIn(km, scale=1.3), FadeIn(per))
        self.cue("go back")
        self.play(FadeOut(VGroup(ph, trail, km, per)))
        arrow = Arrow(RIGHT * 3.2, LEFT * 3.2, color=ACCENT, stroke_width=8).move_to(DOWN * 0.1)
        y1 = title("1977", 80, MUTED).next_to(arrow, UP, buff=0.3).align_to(arrow, RIGHT)
        y0 = title("1957", 80, ACCENT).next_to(arrow, UP, buff=0.3).align_to(arrow, LEFT)
        self.play(FadeIn(y1), GrowArrow(arrow))
        self.play(FadeIn(y0, shift=LEFT * 0.3))
        self.cue("beeping")
        sp = sputnik(0.6).next_to(arrow, DOWN, buff=0.5)
        self.play(FadeIn(sp, scale=0.5))
        self.play(Wiggle(sp))
        self.finish()


class Sputnik(TimedScene):
    def construct(self):
        yt = year_title("OCTOBER 1957", 72)
        self.play(FadeIn(yt))
        sp = sputnik(0.7).move_to(LEFT * 3.5 + UP * 1.6)
        self.cue("Sputnik")
        self.play(FadeIn(sp, scale=0.4))
        self.cue("Maryland")
        ppl = VGroup(person(INK, 1.0), person(INK, 1.0)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.5)
        dish = Line(ppl.get_right() + RIGHT * 0.3, ppl.get_right() + RIGHT * 0.3 + UP * 1.0, color=MUTED, stroke_width=4)
        self.play(FadeIn(ppl, shift=UP * 0.2), Create(dish))
        self.cue("Guier")
        n1 = label("William Guier", 26, ACCENT, BOLD).next_to(ppl, LEFT, buff=0.4)
        n2 = label("George Weiffenbach", 26, ACCENT, BOLD).next_to(dish, RIGHT, buff=0.3)
        self.play(FadeIn(n1), FadeIn(n2))
        self.cue("beeps")
        self.play(FadeOut(VGroup(n1, n2)), sp.animate.move_to(LEFT * 1.6 + UP * 1.8))
        self.cue("closer")
        tone = VGroup(*[Line(DOWN * 0.15, UP * 0.15, stroke_width=6, color=GREEN_C) for _ in range(1)])
        hi = label("pitch ↑", 34, GREEN_C, BOLD).move_to(LEFT * 3.4 + UP * 0.3)
        self.play(sp.animate.move_to(UP * 2.0), FadeIn(hi), run_time=1.2)
        self.cue("away")
        lo = label("pitch ↓", 34, RED_C, BOLD).move_to(RIGHT * 3.4 + UP * 0.3)
        self.play(sp.animate.move_to(RIGHT * 3.0 + UP * 1.6), FadeIn(lo), run_time=1.4)
        self.cue("siren")
        self.play(Wiggle(VGroup(hi, lo)))
        self.cue("changing pitch")
        self.play(FadeOut(VGroup(hi, lo, ppl, dish)))
        orbit = Ellipse(width=7.6, height=3.2, color=ACCENT, stroke_width=4).move_to(UP * 0.4)
        e = earth(0.8).move_to(orbit)
        self.play(FadeIn(e), Create(orbit), sp.animate.scale(0.6).move_to(orbit.point_from_proportion(0.1)), run_time=1.2)
        self.cue("orbit")
        self.play(MoveAlongPath(sp, orbit), run_time=2.2, rate_func=linear)
        self.finish()


class DopplerDetail(TimedScene):
    def construct(self):
        t = title("THE DOPPLER EFFECT", 64, ACCENT).to_edge(UP, buff=0.4)
        self.play(FadeIn(t))
        self.cue("receiver")
        mhz = pill("20 MHz", BLUE_C, 34, INK).move_to(LEFT * 3.0 + UP * 2.2)
        self.play(FadeIn(mhz, scale=1.2))
        self.cue("hear")
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 1800, 500], x_length=7.5, y_length=3.0,
                  axis_config={"color": MUTED, "stroke_width": 3, "include_ticks": False}).move_to(DOWN * 0.6)
        yl = label("tone (Hz)", 24, MUTED).next_to(ax.y_axis, UP, buff=0.1)
        xl = label("time", 24, MUTED).next_to(ax.x_axis, RIGHT, buff=0.1).shift(LEFT * 0.6 + DOWN * 0.3)
        self.play(Create(ax), FadeIn(yl), FadeIn(xl))
        self.cue("fifteen hundred")
        curve = ax.plot(lambda x: 1000 + 500 * np.tanh(-(x - 5) * 1.0), x_range=[0.2, 9.8], color=GREEN_C, stroke_width=6)
        a = label("~1500", 26, GREEN_C, BOLD).next_to(ax.c2p(1.0, 1500), UP, buff=0.15)
        self.play(FadeIn(a))
        self.play(Create(curve), run_time=2.0)
        self.cue("five hundred")
        b = label("~500", 26, RED_C, BOLD).next_to(ax.c2p(9.5, 500), UP, buff=0.1)
        self.play(FadeIn(b))
        self.cue("how close")
        steep = ax.plot(lambda x: 1000 + 500 * np.tanh(-(x - 5) * 3.0), x_range=[0.2, 9.8], color=ACCENT, stroke_width=6)
        c1 = label("closer pass = steeper slide", 28, ACCENT, BOLD).move_to(RIGHT * 1.6 + UP * 2.2)
        self.play(TransformFromCopy(curve, steep), FadeIn(c1), run_time=1.2)
        self.cue("when")
        mid = DashedLine(ax.c2p(5, 0), ax.c2p(5, 1700), color=INK)
        self.play(Create(mid))
        self.finish()


class McClure(TimedScene):
    def construct(self):
        yt = year_title("MARCH 1958", 72)
        self.play(FadeIn(yt))
        self.cue("McClure")
        p = person(ACCENT, 1.6).move_to(LEFT * 3.2 + DOWN * 0.3)
        nm = label("Frank McClure", 28, ACCENT, BOLD).next_to(p, DOWN, buff=0.2)
        self.play(FadeIn(p, shift=UP * 0.2), FadeIn(nm))
        self.cue("turned")
        a1 = VGroup(label("pitch", 30, INK, BOLD), Arrow(LEFT, RIGHT, color=INK), label("orbit", 30, INK, BOLD)).arrange(RIGHT, buff=0.2)
        a1.move_to(RIGHT * 1.6 + UP * 1.2)
        self.play(FadeIn(a1))
        a2 = VGroup(label("orbit + pitch", 30, ACCENT, BOLD), Arrow(LEFT, RIGHT, color=ACCENT), label("YOU", 34, ACCENT, BOLD)).arrange(RIGHT, buff=0.2)
        a2.next_to(a1, DOWN, buff=0.5)
        self.play(TransformFromCopy(a1, a2), run_time=1.0)
        self.cue("where you are")
        self.play(Indicate(a2[2], color=GREEN_C, scale_factor=1.4))
        self.cue("Transit")
        self.play(FadeOut(VGroup(a1, a2, p, nm)))
        tt = title("TRANSIT", 96, ACCENT).move_to(UP * 1.2)
        sb = label("the first satellite navigation system", 30, INK).next_to(tt, DOWN, buff=0.15)
        self.play(FadeIn(tt, scale=1.2), FadeIn(sb))
        self.cue("submarines")
        sub = submarine(1.0).move_to(DOWN * 1.5)
        water = Line(LEFT * 4.5, RIGHT * 4.5, color=BLUE_C, stroke_width=3).move_to(DOWN * 1.05)
        self.play(Create(water), FadeIn(sub, shift=RIGHT * 0.6))
        navy = label("US Navy", 26, MUTED, BOLD).next_to(sub, RIGHT, buff=0.3)
        self.play(FadeIn(navy), sub.animate.shift(RIGHT * 0.3))
        self.finish()


class TransitDetail(TimedScene):
    def construct(self):
        rows = [("1960", "first satellite", ACCENT), ("1968", "full constellation", BLUE_C),
                ("1996", "retired after 28 years", MUTED)]
        line = Line(LEFT * 4.2, RIGHT * 4.2, color=MUTED, stroke_width=4).move_to(UP * 0.6)
        self.play(Create(line))
        marks = VGroup()
        for i, (y, txt, c) in enumerate(rows):
            x = -3.4 + i * 3.4
            d = Dot([x, 0.6, 0], radius=0.14, color=c)
            yt = title(y, 56, c).next_to(d, UP, buff=0.2)
            tx = label(txt, 24, INK).next_to(d, DOWN, buff=0.25)
            marks.add(VGroup(d, yt, tx))
        self.cue("1960")
        self.play(FadeIn(marks[0], shift=UP * 0.2))
        self.cue("1968")
        self.play(FadeIn(marks[1], shift=UP * 0.2))
        self.cue("1996")
        self.play(FadeIn(marks[2], shift=UP * 0.2))
        self.cue("Surveyors")
        c = card([("Surveyors", 30, INK, BOLD), ("accurate to tens of metres", 28, GREEN_C, NORMAL)], 5.0, GREEN_C).move_to(DOWN * 1.7)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.finish()


class Problem(TimedScene):
    def construct(self):
        t = title("TRANSIT'S LIMITS", 64, RED_C).to_edge(UP, buff=0.4)
        self.play(FadeIn(t))
        self.cue("wait")
        sea = Line(LEFT * 4.5, RIGHT * 4.5, color=BLUE_C, stroke_width=3).move_to(DOWN * 0.8)
        sub = submarine(0.7).move_to(LEFT * 2.5 + DOWN * 1.1)
        sat = satellite(0.5).move_to(LEFT * 4.8 + UP * 1.6)
        self.play(Create(sea), FadeIn(sub))
        self.play(sat.animate.move_to(LEFT * 0.4 + UP * 1.9), run_time=1.6)
        self.cue("fifteen minutes")
        cf = clock_face(0.7).move_to(RIGHT * 2.8 + UP * 1.0)
        m15 = label("~15 min", 30, ACCENT, BOLD).next_to(cf, DOWN, buff=0.15)
        self.play(FadeIn(cf), FadeIn(m15))
        self.play(Rotate(cf.hand, -PI / 2, about_point=cf[0].get_center()), run_time=1.2)
        self.cue("Fine")
        ok = tick(GREEN_C, 0.8).next_to(sub, UP, buff=0.3)
        self.play(Create(ok))
        self.cue("jet")
        j = jet(0.7).move_to(LEFT * 4.5 + DOWN * 2.0)
        self.play(j.animate.move_to(RIGHT * 4.0 + DOWN * 2.0), run_time=1.0)
        x = cross(j.get_center(), RED_C, 8, 1.2)
        self.play(Create(x))
        self.cue("anywhere")
        self.play(FadeOut(VGroup(sea, sub, sat, cf, m15, ok, j, x)))
        w = VGroup(title("ANYWHERE.", 80, INK), title("ANY MOMENT.", 80, ACCENT)).arrange(DOWN, buff=0.2).move_to(DOWN * 0.2)
        self.play(FadeIn(w[0], shift=UP * 0.2))
        self.play(FadeIn(w[1], shift=UP * 0.2))
        self.finish()


class Idea(TimedScene):
    def construct(self):
        tr = label("Transit", 36, MUTED, BOLD).move_to(UP * 2.4)
        slow = pill("too slow", RED_C, 28, INK).next_to(tr, RIGHT, buff=0.3)
        self.play(FadeIn(tr), FadeIn(slow))
        self.cue("1973")
        yr = title("1973", 70, ACCENT).move_to(LEFT * 3.0 + UP * 1.2)
        self.play(FadeIn(yr, shift=RIGHT * 0.2))
        self.cue("GPS")
        g = title("GPS", 130, INK).move_to(RIGHT * 1.0 + UP * 1.0)
        self.play(FadeIn(g, scale=1.3))
        self.cue("clocks")
        self.play(FadeOut(VGroup(tr, slow, yr, g)))
        e = earth(1.0).move_to(DOWN * 1.4)
        sats = VGroup(*[satellite(0.38).move_to(p) for p in [LEFT * 3.4 + UP * 1.4, UP * 2.2, RIGHT * 3.4 + UP * 1.4]])
        clocks = VGroup(*[clock_face(0.32).next_to(s, DOWN, buff=0.05) for s in sats])
        self.play(FadeIn(e), LaggedStart(*[FadeIn(s, scale=0.5) for s in sats], lag_ratio=0.2))
        self.play(LaggedStart(*[FadeIn(c) for c in clocks], lag_ratio=0.2))
        self.play(*[Rotate(c.hand, -PI, about_point=c[0].get_center()) for c in clocks], run_time=1.0)
        self.cue("broadcasts")
        ws = VGroup(*[waves(s.get_center(), 3, 0.5, 0.3, ACCENT, PI * 0.5, -PI * 0.75) for s in sats])
        self.play(LaggedStart(*[Create(w) for w in ws], lag_ratio=0.15))
        self.cue("where it is")
        c1 = pill("I am HERE", ACCENT, 26).move_to(LEFT * 3.0 + DOWN * 0.3)
        self.play(FadeIn(c1, scale=1.2))
        self.cue("exactly")
        c2 = pill("time: 12:00:00.000000", BLUE_C, 26, INK).move_to(RIGHT * 2.6 + DOWN * 0.3)
        self.play(FadeIn(c2, scale=1.2))
        self.finish()


class LonelyHalls(TimedScene):
    def construct(self):
        yt = year_title("LABOR DAY, 1973", 70)
        self.play(FadeIn(yt))
        pent = RegularPolygon(5, stroke_color=MUTED, stroke_width=5, fill_color=PANEL, fill_opacity=1).scale(1.3).move_to(LEFT * 2.6 + DOWN * 0.3)
        inner = RegularPolygon(5, stroke_color=MUTED, stroke_width=3).scale(0.55).move_to(pent)
        self.play(DrawBorderThenFill(pent), Create(inner))
        self.cue("Parkinson")
        p = person(ACCENT, 1.4).move_to(RIGHT * 2.6 + UP * 0.6)
        nm = label("Col. Bradford Parkinson", 26, ACCENT, BOLD).next_to(p, DOWN, buff=0.2)
        self.play(FadeIn(p), FadeIn(nm))
        self.cue("Pentagon")
        pl = label("the Pentagon", 26, MUTED).next_to(pent, DOWN, buff=0.15)
        self.play(FadeIn(pl), Indicate(pent, color=ACCENT))
        team = VGroup(*[Dot(radius=0.07, color=INK) for _ in range(6)]).arrange(RIGHT, buff=0.12).move_to(pent)
        self.play(FadeIn(team))
        self.cue("combined")
        self.play(FadeOut(VGroup(p, nm)))
        a = card([("Air Force", 24, MUTED, NORMAL), ("Project 621B", 30, INK, BOLD)], 3.6, BLUE_C).move_to(RIGHT * 2.4 + UP * 1.3)
        b = card([("Navy · Roger Easton", 24, MUTED, NORMAL), ("Timation", 30, INK, BOLD)], 3.6, BLUE_C).move_to(RIGHT * 2.4 + DOWN * 0.3)
        self.cue("six")
        self.play(FadeIn(a, shift=LEFT * 0.3))
        self.cue("Timation")
        self.play(FadeIn(b, shift=LEFT * 0.3))
        self.cue("December")
        ok = pill("APPROVED · DEC 1973", GREEN_C, 28).move_to(RIGHT * 2.4 + DOWN * 1.8)
        self.play(FadeIn(ok, scale=1.3))
        self.finish()


class Credit(TimedScene):
    def construct(self):
        q = title("WHO INVENTED GPS?", 70, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(q))
        ppl = VGroup(*[person(c, 1.3) for c in [ACCENT, BLUE_C, PURPLE_C]]).arrange(RIGHT, buff=2.3).move_to(UP * 0.4)
        names = ["Parkinson", "Easton", "Getting"]
        subs = ["led the program", "Timation", "early advocate"]
        tags = VGroup(*[VGroup(label(n, 30, INK, BOLD), label(s, 24, MUTED)).arrange(DOWN, buff=0.08).next_to(p, DOWN, buff=0.2)
                        for p, n, s in zip(ppl, names, subs)])
        self.cue("Parkinson")
        self.play(FadeIn(ppl[0], shift=UP * 0.2), FadeIn(tags[0]))
        self.cue("Easton's")
        self.play(FadeIn(ppl[1], shift=UP * 0.2), FadeIn(tags[1]))
        self.cue("Getting")
        self.play(FadeIn(ppl[2], shift=UP * 0.2), FadeIn(tags[2]))
        self.cue("many parents")
        m = title("MANY PARENTS", 64, ACCENT).move_to(DOWN * 2.0)
        self.play(FadeIn(m, scale=1.2))
        self.finish()


class Orbit(TimedScene):
    def construct(self):
        e = earth(1.1).move_to(DOWN * 0.2)
        self.play(FadeIn(e))
        self.cue("twenty thousand")
        orb = Circle(radius=2.6, color=MUTED, stroke_width=2).move_to(e)
        s = satellite(0.3).move_to(orb.point_at_angle(PI / 2))
        h = DashedLine(e.get_top(), s.get_bottom(), color=ACCENT)
        hl = label("~20,000 km", 28, ACCENT, BOLD).next_to(h, RIGHT, buff=0.15)
        self.play(Create(orb), FadeIn(s), Create(h), FadeIn(hl))
        self.cue("twice")
        self.play(FadeOut(VGroup(h, hl)))
        self.play(Rotate(s, 2 * PI, about_point=e.get_center()), run_time=1.6)
        tw = label("2 orbits a day", 28, INK, BOLD).move_to(LEFT * 3.6 + UP * 2.6)
        self.play(FadeIn(tw))
        self.cue("twenty-four")
        sats = VGroup(*[satellite(0.18).move_to(e.get_center() + 2.6 * np.array([np.cos(a), np.sin(a), 0]))
                        for a in np.linspace(0, 2 * PI, 24, endpoint=False)])
        self.play(FadeOut(s), LaggedStart(*[FadeIn(x, scale=0.3) for x in sats], lag_ratio=0.04), run_time=1.6)
        n24 = title("24", 80, ACCENT).move_to(RIGHT * 3.7 + UP * 2.3)
        self.play(FadeIn(n24))
        self.cue("four")
        me = Dot(e.get_top(), radius=0.1, color=RED_C)
        vis = [i for i in range(24) if 0.6 < (2 * PI * i / 24) < 2.6][:4]
        ls = VGroup(*[Line(me.get_center(), sats[i].get_center(), color=GREEN_C, stroke_width=3) for i in vis])
        self.play(FadeIn(me), Create(ls))
        self.cue("atomic clocks")
        ac = atom_clock(0.55).move_to(LEFT * 3.7 + DOWN * 1.7)
        self.play(FadeIn(ac, scale=0.6))
        self.finish()


class Distance(TimedScene):
    def construct(self):
        ph = phone(0.9).move_to(DOWN * 1.3)
        s1 = satellite(0.45).move_to(LEFT * 2.6 + UP * 2.2)
        self.play(FadeIn(ph), FadeIn(s1))
        self.cue("arrives")
        pulse = Dot(s1.get_center(), radius=0.12, color=ACCENT)
        self.play(pulse.animate.move_to(ph.get_top()), run_time=1.0, rate_func=linear)
        self.play(Flash(ph.get_top(), color=ACCENT), FadeOut(pulse))
        self.cue("delay")
        eq = VGroup(label("delay", 32, ACCENT, BOLD), label("×", 32, INK), label("speed of light", 32, INK, BOLD),
                    label("=", 32, INK), label("distance", 32, GREEN_C, BOLD)).arrange(RIGHT, buff=0.18).move_to(UP * 2.9)
        fit(eq, 8.6)
        self.play(FadeIn(eq, shift=DOWN * 0.2))
        self.cue("several")
        self.play(FadeOut(ph), FadeOut(s1), FadeOut(eq))
        you = np.array([0.1, 0.4, 0])
        centers = [np.array([-1.5, 1.6, 0]), np.array([1.7, 1.5, 0]), np.array([-0.1, -1.0, 0])]
        cols = [BLUE_C, PURPLE_C, ACCENT]
        circles = VGroup(*[Circle(radius=np.linalg.norm(c - you), color=col, stroke_width=4).move_to(c) for c, col in zip(centers, cols)])
        sats = VGroup(*[satellite(0.3).move_to(c) for c in centers])
        self.play(LaggedStart(*[FadeIn(s) for s in sats], lag_ratio=0.2))
        self.play(LaggedStart(*[Create(c) for c in circles], lag_ratio=0.3), run_time=1.8)
        self.cue("you")
        d = Dot(you, radius=0.16, color=RED_C)
        self.play(FadeIn(d, scale=2), Flash(you, color=RED_C))
        self.cue("millionth")
        self.play(FadeOut(VGroup(circles, sats)), d.animate.move_to(LEFT * 2.4 + DOWN * 0.4))
        d2 = Dot(RIGHT * 2.4 + DOWN * 0.4, radius=0.16, color=MUTED)
        ar = DoubleArrow(d.get_center(), d2.get_center(), color=RED_C, buff=0.25)
        self.play(FadeIn(d2), GrowFromCenter(ar))
        self.cue("three hundred")
        m = title("300 METRES", 72, RED_C).next_to(ar, UP, buff=0.4)
        u = label("from 1 microsecond of clock error", 28, INK).next_to(ar, DOWN, buff=0.4)
        self.play(FadeIn(m, scale=1.2), FadeIn(u))
        self.finish()


class Fourth(TimedScene):
    def construct(self):
        ph = phone(1.0).move_to(LEFT * 2.8 + DOWN * 0.2)
        self.play(FadeIn(ph))
        self.cue("cheap")
        cf = clock_face(0.6).move_to(LEFT * 0.8 + UP * 1.2)
        q = title("?", 60, RED_C).next_to(cf, RIGHT, buff=0.15)
        self.play(FadeIn(cf), FadeIn(q))
        self.play(Rotate(cf.hand, 0.5, about_point=cf[0].get_center()), run_time=0.4)
        self.play(Rotate(cf.hand, -0.9, about_point=cf[0].get_center()), run_time=0.4)
        self.cue("one more")
        sats = VGroup(*[satellite(0.32) for _ in range(4)]).arrange(RIGHT, buff=0.5).move_to(RIGHT * 2.3 + UP * 2.2)
        sats[3].body.set_fill(GREEN_C)
        self.play(LaggedStart(*[FadeIn(s) for s in sats[:3]], lag_ratio=0.2))
        self.play(FadeIn(sats[3], scale=1.5))
        self.cue("Three")
        b1 = Brace(sats[:3], DOWN, color=BLUE_C)
        t1 = label("where", 30, BLUE_C, BOLD).next_to(b1, DOWN, buff=0.1)
        self.play(GrowFromCenter(b1), FadeIn(t1))
        self.cue("when")
        b2 = Brace(sats[3], DOWN, color=GREEN_C)
        t2 = label("when", 30, GREEN_C, BOLD).next_to(b2, DOWN, buff=0.1)
        self.play(GrowFromCenter(b2), FadeIn(t2), FadeOut(q))
        self.cue("needs four")
        f = title("4 SATELLITES", 72, ACCENT).move_to(RIGHT * 1.6 + DOWN * 1.6)
        self.play(FadeIn(f, scale=1.2))
        self.finish()


class Precision(TimedScene):
    def construct(self):
        t = title("1 NANOSECOND", 80, ACCENT).to_edge(UP, buff=0.4)
        self.play(FadeIn(t))
        self.cue("billionth")
        s = label("one billionth of a second", 30, INK).next_to(t, DOWN, buff=0.15)
        self.play(FadeIn(s))
        self.cue("thirty centimetres")
        ray = Line(LEFT * 3, RIGHT * 3, color=ACCENT, stroke_width=10).move_to(DOWN * 0.2)
        self.play(Create(ray), run_time=0.8)
        br = Brace(ray, DOWN, color=INK)
        bl = label("about 30 cm of light travel", 30, INK, BOLD).next_to(br, DOWN, buff=0.1)
        self.play(GrowFromCenter(br), FadeIn(bl))
        self.cue("map error")
        eq = label("1 ns of clock error  =  30 cm of map error", 30, RED_C, BOLD).move_to(DOWN * 2.1)
        fit(eq, 8.6)
        self.play(FadeIn(eq))
        self.cue("Grace Hopper")
        self.play(FadeOut(VGroup(br, bl, eq)))
        w = Line(LEFT * 3, RIGHT * 3, color="#C87533", stroke_width=6).move_to(DOWN * 0.9)
        gh = label("Grace Hopper's nanosecond wire", 28, "#C87533", BOLD).next_to(w, DOWN, buff=0.25)
        self.play(TransformFromCopy(ray, w), FadeIn(gh))
        self.play(w.animate.rotate(0.08), run_time=0.6)
        self.finish()


class SpecialRel(TimedScene):
    def construct(self):
        e = title("EINSTEIN", 96, ACCENT).move_to(UP * 0.4)
        self.play(FadeIn(e, scale=1.3))
        self.cue("special")
        sr = pill("special relativity · 1905", BLUE_C, 30, INK).to_edge(UP, buff=0.45)
        self.play(e.animate.scale(0.5).next_to(sr, DOWN, buff=0.2), FadeIn(sr))
        self.cue("moving")
        c1 = clock_face(0.8).move_to(LEFT * 2.6 + DOWN * 0.6)
        c2 = clock_face(0.8).move_to(RIGHT * 2.6 + DOWN * 0.6)
        l1 = label("on the ground", 26, MUTED).next_to(c1, DOWN, buff=0.15)
        l2 = label("moving fast", 26, BLUE_C, BOLD).next_to(c2, DOWN, buff=0.15)
        self.play(FadeIn(c1), FadeIn(c2), FadeIn(l1), FadeIn(l2))
        self.cue("slower")
        self.play(Rotate(c1.hand, -2 * PI, about_point=c1[0].get_center()),
                  Rotate(c2.hand, -1.6 * PI, about_point=c2[0].get_center()), run_time=1.6, rate_func=linear)
        self.cue("fourteen thousand")
        sp = label("~14,000 km/h", 30, INK, BOLD).next_to(c2, UP, buff=0.2)
        lines = VGroup(*[Line(LEFT * 0.6, RIGHT * 0.2, color=BLUE_C, stroke_width=3).next_to(c2, LEFT, buff=0.1).shift(UP * (i - 1) * 0.35) for i in range(3)])
        self.play(FadeIn(sp), Create(lines))
        self.cue("seven")
        self.play(FadeOut(VGroup(c1, l1)))
        n = big_num("-7 µs", "per day (slower)", BLUE_C, 96).move_to(LEFT * 2.4 + DOWN * 0.5)
        self.play(FadeIn(n, scale=1.2))
        self.finish()


class GeneralRel(TimedScene):
    def construct(self):
        gr = pill("general relativity · 1915", PURPLE_C, 30, INK).to_edge(UP, buff=0.45)
        self.play(FadeIn(gr))
        self.cue("weaker")
        e = earth(0.9).move_to(LEFT * 2.6 + DOWN * 1.2)
        well = VGroup(*[Circle(radius=0.9 + i * 0.35, color=PURPLE_C, stroke_width=3, stroke_opacity=0.8 - i * 0.2).move_to(e) for i in range(4)])
        self.play(FadeIn(e), LaggedStart(*[Create(w) for w in well], lag_ratio=0.15))
        self.cue("faster")
        c = clock_face(0.6).move_to(RIGHT * 1.0 + UP * 1.2)
        self.play(FadeIn(c))
        self.play(Rotate(c.hand, -2.5 * PI, about_point=c[0].get_center()), run_time=1.2, rate_func=linear)
        self.cue("Twenty thousand")
        h = label("~20,000 km up", 26, INK, BOLD).next_to(c, LEFT, buff=0.3)
        self.play(FadeIn(h))
        self.cue("forty-five")
        n = big_num("+45 µs", "per day (faster)", PURPLE_C, 90).move_to(RIGHT * 2.8 + DOWN * 0.6)
        self.play(FadeIn(n, scale=1.2))
        self.cue("together")
        self.play(FadeOut(VGroup(e, well, c, h)), n.animate.scale(0.6).move_to(LEFT * 2.8 + UP * 1.4))
        m = big_num("-7 µs", "", BLUE_C, 54).next_to(n, DOWN, buff=0.3)
        self.play(FadeIn(m))
        self.cue("thirty-eight")
        r = big_num("+38 µs", "fast, every day", ACCENT, 120).move_to(RIGHT * 1.8 + DOWN * 0.3)
        self.play(FadeIn(r, scale=1.3))
        self.finish()


class TenKm(TimedScene):
    def construct(self):
        eq = VGroup(title("38 µs", 70, ACCENT), title("×", 70, INK), title("LIGHT", 70, INK)).arrange(RIGHT, buff=0.3).move_to(UP * 2.0)
        self.play(FadeIn(eq))
        self.cue("ten kilometres")
        r = title("~10 KM", 110, RED_C).move_to(UP * 0.2)
        self.play(FadeIn(r, scale=1.3))
        self.cue("piling")
        days = VGroup(*[Rectangle(width=0.8, height=0.3 * (i + 1), stroke_width=0, fill_color=RED_C, fill_opacity=1) for i in range(5)])
        days.arrange(RIGHT, buff=0.15, aligned_edge=DOWN).move_to(DOWN * 1.7)
        dl = label("day 1 → 5", 24, MUTED).next_to(days, RIGHT, buff=0.25).align_to(days, DOWN)
        self.play(LaggedStart(*[GrowFromEdge(d, DOWN) for d in days], lag_ratio=0.2), FadeIn(dl), run_time=1.4)
        self.cue("Without")
        self.play(FadeOut(VGroup(eq, r, days, dl)))
        s = stamp("WRONG IN MINUTES", RED_C, 76, 0.08).move_to(DOWN * 0.2)
        fit(s, 8.6)
        self.play(FadeIn(s, scale=1.4))
        self.finish()


class Doubt(TimedScene):
    def construct(self):
        yt = year_title("BACK TO 1977", 72)
        self.play(FadeIn(yt))
        sat = satellite(0.9).move_to(LEFT * 2.8 + UP * 0.6)
        self.play(FadeIn(sat))
        self.cue("believed")
        ppl = VGroup(*[person(MUTED, 0.8) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to(RIGHT * 2.6 + UP * 0.8)
        qs = VGroup(*[title("?", 40, RED_C).next_to(p, UP, buff=0.05) for p in ppl])
        self.play(FadeIn(ppl), LaggedStart(*[FadeIn(q, scale=1.4) for q in qs], lag_ratio=0.2))
        self.cue("switch")
        sw = toggle(False, 1.1).move_to(LEFT * 2.8 + DOWN * 1.3)
        self.play(FadeIn(sw, scale=1.3))
        self.cue("synthesizer")
        st = label("frequency synthesizer", 28, ACCENT, BOLD).next_to(sw, RIGHT, buff=0.4)
        self.play(FadeIn(st))
        self.cue("twenty days")
        self.play(FadeOut(VGroup(ppl, qs)))
        cal = VGroup(*[Square(0.32, stroke_color=MUTED, stroke_width=2) for _ in range(20)]).arrange_in_grid(4, 5, buff=0.06).move_to(RIGHT * 2.6 + UP * 1.0)
        self.play(LaggedStart(*[sq.animate.set_fill(ACCENT, 0.8) for sq in cal], lag_ratio=0.05), FadeIn(cal), run_time=1.6)
        off = label("OFF", 30, RED_C, BOLD).next_to(sw, DOWN, buff=0.15)
        self.cue("watched")
        self.play(FadeIn(off), Indicate(sw, color=RED_C))
        self.finish()


class Result(TimedScene):
    def construct(self):
        h = label("parts in a trillion, fast", 30, MUTED).to_edge(UP, buff=0.5)
        self.play(FadeIn(h))
        self.cue("ran fast")
        bars = VGroup()
        meas = Rectangle(width=1.4, height=3.6 * 442.5 / 446.5, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        pred = Rectangle(width=1.4, height=3.6, stroke_width=0, fill_color=PURPLE_C, fill_opacity=1)
        bars = VGroup(meas, pred).arrange(RIGHT, buff=1.6, aligned_edge=DOWN).move_to(LEFT * 1.4 + DOWN * 0.5)
        ml = VGroup(title("442.5", 48, ACCENT), label("measured", 24, INK)).arrange(DOWN, buff=0.05).next_to(meas, UP, buff=0.1)
        self.play(GrowFromEdge(meas, DOWN), run_time=1.0)
        self.play(FadeIn(ml))
        self.cue("predicted")
        pl = VGroup(title("446.5", 48, PURPLE_C), label("Einstein", 24, INK)).arrange(DOWN, buff=0.05).next_to(pred, UP, buff=0.1)
        self.play(GrowFromEdge(pred, DOWN), FadeIn(pl), run_time=1.0)
        self.cue("one percent")
        p = title("< 1%", 90, GREEN_C).move_to(RIGHT * 3.2 + UP * 0.4)
        apart = label("apart", 30, GREEN_C, BOLD).next_to(p, DOWN, buff=0.05)
        self.play(FadeIn(p, scale=1.3), FadeIn(apart))
        self.cue("right")
        self.play(Indicate(VGroup(p, apart), color=GREEN_C, scale_factor=1.15))
        self.cue("flipped")
        sw = toggle(False, 1.0).move_to(RIGHT * 3.2 + DOWN * 2.0)
        self.add(sw)
        on = toggle(True, 1.0).move_to(sw)
        self.play(Transform(sw, on), run_time=0.6)
        self.finish()


class Tuned(TimedScene):
    def construct(self):
        t = title("TUNED SLOW ON PURPOSE", 64, ACCENT).to_edge(UP, buff=0.4)
        fit(t, 8.8)
        self.play(FadeIn(t))
        self.cue("Instead")
        a = mono("10.23 MHz", 60, MUTED).move_to(UP * 1.2)
        self.play(FadeIn(a))
        self.cue("set")
        b = mono("10.22999999543 MHz", 56, GREEN_C).move_to(DOWN * 0.2)
        fit(b, 8.6)
        self.play(TransformFromCopy(a, b), run_time=1.2)
        self.play(a.animate.set_opacity(0.4))
        self.cue("Wrong")
        g = pill("ground: slightly slow", RED_C, 28, INK).move_to(LEFT * 2.3 + DOWN * 1.7)
        self.play(FadeIn(g, shift=UP * 0.2))
        self.cue("Exactly")
        o = pill("orbit: exactly right", GREEN_C, 28).move_to(RIGHT * 2.3 + DOWN * 1.7)
        self.play(FadeIn(o, shift=UP * 0.2))
        self.finish()


class FirstNavstar(TimedScene):
    def construct(self):
        yt = year_title("FEBRUARY 22, 1978", 72)
        self.play(FadeIn(yt))
        self.cue("Navstar")
        rocket = VGroup(RoundedRectangle(corner_radius=0.25, width=0.5, height=2.4, stroke_width=0, fill_color=INK, fill_opacity=1),
                        Triangle(stroke_width=0, fill_color=INK, fill_opacity=1).scale(0.3))
        rocket[1].next_to(rocket[0], UP, buff=-0.05)
        rocket.move_to(LEFT * 2.6 + DOWN * 1.0)
        flame = Triangle(stroke_width=0, fill_color=ACCENT, fill_opacity=1).rotate(PI).scale(0.3).next_to(rocket, DOWN, buff=0)
        nm = pill("Navstar 1", ACCENT, 30).move_to(RIGHT * 2.2 + UP * 1.2)
        self.play(FadeIn(rocket), FadeIn(nm))
        self.cue("Vandenberg")
        vb = label("Vandenberg Air Force Base", 26, MUTED, BOLD).next_to(nm, DOWN, buff=0.25)
        self.play(FadeIn(flame), FadeIn(vb))
        self.play(VGroup(rocket, flame).animate.shift(UP * 1.2), run_time=1.2, rate_func=rush_into)
        self.cue("forty-four")
        c = card([("44 months", 34, ACCENT, BOLD), ("after the go-ahead", 26, INK, NORMAL)], 3.8).next_to(vb, DOWN, buff=0.3)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.cue("launch commander")
        cmd = label("launch commander: Parkinson", 26, INK, BOLD).next_to(c, DOWN, buff=0.25)
        fit(cmd, 4.6)
        self.play(FadeIn(cmd))
        self.cue("1985")
        self.play(FadeOut(VGroup(rocket, flame)))
        sats = VGroup(*[satellite(0.25) for _ in range(5)]).arrange(RIGHT, buff=0.15).move_to(LEFT * 2.6 + DOWN * 0.2)
        span = label("1978 – 1985", 30, ACCENT, BOLD).next_to(sats, DOWN, buff=0.3)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in sats], lag_ratio=0.15), FadeIn(span))
        self.finish()


class ForEveryone(TimedScene):
    def construct(self):
        y = title("1983", 80, ACCENT).move_to(LEFT * 3.0 + UP * 2.2)
        self.play(FadeIn(y))
        self.cue("Korean")
        path = DashedLine(LEFT * 4.2 + UP * 0.2, LEFT * 0.4 + UP * 0.9, color=MUTED)
        dev = DashedLine(LEFT * 0.4 + UP * 0.9, RIGHT * 0.6 + UP * 1.6, color=RED_C)
        self.play(Create(path))
        self.play(Create(dev))
        self.cue("Reagan")
        c = card([("President Reagan", 30, INK, BOLD), ("GPS for the whole world", 28, GREEN_C, NORMAL)], 4.8, GREEN_C).move_to(RIGHT * 1.8 + DOWN * 0.4)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.cue("twelve")
        self.play(FadeOut(VGroup(path, dev)), c.animate.scale(0.75).move_to(LEFT * 2.2 + UP * 0.6))
        arr = Arrow(LEFT * 2.0, RIGHT * 2.0, color=ACCENT).move_to(DOWN * 0.8)
        tw = label("12 years", 28, ACCENT, BOLD).next_to(arr, UP, buff=0.1)
        self.play(GrowArrow(arr), FadeIn(tw))
        self.cue("April")
        y2 = title("APRIL 27, 1995", 64, GREEN_C).move_to(DOWN * 1.9)
        self.play(FadeIn(y2, scale=1.2), y.animate.set_opacity(0.4))
        self.cue("twenty-four")
        sats = VGroup(*[satellite(0.16) for _ in range(24)]).arrange_in_grid(3, 8, buff=0.12).move_to(RIGHT * 2.6 + UP * 1.9)
        self.play(LaggedStart(*[FadeIn(s) for s in sats], lag_ratio=0.03), run_time=1.2)
        self.finish()


class Blur(TimedScene):
    def construct(self):
        t = title("SELECTIVE AVAILABILITY", 64, RED_C).to_edge(UP, buff=0.4)
        fit(t, 8.8)
        ph = phone(1.0).move_to(DOWN * 0.3)
        blur = VGroup(*[Circle(radius=0.25 + i * 0.25, stroke_width=0, fill_color=BLUE_C, fill_opacity=0.18).move_to(ph.dot) for i in range(4)])
        self.play(FadeIn(ph), FadeIn(blur))
        self.cue("deliberate")
        self.play(FadeIn(t))
        self.play(ph.dot.animate.shift(RIGHT * 0.2 + UP * 0.2), run_time=0.4)
        self.play(ph.dot.animate.shift(LEFT * 0.35 + DOWN * 0.25), run_time=0.4)
        self.cue("Clinton's")
        d = title("MAY 2, 2000", 60, ACCENT).move_to(LEFT * 3.0 + DOWN * 0.3)
        sub = label("just after midnight", 24, MUTED).next_to(d, DOWN, buff=0.1)
        self.play(FadeIn(d), FadeIn(sub))
        self.cue("switched off")
        self.play(FadeOut(blur), ph.dot.animate.move_to(ph.screen.get_center()), t.animate.set_color(MUTED))
        self.cue("ten or twenty")
        ac = big_num("10–20 m", "accuracy", GREEN_C, 66).move_to(RIGHT * 3.0 + DOWN * 0.3)
        self.play(FadeIn(ac, scale=1.2))
        self.cue("cars")
        car = VGroup(RoundedRectangle(corner_radius=0.15, width=1.6, height=0.5, stroke_width=0, fill_color=INK, fill_opacity=1),
                     Circle(radius=0.15, color=BG, fill_color=BG, fill_opacity=1).shift(LEFT * 0.45 + DOWN * 0.25),
                     Circle(radius=0.15, color=BG, fill_color=BG, fill_opacity=1).shift(RIGHT * 0.45 + DOWN * 0.25)).move_to(LEFT * 3.0 + DOWN * 1.9)
        self.play(FadeIn(car, shift=RIGHT * 0.5))
        self.finish()


class Callback(TimedScene):
    def construct(self):
        sat = satellite(0.9).move_to(LEFT * 2.4 + UP * 1.4)
        sw = toggle(True, 0.9).next_to(sat, DOWN, buff=0.4)
        self.play(FadeIn(sat), FadeIn(sw))
        self.cue("tuned")
        mh = mono("10.22999999543 MHz", 32, GREEN_C).move_to(RIGHT * 2.2 + UP * 1.4)
        self.play(FadeIn(mh))
        self.cue("Einstein")
        e = title("EINSTEIN", 60, ACCENT).next_to(mh, DOWN, buff=0.3)
        tk = tick(GREEN_C, 0.8).next_to(e, RIGHT, buff=0.3)
        self.play(FadeIn(e), Create(tk))
        self.cue("phone")
        self.play(FadeOut(VGroup(mh, e, tk)), VGroup(sat, sw).animate.scale(0.7).move_to(LEFT * 3.2 + UP * 1.6))
        ph = phone(1.3).move_to(RIGHT * 1.6 + DOWN * 0.2)
        beam = DashedLine(sat.get_right(), ph.get_top(), color=ACCENT)
        self.play(FadeIn(ph), Create(beam))
        self.cue("1977")
        y = pill("1977", ACCENT, 30).next_to(sw, DOWN, buff=0.25)
        self.play(FadeIn(y))
        self.cue("light")
        self.play(ph.dot.animate.scale(1.6), Flash(ph.dot.get_center(), color=BLUE_C, flash_radius=0.5))
        self.cue("place")
        msg = title("RIGHT WHERE YOU ARE", 56, ACCENT).move_to(DOWN * 2.0 + LEFT * 1.6)
        fit(msg, 5.6)
        self.play(FadeIn(msg, shift=UP * 0.2))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        head = label("Next time", 34, MUTED).to_edge(UP, buff=0.45)
        self.play(FadeIn(head))
        self.cue("Y2K")
        d = mono("31.12.99  →  01.01.00", 48, GREEN_C).move_to(UP * 0.8)
        fit(d, 8.6)
        self.play(AddTextLetterByLetter(d), run_time=1.2)
        self.cue("disaster")
        t = title("THE Y2K BUG", 80, ACCENT).move_to(DOWN * 0.8)
        self.play(FadeIn(t, scale=1.2))
        self.cue("why")
        q = title("?", 80, RED_C).next_to(t, RIGHT, buff=0.3)
        self.play(FadeIn(q, scale=1.5))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: one huge satellite clock, three big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.4 + UP * 0.1
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=0.06)
                        for r in np.linspace(1.0, 4.4, 10)]).move_to(c)
        e = earth(2.6).move_to(c + DOWN * 3.2)
        sat = satellite(1.9).rotate(0.15).move_to(c + RIGHT * 0.5 + UP * 1.2)
        cf = clock_face(1.3).move_to(c + DOWN * 1.3)
        cf.hand.set_stroke(RED_C, 10)
        cf.hand.rotate(-0.9, about_point=cf[0].get_center())
        self.add(glow, e, sat, cf)
        tag_t = Text("SPACE · 1977", font=TITLE_FONT, font_size=50, color=BG, weight=TITLE_WEIGHT)
        p = RoundedRectangle(corner_radius=0.15, width=tag_t.width + 0.6, height=tag_t.height + 0.35,
                             stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, tag_t.move_to(p))
        words = VGroup(Text("IT RAN", font=TITLE_FONT, font_size=170, color=INK, weight=TITLE_WEIGHT),
                       Text("FAST!", font=TITLE_FONT, font_size=250, color=ACCENT, weight=TITLE_WEIGHT))
        words.arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.5)
        if left.width > 6.2:
            left.scale_to_fit_width(6.2).to_edge(LEFT, buff=0.5)
        self.add(left)
