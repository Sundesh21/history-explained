from pipeline.style import *  # noqa: F401,F403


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


def person(color=INK, h=1.4):
    head = Circle(radius=h * 0.16, stroke_width=0, fill_color=color, fill_opacity=1)
    body = RoundedRectangle(corner_radius=h * 0.15, width=h * 0.5, height=h * 0.55, stroke_width=0,
                            fill_color=color, fill_opacity=1)
    head.next_to(body, UP, buff=0.06)
    return VGroup(head, body)


def year_title(text, size=80, color=INK):
    return title(text, size, color).to_edge(UP, buff=0.35)


def letter(c, size=40, color=INK):
    return Text(c, font=MONO_FONT, font_size=size, color=color, weight=BOLD)


def tiles(text, color=INK, s=0.55, size=32, stroke=MUTED, fill=PANEL):
    """A row of letter tiles."""
    g = VGroup()
    for c in text:
        box = RoundedRectangle(corner_radius=0.06, width=s, height=s * 1.15, stroke_color=stroke, stroke_width=2,
                               fill_color=fill, fill_opacity=1)
        g.add(VGroup(box, letter(c, size, color).move_to(box)))
    return g.arrange(RIGHT, buff=0.06)


def rotor(ch="A", h=2.2, color=INK, w=0.8):
    body = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=4,
                            fill_color=PANEL, fill_opacity=1)
    ridges = VGroup(*[Line(LEFT * w * 0.35, RIGHT * w * 0.35, color=MUTED, stroke_width=2).move_to(body.get_center() + UP * y)
                      for y in np.linspace(-h * 0.42, h * 0.42, 9) if abs(y) > h * 0.16])
    win = RoundedRectangle(corner_radius=0.05, width=w * 0.7, height=h * 0.26, stroke_color=ACCENT, stroke_width=3,
                           fill_color="#05080F", fill_opacity=1).move_to(body)
    t = letter(ch, int(40 * h / 2.2), ACCENT).move_to(win)
    g = VGroup(body, ridges, win, t)
    g.body, g.win, g.ch = body, win, t
    return g


def rotors(chars="AQM", h=2.2, gap=0.15):
    return VGroup(*[rotor(c, h) for c in chars]).arrange(RIGHT, buff=gap)


def set_rotor(r, ch):
    new = letter(ch, int(r.ch.font_size), ACCENT).move_to(r.win)
    return Transform(r.ch, new)


def enigma(w=5.2, h=3.6, chars="AQM"):
    """Front view: case, three rotor windows on top, lamp row, key row."""
    case = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=INK, stroke_width=4,
                            fill_color="#1B2638", fill_opacity=1)
    rs = rotors(chars, h * 0.34, 0.12).move_to(case.get_top() + DOWN * h * 0.24)
    lamps = VGroup(*[VGroup(Circle(radius=w * 0.035, stroke_color=MUTED, stroke_width=2, fill_color="#05080F", fill_opacity=1),
                            letter(c, int(16 * w / 5.2), MUTED)) for c in "QWERTZUIO"]).arrange(RIGHT, buff=w * 0.03)
    for l in lamps:
        l[1].move_to(l[0])
    lamps.move_to(case.get_center() + DOWN * h * 0.08)
    keys = VGroup(*[VGroup(Circle(radius=w * 0.035, stroke_color=INK, stroke_width=2, fill_color=PANEL, fill_opacity=1),
                           letter(c, int(16 * w / 5.2), INK)) for c in "ASDFGHJK"]).arrange(RIGHT, buff=w * 0.035)
    for k in keys:
        k[1].move_to(k[0])
    keys.move_to(case.get_center() + DOWN * h * 0.32)
    g = VGroup(case, rs, lamps, keys)
    g.case, g.rotors, g.lamps, g.keys = case, rs, lamps, keys
    return g


def paper(lines, w=4.2, size=26, color=INK):
    txt = VGroup(*[Text(s, font=MONO_FONT, font_size=size, color=color) for s in lines]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    sheet = RoundedRectangle(corner_radius=0.08, width=max(w, txt.width + 0.5), height=txt.height + 0.6,
                             stroke_color=MUTED, stroke_width=2, fill_color="#E9E2D3", fill_opacity=1)
    txt.set_color("#1B2638").move_to(sheet)
    g = VGroup(sheet, txt)
    g.sheet, g.txt = sheet, txt
    return g


def pencil(length=1.8, angle=0.6):
    body = Rectangle(width=length, height=0.16, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
    tip = Triangle(stroke_width=0, fill_color="#E9C9A0", fill_opacity=1).rotate(-PI / 2).stretch_to_fit_width(0.28) \
        .stretch_to_fit_height(0.16).next_to(body, RIGHT, buff=0)
    lead = Triangle(stroke_width=0, fill_color=BG, fill_opacity=1).rotate(-PI / 2).stretch_to_fit_width(0.09) \
        .stretch_to_fit_height(0.05).move_to(tip.get_right() + LEFT * 0.04)
    return VGroup(body, tip, lead).rotate(angle)


def bomba_machine(h=2.2, color=INK):
    frame = RoundedRectangle(corner_radius=0.1, width=h * 0.9, height=h, stroke_color=color, stroke_width=4,
                             fill_color=PANEL, fill_opacity=1)
    drums = VGroup(*[Circle(radius=h * 0.1, stroke_color=ACCENT, stroke_width=3, fill_color="#05080F", fill_opacity=1)
                     for _ in range(6)]).arrange_in_grid(3, 2, buff=h * 0.08).move_to(frame)
    g = VGroup(frame, drums)
    g.frame, g.drums = frame, drums
    return g


def bombe_machine(w=3.4, h=2.4):
    frame = RoundedRectangle(corner_radius=0.1, width=w, height=h, stroke_color=INK, stroke_width=4,
                             fill_color=PANEL, fill_opacity=1)
    drums = VGroup(*[Circle(radius=h * 0.08, stroke_color=c, stroke_width=3, fill_color="#05080F", fill_opacity=1)
                     for c in [ACCENT, BLUE_C, RED_C] * 9]).arrange_in_grid(3, 9, buff=h * 0.06).move_to(frame)
    g = VGroup(frame, drums)
    g.frame, g.drums = frame, drums
    return g


def spin(drums, angle=TAU):
    marks = VGroup(*[Line(d.get_center(), d.get_top(), color=INK, stroke_width=2) for d in drums])
    return marks, [Rotate(m, angle, about_point=d.get_center()) for m, d in zip(marks, drums)]


def sheet_with_holes(seed, n=10, s=2.4, color="#E9E2D3"):
    sq = Square(s, stroke_color=MUTED, stroke_width=2, fill_color=color, fill_opacity=0.92)
    rng = np.random.RandomState(seed)
    holes = VGroup(*[Square(s / 12, stroke_width=0, fill_color=BG, fill_opacity=1).move_to(
        sq.get_center() + np.array([rng.randint(-5, 6) * s / 12, rng.randint(-5, 6) * s / 12, 0])) for _ in range(n)])
    return VGroup(sq, holes)


def flag_block(color, w=1.2, h=0.8):
    return Rectangle(width=w, height=h, stroke_color=INK, stroke_width=2, fill_color=color, fill_opacity=1)


def tree(h=1.2):
    trunk = Rectangle(width=h * 0.1, height=h * 0.3, stroke_width=0, fill_color="#6B4F2A", fill_opacity=1)
    top = Triangle(stroke_width=0, fill_color="#2F6B4A", fill_opacity=1).stretch_to_fit_width(h * 0.6) \
        .stretch_to_fit_height(h * 0.8).next_to(trunk, UP, buff=0)
    return VGroup(trunk, top)




# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        date = year_title("DECEMBER 1932", 84)
        self.play(AddTextLetterByLetter(date), run_time=0.9)
        self.cue("Warsaw")
        place = pill("Warsaw, Poland", ACCENT, 30).next_to(date, DOWN, buff=0.2)
        self.play(FadeIn(place, shift=DOWN * 0.2))
        self.cue("twenty-seven-year-old")
        man = person(INK, 1.6).move_to(RIGHT * 3.4 + DOWN * 0.9)
        age = label("27, mathematician", 30, MUTED).next_to(man, UP, buff=0.25)
        self.play(FadeIn(man, shift=UP * 0.2), FadeIn(age), FadeOut(place))
        self.cue("paper")
        desk = Line(LEFT * 6 + DOWN * 2.2, RIGHT * 6 + DOWN * 2.2, color=MUTED, stroke_width=4)
        pp = paper(["GXQVR HZLMB", "PDNPDN KAEW", "TYOLQ SWURE"], 4.6, 28).move_to(LEFT * 2.4 + DOWN * 0.6)
        pc = pencil(1.8, 0.5).next_to(pp, RIGHT, buff=0.1).shift(DOWN * 0.4)
        self.play(Create(desk), FadeIn(pp, shift=UP * 0.3), FadeIn(pc))
        self.cue("German")
        tag = pill("German army messages", RED_C, 28, INK).next_to(pp, UP, buff=0.25)
        self.play(FadeIn(tag), Indicate(pp.txt, color=RED_C))
        self.cue("nobody")
        q = title("?", 100, RED_C).next_to(pp, DOWN, buff=0.1).shift(LEFT * 1.0)
        self.play(FadeIn(q, scale=1.5))
        self.cue("weeks")
        self.play(FadeOut(q), FadeOut(tag), pc.animate.shift(LEFT * 1.0 + UP * 0.3), run_time=0.8)
        self.play(pc.animate.shift(RIGHT * 0.8 + DOWN * 0.2), run_time=0.6)
        self.cue("wiring")
        rs = rotors("RAZ", 1.6).move_to(RIGHT * 3.4 + UP * 0.9).set_z_index(5)
        self.play(FadeOut(age), FadeIn(rs, scale=0.6), Flash(rs.get_center(), color=ACCENT, flash_radius=1.4))
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        myth = label("The popular story:", 32, MUTED).move_to(UP * 2.6 + LEFT * 2.6)
        uk = card([("Britain", 34, INK, BOLD), ("Alan Turing", 30, MUTED, NORMAL)], 3.4, BLUE_C).move_to(LEFT * 2.6 + UP * 1.0)
        self.play(FadeIn(myth), FadeIn(uk, shift=UP * 0.2))
        self.cue("earlier")
        pl = VGroup(*[person(c, 1.2) for c in (ACCENT, INK, ACCENT)]).arrange(RIGHT, buff=0.35).move_to(RIGHT * 2.6 + UP * 1.2)
        pll = label("3 Polish mathematicians", 30, ACCENT).next_to(pl, DOWN, buff=0.25)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in pl], lag_ratio=0.2), FadeIn(pll))
        self.cue("done")
        first = stamp("FIRST", GREEN_C, 56, 0.08).next_to(pll, DOWN, buff=0.2)
        self.play(FadeIn(first, scale=1.4), uk.animate.set_opacity(0.4))
        self.cue("back")
        arrow = Arrow(LEFT * 0.6 + DOWN * 2.2, LEFT * 4.2 + DOWN * 2.2, color=MUTED, buff=0, stroke_width=6)
        back = label("back to the beginning", 28, MUTED).next_to(arrow, UP, buff=0.1)
        self.play(GrowArrow(arrow), FadeIn(back))
        self.finish()


class Scherbius(TimedScene):
    def construct(self):
        yr = year_title("1918", 80)
        self.play(FadeIn(yr, shift=DOWN * 0.2))
        self.cue("Arthur")
        man = person(INK, 1.6).move_to(LEFT * 4.2 + DOWN * 0.2)
        nm = label("Arthur Scherbius", 28, INK).next_to(man, DOWN, buff=0.2)
        doc = paper(["PATENT", "~~~~~~", "~~~~"], 2.2, 26).move_to(LEFT * 1.6 + DOWN * 0.1)
        self.play(FadeIn(man), FadeIn(nm), FadeIn(doc, shift=UP * 0.2))
        self.cue("Enigma")
        m = enigma(3.8, 2.6).move_to(RIGHT * 3.4 + UP * 0.2)
        ml = title("ENIGMA", 54, ACCENT).next_to(m, UP, buff=0.15)
        self.play(FadeIn(m, shift=LEFT * 0.3), FadeIn(ml))
        self.cue("businesses")
        biz = pill("for businesses", BLUE_C, 26, INK).next_to(m, DOWN, buff=0.3)
        self.play(FadeIn(biz, shift=UP * 0.2))
        self.cue("navy")
        tl = VGroup(pill("1926 · navy", PANEL, 26, INK), pill("1928 · army", PANEL, 26, INK)).arrange(RIGHT, buff=0.3)
        tl.next_to(VGroup(doc, nm), DOWN, buff=0.4).align_to(man, LEFT)
        for p in tl:
            p[0].set_stroke(RED_C, 3)
        self.play(FadeIn(tl[0], shift=UP * 0.2), FadeOut(biz))
        self.cue("army")
        self.play(FadeIn(tl[1], shift=UP * 0.2))
        self.finish()


class HowItWorks(TimedScene):
    def construct(self):
        key = VGroup(Circle(radius=0.42, stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1), letter("A", 40))
        key.move_to(LEFT * 4.0 + DOWN * 0.4)
        kl = label("key", 26, MUTED).next_to(key, DOWN, buff=0.2)
        self.play(FadeIn(key), FadeIn(kl))
        self.cue("current")
        rs = rotors("AQM", 2.4).move_to(RIGHT * 0.6 + UP * 0.2)
        refl = RoundedRectangle(corner_radius=0.1, width=0.4, height=2.4, stroke_color=PURPLE_C, stroke_width=4,
                                fill_color=PANEL, fill_opacity=1).next_to(rs, RIGHT, buff=0.3)
        self.play(FadeIn(rs), FadeIn(refl))
        self.cue("rotors")
        rl = label("rotors", 28, INK).next_to(rs, UP, buff=0.2)
        lamp = VGroup(Circle(radius=0.42, stroke_color=MUTED, stroke_width=4, fill_color="#05080F", fill_opacity=1), letter("T", 40, MUTED))
        lamp.move_to(LEFT * 4.0 + UP * 1.6)
        ll = label("lamp", 26, MUTED).next_to(lamp, UP, buff=0.2)
        self.play(FadeIn(rl), FadeIn(lamp), FadeIn(ll))
        y1, y2 = -0.4, 0.6
        path = polyline([key.get_right(), [rs.get_left()[0], y1, 0], [refl.get_center()[0], y1, 0],
                         [refl.get_center()[0], y2, 0], [rs.get_left()[0], y2, 0], [lamp.get_right()[0] + 0.6, y2, 0],
                         lamp.get_right() + RIGHT * 0.05], ACCENT, 6)
        self.cue("bounced")
        self.play(Create(path), run_time=1.2)
        self.cue("lit")
        self.play(lamp[0].animate.set_fill(ACCENT, 1), lamp[1].animate.set_color(BG), run_time=0.4)
        self.cue("clicked")
        self.play(FadeOut(path), lamp[0].animate.set_fill("#05080F", 1), lamp[1].animate.set_color(MUTED), set_rotor(rs[2], "N"))
        out = tiles("AAAA", INK).move_to(LEFT * 1.0 + DOWN * 1.9)
        arr = Arrow(out.get_right(), out.get_right() + RIGHT * 1.0, color=MUTED, buff=0.1)
        res = tiles("TKBQ", ACCENT).next_to(arr, RIGHT, buff=0.1)
        self.cue("same")
        self.play(FadeIn(out), GrowArrow(arr))
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in res], lag_ratio=0.25),
                  set_rotor(rs[2], "O"), run_time=1.2)
        self.finish()


class Plugboard(TimedScene):
    def construct(self):
        head = title("PLUGBOARD", 60, ACCENT).to_edge(UP, buff=0.4)
        top = tiles("ABCDEF", INK, 0.7, 34).move_to(UP * 1.4)
        self.play(FadeIn(head), FadeIn(top))
        self.cue("swapped")
        c1 = CurvedArrow(top[0].get_bottom(), top[3].get_bottom(), color=BLUE_C, angle=PI / 2)
        c2 = CurvedArrow(top[1].get_bottom(), top[5].get_bottom(), color=GREEN_C, angle=PI / 2)
        self.play(Create(c1), Create(c2))
        sw = mono("A ↔ D   B ↔ F", 34, INK).next_to(top, DOWN, buff=1.2)
        self.play(FadeIn(sw))
        self.cue("reflector")
        self.play(FadeOut(VGroup(top, c1, c2, sw)), FadeOut(head))
        rs = rotors("AQM", 2.0).move_to(LEFT * 1.0 + UP * 0.6)
        refl = RoundedRectangle(corner_radius=0.1, width=0.45, height=2.0, stroke_color=PURPLE_C, stroke_width=4,
                                fill_color=PANEL, fill_opacity=1).next_to(rs, RIGHT, buff=0.3)
        rlab = label("reflector", 30, PURPLE_C).next_to(refl, RIGHT, buff=0.25)
        self.play(FadeIn(rs), FadeIn(refl), FadeIn(rlab))
        self.cue("strange")
        ab = VGroup(letter("A", 90, INK), mono("→", 90, MUTED), letter("A", 90, INK)).arrange(RIGHT, buff=0.4)
        ab.move_to(DOWN * 1.4)
        self.play(FadeIn(ab))
        self.cue("itself")
        x = Cross(ab, stroke_color=RED_C, stroke_width=8)
        self.play(Create(x))
        self.cue("Remember")
        note = pill("remember this", ACCENT, 28).next_to(ab, RIGHT, buff=0.5)
        self.play(FadeIn(note, shift=LEFT * 0.2))
        self.finish()


class Settings(TimedScene):
    def construct(self):
        rs = rotors("AQM", 2.0).move_to(LEFT * 2.6 + UP * 1.0)
        self.play(FadeIn(rs))
        self.cue("rotors")
        opts = VGroup(pill("which rotors", PANEL, 28, INK), pill("what order", PANEL, 28, INK),
                      pill("start where", PANEL, 28, INK)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 2.6 + UP * 1.0)
        for o in opts:
            o[0].set_stroke(ACCENT, 3)
        self.play(FadeIn(opts[0], shift=LEFT * 0.2))
        self.cue("order")
        self.play(FadeIn(opts[1], shift=LEFT * 0.2), Swap(rs[0], rs[2]))
        self.cue("starting")
        self.play(FadeIn(opts[2], shift=LEFT * 0.2), set_rotor(rs[1], "K"), set_rotor(rs[0], "Z"))
        self.cue("astronomical")
        big = title("ASTRONOMICAL", 70, ACCENT).move_to(DOWN * 0.9)
        self.play(FadeIn(big, scale=0.6))
        self.cue("convinced")
        st = stamp("UNBREAKABLE", RED_C, 40, -0.06).next_to(big, DOWN, buff=0.2)
        self.play(FadeIn(st, scale=1.4))
        self.finish()


class Codebreakers(TimedScene):
    def construct(self):
        num = title("159,000,000,000,000,000,000", 58, ACCENT).move_to(UP * 2.4)
        sub = label("later army model, with plugboard", 26, MUTED).next_to(num, DOWN, buff=0.15)
        self.play(FadeIn(num, shift=DOWN * 0.2))
        self.play(FadeIn(sub))
        self.cue("language")
        ling = card([("language experts", 30, INK, BOLD)], 3.6, MUTED).move_to(LEFT * 3.4 + DOWN * 0.1)
        self.play(FadeIn(ling))
        self.cue("random")
        gib = mono("QXZVB RKLWE", 34, RED_C).next_to(ling, DOWN, buff=0.35)
        self.play(FadeIn(gib), ling.animate.set_opacity(0.4))
        self.cue("mathematics")
        uni = card([("University of Poznań", 30, INK, BOLD), ("mathematics students", 26, ACCENT, NORMAL)], 3.8, GREEN_C)
        uni.move_to(RIGHT * 3.0 + DOWN * 0.3)
        arr = Arrow(ling.get_right(), uni.get_left(), color=GREEN_C, buff=0.2)
        self.play(GrowArrow(arr), FadeIn(uni, shift=LEFT * 0.3))
        self.finish()


class Mathematicians(TimedScene):
    def construct(self):
        head = VGroup(title("1932", 64, INK), label("Polish Cipher Bureau", 30, MUTED)).arrange(DOWN, buff=0.08).to_edge(UP, buff=0.3)
        self.play(FadeIn(head))
        self.cue("three")
        names = ["Marian Rejewski", "Jerzy Różycki", "Henryk Zygalski"]
        cols = [ACCENT, BLUE_C, GREEN_C]
        ppl = VGroup(*[VGroup(person(c, 1.6), label(n, 27, INK)).arrange(DOWN, buff=0.25)
                       for c, n in zip(cols, names)]).arrange(RIGHT, buff=0.35).move_to(DOWN * 0.4)
        self.play(FadeIn(ppl[0][0], shift=UP * 0.3))
        self.cue("Rejewski")
        self.play(FadeIn(ppl[0][1]))
        self.cue("Jerzy")
        self.play(FadeIn(ppl[1], shift=UP * 0.3))
        self.cue("Henryk")
        self.play(FadeIn(ppl[2], shift=UP * 0.3))
        self.cue("wiring")
        q = label("inner wiring: ?", 30, RED_C).next_to(ppl, DOWN, buff=0.35)
        self.play(FadeIn(q))
        self.finish()


class Mistake(TimedScene):
    def construct(self):
        man = person(ACCENT, 1.0).move_to(LEFT * 4.2 + UP * 2.2)
        nm = label("Rejewski", 28, ACCENT).next_to(man, RIGHT, buff=0.2)
        self.play(FadeIn(man), FadeIn(nm))
        self.cue("three-letter")
        key = tiles("PDN", INK, 0.9, 50).move_to(UP * 0.9)
        kl = label("key", 30, MUTED).next_to(key, UP, buff=0.25)
        self.play(FadeIn(key), FadeIn(kl))
        self.cue("twice")
        twice = tiles("PDNPDN", INK, 0.9, 50).move_to(UP * 0.9)
        self.play(Transform(key, twice))
        enc = tiles("LOKRGM", RED_C, 0.9, 50).move_to(DOWN * 1.0)
        ar = Arrow(UP * 0.25, DOWN * 0.35, color=MUTED, buff=0)
        self.play(GrowArrow(ar), FadeIn(enc, shift=DOWN * 0.2))
        self.cue("fourth")
        b1 = SurroundingRectangle(enc[0], color=ACCENT, buff=0.06, stroke_width=5)
        b4 = SurroundingRectangle(enc[3], color=ACCENT, buff=0.06, stroke_width=5)
        link = ArcBetweenPoints(enc[0].get_bottom() + DOWN * 0.1, enc[3].get_bottom() + DOWN * 0.1, angle=PI / 2, color=ACCENT, stroke_width=5)
        self.play(Create(b1), Create(b4), Create(link))
        self.cue("fifth")
        b2 = SurroundingRectangle(enc[1], color=BLUE_C, buff=0.06, stroke_width=5)
        b5 = SurroundingRectangle(enc[4], color=BLUE_C, buff=0.06, stroke_width=5)
        self.play(Create(b2), Create(b5))
        self.cue("crack")
        crack = polyline([[3.0, 0.4, 0], [3.4, -0.3, 0], [3.0, -0.9, 0], [3.4, -1.6, 0]], RED_C, 7)
        dl = title("CRACK", 50, RED_C).move_to(RIGHT * 3.2 + DOWN * 2.1)
        self.play(Create(crack), FadeIn(dl))
        self.finish()


class Cycles(TimedScene):
    def construct(self):
        msgs = VGroup(*[paper([s], 2.0, 22) for s in ("LOK RGM", "DVT KZU", "AXF DQS", "KPL AWE")]).arrange_in_grid(2, 2, buff=0.2)
        msgs.move_to(LEFT * 4.0 + UP * 0.8)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in msgs], lag_ratio=0.15))
        self.cue("chains")
        pts = [RIGHT * 2.6 + UP * 1.7, RIGHT * 4.3 + UP * 0.0, RIGHT * 1.0 + UP * 0.0]
        lets = VGroup(*[VGroup(Circle(radius=0.45, stroke_color=ACCENT, stroke_width=4, fill_color=PANEL, fill_opacity=1),
                               letter(c, 44)).move_to(p) for c, p in zip("ADK", pts)])
        for l in lets:
            l[1].move_to(l[0])
        self.play(FadeIn(lets[0]))
        self.cue("D")
        a1 = Arrow(lets[0].get_center(), lets[1].get_center(), buff=0.5, color=ACCENT)
        self.play(FadeIn(lets[1]), GrowArrow(a1))
        self.cue("K")
        a2 = Arrow(lets[1].get_center(), lets[2].get_center(), buff=0.5, color=ACCENT)
        self.play(FadeIn(lets[2]), GrowArrow(a2))
        self.cue("back")
        a3 = Arrow(lets[2].get_center(), lets[0].get_center(), buff=0.5, color=ACCENT)
        self.play(GrowArrow(a3))
        self.cue("lengths")
        ln = pill("length: 3", ACCENT, 28).move_to(RIGHT * 2.6 + DOWN * 1.1)
        self.play(FadeIn(ln))
        self.cue("plugboard")
        pb = label("plugboard doesn't matter", 28, GREEN_C).move_to(LEFT * 4.0 + DOWN * 1.0)
        self.play(FadeIn(pb))
        self.cue("shrank")
        lakh = title("≈ 100,000", 64, GREEN_C).move_to(LEFT * 4.0 + DOWN * 1.9)
        self.play(FadeIn(lakh, scale=0.6), FadeOut(msgs))
        self.finish()


class SpyHelp(TimedScene):
    def construct(self):
        r = rotor("?", 2.6).move_to(LEFT * 3.6 + UP * 0.6)
        self.play(FadeIn(r))
        q = label("wiring: ?", 30, RED_C).next_to(r, DOWN, buff=0.3)
        self.play(FadeIn(q))
        self.cue("French")
        env = VGroup(Rectangle(width=2.0, height=1.3, stroke_color=INK, stroke_width=3, fill_color="#E9E2D3", fill_opacity=1))
        flap = Polygon(env[0].get_corner(UL), env[0].get_corner(UR), env[0].get_center() + DOWN * 0.1,
                       stroke_color=MUTED, stroke_width=3, fill_opacity=0)
        env.add(flap).move_to(RIGHT * 3.4 + UP * 2.2)
        fl = label("from France", 26, BLUE_C).next_to(env, DOWN, buff=0.15)
        self.play(FadeIn(env, shift=LEFT * 0.4), FadeIn(fl))
        self.cue("documents")
        docs = VGroup(*[paper(["SETTINGS", "I II III"], 1.8, 20) for _ in range(2)]).arrange(RIGHT, buff=0.2).move_to(RIGHT * 0.2 + UP * 1.1)
        self.play(TransformFromCopy(env, docs))
        self.cue("equations")
        eq = mono("P = SNQRQ'N'S'", 40, ACCENT).move_to(RIGHT * 1.2 + DOWN * 0.5)
        self.play(Write(eq), run_time=1.2)
        self.cue("December")
        date = pill("December 1932", ACCENT, 30).move_to(RIGHT * 1.2 + DOWN * 1.7)
        self.play(FadeIn(date, shift=UP * 0.2))
        self.cue("fell")
        wires = VGroup(*[Line(r.body.get_left() + UP * y1 + RIGHT * 0.1, r.body.get_right() + UP * y2 + LEFT * 0.1, color=GREEN_C, stroke_width=3)
                         for y1, y2 in [(0.9, -0.3), (0.5, 0.8), (-0.2, -0.9), (-0.8, 0.2)]])
        self.play(FadeOut(r.win), FadeOut(r.ch), Create(wires), q.animate.become(label("wiring found", 30, GREEN_C).move_to(q)))
        self.finish()


class Schmidt(TimedScene):
    def construct(self):
        man = person(MUTED, 1.8).move_to(LEFT * 4.0 + DOWN * 0.1)
        nm = label("Hans-Thilo Schmidt", 30, INK).next_to(man, DOWN, buff=0.25)
        self.play(FadeIn(man), FadeIn(nm))
        self.cue("cipher")
        off = pill("German army cipher office", PANEL, 26, INK).next_to(man, UP, buff=0.3)
        off[0].set_stroke(RED_C, 3)
        self.play(FadeIn(off))
        self.cue("manuals")
        items = VGroup(card([("instruction manuals", 28, INK, NORMAL)], 3.8, BLUE_C),
                       card([("key setting lists", 28, INK, NORMAL)], 3.8, BLUE_C)).arrange(DOWN, buff=0.25).move_to(RIGHT * 2.6 + UP * 1.0)
        ar = Arrow(man.get_right(), items.get_left(), color=MUTED, buff=0.3)
        self.play(GrowArrow(ar), FadeIn(items[0]))
        self.cue("lists")
        self.play(FadeIn(items[1]))
        self.cue("none")
        miss = card([("rotor wiring", 28, RED_C, BOLD)], 3.8, RED_C).next_to(items, DOWN, buff=0.25)
        x = Cross(miss[1], stroke_color=RED_C, stroke_width=5)
        self.play(FadeIn(miss), Create(x))
        self.cue("Only")
        g = pill("only mathematics", GREEN_C, 30).next_to(miss, DOWN, buff=0.3)
        self.play(FadeIn(g, scale=1.2))
        self.finish()


class Replicas(TimedScene):
    def construct(self):
        ms = VGroup(*[enigma(2.8, 1.9) for _ in range(3)]).arrange(RIGHT, buff=0.35).move_to(UP * 1.4)
        self.play(FadeIn(ms[0], shift=UP * 0.2))
        self.cue("AVA")
        ava = pill("AVA, Warsaw", ACCENT, 28).next_to(ms, DOWN, buff=0.25)
        self.play(FadeIn(ava), LaggedStart(FadeIn(ms[1]), FadeIn(ms[2]), lag_ratio=0.3))
        self.cue("years")
        tl = NumberLine(x_range=[1933, 1938, 1], length=8, color=MUTED, include_numbers=False).move_to(DOWN * 0.9)
        ys = VGroup(*[mono(str(y), 22, MUTED).next_to(tl.n2p(y), DOWN, buff=0.15) for y in range(1933, 1939)])
        prog = Line(tl.n2p(1933), tl.n2p(1938), color=GREEN_C, stroke_width=8)
        self.play(FadeIn(tl), FadeIn(ys))
        self.play(Create(prog), run_time=1.5)
        self.cue("cyclometer")
        cyc = pill("cyclometer", BLUE_C, 28, INK).move_to(LEFT * 3.0 + DOWN * 2.1)
        self.play(FadeIn(cyc, shift=UP * 0.2))
        self.cue("catalogue")
        cards = VGroup(*[Rectangle(width=1.2, height=0.7, stroke_color=INK, stroke_width=2, fill_color=PANEL, fill_opacity=1)
                         for _ in range(5)])
        for i, c in enumerate(cards):
            c.move_to(RIGHT * (2.0 + i * 0.12) + DOWN * (2.0 - i * 0.06))
        cl = label("card catalogue", 26, INK).next_to(cards, RIGHT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=0.1), FadeIn(cl))
        self.finish()


class Bomba(TimedScene):
    def construct(self):
        yr = year_title("1938", 76)
        self.play(FadeIn(yr))
        self.cue("machines")
        b = bomba_machine(3.0).move_to(LEFT * 2.6 + DOWN * 0.3)
        self.play(FadeIn(b, shift=UP * 0.3))
        self.cue("automatically")
        marks, anims = spin(b.drums, 2 * TAU)
        self.add(marks)
        self.play(*anims, run_time=1.6, rate_func=linear)
        self.cue("setting")
        found = pill("setting found!", GREEN_C, 30).move_to(RIGHT * 2.8 + DOWN * 0.6)
        self.play(*spin(b.drums, TAU)[1], FadeIn(found, scale=1.2), b.frame.animate.set_stroke(GREEN_C))
        self.cue("bomba")
        bl = title("BOMBA", 70, ACCENT).move_to(RIGHT * 2.8 + UP * 0.8)
        self.play(FadeIn(bl, scale=1.2))
        self.finish()


class Sheets(TimedScene):
    def construct(self):
        six = VGroup(*[bomba_machine(1.1) for _ in range(6)]).arrange(RIGHT, buff=0.2).move_to(UP * 2.3)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in six], lag_ratio=0.1))
        self.cue("Zygalski")
        man = person(GREEN_C, 1.2).move_to(LEFT * 5.0 + DOWN * 0.6)
        nm = label("Zygalski", 28, GREEN_C).next_to(man, DOWN, buff=0.15)
        self.play(FadeIn(man), FadeIn(nm))
        self.cue("perforated")
        sh = VGroup(*[sheet_with_holes(s) for s in (1, 2, 3)])
        for i, s in enumerate(sh):
            s.move_to(LEFT * 1.6 + RIGHT * i * 2.7 + DOWN * 0.6)
        self.play(LaggedStart(*[FadeIn(s) for s in sh], lag_ratio=0.2))
        self.cue("Stack")
        common = Square(2.4 / 12, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        target = RIGHT * 1.1 + DOWN * 0.6
        self.play(*[s.animate.move_to(target) for s in sh], run_time=1.2)
        common.move_to(target + np.array([2.4 / 12, -2 * 2.4 / 12, 0]))
        self.cue("through")
        glow = Circle(radius=0.4, stroke_width=0, fill_color=ACCENT, fill_opacity=0.35).move_to(common)
        self.play(FadeIn(common), FadeIn(glow, scale=0.3))
        self.cue("hiding")
        tag = pill("right setting", ACCENT, 28).next_to(sh[0], RIGHT, buff=0.4)
        self.play(FadeIn(tag), Flash(common.get_center(), color=ACCENT))
        self.finish()


class FiveRotors(TimedScene):
    def construct(self):
        date = year_title("DECEMBER 1938", 72)
        self.play(FadeIn(date))
        three = rotors("ABC", 1.8).move_to(UP * 0.7)
        self.play(FadeIn(three))
        self.cue("two")
        five = rotors("ABCDE", 1.8).move_to(UP * 0.7)
        for r in five[3:]:
            r.body.set_stroke(RED_C)
        self.play(ReplacementTransform(three, five))
        self.cue("tenfold")
        x10 = title("× 10 WORK", 72, RED_C).move_to(DOWN * 1.7 + LEFT * 2.3)
        self.play(FadeIn(x10, scale=1.4))
        self.cue("resources")
        b = VGroup(*[bomba_machine(0.6) for _ in range(6)]).arrange(RIGHT, buff=0.1).move_to(DOWN * 1.6 + RIGHT * 2.3)
        need = label("6 bombas: not enough", 26, MUTED).next_to(b, DOWN, buff=0.15)
        self.play(FadeIn(b), FadeIn(need))
        self.play(b.animate.set_opacity(0.35))
        self.finish()


class SixToSixty(TimedScene):
    def construct(self):
        five = rotors("ABCDE", 1.4).move_to(UP * 1.9)
        pick = label("choose any 3", 30, MUTED).next_to(five, DOWN, buff=0.2)
        self.play(FadeIn(five), FadeIn(pick))
        self.cue("six")
        a = VGroup(title("6", 120, INK), label("rotor orders", 26, MUTED)).arrange(DOWN, buff=0.05).move_to(LEFT * 3.0 + DOWN * 0.8)
        self.play(FadeIn(a))
        self.cue("sixty")
        arr = Arrow(LEFT * 1.6 + DOWN * 0.6, RIGHT * 1.2 + DOWN * 0.6, color=RED_C, stroke_width=8)
        b = VGroup(title("60", 120, RED_C), label("rotor orders", 26, MUTED)).arrange(DOWN, buff=0.05).move_to(RIGHT * 3.0 + DOWN * 0.8)
        self.play(GrowArrow(arr), FadeIn(b, scale=1.3))
        self.cue("bombas")
        need = pill("10× the bombas", RED_C, 28, INK).move_to(LEFT * 2.6 + DOWN * 2.1)
        self.play(FadeIn(need, shift=UP * 0.2))
        self.cue("sheets")
        need2 = pill("10× the sheets", RED_C, 28, INK).move_to(RIGHT * 2.6 + DOWN * 2.1)
        self.play(FadeIn(need2, shift=UP * 0.2))
        self.finish()


class Pyry(TimedScene):
    def construct(self):
        date = year_title("JULY 1939", 72)
        self.play(FadeIn(date))
        self.cue("forest")
        trees = VGroup(*[tree(h) for h in (1.6, 1.2, 1.8, 1.3, 1.5, 1.1, 1.7)]).arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
        trees.scale(0.75).move_to(DOWN * 2.0)
        pl = label("Pyry, near Warsaw", 28, MUTED).next_to(date, DOWN, buff=0.15)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in trees], lag_ratio=0.08), FadeIn(pl))
        self.cue("British")
        poles = VGroup(*[person(ACCENT, 1.0) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to(LEFT * 2.9 + UP * 0.6)
        uk = person(BLUE_C, 1.0).move_to(RIGHT * 2.2 + UP * 0.6)
        fr = person(PURPLE_C, 1.0).move_to(RIGHT * 3.6 + UP * 0.6)
        labs = VGroup(label("Poland", 26, ACCENT).next_to(poles, UP, buff=0.15),
                      label("Britain", 26, BLUE_C).next_to(uk, UP, buff=0.15),
                      label("France", 26, PURPLE_C).next_to(fr, UP, buff=0.15))
        self.play(FadeIn(poles), FadeIn(uk), FadeIn(fr), FadeIn(labs))
        dc = paper(["ENIGMA"], 1.6, 22).move_to(poles.get_right() + RIGHT * 0.9)
        self.play(FadeIn(dc))
        self.play(dc.animate.move_to(RIGHT * 2.9 + DOWN * 0.55), run_time=1.0)
        self.cue("replica")
        reps = VGroup(enigma(1.4, 1.0), enigma(1.4, 1.0)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 2.9 + DOWN * 0.55)
        self.play(ReplacementTransform(dc, reps))
        self.cue("weeks")
        later = pill("5 weeks later: war", RED_C, 28, INK).move_to(LEFT * 2.6 + DOWN * 0.6)
        self.play(FadeIn(later, shift=UP * 0.2), date.animate.set_color(RED_C))
        self.finish()


class Escape(TimedScene):
    def construct(self):
        cards = VGroup(card([("Britain", 28, BLUE_C, BOLD), ("Alastair Denniston", 26, INK, NORMAL), ("Dilly Knox", 26, INK, NORMAL)], 3.8, BLUE_C),
                       card([("France", 28, PURPLE_C, BOLD), ("Gustave Bertrand", 26, INK, NORMAL)], 3.8, PURPLE_C)).arrange(RIGHT, buff=0.5)
        cards.move_to(UP * 1.8)
        self.play(FadeIn(cards[0], shift=UP * 0.2))
        self.cue("Gustave")
        self.play(FadeIn(cards[1], shift=UP * 0.2))
        self.cue("September")
        pl = VGroup(Dot(radius=0.14, color=ACCENT), label("Poland", 26, ACCENT)).arrange(DOWN, buff=0.1).move_to(RIGHT * 3.6 + DOWN * 0.6)
        fr = VGroup(Dot(radius=0.14, color=PURPLE_C), label("France", 26, PURPLE_C)).arrange(DOWN, buff=0.1).move_to(LEFT * 3.6 + DOWN * 0.6)
        self.play(cards.animate.set_opacity(0.3), FadeIn(pl), FadeIn(fr))
        self.cue("escaped")
        route = ArcBetweenPoints(pl[0].get_center(), fr[0].get_center(), angle=-PI / 4, color=ACCENT, stroke_width=5)
        team = VGroup(*[person(ACCENT, 0.5) for _ in range(3)]).arrange(RIGHT, buff=0.08).move_to(pl[0].get_center() + UP * 0.5)
        self.play(FadeIn(team))
        self.play(Create(route), MoveAlongPath(team, route.copy().shift(UP * 0.5)), run_time=2.0)
        self.cue("January")
        t = VGroup(person(BLUE_C, 0.6), label("Turing in Paris · January 1940", 26, BLUE_C)).arrange(RIGHT, buff=0.2)
        t.next_to(fr, DOWN, buff=0.4).shift(RIGHT * 1.8)
        self.play(FadeIn(t, shift=UP * 0.2))
        self.finish()


class Bletchley(TimedScene):
    def construct(self):
        place = year_title("BLETCHLEY PARK, ENGLAND", 64)
        self.play(FadeIn(place))
        self.cue("Turing")
        man = person(BLUE_C, 1.6).move_to(LEFT * 3.8 + DOWN * 0.3)
        nm = label("Alan Turing", 30, BLUE_C).next_to(man, DOWN, buff=0.2)
        self.play(FadeIn(man), FadeIn(nm))
        self.cue("Bombe")
        m = bombe_machine(3.6, 2.2).move_to(RIGHT * 1.2 + DOWN * 0.2)
        ml = title("THE BOMBE", 54, ACCENT).next_to(m, UP, buff=0.15)
        self.play(FadeIn(m, shift=UP * 0.2), FadeIn(ml))
        self.cue("guessed")
        crib = pill("guess: WETTER… (weather)", PANEL, 26, ACCENT).next_to(m, DOWN, buff=0.3)
        crib[0].set_stroke(ACCENT, 3)
        self.play(FadeIn(crib, shift=UP * 0.2))
        marks, anims = spin(m.drums, TAU)
        self.add(marks)
        self.play(*anims, run_time=1.4, rate_func=linear)
        self.cue("March")
        dt = pill("March 1940 · first Bombe", GREEN_C, 28).next_to(m, DOWN, buff=0.35)
        self.play(FadeOut(crib), FadeIn(dt, shift=UP * 0.2), m.frame.animate.set_stroke(GREEN_C))
        self.finish()


class Crib(TimedScene):
    def construct(self):
        head = label("crib = a guessed word", 34, ACCENT).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        cipher = "QWZXREIVTYRESXBF"
        top = tiles(cipher, INK, 0.6, 30).move_to(UP * 1.4)
        crib_txt = "WETTERBERICHT"
        cr = tiles(crib_txt, ACCENT, 0.6, 30, ACCENT)
        cr.next_to(top, DOWN, buff=0.3).align_to(top, LEFT)
        wl = label("German for 'weather report'", 24, MUTED).next_to(cr, DOWN, buff=0.2).align_to(cr, LEFT)
        self.play(FadeIn(top), FadeIn(cr), FadeIn(wl))
        self.cue("itself")
        rule = VGroup(letter("A", 50), mono("≠", 60, RED_C), letter("A", 50)).arrange(RIGHT, buff=0.3)
        rule.move_to(DOWN * 1.6 + RIGHT * 3.6)
        self.play(FadeIn(rule))
        self.cue("Slide")
        step = top[1].get_center()[0] - top[0].get_center()[0]
        self.play(cr.animate.shift(RIGHT * step), wl.animate.shift(RIGHT * step))
        self.cue("impossible")
        bad = [i for i, c in enumerate(crib_txt) if i + 1 < len(cipher) and cipher[i + 1] == c]
        boxes = VGroup(*[SurroundingRectangle(VGroup(top[i + 1], cr[i]), color=RED_C, buff=0.05, stroke_width=5) for i in bad])
        no = label("impossible here", 28, RED_C).move_to(DOWN * 1.6 + LEFT * 2.4)
        self.play(Create(boxes), FadeIn(no))
        self.cue("threw")
        self.play(FadeOut(boxes), FadeOut(no), cr.animate.shift(RIGHT * step * 2), wl.animate.shift(RIGHT * step * 2))
        ok = label("possible", 28, GREEN_C).move_to(DOWN * 1.6 + LEFT * 2.4)
        self.play(FadeIn(ok), cr.animate.set_color(GREEN_C))
        self.finish()


class Welchman(TimedScene):
    def construct(self):
        man = person(GREEN_C, 1.5).move_to(LEFT * 4.6 + UP * 0.4)
        nm = label("Gordon Welchman", 28, GREEN_C).next_to(man, DOWN, buff=0.2)
        self.play(FadeIn(man), FadeIn(nm))
        self.cue("diagonal")
        grid = VGroup(*[Square(0.3, stroke_color=MUTED, stroke_width=1) for _ in range(36)]).arrange_in_grid(6, 6, buff=0)
        grid.move_to(LEFT * 0.6 + UP * 0.4)
        diag = Line(grid.get_corner(UL), grid.get_corner(DR), color=ACCENT, stroke_width=6)
        dl = label("diagonal board", 26, ACCENT).next_to(grid, DOWN, buff=0.2)
        self.play(FadeIn(grid), Create(diag), FadeIn(dl))
        self.cue("false")
        bars = VGroup(Rectangle(width=0.8, height=2.4, stroke_width=0, fill_color=RED_C, fill_opacity=1),
                      Rectangle(width=0.8, height=0.5, stroke_width=0, fill_color=GREEN_C, fill_opacity=1)).arrange(RIGHT, buff=0.4, aligned_edge=DOWN)
        bars.move_to(RIGHT * 3.4 + UP * 0.6)
        bl = label("false results", 24, MUTED).next_to(bars, DOWN, buff=0.15)
        self.play(GrowFromEdge(bars[0], DOWN), FadeIn(bl))
        self.play(GrowFromEdge(bars[1], DOWN))
        self.cue("August")
        aug = pill("August 1940", ACCENT, 28).move_to(LEFT * 4.6 + DOWN * 1.8)
        self.play(FadeIn(aug, shift=UP * 0.2))
        self.cue("two")
        many = VGroup(*[bombe_machine(0.5, 0.35) for _ in range(20)]).arrange_in_grid(2, 10, buff=0.06).move_to(RIGHT * 2.4 + DOWN * 1.8)
        ml = label("200+", 30, INK, BOLD).next_to(many, LEFT, buff=0.2)
        self.play(LaggedStart(*[FadeIn(x) for x in many], lag_ratio=0.03), FadeIn(ml))
        self.finish()


class Lesson(TimedScene):
    def construct(self):
        q = title("WHY DID ENIGMA LOSE?", 70, ACCENT).to_edge(UP, buff=0.35)
        self.play(FadeIn(q, scale=1.1))
        self.cue("flaw")
        f1 = card([("design flaw", 30, RED_C, BOLD), ("A never becomes A", 26, INK, NORMAL)], 3.6, RED_C).move_to(LEFT * 2.1 + UP * 1.0)
        self.play(FadeIn(f1, shift=UP * 0.2))
        self.cue("habits")
        f2 = card([("human habits", 30, RED_C, BOLD), ("repeating the key", 26, INK, NORMAL)], 3.6, RED_C).move_to(RIGHT * 2.1 + UP * 1.0)
        self.play(FadeIn(f2, shift=UP * 0.2))
        self.cue("enemy")
        m = enigma(2.2, 1.5).move_to(LEFT * 2.4 + DOWN * 1.0)
        ml = label("machine: public", 26, MUTED).next_to(m, DOWN, buff=0.12)
        self.play(FadeIn(m), FadeIn(ml))
        self.cue("only")
        key = VGroup(Circle(radius=0.3, stroke_color=ACCENT, stroke_width=6),
                     Line(RIGHT * 0.3, RIGHT * 1.1, color=ACCENT, stroke_width=6),
                     Line(RIGHT * 0.85, RIGHT * 0.85 + DOWN * 0.25, color=ACCENT, stroke_width=6),
                     Line(RIGHT * 1.05, RIGHT * 1.05 + DOWN * 0.25, color=ACCENT, stroke_width=6))
        key.move_to(RIGHT * 0.8 + DOWN * 1.0)
        kl = label("secret: the key", 28, ACCENT).next_to(key, RIGHT, buff=0.2)
        self.play(FadeIn(key, scale=1.4), FadeIn(kl))
        self.finish()


class Secret(TimedScene):
    def construct(self):
        folder = RoundedRectangle(corner_radius=0.1, width=4.0, height=2.8, stroke_color=INK, stroke_width=3,
                                  fill_color="#3A2E1F", fill_opacity=1).move_to(LEFT * 2.8 + UP * 0.6)
        st = stamp("SECRET", RED_C, 64, 0.15).move_to(folder)
        self.play(FadeIn(folder), FadeIn(st, scale=1.4))
        self.cue("1970s")
        d = pill("the 1970s", ACCENT, 30).move_to(RIGHT * 3.0 + UP * 1.6)
        self.play(FadeIn(d), st.animate.set_opacity(0.25))
        self.cue("Rejewski")
        man = person(ACCENT, 1.2).move_to(RIGHT * 2.0 + DOWN * 0.3)
        nm = VGroup(label("Marian Rejewski", 28, INK), label("1905 – 1980", 24, MUTED)).arrange(DOWN, buff=0.08).next_to(man, RIGHT, buff=0.3)
        self.play(FadeIn(man), FadeIn(nm))
        self.cue("honours")
        three = VGroup(*[person(c, 0.8) for c in (ACCENT, BLUE_C, GREEN_C)]).arrange(RIGHT, buff=0.25).move_to(LEFT * 2.8 + DOWN * 1.6)
        rem = label("honoured at Bletchley Park", 26, GREEN_C).next_to(three, RIGHT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in three], lag_ratio=0.15), FadeIn(rem))
        self.finish()


class Callback(TimedScene):
    def construct(self):
        date = year_title("DECEMBER 1932", 80)
        self.play(FadeIn(date))
        self.cue("desk")
        desk = Line(LEFT * 5 + DOWN * 1.6, RIGHT * 5 + DOWN * 1.6, color=MUTED, stroke_width=4)
        pp = paper(["PDNPDN", "LOKRGM"], 2.8, 30).move_to(LEFT * 2.6 + DOWN * 0.4)
        pc = pencil(1.6, 0.4).next_to(pp, RIGHT, buff=0.1)
        self.play(Create(desk), FadeIn(pp), FadeIn(pc))
        self.cue("machine")
        m = enigma(3.0, 2.1).move_to(RIGHT * 2.4 + DOWN * 0.3)
        self.play(FadeIn(m))
        self.cue("mathematics")
        g = title("MATHEMATICS", 72, ACCENT).move_to(UP * 1.6)
        st = stamp("BROKEN", GREEN_C, 50, -0.12).move_to(m).set_z_index(5)
        self.play(FadeIn(g, scale=1.3), FadeIn(st, scale=1.4), m.case.animate.set_stroke(GREEN_C))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        head = label("Next time", 34, MUTED).to_edge(UP, buff=0.45)
        self.play(FadeIn(head))
        self.cue("country")
        peaks = VGroup(*[Polygon(LEFT * w, RIGHT * w, UP * h, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1)
                         .shift(RIGHT * x) for x, w, h in [(-2.2, 1.6, 2.2), (0, 2.0, 3.0), (2.4, 1.5, 2.0)]])
        peaks.move_to(DOWN * 0.4)
        snow = VGroup(*[Polygon(p.get_top(), p.get_top() + DOWN * 0.5 + LEFT * 0.36, p.get_top() + DOWN * 0.5 + RIGHT * 0.36,
                                stroke_width=0, fill_color=INK, fill_opacity=1) for p in peaks])
        self.play(FadeIn(peaks, shift=UP * 0.3), FadeIn(snow))
        self.cue("rule")
        q = label("never ruled by a European empire?", 32, ACCENT).next_to(peaks, DOWN, buff=0.3)
        self.play(FadeIn(q))
        self.cue("Nepal")
        n = title("NEPAL", 80, INK).next_to(head, DOWN, buff=0.2)
        self.play(FadeIn(n, scale=1.2))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: the crossed-out 'genius' vs. the forgotten one. Max 3 big words."""
    def construct(self):
        self.camera.background_color = BG
        # right side: glowing amber codebreaker in front, grey crossed-out figure behind
        hero_c = RIGHT * 4.3 + DOWN * 0.5
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=0.07)
                        for r in np.linspace(1.2, 4.6, 10)]).move_to(hero_c + UP * 0.4)
        self.add(glow)
        ghost = person(MUTED, 3.6).set_opacity(0.85).move_to(RIGHT * 1.7 + UP * 0.6)
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_C, 22).scale(1.35).move_to(ghost)
        self.add(ghost, x)
        hero = person(ACCENT, 4.6).move_to(hero_c)
        self.add(hero)
        rs = VGroup(*[rotor(c, 2.0, INK, 0.62) for c in "PL"]).arrange(RIGHT, buff=0.1).rotate(-0.25)
        rs.move_to(hero_c + RIGHT * 1.55 + DOWN * 1.25)
        crack = polyline([[0, 0.9, 0], [0.35, 0.2, 0], [0.05, -0.2, 0], [0.4, -0.95, 0]], RED_C, 10).move_to(rs)
        self.add(rs, crack)
        q = Text("?", font=TITLE_FONT, font_size=170, color=ACCENT, weight=TITLE_WEIGHT).move_to(hero_c + UP * 2.6 + LEFT * 1.0).rotate(0.15)
        self.add(q)
        # left side: 3 huge words + pill
        yr = Text("POLAND · 1932", font=TITLE_FONT, font_size=50, color=BG, weight=TITLE_WEIGHT)
        p = RoundedRectangle(corner_radius=0.15, width=yr.width + 0.6, height=yr.height + 0.35,
                             stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yr.move_to(p))
        words = VGroup(Text("IT WASN'T", font=TITLE_FONT, font_size=150, color=INK, weight=TITLE_WEIGHT),
                       Text("HIM!", font=TITLE_FONT, font_size=250, color=RED_C, weight=TITLE_WEIGHT))
        words.arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.5)
        if left.width > 6.0:
            left.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.5)
        self.add(left)
