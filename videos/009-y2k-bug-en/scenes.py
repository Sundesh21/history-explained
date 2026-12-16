from pipeline.style import *  # noqa: F401,F403

GOLD = "#C9A227"
PANEL_C = "#2B5FA8"
CARD_C = "#E9DDBF"
CARD_INK = "#3A3226"
SEA = "#1F5F8B"
STEEL = "#5A6478"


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


def satellite(s=1.0):
    b = RoundedRectangle(corner_radius=0.06, width=0.7, height=0.7, stroke_color=INK, stroke_width=2,
                         fill_color=GOLD, fill_opacity=1)
    pl = Rectangle(width=1.2, height=0.42, stroke_color=INK, stroke_width=2, fill_color=PANEL_C, fill_opacity=1)
    gl = VGroup(*[Line(UP * 0.21, DOWN * 0.21, stroke_width=1, color=INK).shift(RIGHT * (i * 0.3 - 0.45)) for i in range(4)])
    left = VGroup(pl, gl).next_to(b, LEFT, buff=0.12)
    right = left.copy().next_to(b, RIGHT, buff=0.12)
    arms = VGroup(Line(left.get_right(), b.get_left()), Line(b.get_right(), right.get_left())).set_stroke(INK, 3)
    return VGroup(arms, left, right, b).scale(s)


def dish(s=1.0):
    bowl = AnnularSector(inner_radius=0, outer_radius=0.9, start_angle=PI, angle=PI, stroke_width=0,
                         fill_color=INK, fill_opacity=1).stretch(0.55, 1)
    feed = Line(bowl.get_top(), bowl.get_top() + UP * 0.45, color=MUTED, stroke_width=5)
    tip = Dot(feed.get_end(), radius=0.08, color=RED_C)
    top = VGroup(bowl, feed, tip).rotate(-0.35)
    leg = Polygon([-0.12, 0, 0], [0.12, 0, 0], [0.4, -0.9, 0], [-0.4, -0.9, 0], stroke_width=0, fill_color=MUTED,
                  fill_opacity=1).next_to(bowl, DOWN, buff=-0.1)
    return VGroup(leg, top).scale(s)


def screen(w=3.4, h=2.1, color=INK):
    s = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=4,
                         fill_color="#0A101C", fill_opacity=1)
    neck = Rectangle(width=0.35, height=0.22, stroke_width=0, fill_color=MUTED, fill_opacity=1).next_to(s, DOWN, buff=0)
    base = RoundedRectangle(corner_radius=0.05, width=1.4, height=0.12, stroke_width=0, fill_color=MUTED,
                            fill_opacity=1).next_to(neck, DOWN, buff=0)
    g = VGroup(s, neck, base)
    g.s = s
    return g


def aerial(w=3.0, h=1.7):
    """A made-up satellite picture: fields, a road and a few buildings."""
    bg = Rectangle(width=w, height=h, stroke_width=0, fill_color="#24402F", fill_opacity=1)
    fields = VGroup(*[Rectangle(width=w * .3, height=h * .42, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x * w, y * h, 0])
                      for x, y, c in [(-.32, .25, "#35593F"), (.02, .25, "#2D4F55"), (.33, -.25, "#4A5E35"), (-.32, -.25, "#3F4A2E")]])
    road = Line([-w / 2, -0.05, 0], [w / 2, 0.08, 0], color=MUTED, stroke_width=7)
    bl = VGroup(*[Square(0.18, stroke_width=0, fill_color=INK, fill_opacity=.85).move_to([x, y, 0])
                  for x, y in [(.35, .35), (.65, .35), (.35, .6), (-.2, -.35), (-.5, -.5)]])
    return VGroup(bg, fields, road, bl)


def static(w=3.0, h=1.7, seed=1):
    r = np.random.RandomState(seed)
    return VGroup(*[Line([0, 0, 0], [r.uniform(.2, w * .5), 0, 0], color=r.choice([MUTED, INK, "#3A4458"]), stroke_width=3)
                    .move_to([r.uniform(-w * .25, w * .25), r.uniform(-h / 2, h / 2), 0]) for _ in range(34)])


def punch(w=6.4, h=2.7, text=None, seed=4):
    r = np.random.RandomState(seed)
    k = w / 6.4
    body = Polygon([-w / 2 + .35 * k, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [-w / 2, -h / 2, 0],
                   [-w / 2, h / 2 - .35 * k, 0], stroke_width=0, fill_color=CARD_C, fill_opacity=1)
    holes = VGroup()
    for i in range(40):
        for row in r.choice(8, r.randint(1, 3), replace=False):
            holes.add(Rectangle(width=.07 * k, height=.17 * k, stroke_width=0, fill_color=BG, fill_opacity=1)
                      .move_to([-w / 2 + (.3 + i * .149) * k, h / 2 - (.75 + row * .24) * k, 0]))
    g = VGroup(body, holes)
    if text:
        g.add(Text(text, font=MONO_FONT, font_size=24 * k, color=CARD_INK, weight=BOLD).move_to([0, h / 2 - .3 * k, 0]))
    return g


def clock_face(s=1.0, color=INK):
    c = Circle(radius=0.8, stroke_color=color, stroke_width=5, fill_color=PANEL, fill_opacity=1)
    ticks = VGroup(*[Line(UP * 0.62, UP * 0.75, stroke_width=4, color=color).rotate(i * PI / 6, about_point=ORIGIN) for i in range(12)])
    m = Line(ORIGIN, UP * 0.6, stroke_width=6, color=ACCENT)
    h = Line(ORIGIN, UP * 0.4, stroke_width=8, color=color)
    g = VGroup(c, ticks, h, m, Dot(ORIGIN, radius=0.07, color=color)).scale(s)
    g.m, g.h = m, h
    return g


def bulb(on=True, s=1.0):
    col = ACCENT if on else "#3A4458"
    g = VGroup()
    if on:
        g.add(*[Circle(radius=.45 + i * .15, stroke_width=0, fill_color=ACCENT, fill_opacity=.1) for i in range(3)])
    g.add(Circle(radius=.36, stroke_width=0, fill_color=col, fill_opacity=1),
          RoundedRectangle(corner_radius=.04, width=.3, height=.25, stroke_width=0, fill_color=MUTED, fill_opacity=1).shift(DOWN * .42))
    return g.scale(s)


def plane(s=1.0, color=INK):
    return VGroup(Ellipse(width=2.2, height=.34, stroke_width=0, fill_color=color, fill_opacity=1),
                  Polygon([.25, 0, 0], [-.35, 1, 0], [-.6, 1, 0], [-.3, 0, 0], [-.6, -1, 0], [-.35, -1, 0], stroke_width=0, fill_color=color, fill_opacity=1),
                  Polygon([-.8, 0, 0], [-1.05, .42, 0], [-1.2, .42, 0], [-1.05, 0, 0], [-1.2, -.42, 0], [-1.05, -.42, 0], stroke_width=0, fill_color=color, fill_opacity=1)).scale(s)


def digits(text, size=110, color=GREEN_C):
    t = mono(text, size, color)
    box = RoundedRectangle(corner_radius=.15, width=t.width + .7, height=t.height + .6, stroke_color=MUTED, stroke_width=3,
                           fill_color="#0A101C", fill_opacity=1)
    return VGroup(box, t.move_to(box))


def building(color=STEEL, w=1.6, h=1.3):
    b = Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1)
    win = VGroup(*[Square(.16, stroke_width=0, fill_color=ACCENT, fill_opacity=.9) for _ in range(8)]).arrange_in_grid(2, 4, buff=.15).move_to(b).shift(UP * .15)
    return VGroup(b, win)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        d = head("DECEMBER 31, 1999", 84)
        self.play(AddTextLetterByLetter(d), run_time=1.2)
        self.cue("Seven")
        c1 = VGroup(clock_face(1.15), label("Washington", 30, INK, BOLD)).arrange(DOWN, buff=.2).move_to(LEFT * 2.3 + UP * .2)
        c1[0].h.rotate(-7 * PI / 6, about_point=c1[0][0].get_center())
        self.play(FadeIn(c1, shift=UP * .2))
        self.cue("Midnight")
        c2 = VGroup(clock_face(1.15, ACCENT), label("Greenwich", 30, ACCENT, BOLD)).arrange(DOWN, buff=.2).move_to(RIGHT * 2.3 + UP * .2)
        self.play(FadeIn(c2, shift=UP * .2))
        self.cue("secret")
        di = dish(1.3).move_to(LEFT * 3.1 + DOWN * 1.1)
        sc = screen(4.0, 2.5).move_to(RIGHT * 1.6 + DOWN * .3)
        pic = aerial(3.7, 2.2).move_to(sc.s)
        self.play(FadeOut(c1), FadeOut(c2), FadeIn(di, shift=UP * .2), FadeIn(sc), FadeIn(pic))
        self.cue("spy satellites")
        sat = satellite(.8).move_to(LEFT * 3.0 + UP * 1.7)
        beam = DashedLine(sat.get_bottom(), di.get_top(), color=GREEN_C, stroke_width=5)
        self.play(FadeIn(sat, shift=DOWN * .2), Create(beam), run_time=.7)
        self.cue("suddenly stop")
        st = static(3.5, 2.0).move_to(sc.s)
        self.remove(pic)
        self.add(st)
        for i in range(3):
            n = static(3.5, 2.0, 2 + i).move_to(sc.s)
            self.remove(st)
            st = n
            self.add(st)
            self.wait(.13)
        self.cue("fine")
        self.play(FadeIn(tick(.8).next_to(sat, RIGHT, buff=.15)), run_time=.5)
        self.cue("failed")
        ns = title("NO PICTURE", 58, RED_C).move_to(sc.s)
        self.remove(st)
        self.play(FadeIn(ns, scale=1.3), sc.s.animate.set_stroke(RED_C), run_time=.5)
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        t = title("THE Y2K BUG", 130, ACCENT).move_to(UP * 1.0)
        self.play(FadeIn(t, scale=1.3), run_time=.6)
        sub = label("Y = year    2K = 2000", 34, MUTED).next_to(t, DOWN, buff=.25)
        self.play(FadeIn(sub))
        self.cue("lights")
        bl = VGroup(*[bulb(True, .9) for _ in range(7)]).arrange(RIGHT, buff=.15).move_to(DOWN * 1.4)
        fit(bl, 8.4)
        self.play(LaggedStart(*[FadeIn(b, scale=.5) for b in bl], lag_ratio=.12), run_time=1.0)
        self.cue("hoax")
        h = title("A HOAX?", 130, RED_C).move_to(UP * .9)
        self.play(FadeOut(VGroup(t, sub)), FadeIn(h, scale=1.4), run_time=.5)
        self.cue("go back")
        p = punch(5.8, 2.5, "19 57").move_to(DOWN * .1)
        yr = head("BACK TO THE 1950s", 70, ACCENT)
        self.play(FadeOut(h), FadeOut(bl), FadeIn(yr), run_time=.5)
        self.cue("card")
        self.play(FadeIn(p.rotate(.08), shift=LEFT * 2), run_time=.7)
        self.finish()


class Cards(TimedScene):
    def construct(self):
        t = head("THE PUNCHED CARD", 72, ACCENT)
        p = punch(7.6, 3.2, "SMITH JOHN  BORN 1957").move_to(UP * .2)
        self.play(FadeIn(t), FadeIn(p, shift=UP * .3))
        self.cue("eighty")
        br = Brace(p, DOWN, color=ACCENT)
        n = label("80 columns, and that's all", 34, ACCENT, BOLD).next_to(br, DOWN, buff=.12)
        self.play(GrowFromCenter(br), FadeIn(n))
        self.cue("expensive")
        ex = pill("memory = $$$", RED_C, 34, INK).move_to(p).shift(UP * .1)
        self.play(FadeIn(ex, scale=1.4), run_time=.5)
        self.cue("dropped")
        self.play(FadeOut(VGroup(p, br, n, ex, t)), run_time=.4)
        a = title("19", 220, MUTED)
        b = title("57", 220, ACCENT)
        g = VGroup(a, b).arrange(RIGHT, buff=.15).move_to(UP * .7)
        self.play(FadeIn(g), run_time=.4)
        x = Line(a.get_corner(DL) + DL * .15, a.get_corner(UR) + UR * .15, color=RED_C, stroke_width=14)
        self.play(Create(x), run_time=.5)
        self.cue("became")
        self.play(FadeOut(VGroup(a, x), shift=LEFT * .6), b.animate.move_to(UP * .7), run_time=.7)
        self.cue("sensible")
        s = label("2 columns saved, on every date", 36, GREEN_C, BOLD).move_to(DOWN * 1.5)
        self.play(FadeIn(s, shift=UP * .2))
        self.finish()


class Bemer(TimedScene):
    def construct(self):
        t = head("THE FIRST WARNING", 72)
        self.play(FadeIn(t))
        self.cue("Bemer")
        p = VGroup(person(ACCENT, 2.0), label("Bob Bemer, IBM", 30, ACCENT, BOLD)).arrange(DOWN, buff=.2).move_to(LEFT * 3.0)
        self.play(FadeIn(p, shift=UP * .2))
        self.cue("Mormons")

        def yr(s, pos, c=INK):
            return pill(s, PANEL, 30, c).move_to(pos)
        tree = VGroup(yr("1792", [1.9, 1.5, 0]), yr("1846", [.6, .2, 0]), yr("1851", [3.2, .2, 0]),
                      yr("1892", [.6, -1.1, 0]), yr("1901", [3.2, -1.1, 0]))
        ln = VGroup(*[Line(tree[a].get_bottom(), tree[b].get_top(), color=MUTED, stroke_width=3) for a, b in [(0, 1), (0, 2), (1, 3), (2, 4)]])
        self.play(LaggedStart(*[FadeIn(m) for m in [tree[0], ln[0], ln[1], tree[1], tree[2], ln[2], ln[3], tree[3], tree[4]]], lag_ratio=.15), run_time=1.6)
        self.cue("two digits")
        q = VGroup(pill("92", RED_C, 34, INK).move_to(tree[0]), pill("92", RED_C, 34, INK).move_to(tree[3]))
        self.play(FadeIn(q, scale=1.3), run_time=.5)
        self.cue("all four")
        tree[0][1].set_z_index(2), tree[3][1].set_z_index(2)
        self.play(FadeOut(q), VGroup(tree[0][0], tree[3][0]).animate.set_fill(SEA), run_time=.5)
        self.cue("warned")
        self.play(FadeOut(VGroup(tree, ln)))
        c1 = card([("1971", 46, ACCENT, BOLD), ("“What's the Date?”", 30, INK, NORMAL)], 4.6).move_to(RIGHT * 1.9 + UP * 1.1)
        self.play(FadeIn(c1, shift=LEFT * .2))
        self.cue("1979")
        c2 = card([("1979", 46, ACCENT, BOLD), ("“Time and the Computer”", 30, INK, NORMAL)], 4.6).move_to(RIGHT * 1.9 + DOWN * .7)
        self.play(FadeIn(c2, shift=LEFT * .2))
        self.cue("Hardly")
        self.play(VGroup(c1, c2).animate.set_opacity(.25), FadeIn(title("IGNORED", 80, RED_C).rotate(.1).move_to(RIGHT * 1.9 + UP * .2), scale=1.5), run_time=.5)
        self.finish()


class Standard(TimedScene):
    def construct(self):
        y = head("1967", 84, ACCENT)
        self.play(FadeIn(y))
        self.cue("White House")
        a = card([("White House", 32, INK, BOLD), ("settle it, please", 26, MUTED, NORMAL)], 3.5).move_to(LEFT * 2.6 + UP * 1.1)
        b = card([("Standards bureau", 32, INK, BOLD), ("2 digits or 4?", 26, MUTED, NORMAL)], 3.5, BLUE_C).move_to(RIGHT * 2.4 + UP * 1.1)
        self.play(FadeIn(a))
        self.cue("standards bureau")
        self.play(GrowArrow(Arrow(a.get_right(), b.get_left(), color=ACCENT, buff=.1)), FadeIn(b))
        self.cue("Pentagon")
        pen = VGroup(RegularPolygon(5, color=RED_C, stroke_width=10).scale(.75), label("Pentagon", 28, RED_C, BOLD)).arrange(DOWN, buff=.15).move_to(LEFT * 2.6 + DOWN * 1.3)
        self.play(FadeIn(pen, scale=.7))
        ar = Arrow(pen.get_right(), b.get_bottom() + LEFT * .5, color=RED_C, buff=.15)
        self.play(GrowArrow(ar))
        self.cue("kept")
        k = title("2 DIGITS STAY", 64, RED_C).move_to(RIGHT * 2.3 + DOWN * 1.4)
        fit(k, 4.2)
        self.play(FadeIn(k, scale=1.3), run_time=.5)
        self.cue("Thirty-two")
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.5)
        s = satellite(1.2).move_to(UP * 1.2)
        tt = VGroup(title("1967", 70, MUTED), Arrow(LEFT, RIGHT, color=MUTED), title("1999", 70, ACCENT)).arrange(RIGHT, buff=.3).move_to(DOWN * .9)
        self.play(FadeIn(tt), FadeIn(s))
        self.cue("satellite")
        self.play(s.animate.set_opacity(.2), FadeIn(cross(1.8).move_to(s)), run_time=.6)
        self.finish()


class Maths(TimedScene):
    def construct(self):
        t = head("HOW OLD ARE YOU?", 72, ACCENT)
        self.play(FadeIn(t))
        self.cue("subtracts")
        f = label("age  =  this year  −  birth year", 36, MUTED).move_to(UP * 1.75)
        self.play(FadeIn(f))
        self.cue("sixty-five")
        n = mono("99", 100, GREEN_C).move_to(LEFT * 3.4 + UP * .5)
        m = VGroup(mono("−", 90, INK), mono("65", 100, INK)).arrange(RIGHT, buff=.35).next_to(n, RIGHT, buff=.35)
        self.play(FadeIn(m))
        self.cue("ninety-nine")
        self.play(FadeIn(n, shift=DOWN * .3), run_time=.5)
        self.cue("Thirty-four")
        r = VGroup(mono("=", 90, GREEN_C), mono("34", 100, GREEN_C)).arrange(RIGHT, buff=.35).next_to(m, RIGHT, buff=.35)
        self.play(FadeIn(r, scale=1.2), run_time=.4)
        self.cue("Correct")
        tk = tick(1.2).next_to(r, DOWN, buff=.25)
        self.play(Create(tk), run_time=.4)
        self.cue("zero zero")
        n2 = mono("00", 100, RED_C).move_to(n)
        self.play(FadeOut(n, shift=UP * .5), FadeIn(n2, shift=UP * .5), FadeOut(r), FadeOut(tk), run_time=.5)
        self.cue("1900")
        c = VGroup(title("00", 64, RED_C), title("= 1900 ?", 64, INK)).arrange(RIGHT, buff=.3).move_to(DOWN * 1.3)
        self.play(FadeIn(c, shift=UP * .2))
        self.cue("Minus")
        r2 = VGroup(mono("=", 90, RED_C), mono("−65", 100, RED_C)).arrange(RIGHT, buff=.35).next_to(m, RIGHT, buff=.35)
        self.play(FadeIn(r2, scale=1.4), run_time=.5)
        self.play(Wiggle(r2), run_time=.8)
        self.finish()


class Bandar(TimedScene):
    def construct(self):
        t = head("WINONA, MINNESOTA", 68, MUTED)
        self.play(FadeIn(t))
        self.cue("Mary")
        env = VGroup(Rectangle(width=6.4, height=3.6, stroke_width=0, fill_color=CARD_C, fill_opacity=1),
                     title("WELCOME TO", 50, CARD_INK), title("KINDERGARTEN!", 74, RED_C),
                     label("Dear Mary Bandar", 32, CARD_INK, BOLD))
        VGroup(*env[1:]).arrange(DOWN, buff=.2).move_to(env[0])
        env.move_to(UP * .3).rotate(-.04)
        self.play(FadeIn(env, shift=UP * .8), run_time=.8)
        self.cue("computer")
        self.play(env.animate.scale(.55).move_to(LEFT * 2.7 + UP * .9))
        sc = digits("born: 88", 56).move_to(RIGHT * 2.1 + UP * .9)
        self.play(FadeIn(sc))
        self.cue("eighty-eight")
        a = VGroup(label("1988?", 40, GREEN_C, BOLD), label("1888?", 40, ACCENT, BOLD)).arrange(RIGHT, buff=.7).next_to(sc, DOWN, buff=.35)
        self.play(FadeIn(a, shift=DOWN * .2))
        self.cue("a hundred")
        big = title("AGE 104", 120, ACCENT).move_to(DOWN * 1.65)
        self.play(FadeIn(big, scale=1.4), a[0].animate.set_opacity(.25), run_time=.5)
        self.finish()


class Early(TimedScene):
    def construct(self):
        t = head("EARLY WARNING SIGNS", 70)
        self.play(FadeIn(t))
        self.cue("1997")
        nw = pill("Newsweek, 1997", MUTED, 28).move_to(UP * 2.0)
        self.play(FadeIn(nw))
        self.cue("Marks")
        tin = VGroup(RoundedRectangle(corner_radius=.12, width=2.2, height=1.7, stroke_color=INK, stroke_width=3, fill_color=RED_C, fill_opacity=1),
                     title("CORNED BEEF", 38, INK), label("best before: 00", 24, INK, BOLD))
        fit(tin[1], 1.8), fit(tin[2], 1.7)
        VGroup(tin[1], tin[2]).arrange(DOWN, buff=.12).move_to(tin[0])
        tin.scale(1.15).move_to(LEFT * 2.3 + UP * .2)
        self.play(FadeIn(tin, scale=.7))
        self.cue("destroyed")
        x = cross(3.0, INK, 9).set_stroke(opacity=.85).move_to(tin)
        self.play(Create(x), run_time=.5)
        self.cue("hundred years")
        l1 = label("“100 years old”", 32, RED_C, BOLD).next_to(tin, DOWN, buff=.3)
        self.play(FadeIn(l1))
        self.cue("Visa")
        cc = VGroup(RoundedRectangle(corner_radius=.15, width=3.4, height=2.1, stroke_width=0, fill_color=PANEL_C, fill_opacity=1),
                    RoundedRectangle(corner_radius=.05, width=.5, height=.38, stroke_width=0, fill_color=GOLD, fill_opacity=1).shift(LEFT * 1.2 + UP * .4),
                    mono("4000 1234 5678", 26, INK).shift(DOWN * .15), label("EXP 01/00", 28, ACCENT, BOLD).shift(RIGHT * .7 + DOWN * .7)).move_to(RIGHT * 2.3 + UP * .2)
        self.play(FadeIn(cc, shift=LEFT * .3), FadeOut(nw))
        self.cue("stop issuing")
        self.play(Circumscribe(cc[3], color=RED_C, buff=.12), run_time=1)
        self.cue("couldn't")
        l2 = label("card machine: error", 32, RED_C, BOLD).next_to(cc, DOWN, buff=.3)
        self.play(FadeIn(l2))
        self.finish()


class Chrysler(TimedScene):
    def construct(self):
        t = head("THE CAR PLANT TEST, 1997", 70, ACCENT)
        self.play(FadeIn(t))
        self.cue("plant")
        roof = Polygon(*[[x, y, 0] for x, y in [(-3.6, 0), (-3.6, .6), (-2.4, 1.2), (-2.4, .6), (-1.2, 1.2), (-1.2, .6), (0, 1.2), (0, .6), (1.2, 1.2), (1.2, .6), (2.4, 1.2), (2.4, .6), (3.6, 1.2), (3.6, 0)]],
                       stroke_width=0, fill_color=STEEL, fill_opacity=1)
        wall = Rectangle(width=7.2, height=2.0, stroke_width=0, fill_color="#434C5E", fill_opacity=1).next_to(roof, DOWN, buff=0)
        doors = VGroup(*[Rectangle(width=1.1, height=1.3, stroke_color=INK, stroke_width=3, fill_color=ACCENT, fill_opacity=.85).move_to([x, 0, 0]).align_to(wall, DOWN) for x in (-2.7, 2.7)])
        f = VGroup(roof, wall, doors).move_to(DOWN * .8)
        self.play(FadeIn(f, shift=UP * .3))
        self.cue("clocks")
        d = digits("23:59:59", 44).move_to(f[1]).shift(UP * .3)
        dl = label("31 Dec 1999", 28, INK, BOLD).next_to(d, DOWN, buff=.15)
        self.play(FadeIn(d), FadeIn(dl))
        self.cue("security")
        d2 = digits("00:00:00", 44, RED_C).move_to(d)
        dl2 = label("1 Jan 00", 28, RED_C, BOLD).move_to(dl)
        self.remove(d, dl)
        self.add(d2, dl2)
        self.play(doors.animate.set_fill(RED_C, 1), run_time=.4)
        self.cue("locked")
        locks = VGroup(*[VGroup(Arc(radius=.17, start_angle=0, angle=PI, color=INK, stroke_width=7).shift(UP * .12),
                                RoundedRectangle(corner_radius=.05, width=.55, height=.42, stroke_width=0, fill_color=INK, fill_opacity=1).shift(DOWN * .1)).move_to(q) for q in doors])
        self.play(FadeIn(locks, scale=1.8), run_time=.4)
        self.cue("Nobody")
        n = title("LOCKED IN", 90, RED_C).rotate(.05).move_to(UP * 1.55)
        self.play(FadeIn(n, scale=1.5), run_time=.4)
        self.finish()


class DeJager(TimedScene):
    def construct(self):
        bell = title("WARNING", 110, RED_C).move_to(UP * .4)
        self.play(FadeIn(bell, scale=1.3), run_time=.5)
        self.play(Wiggle(bell), run_time=1)
        self.cue("September")
        self.play(FadeOut(bell), run_time=.3)
        y = head("SEPTEMBER 6, 1993", 70, ACCENT)
        self.play(FadeIn(y))
        self.cue("Peter")
        p = VGroup(person(INK, 2.0), label("Peter de Jager", 30, INK, BOLD)).arrange(DOWN, buff=.2).move_to(LEFT * 3.1 + UP * .1)
        self.play(FadeIn(p, shift=UP * .2))
        self.cue("Doomsday", lead=.5)
        pg = Rectangle(width=4.2, height=3.9, stroke_width=0, fill_color=CARD_C, fill_opacity=1)
        hd = fit(title("DOOMSDAY 2000", 60, CARD_INK), 3.7).next_to(pg.get_top(), DOWN, buff=.3)
        ls = VGroup(*[Line(LEFT * 1.8, RIGHT * (1.8 if i % 4 else .8), color="#9C907A", stroke_width=5) for i in range(1, 10)]).arrange(DOWN, buff=.2, aligned_edge=LEFT).next_to(hd, DOWN, buff=.35)
        art = VGroup(pg, hd, ls).move_to(RIGHT * 1.9 + UP * .2)
        self.play(FadeIn(art.rotate(.03), shift=LEFT * .4))
        self.cue("fifty")
        self.play(FadeOut(p), FadeOut(art), run_time=.4)

        def bar(h, n, s, c, x):
            b = Rectangle(width=1.9, height=h, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x, -1.75, 0], aligned_edge=DOWN)
            return b, title(n, 46, c).next_to(b, UP, buff=.12), label(s, 26, INK, BOLD).next_to(b, DOWN, buff=.15)
        b1, n1, s1 = bar(.45, "$50–70bn", "first guess, 1993", BLUE_C, -2.2)
        b2, n2, s2 = bar(3.1, "$300–500bn", "later estimates", RED_C, 2.2)
        self.play(GrowFromEdge(b1, DOWN), FadeIn(n1), FadeIn(s1))
        self.cue("three hundred")
        self.play(GrowFromEdge(b2, DOWN), FadeIn(s2), run_time=1.0)
        self.play(FadeIn(n2))
        self.finish()


class Scale(TimedScene):
    def construct(self):
        a = VGroup(title("99", 150, MUTED), Arrow(LEFT * .8, RIGHT * .8, color=ACCENT, stroke_width=8), title("1999", 150, GREEN_C)).arrange(RIGHT, buff=.4).move_to(UP * .6)
        e = label("easy?", 40, MUTED).next_to(a, DOWN, buff=.4)
        self.play(FadeIn(a), run_time=.6)
        self.cue("two digits")
        self.play(FadeIn(e), run_time=.4)
        self.cue("buried")
        self.play(FadeOut(VGroup(a, e)), run_time=.3)
        r = np.random.RandomState(2)
        src = ["MOVE YY TO WS-DATE", "IF EXP-YR < CUR-YR", "COMPUTE AGE = YY - BY", "READ CUST-FILE", "PERFORM CALC-INT", "ADD 1 TO YY", "WRITE REPORT-LINE", "MOVE ZERO TO TOTAL"]
        rows = VGroup(*[mono(src[r.randint(8)] + ".  " + src[r.randint(8)] + ".", 24, "#3F8F68") for _ in range(22)]).arrange(DOWN, buff=.16, aligned_edge=LEFT)
        fit(rows, 8.8)
        rows.move_to(ORIGIN).align_to(UP * 2.3, UP)
        cover = Rectangle(width=15, height=1.6, stroke_width=0, fill_color=BG, fill_opacity=1).move_to(UP * 3.2)
        cover2 = Rectangle(width=15, height=1.6, stroke_width=0, fill_color=BG, fill_opacity=1).move_to(DOWN * 3.35)
        cover.set_z_index(2), cover2.set_z_index(2)
        t = head("BILLIONS OF LINES", 76, ACCENT).set_z_index(3)
        self.add(cover, cover2)
        self.play(FadeIn(rows), FadeIn(t), run_time=.5)
        self.cue("billions")
        self.play(rows.animate.shift(UP * 2.2), run_time=3.0, rate_func=linear)
        self.cue("deadline")
        self.play(rows.animate.set_opacity(.15), run_time=.3)
        d = digits("31.12.1999", 84, RED_C).set_z_index(3).move_to(UP * .2)
        self.play(FadeIn(d, scale=1.3), run_time=.5)
        self.cue("nobody")
        self.play(Wiggle(d), run_time=.8)
        self.finish()


class SocialSecurity(TimedScene):
    def construct(self):
        t = head("THE ONES WHO STARTED EARLY", 66, GREEN_C)
        self.play(FadeIn(t))
        self.cue("1989")
        ln = Line(LEFT * 4, RIGHT * 4, color=MUTED, stroke_width=6).move_to(UP * 1.2)
        a = VGroup(Dot(ln.get_start(), radius=.15, color=GREEN_C), title("1989", 48, GREEN_C).next_to(ln.get_start(), DOWN, buff=.2).shift(RIGHT * .3))
        b = VGroup(Dot(ln.get_end(), radius=.15, color=RED_C), title("2000", 48, RED_C).next_to(ln.get_end(), DOWN, buff=.2).shift(LEFT * .3))
        self.play(Create(ln), FadeIn(a), FadeIn(b))
        prog = Line(ln.get_start(), ln.point_from_proportion(.02), color=GREEN_C, stroke_width=12)
        self.add(prog)

        def stat(n, s, x):
            return VGroup(title(n, 72, ACCENT), label(s, 26, INK, BOLD)).arrange(DOWN, buff=.1).move_to([x, -1.0, 0])
        for cue_, n, s, x in [("three hundred", "300+", "critical systems", -3.1), ("thirty-five", "35M+", "lines of code", 0), ("seven hundred", "700", "programmers", 3.1)]:
            self.cue(cue_)
            self.play(FadeIn(stat(n, s, x), shift=UP * .2), run_time=.6)
        self.cue("October")
        pt = ln.point_from_proportion(.89)
        self.play(prog.animate.put_start_and_end_on(ln.get_start(), pt), run_time=1.0)
        o = pill("Oct 1998: payments ready", GREEN_C, 28).next_to(pt, UP, buff=.2).shift(LEFT * 1.5)
        self.play(FadeIn(o))
        self.finish()


class Fixes(TimedScene):
    def construct(self):
        t = head("TWO WAYS TO FIX IT", 72)
        self.play(FadeIn(t))
        self.cue("proper")
        a = VGroup(label("1. Four digits", 34, GREEN_C, BOLD), mono("57", 60, MUTED), Arrow(LEFT * .5, RIGHT * .5, color=GREEN_C), mono("1957", 60, GREEN_C)).arrange(RIGHT, buff=.35)
        fit(a, 8.6).move_to(UP * 1.1)
        self.play(FadeIn(a, shift=UP * .2))
        self.cue("Slow")
        s = VGroup(pill("slow", RED_C, 28, INK), pill("expensive", RED_C, 28, INK)).arrange(RIGHT, buff=.3).next_to(a, DOWN, buff=.35)
        self.play(FadeIn(s))
        self.cue("windowing")
        self.play(FadeOut(VGroup(a, s)), run_time=.3)
        w = label("2. Windowing", 38, ACCENT, BOLD).move_to(UP * 1.85)
        self.play(FadeIn(w))
        self.cue("cut-off")
        L0, R0 = -4.1, 4.1
        cx = L0 + (R0 - L0) * .2
        base = Line([L0, 0, 0], [R0, 0, 0], color=MUTED, stroke_width=4)
        lo = label("00", 30, INK, BOLD).next_to([L0, 0, 0], DOWN, buff=.65)
        hi = label("99", 30, INK, BOLD).next_to([R0, 0, 0], DOWN, buff=.65)
        cut = VGroup(Line([cx, -.7, 0], [cx, .8, 0], color=ACCENT, stroke_width=8), title("20", 50, ACCENT).move_to([cx, 1.15, 0]))
        self.play(Create(base), FadeIn(lo), FadeIn(hi), run_time=.5)
        self.play(FadeIn(cut, shift=DOWN * .3), run_time=.4)
        self.cue("Below")
        l = Rectangle(width=cx - L0, height=.9, stroke_width=0, fill_color=GREEN_C, fill_opacity=.9).move_to([(cx + L0) / 2, 0, 0])
        lt = title("20xx", 44, BG).move_to(l)
        self.play(GrowFromEdge(l, RIGHT), FadeIn(lt), run_time=.6)
        ex1 = mono("05 → 2005", 34, GREEN_C).move_to([-2.4, -1.85, 0])
        self.play(FadeIn(ex1))
        self.cue("Anything else")
        rr = Rectangle(width=R0 - cx, height=.9, stroke_width=0, fill_color=BLUE_C, fill_opacity=.9).move_to([(cx + R0) / 2, 0, 0])
        rt = title("19xx", 44, BG).move_to(rr)
        self.play(GrowFromEdge(rr, LEFT), FadeIn(rt), run_time=.6)
        self.play(FadeIn(mono("57 → 1957", 34, BLUE_C).move_to([2.2, -1.85, 0])))
        self.finish()


class Cost(TimedScene):
    def construct(self):
        t = head("THE BILL", 72, MUTED)
        self.play(FadeIn(t))
        self.cue("United")
        n = title("$100 BILLION", 140, ACCENT).move_to(UP * 1.2)
        fit(n, 8.0)
        s = label("United States alone, roughly", 32, INK, BOLD).next_to(n, DOWN, buff=.2)
        self.play(FadeIn(s))
        self.cue("a hundred")
        self.play(FadeIn(n, scale=1.3), run_time=.6)
        self.cue("Programmers")
        ic = VGroup(
            VGroup(Polygon([-.6, .25, 0], [0, .6, 0], [.6, .25, 0], stroke_width=0, fill_color=INK, fill_opacity=1), *[Rectangle(width=.14, height=.6, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([x, -.1, 0]) for x in (-.4, 0, .4)], Rectangle(width=1.2, height=.14, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([0, -.5, 0])),
            Polygon([.1, .65, 0], [-.4, -.1, 0], [-.05, -.1, 0], [-.15, -.65, 0], [.4, .12, 0], [.05, .12, 0], stroke_width=0, fill_color=INK, fill_opacity=1),
            VGroup(RoundedRectangle(corner_radius=.1, width=.65, height=1.2, stroke_width=0, fill_color=INK, fill_opacity=1), *[Dot([x, y, 0], radius=.05, color=BG) for x in (-.17, 0, .17) for y in (-.05, -.22, -.39)], Rectangle(width=.45, height=.28, stroke_width=0, fill_color=BG, fill_opacity=1).shift(UP * .35)),
            plane(.6))
        for i, m in enumerate(ic):
            m.scale(.85).move_to([-3.3 + 2.2 * i, -1.2, 0])
        for q, m in zip(["banks", "power", "phones", "planes"], ic):
            self.cue(q)
            self.play(FadeIn(m, scale=.6), run_time=.35)
        self.cue("one date")
        self.play(LaggedStart(*[Create(tick(.6).next_to(m, DOWN, buff=.2).set_y(-2.15)) for m in ic], lag_ratio=.25), run_time=1.3)
        self.finish()


class Koskinen(TimedScene):
    def construct(self):
        job = card([("WANTED:", 40, ACCENT, BOLD), ("one person to run", 32, INK, NORMAL), ("America's Y2K effort", 32, INK, NORMAL)], 4.4).move_to(RIGHT * 1.7 + UP * .6)
        self.play(FadeIn(job, shift=UP * .2))
        p = VGroup(person(ACCENT, 2.2), label("John Koskinen", 32, ACCENT, BOLD)).arrange(DOWN, buff=.2).move_to(LEFT * 2.9 + UP * .6)
        self.cue("Koskinen")
        self.play(FadeIn(p, shift=UP * .2))
        self.cue("czar")
        self.play(FadeOut(job), run_time=.2)
        z = title("Y2K CZAR", 100, INK).move_to(RIGHT * 1.8 + UP * .8)
        self.play(FadeIn(z, scale=1.3), run_time=.5)
        self.cue("safe to fly")
        self.play(FadeOut(p), FadeOut(z), run_time=.4)
        a = VGroup(Dot(radius=.16, color=ACCENT), label("Washington", 30, INK, BOLD)).arrange(DOWN, buff=.15).move_to(LEFT * 3.4 + DOWN * .9)
        b = VGroup(Dot(radius=.16, color=ACCENT), label("New York", 30, INK, BOLD)).arrange(DOWN, buff=.15).move_to(RIGHT * 3.4 + DOWN * .9)
        arc = ArcBetweenPoints(a[0].get_center(), b[0].get_center(), angle=-PI / 2.2, color=MUTED, stroke_width=4)
        self.play(FadeIn(a), FadeIn(b), Create(arc), run_time=.7)
        tt = head("THE LAST FLIGHT OF 1999", 66, ACCENT)
        self.cue("last flight")
        pl = plane(.65).move_to(arc.point_from_proportion(0)).rotate(.6)
        self.play(FadeIn(tt), FadeIn(pl), run_time=.4)
        base = plane(.65)

        def fly(m, a):
            m.become(base.copy().rotate(.6 - 1.2 * a).move_to(arc.point_from_proportion(a)))
        self.play(UpdateFromAlphaFunc(pl, fly), run_time=2.6)
        self.cue("coordination")
        self.play(*[FadeOut(m) for m in [a, b, arc, pl, tt]], run_time=.4)
        g = VGroup(*[RoundedRectangle(corner_radius=.05, width=.55, height=.36, stroke_color=INK, stroke_width=2, fill_color="#0A101C", fill_opacity=1) for _ in range(100)]).arrange_in_grid(8, 13, buff=.1).move_to(UP * .2)
        self.play(FadeIn(g), run_time=.5)
        self.cue("a hundred")
        self.play(LaggedStart(*[m.animate.set_fill(GREEN_C, .8) for m in g], lag_ratio=.01), run_time=1.3)
        self.play(FadeIn(head("ABOUT 100 DESKS", 66, GREEN_C)))
        self.finish()


class Midnight(TimedScene):
    def construct(self):
        t = head("MIDNIGHT", 84, ACCENT)
        self.play(FadeIn(t))
        names = ["New Zealand", "Australia", "Japan", "Europe", "America"]
        xs = np.linspace(-3.7, 3.7, 5)
        base = Line(LEFT * 4.4, RIGHT * 4.4, color=MUTED, stroke_width=3).move_to(DOWN * .35)
        off = VGroup(*[bulb(False, 1.15).move_to([x, .7, 0]) for x in xs])
        lb = VGroup(*[label(n.replace(" ", "\n"), 26, MUTED, BOLD).move_to([x, -.55, 0], aligned_edge=UP) for n, x in zip(names, xs)])
        self.play(FadeIn(off), FadeIn(lb), Create(base))

        def light(i):
            on = bulb(True, 1.15).move_to([xs[i], .7, 0])
            on[-1].move_to(off[i][-1])
            on[-2].move_to(off[i][-2])
            self.play(FadeIn(on), lb[i].animate.set_color(INK), run_time=.35)
        self.cue("lights stayed")
        light(0)
        for i in range(1, 5):
            self.cue(names[i])
            light(i)
        self.cue("Planes")
        p = plane(.6).move_to(LEFT * 4.2 + DOWN * 1.7)
        self.add(p)
        self.play(p.animate.move_to(RIGHT * 3.6 + DOWN * 1.5), run_time=1.1, rate_func=linear)
        self.cue("No disaster")
        n = title("NO DISASTER", 80, GREEN_C).move_to(DOWN * 2.0)
        self.play(FadeIn(n, scale=1.3), FadeOut(p), run_time=.4)
        self.finish()


class Satellite(TimedScene):
    def construct(self):
        di = dish(1.2).move_to(LEFT * 3.0 + DOWN * .4)
        sat = satellite(.9).move_to(LEFT * 2.6 + UP * 2.3)
        sc = screen(3.8, 2.4, RED_C).move_to(RIGHT * 1.8 + UP * .6)
        st = static(3.3, 1.9, 8).move_to(sc.s)
        self.play(FadeIn(di), FadeIn(sat), FadeIn(sc), FadeIn(st))
        self.cue("hours")
        h = pill("no pictures: for hours", RED_C, 30, INK).next_to(sc, DOWN, buff=.3)
        self.play(FadeIn(h))
        self.cue("two days")
        h2 = pill("back to normal: about 2 days", ACCENT, 30).next_to(h, DOWN, buff=.2)
        self.play(FadeIn(h2))
        self.cue("repair itself")
        self.play(*[FadeOut(m) for m in [di, sat, sc, st, h, h2]], run_time=.4)
        t = head("THE REPAIR DID IT", 80, RED_C)
        self.play(FadeIn(t, scale=1.2), run_time=.5)
        self.cue("piece")
        pcs = VGroup(*[VGroup(RoundedRectangle(corner_radius=.12, width=1.9, height=1.2, stroke_color=BLUE_C, stroke_width=4, fill_color=PANEL, fill_opacity=1), label(f"part {i}", 30, INK, BOLD).shift(UP * .25)) for i in (1, 2, 3, 4)]).arrange(RIGHT, buff=.35).move_to(UP * .6)
        self.play(FadeIn(pcs), run_time=.4)
        self.play(LaggedStart(*[Create(tick(.55).move_to(p).shift(DOWN * .25)) for p in pcs], lag_ratio=.2), run_time=.9)
        self.cue("whole")
        bx = SurroundingRectangle(pcs, color=RED_C, buff=.2, stroke_width=6)
        q = title("ALL TOGETHER? NOT TESTED", 60, RED_C).move_to(DOWN * 1.5)
        fit(q, 8.6)
        self.play(Create(bx), FadeIn(q, shift=UP * .2), run_time=.7)
        self.finish()


class Small(TimedScene):
    def construct(self):
        self.play(FadeIn(head("SMALLER SLIPS", 72, ACCENT)))
        self.cue("Albany")
        cas = VGroup(RoundedRectangle(corner_radius=.1, width=3.2, height=1.9, stroke_color=INK, stroke_width=3, fill_color="#20242E", fill_opacity=1),
                     RoundedRectangle(corner_radius=.06, width=2.3, height=.75, stroke_width=0, fill_color=INK, fill_opacity=.9).shift(UP * .35),
                     *[Circle(radius=.24, stroke_color=INK, stroke_width=4, fill_color=BG, fill_opacity=1).shift(DOWN * .45 + RIGHT * x) for x in (-.75, .75)],
                     label("VIDEO", 30, BG, BOLD).shift(UP * .35)).move_to(LEFT * 2.5 + UP * .8)
        self.play(FadeIn(cas, shift=RIGHT * .3))
        self.cue("hundred years")
        l = label("100 years late", 38, RED_C, BOLD).move_to(RIGHT * 2.1 + UP * 1.3)
        self.play(FadeIn(l))
        self.cue("ninety-one")
        n = title("$91,250", 110, ACCENT).move_to(RIGHT * 2.1 + UP * .2)
        self.play(FadeIn(n, scale=1.3), run_time=.5)
        self.cue("forty-five")
        self.play(FadeOut(VGroup(cas, l, n)), run_time=.4)
        sc = screen(7.2, 3.1).move_to(DOWN * .1)
        u = label("US Naval Observatory countdown", 28, MUTED).next_to(sc.s.get_top(), DOWN, buff=.3)
        self.play(FadeIn(sc), FadeIn(u))
        self.cue("master")
        ck = clock_face(.75, GREEN_C).move_to(sc.s).shift(DOWN * .3)
        self.play(FadeIn(ck))
        self.cue("nineteen")
        d = mono("Jan 1, 19100", 70, RED_C).move_to(sc.s).shift(DOWN * .25)
        fit(d, 6.6)
        self.play(FadeOut(ck), FadeIn(d, scale=1.2), run_time=.5)
        self.finish()


class Serious(TimedScene):
    def construct(self):
        t = head("MORE SERIOUS", 72, RED_C)
        self.play(FadeIn(t))
        self.cue("fifteen")

        def tower():
            return VGroup(Polygon([-.45, -.6, 0], [-.25, .1, 0], [-.32, .6, 0], [.32, .6, 0], [.25, .1, 0], [.45, -.6, 0], stroke_width=0, fill_color=MUTED, fill_opacity=1))
        g = VGroup(*[tower() for _ in range(15)]).arrange_in_grid(3, 5, buff=.22).scale(.8).move_to(LEFT * 2.3 + DOWN * .2)
        n = VGroup(title("15", 120, ACCENT), label("reactor shutdowns", 32, INK, BOLD)).arrange(DOWN, buff=.1).move_to(RIGHT * 2.4 + UP * .9)
        self.play(LaggedStart(*[FadeIn(m, scale=.5) for m in g], lag_ratio=.05), FadeIn(n), run_time=1.1)
        self.cue("Spain")
        c = label("Spain · Ukraine · Japan · USA", 28, MUTED, BOLD).next_to(n, DOWN, buff=.4)
        fit(c, 4.3)
        self.play(FadeIn(c), LaggedStart(*[m.animate.set_color(RED_C) for m in g], lag_ratio=.05), run_time=1.2)
        self.cue("Britain")
        self.play(FadeOut(VGroup(g, n, c)), run_time=.4)
        rw = Polygon([-1.1, 1.6, 0], [1.1, 1.6, 0], [3.4, -2.2, 0], [-3.4, -2.2, 0], stroke_width=0, fill_color="#2A3140", fill_opacity=1)
        dash = VGroup(*[Rectangle(width=.1 + .05 * i, height=.35 + .07 * i, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([0, 1.2 - i * .75, 0]) for i in range(5)])
        self.play(FadeIn(rw), FadeIn(dash))
        self.cue("visibility")
        v = pill("visibility: ---", RED_C, 34, INK).move_to(UP * .7)
        self.play(FadeIn(v))
        self.cue("no risk")
        s = pill("no risk to aircraft", GREEN_C, 34).move_to(DOWN * .4)
        self.play(FadeIn(s))
        self.cue("real failures")
        self.play(Indicate(v, color=RED_C))
        self.finish()


class LeapDay(TimedScene):
    def construct(self):
        t = head("THE SECOND TRAP", 72, ACCENT)
        self.play(FadeIn(t))
        self.cue("Century")
        r = VGroup(*[VGroup(title(y, 60, INK), label(s, 30, c, BOLD)).arrange(DOWN, buff=.15) for y, s, c in
                     [("1800", "no leap day", MUTED), ("1900", "no leap day", MUTED), ("2000", "leap day!", GREEN_C)]]).arrange(RIGHT, buff=1.0).move_to(UP * 1.1)
        self.play(FadeIn(r[0]))
        self.cue("1900")
        self.play(FadeIn(r[1]))
        self.cue("four hundred")
        f = mono("2000 ÷ 400 = 5", 48, GREEN_C).move_to(DOWN * .5)
        self.play(FadeIn(f))
        self.cue("So 2000")
        self.play(FadeIn(r[2], scale=1.2))
        self.cue("twenty-ninth")
        cal = VGroup(RoundedRectangle(corner_radius=.1, width=2.1, height=1.7, stroke_width=0, fill_color=CARD_C, fill_opacity=1),
                     Rectangle(width=2.1, height=.48, stroke_width=0, fill_color=RED_C, fill_opacity=1).shift(UP * .61),
                     label("FEB 2000", 24, INK, BOLD).shift(UP * .61), title("29", 80, CARD_INK).shift(DOWN * .25)).move_to(DOWN * 1.55)
        self.play(FadeOut(f), FadeIn(cal, shift=UP * .2))
        self.cue("half the rule")
        self.play(Indicate(cal[3], color=RED_C, scale_factor=1.2))
        self.cue("tested")
        self.play(Create(tick(1.2).next_to(cal, RIGHT, buff=.4)))
        self.finish()


class Hoax(TimedScene):
    def construct(self):
        h = title("“IT WAS A HOAX”", 110, RED_C).move_to(UP * .6)
        fit(h, 8.6)
        ok = VGroup(*[tick(1.1) for _ in range(5)]).arrange(RIGHT, buff=.6).move_to(UP * .6)
        self.play(LaggedStart(*[Create(k) for k in ok], lag_ratio=.15), run_time=.8)
        self.cue("decided")
        self.remove(ok, *ok)
        self.play(FadeIn(h, scale=1.2), run_time=.6)
        self.cue("prevention")
        self.play(h.animate.scale(.45).to_edge(UP, buff=.4).set_color(MUTED), run_time=.5)

        def flow(a, b, c, y):
            x = card([(a, 30, INK, BOLD)], 3.0, c)
            z = card([(b, 30, c, BOLD)], 3.4, c)
            g = VGroup(x, Arrow(LEFT * .6, RIGHT * .6, color=c), z).arrange(RIGHT, buff=.2)
            return fit(g, 8.4).move_to(UP * y)
        f1 = flow("years of repairs", "nothing happens", GREEN_C, 1.1)
        self.play(FadeIn(f1[0]), run_time=.4)
        self.cue("nothing")
        self.play(GrowArrow(f1[1]), FadeIn(f1[2]), run_time=.5)
        self.cue("looks")
        f2 = flow("no danger?", "nothing happens", RED_C, -.5)
        self.play(FadeIn(f2), run_time=.6)
        self.cue("never any")
        q = title("THEY LOOK THE SAME", 70, ACCENT).move_to(DOWN * 1.9)
        self.play(FadeIn(q, scale=1.2), Circumscribe(f1[2], color=ACCENT), Circumscribe(f2[2], color=ACCENT), run_time=.9)
        self.finish()


class Debate(TimedScene):
    def construct(self):
        t = head("WAS MONEY WASTED?", 74)
        self.play(FadeIn(t))
        self.cue("Kappelman")
        self.play(FadeIn(label("Leon Kappelman's estimate", 30, MUTED, BOLD).move_to(UP * 1.75)))
        self.cue("eighty")
        W = 8.4
        a = Rectangle(width=W * .8, height=1.1, stroke_width=0, fill_color=GREEN_C, fill_opacity=1)
        m = Rectangle(width=W * .1, height=1.1, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        b = Rectangle(width=W * .1, height=1.1, stroke_width=0, fill_color=RED_C, fill_opacity=1)
        bar = VGroup(a, m, b).arrange(RIGHT, buff=0).move_to(UP * .75)
        self.play(GrowFromEdge(a, LEFT), run_time=.8)
        self.play(FadeIn(title("80–90% WELL SPENT", 50, BG).move_to(a)), FadeIn(m))
        self.cue("some wasn't")
        self.play(FadeIn(b), FadeIn(label("the rest: wasted", 28, RED_C, BOLD).next_to(bar, DOWN, buff=.15).align_to(bar, RIGHT)))
        self.cue("started late")
        e = VGroup(person(BLUE_C, 1.2), label("early starters", 26, BLUE_C, BOLD)).arrange(DOWN, buff=.12).move_to(LEFT * 3.1 + DOWN * 1.5)
        l = VGroup(person(INK, 1.2), label("late starters", 26, INK, BOLD)).arrange(DOWN, buff=.12).move_to(RIGHT * 3.1 + DOWN * 1.5)
        self.play(FadeIn(e), FadeIn(l))
        self.cue("tools")
        ar = Arrow(e.get_right(), l.get_left(), color=ACCENT, buff=.2)
        self.play(GrowArrow(ar), FadeIn(label("ready-made fixes", 28, ACCENT, BOLD).next_to(ar, UP, buff=.08)))
        self.finish()


class Meters(TimedScene):
    def construct(self):
        t0 = head("THE SHORTCUT BITES BACK", 70, RED_C)
        self.play(FadeIn(t0))
        self.cue("windows")
        n = VGroup(title("WINDOW", 64, MUTED), title("2020", 130, ACCENT)).arrange(RIGHT, buff=.4).move_to(UP * .5)
        self.play(FadeIn(n))
        self.cue("broke")
        cr = VMobject(color=RED_C, stroke_width=8).set_points_as_corners([n[1].get_top() + UP * .1, n[1].get_center() + LEFT * .25 + UP * .2, n[1].get_center() + RIGHT * .2, n[1].get_bottom() + DOWN * .1])
        self.play(Create(cr), run_time=.5)
        self.cue("New York")
        self.play(FadeOut(VGroup(n, cr, t0)), run_time=.4)

        def meter():
            return VGroup(Rectangle(width=.22, height=1.1, stroke_width=0, fill_color=MUTED, fill_opacity=1).shift(DOWN * 1.2),
                          RoundedRectangle(corner_radius=.2, width=1.1, height=1.5, stroke_width=0, fill_color=STEEL, fill_opacity=1),
                          Rectangle(width=.8, height=.45, stroke_width=0, fill_color=GREEN_C, fill_opacity=1).shift(UP * .3),
                          Rectangle(width=.6, height=.08, stroke_width=0, fill_color=BG, fill_opacity=1).shift(DOWN * .25))
        ms = VGroup(*[meter() for _ in range(5)]).arrange(RIGHT, buff=.65).move_to(DOWN * .7)
        self.play(FadeIn(ms, shift=UP * .2))
        self.cue("fourteen")
        t = head("14,000 PARKING METERS", 70, ACCENT)
        self.play(FadeIn(t))
        self.cue("stopped")
        self.play(*[m[2].animate.set_fill(RED_C) for m in ms], *[FadeIn(cross(.9, INK, 7).move_to(m[2])) for m in ms], run_time=.5)
        self.cue("first of January")
        self.play(FadeIn(pill("card payments: valid to 1 Jan 2020", RED_C, 30, INK).move_to(UP * 1.4)))
        self.finish()


class Y2038(TimedScene):
    def construct(self):
        t = head("THE NEXT ONE: 2038", 76, RED_C)
        self.play(FadeIn(t))
        self.cue("seconds")
        l = label("seconds since January 1, 1970", 32, MUTED, BOLD).move_to(UP * 1.75)
        c = ValueTracker(2147483600)
        n = always_redraw(lambda: mono(f"{int(c.get_value()):,}", 62, GREEN_C).move_to(UP * .95))
        self.play(FadeIn(l), FadeIn(n))
        self.cue("thirty-two")
        bits = VGroup(*[Square(.24, stroke_color=INK, stroke_width=1.5, fill_color=GREEN_C, fill_opacity=.15) for _ in range(32)]).arrange(RIGHT, buff=.03).move_to(DOWN * .05)
        self.play(FadeIn(bits), c.animate.set_value(2147483630), run_time=1.2)
        self.cue("nineteenth")
        d = title("19 JAN 2038, 03:14:07", 60, ACCENT).move_to(DOWN * 1.0)
        self.play(FadeIn(d))
        self.play(c.animate.set_value(2147483647), run_time=1.8, rate_func=linear)
        self.cue("full")
        self.play(*[b.animate.set_fill(RED_C, .9) for b in bits[1:]], run_time=.4)
        self.cue("jumps")
        n.clear_updaters()
        n2 = mono("−2,147,483,648", 62, RED_C).move_to(n)
        self.play(FadeOut(n), FadeIn(n2), FadeOut(d), FadeIn(title("DECEMBER 1901", 76, RED_C).move_to(DOWN * 1.05), scale=1.3), run_time=.5)
        self.cue("sixty-four")
        self.play(FadeIn(pill("the fix: 64 bits", GREEN_C, 32).move_to(DOWN * 2.1)))
        self.finish()


class Callback(TimedScene):
    def construct(self):
        di = dish(1.4).move_to(LEFT * 2.8 + DOWN * .2)
        sc = screen(3.8, 2.4, RED_C).move_to(RIGHT * 1.8 + UP * .5)
        np_ = title("NO PICTURE", 54, RED_C).move_to(sc.s)
        self.play(FadeIn(di), FadeIn(sc), FadeIn(np_))
        self.cue("everywhere")
        self.play(FadeOut(di), FadeOut(sc), FadeOut(np_), run_time=.3)
        g = VGroup(*[screen(1.35, .85, RED_C).scale(.95) for _ in range(15)]).arrange_in_grid(3, 5, buff=.3).move_to(UP * .5)
        for s in g:
            s.add(cross(.7, RED_C, 6).move_to(s[0]))
        self.play(FadeIn(g), run_time=.4)
        self.cue("didn't")
        self.play(*[s[0].animate.set_stroke(GREEN_C) for s in g], *[Transform(s[3], tick(.5).move_to(s[0])) for s in g], run_time=.7)
        self.cue("thousands")
        self.play(g.animate.scale(.6).move_to(UP * 2.05), run_time=.4)
        ppl = VGroup(*[person(ACCENT if i % 4 == 0 else INK, .75) for i in range(26)]).arrange_in_grid(2, 13, buff=.25).move_to(DOWN * .45)
        fit(ppl, 8.6)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * .2) for p in ppl], lag_ratio=.03), run_time=1.0)
        self.cue("parade")
        pa = title("NO PARADE", 72, MUTED).move_to(DOWN * 2.1)
        self.play(FadeIn(pa), run_time=.4)
        self.cue("Maybe")
        r = np.random.RandomState(5)
        conf = VGroup(*[Rectangle(width=.14, height=.22, stroke_width=0, fill_color=r.choice([ACCENT, RED_C, BLUE_C, GREEN_C]), fill_opacity=1).rotate(r.uniform(0, 3)).move_to([r.uniform(-4.5, 4.5), r.uniform(3.6, 6.5), 0]) for _ in range(70)])
        th = title("THANK YOU", 78, ACCENT).move_to(DOWN * 2.1)
        self.add(conf)
        self.play(conf.animate.shift(DOWN * 4.6), FadeOut(pa), FadeIn(th, scale=1.3), run_time=1.5, rate_func=linear)
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        h = label("Next time", 34, MUTED).to_edge(UP, buff=.45)
        self.play(FadeIn(h))
        self.cue("beach")
        sea = Rectangle(width=15, height=1.2, stroke_width=0, fill_color=SEA, fill_opacity=1).move_to(UP * 1.7)
        sand = Rectangle(width=15, height=5.1, stroke_width=0, fill_color="#D9B97A", fill_opacity=1).next_to(sea, DOWN, buff=0)
        sun = Circle(radius=.4, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to(RIGHT * 3.6 + UP * 2.85)
        self.play(FadeIn(sun), FadeIn(sea), FadeIn(sand))
        self.cue("drags")
        ws = [.1, .22, .1, .32]
        x, ls = -1.5, VGroup()
        for w in ws:
            ls.add(RoundedRectangle(corner_radius=.05, width=w, height=2.4, stroke_width=0, fill_color="#8A6A35", fill_opacity=1).move_to([x, -.7, 0]))
            x += .95
        self.play(*[GrowFromEdge(l, UP) for l in ls], run_time=1.6)
        self.cue("everything")
        self.play(Indicate(ls, color=BG, scale_factor=1.1))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: a huge cracked clock display, three big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.4 + UP * .1
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=RED_C, fill_opacity=.07) for r in np.linspace(1.0, 4.6, 10)]).move_to(c)
        body = RoundedRectangle(corner_radius=.3, width=5.9, height=4.1, stroke_color=INK, stroke_width=10, fill_color="#0A101C", fill_opacity=1)
        n = title("1900", 250, RED_C)
        fit(n, 4.7).move_to(body).shift(UP * .4)
        s = mono("JAN 1", 56, MUTED).move_to(body).shift(DOWN * 1.5)
        foot = VGroup(Rectangle(width=.9, height=.5, stroke_width=0, fill_color=MUTED, fill_opacity=1), RoundedRectangle(corner_radius=.1, width=3, height=.28, stroke_width=0, fill_color=MUTED, fill_opacity=1)).arrange(DOWN, buff=0).next_to(body, DOWN, buff=0)
        mon = VGroup(body, foot, n, s).rotate(.08).move_to(c)
        self.add(glow, mon)
        yt = Text("MIDNIGHT · Y2K", font=TITLE_FONT, font_size=52, color=BG)
        p = RoundedRectangle(corner_radius=.15, width=yt.width + .6, height=yt.height + .35, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yt.move_to(p))
        words = VGroup(title("IT WAS", 170, INK), title("REAL!", 260, ACCENT)).arrange(DOWN, buff=.08, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=.3, aligned_edge=LEFT).to_edge(LEFT, buff=.5)
        fit(left, 5.6).to_edge(LEFT, buff=.5)
        self.add(left)
