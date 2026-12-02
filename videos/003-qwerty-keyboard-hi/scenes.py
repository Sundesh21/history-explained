from pipeline.style import *  # noqa: F401,F403


# ---------- local building blocks ----------
QWERTY_ROWS = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
ROWS_1873 = ["QWE.TYIUOP", "ZSDFGHJKLM", "AX&CVBN?;R"]


def keycap(ch, s=0.8, color=INK, fill=PANEL, stroke=None):
    box = RoundedRectangle(corner_radius=s * 0.16, width=s, height=s, stroke_color=stroke or MUTED,
                           stroke_width=3, fill_color=fill, fill_opacity=1)
    t = Text(ch, font=MONO_FONT, font_size=int(44 * s / 0.8), color=color, weight=BOLD).move_to(box)
    g = VGroup(box, t)
    g.box, g.txt, g.ch = box, t, ch
    return g


def key_row(chars, s=0.8, buff=0.12, **kw):
    return VGroup(*[keycap(c, s, **kw) for c in chars]).arrange(RIGHT, buff=buff)


def keyboard(rows, s=0.8, buff=0.12, stagger=None, **kw):
    """Rows of keycaps; each row shifted right by stagger*s (like a real keyboard)."""
    stagger = stagger if stagger is not None else [0, 0.3, 0.75]
    rs = VGroup(*[key_row(r, s, buff, **kw) for r in rows]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    for i, r in enumerate(rs):
        r.shift(RIGHT * stagger[i % len(stagger)] * s)
    rs.move_to(ORIGIN)
    return rs


def find_key(kb, ch):
    for row in kb:
        for k in row:
            if k.ch == ch:
                return k
    return None


def typewriter(w=4.2, color=INK):
    body = Polygon(LEFT * w / 2 + DOWN * 0.9, RIGHT * w / 2 + DOWN * 0.9, RIGHT * w * 0.36 + UP * 0.5,
                   LEFT * w * 0.36 + UP * 0.5, stroke_color=color, stroke_width=4, fill_color=PANEL, fill_opacity=1)
    platen = RoundedRectangle(corner_radius=0.18, width=w * 0.9, height=0.36, stroke_color=color, stroke_width=4,
                              fill_color="#22304D", fill_opacity=1).move_to(UP * 0.72)
    knobs = VGroup(Circle(radius=0.16, color=color, fill_color=MUTED, fill_opacity=1).next_to(platen, LEFT, buff=0.02),
                   Circle(radius=0.16, color=color, fill_color=MUTED, fill_opacity=1).next_to(platen, RIGHT, buff=0.02))
    paper = Rectangle(width=w * 0.5, height=1.1, stroke_width=0, fill_color=INK, fill_opacity=1)
    paper.next_to(platen, UP, buff=-0.15)
    keys = VGroup()
    for r, (n, y) in enumerate([(10, -0.05), (10, -0.38), (9, -0.69)]):
        for i in range(n):
            keys.add(Circle(radius=0.1, stroke_color=color, stroke_width=2, fill_color=BG, fill_opacity=1)
                     .move_to(RIGHT * (i - (n - 1) / 2) * w * 0.07 + UP * y))
    g = VGroup(paper, body, platen, knobs, keys)
    g.paper, g.keys, g.platen = paper, keys, platen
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


def year_title(text, size=88, color=INK):
    return title(text, size, color).to_edge(UP, buff=0.35)


def morse(code, unit=0.22, color=ACCENT, gap=0.14):
    """code: string of '.', '-', ' ' (space = extra gap)."""
    g = VGroup()
    x = 0.0
    for c in code:
        if c == " ":
            x += unit * 1.6
            continue
        w = unit if c == "." else unit * 3
        m = RoundedRectangle(corner_radius=unit / 2 - 0.01, width=w, height=unit, stroke_width=0,
                             fill_color=color, fill_opacity=1)
        m.move_to(RIGHT * (x + w / 2))
        g.add(m)
        x += w + gap
    return g.move_to(ORIGIN)


def telegraph_key(color=INK):
    base = RoundedRectangle(corner_radius=0.08, width=2.6, height=0.3, stroke_color=color, stroke_width=3,
                            fill_color=PANEL, fill_opacity=1)
    lever = Line(LEFT * 1.0, RIGHT * 1.0, color=color, stroke_width=8).shift(UP * 0.45)
    pivot = Triangle(color=color, fill_color=MUTED, fill_opacity=1).scale(0.18).move_to(LEFT * 0.7 + UP * 0.25)
    knob = Ellipse(width=0.6, height=0.26, color=color, fill_color=ACCENT, fill_opacity=1).move_to(RIGHT * 1.0 + UP * 0.58)
    g = VGroup(base, pivot, lever, knob)
    g.lever, g.knob = lever, knob
    return g


def person(color=INK, h=1.4):
    head = Circle(radius=h * 0.16, stroke_width=0, fill_color=color, fill_opacity=1)
    body = RoundedRectangle(corner_radius=h * 0.15, width=h * 0.5, height=h * 0.55, stroke_width=0,
                            fill_color=color, fill_opacity=1)
    head.next_to(body, UP, buff=0.06)
    return VGroup(head, body)


def phone(h=4.2, color=INK):
    body = RoundedRectangle(corner_radius=0.3, width=h * 0.5, height=h, stroke_color=color, stroke_width=5,
                            fill_color=BG, fill_opacity=1)
    return body


def coin_stack(n, color=ACCENT):
    return VGroup(*[Ellipse(width=0.9, height=0.3, stroke_color=BG, stroke_width=2, fill_color=color,
                            fill_opacity=1).shift(UP * 0.12 * i) for i in range(n)])


def doc_card(lines, w=4.6, h=3.2):
    paper = Rectangle(width=w, height=h, stroke_color=INK, stroke_width=3, fill_color="#EDE6D6", fill_opacity=1)
    txt = VGroup(*[label(s, sz, c, wt) for s, sz, c, wt in lines]).arrange(DOWN, buff=0.15)
    txt.move_to(paper).align_to(paper, UP).shift(DOWN * 0.3)
    return VGroup(paper, txt)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        date = year_title("1 मार्च 1873", 88)
        self.play(AddTextLetterByLetter(date), run_time=0.9)
        self.cue("बंदूकें")
        fac = VGroup(Rectangle(width=3.4, height=1.6, stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1),
                     Polygon(LEFT * 1.7 + UP * 0.8, LEFT * 0.6 + UP * 1.5, LEFT * 0.6 + UP * 0.8, color=INK,
                             fill_color=PANEL, fill_opacity=1, stroke_width=4),
                     Polygon(LEFT * 0.6 + UP * 0.8, RIGHT * 0.5 + UP * 1.5, RIGHT * 0.5 + UP * 0.8, color=INK,
                             fill_color=PANEL, fill_opacity=1, stroke_width=4),
                     Rectangle(width=0.35, height=1.3, stroke_color=INK, stroke_width=4, fill_color=PANEL,
                               fill_opacity=1).move_to(RIGHT * 1.2 + UP * 1.4))
        fac.move_to(LEFT * 3.6 + DOWN * 0.3)
        rem = VGroup(title("रेमिंगटन", 60, ACCENT), label("बंदूकें बनाने वाली कंपनी", 26, MUTED)).arrange(DOWN, buff=0.08)
        rem.next_to(fac, DOWN, buff=0.25)
        self.play(FadeIn(fac, shift=UP * 0.2), FadeIn(rem))
        self.cue("अजीब मशीन")
        tw = typewriter(3.6).move_to(RIGHT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(tw, shift=LEFT * 0.4))
        self.cue("क़रार")
        deal = pill("क़रार: 1,000 मशीनें", ACCENT, 28).next_to(tw, DOWN, buff=0.35)
        self.play(FadeIn(deal, shift=UP * 0.2))
        self.cue("कीबोर्ड")
        self.play(FadeOut(fac), FadeOut(rem), FadeOut(deal), tw.animate.scale(1.5).move_to(UP * 0.0))
        ring = Circle(radius=0.75, color=ACCENT, stroke_width=6).move_to(tw.keys[3])
        self.cue("छोटा-सा बदलाव")
        q = title("?", 110, ACCENT).next_to(ring, UR, buff=0.0)
        self.play(Create(ring), FadeIn(q, scale=0.5))
        self.play(Indicate(ring, color=ACCENT, scale_factor=1.2))
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        kb = keyboard(QWERTY_ROWS, 0.9, 0.14).shift(DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(k, shift=UP * 0.1) for row in kb for k in row], lag_ratio=0.02), run_time=1.0)
        self.cue("उँगलियों")
        hint = label("आपके कीबोर्ड पर", 30, MUTED).next_to(kb, UP, buff=0.5)
        self.play(FadeIn(hint))
        for word, ch in [("क्यू", "Q"), ("डब्ल्यू", "W"), ("ई", "E"), ("आर", "R"), ("टी", "T"), ("वाई", "Y")]:
            self.cue(word, lead=0.05)
            k = find_key(kb, ch)
            self.play(k.box.animate.set_fill(ACCENT, 1), k.txt.animate.set_color(BG), run_time=0.25)
        self.cue("कहाँ से")
        q = title("ये क्रम क्यों?", 72, ACCENT).next_to(kb, UP, buff=0.4)
        self.play(ReplacementTransform(hint, q))
        self.cue("पीछे")
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.4)
        year = ValueTracker(1873)
        counter = always_redraw(lambda: title(str(int(round(year.get_value()))), 170, INK))
        self.add(counter)
        self.play(year.animate.set_value(1867), run_time=1.4, rate_func=smooth)
        self.finish()


class Milwaukee(TimedScene):
    def construct(self):
        head = VGroup(title("1867", 72, ACCENT), label("मिलवॉकी, अमेरिका", 32, INK)).arrange(RIGHT, buff=0.4)
        head.to_edge(UP, buff=0.35)
        self.play(FadeIn(head, shift=DOWN * 0.2))
        # tiny map: Great Lakes-ish shape + pin
        lake = Ellipse(width=1.3, height=3.0, stroke_width=0, fill_color=BLUE_C, fill_opacity=0.5).move_to(LEFT * 3.2 + DOWN * 0.4)
        land = RoundedRectangle(corner_radius=0.3, width=4.0, height=3.6, stroke_color=MUTED, stroke_width=3,
                                fill_color=PANEL, fill_opacity=1).move_to(LEFT * 3.5 + DOWN * 0.4)
        pin = VGroup(Circle(radius=0.2, stroke_width=0, fill_color=RED_C, fill_opacity=1),
                     Triangle(stroke_width=0, fill_color=RED_C, fill_opacity=1).scale(0.18).rotate(PI).shift(DOWN * 0.25))
        pin.move_to(lake.get_left() + LEFT * 0.35 + UP * 0.2)
        city = label("मिलवॉकी", 26, INK).next_to(pin, LEFT, buff=0.15)
        self.play(FadeIn(land), FadeIn(lake), FadeIn(pin, shift=DOWN * 0.3), FadeIn(city))
        self.cue("क्रिस्टोफ़र")
        who = VGroup(person(INK, 1.4), person(MUTED, 1.1), person(MUTED, 1.1)).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        who.move_to(RIGHT * 3.0 + UP * 0.6)
        name = VGroup(title("क्रिस्टोफ़र लैथम शोल्स", 50, ACCENT), label("प्रिंटर और अख़बार वाले", 26, MUTED)).arrange(DOWN, buff=0.06)
        name.next_to(who, DOWN, buff=0.3)
        self.play(FadeIn(who[0], shift=UP * 0.2), FadeIn(name))
        self.cue("साथी")
        self.play(FadeIn(who[1:], shift=UP * 0.2))
        self.cue("मशीन")
        self.play(FadeOut(VGroup(land, lake, pin, city)))
        tw = typewriter(3.2).move_to(LEFT * 3.4 + DOWN * 0.4)
        self.play(FadeIn(tw, scale=0.8))
        self.cue("पेटेंट")
        pat = card([("पेटेंट · 1868", 34, ACCENT, BOLD), ("23 जून 1868", 26, INK, NORMAL)], w=4.0)
        pat.move_to(LEFT * 3.4 + UP * 1.7)
        self.play(FadeIn(pat, shift=DOWN * 0.2))
        self.cue("टाइप-राइटर")
        nm = pill("“टाइप-राइटर”", ACCENT, 34).next_to(tw, DOWN, buff=0.3)
        self.play(FadeIn(nm, scale=1.3))
        self.finish()


class Densmore(TimedScene):
    def construct(self):
        team = VGroup(*[VGroup(person(c, 1.3), label(n, 26, c)).arrange(DOWN, buff=0.15)
                        for n, c in [("शोल्स", ACCENT), ("ग्लिडेन", INK), ("सूल", INK)]]).arrange(RIGHT, buff=0.9)
        team.move_to(UP * 0.6)
        self.play(FadeIn(team[0]))
        self.cue("ग्लिडेन")
        self.play(FadeIn(team[1], shift=UP * 0.2))
        self.cue("सूल")
        self.play(FadeIn(team[2], shift=UP * 0.2))
        self.cue("डेन्समोर")
        self.play(team.animate.scale(0.7).move_to(LEFT * 3.6 + UP * 1.4))
        dn = VGroup(person(GREEN_C, 1.5), title("जेम्स डेन्समोर", 50, GREEN_C)).arrange(DOWN, buff=0.15)
        dn.move_to(RIGHT * 3.2 + UP * 0.6)
        self.play(FadeIn(dn, shift=LEFT * 0.3))
        self.cue("छह सौ")
        pie = VGroup(Circle(radius=0.9, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1),
                     Sector(radius=0.9, angle=PI / 2, start_angle=0, fill_color=GREEN_C, fill_opacity=1, stroke_width=0))
        pie.move_to(LEFT * 3.6 + DOWN * 1.2)
        price = VGroup(title("$600", 60, GREEN_C), label("= एक चौथाई हिस्सा", 28, INK)).arrange(DOWN, buff=0.06)
        price.next_to(pie, RIGHT, buff=0.5)
        self.play(FadeIn(pie), FadeIn(price))
        self.cue("पहली बार")
        self.play(FadeOut(VGroup(pie, price)))
        q = card([("डेन्समोर की राय:", 30, MUTED, NORMAL), ("विचार सही है…", 36, GREEN_C, BOLD),
                  ("पर मशीन किसी काम की नहीं", 36, RED_C, BOLD)], w=6.0)
        q.move_to(LEFT * 2.2 + DOWN * 1.0)
        self.play(FadeIn(q[0]), FadeIn(q[1][0]))
        self.cue("मूल विचार")
        self.play(FadeIn(q[1][1]))
        self.cue("किसी काम")
        self.play(FadeIn(q[1][2]))
        self.cue("बार-बार")
        self.play(FadeOut(q), dn.animate.scale(0.7).move_to(RIGHT * 3.6 + UP * 1.5))
        tws = VGroup(*[typewriter(1.6) for _ in range(4)]).arrange(RIGHT, buff=0.35).move_to(DOWN * 1.3)
        nums = VGroup(*[label(f"मॉडल {i + 1}", 24, MUTED).next_to(t, DOWN, buff=0.15) for i, t in enumerate(tws)])
        self.play(LaggedStart(*[FadeIn(VGroup(t, n), shift=UP * 0.2) for t, n in zip(tws, nums)], lag_ratio=0.3), run_time=1.6)
        self.cue("पैसा लगाते")
        coins = coin_stack(6).next_to(dn, LEFT, buff=0.6)
        self.play(FadeIn(coins, shift=DOWN * 0.3))
        self.finish()


class Piano(TimedScene):
    def construct(self):
        # piano-like: white keys with letters
        letters = "ABCDEFGHIJKLM"
        whites = VGroup(*[VGroup(Rectangle(width=0.78, height=2.6, stroke_color=BG, stroke_width=3, fill_color=INK,
                                           fill_opacity=1),
                                 Text(c, font=MONO_FONT, font_size=34, color=BG, weight=BOLD))
                          for c in letters]).arrange(RIGHT, buff=0)
        for w in whites:
            w[1].move_to(w[0].get_bottom() + UP * 0.4)
        whites.move_to(DOWN * 0.6)
        blacks = VGroup(*[Rectangle(width=0.45, height=1.5, stroke_width=0, fill_color="#05080F", fill_opacity=1)
                          .move_to(whites[i][0].get_right() + UP * 0.55)
                          for i in range(len(letters) - 1) if i % 7 not in (2, 6)])
        head = title("पहला कीबोर्ड: पियानो जैसा", 64, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(head), LaggedStart(*[FadeIn(w, shift=UP * 0.2) for w in whites], lag_ratio=0.05), run_time=1.2)
        self.add(blacks)
        for w, ch in zip(["ए", "बी", "सी", "डी"], range(4)):
            self.cue(w, lead=0.05)
            self.play(whites[ch][0].animate.set_fill(ACCENT), run_time=0.25)
        abc = pill("सीधा A-B-C क्रम", GREEN_C, 30).next_to(whites, DOWN, buff=0.3)
        self.play(FadeIn(abc))
        self.cue("बिगड़ा")
        self.play(FadeOut(abc), *[w.animate.shift(UP * np.random.RandomState(i).uniform(-0.6, 0.6)
                                                  + RIGHT * np.random.RandomState(i + 9).uniform(-0.3, 0.3))
                                  .rotate(np.random.RandomState(i + 3).uniform(-0.3, 0.3))
                                  for i, w in enumerate(whites)], FadeOut(blacks), run_time=1.0)
        q = title("?", 140, ACCENT).move_to(RIGHT * 5.0 + UP * 1.2)
        self.play(FadeIn(q, scale=0.5))
        self.finish()


class Myth(TimedScene):
    def construct(self):
        head = pill("मशहूर कहानी", MUTED, 34).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        center = UP * 1.0
        self.cue("छड़ें")
        bars = VGroup(*[Line(center + DOWN * 2.6 + RIGHT * x, center, color=INK, stroke_width=6)
                        for x in np.linspace(-3, 3, 9)])
        self.play(LaggedStart(*[Create(b) for b in bars], lag_ratio=0.05))
        self.cue("फँस")
        x = Cross(stroke_color=RED_C, stroke_width=10).scale(0.35).move_to(center)
        self.play(bars[4].animate.set_color(RED_C), bars[5].animate.set_color(RED_C), FadeIn(x, scale=1.6))
        self.play(Wiggle(VGroup(bars[4], bars[5], x)))
        self.cue("बिखेरे")
        self.play(FadeOut(VGroup(bars, x)))
        kb = keyboard(QWERTY_ROWS, 0.62, 0.1).move_to(DOWN * 0.3)
        self.play(LaggedStart(*[FadeIn(k, shift=RIGHT * np.random.RandomState(i).uniform(-1, 1))
                                for i, k in enumerate([k for r in kb for k in r])], lag_ratio=0.02), run_time=1.0)
        self.cue("धीरे")
        snail = label("धीरे टाइप करो?", 40, ACCENT, BOLD).next_to(kb, DOWN, buff=0.35)
        self.play(FadeIn(snail, shift=UP * 0.2))
        self.cue("दिक़्क़त")
        st = stamp("दिक़्क़त", RED_C, 96).move_to(RIGHT * 3.6 + UP * 0.6)
        self.play(FadeIn(st, scale=2), run_time=0.35)
        self.finish()


class Typebars(TimedScene):
    def construct(self):
        head = title("टाइपराइटर अंदर से", 64, INK).to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        center = UP * 1.3
        self.cue("बटन")
        keys = VGroup(*[Circle(radius=0.2, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1)
                        .move_to(DOWN * 2.1 + RIGHT * x) for x in np.linspace(-4.5, 4.5, 11)])
        self.play(LaggedStart(*[FadeIn(k) for k in keys], lag_ratio=0.05))
        self.cue("टाइपबार")
        angles = np.linspace(PI + 0.25, TAU - 0.25, 11)
        rest = [center + 3.0 * np.array([np.cos(a), np.sin(a) * 0.55, 0]) for a in angles]
        bars = VGroup(*[Line(p, p + (center - p) * 0.35, color=MUTED, stroke_width=6) for p in rest])
        links = VGroup(*[DashedLine(k.get_top(), b.get_start(), color=MUTED, stroke_width=2) for k, b in zip(keys, bars)])
        tl = label("टाइपबार", 30, ACCENT).next_to(bars, LEFT, buff=0.2).shift(UP * 0.3)
        self.play(Create(bars), Create(links), FadeIn(tl))
        self.cue("घेरे")
        arc = Arc(radius=1, start_angle=PI + 0.25, angle=PI - 0.5, color=ACCENT, stroke_width=3)
        arc.stretch(3.0, 0).stretch(1.65, 1).move_to(VGroup(*[Dot(p) for p in rest]).get_center() + DOWN * 0.1)
        self.play(Create(arc))
        self.cue("एक ही जगह")
        hit = Dot(center, radius=0.12, color=ACCENT)
        paper = Rectangle(width=2.6, height=0.25, stroke_width=0, fill_color=INK, fill_opacity=1).next_to(hit, UP, buff=0.02)
        self.play(FadeIn(paper), FadeIn(hit))
        b = bars[2]
        self.play(b.animate.put_start_and_end_on(b.get_start(), center),
                  keys[2].animate.set_fill(ACCENT), run_time=0.5)
        self.play(b.animate.put_start_and_end_on(rest[2], rest[2] + (center - rest[2]) * 0.35),
                  keys[2].animate.set_fill(PANEL), run_time=0.4)
        self.cue("पास वाली")
        b5, b6 = bars[5], bars[6]
        self.play(b5.animate.put_start_and_end_on(rest[5], rest[5] + (center - rest[5]) * 0.8).set_color(RED_C),
                  b6.animate.put_start_and_end_on(rest[6], rest[6] + (center - rest[6]) * 0.8).set_color(RED_C),
                  keys[5].animate.set_fill(RED_C), keys[6].animate.set_fill(RED_C), run_time=0.6)
        self.cue("टकरा")
        boom = Flash(center + DOWN * 0.35, color=RED_C, flash_radius=0.6, num_lines=12)
        jam = label("फँस गईं!", 36, RED_C, BOLD).move_to(RIGHT * 4.6 + UP * 1.9)
        self.play(boom, FadeIn(jam))
        self.cue("यहीं")
        self.play(Wiggle(VGroup(b5, b6)))
        self.finish()


class ER(TimedScene):
    def construct(self):
        kb = keyboard(QWERTY_ROWS, 0.9, 0.14).shift(DOWN * 0.4)
        self.play(FadeIn(kb))
        self.cue("ई")
        e, r = find_key(kb, "E"), find_key(kb, "R")
        self.play(e.box.animate.set_fill(ACCENT), e.txt.animate.set_color(BG))
        self.cue("आर")
        self.play(r.box.animate.set_fill(ACCENT), r.txt.animate.set_color(BG))
        self.cue("आम")
        words = VGroup(*[Text(w, font=MONO_FONT, font_size=40, color=INK) for w in ["HERE", "THERE", "WATER", "EVERY"]])
        words.arrange(RIGHT, buff=0.6).to_edge(UP, buff=0.5)
        self.play(LaggedStart(*[FadeIn(w, shift=DOWN * 0.2) for w in words], lag_ratio=0.15))
        hl = VGroup()
        for w in words:
            s = w.text
            i = s.find("ER")
            hl.add(SurroundingRectangle(w[i:i + 2], color=ACCENT, buff=0.05, stroke_width=4))
        self.play(Create(hl))
        self.cue("पास-पास")
        br = Brace(VGroup(e, r), UP, color=ACCENT)
        bt = label("बिल्कुल पास-पास", 30, ACCENT).next_to(br, UP, buff=0.1)
        self.play(GrowFromCenter(br), FadeIn(bt))
        self.cue("दूर")
        self.play(e.animate.shift(LEFT * 0.9 + UP * 1.3), r.animate.shift(RIGHT * 0.9 + UP * 1.3), FadeOut(br), FadeOut(bt),
                  run_time=0.8)
        self.cue("यहाँ न")
        self.play(e.animate.shift(RIGHT * 0.9 + DOWN * 1.3), r.animate.shift(LEFT * 0.9 + DOWN * 1.3), run_time=0.6)
        st = stamp("मिथक", RED_C, 110).move_to(DOWN * 0.4)
        self.play(FadeIn(st, scale=1.8), run_time=0.35)
        self.finish()


class Telegraph(TimedScene):
    def construct(self):
        who = VGroup(title("कोइची और मोटोको यासुओका", 52, ACCENT), label("क्योटो यूनिवर्सिटी, जापान", 28, MUTED))
        who.arrange(DOWN, buff=0.08).to_edge(UP, buff=0.4)
        self.play(FadeIn(who, shift=DOWN * 0.2))
        self.cue("टेलीग्राफ़")
        k = telegraph_key().move_to(LEFT * 3.8 + DOWN * 0.6)
        op = person(INK, 1.5).move_to(LEFT * 3.8 + UP * 0.8)
        tl = label("टेलीग्राफ़ ऑपरेटर", 30, INK).next_to(k, DOWN, buff=0.3)
        self.play(FadeIn(k), FadeIn(op), FadeIn(tl))
        self.cue("सुनते-सुनते")
        stream = VGroup(*[morse(c, 0.18) for c in ["...", "-", ".-", ".-.", "-"]]).arrange(RIGHT, buff=0.4)
        stream.move_to(RIGHT * 1.6 + UP * 0.4)
        tw = typewriter(2.4).move_to(RIGHT * 3.6 + DOWN * 1.2)
        self.play(FadeIn(tw))
        self.play(LaggedStart(*[FadeIn(s, shift=LEFT * 0.4) for s in stream], lag_ratio=0.2),
                  k.lever.animate.rotate(-0.08, about_point=k.lever.get_left()), run_time=1.5)
        self.play(stream.animate.shift(RIGHT * 1.0).set_opacity(0.3), run_time=0.8)
        self.cue("धीमा")
        nope = VGroup(label("धीमा कीबोर्ड", 34, RED_C, BOLD), label("= संदेश छूट जाए", 30, INK)).arrange(DOWN, buff=0.08)
        nope.move_to(RIGHT * 1.0 + DOWN * 1.5)
        x = Cross(stroke_color=RED_C, stroke_width=8).scale(0.4).next_to(nope, LEFT, buff=0.25)
        self.play(FadeIn(nope), FadeIn(x, scale=1.5))
        self.finish()


class MorseCode(TimedScene):
    def construct(self):
        head = title("मोर्स कोड", 70, ACCENT).to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        self.cue("बिंदुओं")
        dot = VGroup(morse(".", 0.4), label("बिंदु = छोटी आवाज़", 30, INK)).arrange(RIGHT, buff=0.4)
        dash = VGroup(morse("-", 0.4), label("डैश = लंबी आवाज़", 30, INK)).arrange(RIGHT, buff=0.4)
        both = VGroup(dot, dash).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(LEFT * 2.6 + UP * 0.8)
        self.play(FadeIn(dot))
        self.cue("डैश")
        self.play(FadeIn(dash))
        self.cue("कान")
        ear = label("कान से सुनो → अक्षर लिखो", 30, MUTED).next_to(both, DOWN, buff=0.4).align_to(both, LEFT)
        ex = VGroup(morse(".-", 0.3), label("= A", 34, INK, BOLD)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.6 + UP * 0.8)
        self.play(FadeIn(ear), FadeIn(ex))
        self.cue("विस्कॉन्सिन")
        self.play(FadeOut(VGroup(both, ear, ex)))
        c = card([("विस्कॉन्सिन यूनिवर्सिटी के मुताबिक़", 26, MUTED, NORMAL),
                   ("एक शुरुआती मशीन बिकी:", 32, INK, BOLD),
                   ("शिकागो का टेलीग्राफ़ कॉलेज", 32, ACCENT, BOLD)], w=6.2).move_to(LEFT * 2.2 + DOWN * 0.3)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.cue("शिकागो")
        tw = typewriter(2.2).move_to(RIGHT * 4.0 + DOWN * 0.3)
        self.play(FadeIn(tw, shift=LEFT * 0.3))
        self.cue("टेस्टर")
        ops = VGroup(*[person(INK, 0.8) for _ in range(4)]).arrange(RIGHT, buff=0.25).next_to(c, DOWN, buff=0.3)
        tt = label("पहले टेस्टर", 28, GREEN_C).next_to(ops, RIGHT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in ops], lag_ratio=0.15), FadeIn(tt))
        self.finish()


class ZandSE(TimedScene):
    def construct(self):
        head = label("अमेरिकी मोर्स कोड", 34, MUTED).to_edge(UP, buff=0.45)
        self.play(FadeIn(head))
        self.cue("ज़ेड")
        z = morse("... .", 0.3).move_to(LEFT * 1.0 + UP * 1.4)
        zl = title("Z", 80, ACCENT).next_to(z, LEFT, buff=0.8)
        self.play(FadeIn(zl), LaggedStart(*[FadeIn(m) for m in z], lag_ratio=0.2))
        self.cue("एस")
        se = morse("... .", 0.3).move_to(LEFT * 1.0 + UP * 0.0)
        sel = title("S E", 80, BLUE_C).next_to(se, LEFT, buff=0.8).align_to(zl, RIGHT)
        self.play(FadeIn(sel), LaggedStart(*[FadeIn(m) for m in se], lag_ratio=0.2))
        self.cue("सुनाई")
        eq = title("≈", 110, INK).move_to(RIGHT * 3.2 + UP * 0.7)
        conf = label("लगभग एक जैसे!", 32, RED_C, BOLD).next_to(eq, DOWN, buff=0.1)
        self.play(FadeIn(eq), FadeIn(conf))
        self.cue("शायद")
        self.play(FadeOut(VGroup(z, se, zl, sel, eq, conf)))
        rows = keyboard(ROWS_1873[:2], 0.85, 0.12).move_to(DOWN * 0.7)
        self.play(FadeIn(rows))
        hl = [find_key(rows, c) for c in "ZSE"]
        self.cue("पास")
        self.play(*[k.box.animate.set_fill(ACCENT) for k in hl], *[k.txt.animate.set_color(BG) for k in hl])
        note = label("Z, S और E पास-पास (1873 का कीबोर्ड)", 28, ACCENT).next_to(rows, DOWN, buff=0.35)
        self.play(FadeIn(note))
        self.finish()


class TrialError(TimedScene):
    def construct(self):
        kb = keyboard(["ABCDEFGHI", "JKLMNOPQR"], 0.75, 0.1).move_to(UP * 0.4)
        self.play(FadeIn(kb))
        self.cue("इधर-उधर")
        flat = [k for r in kb for k in r]
        rs = np.random.RandomState(5)
        for _ in range(3):
            i, j = rs.choice(len(flat), 2, replace=False)
            a, b = flat[i], flat[j]
            pa, pb = a.get_center(), b.get_center()
            self.play(a.animate.move_to(pb), b.animate.move_to(pa), run_time=0.5)
        self.cue("दामाद")
        self.play(kb.animate.scale(0.7).move_to(LEFT * 3.4 + UP * 1.3))
        freq = VGroup()
        for i, (ch, h) in enumerate([("E", 2.0), ("T", 1.5), ("A", 1.3), ("O", 1.2), ("I", 1.1), ("N", 1.05)]):
            bar = Rectangle(width=0.55, height=h, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
            t = Text(ch, font=MONO_FONT, font_size=30, color=INK, weight=BOLD).next_to(bar, DOWN, buff=0.1)
            freq.add(VGroup(bar, t))
        freq.arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to(RIGHT * 3.2 + DOWN * 0.3)
        fl = label("कौन-से अक्षर सबसे ज़्यादा?", 28, INK).next_to(freq, UP, buff=0.3)
        self.play(LaggedStart(*[GrowFromEdge(f[0], DOWN) for f in freq], lag_ratio=0.1),
                  FadeIn(VGroup(*[f[1] for f in freq])), FadeIn(fl), run_time=1.2)
        self.cue("चार")
        four = keyboard(["234567", "QWE.TY", "ZSDFGH", "AX&CVB"], 0.5, 0.08, stagger=[0, 0.2, 0.4, 0.6])
        four.move_to(LEFT * 3.4 + DOWN * 1.0)
        self.play(ReplacementTransform(kb, four))
        ft = label("2 पंक्तियाँ → 4", 28, ACCENT).next_to(four, UP, buff=0.2)
        self.play(FadeIn(ft))
        self.cue("आज़माकर")
        self.play(Indicate(four, color=ACCENT, scale_factor=1.05))
        self.finish()


class Remington(TimedScene):
    def construct(self):
        head = VGroup(title("1873", 72, ACCENT), label("मशीन पहुँची रेमिंगटन", 32, INK)).arrange(RIGHT, buff=0.4)
        head.to_edge(UP, buff=0.35)
        self.play(FadeIn(head, shift=DOWN * 0.2))
        self.cue("बदल")
        kb = keyboard(ROWS_1873, 0.76, 0.11, stagger=[0, 0.3, 0.6]).move_to(DOWN * 0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in kb], lag_ratio=0.3), run_time=1.2)
        for word, idx in [("क्यू", 0), ("डब्ल्यू", 1), ("ई", 2), ("फ़ुल", 3), ("टी", 4), ("वाई", 5)]:
            self.cue(word, lead=0.05)
            k = kb[0][idx]
            col = RED_C if idx == 3 else ACCENT
            self.play(k.box.animate.set_fill(col), k.txt.animate.set_color(BG), run_time=0.25)
        self.cue("सबसे नीचे")
        rk = kb[2][-1]
        self.play(rk.box.animate.set_fill(RED_C), rk.txt.animate.set_color(BG))
        self.play(Indicate(rk, color=RED_C, scale_factor=1.3))
        self.finish()


class RSwap(TimedScene):
    def construct(self):
        kb = keyboard(ROWS_1873, 0.76, 0.11, stagger=[0, 0.3, 0.6]).move_to(DOWN * 0.3)
        dot, rk = kb[0][3], kb[2][-1]
        for k in (dot, rk):
            k.box.set_fill(RED_C)
            k.txt.set_color(BG)
        self.add(kb)
        self.cue("जगह")
        pd, pr = dot.get_center(), rk.get_center()
        self.play(dot.animate.move_to(pr), rk.animate.move_to(pd), run_time=1.2, path_arc=PI / 3)
        self.play(dot.box.animate.set_fill(PANEL), dot.txt.animate.set_color(INK),
                  rk.box.animate.set_fill(ACCENT))
        self.cue("सेल्समैन")
        sm = pill("कहा जाता है…", MUTED, 28).to_edge(UP, buff=0.4)
        self.play(FadeIn(sm))
        self.cue("टाइपराइटर")
        top = kb[0]
        word = "TYPEWRITER"
        out = VGroup()
        for i, ch in enumerate(word):
            k = rk if ch == "R" else next(x for x in top if x.ch == ch)
            letter = Text(ch, font=MONO_FONT, font_size=60, color=ACCENT, weight=BOLD)
            out.add(letter)
        out.arrange(RIGHT, buff=0.08).next_to(sm, DOWN, buff=0.3)
        for i, ch in enumerate(word):
            k = rk if ch == "R" else next(x for x in top if x.ch == ch)
            self.play(Indicate(k, color=ACCENT, scale_factor=1.25), FadeIn(out[i], shift=DOWN * 0.1), run_time=0.22)
        self.cue("आज़माइए")
        ok = label("सारे अक्षर ऊपर की पंक्ति में!", 32, GREEN_C, BOLD).next_to(kb, DOWN, buff=0.3)
        self.play(FadeIn(ok), Circumscribe(top, color=GREEN_C))
        self.finish()


class Market(TimedScene):
    def construct(self):
        head = VGroup(title("1 जुलाई 1874", 68, ACCENT), label("बाज़ार में", 32, INK)).arrange(RIGHT, buff=0.4)
        head.to_edge(UP, buff=0.35)
        tw = typewriter(3.4).move_to(LEFT * 3.4 + DOWN * 0.2)
        self.play(FadeIn(head), FadeIn(tw))
        self.cue("पच्चीस")
        price = VGroup(title("~$125", 90, GREEN_C), label("क़रीब", 26, MUTED)).arrange(DOWN, buff=0.05)
        price.move_to(RIGHT * 3.2 + UP * 0.8)
        self.play(FadeIn(price, scale=1.3))
        self.cue("महँगी")
        exp = label("उस ज़माने में बहुत महँगी", 30, RED_C).next_to(price, DOWN, buff=0.2)
        self.play(FadeIn(exp))
        self.cue("चार सौ")
        self.play(FadeOut(price), FadeOut(exp))
        sold = VGroup(title("400", 110, INK), label("दिसंबर 1874 तक बिकीं", 28, MUTED)).arrange(DOWN, buff=0.05)
        sold.move_to(RIGHT * 3.2 + UP * 0.6)
        self.play(FadeIn(sold, shift=UP * 0.2))
        self.cue("मार्क")
        mt = card([("शुरुआती ख़रीदार", 26, MUTED, NORMAL), ("मार्क ट्वेन", 44, ACCENT, BOLD), ("लेखक", 26, INK, NORMAL)], w=3.8)
        mt.next_to(sold, DOWN, buff=0.3)
        if mt.get_bottom()[1] < SAFE_BOTTOM:
            mt.shift(UP * (SAFE_BOTTOM - mt.get_bottom()[1]))
        self.play(FadeIn(mt, shift=UP * 0.2))
        self.finish()


class Patent1878(TimedScene):
    def construct(self):
        doc = doc_card([("U.S. Patent 207,559", 34, BG, BOLD), ("27 अगस्त 1878", 28, "#4A4030", NORMAL)], 5.6, 4.0)
        doc.move_to(LEFT * 2.6 + DOWN * 0.2)
        self.cue("सत्ताईस")
        self.play(FadeIn(doc, shift=UP * 0.3))
        self.cue("क्यूवर्टी")
        kb = keyboard(QWERTY_ROWS, 0.42, 0.06).move_to(doc[0].get_center() + DOWN * 0.6)
        for r in kb:
            for k in r:
                k.box.set_fill("#D8CFBA").set_stroke("#4A4030")
                k.txt.set_color(BG)
        self.play(LaggedStart(*[FadeIn(k) for r in kb for k in r], lag_ratio=0.02), run_time=0.9)
        first = pill("QWERTY का पहला दस्तावेज़", ACCENT, 28).next_to(doc, UP, buff=0.25)
        self.play(FadeIn(first, shift=DOWN * 0.2))
        self.cue("नंबर")
        tw = typewriter(2.6).move_to(RIGHT * 4.0 + DOWN * 0.1)
        tl = label("रेमिंगटन नंबर 2", 28, INK).next_to(tw, DOWN, buff=0.25)
        self.play(FadeIn(tw), FadeIn(tl))
        self.cue("छोटे")
        ab = VGroup(Text("A a", font=MONO_FONT, font_size=60, color=ACCENT, weight=BOLD),
                    label("छोटे अक्षर भी", 26, GREEN_C)).arrange(DOWN, buff=0.1).next_to(tw, UP, buff=0.4)
        self.play(FadeIn(ab, shift=DOWN * 0.2))
        self.finish()


class Standard(TimedScene):
    def construct(self):
        yr = year_title("1893", 88)
        self.play(FadeIn(yr))
        self.cue("पाँच")
        names = ["Remington", "Caligraph", "Yost", "Densmore", "Smith Premier"]
        boxes = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.12, width=2.1, height=0.8, stroke_color=INK,
                                                 stroke_width=3, fill_color=PANEL, fill_opacity=1),
                                Text(n, font=MONO_FONT, font_size=20, color=INK)) for n in names])
        for b in boxes:
            b[1].move_to(b[0])
        boxes.arrange(RIGHT, buff=0.2).move_to(UP * 1.0)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in boxes], lag_ratio=0.12))
        self.cue("एक हो")
        merged = VGroup(RoundedRectangle(corner_radius=0.15, width=5.8, height=1.0, stroke_color=ACCENT, stroke_width=5,
                                         fill_color=PANEL, fill_opacity=1),
                        Text("Union Typewriter Co.", font=MONO_FONT, font_size=30, color=ACCENT, weight=BOLD))
        merged[1].move_to(merged[0])
        merged.move_to(DOWN * 0.4)
        self.play(*[b.animate.move_to(merged).scale(0.3).set_opacity(0) for b in boxes], FadeIn(merged), run_time=1.0)
        self.cue("स्टैंडर्ड")
        kb = keyboard([QWERTY_ROWS[0]], 0.6, 0.08).next_to(merged, DOWN, buff=0.35)
        st = label("= स्टैंडर्ड", 30, GREEN_C, BOLD).next_to(kb, RIGHT, buff=0.3)
        grp = VGroup(kb, st)
        grp.move_to(DOWN * 1.8)
        self.play(FadeIn(kb), FadeIn(st))
        self.cue("टाइपिस्ट")
        self.play(FadeOut(VGroup(yr)), merged.animate.to_edge(UP, buff=0.4))
        ppl = VGroup(*[person(INK if i % 3 else ACCENT, 0.7) for i in range(14)]).arrange(RIGHT, buff=0.22).move_to(UP * 0.5)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in ppl], lag_ratio=0.06), run_time=1.2)
        self.cue("नामुमकिन")
        lock = VGroup(RoundedRectangle(corner_radius=0.1, width=0.9, height=0.7, stroke_width=0, fill_color=ACCENT,
                                       fill_opacity=1),
                      Arc(radius=0.3, start_angle=0, angle=PI, color=ACCENT, stroke_width=10).shift(UP * 0.35))
        lock.next_to(st, RIGHT, buff=0.3)
        self.play(FadeIn(lock, scale=1.6))
        self.finish()


class Typists(TimedScene):
    def construct(self):
        head = title("दफ़्तर बदल रहे थे", 66, INK).to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        base_y = -2.0
        axis = Line(LEFT * 4 + UP * base_y, RIGHT * 4 + UP * base_y, color=MUTED, stroke_width=3)
        self.play(Create(axis))
        self.cue("चार")
        b1 = Rectangle(width=1.6, height=4 * 0.04, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        b1.move_to(LEFT * 2.0 + UP * base_y, aligned_edge=DOWN)
        l1 = VGroup(title("<4%", 54, ACCENT), label("1874", 28, MUTED)).arrange(DOWN, buff=0.05).next_to(b1, UP, buff=0.15)
        self.play(GrowFromEdge(b1, DOWN), FadeIn(l1))
        cap = label("अमेरिका में क्लर्कों में महिलाएँ", 28, INK).next_to(head, DOWN, buff=0.2)
        self.play(FadeIn(cap))
        self.cue("पचहत्तर")
        b2 = Rectangle(width=1.6, height=4 * 0.75 * 0.9, stroke_width=0, fill_color=GREEN_C, fill_opacity=1)
        b2.move_to(RIGHT * 2.0 + UP * base_y, aligned_edge=DOWN)
        l2 = VGroup(title("~75%", 54, GREEN_C), label("1900", 28, MUTED)).arrange(RIGHT, buff=0.2).next_to(b2, RIGHT, buff=0.2)
        self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), run_time=1.2)
        self.cue("पेशा")
        prof = pill("नया पेशा: टाइपिस्ट", ACCENT, 28).move_to(LEFT * 2.0 + UP * 0.6)
        self.play(FadeIn(prof, shift=UP * 0.2))
        self.cue("याद")
        mini = keyboard([QWERTY_ROWS[0]], 0.38, 0.05).next_to(prof, DOWN, buff=0.3)
        self.play(FadeIn(mini))
        self.finish()


class Dvorak(TimedScene):
    def construct(self):
        head = VGroup(title("1936", 72, ACCENT), label("ऑगस्ट डवोरक और विलियम डीली", 32, INK)).arrange(RIGHT, buff=0.4)
        head.to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        self.cue("कीबोर्ड")
        rows = ["',.PYFGCRL", "AOEUIDHTNS", ";QJKXBMWVZ"]
        kb = keyboard(rows, 0.78, 0.1).move_to(DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in kb], lag_ratio=0.25))
        self.cue("स्वर")
        vow = [k for k in kb[1] if k.ch in "AOEUI"]
        self.play(*[k.box.animate.set_fill(GREEN_C) for k in vow], *[k.txt.animate.set_color(BG) for k in vow])
        vl = label("सारे स्वर बीच की पंक्ति में", 28, GREEN_C).next_to(kb, DOWN, buff=0.3)
        self.play(FadeIn(vl))
        self.cue("तेज़")
        claim = pill("दावा: कहीं तेज़!", ACCENT, 30).next_to(head, DOWN, buff=0.25)
        self.play(FadeIn(claim, shift=DOWN * 0.2))
        self.cue("छोटा")
        self.play(FadeOut(claim))
        small = pill("फ़ायदा: छोटा", MUTED, 30).next_to(head, DOWN, buff=0.25)
        self.play(FadeIn(small))
        self.cue("टिकी")
        q = keyboard([QWERTY_ROWS[0]], 0.78, 0.1).move_to(kb[0])
        self.play(FadeOut(VGroup(kb[1:], vl)), ReplacementTransform(kb[0], q))
        self.play(Circumscribe(q, color=ACCENT))
        self.finish()


class Navy(TimedScene):
    def construct(self):
        head = label("दूसरा विश्व युद्ध · अमेरिकी नौसेना", 34, MUTED).to_edge(UP, buff=0.45)
        self.play(FadeIn(head))
        self.cue("परीक्षण")
        ppl = VGroup(*[person(BLUE_C, 0.8) for _ in range(5)]).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.2 + UP * 0.6)
        self.play(LaggedStart(*[FadeIn(p) for p in ppl], lag_ratio=0.1))
        self.cue("चौहत्तर")
        big = VGroup(title("+74%", 100, GREEN_C), label("रिपोर्ट का दावा", 28, MUTED)).arrange(DOWN, buff=0.05)
        big.move_to(RIGHT * 3.0 + UP * 0.6)
        self.play(FadeIn(big, scale=1.4))
        self.cue("ख़ुद")
        warn = label("परीक्षण ख़ुद डवोरक से जुड़ा", 30, RED_C, BOLD).next_to(big, DOWN, buff=0.3)
        self.play(FadeIn(warn), big[0].animate.set_color(MUTED))
        self.cue("छप्पन")
        self.play(FadeOut(VGroup(ppl, big, warn)))
        c = card([("1956", 40, ACCENT, BOLD), ("अमेरिकी सरकार का एक विभाग:", 28, INK, NORMAL),
                  ("नया प्रयोग", 28, MUTED, NORMAL)], w=5.6).move_to(LEFT * 2.6 + DOWN * 0.3)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.cue("महीनों")
        res = VGroup(label("फ़ैसला:", 30, MUTED), title("QWERTY ही रहेगा", 58, ACCENT)).arrange(DOWN, buff=0.1)
        res.move_to(RIGHT * 3.4 + DOWN * 0.3)
        self.play(FadeIn(res, shift=LEFT * 0.3))
        self.finish()


class PathDep(TimedScene):
    def construct(self):
        head = title("पाथ डिपेंडेंस", 70, ACCENT).to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        self.cue("रास्ता")
        start = LEFT * 5 + DOWN * 0.6
        worn = CubicBezier(start, LEFT * 2 + DOWN * 1.8, RIGHT * 1 + UP * 0.6, RIGHT * 5 + DOWN * 0.2,
                           color=INK, stroke_width=14)
        better = Line(start, RIGHT * 5 + DOWN * 0.2, color=GREEN_C, stroke_width=4).set_opacity(0.6)
        better = DashedLine(start, RIGHT * 5 + DOWN * 0.2, color=GREEN_C, stroke_width=4)
        self.play(Create(worn), run_time=1.2)
        walker = Dot(start, radius=0.16, color=ACCENT)
        self.play(MoveAlongPath(walker, worn), run_time=1.6)
        self.cue("बेहतर")
        bl = label("शायद बेहतर रास्ता", 26, GREEN_C).next_to(better, UP, buff=0.12).shift(RIGHT * 1.5)
        self.play(Create(better), FadeIn(bl))
        self.cue("पॉल")
        self.play(FadeOut(VGroup(worn, better, bl, walker)))
        p1 = card([("1985 · पॉल डेविड", 34, ACCENT, BOLD), ("QWERTY = इसकी मिसाल", 28, INK, NORMAL)], w=5.2)
        p1.move_to(LEFT * 3.0 + UP * 0.6)
        self.play(FadeIn(p1, shift=UP * 0.2))
        self.cue("लीबोविट्ज़")
        p2 = card([("1990 · लीबोविट्ज़ और मार्गोलिस", 30, BLUE_C, BOLD), ("डवोरक के सबूत कमज़ोर", 28, INK, NORMAL)],
                  w=5.2, color=BLUE_C)
        p2.move_to(RIGHT * 3.0 + DOWN * 1.2)
        self.play(FadeIn(p2, shift=UP * 0.2))
        self.cue("जारी")
        vs = title("बहस जारी", 54, MUTED).move_to(LEFT * 3.0 + DOWN * 1.4)
        self.play(FadeIn(vs))
        self.finish()


class Computers(TimedScene):
    def construct(self):
        steps = [("टाइपराइटर", "1878"), ("टेलीटाइप", "1910"), ("कंप्यूटर टर्मिनल", ""), ("पर्सनल कंप्यूटर", "")]
        boxes = VGroup()
        for name, yr in steps:
            kb = keyboard([QWERTY_ROWS[0][:6]], 0.34, 0.04)
            t = label(name, 26, INK)
            parts = [kb, t] + ([label(yr, 24, ACCENT)] if yr else [])
            g = VGroup(*parts).arrange(DOWN, buff=0.15)
            box = RoundedRectangle(corner_radius=0.15, width=2.6, height=2.0, stroke_color=MUTED, stroke_width=3,
                                   fill_color=PANEL, fill_opacity=1)
            g.move_to(box)
            boxes.add(VGroup(box, g))
        boxes.arrange(RIGHT, buff=0.35).move_to(DOWN * 0.2)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, color=ACCENT,
                                stroke_width=4, max_tip_length_to_length_ratio=0.5) for i in range(3)])
        head = label("QWERTY का सफ़र", 36, MUTED).to_edge(UP, buff=0.5)
        self.play(FadeIn(head), FadeIn(boxes[0]))
        self.cue("टेलीटाइप")
        self.play(GrowArrow(arrows[0]), FadeIn(boxes[1], shift=LEFT * 0.2))
        self.cue("तार")
        wire = label("तार से आए संदेश छापने वाली मशीन", 26, MUTED).next_to(boxes, DOWN, buff=0.35)
        self.play(FadeIn(wire))
        self.cue("टर्मिनल")
        self.play(FadeOut(wire), GrowArrow(arrows[1]), FadeIn(boxes[2], shift=LEFT * 0.2))
        self.cue("पर्सनल")
        self.play(GrowArrow(arrows[2]), FadeIn(boxes[3], shift=LEFT * 0.2))
        self.cue("उसी क्रम")
        same = label("हर बार वही क्रम", 32, ACCENT, BOLD).next_to(boxes, DOWN, buff=0.35)
        self.play(FadeIn(same), *[Indicate(b[1][0], color=ACCENT) for b in boxes])
        self.finish()


class Phone(TimedScene):
    def construct(self):
        ph = phone(5.0).move_to(LEFT * 3.2 + DOWN * 0.1)
        kb = keyboard(QWERTY_ROWS, 0.2, 0.025).move_to(ph.get_bottom() + UP * 0.85)
        self.play(FadeIn(ph), FadeIn(kb))
        self.cue("छड़")
        nos = VGroup(label("धातु की छड़ें", 30, MUTED), label("टेलीग्राफ़", 30, MUTED)).arrange(DOWN, buff=0.5)
        nos.move_to(RIGHT * 2.8 + UP * 1.0)
        xs = VGroup(*[Line(n.get_left() + LEFT * 0.1, n.get_right() + RIGHT * 0.1, color=RED_C, stroke_width=6) for n in nos])
        self.play(FadeIn(nos[0]), Create(xs[0]))
        self.cue("टेलीग्राफ़")
        self.play(FadeIn(nos[1]), Create(xs[1]))
        self.cue("वही")
        same = label("वही क्रम", 34, ACCENT, BOLD).next_to(ph, UP, buff=-1.2)
        self.play(Circumscribe(kb, color=ACCENT), FadeIn(same))
        self.cue("अरबों")
        self.play(FadeOut(VGroup(nos, xs)))
        grid = VGroup(*[phone(0.6) for _ in range(18)]).arrange_in_grid(3, 6, buff=(0.25, 0.2)).move_to(RIGHT * 2.8 + UP * 0.3)
        self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in grid], lag_ratio=0.03), run_time=1.0)
        self.cue("आदत")
        hab = VGroup(title("आदत", 76, ACCENT), title(">", 76, INK), title("मशीन", 76, MUTED)).arrange(RIGHT, buff=0.3)
        hab.next_to(grid, DOWN, buff=0.35)
        self.play(FadeIn(hab, shift=UP * 0.2))
        self.finish()


class Ending(TimedScene):
    def construct(self):
        myth = label("“धीमा करने के लिए बना”", 40, MUTED).move_to(UP * 2.0)
        x = Line(myth.get_left(), myth.get_right(), color=RED_C, stroke_width=8)
        self.play(FadeIn(myth))
        self.cue("नहीं")
        self.play(Create(x))
        self.cue("आज़माइश")
        parts = VGroup(pill("सालों की आज़माइश", INK, 28), pill("टेलीग्राफ़ की ज़रूरत", BLUE_C, 28),
                       pill("सेल्स की तरकीब", ACCENT, 28)).arrange(RIGHT, buff=0.3).move_to(UP * 0.6)
        if parts.width > 12:
            parts.scale_to_fit_width(12)
        self.play(FadeIn(parts[0], shift=UP * 0.2))
        self.cue("टेलीग्राफ़")
        self.play(FadeIn(parts[1], shift=UP * 0.2))
        self.cue("तरकीब")
        self.play(FadeIn(parts[2], shift=UP * 0.2))
        self.cue("डेढ़")
        kb = keyboard(QWERTY_ROWS, 0.72, 0.1).move_to(DOWN * 1.4)
        arrs = VGroup(*[Arrow(p.get_bottom(), kb.get_top(), buff=0.1, color=MUTED, stroke_width=3) for p in parts])
        self.play(GrowFromCenter(kb), LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.1))
        self.cue("उँगलियों")
        ks = [find_key(kb, c) for c in "QWERTY"]
        self.play(LaggedStart(*[AnimationGroup(k.box.animate.set_fill(ACCENT), k.txt.animate.set_color(BG)) for k in ks],
                              lag_ratio=0.15))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        head = label("अगली बार", 34, MUTED).to_edge(UP, buff=0.45)
        yr = title("4 जून 1996", 80, ACCENT).next_to(head, DOWN, buff=0.15)
        self.play(FadeIn(head), FadeIn(yr))
        self.cue("रॉकेट")
        body = RoundedRectangle(corner_radius=0.25, width=0.6, height=2.4, stroke_color=INK, stroke_width=4,
                                fill_color=PANEL, fill_opacity=1)
        nose = Triangle(stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1).scale(0.36).next_to(body, UP, buff=0)
        fins = VGroup(Polygon(body.get_corner(DL), body.get_corner(DL) + LEFT * 0.4 + DOWN * 0.3,
                              body.get_corner(DL) + UP * 0.6, color=INK, fill_color=MUTED, fill_opacity=1),
                      Polygon(body.get_corner(DR), body.get_corner(DR) + RIGHT * 0.4 + DOWN * 0.3,
                              body.get_corner(DR) + UP * 0.6, color=INK, fill_color=MUTED, fill_opacity=1))
        rocket = VGroup(body, nose, fins).move_to(DOWN * 1.2)
        self.play(FadeIn(rocket))
        self.play(rocket.animate.shift(UP * 0.8).rotate(-0.15), run_time=1.0)
        self.cue("नष्ट")
        self.play(Flash(rocket, color=RED_C, flash_radius=1.6, num_lines=20), rocket.animate.scale(0.2).set_opacity(0),
                  run_time=0.7)
        self.cue("सॉफ़्टवेयर")
        code = mono("int16(x)  // ?", 44, RED_C).move_to(DOWN * 0.6)
        self.play(FadeIn(code, shift=UP * 0.2))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: one focal image + max 4 big words."""
    def construct(self):
        self.camera.background_color = BG
        center = RIGHT * 3.4 + DOWN * 0.1
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=0.05)
                        for r in np.linspace(1.4, 5.0, 9)]).move_to(center)
        self.add(glow)
        keys = VGroup(*[keycap(c, 1.6) for c in "QWERTY"]).arrange_in_grid(2, 3, buff=0.2)
        for k in keys:
            k.box.set_stroke(INK, 5)
        for c in "ER":
            k = next(x for x in keys if x.ch == c)
            k.box.set_fill(ACCENT)
            k.txt.set_color(BG)
        keys.rotate(-0.18).move_to(center)
        self.add(keys)
        yr = Text("1873", font=TITLE_FONT, font_size=64, color=BG, weight=TITLE_WEIGHT)
        p = RoundedRectangle(corner_radius=0.15, width=yr.width + 0.6, height=yr.height + 0.35,
                             stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yr.move_to(p))
        words = VGroup(Text("मशहूर कहानी", font=TITLE_FONT, font_size=150, color=INK, weight=TITLE_WEIGHT),
                       Text("ग़लत है!", font=TITLE_FONT, font_size=170, color=RED_C, weight=TITLE_WEIGHT))
        words.arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        left = VGroup(tag, words).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.55)
        if left.width > 6.4:
            left.scale_to_fit_width(6.4).to_edge(LEFT, buff=0.55)
        self.add(left)
