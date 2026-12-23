from pipeline.style import *  # noqa: F401,F403

PAPER = "#EFE7D6"
PAPER_INK = "#2A2420"
STEEL = "#5A6478"
WOOD = "#6B4A2E"
TERRA = "#C8693A"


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


def at(size=120, color=ACCENT):
    return Text("@", font=BODY_FONT, font_size=size, color=color, weight=BOLD)


def cabinet(name=None, col=BLUE_C, h=3.0, w=1.5):
    """A 1970s mainframe cabinet with tape reels and blinking lights. .lights"""
    body = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=MUTED, stroke_width=3,
                            fill_color=PANEL, fill_opacity=1)
    reels = VGroup(*[VGroup(Circle(radius=w * 0.17, stroke_color=INK, stroke_width=3),
                            Dot(radius=0.05, color=INK)).move_to(body.get_top() + DOWN * (w * 0.3) + RIGHT * dx * w * 0.22)
                     for dx in (-1, 1)])
    lights = VGroup(*[Dot(radius=0.05, color=[col, ACCENT, GREEN_C][(i * 7 + j) % 3])
                      .move_to(body.get_center() + RIGHT * (-w * 0.3 + j * w * 0.15) + DOWN * (i * 0.22 - 0.1))
                      for i in range(3) for j in range(5)])
    g = VGroup(body, reels, lights)
    if name:
        g.add(label(name, 26, col, BOLD).next_to(body, DOWN, buff=0.15))
    g.lights, g.body = lights, body
    return g


def teletype(s=1.0):
    desk = RoundedRectangle(corner_radius=0.05, width=1.6, height=0.55, stroke_width=0, fill_color=STEEL, fill_opacity=1)
    kb = Rectangle(width=1.2, height=0.18, stroke_width=0, fill_color="#2A2F3A", fill_opacity=1).next_to(desk, UP, buff=0)
    paper = Rectangle(width=0.9, height=0.55, stroke_width=0, fill_color=PAPER, fill_opacity=1).next_to(kb, UP, buff=0)
    lines = VGroup(*[Line(LEFT * 0.32, RIGHT * (0.1 + 0.2 * (i % 2)), stroke_width=2, color=PAPER_INK)
                     .move_to(paper.get_center() + UP * (0.15 - 0.13 * i)) for i in range(3)])
    g = VGroup(desk, kb, paper, lines).scale(s)
    g.paper = paper
    return g


def envelope(s=1.0, col=INK, fill=PANEL):
    r = Rectangle(width=1.0, height=0.66, stroke_color=col, stroke_width=4, fill_color=fill, fill_opacity=1)
    v = polyline([[-0.5, 0.33, 0], [0, -0.05, 0], [0.5, 0.33, 0]], col, 4)
    return VGroup(r, v).scale(s)


def folder(name, col=BLUE_C, s=1.0):
    tab = RoundedRectangle(corner_radius=0.05, width=0.5, height=0.2, stroke_width=0, fill_color=col, fill_opacity=1)
    body = RoundedRectangle(corner_radius=0.06, width=1.2, height=0.8, stroke_width=0, fill_color=col, fill_opacity=1)
    tab.next_to(body, UP, buff=-0.05).align_to(body, LEFT)
    t = label(name, 24, INK, BOLD).next_to(body, DOWN, buff=0.12)
    return VGroup(tab, body, t).scale(s)


def keys(letters, size=0.62, hi=None, col=ACCENT):
    g = VGroup()
    for ch in letters:
        k = RoundedRectangle(corner_radius=0.08, width=size, height=size, stroke_color=MUTED, stroke_width=2,
                             fill_color=PANEL, fill_opacity=1)
        t = label(ch, int(size * 46), INK, BOLD).move_to(k)
        g.add(VGroup(k, t))
    g.arrange(RIGHT, buff=0.08)
    return g


def screen(w=5.0, h=2.4, name=None):
    s = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=INK, stroke_width=3,
                         fill_color="#0A101C", fill_opacity=1)
    g = VGroup(s)
    if name:
        g.add(label(name, 24, MUTED, BOLD).next_to(s, UP, buff=0.1).align_to(s, LEFT))
    g.s = s
    return g


def amphora(s=1.0, col=TERRA):
    body = Ellipse(width=1.1, height=1.6, stroke_width=0, fill_color=col, fill_opacity=1)
    neck = Rectangle(width=0.36, height=0.6, stroke_width=0, fill_color=col, fill_opacity=1).next_to(body, UP, buff=-0.15)
    foot = Polygon([-0.12, 0, 0], [0.12, 0, 0], [0, -0.35, 0], stroke_width=0, fill_color=col, fill_opacity=1).next_to(body, DOWN, buff=-0.12)
    hl = Arc(radius=0.35, start_angle=PI / 2, angle=PI, stroke_color=col, stroke_width=8).move_to(neck.get_left() + LEFT * 0.15 + DOWN * 0.1)
    hr = Arc(radius=0.35, start_angle=-PI / 2, angle=PI, stroke_color=col, stroke_width=8).move_to(neck.get_right() + RIGHT * 0.15 + DOWN * 0.1)
    return VGroup(body, neck, foot, hl, hr).scale(s)


def blink(lights):
    return Succession(*[Indicate(l, scale_factor=1.6, color=INK) for l in lights[::3]], run_time=1.0)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        d = head("LATE 1971", 88, ACCENT)
        self.play(AddTextLetterByLetter(d), run_time=0.9)
        pl = pill("MASSACHUSETTS", PANEL, 28, INK).next_to(d, DOWN, buff=0.2)
        self.play(FadeIn(pl, shift=DOWN * 0.2))
        self.cue("Two big computers")
        a = cabinet("A", BLUE_C, 2.6).move_to(LEFT * 3.2 + DOWN * 0.3)
        b = cabinet("B", GREEN_C, 2.6).move_to(RIGHT * 3.2 + DOWN * 0.3)
        self.play(FadeIn(a, shift=UP * 0.3), FadeIn(b, shift=UP * 0.3))
        self.cue("ten feet")
        ar = DoubleArrow(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, buff=0, stroke_width=5).shift(UP * 0.6)
        ft = label("≈ 10 FEET", 30, ACCENT, BOLD).next_to(ar, UP, buff=0.12)
        self.play(GrowFromCenter(ar), FadeIn(ft))
        self.cue("engineer")
        ta = teletype(0.9).next_to(a, RIGHT, buff=0.3).align_to(a, DOWN).shift(UP * 0.3)
        tb = teletype(0.9).next_to(b, LEFT, buff=0.3).align_to(b, DOWN).shift(UP * 0.3)
        p = person(INK, 1.0).next_to(ta, RIGHT, buff=0.15).align_to(ta, DOWN)
        self.play(FadeIn(ta), FadeIn(tb), FadeIn(p), FadeOut(ar), FadeOut(ft))
        self.cue("gibberish")
        g = mono("xqwz kfp?", 30, GREEN_C).move_to(UP * 0.9 + LEFT * 1.3)
        self.play(AddTextLetterByLetter(g), blink(a.lights), run_time=1.0)
        self.cue("rolls his chair")
        self.play(p.animate.next_to(tb, LEFT, buff=0.15).align_to(tb, DOWN), run_time=1.4)
        self.cue("checks the other")
        q = title("?", 110, ACCENT).move_to(UP * 0.9 + RIGHT * 1.2)
        self.play(FadeIn(q, scale=1.4), Indicate(tb.paper, color=ACCENT))
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        a = cabinet(None, BLUE_C, 2.2).move_to(LEFT * 3.4 + DOWN * 0.6)
        b = cabinet(None, GREEN_C, 2.2).move_to(RIGHT * 3.4 + DOWN * 0.6)
        self.add(a, b)
        self.cue("first email")
        e = envelope(0.9).move_to(a.get_center())
        t = head("THE FIRST NETWORK EMAIL", 66, INK)
        self.play(FadeIn(t, shift=DOWN * 0.2), FadeIn(e))
        self.play(e.animate.move_to(b.get_center()), run_time=1.2, rate_func=smooth)
        self.cue("Ray Tomlinson")
        c = card([("RAY TOMLINSON", 40, ACCENT, BOLD), ("engineer at BBN", 28, INK, NORMAL)], 4.0).move_to(UP * 0.3)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.cue("forgotten symbol")
        s = at(220, ACCENT).move_to(DOWN * 0.4)
        self.play(FadeOut(c), FadeIn(s, scale=0.3), run_time=0.8)
        self.cue("the at sign")
        self.play(Indicate(s, color=INK, scale_factor=1.15))
        self.cue("go back")
        back = title("◀◀ 1960s", 80, MUTED).move_to(DOWN * 0.4)
        self.play(FadeOut(VGroup(a, b, e, s, t)), FadeIn(back, shift=RIGHT * 0.6))
        self.finish()


class TimeSharing(TimedScene):
    def construct(self):
        h = head("THE 1960s", 72, ACCENT)
        self.play(FadeIn(h))
        self.cue("filled a room")
        room = Rectangle(width=7.6, height=4.6, stroke_color=MUTED, stroke_width=2).move_to(DOWN * 0.3)
        m = cabinet(None, BLUE_C, 2.6, 2.4).move_to(DOWN * 0.3)
        self.play(Create(room), FadeIn(m, scale=0.8))
        self.cue("fortune")
        cost = pill("$$$$$", RED_C, 36, INK).next_to(m, UP, buff=0.15)
        self.play(FadeIn(cost, scale=1.3))
        self.cue("dozens of people")
        pos = [LEFT * 3.6 + UP * 1.2, LEFT * 3.6 + DOWN * 0.4, LEFT * 3.6 + DOWN * 1.9,
               RIGHT * 3.6 + UP * 1.2, RIGHT * 3.6 + DOWN * 0.4, RIGHT * 3.6 + DOWN * 1.9]
        ppl = VGroup(*[person([BLUE_C, GREEN_C, PURPLE_C, ACCENT, INK, TERRA][i], 0.7).move_to(p) for i, p in enumerate(pos)])
        self.play(FadeOut(room), LaggedStart(*[FadeIn(x, scale=0.5) for x in ppl], lag_ratio=0.15))
        self.cue("own terminal")
        wires = VGroup(*[Line(x.get_center(), m.body.get_center(), color=MUTED, stroke_width=2).set_z_index(-1) for x in ppl])
        self.play(LaggedStart(*[Create(w) for w in wires], lag_ratio=0.1), blink(m.lights))
        self.cue("time-sharing")
        ts = pill("TIME-SHARING", ACCENT, 34).move_to(DOWN * 2.2)
        self.play(FadeIn(ts, shift=UP * 0.2), FadeOut(cost))
        self.finish()


class Mailbox(TimedScene):
    def construct(self):
        box = RoundedRectangle(corner_radius=0.2, width=8.4, height=3.6, stroke_color=BLUE_C, stroke_width=4).move_to(DOWN * 0.5)
        bl = label("ONE COMPUTER", 26, BLUE_C, BOLD).next_to(box, UP, buff=0.1).align_to(box, LEFT)
        fs = VGroup(folder("TOM", BLUE_C), folder("NOEL", PURPLE_C), folder("YOU", GREEN_C)).arrange(RIGHT, buff=1.6).move_to(box).shift(DOWN * 0.2)
        self.play(Create(box), FadeIn(bl), LaggedStart(*[FadeIn(f) for f in fs], lag_ratio=0.2))
        self.cue("MIT")
        h = head("MIT · 1965", 72, ACCENT)
        self.play(FadeIn(h, shift=DOWN * 0.2))
        self.cue("Tom Van Vleck")
        self.play(Indicate(fs[0], color=ACCENT), Indicate(fs[1], color=ACCENT))
        self.cue("MAIL command")
        cmd = mono("MAIL", 44, GREEN_C).next_to(fs[0], UP, buff=0.35)
        self.play(FadeIn(cmd, shift=UP * 0.2))
        self.cue("dropped your message")
        e = envelope(0.5).next_to(fs[0], UP, buff=0.2)
        self.play(FadeOut(cmd), FadeIn(e))
        self.play(e.animate.move_to(fs[2][1].get_center()), run_time=1.2, rate_func=smooth)
        self.cue("already existed")
        tk = tick(1.0).next_to(fs[2], RIGHT, buff=0.3)
        self.play(Create(tk))
        self.cue("only inside")
        only = pill("ONLY INSIDE ONE MACHINE", RED_C, 30, INK).next_to(box, DOWN, buff=-0.5)
        self.play(box.animate.set_stroke(RED_C), FadeIn(only, scale=1.1))
        self.finish()


class Arpanet(TimedScene):
    def construct(self):
        h = head("1969 · ARPANET", 72, ACCENT)
        self.play(FadeIn(h))
        pts = {"UCLA": [-4.6, -1.4], "SRI": [-4.0, 0.9], "UCSB": [-1.8, -0.4], "UTAH": [1.2, 1.1]}
        ns = VGroup(*[node(k, BLUE_C, 0.24, 26).move_to([v[0], v[1], 0]) for k, v in pts.items()])
        es = VGroup(*[Line(ns[a].dot.get_center(), ns[b].dot.get_center(), color=MUTED, stroke_width=3)
                      for a, b in [(0, 1), (0, 2), (1, 2), (1, 3)]]).set_z_index(-1)
        self.play(LaggedStart(*[GrowFromCenter(n) for n in ns], lag_ratio=0.2))
        self.cue("switched on")
        self.play(Create(es))
        self.cue("Defense Department")
        dd = label("funded by the US Defense Department (ARPA)", 26, MUTED).next_to(h, DOWN, buff=0.2)
        self.play(FadeIn(dd))
        self.cue("research computers")
        self.play(LaggedStart(*[Indicate(n.dot, color=ACCENT, scale_factor=1.5) for n in ns], lag_ratio=0.15))
        self.cue("called an IMP")
        imp = VGroup(RoundedRectangle(corner_radius=0.1, width=2.2, height=1.2, stroke_color=ACCENT, stroke_width=4,
                                      fill_color=PANEL, fill_opacity=1), title("IMP", 54, ACCENT))
        imp[1].move_to(imp[0])
        imp.move_to(RIGHT * 4.3 + DOWN * 0.4)
        self.play(FadeIn(imp, shift=LEFT * 0.3))
        self.cue("router")
        rt = label("= an early router", 28, INK).next_to(imp, DOWN, buff=0.2)
        self.play(FadeIn(rt))
        self.cue("BBN")
        bbn = pill("BUILT BY BBN", ACCENT, 32).next_to(rt, DOWN, buff=0.3)
        self.play(FadeIn(bbn, scale=1.2))
        self.finish()


class Problem(TimedScene):
    def construct(self):
        h = head("A NEW QUESTION", 72, INK)
        a = cabinet(None, BLUE_C, 2.2).move_to(LEFT * 3.4 + DOWN * 0.5)
        self.play(FadeIn(a))
        self.cue("ARPANET linked")
        b = cabinet(None, GREEN_C, 2.2).move_to(RIGHT * 3.4 + DOWN * 0.5)
        net = DashedLine(a.get_right(), b.get_left(), color=MUTED, stroke_width=4)
        self.play(FadeIn(b), Create(net))
        self.cue("new question")
        self.play(FadeIn(h, shift=DOWN * 0.2))
        self.cue("mailbox sits")
        mb = folder("THEIR MAILBOX", GREEN_C, 0.8).next_to(b, UP, buff=0.25)
        e = envelope(0.6).next_to(a, UP, buff=0.3)
        self.play(FadeIn(mb), FadeIn(e))
        self.cue("different computer")
        self.play(e.animate.move_to(ORIGIN + DOWN * 0.1), run_time=1.0)
        q = title("?", 100, ACCENT).next_to(e, UP, buff=0.15)
        self.play(FadeIn(q, scale=1.5), Wiggle(e))
        self.cue("hundreds of miles")
        far = label("hundreds of miles away", 30, ACCENT, BOLD).next_to(net, DOWN, buff=0.4)
        self.play(FadeIn(far), a.animate.shift(LEFT * 0.6), b.animate.shift(RIGHT * 0.6), mb.animate.shift(RIGHT * 0.6))
        self.finish()


class Ray(TimedScene):
    def construct(self):
        h = head("RAY TOMLINSON", 80, ACCENT)
        p = person(ACCENT, 2.0).move_to(LEFT * 4.6 + DOWN * 0.2)
        self.play(FadeIn(h), FadeIn(p, shift=UP * 0.2))
        line = Line(LEFT * 3.2, RIGHT * 5.6, color=MUTED, stroke_width=4).shift(DOWN * 0.3)
        self.play(Create(line))
        stops = [("1941", "Amsterdam, NY", "born"), ("MIT", "studies", "studied"),
                 ("1967", "joins BBN", "joined BBN"), ("TENEX", "PDP-10s", "TENEX")]
        for i, (big, small, cuew) in enumerate(stops):
            self.cue(cuew)
            x = -2.6 + i * 2.6
            d = Dot([x, -0.3, 0], radius=0.12, color=ACCENT)
            t1 = title(big, 46, INK).next_to(d, UP, buff=0.25)
            t2 = fit(label(small, 26, INK), 2.5).next_to(d, DOWN, buff=0.25)
            self.play(GrowFromCenter(d), FadeIn(t1, shift=DOWN * 0.1), FadeIn(t2), run_time=0.7)
        self.cue("same machines")
        pdp = pill("PDP-10s were on the ARPANET", BLUE_C, 28, INK).move_to(DOWN * 2.0 + RIGHT * 1.2)
        self.play(FadeIn(pdp, shift=UP * 0.2))
        self.cue("something interesting")
        job = label("job: find something interesting to do with the network", 26, ACCENT, BOLD).next_to(pdp, DOWN, buff=0.2)
        fit(job, 8.6)
        self.play(FadeIn(job, shift=UP * 0.1))
        self.finish()


class TwoPrograms(TimedScene):
    def construct(self):
        h = head("TWO PROGRAMS", 72, INK)
        self.play(FadeIn(h))
        self.cue("SNDMSG")
        l1 = mono("SNDMSG", 46, GREEN_C).move_to(LEFT * 2.6 + UP * 1.6)
        bx = RoundedRectangle(corner_radius=0.15, width=3.8, height=2.4, stroke_color=GREEN_C, stroke_width=3).move_to(LEFT * 2.6 + DOWN * 0.4)
        u1, u2 = person(BLUE_C, 0.8).move_to(bx.get_center() + LEFT * 1.0), person(PURPLE_C, 0.8).move_to(bx.get_center() + RIGHT * 1.0)
        self.play(FadeIn(l1), Create(bx), FadeIn(u1), FadeIn(u2))
        e = envelope(0.4).move_to(u1.get_top() + UP * 0.3)
        self.play(FadeIn(e))
        self.play(e.animate.move_to(u2.get_top() + UP * 0.3), run_time=0.9)
        self.cue("CPYNET")
        l2 = mono("CPYNET", 46, BLUE_C).move_to(RIGHT * 2.6 + UP * 1.6)
        c1 = cabinet(None, BLUE_C, 1.6, 1.0).move_to(RIGHT * 1.6 + DOWN * 0.4)
        c2 = cabinet(None, GREEN_C, 1.6, 1.0).move_to(RIGHT * 3.6 + DOWN * 0.4)
        self.play(FadeIn(l2), FadeIn(c1), FadeIn(c2))
        self.cue("copied files")
        f = Rectangle(width=0.4, height=0.5, stroke_width=0, fill_color=INK, fill_opacity=1).next_to(c1, UP, buff=0.2)
        self.play(FadeIn(f))
        self.play(f.animate.next_to(c2, UP, buff=0.2), run_time=0.9)
        self.cue("joined the two")
        plus = title("+", 90, ACCENT).move_to(UP * 1.6)
        self.play(FadeIn(plus, scale=1.5))
        left = VGroup(l1, bx, u1, u2, e)
        right = VGroup(l2, c1, c2, f)
        res = pill("MAIL ACROSS THE NETWORK", ACCENT, 34).move_to(DOWN * 0.4)
        self.play(FadeOut(left, shift=RIGHT * 1.5), FadeOut(right, shift=LEFT * 1.5), plus.animate.move_to(UP * 1.0))
        res.move_to(DOWN * 0.4)
        self.play(FadeIn(res, scale=1.2))
        self.finish()


class Machines(TimedScene):
    def construct(self):
        h = head("THE TEST LAB", 72, INK)
        self.play(FadeIn(h))
        self.cue("BBN A")
        a = cabinet("BBN A", BLUE_C, 2.4).move_to(LEFT * 4.4 + DOWN * 0.7)
        la = label("64K words", 26, MUTED).next_to(a, DOWN, buff=0.1)
        self.play(FadeIn(a, shift=UP * 0.2), FadeIn(la))
        self.cue("BBN B")
        b = cabinet("BBN B", GREEN_C, 2.0).move_to(RIGHT * 4.4 + DOWN * 0.9)
        lb = label("48K words", 26, MUTED).next_to(b, DOWN, buff=0.1)
        self.play(FadeIn(b, shift=UP * 0.2), FadeIn(lb))
        self.cue("only through")
        cloud = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=STEEL, fill_opacity=1).move_to([x, y, 0])
                         for r, x, y in [(0.7, -0.8, 1.2), (0.9, 0.2, 1.5), (0.7, 1.1, 1.2), (0.6, 0.2, 0.9)]])
        ct = label("ARPANET", 30, INK, BOLD).move_to(cloud).shift(UP * 0.1)
        pa = polyline([a.body.get_top(), [-0.9, 1.0, 0]], ACCENT, 4)
        pb = polyline([[1.2, 1.0, 0], b.body.get_top()], ACCENT, 4)
        self.play(FadeIn(cloud), FadeIn(ct), Create(pa), Create(pb))
        self.cue("leave one machine")
        e = envelope(0.45).move_to(a.body.get_top())
        self.play(FadeIn(e))
        self.play(MoveAlongPath(e, pa), run_time=1.0)
        self.cue("travel the network")
        self.play(e.animate.move_to([1.2, 1.0, 0]), run_time=1.0)
        self.cue("come back")
        self.play(MoveAlongPath(e, pb), run_time=1.0)
        self.play(Indicate(b.body, color=GREEN_C))
        self.cue("ten feet apart")
        ar = DoubleArrow(LEFT * 3.4, RIGHT * 3.4, color=ACCENT, buff=0, stroke_width=5).move_to(DOWN * 2.2)
        ft = label("≈ 10 FEET", 28, ACCENT, BOLD).next_to(ar, UP, buff=0.08)
        self.play(GrowFromCenter(ar), FadeIn(ft))
        self.cue("wheel his chair")
        p = person(INK, 0.8).move_to(LEFT * 2.6 + DOWN * 1.6)
        self.play(FadeIn(p))
        self.play(p.animate.shift(RIGHT * 5.2), run_time=1.2)
        self.finish()


class Address(TimedScene):
    def construct(self):
        h = head("AN ADDRESS NEEDS TWO PARTS", 64, INK)
        self.play(FadeIn(h))
        self.cue("who the person")
        b1 = VGroup(RoundedRectangle(corner_radius=0.15, width=3.2, height=1.3, stroke_color=BLUE_C, stroke_width=4, fill_color=PANEL, fill_opacity=1),
                    title("WHO", 60, BLUE_C)).move_to(LEFT * 2.6 + DOWN * 0.1)
        b1[1].move_to(b1[0])
        self.play(FadeIn(b1, shift=RIGHT * 0.3))
        self.cue("which computer")
        b2 = VGroup(RoundedRectangle(corner_radius=0.15, width=3.2, height=1.3, stroke_color=GREEN_C, stroke_width=4, fill_color=PANEL, fill_opacity=1),
                    title("WHERE", 60, GREEN_C)).move_to(RIGHT * 2.6 + DOWN * 0.1)
        b2[1].move_to(b2[0])
        self.play(FadeIn(b2, shift=LEFT * 0.3))
        self.cue("one character")
        slot = RoundedRectangle(corner_radius=0.12, width=1.2, height=1.3, stroke_color=ACCENT, stroke_width=4).move_to(DOWN * 0.1)
        q = title("?", 80, ACCENT).move_to(slot)
        self.play(Create(slot), FadeIn(q))
        self.cue("never appear")
        tries = VGroup(*[title(c, 54, MUTED) for c in ["A", "r", "y", "7"]]).arrange(RIGHT, buff=0.7).move_to(DOWN * 1.9)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tries], lag_ratio=0.15), run_time=0.8)
        self.cue("anyone's name")
        xs = VGroup(*[cross(0.7).move_to(t) for t in tries])
        self.play(LaggedStart(*[Create(x) for x in xs], lag_ratio=0.15), run_time=0.8)
        self.finish()


class Keyboard(TimedScene):
    def construct(self):
        h = head("TELETYPE MODEL 33", 70, INK)
        row = keys("QWERTYUIOP", 0.72).move_to(DOWN * 0.2)
        self.play(FadeIn(h), LaggedStart(*[FadeIn(k, shift=UP * 0.1) for k in row], lag_ratio=0.05))
        self.cue("letter P")
        pk = row[-1]
        self.play(pk[0].animate.set_stroke(ACCENT, 5), pk[1].animate.set_color(ACCENT))
        self.cue("almost nobody used")
        a = at(110, ACCENT).next_to(pk, UP, buff=0.3)
        self.play(FadeIn(a, shift=DOWN * 0.3, scale=1.4))
        self.cue("the at sign")
        self.play(Indicate(a, color=INK, scale_factor=1.25))
        self.cue("merchants")
        mt = label("an old merchants' sign", 30, MUTED).next_to(row, DOWN, buff=0.35)
        self.play(FadeIn(mt))
        self.cue("user is at")
        self.play(FadeOut(row), FadeOut(mt), a.animate.move_to(DOWN * 0.3).scale(1.1))
        u = title("USER", 90, BLUE_C).next_to(a, LEFT, buff=0.35)
        ho = title("HOST", 90, GREEN_C).next_to(a, RIGHT, buff=0.35)
        self.play(FadeIn(u, shift=RIGHT * 0.3), FadeIn(ho, shift=LEFT * 0.3))
        self.cue("Name")
        sub = label("name   ·   at   ·   computer", 34, INK, BOLD).next_to(VGroup(u, ho), DOWN, buff=0.5)
        self.play(FadeIn(sub, shift=UP * 0.2))
        self.finish()


class WhyAt(TimedScene):
    def construct(self):
        h = head("WHY NOT ANOTHER KEY?", 70, INK)
        self.play(FadeIn(h))
        self.cue("equals sign")
        eq = title("=", 160, MUTED).move_to(LEFT * 2.6 + DOWN * 0.2)
        self.play(FadeIn(eq, scale=0.6))
        self.cue("much sense")
        self.play(Create(cross(1.6).move_to(eq)))
        self.cue("only preposition")
        a = at(170, ACCENT).move_to(RIGHT * 2.6 + DOWN * 0.2)
        self.play(FadeIn(a, scale=0.6))
        self.play(Create(tick(1.3).next_to(a, RIGHT, buff=0.2)))
        q = label("“the only preposition on the keyboard”", 30, ACCENT).move_to(DOWN * 2.1)
        self.play(FadeIn(q))
        self.cue("like a sentence")
        s = title("RAY @ BBN", 84, INK).move_to(UP * 1.4)
        self.play(FadeOut(h), FadeIn(s, shift=DOWN * 0.2))
        self.cue("Ray at BBN")
        self.play(Indicate(s, color=ACCENT, scale_factor=1.08))
        self.finish()


class Multics(TimedScene):
    def construct(self):
        h = head("NOT EVERYONE WAS HAPPY", 66, RED_C)
        self.play(FadeIn(h))
        self.cue("Multics")
        sc = screen(7.0, 2.6, "MULTICS TERMINAL").move_to(DOWN * 0.3)
        self.play(FadeIn(sc))
        self.cue("already had a job")
        line = mono("mail ray", 44, GREEN_C).move_to(sc.s).align_to(sc.s, LEFT).shift(RIGHT * 0.4)
        self.play(AddTextLetterByLetter(line), run_time=0.8)
        self.cue("pressing it")
        a = mono("@", 44, ACCENT).next_to(line, RIGHT, buff=0.15)
        self.play(FadeIn(a, scale=1.6))
        self.cue("deleted the whole line")
        self.play(FadeOut(VGroup(line, a), shift=LEFT * 0.4), sc.s.animate.set_stroke(RED_C), run_time=0.6)
        kill = label("@ = delete this line", 30, RED_C, BOLD).next_to(sc.s, DOWN, buff=0.2)
        self.play(FadeIn(kill))
        self.cue("workaround")
        w = mono("mail ray -at host", 40, ACCENT).move_to(sc.s)
        self.play(sc.s.animate.set_stroke(INK), AddTextLetterByLetter(w), run_time=1.0)
        self.finish()


class Gibberish(TimedScene):
    def construct(self):
        h = head("WHAT DID IT SAY?", 72, INK)
        self.play(FadeIn(h))
        self.cue("Nobody knows")
        paper = Rectangle(width=6.4, height=2.4, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to(DOWN * 0.3)
        q = title("? ? ?", 90, PAPER_INK).move_to(paper)
        self.play(FadeIn(paper, shift=UP * 0.2), FadeIn(q))
        self.cue("entirely forgettable")
        c = card([("“The test messages were entirely", 28, INK, NORMAL), ("forgettable...”  — Ray Tomlinson", 28, INK, NORMAL)], 7.0).move_to(DOWN * 0.3)
        self.play(FadeOut(VGroup(paper, q)), FadeIn(c))
        self.cue("Most likely")
        self.play(FadeOut(c))
        row = keys("QWERTYUIOP", 0.7).move_to(DOWN * 0.2)
        self.play(FadeIn(row))
        self.cue("QWERTYUIOP")
        self.play(LaggedStart(*[k[0].animate.set_fill(ACCENT, 0.5) for k in row], lag_ratio=0.1), run_time=1.2)
        self.cue("top row")
        tr = label("the top row of letters", 30, MUTED).next_to(row, DOWN, buff=0.35)
        self.play(FadeIn(tr))
        self.cue("only a guess")
        st = pill("A GUESS", RED_C, 48, INK).rotate(0.12).move_to(UP * 1.2 + RIGHT * 3.0)
        self.play(FadeIn(st, scale=1.6), run_time=0.4)
        self.finish()


class Spread(TimedScene):
    def construct(self):
        h = head("IT WORKED", 80, GREEN_C)
        self.play(FadeIn(h, scale=1.1))
        self.cue("next version")
        rel = pill("TENEX · EARLY 1972", ACCENT, 32).next_to(h, DOWN, buff=0.25)
        self.play(FadeIn(rel, shift=DOWN * 0.2))
        nodes, edges = mesh(3, 5, width=8.4, height=3.0, center=DOWN * 0.9, color=BLUE_C, r=0.14, seed=5)
        self.play(*[Create(e) for e in edges.values()], *[GrowFromCenter(n) for n in nodes.values()], run_time=1.0)
        self.cue("across the network")
        keys_ = list(nodes.keys())
        envs = []
        for i, (s, t) in enumerate([((0, 0), (2, 4)), ((2, 0), (0, 3)), ((1, 2), (0, 0)), ((0, 4), (2, 1))]):
            e = envelope(0.32).move_to(nodes[s])
            envs.append(e)
            self.add(e)
        self.play(*[e.animate.move_to(nodes[t]) for e, (s, t) in zip(envs, [((0, 0), (2, 4)), ((2, 0), (0, 3)), ((1, 2), (0, 0)), ((0, 4), (2, 1))])], run_time=1.4)
        self.play(*[n.animate.set_color(ACCENT) for n in nodes.values()], run_time=0.6)
        self.cue("main reasons")
        r = label("one of the main reasons to use the network", 30, INK, BOLD).move_to(DOWN * 2.35)
        self.play(FadeIn(r, shift=UP * 0.2))
        self.finish()


class Standard(TimedScene):
    def construct(self):
        h = head("OTHERS BUILT ON IT", 70, INK)
        self.play(FadeIn(h))
        sc = screen(6.4, 3.0, "MAIL PROGRAM").move_to(DOWN * 0.3)
        self.play(FadeIn(sc))
        self.cue("list your messages")
        rows = VGroup(*[mono(t, 28, INK) for t in ["1  from: tom", "2  from: noel", "3  from: ray"]]).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        rows.move_to(sc.s).align_to(sc.s, LEFT).shift(RIGHT * 0.4)
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.2))
        self.cue("reply")
        b1 = pill("REPLY", GREEN_C, 28).move_to(sc.s.get_right() + LEFT * 1.1 + UP * 0.6)
        self.play(FadeIn(b1, scale=1.2), rows[2].animate.set_color(GREEN_C))
        self.cue("file them")
        b2 = pill("FILE", BLUE_C, 28, INK).next_to(b1, DOWN, buff=0.25)
        self.play(FadeIn(b2, scale=1.2))
        self.cue("one rule")
        self.play(FadeOut(VGroup(sc, rows, b1, b2)))
        rule = title("USER @ HOST", 110, ACCENT).move_to(DOWN * 0.2)
        yr = pill("1973", PANEL, 32, INK).next_to(rule, UP, buff=0.3)
        self.play(FadeIn(rule, scale=0.8), FadeIn(yr))
        self.cue("user, at sign, host")
        self.play(Indicate(rule, color=INK, scale_factor=1.08))
        self.finish()


class Lapi(TimedScene):
    def construct(self):
        h = head("WHERE DID @ COME FROM?", 66, INK)
        self.play(FadeIn(h))
        self.cue("famous early example")
        paper = Rectangle(width=4.4, height=3.6, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to(LEFT * 2.8 + DOWN * 0.5)
        dt = Text("4 May 1536", font=BODY_FONT, font_size=30, color=PAPER_INK, slant=ITALIC).move_to(paper.get_top() + DOWN * 0.45)
        scr = VGroup(*[Line(LEFT * 1.7, RIGHT * (0.8 + 0.8 * (i % 2)), stroke_width=3, color=PAPER_INK).move_to(paper.get_center() + UP * (0.6 - 0.4 * i) + LEFT * 0.2) for i in range(5)])
        self.play(FadeIn(paper, shift=UP * 0.2), FadeIn(dt), LaggedStart(*[Create(s) for s in scr], lag_ratio=0.1))
        self.cue("Francesco Lapi")
        nm = card([("FRANCESCO LAPI", 34, ACCENT, BOLD), ("merchant from Florence", 26, INK, NORMAL)], 4.0).move_to(RIGHT * 2.8 + UP * 1.2)
        self.play(FadeIn(nm, shift=LEFT * 0.2))
        self.cue("Seville")
        route = VGroup(label("SEVILLE", 28, BLUE_C, BOLD), Arrow(LEFT, RIGHT, color=BLUE_C, buff=0.05), label("ROME", 28, BLUE_C, BOLD)).arrange(RIGHT, buff=0.2).next_to(nm, DOWN, buff=0.35)
        self.play(FadeIn(route))
        self.cue("amphora of wine")
        amp = amphora(0.9).move_to(RIGHT * 2.2 + DOWN * 1.4)
        self.play(FadeIn(amp, shift=UP * 0.2))
        self.cue("ducats")
        du = label("70–80 ducats", 28, ACCENT, BOLD).next_to(amp, RIGHT, buff=0.3)
        self.play(FadeIn(du))
        self.cue("he wrote at sign")
        a = at(90, TERRA).move_to(paper.get_center() + DOWN * 0.9 + RIGHT * 1.2)
        self.play(FadeIn(a, scale=1.6), Indicate(amp, color=ACCENT))
        self.finish()


class Arroba(TimedScene):
    def construct(self):
        h = head("ARROBA", 84, ACCENT)
        self.play(FadeIn(h))
        self.cue("unit of weight")
        beam = Line(LEFT * 2.0, RIGHT * 2.0, stroke_width=6, color=INK).move_to(LEFT * 2.4 + UP * 0.6)
        post = Line(beam.get_center(), beam.get_center() + DOWN * 2.4, stroke_width=6, color=INK)
        pans = VGroup(*[Arc(radius=0.55, start_angle=PI, angle=PI, stroke_color=ACCENT, stroke_width=5).move_to(beam.get_end() * 0 + beam.get_center() + RIGHT * dx * 1.8 + DOWN * 0.9) for dx in (-1, 1)])
        strings = VGroup(*[Line(beam.get_center() + RIGHT * dx * 1.8, pans[i].get_top() + UP * 0.05, stroke_width=2, color=INK) for i, dx in enumerate((-1, 1))])
        self.play(Create(beam), Create(post), Create(strings), Create(pans))
        self.cue("twenty-five pounds")
        w = label("≈ 25 lb", 32, ACCENT, BOLD).next_to(pans[1], DOWN, buff=0.2)
        a = at(60, ACCENT).move_to(pans[0].get_center() + UP * 0.15)
        self.play(FadeIn(w), FadeIn(a))
        self.cue("quarter")
        q = label("from Arabic: “a quarter”", 28, MUTED).move_to(LEFT * 2.4 + DOWN * 2.2)
        self.play(FadeIn(q))
        self.cue("Aragon")
        rg = card([("ARAGON · 1448", 34, ACCENT, BOLD), ("a register of a", 26, INK, NORMAL), ("wheat shipment", 26, INK, NORMAL)], 3.6).move_to(RIGHT * 2.8 + UP * 0.6)
        self.play(FadeIn(rg, shift=LEFT * 0.2))
        self.cue("wheat")
        sacks = VGroup(*[RoundedRectangle(corner_radius=0.25, width=0.8, height=1.0, stroke_width=0, fill_color=WOOD, fill_opacity=1) for _ in range(3)]).arrange(RIGHT, buff=0.15).next_to(rg, DOWN, buff=0.4)
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.2) for s in sacks], lag_ratio=0.2))
        self.cue("Mediterranean")
        self.play(Indicate(a, color=INK, scale_factor=1.3))
        self.finish()


class Amen(TimedScene):
    def construct(self):
        h = head("AN EVEN OLDER RELATIVE?", 66, INK)
        self.play(FadeIn(h))
        self.cue("Bulgarian translation")
        page = Rectangle(width=4.2, height=3.8, stroke_color=WOOD, stroke_width=6, fill_color=PAPER, fill_opacity=1).move_to(LEFT * 2.6 + DOWN * 0.5)
        scr = VGroup(*[Line(LEFT * 1.6, RIGHT * 1.6, stroke_width=3, color=PAPER_INK).move_to(page.get_center() + UP * (1.2 - 0.38 * i)) for i in range(7)])
        self.play(FadeIn(page, shift=UP * 0.2), LaggedStart(*[Create(x) for x in scr], lag_ratio=0.08))
        self.cue("Greek chronicle")
        p = pill("1345", ACCENT, 34).move_to(RIGHT * 2.6 + UP * 1.3)
        c = label("a Greek chronicle,\nin Bulgarian", 30, INK, BOLD).next_to(p, DOWN, buff=0.25)
        self.play(FadeIn(p), FadeIn(c))
        self.cue("the word amen")
        a = at(100, RED_C).move_to(page.get_center() + DOWN * 1.0 + LEFT * 1.0)
        w = label("— amen", 34, PAPER_INK, BOLD).next_to(a, RIGHT, buff=0.15)
        self.play(FadeIn(a, scale=1.5), FadeIn(w))
        self.cue("looks just like")
        self.play(Indicate(a, color=ACCENT, scale_factor=1.3))
        self.cue("fancy letter")
        q = title("SAME SIGN?", 60, ACCENT).move_to(RIGHT * 2.6 + DOWN * 1.2)
        self.play(FadeIn(q, shift=UP * 0.2))
        self.cue("for sure")
        self.play(Wiggle(q))
        self.finish()


class Merchants(TimedScene):
    def construct(self):
        h = head("AT THE RATE OF", 72, INK)
        self.play(FadeIn(h))
        self.cue("prices")
        led = Rectangle(width=6.0, height=1.5, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to(UP * 1.1)
        tx = Text("12 apples @ $1", font=BODY_FONT, font_size=48, color=PAPER_INK).move_to(led)
        self.play(FadeIn(led), FadeIn(tx))
        self.cue("rate of")
        ex = label("= 12 apples at $1 each", 30, ACCENT, BOLD).next_to(led, DOWN, buff=0.2)
        self.play(FadeIn(ex, shift=UP * 0.1))
        self.cue("typewriter")
        self.play(FadeOut(VGroup(led, tx, ex)))
        tw = VGroup(RoundedRectangle(corner_radius=0.2, width=4.0, height=1.4, stroke_width=0, fill_color=STEEL, fill_opacity=1),
                    Rectangle(width=3.2, height=0.3, stroke_width=0, fill_color="#2A2F3A", fill_opacity=1))
        tw[1].next_to(tw[0], UP, buff=0)
        ks = VGroup(*[Circle(radius=0.15, stroke_color=INK, stroke_width=2, fill_color=PANEL, fill_opacity=1) for _ in range(8)]).arrange(RIGHT, buff=0.12).move_to(tw[0]).shift(UP * 0.2)
        ks2 = ks.copy().shift(DOWN * 0.45)
        tw.add(ks, ks2)
        tw.move_to(DOWN * 0.3)
        self.play(FadeIn(tw, shift=UP * 0.2))
        self.cue("Hammond")
        p1 = pill("1889 · HAMMOND", PANEL, 28, INK).move_to(LEFT * 3.0 + UP * 1.3)
        akey = at(26, ACCENT).move_to(ks[-1])
        self.play(FadeIn(p1), FadeIn(akey), ks[-1].animate.set_stroke(ACCENT, 4))
        self.cue("Underwood")
        p2 = pill("1900 · UNDERWOOD No. 5", PANEL, 28, INK).move_to(RIGHT * 2.6 + UP * 1.3)
        self.play(FadeIn(p2))
        self.cue("computer keyboards")
        kb = keys("@P", 0.8).move_to(DOWN * 2.0)
        self.play(FadeIn(kb, shift=UP * 0.2))
        self.finish()


class Names(TimedScene):
    def construct(self):
        h = head("ONE SIGN, MANY NICKNAMES", 64, INK)
        big = at(260, ACCENT).move_to(DOWN * 0.3)
        self.play(FadeIn(h), FadeIn(big, scale=0.5))
        self.play(Rotate(big, angle=TAU), run_time=1.5)
        self.cue("nickname")
        self.play(FadeOut(big, scale=0.3), run_time=0.5)
        items = [("ITALIAN", "snail", "Italian"), ("DUTCH", "monkey's tail", "Dutch"), ("GERMAN", "spider monkey", "German"),
                 ("HEBREW", "strudel", "Hebrew"), ("DANISH", "elephant's trunk", "Danish")]
        pos = [LEFT * 4.2 + UP * 0.9, ORIGIN + UP * 0.9, RIGHT * 4.2 + UP * 0.9, LEFT * 2.1 + DOWN * 1.4, RIGHT * 2.1 + DOWN * 1.4]
        cols = [GREEN_C, ACCENT, BLUE_C, PURPLE_C, TERRA]
        for (lang, nick, cw), p, c in zip(items, pos, cols):
            self.cue(cw)
            a = at(90, c)
            t1 = label(lang, 24, MUTED, BOLD)
            t2 = label(nick, 30, INK, BOLD)
            g = VGroup(a, t1, t2).arrange(DOWN, buff=0.08).move_to(p)
            self.play(FadeIn(a, scale=0.4), FadeIn(t1), FadeIn(t2), run_time=0.6)
            self.play(Rotate(a, angle=TAU, run_time=0.6))
        self.finish()


class HowItWorks(TimedScene):
    def construct(self):
        h = head("HOW IT WORKS TODAY", 70, INK)
        self.play(FadeIn(h))
        self.cue("ravi")
        u = title("ravi", 96, BLUE_C)
        a = at(84, ACCENT)
        d = title("example.com", 96, GREEN_C)
        addr = VGroup(u, a, d).arrange(RIGHT, buff=0.2).move_to(UP * 1.0)
        fit(addr, 8.6)
        self.play(FadeIn(addr, shift=UP * 0.2))
        self.cue("before the")
        b1 = Brace(u, DOWN, color=BLUE_C)
        l1 = label("the person", 28, BLUE_C, BOLD).next_to(b1, DOWN, buff=0.1)
        self.play(GrowFromCenter(b1), FadeIn(l1))
        self.cue("part after")
        b2 = Brace(d, DOWN, color=GREEN_C)
        l2 = label("where the mailbox lives", 28, GREEN_C, BOLD).next_to(b2, DOWN, buff=0.1)
        self.play(GrowFromCenter(b2), FadeIn(l2))
        self.cue("Your mail server")
        self.play(FadeOut(VGroup(b1, l1, b2, l2)), addr.animate.scale(0.6).next_to(h, DOWN, buff=0.25))
        s1 = cabinet("YOUR SERVER", BLUE_C, 1.6, 1.1).move_to(LEFT * 3.4 + DOWN * 0.8)
        s2 = cabinet("example.com", GREEN_C, 1.6, 1.1).move_to(RIGHT * 3.4 + DOWN * 0.8)
        self.play(FadeIn(s1), FadeIn(s2))
        self.cue("finds that")
        look = DashedLine(s1.body.get_right(), s2.body.get_left(), color=ACCENT, stroke_width=4)
        self.play(Create(look))
        self.cue("hands the message")
        e = envelope(0.6).move_to(s1.body.get_center())
        self.play(FadeIn(e))
        self.play(e.animate.move_to(s2.body.get_center()), run_time=1.0)
        self.play(Indicate(s2.body, color=GREEN_C))
        self.finish()


class Legacy(TimedScene):
    def construct(self):
        h = head("A SIGN IN A MUSEUM", 70, INK)
        self.play(FadeIn(h))
        self.cue("Museum")
        frame = VGroup(Rectangle(width=3.4, height=3.4, stroke_color=ACCENT, stroke_width=10),
                       Rectangle(width=3.0, height=3.0, stroke_width=0, fill_color=PAPER, fill_opacity=1))
        frame.move_to(LEFT * 2.8 + DOWN * 0.5)
        a = at(170, PAPER_INK).move_to(frame)
        self.play(FadeIn(frame, scale=0.8), FadeIn(a))
        self.cue("design collection")
        p = pill("MoMA, NEW YORK · 2010", PANEL, 26, INK).next_to(frame, DOWN, buff=0.15)
        self.play(FadeIn(p))
        self.cue("Hall of Fame")
        star = Star(5, outer_radius=0.7, inner_radius=0.3, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to(RIGHT * 2.6 + UP * 0.9)
        hf = label("Internet Hall of Fame · 2012", 28, INK, BOLD).next_to(star, DOWN, buff=0.2)
        self.play(GrowFromCenter(star), FadeIn(hf))
        self.cue("died")
        yrs = title("RAY TOMLINSON · 1941–2016", 44, MUTED).next_to(hf, DOWN, buff=0.5)
        fit(yrs, 4.8)
        self.play(FadeIn(yrs))
        self.finish()


class Callback(TimedScene):
    def construct(self):
        self.cue("type an email")
        addr = title("you@anywhere", 90, INK).move_to(UP * 1.6)
        self.play(AddTextLetterByLetter(addr), run_time=1.0)
        self.cue("that room")
        yr = pill("1971", ACCENT, 34).next_to(addr, DOWN, buff=0.25)
        self.play(FadeIn(yr))
        self.cue("Two computers")
        a = cabinet(None, BLUE_C, 2.0).move_to(LEFT * 3.4 + DOWN * 1.0)
        b = cabinet(None, GREEN_C, 2.0).move_to(RIGHT * 3.4 + DOWN * 1.0)
        self.play(FadeIn(a), FadeIn(b))
        self.cue("forgotten test")
        e = envelope(0.6).move_to(a.body.get_center())
        self.play(FadeIn(e))
        self.play(e.animate.move_to(b.body.get_center()), run_time=1.0)
        self.cue("forgotten symbol")
        big = at(200, ACCENT).move_to(DOWN * 0.9)
        self.play(FadeIn(big, scale=0.3), FadeOut(VGroup(addr, yr)))
        self.cue("new job")
        self.play(FadeOut(VGroup(a, b, e)), big.animate.move_to(UP * 0.6).scale(1.3))
        self.cue("where you are")
        w = title("WHERE YOU ARE", 72, INK).next_to(big, DOWN, buff=0.3)
        self.play(FadeIn(w, shift=UP * 0.2))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        nt = head("NEXT TIME", 80, ACCENT)
        self.play(FadeIn(nt))
        self.cue("November 1988")
        d = pill("NOVEMBER 1988", PANEL, 32, INK).next_to(nt, DOWN, buff=0.2)
        self.play(FadeIn(d))
        nodes, edges = mesh(3, 6, width=10, height=3.0, center=DOWN * 1.0, color=BLUE_C, r=0.14, seed=8)
        self.play(*[Create(e) for e in edges.values()], *[GrowFromCenter(n) for n in nodes.values()], run_time=1.0)
        self.cue("small program")
        start = nodes[(1, 0)]
        self.play(start.animate.set_color(RED_C).scale(1.6))
        self.cue("copies itself")
        order = sorted(nodes.keys(), key=lambda k: k[1] + abs(k[0] - 1) * 0.5)
        self.play(LaggedStart(*[nodes[k].animate.set_color(RED_C) for k in order], lag_ratio=0.12), run_time=2.0)
        self.cue("slow to a crawl")
        self.play(*[e.animate.set_stroke(RED_C, opacity=0.8) for e in edges.values()], run_time=0.6)
        self.cue("Morris worm")
        t = title("THE MORRIS WORM", 64, RED_C).move_to(DOWN * 1.0)
        bg = BackgroundRectangle(t, color=BG, fill_opacity=0.85, buff=0.2)
        self.play(FadeIn(bg), FadeIn(t, scale=1.1))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: a huge tilted @ glowing, three big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.4 + DOWN * 0.1
        disc = Circle(radius=3.6, stroke_color=ACCENT, stroke_width=6, stroke_opacity=0.5, fill_color=PANEL, fill_opacity=1).move_to(c)
        a = Text("@", font=BODY_FONT, font_size=520, color=ACCENT, weight=BOLD).rotate(0.14).move_to(c)
        a.set_fill(ACCENT, 1).set_stroke(ACCENT, 0)
        self.add(disc, a)
        yt = Text("1971", font=TITLE_FONT, font_size=56, color=BG)
        p = RoundedRectangle(corner_radius=.15, width=yt.width + .6, height=yt.height + .35, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yt.move_to(p))
        words = VGroup(title("FIRST", 180, INK), title("EMAIL?", 180, INK), title("FORGOTTEN", 180, RED_C)).arrange(DOWN, buff=.0, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=.3, aligned_edge=LEFT)
        left.scale_to_fit_height(6.8)
        fit(left, 5.8).to_edge(LEFT, buff=.5)
        self.add(left)
