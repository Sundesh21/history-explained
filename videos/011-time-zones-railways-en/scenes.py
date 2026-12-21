from pipeline.style import *  # noqa: F401,F403

BRASS = "#C9A45C"
WOOD = "#6B4A2E"
STEEL = "#5A6478"
PAPER = "#EFE7D6"
PAPER_INK = "#2A2420"
SKY = "#16304F"
ZONE_COLS = ["#24406B", "#1E3557"]


# ---------- local building blocks ----------
def fit(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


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


def head(text, size=72, color=INK):
    return fit(title(text, size, color), 8.8).to_edge(UP, buff=0.35)


def cross(s=1.0, color=RED_C, w=10):
    return VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(color, w).scale(0.35 * s)


def tick(s=1.0, color=GREEN_C):
    return VMobject(color=color, stroke_width=9).set_points_as_corners(
        [LEFT * 0.35 + UP * 0.02, DOWN * 0.3 + LEFT * 0.05, RIGHT * 0.45 + UP * 0.45]).scale(s)


def person(color=INK, h=1.4):
    hd = Circle(radius=h * 0.16, stroke_width=0, fill_color=color, fill_opacity=1)
    body = RoundedRectangle(corner_radius=h * 0.15, width=h * 0.5, height=h * 0.55, stroke_width=0,
                            fill_color=color, fill_opacity=1)
    hd.next_to(body, UP, buff=0.06)
    return VGroup(hd, body)


def _ang_min(m):
    return -m / 60 * TAU


def _ang_hour(h, m):
    return -((h % 12) + m / 60) / 12 * TAU


def clock(r=1.0, h=12, m=0, face=PANEL, rim=INK, hand=ACCENT, extra_min=None, extra_col=BLUE_C):
    """A wall clock. .c = centre, .mh / .hh = hands, .m2 = optional second minute hand."""
    f = Circle(radius=r, stroke_color=rim, stroke_width=max(2, 5 * r), fill_color=face, fill_opacity=1)
    ticks = VGroup(*[Line(UP * r * (0.78 if i % 3 else 0.68), UP * r * 0.9, stroke_width=max(2, 4 * r) if i % 3 == 0 else max(1, 2 * r),
                          color=rim).rotate(-i * TAU / 12, about_point=ORIGIN) for i in range(12)])
    g = VGroup(f, ticks)
    if extra_min is not None:
        m2 = Line(ORIGIN, UP * r * 0.74, stroke_width=max(2, 5 * r), color=extra_col).rotate(_ang_min(extra_min), about_point=ORIGIN)
        g.add(m2)
        g.m2 = m2
    hh = Line(ORIGIN, UP * r * 0.48, stroke_width=max(3, 8 * r), color=rim).rotate(_ang_hour(h, m), about_point=ORIGIN)
    mh = Line(ORIGIN, UP * r * 0.8, stroke_width=max(2, 5 * r), color=hand).rotate(_ang_min(m), about_point=ORIGIN)
    pin = Dot(ORIGIN, radius=0.06 * r + 0.02, color=rim)
    g.add(hh, mh, pin)
    g.hh, g.mh, g.f = hh, mh, f
    return g


def turn(cl, minutes, run_time=1.0, **kw):
    """Animate both hands of clock `cl` by `minutes` (negative = backwards)."""
    c = cl.f.get_center()
    return AnimationGroup(Rotate(cl.mh, _ang_min(minutes), about_point=c),
                          Rotate(cl.hh, _ang_min(minutes) / 12, about_point=c), run_time=run_time, **kw)


def tclock(text, h, m, r=0.8, col=ACCENT, size=28, sub=None):
    cl = clock(r, h, m, hand=col)
    t = label(text, size, col, BOLD).next_to(cl, DOWN, buff=0.18)
    g = VGroup(cl, t)
    if sub:
        g.add(label(sub, size - 4, MUTED).next_to(t, DOWN, buff=0.08))
    g.cl = cl
    return g


def regulator(s=1.0):
    """Tall pendulum clock. .pend swings about .pivot."""
    case = RoundedRectangle(corner_radius=0.2, width=2.0, height=4.6, stroke_color=BRASS, stroke_width=4,
                            fill_color=WOOD, fill_opacity=1)
    win = RoundedRectangle(corner_radius=0.15, width=1.3, height=2.2, stroke_color=BRASS, stroke_width=2,
                           fill_color="#2B1E12", fill_opacity=1).move_to(case).shift(DOWN * 0.9)
    cl = clock(0.75, 9, 0, face=PAPER, rim=PAPER_INK, hand=RED_C).move_to(case).shift(UP * 1.35)
    pivot = win.get_top() + DOWN * 0.1
    rod = Line(pivot, pivot + DOWN * 1.65, stroke_width=4, color=BRASS)
    bob = Circle(radius=0.22, stroke_width=0, fill_color=BRASS, fill_opacity=1).move_to(pivot + DOWN * 1.75)
    pend = VGroup(rod, bob)
    g = VGroup(case, win, cl, pend).scale(s)
    g.pend, g.cl = pend, cl
    g.pivot_mob = Dot(rod.get_start(), radius=0.001).set_opacity(0)
    g.add(g.pivot_mob)
    return g


def start_swing(reg, amp=0.28, speed=3.2):
    state = {"t": 0.0, "a": 0.0}

    def upd(m, dt):
        state["t"] += dt
        a = amp * np.sin(state["t"] * speed)
        m.rotate(a - state["a"], about_point=reg.pivot_mob.get_center())
        state["a"] = a
    reg.pend.add_updater(upd)
    reg._swing = (upd, state)


def stop_swing(reg):
    upd, state = reg._swing
    reg.pend.remove_updater(upd)
    reg.pend.rotate(-state["a"], about_point=reg.pivot_mob.get_center())
    state["a"] = 0.0


def train(color=RED_C, s=1.0):
    body = RoundedRectangle(corner_radius=0.1, width=2.0, height=0.75, stroke_width=0, fill_color=color, fill_opacity=1)
    cab = Rectangle(width=0.7, height=0.55, stroke_width=0, fill_color=color, fill_opacity=1).next_to(body, UP, buff=0).align_to(body, LEFT)
    win = Square(0.3, stroke_width=0, fill_color=ACCENT, fill_opacity=0.9).move_to(cab)
    stack = Rectangle(width=0.22, height=0.45, stroke_width=0, fill_color="#2A2F3A", fill_opacity=1).next_to(body, UP, buff=0).align_to(body, RIGHT).shift(LEFT * 0.35)
    wheels = VGroup(*[Circle(radius=0.2, stroke_color=INK, stroke_width=3, fill_color="#20252F", fill_opacity=1)
                      .next_to(body, DOWN, buff=-0.08).shift(RIGHT * x) for x in (-0.6, 0.0, 0.6)])
    return VGroup(body, cab, win, stack, wheels).scale(s)


def rail(x0=-6.5, x1=6.5, y=-1.6):
    return VGroup(Line([x0, y, 0], [x1, y, 0], color=MUTED, stroke_width=5),
                  *[Line([x, y - 0.08, 0], [x, y + 0.02, 0], color=MUTED, stroke_width=3) for x in np.arange(x0, x1, 0.4)])


def sun(r=0.45):
    rays = VGroup(*[Line(UP * (r + 0.12), UP * (r + 0.32), stroke_width=5, color=ACCENT).rotate(i * TAU / 10, about_point=ORIGIN) for i in range(10)])
    return VGroup(rays, Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=1))


def globe(r=1.6, n=6, col=BLUE_C):
    g = VGroup(Circle(radius=r, stroke_color=col, stroke_width=4, fill_color="#16304F", fill_opacity=1))
    for i in range(1, n):
        x = np.cos(PI * i / n)
        g.add(Ellipse(width=max(0.02, 2 * r * abs(x)), height=2 * r, stroke_color=col, stroke_width=2, stroke_opacity=0.6))
    g.add(Line(LEFT * r, RIGHT * r, stroke_color=col, stroke_width=2, stroke_opacity=0.6))
    return g


def station(name, h, m, col=ACCENT):
    house = VGroup(Rectangle(width=1.6, height=1.0, stroke_width=0, fill_color="#434C5E", fill_opacity=1),
                   Polygon([-0.95, 0, 0], [0.95, 0, 0], [0, 0.55, 0], stroke_width=0, fill_color=WOOD, fill_opacity=1))
    house[1].next_to(house[0], UP, buff=0)
    cl = clock(0.42, h, m, hand=col).move_to(house[0])
    t = label(name, 24, INK, BOLD).next_to(house, DOWN, buff=0.12)
    g = VGroup(house, cl, t)
    g.cl = cl
    return g


def timetable(rows, w=4.2, title_t="TIMETABLE"):
    p = Rectangle(width=w, height=0.75 + 0.5 * len(rows), stroke_width=0, fill_color=PAPER, fill_opacity=1)
    tt = Text(title_t, font=TITLE_FONT, font_size=34, color=PAPER_INK).move_to(p).align_to(p, UP).shift(DOWN * 0.12)
    ls = VGroup(*[Text(r, font=MONO_FONT, font_size=24, color=PAPER_INK) for r in rows]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    ls.next_to(tt, DOWN, buff=0.18).align_to(p, LEFT).shift(RIGHT * 0.3)
    g = VGroup(p, tt, ls)
    g.rows = ls
    return g


def bell(s=1.0, col=ACCENT):
    b = VGroup(Polygon([-0.5, -0.4, 0], [0.5, -0.4, 0], [0.32, 0.3, 0], [-0.32, 0.3, 0], stroke_width=0, fill_color=col, fill_opacity=1),
               Arc(radius=0.32, start_angle=0, angle=PI, stroke_width=0, fill_color=col, fill_opacity=1).shift(UP * 0.3),
               Dot([0, -0.5, 0], radius=0.11, color=col))
    return b.scale(s)


def rings(c, col=ACCENT, n=3):
    return VGroup(*[Arc(radius=0.75 + 0.25 * i, start_angle=-PI / 4, angle=PI / 2, stroke_color=col, stroke_width=4).move_arc_center_to(c) for i in range(n)],
                  *[Arc(radius=0.75 + 0.25 * i, start_angle=3 * PI / 4, angle=PI / 2, stroke_color=col, stroke_width=4).move_arc_center_to(c) for i in range(n)])


def wu_building(s=1.0):
    """Tall office building with a time-ball staff on top. .ball, .staff_top, .staff_bottom."""
    body = Rectangle(width=2.2, height=3.6, stroke_width=0, fill_color="#434C5E", fill_opacity=1)
    wins = VGroup(*[Rectangle(width=0.3, height=0.36, stroke_width=0, fill_color=ACCENT, fill_opacity=0.35)
                    .move_to(body.get_top() + DOWN * (0.45 + 0.6 * r) + RIGHT * (-0.66 + 0.44 * c)) for r in range(5) for c in range(4)])
    roof = Polygon([-1.25, 0, 0], [1.25, 0, 0], [0, 0.5, 0], stroke_width=0, fill_color=STEEL, fill_opacity=1).next_to(body, UP, buff=0)
    staff = Line(roof.get_top(), roof.get_top() + UP * 1.5, stroke_width=5, color=INK)
    ball = Circle(radius=0.22, stroke_width=0, fill_color="#C87533", fill_opacity=1).move_to(staff.get_end() + DOWN * 0.1)
    g = VGroup(body, wins, roof, staff, ball).scale(s)
    g.ball, g.staff = ball, staff
    return g


def phone(w=1.9, h=3.6):
    b = RoundedRectangle(corner_radius=0.25, width=w, height=h, stroke_color=INK, stroke_width=4, fill_color="#0A101C", fill_opacity=1)
    return b


def mountain(w=3.0, h=2.0):
    m = Polygon([-w / 2, 0, 0], [0, h, 0], [w / 2, 0, 0], stroke_width=0, fill_color="#5B6A86", fill_opacity=1)
    snow = Polygon([-w * 0.12, h * 0.76, 0], [0, h, 0], [w * 0.12, h * 0.76, 0], [0, h * 0.68, 0], stroke_width=0, fill_color=INK, fill_opacity=1)
    return VGroup(m, snow)


def zone_strip(n=5, w=8.6, h=2.6, y=-0.4):
    bw = w / n
    bands = VGroup(*[Rectangle(width=bw, height=h, stroke_width=0, fill_color=ZONE_COLS[i % 2], fill_opacity=1)
                     .move_to([-w / 2 + bw * (i + 0.5), y, 0]) for i in range(n)])
    centres = VGroup(*[DashedLine([b.get_x(), y - h / 2, 0], [b.get_x(), y + h / 2, 0], color=ACCENT, stroke_width=3) for b in bands])
    return bands, centres


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        d = head("NOVEMBER 18, 1883", 84, ACCENT)
        self.play(AddTextLetterByLetter(d), run_time=1.1)
        self.cue("Room")
        pl = pill("WESTERN UNION BUILDING  ·  ROOM 48", PANEL, 28, INK).next_to(d, DOWN, buff=0.25)
        self.play(FadeIn(pl, shift=DOWN * 0.2))
        self.cue("New York")
        reg = regulator(0.78).move_to(DOWN * 0.75)
        self.play(FadeIn(reg, shift=UP * 0.3))
        start_swing(reg)
        self.cue("James")
        p = VGroup(person(BLUE_C, 1.3), label("James Hamblet", 28, BLUE_C, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 3.2 + DOWN * 0.8)
        self.play(FadeIn(p, shift=RIGHT * 0.3))
        self.cue("stops")
        stop_swing(reg)
        hand = Arrow(p.get_right() + UP * 0.2, reg.pend.get_center() + LEFT * 0.35, color=BLUE_C, buff=0.1, stroke_width=6)
        self.play(GrowArrow(hand), run_time=0.5)
        self.cue("sets the")
        self.play(Indicate(reg.cl, color=ACCENT, scale_factor=1.1))
        self.cue("hangs still")
        timer = title("0:00", 96, RED_C).move_to(RIGHT * 3.3 + DOWN * 0.3)
        self.play(FadeIn(timer, scale=1.2), FadeOut(hand), run_time=0.4)
        tr = ValueTracker(0)
        timer.add_updater(lambda m: m.become(title(f"{int(tr.get_value()) // 60}:{int(tr.get_value()) % 60:02d}", 96, RED_C).move_to(RIGHT * 3.3 + DOWN * 0.3)))
        self.cue("three minutes")
        self.play(tr.animate.set_value(238), run_time=2.6, rate_func=linear)
        timer.clear_updaters()
        self.cue("swing")
        start_swing(reg)
        self.play(timer.animate.set_color(GREEN_C), run_time=0.4)
        self.finish()
        stop_swing(reg)


class Reveal(TimedScene):
    def construct(self):
        cl = clock(1.5, 12, 0).move_to(UP * 0.3)
        self.play(FadeIn(cl, scale=0.8))
        self.cue("new time")
        self.play(turn(cl, -4, 1.0))
        self.cue("noon came")
        self.play(cl.animate.scale(0.7).move_to(LEFT * 2.3 + UP * 0.3))
        a = VGroup(title("12:00", 64, ACCENT)).next_to(cl, DOWN, buff=0.2)
        c2 = clock(1.05, 12, 0).move_to(RIGHT * 2.3 + UP * 0.3)
        b = title("12:00", 64, ACCENT).next_to(c2, DOWN, buff=0.2)
        self.play(FadeIn(a), FadeIn(c2, scale=0.8), FadeIn(b))
        self.cue("twice")
        tw = title("NOON CAME TWICE", 84, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(tw, shift=DOWN * 0.2))
        self.cue("birth")
        tz = title("TIME ZONES", 120, ACCENT).move_to(UP * 0.3)
        self.play(FadeOut(VGroup(cl, a, c2, b, tw)), FadeIn(tz, scale=1.3))
        self.cue("go back")
        rng = np.random.default_rng(4)
        cls = VGroup(*[clock(0.5, 12, int(rng.integers(-20, 21)) % 60 if True else 0) for _ in range(10)]).arrange_in_grid(2, 5, buff=0.35).move_to(DOWN * 0.3)
        self.play(FadeOut(tz), LaggedStart(*[FadeIn(c, scale=0.5) for c in cls], lag_ratio=0.08), run_time=1.2)
        self.cue("own noon")
        own = head("EVERY TOWN, ITS OWN NOON", 64, ACCENT)
        self.play(FadeIn(own))
        self.finish()


class SunTime(TimedScene):
    def construct(self):
        ground = Line(LEFT * 4.4, RIGHT * 4.4, color=MUTED, stroke_width=5).move_to(DOWN * 1.6)
        arc = Arc(radius=3.6, start_angle=PI * 0.92, angle=-PI * 0.84, stroke_color=MUTED, stroke_width=2, stroke_opacity=0.5).move_arc_center_to(DOWN * 1.6)
        s = sun(0.4).move_to(arc.point_from_proportion(0))
        self.play(Create(ground), Create(arc), FadeIn(s))
        self.cue("highest")
        self.play(MoveAlongPath(s, ArcBetweenPoints(arc.point_from_proportion(0), arc.point_from_proportion(0.5), angle=-PI * 0.42)), run_time=1.3)
        nl = pill("NOON", ACCENT, 34).next_to(s, RIGHT, buff=0.4)
        self.play(FadeIn(nl, scale=1.2))
        self.cue("Earth turns")
        self.play(FadeOut(VGroup(arc, nl)), s.animate.scale(0.7).move_to(RIGHT * 3.6 + UP * 2.4))
        towns = VGroup(*[VGroup(Dot(radius=0.13, color=INK), label(n, 24, MUTED)).arrange(DOWN, buff=0.12) for n in ["WEST", "", "", "", "EAST"]])
        towns.arrange(RIGHT, buff=1.55).move_to(DOWN * 1.25)
        for t in towns:
            t[1].next_to(t[0], DOWN, buff=0.12)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in towns], lag_ratio=0.1))
        self.cue("slides west")
        self.play(s.animate.move_to(LEFT * 3.6 + UP * 2.4), run_time=2.0, rate_func=linear)
        self.cue("four minutes")
        four = pill("1°  =  4 MINUTES", ACCENT, 40).move_to(UP * 0.6)
        self.play(FadeIn(four, scale=1.2))
        self.cue("further east")
        e = tclock("EARLIER NOON", 12, 0, 0.6, GREEN_C, 24).next_to(towns[4][0], UP, buff=0.25)
        w = tclock("LATER NOON", 11, 52, 0.6, BLUE_C, 24).next_to(towns[0][0], UP, buff=0.25)
        self.play(four.animate.shift(UP * 1.4).set_opacity(0), FadeIn(e, shift=DOWN * 0.2), FadeIn(w, shift=DOWN * 0.2))
        self.finish()


class TownClock(TimedScene):
    def construct(self):
        dial = VGroup(Circle(radius=1.2, stroke_color=BRASS, stroke_width=5, fill_color=PANEL, fill_opacity=1).stretch(0.45, 1),
                      Polygon([0, 0, 0], [0.9, 0, 0], [0, 0.9, 0], stroke_width=0, fill_color=BRASS, fill_opacity=1))
        dial.move_to(LEFT * 3.3 + DOWN * 0.8)
        shadow = Line(dial[0].get_center(), dial[0].get_center() + LEFT * 1.0 + DOWN * 0.2, stroke_width=8, color="#0A101C")
        s = sun(0.35).move_to(RIGHT * 0.5 + UP * 2.6)
        self.play(FadeIn(dial), FadeIn(s))
        self.cue("sundial")
        self.play(Create(shadow))
        self.play(Rotate(shadow, -0.6, about_point=dial[0].get_center()), s.animate.shift(LEFT * 1.5), run_time=1.5)
        self.cue("church")
        tower = VGroup(Rectangle(width=1.6, height=3.6, stroke_width=0, fill_color="#434C5E", fill_opacity=1),
                       Polygon([-0.95, 0, 0], [0.95, 0, 0], [0, 1.3, 0], stroke_width=0, fill_color=WOOD, fill_opacity=1))
        tower[1].next_to(tower[0], UP, buff=0)
        tower.move_to(RIGHT * 1.2 + DOWN * 0.4)
        tc = clock(0.6, 12, 0).move_to(tower[0].get_top() + DOWN * 0.8)
        self.play(FadeIn(tower, shift=UP * 0.3), FadeIn(tc))
        self.cue("official")
        self.play(Indicate(tc, color=ACCENT))
        self.cue("watches")
        ws = VGroup(*[clock(0.32, 12, m) for m in (55, 5, 58)]).arrange(DOWN, buff=0.25).move_to(RIGHT * 4.0 + DOWN * 0.4)
        self.play(LaggedStart(*[FadeIn(w, shift=LEFT * 0.2) for w in ws], lag_ratio=0.2))
        self.play(*[Rotate(w.mh, _ang_min(-m), about_point=w.f.get_center()) for w, m in zip(ws, (55, 5, 58))], run_time=0.8)
        self.cue("town's time")
        tt = pill("TOWN TIME", ACCENT, 34).to_edge(UP, buff=0.4)
        self.play(FadeIn(tt))
        self.cue("travelled fast")
        walker = person(MUTED, 0.9).move_to(LEFT * 5.6 + DOWN * 2.0)
        self.play(FadeIn(walker))
        self.play(walker.animate.shift(RIGHT * 1.2), run_time=2.0, rate_func=linear)
        self.finish()


class Bristol(TimedScene):
    def construct(self):
        t = head("ENGLAND", 72, MUTED)
        self.play(FadeIn(t))
        self.cue("Bristol")
        bl = tclock("BRISTOL", 11, 50, 1.0, BLUE_C, 30).move_to(LEFT * 3.4 + UP * 0.2)
        self.play(FadeIn(bl, shift=UP * 0.2))
        self.cue("London")
        ln = tclock("LONDON", 12, 0, 1.0, ACCENT, 30).move_to(RIGHT * 3.4 + UP * 0.2)
        ar = DoubleArrow(bl.cl.get_right(), ln.cl.get_left(), color=MUTED, buff=0.3)
        deg = label("≈ 2.5° west", 28, INK, BOLD).next_to(ar, UP, buff=0.15)
        self.play(FadeIn(ln, shift=UP * 0.2), GrowFromCenter(ar), FadeIn(deg))
        self.cue("ten minutes")
        tm = pill("10 MINUTES BEHIND", RED_C, 30, INK).next_to(ar, DOWN, buff=0.2)
        self.play(FadeIn(tm, scale=1.2), Indicate(bl.cl.mh, color=RED_C))
        self.cue("Plymouth")
        pm = pill("PLYMOUTH  ≈ 16½ MIN BEHIND", PANEL, 28, INK).move_to(DOWN * 2.0)
        self.play(FadeIn(pm, shift=UP * 0.2))
        self.cue("nobody")
        self.play(FadeOut(VGroup(tm, deg, pm)))
        self.cue("coach")
        road = Line(LEFT * 4.5, RIGHT * 4.5, color=WOOD, stroke_width=8).move_to(DOWN * 2.1)
        coach = VGroup(RoundedRectangle(corner_radius=0.1, width=1.2, height=0.6, stroke_width=0, fill_color=WOOD, fill_opacity=1),
                       *[Circle(radius=0.18, stroke_color=INK, stroke_width=3).shift(DOWN * 0.35 + RIGHT * x) for x in (-0.4, 0.4)])
        coach.next_to(road, UP, buff=0.05).set_x(-3.8)
        self.play(Create(road), FadeIn(coach))
        self.play(coach.animate.set_x(-1.0), run_time=3.0, rate_func=linear)
        self.cue("dust")
        rng = np.random.default_rng(1)
        dust = VGroup(*[Dot(radius=0.05, color=MUTED).move_to(coach.get_left() + [rng.uniform(-0.8, 0), rng.uniform(-0.3, 0.2), 0]) for _ in range(14)])
        self.play(FadeIn(dust, lag_ratio=0.1), coach.animate.set_x(0.6), run_time=1.5, rate_func=linear)
        self.play(FadeOut(dust))
        self.finish()


class Trains(TimedScene):
    def construct(self):
        r = rail(-5, 5, -2.0)
        tr = train(RED_C, 0.9).next_to(r[0], UP, buff=0.06).set_x(-6.2)
        self.play(Create(r))
        self.cue("railways")
        self.play(tr.animate.set_x(6.2), run_time=1.6, rate_func=smooth)
        self.cue("station")
        sts = VGroup(station("TOWN A", 12, 0), station("TOWN B", 12, 7, BLUE_C), station("TOWN C", 12, 15, GREEN_C)).arrange(RIGHT, buff=0.9).move_to(UP * 0.7)
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.2) for s in sts], lag_ratio=0.25))
        self.cue("Timetables")
        tt = timetable(["DEP  12:00  ?", "ARR  12:40  ?", "WHOSE TIME?"], 4.6).move_to(UP * 0.5)
        self.play(FadeOut(sts), FadeIn(tt, shift=UP * 0.2))
        self.cue("missed")
        p = person(INK, 1.1).move_to(LEFT * 3.6 + DOWN * 0.7)
        self.play(FadeIn(p), tt.animate.shift(RIGHT * 1.2))
        tr.set_x(-6.5)
        self.play(tr.animate.set_x(6.5), run_time=1.0)
        self.play(FadeIn(cross(1.4).next_to(p, UP, buff=0.1)))
        self.cue("single track")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not r])
        a = train(BLUE_C, 0.9).next_to(r[0], UP, buff=0.06).set_x(-4.2)
        b = train(GREEN_C, 0.9).flip().next_to(r[0], UP, buff=0.06).set_x(4.2)
        ca = tclock("12:00", 12, 0, 0.55, BLUE_C, 26).next_to(a, UP, buff=0.4)
        cb = tclock("11:50", 11, 50, 0.55, GREEN_C, 26).next_to(b, UP, buff=0.4)
        self.play(FadeIn(a), FadeIn(b), FadeIn(ca), FadeIn(cb))
        self.cue("head on")
        self.play(a.animate.set_x(-1.3), b.animate.set_x(1.3), ca.animate.set_x(-1.3), cb.animate.set_x(1.3), run_time=1.4, rate_func=rush_into)
        flash = Star(8, outer_radius=1.0, inner_radius=0.45, stroke_width=0, fill_color=RED_C, fill_opacity=1).move_to(DOWN * 1.3)
        self.play(FadeIn(flash, scale=0.3), run_time=0.3)
        self.finish()


class GreatWestern(TimedScene):
    def construct(self):
        t = head("BRITAIN FIXES IT", 80, ACCENT)
        self.play(FadeIn(t))
        self.cue("November")
        pl = pill("NOVEMBER 1840  ·  GREAT WESTERN RAILWAY", PANEL, 28, INK).next_to(t, DOWN, buff=0.3)
        r = rail(-5.5, 5.5, -2.0)
        tr = train(GREEN_C, 0.9).next_to(r[0], UP, buff=0.06).set_x(-6.0)
        self.play(FadeIn(pl), Create(r))
        self.play(tr.animate.set_x(-2.5), run_time=1.2)
        self.cue("London time")
        lc = tclock("LONDON TIME", 12, 0, 0.9, ACCENT, 30).move_to(RIGHT * 2.6 + DOWN * 0.1)
        self.play(FadeIn(lc, scale=0.8))
        self.cue("Henry")
        self.play(FadeOut(VGroup(pl, lc, tr)))
        hb = VGroup(person(BLUE_C, 1.4), label("Henry Booth, 1845", 30, BLUE_C, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 2.8 + DOWN * 0.2)
        self.play(FadeIn(hb, shift=UP * 0.2))
        self.cue("uniform")
        un = card([("To Parliament:", 26, MUTED, NORMAL), ("ONE UNIFORM TIME", 36, ACCENT, BOLD)], 4.6).move_to(RIGHT * 2.0 + DOWN * 0.2)
        self.play(FadeIn(un, shift=LEFT * 0.2))
        self.cue("Clearing")
        self.play(FadeOut(VGroup(hb, un)))
        sts = VGroup(*[station(n, 11 if m > 30 else 12, m) for n, m in [("STATION", 50), ("STATION", 7), ("STATION", 56), ("STATION", 12)]]).arrange(RIGHT, buff=0.4).move_to(UP * 0.3)
        fit(sts, 9.0)
        cc = pill("1847  ·  RAILWAY CLEARING HOUSE", PANEL, 28, INK).next_to(t, DOWN, buff=0.3)
        self.play(FadeIn(cc), LaggedStart(*[FadeIn(s) for s in sts], lag_ratio=0.15))
        self.cue("Greenwich time")
        self.play(*[turn(s.cl, -m if m < 30 else 60 - m, 1.0) for s, m in zip(sts, (50, 7, 56, 12))])
        g = pill("GREENWICH TIME", GREEN_C, 34).next_to(sts, DOWN, buff=0.35)
        self.play(FadeIn(g, scale=1.2))
        self.finish()


class TwoHands(TimedScene):
    def construct(self):
        t = head("THE BRISTOL EXCHANGE CLOCK", 64, MUTED)
        self.play(FadeIn(t))
        cl = clock(1.7, 12, 0, hand=ACCENT).move_to(DOWN * 0.4)
        self.play(FadeIn(cl, scale=0.8))
        self.cue("second minute hand")
        m2 = Line(ORIGIN, UP * 1.7 * 0.74, stroke_width=8, color=BLUE_C).move_to(cl.f.get_center(), aligned_edge=DOWN)
        m2.rotate(0, about_point=cl.f.get_center())
        self.play(Create(m2))
        self.play(Rotate(m2, _ang_min(-10), about_point=cl.f.get_center()), run_time=1.0)
        self.cue("one for Bristol")
        lb = label("BRISTOL", 30, BLUE_C, BOLD).move_to(LEFT * 3.4 + UP * 0.6)
        self.play(FadeIn(lb), Indicate(m2, color=BLUE_C))
        self.cue("one for London")
        ll = label("LONDON", 30, ACCENT, BOLD).move_to(RIGHT * 3.4 + UP * 0.6)
        self.play(FadeIn(ll), Indicate(cl.mh, color=ACCENT))
        self.cue("almost every")
        self.play(FadeOut(VGroup(cl, m2, lb, ll)))
        dots = VGroup(*[Dot(radius=0.12, color=MUTED) for _ in range(40)]).arrange_in_grid(4, 10, buff=0.4).move_to(DOWN * 0.2)
        self.play(FadeIn(dots))
        self.play(LaggedStart(*[d.animate.set_color(GREEN_C) for d in dots[:39]], lag_ratio=0.03), run_time=1.4)
        self.cue("legal time")
        law = card([("1880", 54, ACCENT, BOLD), ("Greenwich Mean Time becomes", 30, INK, NORMAL), ("the legal time of Great Britain", 30, INK, NORMAL)], 6.4)
        law.move_to(DOWN * 0.2)
        self.play(FadeOut(dots), FadeIn(law, shift=UP * 0.2))
        self.finish()


class America(TimedScene):
    def construct(self):
        t = head("AMERICA", 90, ACCENT)
        self.play(FadeIn(t))
        land = RoundedRectangle(corner_radius=0.6, width=8.6, height=3.4, stroke_color=MUTED, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(DOWN * 0.5)
        self.play(FadeIn(land))
        self.cue("four hours")
        w = label("WEST", 26, MUTED, BOLD).next_to(land, LEFT, buff=-0.9).shift(UP * 1.3)
        e = label("EAST", 26, MUTED, BOLD).next_to(land, RIGHT, buff=-0.9).shift(UP * 1.3)
        ar = DoubleArrow(land.get_left() + RIGHT * 0.3, land.get_right() + LEFT * 0.3, color=ACCENT, buff=0).move_to(land.get_center() + UP * 0.6)
        ht = label("≈ 4 HOURS OF SUN TIME", 34, ACCENT, BOLD).next_to(ar, DOWN, buff=0.15)
        self.play(FadeIn(w), FadeIn(e), GrowFromCenter(ar), FadeIn(ht))
        self.cue("Thousands")
        rng = np.random.default_rng(5)
        pts = VGroup(*[Dot(radius=0.05, color=INK).move_to(land.get_center() + [rng.uniform(-4.0, 4.0), rng.uniform(-1.5, 1.5), 0]) for _ in range(160)])
        self.play(FadeOut(ar), FadeOut(ht), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.01), run_time=1.3)
        self.cue("dozens")
        lines = VGroup(*[polyline([land.get_center() + [x0, y0, 0], land.get_center() + [x1, y1, 0], land.get_center() + [x2, y2, 0]], c, 4)
                         for (x0, y0, x1, y1, x2, y2), c in zip([(-4, 1, -1, 0.3, 4, 0.8), (-4, -1, 0, -0.5, 4, -1.2), (-3, 1.5, 1, -0.2, 3.8, 0.0), (-4, 0, 2, 1.3, 4, 1.4)],
                                                               [RED_C, BLUE_C, GREEN_C, PURPLE_C])])
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.2), run_time=1.2)
        self.cue("Boston")
        self.play(FadeOut(lines), FadeOut(w), FadeOut(e), pts.animate.set_opacity(0.3))
        bos = VGroup(Dot(radius=0.14, color=ACCENT), label("BOSTON", 24, ACCENT, BOLD)).arrange(DOWN, buff=0.1).move_to(land.get_right() + LEFT * 0.8 + UP * 0.6)
        wc = VGroup(Dot(radius=0.14, color=ACCENT), label("WEST COAST", 24, ACCENT, BOLD)).arrange(DOWN, buff=0.1).move_to(land.get_left() + RIGHT * 1.1 + UP * 0.6)
        self.play(FadeIn(bos), FadeIn(wc))
        tr = ValueTracker(0)
        n = always_redraw(lambda: title(f"{int(tr.get_value())} TIMES", 72, INK).move_to(land.get_center() + DOWN * 0.8))
        path = Line(bos[0].get_center(), wc[0].get_center(), color=ACCENT, stroke_width=6)
        self.add(n)
        self.play(Create(path), tr.animate.set_value(20), run_time=2.4, rate_func=linear)
        self.finish()


class Clocks(TimedScene):
    def construct(self):
        rows = VGroup()
        for name, n, c in [("MICHIGAN", 27, BLUE_C), ("ILLINOIS", 27, GREEN_C), ("INDIANA", 23, PURPLE_C)]:
            nm = label(name, 30, c, BOLD)
            num = title(str(n), 64, c)
            cl = VGroup(*[clock(0.15, 12, (i * 7) % 60, hand=c) for i in range(n)]).arrange_in_grid(3, 9, buff=0.06)
            row = VGroup(nm, num, cl).arrange(RIGHT, buff=0.3)
            rows.add(row)
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(UP * 0.4)
        fit(rows, 9.0)
        self.cue("Michigan")
        self.play(FadeIn(rows[0], shift=RIGHT * 0.3))
        self.cue("Illinois")
        self.play(FadeIn(rows[1], shift=RIGHT * 0.3))
        self.cue("Indiana")
        self.play(FadeIn(rows[2], shift=RIGHT * 0.3))
        self.cue("whose time")
        tt = timetable(["TRAINS RUN ON", "______ TIME"], 4.0, "NOTICE").move_to(DOWN * 0.4)
        self.play(rows.animate.set_opacity(0.2), FadeIn(tt, shift=UP * 0.2))
        self.cue("sums")
        s = title("+ ? MIN", 64, ACCENT).next_to(tt, RIGHT, buff=0.3)
        self.play(FadeIn(s, scale=1.2))
        self.finish()


class Fleming(TimedScene):
    def construct(self):
        f = VGroup(person(GREEN_C, 1.7), label("Sandford Fleming", 30, GREEN_C, BOLD), label("railway engineer, Canada", 24, MUTED)).arrange(DOWN, buff=0.15)
        f.move_to(LEFT * 3.0 + DOWN * 0.2)
        yr = pill("1876  ·  IRELAND", ACCENT, 32).to_edge(UP, buff=0.5)
        self.play(FadeIn(yr), FadeIn(f, shift=UP * 0.2))
        self.cue("missed")
        r = rail(-0.5, 4.6, -2.1)
        tr = train(RED_C, 0.8).next_to(r[0], UP, buff=0.06).set_x(1.8)
        self.play(Create(r), FadeIn(tr))
        self.play(tr.animate.set_x(6.5), run_time=1.0)
        self.cue("printed")
        tt = timetable(["TRAIN DEPARTS", "   P.M."], 3.4).move_to(RIGHT * 2.2 + UP * 0.4)
        self.play(FadeIn(tt, shift=UP * 0.2))
        self.cue("instead")
        x = cross(1.3).move_to(tt.rows[1])
        am = label("A.M.", 40, GREEN_C, BOLD).next_to(tt, DOWN, buff=0.2)
        self.play(FadeIn(x), FadeIn(am, scale=1.3))
        self.cue("campaigning")
        self.play(FadeOut(VGroup(tt, x, am, r, f, yr)))
        g = globe(1.8, 6).move_to(UP * 0.1)
        self.play(FadeIn(g, scale=0.8))
        self.cue("whole world")
        self.play(Rotate(g, 0.2), run_time=0.8)
        self.cue("twenty-four")
        z = title("24 ZONES", 96, ACCENT).next_to(g, DOWN, buff=0.15)
        self.play(g.animate.shift(UP * 0.4), FadeIn(z, scale=1.3))
        self.finish()


class CosmicTime(TimedScene):
    def construct(self):
        f = Circle(radius=1.6, stroke_color=INK, stroke_width=5, fill_color=PANEL, fill_opacity=1).move_to(LEFT * 2.6 + DOWN * 0.2)
        nums = VGroup(*[label(str(i), 20 if i % 6 else 26, INK if i % 6 else ACCENT, BOLD).move_to(f.get_center() + 1.32 * np.array([np.sin(i * TAU / 24), np.cos(i * TAU / 24), 0])) for i in range(24)])
        hand = Line(f.get_center(), f.get_center() + UP * 1.0, color=ACCENT, stroke_width=6)
        ct = label("COSMIC TIME", 32, ACCENT, BOLD).next_to(f, DOWN, buff=0.25)
        self.play(FadeIn(f), FadeIn(nums), Create(hand))
        self.cue("cosmic")
        self.play(FadeIn(ct), Rotate(hand, -TAU / 3, about_point=f.get_center()), run_time=1.2)
        self.cue("local zones")
        g = globe(1.5, 12).move_to(RIGHT * 2.6 + DOWN * 0.2)
        self.play(FadeIn(g, scale=0.8))
        self.cue("fifteen degrees")
        w = pill("15° = 1 HOUR", ACCENT, 30).next_to(g, DOWN, buff=0.25)
        self.play(FadeIn(w, scale=1.2))
        self.cue("watch")
        self.play(FadeOut(VGroup(f, nums, hand, ct, g, w)))
        watch = VGroup(Circle(radius=1.4, stroke_color=BRASS, stroke_width=8, fill_color=PAPER, fill_opacity=1),
                       Circle(radius=1.0, stroke_color=PAPER_INK, stroke_width=2),
                       label("24", 22, RED_C, BOLD).shift(UP * 1.2), label("12", 22, PAPER_INK, BOLD).shift(UP * 0.8),
                       Line(ORIGIN, UP * 0.65, color=PAPER_INK, stroke_width=6).rotate(-0.8, about_point=ORIGIN),
                       Line(ORIGIN, UP * 1.15, color=RED_C, stroke_width=4).rotate(-2.0, about_point=ORIGIN))
        crown = RoundedRectangle(corner_radius=0.05, width=0.3, height=0.3, stroke_width=0, fill_color=BRASS, fill_opacity=1).next_to(watch, UP, buff=0)
        wt = VGroup(watch, crown).move_to(LEFT * 1.8 + DOWN * 0.1)
        wl = label("two dials: local + cosmic", 28, MUTED).next_to(wt, DOWN, buff=0.2)
        self.play(FadeIn(wt, scale=0.8), FadeIn(wl))
        self.cue("Charles")
        d = VGroup(person(BLUE_C, 1.4), label("Charles Dowd", 28, BLUE_C, BOLD), label("school principal", 24, MUTED)).arrange(DOWN, buff=0.12).move_to(RIGHT * 2.8 + DOWN * 0.1)
        self.play(FadeIn(d, shift=LEFT * 0.2))
        self.cue("around")
        p = pill("≈ 1870", PANEL, 30, INK).next_to(d, UP, buff=0.25)
        self.play(FadeIn(p))
        self.finish()


class Allen(TimedScene):
    def construct(self):
        r = rail(-5.5, 5.5, -2.2)
        tr = train(RED_C, 0.8).next_to(r[0], UP, buff=0.06).set_x(-6.0)
        self.play(Create(r), tr.animate.set_x(-3.4))
        self.cue("governments")
        gov = VGroup(Rectangle(width=2.2, height=1.0, stroke_width=0, fill_color=STEEL, fill_opacity=1),
                     *[Rectangle(width=0.2, height=0.9, stroke_width=0, fill_color=INK, fill_opacity=0.8).shift(RIGHT * x) for x in (-0.7, -0.25, 0.25, 0.7)])
        gov[1:].next_to(gov[0], UP, buff=0)
        gov.add(Polygon([-1.2, 0, 0], [1.2, 0, 0], [0, 0.6, 0], stroke_width=0, fill_color=STEEL, fill_opacity=1).next_to(gov[1:], UP, buff=0))
        gov.move_to(RIGHT * 3.0 + UP * 0.6)
        self.play(FadeIn(gov))
        self.play(tr.animate.set_x(6.5), FadeOut(gov), run_time=1.2)
        self.cue("General")
        t = head("GENERAL TIME CONVENTION", 66, ACCENT)
        self.play(FadeIn(t))
        self.cue("William")
        a = VGroup(person(ACCENT, 1.6), label("William F. Allen", 30, ACCENT, BOLD), label("secretary", 24, MUTED)).arrange(DOWN, buff=0.15).move_to(LEFT * 3.0 + DOWN * 0.1)
        self.play(FadeIn(a, shift=UP * 0.2))
        self.cue("plan")
        doc = timetable(["ZONE 1  →  1 HOUR", "ZONE 2  →  1 HOUR", "ZONE 3  →  1 HOUR"], 4.0, "THE PLAN").move_to(RIGHT * 2.2 + DOWN * 0.1)
        self.play(FadeIn(doc, shift=UP * 0.2))
        self.cue("Chicago")
        c = pill("CHICAGO  ·  OCTOBER 1883", PANEL, 28, INK).next_to(t, DOWN, buff=0.25)
        self.play(FadeIn(c))
        self.cue("voted")
        tk = tick(1.6).next_to(doc, RIGHT, buff=-0.6).shift(UP * 0.3)
        self.play(Create(tk))
        self.cue("would start")
        d = pill("START: NOVEMBER 18", GREEN_C, 34).next_to(doc, DOWN, buff=0.3)
        fit(d, 8)
        self.play(FadeIn(d, scale=1.2))
        self.finish()


class HowZones(TimedScene):
    def construct(self):
        t = head("HOW IT WORKS", 80, ACCENT)
        self.play(FadeIn(t))
        g = globe(1.6, 6).move_to(LEFT * 2.8 + DOWN * 0.3)
        self.play(FadeIn(g))
        self.cue("three hundred")
        a = title("360°", 80, INK).move_to(RIGHT * 2.0 + UP * 1.0)
        self.play(Rotate(g, TAU / 6), FadeIn(a), run_time=1.0)
        self.cue("twenty-four hours")
        b = title("÷ 24 h", 70, INK).next_to(a, DOWN, buff=0.2)
        self.play(FadeIn(b))
        self.cue("fifteen degrees every")
        c = title("= 15° / HOUR", 70, ACCENT).next_to(b, DOWN, buff=0.2)
        fit(c, 5.0)
        self.play(FadeIn(c, scale=1.2))
        self.cue("pick a line")
        self.play(FadeOut(VGroup(g, a, b, c)))
        bands, centres = zone_strip(5, 8.6, 2.6, -0.5)
        self.play(FadeIn(bands), LaggedStart(*[Create(cc) for cc in centres], lag_ratio=0.15))
        self.cue("everyone near")
        rng = np.random.default_rng(3)
        dots = VGroup(*[Dot(radius=0.07, color=INK).move_to([rng.uniform(-4.2, 4.2), rng.uniform(-1.6, 0.6), 0]) for _ in range(40)])
        self.play(FadeIn(dots))
        bw = 8.6 / 5
        self.play(*[d.animate.set_color(ACCENT) for d in dots], run_time=0.6)
        self.cue("one hour apart")
        cls = VGroup(*[tclock(f"{h}:00", h, 0, 0.42, ACCENT, 24) for h in (8, 9, 10, 11, 12)])
        for cl, cc in zip(cls, centres):
            cl.move_to([cc.get_x(), 1.55, 0])
        self.play(FadeOut(t), LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in cls], lag_ratio=0.15), run_time=1.2)
        self.finish()


class Meridians(TimedScene):
    def construct(self):
        bands, centres = zone_strip(5, 9.6, 3.0, -0.6)
        names = ["PACIFIC", "MOUNTAIN", "CENTRAL", "EASTERN", "E. CANADA"]
        degs = ["120°W", "105°W", "90°W", "75°W", "60°W"]
        self.play(FadeIn(bands))
        tops = VGroup()
        for b, n, d in zip(bands, names, degs):
            tops.add(VGroup(label(n, 22, INK, BOLD), label(d, 24, ACCENT, BOLD)).arrange(DOWN, buff=0.08).move_to([b.get_x(), 1.45, 0]))
        order = [3, 2, 1, 0]
        cues = ["seventy-five", "ninety", "hundred", "twenty"]
        for i, cw in zip(order, cues):
            self.cue(cw)
            self.play(Create(centres[i]), FadeIn(tops[i][1]), run_time=0.5)
        self.cue("Eastern")
        self.play(LaggedStart(*[FadeIn(tops[i][0]) for i in order], lag_ratio=0.2), run_time=1.2)
        self.cue("eastern Canada")
        self.play(Create(centres[4]), FadeIn(tops[4]))
        self.cue("borders bent")
        borders = VGroup()
        bw = 9.6 / 5
        rng = np.random.default_rng(9)
        for i in range(1, 5):
            x = -4.8 + bw * i
            ys = np.linspace(0.9, -2.1, 8)
            borders.add(polyline([[x + rng.uniform(-0.3, 0.3), y, 0] for y in ys], RED_C, 5))
        self.play(LaggedStart(*[Create(b) for b in borders], lag_ratio=0.2), run_time=1.4)
        self.cue("junctions")
        j = VGroup(*[Dot(b.get_points()[len(b.get_points()) // 2], radius=0.12, color=INK) for b in borders])
        self.play(FadeIn(j, scale=1.5))
        self.finish()


class TwoNoons(TimedScene):
    def construct(self):
        ln = DashedLine(UP * 2.2, DOWN * 2.4, color=ACCENT, stroke_width=4).move_to(LEFT * 1.0 + DOWN * 0.1)
        lt = label("75°W", 30, ACCENT, BOLD).next_to(ln, UP, buff=0.1)
        ny = VGroup(Dot(radius=0.16, color=INK), label("NEW YORK", 26, INK, BOLD)).arrange(DOWN, buff=0.1).move_to(LEFT * 0.4 + DOWN * 0.2)
        self.play(Create(ln), FadeIn(lt), FadeIn(ny))
        self.cue("four minutes")
        old = tclock("OLD", 12, 0, 0.75, MUTED, 26).move_to(RIGHT * 2.2 + UP * 0.6)
        new = tclock("NEW", 11, 56, 0.75, ACCENT, 26).move_to(RIGHT * 3.8 + UP * 0.6)
        mm = pill("−4 MIN", RED_C, 28, INK).next_to(VGroup(old, new), DOWN, buff=0.2)
        self.play(FadeIn(old), FadeIn(new), FadeIn(mm))
        self.cue("church bells")
        self.play(FadeOut(VGroup(ln, lt, ny, old, new, mm)))
        b = bell(1.4).move_to(LEFT * 2.6 + UP * 0.5)
        o = label("12:00  OLD TIME", 30, MUTED, BOLD).next_to(b, DOWN, buff=0.4)
        rg = rings(b.get_center())
        self.play(FadeIn(b), FadeIn(o))
        self.play(FadeIn(rg), Wiggle(b), run_time=0.8)
        self.play(FadeOut(rg))
        self.cue("rang again")
        self.play(FadeIn(rg), Wiggle(b), run_time=0.8)
        self.play(FadeOut(rg))
        self.cue("ball dropped")
        wu = wu_building(0.7).move_to(RIGHT * 2.6 + DOWN * 0.3)
        self.play(FadeIn(wu))
        self.play(wu.ball.animate.move_to(wu.staff.get_start() + UP * 0.15), run_time=0.7, rate_func=rush_into)
        n = label("12:00  NEW TIME", 30, ACCENT, BOLD).next_to(wu, DOWN, buff=0.15)
        self.play(FadeIn(n))
        self.cue("Noon, again")
        na = title("NOON, AGAIN", 96, ACCENT).to_edge(UP, buff=0.35)
        self.play(FadeIn(na, scale=1.3))
        self.finish()


class Newspaper(TimedScene):
    def construct(self):
        paper = Rectangle(width=3.4, height=4.4, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to(LEFT * 3.2 + DOWN * 0.3)
        hd = Text("NEWSPAPER · 1883", font=TITLE_FONT, font_size=34, color=PAPER_INK).move_to(paper).align_to(paper, UP).shift(DOWN * 0.25)
        cols = VGroup(*[Line(LEFT * 1.3, RIGHT * 1.3, stroke_width=4, color=MUTED).move_to(paper).shift(UP * (0.9 - 0.32 * i)) for i in range(9)])
        self.play(FadeIn(paper, shift=UP * 0.2), FadeIn(hd))
        self.play(LaggedStart(*[Create(c) for c in cols], lag_ratio=0.08), run_time=1.0)
        self.cue("superintendent")
        rows = VGroup()
        for t, txt, c in [("9:00", "Hamblet stops the clock", BLUE_C), ("10:00", "New York Central switches", GREEN_C), ("12:00", "Time ball falls: new noon", ACCENT)]:
            rows.add(VGroup(title(t, 52, c), label(txt, 28, INK, BOLD)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 1.9 + DOWN * 0.2)
        fit(rows, 5.8)
        self.cue("nine")
        self.play(FadeIn(rows[0], shift=LEFT * 0.2))
        self.cue("ten")
        self.play(FadeIn(rows[1], shift=LEFT * 0.2))
        self.cue("twelve")
        self.play(FadeIn(rows[2], shift=LEFT * 0.2))
        self.cue("ships")
        boat = VGroup(Polygon([-0.8, 0, 0], [0.8, 0, 0], [0.55, -0.35, 0], [-0.55, -0.35, 0], stroke_width=0, fill_color=INK, fill_opacity=1),
                      Line(ORIGIN, UP * 1.0, stroke_width=4, color=INK),
                      Polygon([0.05, 0.95, 0], [0.05, 0.15, 0], [0.65, 0.15, 0], stroke_width=0, fill_color=ACCENT, fill_opacity=1))
        boat.move_to(RIGHT * 1.9 + DOWN * 2.1)
        self.play(FadeIn(boat, shift=RIGHT * 0.4))
        self.finish()


class Telegraph(TimedScene):
    def construct(self):
        poles = VGroup(*[VGroup(Line(DOWN * 1.6, UP * 1.0, color=WOOD, stroke_width=8), Line(LEFT * 0.4, RIGHT * 0.4, color=WOOD, stroke_width=6).shift(UP * 0.85)).move_to([x, -0.6, 0]) for x in np.linspace(-4.5, 4.5, 5)])
        wire = Line([-5.2, 0.6, 0], [5.2, 0.6, 0], color=MUTED, stroke_width=3)
        self.play(FadeIn(poles), Create(wire))
        self.cue("telegraph")
        for _ in range(2):
            p = Dot([-5.2, 0.6, 0], radius=0.14, color=ACCENT)
            self.play(p.animate.move_to([5.2, 0.6, 0]), run_time=0.9, rate_func=linear)
            self.remove(p)
        self.cue("Naval")
        o1 = pill("U.S. NAVAL OBSERVATORY · WASHINGTON", PANEL, 26, INK).move_to(UP * 2.6)
        self.play(FadeIn(o1, shift=DOWN * 0.2))
        self.cue("Allegheny")
        o2 = pill("ALLEGHENY OBSERVATORY · PITTSBURGH", PANEL, 26, INK).next_to(o1, DOWN, buff=0.2)
        self.play(FadeIn(o2, shift=DOWN * 0.2))
        self.cue("signal")
        p = Dot([-5.2, 0.6, 0], radius=0.18, color=GREEN_C)
        self.play(p.animate.move_to([5.2, 0.6, 0]), run_time=1.0, rate_func=linear)
        self.remove(p)
        self.cue("Boston")
        self.play(FadeOut(VGroup(poles, wire, o1, o2)))
        bt = pill("BOSTON", ACCENT, 34).to_edge(UP, buff=0.5)
        st = Line(DOWN * 1.2, UP * 1.2, color=INK, stroke_width=5).move_to(LEFT * 2.0 + DOWN * 0.2)
        ball = Circle(radius=0.3, stroke_width=0, fill_color="#C87533", fill_opacity=1).move_to(st.get_end())
        b = bell(1.2).move_to(RIGHT * 2.2 + DOWN * 0.1)
        self.play(FadeIn(bt), Create(st), FadeIn(ball), FadeIn(b))
        self.cue("dropped")
        self.play(ball.animate.move_to(st.get_start() + UP * 0.3), run_time=0.6, rate_func=rush_into)
        self.cue("fire alarm")
        rg = rings(b.get_center(), RED_C)
        self.play(FadeIn(rg), Wiggle(b))
        self.finish()


class NotALaw(TimedScene):
    def construct(self):
        t = head("NOT A LAW", 96, RED_C)
        self.play(FadeIn(t, scale=1.2))
        self.cue("railroads' decision")
        r = rail(-4.5, 4.5, -1.8)
        tr = train(RED_C, 0.9).next_to(r[0], UP, buff=0.06).set_x(-5.5)
        self.play(Create(r), tr.animate.set_x(0))
        self.cue("Some towns")
        cls = VGroup(*[clock(0.5, 12, m) for m in (0, 9, 55, 4)]).arrange(RIGHT, buff=0.5).move_to(UP * 0.8)
        self.play(LaggedStart(*[FadeIn(c) for c in cls], lag_ratio=0.15))
        self.cue("official")
        self.play(FadeOut(VGroup(cls, tr, r, t)))
        law = card([("1918", 60, ACCENT, BOLD), ("STANDARD TIME ACT", 40, INK, BOLD), ("time zones become U.S. law", 28, MUTED, NORMAL)], 6.0)
        law.move_to(UP * 0.5)
        self.play(FadeIn(law, shift=UP * 0.2))
        self.cue("daylight")
        d = VGroup(sun(0.35), label("+ daylight saving time", 32, ACCENT, BOLD)).arrange(RIGHT, buff=0.4).next_to(law, DOWN, buff=0.4)
        self.play(FadeIn(d, shift=UP * 0.2))
        self.finish()


class Meridian(TimedScene):
    def construct(self):
        t = head("WASHINGTON · OCTOBER 1884", 64, ACCENT)
        self.play(FadeIn(t))
        self.cue("twenty-six")
        ds = VGroup(*[person(INK, 0.5) for _ in range(26)]).arrange_in_grid(2, 13, buff=0.18).move_to(UP * 1.2)
        fit(ds, 8.6)
        n = label("26 COUNTRIES", 30, INK, BOLD).next_to(ds, DOWN, buff=0.15)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in ds], lag_ratio=0.03), FadeIn(n), run_time=1.0)
        self.cue("Greenwich")
        g = globe(1.3, 6).move_to(LEFT * 2.4 + DOWN * 1.2)
        pm = Line(g.get_top(), g.get_bottom(), color=ACCENT, stroke_width=7)
        gl = label("GREENWICH  0°", 26, ACCENT, BOLD).next_to(g, RIGHT, buff=0.3).shift(UP * 0.6)
        self.play(FadeIn(g), Create(pm), FadeIn(gl))
        self.cue("twenty-two")
        v = VGroup(title("22", 80, GREEN_C), title("–", 80, MUTED), title("1", 80, RED_C)).arrange(RIGHT, buff=0.3).next_to(gl, DOWN, buff=0.2)
        self.play(FadeIn(v, scale=1.3))
        self.cue("Many people")
        self.play(FadeOut(VGroup(ds, n, g, pm, gl, v)))
        q = VGroup(label("“It created the world's", 40, INK, BOLD), label("time zones.”", 40, INK, BOLD)).arrange(DOWN, buff=0.15).move_to(UP * 0.4)
        self.play(FadeIn(q))
        self.cue("didn't")
        x = cross(3.0).move_to(q)
        my = pill("MYTH", RED_C, 40, INK).next_to(q, DOWN, buff=0.4)
        self.play(FadeIn(x), FadeIn(my, scale=1.3))
        self.cue("one by one")
        self.play(FadeOut(VGroup(q, x, my)))
        cls = VGroup(*[clock(0.42, 12, 0, hand=MUTED) for _ in range(8)]).arrange_in_grid(2, 4, buff=0.4).move_to(DOWN * 0.3)
        self.play(FadeIn(cls))
        self.cue("decades")
        self.play(LaggedStart(*[c.mh.animate.set_color(GREEN_C) for c in cls], lag_ratio=0.25), LaggedStart(*[c.f.animate.set_stroke(GREEN_C) for c in cls], lag_ratio=0.25), run_time=2.0)
        self.finish()


class Votes(TimedScene):
    def construct(self):
        t = head("THE VOTE ON GREENWICH", 72, MUTED)
        self.play(FadeIn(t))
        rows = VGroup()
        for name, n, c, who in [("YES", 22, GREEN_C, ""), ("NO", 1, RED_C, "San Domingo"), ("ABSTAINED", 2, MUTED, "France, Brazil")]:
            nm = label(name, 30, c, BOLD)
            bar = Rectangle(width=0.25 * n, height=0.5, stroke_width=0, fill_color=c, fill_opacity=1)
            nn = title(str(n), 48, c)
            rows.add(VGroup(nm, bar, nn, label(who, 26, INK)))
        for r in rows:
            r[0].move_to([-3.4, 0, 0], aligned_edge=RIGHT)
            r[1].move_to([-3.1, 0, 0], aligned_edge=LEFT)
            r[2].next_to(r[1], RIGHT, buff=0.2)
            r[3].next_to(r[2], RIGHT, buff=0.3)
        for i, r in enumerate(rows):
            r.shift(UP * (1.0 - i * 1.1))
        self.play(FadeIn(rows[0][:3]))
        self.cue("San Domingo")
        self.play(FadeIn(rows[1]))
        self.cue("Dominican")
        dr = label("(today the Dominican Republic)", 24, MUTED).next_to(rows[1][3], DOWN, buff=0.05).align_to(rows[1][3], LEFT)
        self.play(FadeIn(dr))
        self.cue("France")
        self.play(FadeIn(rows[2]))
        self.cue("local time")
        p = pill("EACH COUNTRY MAY KEEP ITS OWN LOCAL TIME", ACCENT, 28).move_to(DOWN * 2.1)
        fit(p, 8.8)
        self.play(FadeIn(p, shift=UP * 0.2))
        self.finish()


class India(TimedScene):
    def construct(self):
        t = head("INDIA", 90, ACCENT)
        self.play(FadeIn(t))
        ist = tclock("INDIAN STANDARD TIME", 5, 30, 1.0, ACCENT, 28, "GMT + 5:30").move_to(UP * 0.0)
        self.cue("Standard")
        self.play(FadeIn(ist, scale=0.8))
        self.cue("January")
        d = pill("1 JANUARY 1906", GREEN_C, 30).next_to(t, DOWN, buff=0.2)
        self.play(FadeIn(d))
        self.cue("Mirzapur")
        mz = VGroup(label("82.5° E", 40, ACCENT, BOLD), label("near Mirzapur,", 28, INK), label("Uttar Pradesh", 28, INK)).arrange(DOWN, buff=0.1).move_to(RIGHT * 3.4 + DOWN * 0.1)
        self.play(FadeIn(mz, shift=LEFT * 0.2))
        self.cue("Calcutta")
        self.play(FadeOut(mz), ist.animate.scale(0.75).move_to(LEFT * 3.4 + DOWN * 0.2))
        c = tclock("CALCUTTA TIME", 5, 53, 0.75, BLUE_C, 26, "until 1948").move_to(DOWN * 0.2)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.cue("Bombay")
        b = tclock("BOMBAY TIME", 4, 51, 0.75, PURPLE_C, 26, "until 1955").move_to(RIGHT * 3.4 + DOWN * 0.2)
        self.play(FadeIn(b, shift=UP * 0.2))
        self.finish()


class Nepal(TimedScene):
    def construct(self):
        t = head("AND NEPAL?", 90, ACCENT)
        self.play(FadeIn(t))
        self.cue("Kathmandu's")
        k = tclock("KATHMANDU SUN TIME", 5, 41, 0.75, BLUE_C, 24, "until 1920").move_to(LEFT * 3.4 + DOWN * 0.1)
        self.play(FadeIn(k, shift=UP * 0.2))
        self.cue("India's")
        i = tclock("INDIA'S TIME", 5, 30, 0.75, MUTED, 24, "GMT + 5:30").move_to(DOWN * 0.1)
        self.play(FadeIn(i, shift=UP * 0.2))
        self.cue("fifteen minutes")
        n = tclock("NEPAL TIME", 5, 30, 0.75, ACCENT, 24, "since 1986").move_to(RIGHT * 3.4 + DOWN * 0.1)
        self.play(FadeIn(n, shift=UP * 0.2))
        self.play(turn(n.cl, 15, 1.0))
        self.cue("forty-five")
        p = pill("GMT + 5:45", ACCENT, 40).next_to(t, DOWN, buff=0.25)
        self.play(FadeIn(p, scale=1.2))
        self.cue("Gauri Shankar")
        self.play(FadeOut(VGroup(k, i, p)), n.animate.move_to(RIGHT * 3.0 + DOWN * 0.1))
        m = mountain(3.6, 2.6).move_to(LEFT * 1.8 + DOWN * 0.6)
        ml = DashedLine(m.get_top() + UP * 0.6, m.get_bottom() + DOWN * 0.3, color=ACCENT, stroke_width=4)
        mt = label("GAURI SHANKAR", 28, INK, BOLD).next_to(m, DOWN, buff=0.15)
        self.play(FadeIn(m, shift=UP * 0.2), FadeIn(mt))
        self.play(Create(ml))
        self.cue("quarter hour")
        self.play(Indicate(n.cl.mh, color=ACCENT, scale_factor=1.3), Circumscribe(n.cl, color=ACCENT))
        self.finish()


class Today(TimedScene):
    def construct(self):
        ph = phone().move_to(DOWN * 0.2)
        tm = title("9:41", 64, INK).move_to(ph).shift(UP * 0.6)
        self.play(FadeIn(ph), FadeIn(tm))
        self.cue("land")
        plane = VGroup(Polygon([-0.9, 0, 0], [0.9, 0, 0], [1.1, 0.12, 0], [-0.9, 0.18, 0], stroke_width=0, fill_color=INK, fill_opacity=1),
                       Polygon([-0.1, 0.1, 0], [0.3, 0.1, 0], [-0.3, 0.8, 0], stroke_width=0, fill_color=INK, fill_opacity=1)).move_to(LEFT * 4.0 + UP * 2.2)
        self.play(plane.animate.move_to(LEFT * 2.2 + DOWN * 1.8), run_time=1.0)
        t2 = title("12:41", 64, ACCENT).move_to(tm)
        z = label("NEW TIME ZONE", 22, ACCENT, BOLD).next_to(t2, DOWN, buff=0.25)
        self.play(Transform(tm, t2), FadeIn(z))
        self.cue("railways")
        self.play(FadeOut(VGroup(plane, ph, tm, z)))
        r = rail(-4.5, 4.5, -2.0)
        tr = train(RED_C, 0.9).next_to(r[0], UP, buff=0.06).set_x(-5.5)
        self.play(Create(r), tr.animate.set_x(0), run_time=1.2)
        self.cue("stopped")
        reg = regulator(0.6).move_to(LEFT * 2.6 + UP * 0.4)
        self.play(FadeOut(tr), FadeOut(r), FadeIn(reg))
        self.cue("noon came twice")
        a = clock(0.8, 12, 0).move_to(RIGHT * 1.2 + UP * 0.6)
        b = clock(0.8, 12, 0).move_to(RIGHT * 3.4 + UP * 0.6)
        tx = title("NOON × 2", 72, ACCENT).move_to(RIGHT * 2.3 + DOWN * 1.2)
        self.play(FadeIn(a, scale=0.6), FadeIn(b, scale=0.6), FadeIn(tx))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        nt = head("NEXT TIME", 80, ACCENT)
        self.play(FadeIn(nt))
        self.cue("email")
        env = VGroup(Rectangle(width=3.4, height=2.2, stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1),
                     polyline([[-1.7, 1.1, 0], [0, -0.1, 0], [1.7, 1.1, 0]], INK, 4)).move_to(LEFT * 2.2 + DOWN * 0.2)
        self.play(FadeIn(env, shift=UP * 0.2))
        self.cue("key")
        k = RoundedRectangle(corner_radius=0.2, width=1.8, height=1.8, stroke_color=MUTED, stroke_width=4, fill_color="#0A101C", fill_opacity=1).move_to(RIGHT * 2.4 + DOWN * 0.2)
        self.play(FadeIn(k))
        self.cue("at sign")
        at = Text("@", font=BODY_FONT, font_size=120, color=ACCENT, weight=BOLD).move_to(k)
        self.play(FadeIn(at, scale=1.5))
        self.cue("every address")
        self.play(at.animate.scale(1.6).move_to(env), FadeOut(k))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: a huge tilted clock at noon, three big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.4 + DOWN * 0.1
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=.06) for r in np.linspace(1.2, 4.4, 10)]).move_to(c)
        cl = clock(2.5, 12, 0, face=PAPER, rim=PAPER_INK, hand=RED_C)
        ghost = Line(ORIGIN, UP * 2.0, stroke_width=12, color=RED_C, stroke_opacity=0.35).rotate(_ang_min(-4), about_point=ORIGIN)
        art = VGroup(cl, ghost).rotate(-0.12).move_to(c)
        self.add(glow, art)
        yt = Text("NEW YORK · 1883", font=TITLE_FONT, font_size=50, color=BG)
        p = RoundedRectangle(corner_radius=.15, width=yt.width + .6, height=yt.height + .35, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yt.move_to(p))
        words = VGroup(title("NOON", 180, INK), title("CAME", 180, INK), title("TWICE", 180, ACCENT)).arrange(DOWN, buff=.0, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=.3, aligned_edge=LEFT)
        left.scale_to_fit_height(6.8)
        fit(left, 5.6).to_edge(LEFT, buff=.5)
        self.add(left)
