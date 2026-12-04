from pipeline.style import *  # noqa: F401,F403


# ---------- local building blocks ----------
def rocket(h=4.0, color=INK, fill=PANEL):
    """Ariane 5-like: tall core stage with two side boosters."""
    w = h * 0.16
    core = RoundedRectangle(corner_radius=w * 0.2, width=w, height=h * 0.78, stroke_color=color, stroke_width=4,
                            fill_color=fill, fill_opacity=1)
    nose = Polygon(core.get_corner(UL), core.get_corner(UR), core.get_top() + UP * h * 0.22,
                   stroke_color=color, stroke_width=4, fill_color=fill, fill_opacity=1)
    nose.round_corners(0.08)
    bw = w * 0.55
    boosters = VGroup()
    for side in (LEFT, RIGHT):
        b = RoundedRectangle(corner_radius=bw * 0.4, width=bw, height=h * 0.62, stroke_color=color, stroke_width=4,
                             fill_color=fill, fill_opacity=1)
        b.next_to(core, side, buff=0.02).align_to(core, DOWN).shift(DOWN * h * 0.02)
        tip = Triangle(stroke_color=color, stroke_width=4, fill_color=fill, fill_opacity=1)
        tip.stretch_to_fit_width(bw).stretch_to_fit_height(h * 0.1).next_to(b, UP, buff=0)
        boosters.add(VGroup(b, tip))
    band = Line(core.get_left(), core.get_right(), color=ACCENT, stroke_width=5).shift(UP * h * 0.12)
    g = VGroup(boosters, core, nose, band)
    g.core, g.boosters = core, boosters
    return g


def flame(width=0.5, height=1.0, color=ACCENT):
    f = VGroup(
        Polygon(LEFT * width / 2, RIGHT * width / 2, DOWN * height, stroke_width=0, fill_color=color, fill_opacity=1),
        Polygon(LEFT * width / 4, RIGHT * width / 4, DOWN * height * 0.55, stroke_width=0, fill_color=INK,
                fill_opacity=1),
    )
    return f


def rocket_with_flames(h=4.0):
    r = rocket(h)
    fl = VGroup(*[flame(0.32 * h / 4, 0.9 * h / 4).next_to(b[0], DOWN, buff=0) for b in r.boosters],
                flame(0.4 * h / 4, 0.7 * h / 4, RED_C).next_to(r.core, DOWN, buff=0))
    g = VGroup(fl, r)
    g.rocket, g.flames = r, fl
    return g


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


def bit_box(n, cell=0.22, color=BLUE_C, rows=1):
    """A 'box' of n bit cells (drawn in `rows` rows)."""
    per = n // rows
    cells = VGroup(*[Square(cell, stroke_color=color, stroke_width=2, fill_color=PANEL, fill_opacity=1)
                     for _ in range(n)]).arrange_in_grid(rows, per, buff=0.03)
    frame = SurroundingRectangle(cells, color=color, buff=0.08, stroke_width=4, corner_radius=0.08)
    g = VGroup(frame, cells)
    g.cells, g.frame = cells, frame
    return g


def sri_box(name="SRI", color=BLUE_C, w=2.4, h=1.6):
    box = RoundedRectangle(corner_radius=0.15, width=w, height=h, stroke_color=color, stroke_width=4,
                           fill_color=PANEL, fill_opacity=1)
    gyro = VGroup(Circle(radius=h * 0.22, color=color, stroke_width=3),
                  Ellipse(width=h * 0.44, height=h * 0.16, color=color, stroke_width=3),
                  Dot(radius=0.05, color=color)).move_to(box.get_center() + UP * h * 0.12)
    t = label(name, 24, INK, BOLD).next_to(gyro, DOWN, buff=0.08)
    g = VGroup(box, gyro, t)
    g.box, g.gyro = box, gyro
    return g


def chip(text, color=INK, w=2.6, h=1.4, size=26):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=4,
                           fill_color=PANEL, fill_opacity=1)
    pins = VGroup(*[Line(UP * 0.0, UP * 0.18, color=color, stroke_width=3).move_to(box.get_top() + RIGHT * x + UP * 0.09)
                    for x in np.linspace(-w / 2 + 0.3, w / 2 - 0.3, 6)],
                  *[Line(UP * 0.0, UP * 0.18, color=color, stroke_width=3).move_to(box.get_bottom() + RIGHT * x + DOWN * 0.09)
                    for x in np.linspace(-w / 2 + 0.3, w / 2 - 0.3, 6)])
    t = label(text, size, color, BOLD).move_to(box)
    if t.width > w - 0.3:
        t.scale_to_fit_width(w - 0.3)
    g = VGroup(pins, box, t)
    g.box, g.txt = box, t
    return g


def satellite(s=0.6, color=INK):
    body = Square(s, stroke_color=color, stroke_width=3, fill_color=ACCENT, fill_opacity=1)
    wings = VGroup(*[Rectangle(width=s * 1.2, height=s * 0.45, stroke_color=color, stroke_width=2, fill_color=BLUE_C,
                               fill_opacity=0.8).next_to(body, d, buff=0.08) for d in (LEFT, RIGHT)])
    return VGroup(wings, body)


def ground(y=-2.2, w=12):
    return Line(LEFT * w / 2 + UP * y, RIGHT * w / 2 + UP * y, color=MUTED, stroke_width=4)


def year_title(text, size=80, color=INK):
    return title(text, size, color).to_edge(UP, buff=0.35)


def person(color=INK, h=1.4):
    head = Circle(radius=h * 0.16, stroke_width=0, fill_color=color, fill_opacity=1)
    body = RoundedRectangle(corner_radius=h * 0.15, width=h * 0.5, height=h * 0.55, stroke_width=0,
                            fill_color=color, fill_opacity=1)
    head.next_to(body, UP, buff=0.06)
    return VGroup(head, body)


def odometer(digits, color=INK, s=0.8):
    cells = VGroup()
    for d in digits:
        box = RoundedRectangle(corner_radius=0.08, width=s, height=s * 1.25, stroke_color=MUTED, stroke_width=3,
                               fill_color="#05080F", fill_opacity=1)
        t = Text(d, font=MONO_FONT, font_size=int(60 * s / 0.8), color=color, weight=BOLD).move_to(box)
        cells.add(VGroup(box, t))
    return cells.arrange(RIGHT, buff=0.06)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        date = year_title("4 जून 1996", 88)
        self.play(AddTextLetterByLetter(date), run_time=0.9)
        self.cue("फ़्रेंच")
        place = pill("कुरू, फ़्रेंच गयाना", ACCENT, 30).next_to(date, DOWN, buff=0.2)
        gr = ground(-2.3)
        pad = Rectangle(width=2.6, height=0.25, stroke_width=0, fill_color=MUTED, fill_opacity=1).move_to(DOWN * 2.17)
        self.play(FadeIn(place, shift=DOWN * 0.2), Create(gr), FadeIn(pad))
        self.cue("यूरोप")
        rk = rocket(3.0).next_to(pad, UP, buff=0)
        name = VGroup(title("एरियन 5", 60, INK), label("पहली उड़ान", 28, MUTED)).arrange(DOWN, buff=0.05)
        name.move_to(RIGHT * 3.8 + DOWN * 0.6)
        self.play(FadeIn(rk, shift=UP * 0.3), FadeIn(name))
        self.cue("उड़ता")
        fl = VGroup(*[flame(0.24, 0.7).next_to(b[0], DOWN, buff=0) for b in rk.boosters],
                    flame(0.3, 0.5, RED_C).next_to(rk.core, DOWN, buff=0))
        ship = VGroup(fl, rk)
        self.play(FadeIn(fl), run_time=0.3)
        self.play(ship.animate.shift(UP * 0.8), FadeOut(place), run_time=1.6, rate_func=rush_into)
        self.cue("सैंतीस")
        clock = ValueTracker(0)
        t = always_redraw(lambda: title(f"T+{int(clock.get_value()):02d} सेकंड", 60, GREEN_C).move_to(LEFT * 4.0 + DOWN * 0.6))
        ok = label("सब ठीक", 30, GREEN_C).move_to(LEFT * 4.0 + DOWN * 1.4)
        self.add(t)
        self.play(clock.animate.set_value(37), FadeIn(ok), ship.animate.shift(UP * 0.2).scale(0.8), run_time=2.0)
        self.cue("मुड़ता")
        self.remove(t)
        t2 = title("T+37 सेकंड", 60, RED_C).move_to(LEFT * 4.0 + DOWN * 0.6)
        self.add(t2)
        self.play(FadeOut(ok), Rotate(ship, -1.1), ship.animate.shift(RIGHT * 0.6), run_time=0.8)
        self.cue("बिखर")
        c = ship.get_center()
        bits = VGroup(*[Square(0.18, stroke_width=0, fill_color=c_, fill_opacity=1).move_to(c)
                        for c_ in [INK, MUTED, ACCENT, INK, MUTED, RED_C, INK, ACCENT, MUTED, INK, ACCENT, RED_C]])
        self.play(Flash(c, color=RED_C, flash_radius=1.6, num_lines=24), FadeOut(ship), run_time=0.5)
        rng = np.random.RandomState(4)
        self.add(bits)
        self.play(*[b.animate.shift(np.array([rng.uniform(-2.5, 2.5), rng.uniform(-1.5, 1.5), 0])).rotate(rng.uniform(-2, 2))
                    for b in bits], run_time=1.2)
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        q1 = VGroup(label("इंजन फटा?", 40, INK), label("मौसम?", 40, INK)).arrange(RIGHT, buff=1.2).move_to(UP * 1.8)
        self.play(FadeIn(q1[0]))
        x0 = Cross(q1[0], stroke_color=RED_C, stroke_width=6)
        self.play(Create(x0))
        self.cue("मौसम")
        x1 = Cross(q1[1], stroke_color=RED_C, stroke_width=6)
        self.play(FadeIn(q1[1]))
        self.play(Create(x1))
        self.cue("संख्या")
        num = mono("32,768", 80, ACCENT).move_to(LEFT * 3.4 + DOWN * 0.6).set_z_index(10)
        self.play(FadeIn(num, scale=1.3))
        self.cue("डिब्बे")
        box = RoundedRectangle(corner_radius=0.15, width=2.2, height=1.4, stroke_color=BLUE_C, stroke_width=6,
                               fill_color=PANEL, fill_opacity=1).move_to(RIGHT * 3.0 + DOWN * 0.6)
        bl = label("छोटा डिब्बा", 26, BLUE_C).next_to(box, DOWN, buff=0.2)
        self.play(FadeIn(box), FadeIn(bl))
        self.bring_to_front(num)
        self.play(num.animate.move_to(box), run_time=0.8)
        self.cue("समाई")
        self.play(Wiggle(VGroup(num, box), scale_value=1.15), box.animate.set_stroke(RED_C))
        self.cue("पीछे")
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.4)
        year = ValueTracker(1996)
        counter = always_redraw(lambda: title(str(int(round(year.get_value()))), 170, INK))
        self.add(counter)
        self.play(year.animate.set_value(1988), run_time=1.4, rate_func=smooth)
        self.finish()


class ArianeFour(TimedScene):
    def construct(self):
        gr = ground(-2.2)
        r4 = rocket(3.0).move_to(LEFT * 3.2 + DOWN * 0.7)
        r4.boosters.scale(0.7).align_to(r4.core, DOWN)
        l4 = VGroup(title("एरियन 4", 54, INK)).next_to(r4, UP, buff=0.25)
        self.play(Create(gr), FadeIn(r4, shift=UP * 0.2), FadeIn(l4))
        self.cue("भरोसेमंद")
        tick = pill("भरोसेमंद", GREEN_C, 28).next_to(l4, UP, buff=0.15)
        self.play(FadeIn(tick, scale=1.2))
        self.cue("बड़ा")
        r5 = rocket(4.4).move_to(RIGHT * 2.8 + DOWN * 0.0)
        r5.align_to(r4, DOWN)
        l5 = title("एरियन 5", 54, ACCENT).next_to(r5, LEFT, buff=0.3).shift(UP * 1.0)
        self.play(GrowFromEdge(r5, DOWN), FadeIn(l5), run_time=1.2)
        self.cue("भारी")
        sat = satellite(0.5).next_to(r5, RIGHT, buff=0.3).shift(UP * 1.4)
        heavy = label("भारी सैटेलाइट", 28, ACCENT).next_to(sat, DOWN, buff=0.2)
        if heavy.get_right()[0] > 6:
            VGroup(sat, heavy).shift(LEFT * (heavy.get_right()[0] - 5.9))
        self.play(FadeIn(sat, shift=DOWN * 0.3), FadeIn(heavy))
        self.finish()


class Payload(TimedScene):
    def construct(self):
        who = label("जेम्स ग्लीक के मुताबिक़", 30, MUTED).to_edge(UP, buff=0.5)
        self.play(FadeIn(who))
        self.cue("दस साल")
        a = VGroup(title("~10", 96, ACCENT), label("साल", 32, INK)).arrange(DOWN, buff=0.05).move_to(LEFT * 2.6 + UP * 0.6)
        self.play(FadeIn(a, shift=UP * 0.2))
        self.cue("सात")
        b = VGroup(title("$7 अरब", 96, ACCENT), label("ख़र्च", 32, INK)).arrange(DOWN, buff=0.05).move_to(RIGHT * 2.6 + UP * 0.6)
        self.play(FadeIn(b, shift=UP * 0.2))
        self.cue("क्लस्टर")
        self.play(FadeOut(VGroup(a, b, who)))
        sats = VGroup(*[satellite(0.55) for _ in range(4)]).arrange_in_grid(2, 2, buff=(0.6, 0.6)).move_to(LEFT * 3.4 + UP * 0.4)
        cl = VGroup(title("क्लस्टर", 64, ACCENT), label("ESA के 4 सैटेलाइट", 28, INK)).arrange(DOWN, buff=0.05)
        cl.next_to(sats, DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in sats], lag_ratio=0.2), FadeIn(cl))
        self.cue("सूरज")
        sun = Circle(radius=0.9, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to(RIGHT * 5.6 + UP * 0.4)
        earth = Circle(radius=0.45, stroke_width=0, fill_color=BLUE_C, fill_opacity=1).move_to(RIGHT * 1.4 + UP * 0.4)
        self.play(FadeIn(sun), FadeIn(earth))
        winds = VGroup(*[Arrow(RIGHT * 4.6 + UP * y, RIGHT * 2.6 + UP * y, color=ACCENT, stroke_width=4, buff=0)
                         for y in (1.4, 0.9, 0.4, -0.1, -0.6)])
        self.play(LaggedStart(*[GrowArrow(w) for w in winds], lag_ratio=0.15))
        self.cue("चुंबकीय")
        field = VGroup(*[Ellipse(width=1.6 + i * 0.7, height=1.2 + i * 0.5, color=BLUE_C, stroke_width=3)
                         .move_to(earth).shift(LEFT * i * 0.2) for i in range(3)])
        self.play(LaggedStart(*[Create(f) for f in field], lag_ratio=0.2))
        self.cue("टकराती")
        self.play(Indicate(field, color=ACCENT), winds.animate.shift(LEFT * 0.3))
        self.finish()


class Compass(TimedScene):
    def construct(self):
        rk = rocket(3.6).move_to(LEFT * 3.4 + DOWN * 0.3)
        self.play(FadeIn(rk))
        self.cue("झुका")
        arc = Arc(radius=2.2, start_angle=PI / 2 - 0.35, angle=0.7, color=ACCENT, stroke_width=5).move_arc_center_to(rk.get_center())
        self.play(Rotate(rk, 0.25), Create(arc))
        self.play(Rotate(rk, -0.25))
        q1 = label("किस तरफ़?", 30, ACCENT).next_to(arc, UP, buff=0.1)
        self.play(FadeIn(q1))
        self.cue("कितना")
        speed = Arrow(rk.get_right() + RIGHT * 0.2, rk.get_right() + RIGHT * 1.6 + UP * 1.2, color=GREEN_C, buff=0)
        q2 = label("कितना तेज़?", 30, GREEN_C).next_to(speed.get_end(), RIGHT, buff=0.1)
        self.play(GrowArrow(speed), FadeIn(q2))
        self.cue("कंप्यूटर")
        sri = sri_box("सेंसर कंप्यूटर", BLUE_C, 3.2, 2.0).move_to(RIGHT * 3.4 + DOWN * 0.6)
        link = DashedLine(rk.core.get_center(), sri.get_left(), color=BLUE_C)
        self.play(FadeIn(sri, shift=LEFT * 0.3), Create(link))
        self.play(Rotate(sri.gyro, PI), run_time=1.0)
        self.cue("एरियन")
        tag = pill("सॉफ़्टवेयर: एरियन 4 से", ACCENT, 28).next_to(sri, UP, buff=0.3)
        self.play(FadeIn(tag, shift=DOWN * 0.2), Indicate(sri.box, color=ACCENT))
        self.finish()


class HowItSteers(TimedScene):
    def construct(self):
        head = title("इनर्शियल रेफ़रेंस सिस्टम", 60, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        self.cue("जाइरोस्कोप")
        gyro = VGroup(Circle(radius=0.8, color=BLUE_C, stroke_width=5), Ellipse(width=1.6, height=0.5, color=BLUE_C, stroke_width=4),
                      Dot(color=BLUE_C)).move_to(LEFT * 4.0 + UP * 0.6)
        g_l = label("घुमाव", 28, BLUE_C).next_to(gyro, DOWN, buff=0.2)
        self.play(FadeIn(gyro), FadeIn(g_l))
        self.play(Rotate(gyro[1], PI), run_time=0.8)
        self.cue("एक्सेलेरोमीटर")
        acc = VGroup(Rectangle(width=1.4, height=0.8, color=GREEN_C, stroke_width=5),
                     Square(0.35, stroke_width=0, fill_color=GREEN_C, fill_opacity=1)).move_to(LEFT * 1.4 + UP * 0.6)
        a_l = label("रफ़्तार का बदलाव", 28, GREEN_C).next_to(acc, DOWN, buff=0.38)
        self.play(FadeIn(acc), FadeIn(a_l))
        self.play(acc[1].animate.shift(RIGHT * 0.4), rate_func=there_and_back, run_time=0.6)
        self.cue("दो")
        self.play(FadeOut(VGroup(gyro, g_l, acc, a_l)))
        s1 = sri_box("सिस्टम 1 · काम पर", GREEN_C, 3.6, 1.5).move_to(LEFT * 3.6 + UP * 0.9)
        s2 = sri_box("सिस्टम 2 · बैकअप", MUTED, 3.6, 1.5).move_to(LEFT * 3.6 + DOWN * 1.1)
        self.play(FadeIn(s1, shift=RIGHT * 0.3))
        self.cue("बैकअप")
        self.play(FadeIn(s2, shift=RIGHT * 0.3))
        self.cue("मुख्य")
        obc = chip("मुख्य कंप्यूटर", ACCENT, 3.0, 1.4).move_to(RIGHT * 1.2 + DOWN * 0.1)
        ar = Arrow(s1.get_right(), obc.get_left(), color=GREEN_C, buff=0.1)
        self.play(FadeIn(obc), GrowArrow(ar))
        self.cue("नोज़ल")
        noz = VGroup(*[Polygon(LEFT * 0.35, RIGHT * 0.35, RIGHT * 0.55 + DOWN * 0.8, LEFT * 0.55 + DOWN * 0.8,
                               stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1) for _ in range(2)])
        noz.arrange(RIGHT, buff=0.5).move_to(RIGHT * 4.6 + DOWN * 0.1)
        ar2 = Arrow(obc.get_right(), noz.get_left(), color=ACCENT, buff=0.1)
        self.play(GrowArrow(ar2), FadeIn(noz))
        self.cue("थोड़ा-थोड़ा")
        for ang in (0.15, -0.3, 0.15):
            self.play(*[Rotate(n, ang, about_point=n.get_top()) for n in noz], run_time=0.4)
        self.cue("सही")
        ok = label("सही रास्ता ✓", 30, GREEN_C).next_to(noz, DOWN, buff=0.4)
        self.play(FadeIn(ok))
        self.finish()


class Reuse(TimedScene):
    def construct(self):
        code = card([("एरियन 4 सॉफ़्टवेयर", 32, ACCENT, BOLD), ("बरसों से ठीक ✓", 28, GREEN_C, NORMAL)], w=5.0)
        code.move_to(LEFT * 3.2 + UP * 2.0)
        self.play(FadeIn(code, shift=RIGHT * 0.2))
        self.cue("यहाँ")
        cp = code.copy()
        self.play(cp.animate.move_to(RIGHT * 2.6 + UP * 2.0), run_time=1.0)
        r5 = label("एरियन 5 में", 28, ACCENT).next_to(cp, DOWN, buff=0.15)
        self.play(FadeIn(r5))
        self.cue("परखी")
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=9, y_length=2.6, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 3}).move_to(DOWN * 1.1)
        c4 = ax.plot(lambda x: 0.05 * x ** 2, x_range=[0, 10], color=BLUE_C, stroke_width=5)
        self.play(Create(ax), Create(c4))
        l4 = label("एरियन 4 का रास्ता", 24, BLUE_C).next_to(c4.get_end(), LEFT, buff=0.2).shift(DOWN * 0.35)
        self.play(FadeIn(l4))
        self.cue("जैसी")
        c5 = ax.plot(lambda x: 0.25 * x ** 2, x_range=[0, 5.8], color=ACCENT, stroke_width=5)
        l5 = label("एरियन 5", 24, ACCENT).next_to(c5.get_end(), RIGHT, buff=0.15)
        self.play(Create(c5), FadeIn(l5))
        self.play(Circumscribe(VGroup(c5, l5), color=RED_C))
        self.finish()


class Alignment(TimedScene):
    def construct(self):
        head = title("अलाइनमेंट", 66, INK).to_edge(UP, buff=0.35)
        sub = label("लॉन्च से पहले दिशा सेट करना", 28, MUTED).next_to(head, DOWN, buff=0.1)
        self.play(FadeIn(head), FadeIn(sub))
        line = NumberLine(x_range=[-20, 50, 10], length=11, color=MUTED, include_numbers=False).move_to(DOWN * 0.6)
        nums = VGroup(*[label(f"{v}s" if v else "लॉन्च", 22, MUTED).next_to(line.n2p(v), DOWN, buff=0.15)
                        for v in (-20, 0, 20, 40)])
        self.cue("लॉन्च")
        self.play(Create(line), FadeIn(nums))
        bar_pre = Rectangle(width=line.n2p(0)[0] - line.n2p(-20)[0], height=0.4, stroke_width=0, fill_color=BLUE_C,
                            fill_opacity=0.9).move_to((line.n2p(-20) + line.n2p(0)) / 2 + UP * 0.45)
        self.play(GrowFromEdge(bar_pre, LEFT))
        self.cue("चालीस")
        bar_post = Rectangle(width=line.n2p(40)[0] - line.n2p(0)[0], height=0.4, stroke_width=0, fill_color=BLUE_C,
                             fill_opacity=0.45).move_to((line.n2p(0) + line.n2p(40)) / 2 + UP * 0.45)
        t40 = label("एरियन 4: लॉन्च के बाद भी ~40 सेकंड", 26, BLUE_C).next_to(bar_post, UP, buff=0.2)
        self.play(GrowFromEdge(bar_post, LEFT), FadeIn(t40))
        self.cue("काउंटडाउन")
        why = label("काउंटडाउन रुके, तो जल्दी दोबारा शुरू", 26, INK).next_to(line, DOWN, buff=0.75)
        self.play(FadeIn(why))
        self.cue("कोई काम")
        x = Cross(bar_post, stroke_color=RED_C, stroke_width=6)
        a5 = label("एरियन 5: उड़ान में कोई काम नहीं", 26, RED_C).move_to(why)
        self.play(Create(x), ReplacementTransform(why, a5))
        self.cue("चलता")
        self.play(FadeOut(x), bar_post.animate.set_fill(ACCENT, 0.9), Indicate(bar_post, color=ACCENT))
        self.finish()


class Boxes(TimedScene):
    def construct(self):
        head = title("हर संख्या एक डिब्बे में", 64, INK).to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        self.cue("चौंसठ")
        b64 = bit_box(64, 0.2, GREEN_C, rows=2).move_to(UP * 0.7)
        l64 = label("64 बिट", 34, GREEN_C, BOLD).next_to(b64, LEFT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in b64.cells], lag_ratio=0.01), Create(b64.frame), FadeIn(l64), run_time=1.2)
        self.cue("बहुत")
        big = label("बहुत बड़ी संख्याएँ", 30, GREEN_C).next_to(b64, DOWN, buff=0.2)
        self.play(FadeIn(big))
        self.cue("सोलह")
        b16 = bit_box(16, 0.32, BLUE_C).move_to(DOWN * 1.3 + RIGHT * 0.6)
        l16 = label("16 बिट", 34, BLUE_C, BOLD).next_to(b16, LEFT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in b16.cells], lag_ratio=0.03), Create(b16.frame), FadeIn(l16))
        self.cue("बत्तीस")
        mx = mono("अधिकतम 32,767", 40, ACCENT).next_to(b16, DOWN, buff=0.2)
        self.play(FadeIn(mx, shift=UP * 0.2), Indicate(b16, color=ACCENT))
        self.finish()


class Odometer(TimedScene):
    def construct(self):
        od = odometer("99998").move_to(UP * 0.6)
        cap = label("सिर्फ़ 5 अंक", 30, MUTED).next_to(od, UP, buff=0.3)
        self.play(FadeIn(od), FadeIn(cap))
        self.cue("निन्यानवे")
        od2 = odometer("99999").move_to(od)
        self.play(Transform(od, od2))
        self.cue("शून्य")
        od3 = odometer("00000", RED_C).move_to(od)
        self.play(Transform(od, od3), run_time=0.6)
        self.play(Wiggle(od))
        self.cue("चुपचाप")
        sil = label("कई प्रोग्राम: चुपचाप ग़लत संख्या", 30, MUTED).next_to(od, DOWN, buff=0.4)
        self.play(FadeIn(sil))
        self.cue("एडा")
        ada = pill("एडा भाषा", BLUE_C, 30).move_to(LEFT * 3.6 + DOWN * 1.8)
        self.play(FadeIn(ada, shift=UP * 0.2))
        self.cue("एरर")
        err = card([("ERROR", 40, RED_C, BOLD), ("संख्या सीमा से बाहर", 26, INK, NORMAL)], w=4.0, color=RED_C)
        err.move_to(RIGHT * 2.6 + DOWN * 1.6)
        self.play(FadeOut(sil), FadeIn(err, scale=1.2))
        self.finish()


class Conversion(TimedScene):
    def construct(self):
        b64 = bit_box(64, 0.12, GREEN_C, rows=2).move_to(LEFT * 2.9 + UP * 0.6)
        b16 = bit_box(16, 0.24, BLUE_C, rows=2).move_to(RIGHT * 3.6 + UP * 0.6)
        l64 = label("64 बिट", 28, GREEN_C).next_to(b64, UP, buff=0.2)
        l16 = label("16 बिट", 28, BLUE_C).next_to(b16, UP, buff=0.2)
        self.play(FadeIn(b64), FadeIn(l64))
        self.cue("बग़ल")
        rk = rocket(1.8).rotate(-0.3).move_to(LEFT * 3.0 + DOWN * 1.4)
        side = Arrow(rk.get_right(), rk.get_right() + RIGHT * 1.4, color=ACCENT, buff=0.05)
        sl = label("बग़ल की रफ़्तार", 26, ACCENT).next_to(side, RIGHT, buff=0.1)
        self.play(FadeIn(rk), GrowArrow(side), FadeIn(sl))
        self.cue("बड़े")
        val = mono("1,250", 40, ACCENT).move_to(b64)
        self.play(FadeIn(val, scale=1.2))
        self.cue("छोटे")
        arr = Arrow(b64.get_right(), b16.get_left(), color=INK, buff=0.2)
        self.play(FadeIn(b16), FadeIn(l16), GrowArrow(arr))
        self.play(val.animate.move_to(b16), run_time=0.9)
        self.cue("एरियन")
        ok = pill("एरियन 4: हमेशा फ़िट ✓", GREEN_C, 28).next_to(b16, DOWN, buff=0.4)
        self.play(FadeIn(ok, shift=UP * 0.2))
        self.cue("कभी")
        self.play(Indicate(ok, color=GREEN_C))
        self.finish()


class Faster(TimedScene):
    def construct(self):
        ax = Axes(x_range=[0, 40, 10], y_range=[0, 10, 2], x_length=7.5, y_length=3.8, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 3}).move_to(LEFT * 1.6 + DOWN * 0.1)
        xl = label("सेकंड", 24, MUTED).next_to(ax.x_axis, DOWN, buff=0.15)
        yl = label("बग़ल की रफ़्तार", 24, MUTED).next_to(ax.y_axis, UP, buff=0.15)
        c4 = ax.plot(lambda x: 0.04 * x, x_range=[0, 40], color=BLUE_C, stroke_width=5)
        l4 = label("एरियन 4", 26, BLUE_C).next_to(c4.get_end(), UP, buff=0.15)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(c4), FadeIn(l4))
        self.cue("रिपोर्ट")
        c5 = ax.plot(lambda x: 0.2 * x, x_range=[0, 40], color=ACCENT, stroke_width=6)
        l5 = label("एरियन 5", 26, ACCENT).next_to(c5.get_end(), LEFT, buff=0.15)
        self.play(Create(c5), FadeIn(l5), run_time=1.2)
        self.cue("पाँच")
        x5 = title("5×", 110, ACCENT).move_to(RIGHT * 4.3 + UP * 0.6)
        self.play(FadeIn(x5, scale=1.5))
        self.cue("संख्या")
        b16 = bit_box(16, 0.2, BLUE_C, rows=2).move_to(RIGHT * 4.5 + DOWN * 1.0)
        big = mono("> 32,767", 30, RED_C).next_to(b16, UP, buff=0.25).set_z_index(10)
        self.play(FadeIn(b16))
        self.play(FadeIn(big, scale=0.6))
        self.play(big.animate.move_to(b16), b16.frame.animate.set_color(RED_C), b16.cells.animate.set_opacity(0))
        self.play(big.animate.scale(1.15), Wiggle(b16))
        self.cue("ओवरफ़्लो")
        ov = stamp("ओवरफ़्लो", RED_C, 64, 0.1).move_to(RIGHT * 4.0 + UP * 2.3)
        self.play(FadeIn(ov, scale=1.6))
        self.finish()


class Unprotected(TimedScene):
    def construct(self):
        name = mono("BH = Horizontal Bias", 38, ACCENT).to_edge(UP, buff=0.5)
        self.play(FadeIn(name))
        self.cue("सात")
        boxes = VGroup(*[bit_box(16, 0.11, MUTED, rows=2) for _ in range(7)]).arrange(RIGHT, buff=0.35).move_to(UP * 0.6)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in boxes], lag_ratio=0.1))
        self.cue("चार")
        shields = VGroup()
        for b in boxes[:4]:
            sh = label("सुरक्षित", 22, GREEN_C).next_to(b, DOWN, buff=0.15)
            shields.add(sh)
        self.play(*[b.frame.animate.set_color(GREEN_C) for b in boxes[:4]], FadeIn(shields))
        self.cue("तीन")
        opens = VGroup(*[label("खुला", 22, RED_C).next_to(b, DOWN, buff=0.15) for b in boxes[4:]])
        self.play(*[b.frame.animate.set_color(RED_C) for b in boxes[4:]], FadeIn(opens))
        self.cue("अस्सी")
        load = VGroup(Rectangle(width=6, height=0.4, stroke_color=INK, stroke_width=3),
                      Rectangle(width=4.8, height=0.4, stroke_width=0, fill_color=ACCENT, fill_opacity=1))
        load[1].align_to(load[0], LEFT)
        load.move_to(DOWN * 1.2)
        ll = label("कंप्यूटर का बोझ: 80% से कम", 26, ACCENT).next_to(load, UP, buff=0.15)
        self.play(FadeIn(load[0]), GrowFromEdge(load[1], LEFT), FadeIn(ll))
        self.cue("माना")
        assume = label("“इतनी बड़ी होगी ही नहीं”", 28, MUTED).next_to(load, DOWN, buff=0.25)
        self.play(FadeIn(assume))
        self.cue("एरर")
        self.play(FadeOut(VGroup(load, ll, assume)))
        err = pill("ERROR → कोई इंतज़ाम नहीं", RED_C, 30, INK).move_to(DOWN * 1.3)
        self.play(FadeIn(err, scale=1.2), Indicate(boxes[4], color=RED_C))
        self.finish()


class Shutdown(TimedScene):
    def construct(self):
        t = title("T+36.7 सेकंड", 72, ACCENT).to_edge(UP, buff=0.35)
        self.play(FadeIn(t))
        s2 = sri_box("बैकअप", GREEN_C, 3.0, 1.8).move_to(LEFT * 3.2 + DOWN * 0.3)
        s1 = sri_box("मुख्य", GREEN_C, 3.0, 1.8).move_to(RIGHT * 3.2 + DOWN * 0.3)
        self.play(FadeIn(s1), FadeIn(s2))
        self.cue("ओवरफ़्लो")
        ov = mono("OVERFLOW", 40, RED_C).move_to(UP * 0.9)
        self.play(FadeIn(ov, scale=1.3))
        self.cue("बैकअप")
        off2 = label("बंद", 34, RED_C, BOLD).next_to(s2, DOWN, buff=0.2)
        self.play(s2.box.animate.set_stroke(RED_C).set_fill(BG), s2.gyro.animate.set_color(MUTED), FadeIn(off2))
        self.cue("बहत्तर")
        ms = pill("+72 मिलीसेकंड", ACCENT, 28).move_to(DOWN * 0.3)
        self.play(FadeIn(ms, scale=1.2))
        self.cue("मुख्य")
        off1 = label("बंद", 34, RED_C, BOLD).next_to(s1, DOWN, buff=0.2)
        self.play(s1.box.animate.set_stroke(RED_C).set_fill(BG), s1.gyro.animate.set_color(MUTED), FadeIn(off1))
        self.cue("एक")
        same = label("दोनों में एक ही सॉफ़्टवेयर", 30, INK).next_to(ms, DOWN, buff=0.9)
        self.play(FadeIn(same), Circumscribe(VGroup(s1, s2), color=RED_C))
        self.finish()


class Garbage(TimedScene):
    def construct(self):
        sri = sri_box("SRI", RED_C, 2.4, 1.6).move_to(LEFT * 4.2 + UP * 0.4)
        obc = chip("मुख्य कंप्यूटर", ACCENT, 3.0, 1.4).move_to(RIGHT * 0.6 + UP * 0.4)
        self.play(FadeIn(sri), FadeIn(obc))
        self.cue("कोड")
        msg = mono("1011 0110 1110", 26, RED_C).next_to(sri, DOWN, buff=0.3)
        tag = label("ख़राबी का कोड", 26, RED_C).next_to(msg, DOWN, buff=0.1)
        self.play(FadeIn(msg), FadeIn(tag))
        self.cue("असली")
        self.play(msg.animate.move_to(obc.get_center() + DOWN * 1.2), FadeOut(tag), run_time=0.9)
        think = label("“उड़ान का डेटा!”", 30, ACCENT).next_to(obc, UP, buff=0.3)
        self.play(FadeIn(think))
        self.cue("नोज़ल")
        noz = VGroup(*[Polygon(LEFT * 0.35, RIGHT * 0.35, RIGHT * 0.55 + DOWN * 0.8, LEFT * 0.55 + DOWN * 0.8,
                               stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1) for _ in range(3)])
        noz.arrange(RIGHT, buff=0.3).move_to(RIGHT * 4.6 + UP * 0.6)
        ar = Arrow(obc.get_right(), noz.get_left(), color=ACCENT, buff=0.1)
        self.play(GrowArrow(ar), FadeIn(noz))
        self.cue("एक")
        self.play(*[Rotate(n, 0.6, about_point=n.get_top()) for n in noz], run_time=0.6)
        full = label("पूरी तरह एक तरफ़!", 28, RED_C).next_to(noz, DOWN, buff=0.5)
        self.play(FadeIn(full))
        self.finish()


class Breakup(TimedScene):
    def construct(self):
        ship = rocket_with_flames(3.4).move_to(LEFT * 1.0 + DOWN * 0.2)
        vert = DashedLine(ship.get_center() + DOWN * 2.0, ship.get_center() + UP * 2.4, color=MUTED)
        self.play(FadeIn(ship), Create(vert))
        self.cue("बीस")
        self.play(Rotate(ship, -0.45, about_point=ship.get_center()), run_time=1.0)
        ang = Arc(radius=1.8, start_angle=PI / 2 - 0.45, angle=0.45, color=ACCENT, stroke_width=6).move_arc_center_to(ship.get_center())
        a_t = title(">20°", 70, ACCENT).move_to(RIGHT * 2.0 + UP * 2.0)
        self.play(Create(ang), FadeIn(a_t))
        self.cue("हवा")
        winds = VGroup(*[Arrow(RIGHT * 5.6 + UP * y, RIGHT * 2.2 + UP * y, color=BLUE_C, stroke_width=5, buff=0)
                         for y in (0.6, 0.0, -0.6, -1.2)])
        self.play(LaggedStart(*[GrowArrow(w) for w in winds], lag_ratio=0.1))
        self.play(Wiggle(ship, rotation_angle=0.05))
        self.cue("नष्ट")
        c = ship.get_center()
        self.play(Flash(c, color=RED_C, flash_radius=2.0, num_lines=28), FadeOut(ship), FadeOut(ang), FadeOut(vert),
                  run_time=0.6)
        boom = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to(c)
                        for r, col in [(1.4, RED_C), (1.0, ACCENT), (0.5, INK)]])
        self.play(GrowFromCenter(boom), run_time=0.4)
        self.play(boom.animate.set_opacity(0).scale(1.6), run_time=0.8)
        self.cue("चार")
        alt = VGroup(title("~4 किमी", 72, INK), label("ऊँचाई", 28, MUTED)).arrange(DOWN, buff=0.05).move_to(LEFT * 4.2 + DOWN * 0.4)
        self.play(FadeIn(alt, shift=UP * 0.2), FadeOut(winds))
        self.finish()


class Loss(TimedScene):
    def construct(self):
        sats = VGroup(*[satellite(0.55) for _ in range(4)]).arrange(RIGHT, buff=0.7).move_to(UP * 1.4)
        self.play(FadeIn(sats))
        self.play(*[s.animate.set_opacity(0.25) for s in sats], *[Create(Cross(s, stroke_color=RED_C, stroke_width=5)) for s in sats])
        self.cue("इंसान")
        crew = label("कोई इंसान सवार नहीं था", 30, INK).move_to(DOWN * 0.1)
        self.play(FadeIn(crew))
        self.cue("तीन")
        cost = VGroup(title("$370 मिलियन+", 80, RED_C), label("अनुमानित नुकसान", 26, MUTED)).arrange(DOWN, buff=0.05)
        cost.move_to(DOWN * 1.5)
        self.play(FadeOut(crew), FadeIn(cost, scale=1.2))
        self.cue("महँगे")
        bug = pill("सबसे महँगे बग में से एक", ACCENT, 28).move_to(DOWN * 0.0)
        self.play(FadeIn(bug, shift=DOWN * 0.2))
        self.finish()


class Irony(TimedScene):
    def construct(self):
        line = NumberLine(x_range=[-20, 40, 10], length=11, color=MUTED, include_numbers=False).move_to(DOWN * 0.4)
        lt = label("लॉन्च", 26, INK).next_to(line.n2p(0), DOWN, buff=0.2)
        mark = Line(line.n2p(0) + DOWN * 0.3, line.n2p(0) + UP * 1.6, color=INK, stroke_width=4)
        self.play(Create(line), FadeIn(lt), Create(mark))
        self.cue("तैयारी")
        pre = Rectangle(width=line.n2p(0)[0] - line.n2p(-20)[0], height=0.5, stroke_width=0, fill_color=GREEN_C,
                        fill_opacity=0.9).move_to((line.n2p(-20) + line.n2p(0)) / 2 + UP * 0.5)
        pl = label("ज़रूरी: तैयारी", 26, GREEN_C).next_to(pre, UP, buff=0.15)
        self.play(GrowFromEdge(pre, LEFT), FadeIn(pl))
        self.cue("उड़ान")
        post = Rectangle(width=line.n2p(37)[0] - line.n2p(0)[0], height=0.5, stroke_width=0, fill_color=RED_C,
                         fill_opacity=0.7).move_to((line.n2p(0) + line.n2p(37)) / 2 + UP * 0.5)
        self.play(GrowFromEdge(post, LEFT))
        self.cue("काम")
        pt = label("बेकार, फिर भी चालू", 26, RED_C).next_to(post, UP, buff=0.15)
        boom = Star(7, outer_radius=0.45, inner_radius=0.2, stroke_width=0, fill_color=RED_C, fill_opacity=1).move_to(
            line.n2p(37) + UP * 0.5)
        self.play(FadeIn(pt), GrowFromCenter(boom))
        big = title("जिसकी ज़रूरत ही नहीं थी", 60, ACCENT).to_edge(UP, buff=0.4)
        self.play(FadeIn(big, shift=DOWN * 0.2))
        self.finish()


class Inquiry(TimedScene):
    def construct(self):
        date = year_title("19 जुलाई 1996", 76)
        self.play(FadeIn(date))
        rep = VGroup(Rectangle(width=2.6, height=3.4, stroke_color=INK, stroke_width=3, fill_color="#EDE6D6", fill_opacity=1),
                     *[Line(LEFT * 0.9, RIGHT * 0.9, color=MUTED, stroke_width=3).shift(UP * (0.9 - i * 0.35)) for i in range(6)])
        rep[1:].move_to(rep[0]).shift(DOWN * 0.2)
        rep.move_to(LEFT * 4.3 + DOWN * 0.4)
        rt = label("जाँच रिपोर्ट", 26, BG, BOLD).move_to(rep[0].get_top() + DOWN * 0.35)
        self.play(FadeIn(rep, shift=UP * 0.2), FadeIn(rt))
        self.cue("अध्यक्ष")
        who = VGroup(person(ACCENT, 1.2), title("जाक-लुई लियों", 48, ACCENT), label("गणितज्ञ, फ़्रांस", 24, MUTED)).arrange(DOWN, buff=0.1)
        who.move_to(LEFT * 0.6 + DOWN * 0.3)
        self.play(FadeIn(who, shift=UP * 0.2))
        self.cue("पहली")
        r1 = card([("सिफ़ारिश 1", 26, ACCENT, BOLD), ("अलाइनमेंट: लॉन्च के", 26, INK, NORMAL),
                   ("तुरंत बाद बंद", 26, INK, NORMAL)], w=4.2)
        r1.move_to(RIGHT * 3.9 + UP * 0.6)
        self.play(FadeIn(r1, shift=LEFT * 0.2))
        self.cue("सेंसर")
        r3 = card([("सिफ़ारिश 3", 26, ACCENT, BOLD), ("सेंसर डेटा भेजना", 26, INK, NORMAL),
                   ("कभी बंद न करे", 26, INK, NORMAL)], w=4.2)
        r3.next_to(r1, DOWN, buff=0.25)
        self.play(FadeIn(r3, shift=LEFT * 0.2))
        self.finish()


class Testing(TimedScene):
    def construct(self):
        spec = card([("सॉफ़्टवेयर की ज़रूरतें", 30, INK, BOLD), ("✓ एरियन 4 का डेटा", 26, GREEN_C, NORMAL),
                     ("✗ एरियन 5 का रास्ता", 26, RED_C, NORMAL)], w=5.0)
        spec.move_to(LEFT * 3.2 + UP * 0.6)
        self.play(FadeIn(spec[0]), FadeIn(spec[1][0]), FadeIn(spec[1][1]))
        self.cue("शामिल")
        self.play(FadeIn(spec[1][2]), Indicate(spec[1][2], color=RED_C))
        self.cue("असली")
        lab = VGroup(sri_box("SRI", BLUE_C, 2.0, 1.3), chip("मुख्य कंप्यूटर", ACCENT, 2.6, 1.2, 22)).arrange(RIGHT, buff=0.5)
        lab.move_to(RIGHT * 3.0 + UP * 0.8)
        frame = SurroundingRectangle(lab, color=MUTED, buff=0.3, corner_radius=0.15)
        ft = label("ज़मीन पर पूरा सिस्टम टेस्ट", 24, MUTED).next_to(frame, UP, buff=0.1)
        self.play(FadeIn(lab), Create(frame), FadeIn(ft))
        self.cue("ज़मीन")
        traj = polyline([LEFT * 2.0 + DOWN * 1.9, LEFT * 0.5 + DOWN * 1.6, RIGHT * 1.5 + DOWN * 1.0, RIGHT * 3.5 + UP * 0.0 + DOWN * 0.3],
                        ACCENT, 5).move_to(RIGHT * 3.0 + DOWN * 1.5)
        tl = label("एरियन 5 का रास्ता", 22, ACCENT).next_to(traj, LEFT, buff=0.2)
        self.play(Create(traj), FadeIn(tl))
        self.cue("पकड़ी")
        caught = pill("ओवरफ़्लो पकड़ा जाता ✓", GREEN_C, 28).move_to(LEFT * 3.2 + DOWN * 1.6)
        self.play(FadeIn(caught, scale=1.2))
        self.finish()


class Lesson(TimedScene):
    def construct(self):
        head = title("सबक़", 90, ACCENT).to_edge(UP, buff=0.4)
        self.play(FadeIn(head, scale=1.2))
        self.cue("पुराना")
        old = card([("पुराना कोड", 34, INK, BOLD)], w=3.6, color=MUTED).move_to(LEFT * 3.6 + DOWN * 0.2)
        self.play(FadeIn(old))
        self.cue("नई")
        new = rocket(2.4).move_to(RIGHT * 3.6 + DOWN * 0.4)
        ar = Arrow(old.get_right(), new.get_left(), color=INK, buff=0.3)
        self.play(FadeIn(new), GrowArrow(ar))
        self.cue("आँकड़ों")
        chk = pill("पहले नए आँकड़ों पर परखिए", GREEN_C, 30).next_to(ar, DOWN, buff=0.6)
        self.play(FadeIn(chk, shift=UP * 0.2), Indicate(ar, color=GREEN_C))
        self.finish()


class Classroom(TimedScene):
    def construct(self):
        board = RoundedRectangle(corner_radius=0.1, width=7.0, height=3.0, stroke_color=MUTED, stroke_width=4,
                                 fill_color="#1F3A2E", fill_opacity=1).move_to(UP * 0.9)
        txt = VGroup(label("एरियन 501", 40, INK, BOLD), mono("int16( float64 )", 34, ACCENT)).arrange(DOWN, buff=0.25).move_to(board)
        self.play(FadeIn(board), FadeIn(txt))
        studs = VGroup(*[person(MUTED, 0.8) for _ in range(6)]).arrange(RIGHT, buff=0.6).next_to(board, DOWN, buff=0.4)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in studs], lag_ratio=0.1))
        self.cue("लापरवाह")
        self.play(FadeOut(txt))
        nobody = label("कोई लापरवाह प्रोग्रामर नहीं", 32, INK).move_to(board)
        self.play(FadeIn(nobody))
        self.cue("फ़ैसला")
        self.play(FadeOut(nobody))
        steps = VGroup(*[pill(t, PANEL, 24, INK) for t in ("पुराना कोड", "80% बोझ", "टेस्ट")]).arrange(RIGHT, buff=0.9).move_to(board)
        for s in steps:
            s[0].set_stroke(GREEN_C, 3)
        self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.2))
        self.cue("ख़ाली")
        gaps = VGroup(*[title("?", 54, RED_C).move_to((steps[i].get_right() + steps[i + 1].get_left()) / 2) for i in range(2)])
        self.play(FadeIn(gaps, scale=1.5))
        self.finish()


class Comeback(TimedScene):
    def construct(self):
        ship = rocket_with_flames(3.2).move_to(LEFT * 3.4 + DOWN * 0.4)
        self.play(FadeIn(ship))
        self.cue("लौटा")
        self.play(ship.animate.shift(UP * 0.6), run_time=0.8)
        self.cue("सत्रह")
        n = ValueTracker(1)
        cnt = always_redraw(lambda: title(str(int(n.get_value())), 110, ACCENT).move_to(RIGHT * 2.4 + UP * 1.4))
        cl = label("उड़ानें", 32, INK).move_to(RIGHT * 2.4 + UP * 0.4)
        self.add(cnt)
        self.play(n.animate.set_value(117), FadeIn(cl), run_time=1.6)
        self.cue("पच्चीस")
        date = pill("25 दिसंबर 2021", ACCENT, 30).move_to(RIGHT * 2.4 + DOWN * 0.6)
        self.play(FadeIn(date, shift=UP * 0.2))
        self.cue("जेम्स")
        hexes = VGroup(*[RegularPolygon(6, stroke_color=BG, stroke_width=2, fill_color=ACCENT, fill_opacity=1).scale(0.22)
                         for _ in range(7)])
        hexes[0].move_to(ORIGIN)
        for i in range(6):
            hexes[i + 1].move_to(rotate_vector(RIGHT * 0.4, i * PI / 3 + PI / 6))
        jw = VGroup(hexes, label("जेम्स वेब टेलीस्कोप", 26, INK).shift(DOWN * 0.75)).move_to(RIGHT * 2.4 + DOWN * 1.8)
        self.play(FadeIn(jw, scale=0.6))
        self.finish()


class Cluster(TimedScene):
    def construct(self):
        sats = VGroup(*[satellite(0.5) for _ in range(4)]).arrange(RIGHT, buff=0.6).move_to(UP * 1.6)
        head = label("क्लस्टर: नए सैटेलाइट", 32, ACCENT).next_to(sats, UP, buff=0.3)
        self.play(FadeIn(head), LaggedStart(*[FadeIn(s, scale=0.5) for s in sats], lag_ratio=0.2))
        self.cue("दो-दो")
        yr = pill("2000 · सोयूज़ रॉकेट", BLUE_C, 28, INK).move_to(UP * 0.2)
        self.play(FadeIn(yr))
        self.play(sats[:2].animate.shift(LEFT * 0.4 + UP * 0.2), sats[2:].animate.shift(RIGHT * 0.4 + UP * 0.2))
        self.cue("आख़िरी")
        last = VGroup(title("5 जुलाई 2023", 64, INK), label("एरियन 5 की आख़िरी उड़ान", 28, MUTED)).arrange(DOWN, buff=0.08)
        last.move_to(DOWN * 1.4)
        self.play(FadeIn(last, shift=UP * 0.2))
        self.finish()


class Ending(TimedScene):
    def construct(self):
        rk = rocket(3.2).move_to(LEFT * 3.6 + DOWN * 0.3)
        yrs = label("सालों की मेहनत", 28, MUTED).next_to(rk, UP, buff=0.2)
        self.play(FadeIn(rk), FadeIn(yrs))
        self.cue("संख्या")
        b16 = bit_box(16, 0.28, BLUE_C, rows=2).move_to(RIGHT * 2.6 + DOWN * 0.2)
        num = mono("> 32,767", 46, RED_C).next_to(b16, UP, buff=0.3).set_z_index(10)
        self.play(FadeIn(b16), FadeIn(num, scale=0.6))
        self.cue("समाई")
        self.play(num.animate.move_to(b16).scale(1.3), b16.frame.animate.set_color(RED_C), b16.cells.animate.set_opacity(0))
        self.play(Wiggle(VGroup(num, b16)))
        self.cue("हिसाब")
        tag = pill("और जिसकी ज़रूरत ही नहीं थी", ACCENT, 28).next_to(b16, DOWN, buff=0.5)
        self.play(FadeIn(tag, shift=UP * 0.2))
        self.cue("ज़रूरत")
        self.play(rk.animate.rotate(-0.4).set_opacity(0.3), Circumscribe(tag, color=ACCENT))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        head = label("अगली बार", 34, MUTED).to_edge(UP, buff=0.45)
        self.play(FadeIn(head))
        self.cue("मशीन")
        rotors = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.1, width=0.8, height=2.2, stroke_color=INK, stroke_width=4,
                                                  fill_color=PANEL, fill_opacity=1),
                                 Text(c, font=MONO_FONT, font_size=40, color=ACCENT, weight=BOLD))
                          for c in "QXM"]).arrange(RIGHT, buff=0.15).move_to(UP * 0.4)
        self.play(FadeIn(rotors, shift=UP * 0.2))
        self.cue("नामुमकिन")
        lock = label("“तोड़ना नामुमकिन”", 36, RED_C).next_to(rotors, DOWN, buff=0.35)
        self.play(FadeIn(lock))
        for chars in ("RYB", "KAE"):
            new = VGroup(*[Text(c, font=MONO_FONT, font_size=40, color=ACCENT, weight=BOLD).move_to(r[1]) for c, r in zip(chars, rotors)])
            self.play(*[Transform(r[1], n) for r, n in zip(rotors, new)], run_time=0.3)
        self.cue("पोलैंड")
        pl = VGroup(*[person(c, 1.0) for c in (ACCENT, INK, ACCENT)]).arrange(RIGHT, buff=0.3).next_to(lock, DOWN, buff=0.3)
        self.play(FadeOut(lock), LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pl], lag_ratio=0.2))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: one focal image + max 4 big words."""
    def construct(self):
        self.camera.background_color = BG
        center = RIGHT * 3.4 + DOWN * 0.2
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=RED_C, fill_opacity=0.06)
                        for r in np.linspace(1.4, 5.0, 9)]).move_to(center)
        self.add(glow)
        ship = rocket_with_flames(5.2).rotate(-0.55).move_to(center + LEFT * 0.4)
        for m in ship.rocket.family_members_with_points():
            m.set_stroke(width=6)
        self.add(ship)
        boom = VGroup(*[Star(9, outer_radius=r, inner_radius=r * 0.55, stroke_width=0, fill_color=col, fill_opacity=1)
                        for r, col in [(1.35, RED_C), (0.95, ACCENT), (0.45, INK)]]).move_to(ship.rocket.core.get_center() + RIGHT * 0.2)
        self.add(boom)
        yr = Text("1996", font=TITLE_FONT, font_size=64, color=BG, weight=TITLE_WEIGHT)
        p = RoundedRectangle(corner_radius=0.15, width=yr.width + 0.6, height=yr.height + 0.35,
                             stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yr.move_to(p))
        words = VGroup(Text("सिर्फ़ एक", font=TITLE_FONT, font_size=150, color=INK, weight=TITLE_WEIGHT),
                       Text("संख्या!", font=TITLE_FONT, font_size=190, color=RED_C, weight=TITLE_WEIGHT))
        words.arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        left = VGroup(tag, words).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.55)
        if left.width > 6.4:
            left.scale_to_fit_width(6.4).to_edge(LEFT, buff=0.55)
        self.add(left)
