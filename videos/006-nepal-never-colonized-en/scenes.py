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


def crowd(n, color, h=0.6, cols=None, buff=0.12):
    g = VGroup(*[person(color, h) for _ in range(n)])
    return g.arrange_in_grid(cols=cols or n, buff=buff)


def year_title(text, size=80, color=INK):
    return title(text, size, color).to_edge(UP, buff=0.35)


def peak(w=2.0, h=2.4, color=PANEL, snow=True):
    p = Polygon(LEFT * w / 2, RIGHT * w / 2, UP * h, stroke_color=INK, stroke_width=3, fill_color=color, fill_opacity=1)
    g = VGroup(p)
    if snow:
        top = p.get_vertices()[2]
        s = Polygon(top, top + DOWN * h * 0.22 + LEFT * w * 0.11, top + DOWN * h * 0.22 + RIGHT * w * 0.11,
                    stroke_width=0, fill_color=INK, fill_opacity=1)
        g.add(s)
    return g


def range_(specs, y=-1.0):
    """specs: [(x, w, h)] -> mountain range standing on y."""
    g = VGroup()
    for x, w, h in specs:
        g.add(peak(w, h).move_to([x, y + h / 2, 0]))
    return g


def fort(w=2.6, h=1.3, color=INK):
    wall = Rectangle(width=w, height=h * 0.6, stroke_color=color, stroke_width=3, fill_color="#5B4A3A", fill_opacity=1)
    merlons = VGroup(*[Square(w / 9, stroke_color=color, stroke_width=2, fill_color="#5B4A3A", fill_opacity=1)
                       for _ in range(5)]).arrange(RIGHT, buff=w / 9).next_to(wall, UP, buff=0)
    gate = RoundedRectangle(corner_radius=0.12, width=w * 0.18, height=h * 0.35, stroke_width=0,
                            fill_color=BG, fill_opacity=1).align_to(wall, DOWN).set_x(wall.get_x())
    return VGroup(wall, merlons, gate)


def hill(w=6, h=1.6, color="#22324A"):
    xs = np.linspace(-w / 2, w / 2, 41)
    pts = [np.array([x, h * np.sqrt(max(0, 1 - (2 * x / w) ** 2)), 0]) for x in xs]
    return Polygon(*pts, stroke_color=MUTED, stroke_width=2, fill_color=color, fill_opacity=1)


def cannon(s=1.0, color=MUTED):
    barrel = RoundedRectangle(corner_radius=0.08 * s, width=1.3 * s, height=0.28 * s, stroke_width=0,
                              fill_color=color, fill_opacity=1).rotate(0.25)
    wheel = Circle(radius=0.28 * s, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1)
    wheel.move_to(barrel.get_center() + DOWN * 0.22 * s + LEFT * 0.15 * s)
    return VGroup(barrel, wheel)


def gourd(s=1.0, color="#8DBF5A"):
    big = Circle(radius=0.55 * s, stroke_width=0, fill_color=color, fill_opacity=1)
    small = Circle(radius=0.33 * s, stroke_width=0, fill_color=color, fill_opacity=1).next_to(big, UP, buff=-0.18 * s)
    stem = Rectangle(width=0.08 * s, height=0.25 * s, stroke_width=0, fill_color="#6B4F2A", fill_opacity=1).next_to(small, UP, buff=-0.02)
    shine = Circle(radius=0.1 * s, stroke_width=0, fill_color=INK, fill_opacity=0.35).move_to(big.get_center() + UL * 0.25 * s)
    return VGroup(big, small, stem, shine)


def rock(w=2.2, h=1.8, color="#5A6478"):
    pts = [[-0.5, -0.5], [-0.46, 0.05], [-0.25, 0.42], [0.1, 0.5], [0.42, 0.25], [0.5, -0.2], [0.42, -0.5]]
    return Polygon(*[np.array([x * w, y * h, 0]) for x, y in pts], stroke_color=INK, stroke_width=3,
                   fill_color=color, fill_opacity=1)


def scroll(lines, w=4.6, size=26):
    txt = VGroup(*[label(s, size, "#2A2117") for s in lines]).arrange(DOWN, buff=0.14)
    sheet = Rectangle(width=max(w, txt.width + 0.6), height=txt.height + 0.7, stroke_width=0,
                      fill_color="#E9DDC3", fill_opacity=1)
    rodt = RoundedRectangle(corner_radius=0.08, width=sheet.width + 0.4, height=0.18, stroke_width=0,
                            fill_color="#8A6A3A", fill_opacity=1).next_to(sheet, UP, buff=0)
    rodb = rodt.copy().next_to(sheet, DOWN, buff=0)
    txt.move_to(sheet)
    g = VGroup(sheet, rodt, rodb, txt)
    g.txt = txt
    return g


def document(lines, w=3.4, size=24, seal=RED_C):
    txt = VGroup(*[label(s, size, "#1B2638") for s in lines]).arrange(DOWN, buff=0.14)
    sheet = RoundedRectangle(corner_radius=0.06, width=max(w, txt.width + 0.6), height=txt.height + 1.3,
                             stroke_color=MUTED, stroke_width=2, fill_color="#E9E2D3", fill_opacity=1)
    txt.move_to(sheet).shift(UP * 0.3)
    sl = Circle(radius=0.28, stroke_width=0, fill_color=seal, fill_opacity=1).move_to(sheet.get_corner(DR) + UL * 0.5)
    g = VGroup(sheet, txt, sl)
    g.seal = sl
    return g


def obelisk(h=2.4, color="#C9C1B0"):
    shaft = Polygon([-0.25, 0, 0], [0.25, 0, 0], [0.17, h, 0], [-0.17, h, 0], stroke_color=INK, stroke_width=2,
                    fill_color=color, fill_opacity=1)
    tip = Polygon([-0.17, h, 0], [0.17, h, 0], [0, h + 0.35, 0], stroke_color=INK, stroke_width=2,
                  fill_color=color, fill_opacity=1)
    base = Rectangle(width=0.9, height=0.25, stroke_color=INK, stroke_width=2, fill_color=color,
                     fill_opacity=1).move_to([0, -0.125, 0])
    return VGroup(base, shaft, tip)


def mosquito(s=1.0, color=INK):
    body = Ellipse(width=0.5 * s, height=0.14 * s, stroke_width=0, fill_color=color, fill_opacity=1)
    wings = VGroup(Ellipse(width=0.3 * s, height=0.12 * s, stroke_color=color, stroke_width=1, fill_color=MUTED,
                           fill_opacity=0.5).rotate(0.8).move_to(body.get_center() + UP * 0.12 * s + LEFT * 0.03 * s),
                   Ellipse(width=0.3 * s, height=0.12 * s, stroke_color=color, stroke_width=1, fill_color=MUTED,
                           fill_opacity=0.5).rotate(-0.8).move_to(body.get_center() + UP * 0.12 * s + RIGHT * 0.05 * s))
    legs = VGroup(*[Line(body.get_center() + RIGHT * dx * s, body.get_center() + RIGHT * (dx + 0.05) * s + DOWN * 0.22 * s,
                         color=color, stroke_width=1.5) for dx in (-0.12, 0, 0.12)])
    nose = Line(body.get_left(), body.get_left() + LEFT * 0.2 * s + DOWN * 0.05 * s, color=color, stroke_width=1.5)
    return VGroup(wings, body, legs, nose)


def ship(s=1.0, color=INK):
    hull = Polygon([-0.8, 0, 0], [0.8, 0, 0], [0.6, -0.3, 0], [-0.6, -0.3, 0], stroke_width=0, fill_color="#6B4F2A",
                   fill_opacity=1).scale(s)
    mast = Line(ORIGIN, UP * 1.0 * s, color=color, stroke_width=3)
    sail = Polygon([0.05, 0.95, 0], [0.6, 0.2, 0], [0.05, 0.2, 0], stroke_width=0, fill_color=INK, fill_opacity=1).scale(s, about_point=ORIGIN)
    return VGroup(hull, mast, sail)


def crate(s=0.6, color=ACCENT):
    b = Square(s, stroke_color=color, stroke_width=3, fill_color=PANEL, fill_opacity=1)
    return VGroup(b, Line(b.get_corner(UL), b.get_corner(DR), color=color, stroke_width=2),
                  Line(b.get_corner(UR), b.get_corner(DL), color=color, stroke_width=2))


def coin_stack(n=4, color=ACCENT, s=0.5):
    return VGroup(*[Ellipse(width=s, height=s * 0.3, stroke_color=BG, stroke_width=2, fill_color=color,
                            fill_opacity=1) for _ in range(n)]).arrange(UP, buff=-s * 0.18)


def scales(tilt=0.0):
    post = Line(DOWN * 1.0, UP * 1.0, color=INK, stroke_width=5)
    base = Line(LEFT * 0.6 + DOWN * 1.0, RIGHT * 0.6 + DOWN * 1.0, color=INK, stroke_width=5)
    beam = Line(LEFT * 2.0, RIGHT * 2.0, color=INK, stroke_width=5).move_to(UP * 1.0).rotate(tilt)
    return VGroup(post, base, beam)


# --- simplified map (lon, lat -> scene coords) ---
NEPAL = [(80.06, 28.9), (80.6, 29.8), (81.2, 30.2), (82.2, 30.1), (83.5, 29.3), (84.4, 28.8), (85.2, 28.4), (86.0, 28.0),
         (87.2, 27.95), (88.15, 27.9), (88.2, 26.4), (87.2, 26.4), (86.0, 26.55), (84.8, 27.1), (83.3, 27.35),
         (82.0, 27.7), (81.0, 28.3), (80.06, 28.6)]
WEST = [(77.6, 31.0), (78.8, 31.3), (79.9, 30.8), (80.6, 29.8), (80.06, 28.9), (80.06, 28.6), (79.2, 29.0), (78.2, 29.7), (77.6, 30.3)]
SIKKIM = [(88.15, 27.9), (88.8, 28.1), (88.95, 27.3), (88.7, 26.9), (88.2, 26.9)]
TERAI = [(80.06, 28.6), (81.0, 28.3), (82.0, 27.7), (83.3, 27.35), (84.8, 27.1), (86.0, 26.55), (87.2, 26.4), (88.2, 26.4),
         (88.2, 26.05), (87.2, 26.05), (86.0, 26.2), (84.8, 26.75), (83.3, 27.0), (82.0, 27.35), (81.0, 27.95), (80.06, 28.25)]


def proj(pts, cx=84.1, cy=28.2, k=1.0, ky=None, off=ORIGIN):
    ky = ky or k * 1.15
    return [np.array([(lo - cx) * k, (la - cy) * ky, 0]) + off for lo, la in pts]


def region(pts, color, opacity=0.85, stroke=INK, **kw):
    return Polygon(*proj(pts, **kw), stroke_color=stroke, stroke_width=3, fill_color=color, fill_opacity=opacity)


def dot_at(lon, lat, color=ACCENT, r=0.1, **kw):
    return Dot(proj([(lon, lat)], **kw)[0], radius=r, color=color)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        date = year_title("OCTOBER 1814", 84)
        self.play(AddTextLetterByLetter(date), run_time=0.9)
        self.cue("Nalapani")
        h = hill(7.5, 1.6).move_to(DOWN * 1.7)
        f = fort(2.4, 1.3).next_to(h.get_top(), UP, buff=-0.12)
        name = pill("Nalapani fort", ACCENT, 30).next_to(date, DOWN, buff=0.25)
        self.play(FadeIn(h, shift=UP * 0.3), FadeIn(f, shift=UP * 0.3), FadeIn(name))
        self.cue("Dehradun")
        near = label("near Dehradun, today's India", 28, MUTED).next_to(name, DOWN, buff=0.15)
        self.play(FadeIn(near))
        self.cue("few hundred")
        defenders = crowd(5, RED_C, 0.42, buff=0.08).next_to(f, UP, buff=0.05)
        self.play(FadeOut(near), LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in defenders], lag_ratio=0.12))
        self.cue("thousands")
        army_l = crowd(12, BLUE_C, 0.38, cols=6, buff=0.08).move_to(LEFT * 4.2 + DOWN * 2.1)
        army_r = crowd(12, BLUE_C, 0.38, cols=6, buff=0.08).move_to(RIGHT * 4.2 + DOWN * 2.1)
        tag = label("East India Company", 28, BLUE_C).move_to(RIGHT * 3.0 + UP * 0.9)
        self.play(FadeIn(army_l, shift=RIGHT * 0.4), FadeIn(army_r, shift=LEFT * 0.4), FadeIn(tag))
        self.cue("first day")
        lead = person(ACCENT, 0.7).move_to(LEFT * 2.6 + DOWN * 1.4)
        self.play(FadeIn(lead, shift=RIGHT * 0.4))
        self.cue("shot")
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_C, 10).scale(0.45).move_to(lead)
        self.play(Create(x), lead.animate.set_opacity(0.35), Flash(lead.get_center(), color=RED_C))
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        lost = stamp("LOST THE WAR", RED_C, 70, 0.06).move_to(UP * 2.1)
        self.play(FadeIn(lost, scale=1.4))
        self.cue("much")
        land = VGroup(*[Square(0.5, stroke_width=0, fill_color=ACCENT, fill_opacity=0.9) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.06)
        land.move_to(LEFT * 3 + DOWN * 0.3)
        self.play(FadeIn(land))
        self.play(*[land[i].animate.set_fill(RED_C, 0.25) for i in (0, 3, 6)], run_time=0.8)
        self.cue("India")
        ind = card([("India", 36, INK, BOLD), ("British colony", 28, RED_C, NORMAL)], 3.6, RED_C).move_to(RIGHT * 2.4 + UP * 0.2)
        self.play(FadeIn(ind, shift=LEFT * 0.3))
        self.cue("never")
        nep = card([("Nepal", 36, INK, BOLD), ("never a colony", 28, GREEN_C, NORMAL)], 3.6, GREEN_C).next_to(ind, DOWN, buff=0.3)
        self.play(FadeIn(nep, shift=LEFT * 0.3))
        self.cue("How")
        q = title("?", 140, ACCENT).move_to(LEFT * 3 + DOWN * 0.3)
        self.play(FadeOut(land), FadeIn(q, scale=1.5))
        self.cue("fifty")
        self.play(FadeOut(VGroup(lost, ind, nep, q)))
        arrow = Arrow(RIGHT * 3.5, LEFT * 3.5, color=ACCENT, stroke_width=8).move_to(UP * 0.6)
        yrs = VGroup(title("1814", 64, MUTED).next_to(arrow, RIGHT, buff=0.2).shift(LEFT * 1.4 + UP * 0.8),
                     title("1768", 64, ACCENT).next_to(arrow, LEFT, buff=0.2).shift(RIGHT * 1.4 + UP * 0.8))
        self.play(GrowArrow(arrow), FadeIn(yrs))
        self.cue("Gorkha")
        g = title("GORKHA", 90, INK).move_to(DOWN * 1.2)
        self.play(FadeIn(g, scale=1.3))
        self.finish()


class Gorkha(TimedScene):
    def construct(self):
        rng = np.random.RandomState(4)
        cols = [BLUE_C, GREEN_C, PURPLE_C, RED_C, ACCENT, "#5FB7B0", "#D98C5F"]
        blobs = VGroup()
        for i in range(4):
            for j in range(5):
                c = cols[rng.randint(len(cols))]
                blobs.add(RoundedRectangle(corner_radius=0.15, width=1.1, height=0.8, stroke_color=BG, stroke_width=3,
                                           fill_color=c, fill_opacity=0.75).move_to([-3.4 + j * 1.2, 1.4 - i * 0.88, 0]))
        head = label("dozens of small hill kingdoms", 32, MUTED).to_edge(UP, buff=0.35)
        self.play(FadeIn(head), LaggedStart(*[FadeIn(b, scale=0.6) for b in blobs], lag_ratio=0.03), run_time=1.6)
        self.cue("Prithvi")
        king = person(ACCENT, 1.6).move_to(RIGHT * 3.4 + UP * 0.5)
        nm = VGroup(label("Prithvi Narayan", 28, ACCENT), label("Shah", 28, ACCENT)).arrange(DOWN, buff=0.06).next_to(king, DOWN, buff=0.2)
        self.play(FadeIn(king, shift=LEFT * 0.3), FadeIn(nm))
        self.cue("unite")
        self.play(*[b.animate.set_fill(ACCENT, 0.85) for b in blobs], run_time=2.0)
        self.cue("1768")
        yr = pill("1768", ACCENT, 34).next_to(head, DOWN, buff=0.2)
        star = Star(5, outer_radius=0.3, color=RED_C, fill_opacity=1).move_to(blobs[12])
        self.play(FadeIn(yr), FadeIn(star, scale=1.6))
        self.cue("Kathmandu")
        kt = label("Kathmandu", 26, INK, BOLD).next_to(star, DOWN, buff=0.08).set_z_index(3)
        self.play(FadeIn(kt))
        self.cue("Nepal")
        n = title("NEPAL", 110, INK).move_to(blobs.get_center()).set_z_index(5)
        bg = BackgroundRectangle(n, color=BG, fill_opacity=0.75, buff=0.2).set_z_index(4)
        self.play(FadeIn(bg), FadeIn(n, scale=1.3))
        self.finish()


class Valley(TimedScene):
    def construct(self):
        head = label("The Kathmandu Valley", 34, MUTED).to_edge(UP, buff=0.4)
        bowl = Ellipse(width=8, height=3.6, stroke_color=MUTED, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(DOWN * 0.3)
        self.play(FadeIn(head), Create(bowl))
        self.cue("three")
        pos = {"Kathmandu": LEFT * 2.3 + UP * 0.4, "Patan": LEFT * 1.4 + DOWN * 1.1, "Bhaktapur": RIGHT * 2.4 + DOWN * 0.1}
        cities = {}
        for k, p in pos.items():
            d = Square(0.45, stroke_color=INK, stroke_width=2, fill_color=BLUE_C, fill_opacity=1).move_to(p)
            t = label(k, 28, INK).next_to(d, DOWN, buff=0.1)
            cities[k] = VGroup(d, t)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cities.values()], lag_ratio=0.25))
        self.cue("1744")
        nk = card([("1744", 32, ACCENT, BOLD), ("Nuwakot", 28, INK, NORMAL)], 2.4).move_to(LEFT * 4.6 + UP * 2.0)
        self.play(FadeIn(nk, shift=RIGHT * 0.3))
        self.cue("Patan")
        self.play(cities["Kathmandu"][0].animate.set_fill(ACCENT), cities["Patan"][0].animate.set_fill(ACCENT))
        y1 = label("1768", 28, ACCENT, BOLD).next_to(cities["Patan"], RIGHT, buff=0.2)
        self.play(FadeIn(y1))
        self.cue("Bhaktapur")
        y2 = label("1769", 28, ACCENT, BOLD).next_to(cities["Bhaktapur"], RIGHT, buff=0.2)
        self.play(cities["Bhaktapur"][0].animate.set_fill(ACCENT), FadeIn(y2))
        self.cue("died")
        d = card([("1723 – 1775", 30, INK, BOLD), ("died aged 52", 28, MUTED, NORMAL)], 2.8, MUTED).move_to(RIGHT * 4.3 + UP * 2.0)
        self.play(FadeIn(d))
        self.cue("one")
        self.play(bowl.animate.set_stroke(ACCENT, 6), Indicate(VGroup(*cities.values()), color=ACCENT))
        self.finish()


class Gourd(TimedScene):
    def construct(self):
        sc = scroll(["Dibya Upadesh", "advice for future rulers"], 5.0, 30).move_to(UP * 0.4)
        self.play(FadeIn(sc, shift=UP * 0.3))
        self.cue("gourd")
        self.play(sc.animate.scale(0.5).to_edge(UP, buff=0.25))
        g = gourd(1.4).move_to(DOWN * 0.5)
        self.play(FadeIn(g, scale=0.5))
        self.cue("rocks")
        rl = rock(2.6, 2.2).next_to(g, LEFT, buff=0.15)
        rr = rock(2.6, 2.2, "#4E5668").flip().next_to(g, RIGHT, buff=0.15)
        self.play(FadeIn(rl, shift=RIGHT * 0.6), FadeIn(rr, shift=LEFT * 0.6))
        self.cue("China")
        cl = pill("China · north", RED_C, 28, INK).next_to(rl, DOWN, buff=0.25)
        self.play(FadeIn(cl), Indicate(rl, color=RED_C))
        self.cue("Company")
        bl = pill("the Company · south", BLUE_C, 28, BG).next_to(rr, DOWN, buff=0.25)
        self.play(FadeIn(bl), Indicate(rr, color=BLUE_C))
        self.cue("peace")
        self.play(rl.animate.shift(LEFT * 0.2), rr.animate.shift(RIGHT * 0.2), g.animate.scale(1.08), run_time=0.8)
        self.play(Flash(g.get_center(), color=GREEN_C, flash_radius=1.0))
        self.finish()


class Merchants(TimedScene):
    def construct(self):
        border = DashedLine(LEFT * 6 + DOWN * 0.3, RIGHT * 6 + DOWN * 0.3, color=ACCENT, dash_length=0.2)
        top = label("Nepal", 30, INK, BOLD).move_to(LEFT * 4.5 + UP * 2.4)
        bot = label("Hindustan", 30, MUTED, BOLD).move_to(LEFT * 4.5 + DOWN * 1.2)
        self.play(Create(border), FadeIn(top), FadeIn(bot))
        self.cue("merchants")
        traders = VGroup(*[VGroup(person(MUTED, 0.7), crate(0.35).shift(RIGHT * 0.35 + DOWN * 0.2)) for _ in range(3)]).arrange(RIGHT, buff=0.6)
        traders.move_to(DOWN * 1.5)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in traders], lag_ratio=0.2))
        self.cue("border")
        stop = stamp("STOP", RED_C, 60, 0.0).move_to(UP * 0.3).set_z_index(5)
        self.play(traders.animate.shift(UP * 0.5), run_time=0.6)
        self.play(FadeIn(stop, scale=1.4), traders.animate.shift(DOWN * 0.5))
        self.cue("poor")
        pp = label("\"they will make the people poor\"", 30, ACCENT).move_to(UP * 1.6)
        self.play(FadeIn(pp))
        self.cue("Bengal")
        self.play(FadeOut(VGroup(border, top, bot, traders, stop, pp)))
        b = title("BENGAL", 72, INK).to_edge(UP, buff=0.4)
        s = ship(1.3).move_to(LEFT * 3 + DOWN * 0.6)
        self.play(FadeIn(b), FadeIn(s, shift=RIGHT * 0.5))
        self.cue("traders")
        t1 = label("arrived as traders", 32, MUTED).next_to(s, DOWN, buff=0.3)
        self.play(FadeIn(t1))
        self.cue("rulers")
        arr = Arrow(LEFT * 0.8, RIGHT * 1.2, color=ACCENT, stroke_width=8).move_to(DOWN * 0.4)
        crown = VGroup(Polygon([-0.6, 0, 0], [0.6, 0, 0], [0.6, 0.5, 0], [0.3, 0.2, 0], [0, 0.6, 0], [-0.3, 0.2, 0], [-0.6, 0.5, 0],
                               stroke_width=0, fill_color=ACCENT, fill_opacity=1)).scale(1.4).move_to(RIGHT * 3 + DOWN * 0.3)
        t2 = label("stayed as rulers", 32, RED_C).next_to(crown, DOWN, buff=0.5)
        self.play(GrowArrow(arr), FadeIn(crown, scale=1.4), FadeIn(t2))
        self.finish()


class Expansion(TimedScene):
    def construct(self):
        kw = dict(cx=83.4, cy=28.6, k=0.72)
        nep = region(NEPAL, ACCENT, 0.85, **kw)
        nl = label("Nepal", 28, BG, BOLD).move_to(nep.get_center() + DOWN * 0.1)
        self.play(FadeIn(nep), FadeIn(nl))
        self.cue("Sikkim")
        sk = region(SIKKIM, ACCENT, 0.85, **kw)
        skl = label("Sikkim", 26, ACCENT).next_to(sk, UP, buff=0.15)
        self.play(FadeIn(sk, shift=RIGHT * 0.2), FadeIn(skl))
        self.cue("Kumaon")
        w = region(WEST, ACCENT, 0.85, **kw)
        wl = label("Kumaon & Garhwal", 26, ACCENT).next_to(w, UP, buff=0.15)
        self.play(FadeIn(w, shift=LEFT * 0.2), FadeIn(wl))
        self.cue("today's")
        today = label("in today's India", 24, MUTED).next_to(wl, UP, buff=0.08)
        self.play(FadeIn(today))
        self.cue("peak")
        all_ = VGroup(nep, sk, w)
        pk = pill("at its peak", ACCENT, 30).to_edge(UP, buff=0.4)
        self.play(FadeIn(pk), Indicate(all_, color=INK, scale_factor=1.04))
        self.cue("bigger")
        outline = region(NEPAL, BG, 0, GREEN_C, **kw).set_stroke(GREEN_C, 5)
        tl = label("today", 26, GREEN_C).move_to(nep.get_center() + DOWN * 1.3)
        self.play(Create(outline), FadeIn(tl))
        self.finish()


class China(TimedScene):
    def construct(self):
        mts = range_([(-3, 2.0, 2.0), (-1, 2.4, 2.6), (1.2, 2.2, 2.2), (3.2, 2.0, 1.8)], y=-0.6)
        tib = label("Tibet", 30, INK, BOLD).move_to(UP * 3.0 + LEFT * 3)
        nep = label("Nepal", 30, ACCENT, BOLD).move_to(DOWN * 1.4 + LEFT * 3)
        self.play(FadeIn(mts), FadeIn(tib), FadeIn(nep))
        self.cue("north")
        a = Arrow(DOWN * 1.2 + RIGHT * 2.8, UP * 3.0 + RIGHT * 2.8, color=ACCENT, stroke_width=7)
        self.play(GrowArrow(a))
        self.cue("1792")
        yr = pill("1792", RED_C, 32, INK).move_to(UP * 3.0 + RIGHT * 0.3)
        army = crowd(8, RED_C, 0.4, cols=4, buff=0.08).move_to(UP * 2.6 + LEFT * 0.2)
        self.play(FadeOut(a), FadeIn(yr), FadeIn(army, shift=DOWN * 0.3))
        self.cue("Nuwakot")
        self.play(army.animate.move_to(DOWN * 1.6 + RIGHT * 0.3), run_time=1.6)
        nk = label("towards Nuwakot", 26, RED_C).next_to(army, RIGHT, buff=0.25)
        self.play(FadeIn(nk))
        self.cue("peace")
        self.play(FadeOut(army), FadeOut(nk), FadeOut(yr))
        self.cue("five")
        box = crate(0.6, ACCENT).move_to(DOWN * 1.6 + LEFT * 1)
        five = pill("every 5 years", ACCENT, 28).next_to(box, DOWN, buff=0.15)
        self.play(FadeIn(box), FadeIn(five))
        self.play(box.animate.move_to(UP * 2.4 + LEFT * 0.2), run_time=1.4)
        self.cue("tribute")
        t1 = label("Beijing: \"tribute\"", 28, RED_C).move_to(UP * 3.0 + RIGHT * 3.4)
        self.play(FadeIn(t1))
        self.cue("gifts")
        t2 = label("Nepal: \"gifts\"", 28, ACCENT).next_to(five, LEFT, buff=0.4)
        self.play(FadeIn(t2))
        self.cue("stopped")
        st = label("stopped in the early 1900s", 26, MUTED).move_to(DOWN * 1.2 + RIGHT * 3.0)
        self.play(FadeIn(st), box.animate.set_opacity(0.3))
        self.finish()


class Clash(TimedScene):
    def construct(self):
        mts = range_([(-4, 1.8, 1.6), (-2, 2.2, 2.2), (0, 2.0, 1.8), (2, 2.4, 2.4), (4, 1.8, 1.6)], y=0.6)
        nl = label("Nepal", 32, ACCENT, BOLD).move_to(UP * 3.2)
        self.play(FadeIn(mts), FadeIn(nl))
        self.cue("Company")
        co = crowd(10, BLUE_C, 0.45, cols=10, buff=0.18).move_to(DOWN * 2.3)
        cl = label("East India Company", 28, BLUE_C).next_to(co, UP, buff=0.12).shift(RIGHT * 2.4)
        self.play(FadeIn(co, shift=UP * 0.3), FadeIn(cl))
        self.cue("north")
        self.play(co.animate.shift(UP * 0.3), cl.animate.shift(UP * 0.3))
        self.cue("Terai")
        strip = Rectangle(width=12, height=0.7, stroke_width=0, fill_color="#3D7A4A", fill_opacity=0.9).move_to(DOWN * 0.1)
        tl = label("TERAI", 30, INK, BOLD).move_to(strip).set_z_index(3)
        self.play(FadeIn(strip), FadeIn(tl))
        self.cue("quarrels")
        sparks = VGroup(*[Star(6, outer_radius=0.22, color=RED_C, fill_opacity=1).move_to([x, -0.1, 0]) for x in (-3.5, 0.8, 3.6)])
        self.play(LaggedStart(*[FadeIn(s, scale=1.8) for s in sparks], lag_ratio=0.3))
        self.cue("1814")
        war = stamp("WAR · 1814", RED_C, 70, -0.05).move_to(UP * 1.4).set_z_index(6)
        bg = BackgroundRectangle(war, color=BG, fill_opacity=0.85, buff=0.1).set_z_index(5)
        self.play(FadeIn(bg), FadeIn(war, scale=1.4))
        self.finish()


class Nalapani(TimedScene):
    def construct(self):
        h = hill(7.5, 1.6).move_to(DOWN * 1.7)
        f = fort(2.4, 1.3).next_to(h.get_top(), UP, buff=-0.12)
        self.play(FadeIn(h), FadeIn(f))
        self.cue("Balbhadra")
        bb = card([("Balbhadra Kunwar", 30, ACCENT, BOLD), ("fort commander", 26, MUTED, NORMAL)], 3.4).move_to(LEFT * 4 + UP * 2.4)
        self.play(FadeIn(bb, shift=RIGHT * 0.3))
        self.cue("Gillespie")
        gl = card([("Robert Rollo Gillespie", 30, BLUE_C, BOLD), ("British general", 26, MUTED, NORMAL)], 3.4, BLUE_C).move_to(RIGHT * 3.8 + UP * 2.4)
        self.play(FadeIn(gl, shift=LEFT * 0.3))
        self.cue("thirty-first")
        d = pill("31 October 1814: killed", RED_C, 26, INK).next_to(gl, DOWN, buff=0.15)
        self.play(FadeIn(d))
        self.cue("month")
        bar = Rectangle(width=0.01, height=0.25, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to(LEFT * 5.6 + UP * 0.9, aligned_edge=LEFT)
        ml = label("one month", 26, ACCENT).move_to(LEFT * 3.6 + UP * 1.3)
        self.play(FadeIn(ml), bar.animate.stretch_to_fit_width(4).move_to(LEFT * 5.6 + UP * 0.9, aligned_edge=LEFT), run_time=1.5)
        self.cue("water")
        drop = VGroup(Circle(radius=0.3, stroke_width=0, fill_color=BLUE_C, fill_opacity=1),
                      Triangle(stroke_width=0, fill_color=BLUE_C, fill_opacity=1).scale(0.33).shift(UP * 0.3)).move_to(f.get_right() + RIGHT * 1.4 + DOWN * 0.1)
        cross = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_C, 8).scale(0.4).move_to(drop)
        self.play(FadeIn(drop), Create(cross))
        self.cue("seventy")
        surv = crowd(7, RED_C, 0.35, buff=0.06).next_to(f, LEFT, buff=0.3).shift(DOWN * 0.2)
        sl = label("about 70", 28, INK).next_to(surv, UP, buff=0.12)
        self.play(FadeIn(surv), FadeIn(sl))
        self.cue("escaped")
        self.play(VGroup(surv, sl).animate.shift(LEFT * 2.6 + UP * 0.2), run_time=1.2)
        self.finish()


class Terrain(TimedScene):
    def construct(self):
        q = label("Why so hard to conquer?", 36, INK, BOLD).to_edge(UP, buff=0.4)
        self.play(FadeIn(q))
        self.cue("ridges")
        slope = Polygon([-5.5, -2.3, 0], [3.5, 2.2, 0], [5.5, 2.2, 0], [5.5, -2.3, 0], stroke_color=MUTED, stroke_width=3,
                        fill_color="#22324A", fill_opacity=1)
        path = DashedLine([-4.8, -1.8, 0], [3.2, 2.0, 0], color=ACCENT, dash_length=0.15)
        self.play(FadeIn(slope), Create(path))
        self.cue("cannons")
        c = cannon(1.0).move_to([-4.2, -1.3, 0])
        men = crowd(3, BLUE_C, 0.45, buff=0.08).next_to(c, LEFT, buff=0.05)
        self.play(FadeIn(c), FadeIn(men))
        grp = VGroup(c, men)
        self.play(grp.animate.shift(RIGHT * 1.0 + UP * 0.5), run_time=1.0)
        self.play(grp.animate.shift(LEFT * 0.4 + DOWN * 0.2), run_time=0.5)
        self.cue("lowlands")
        swamp = Rectangle(width=12, height=1.2, stroke_width=0, fill_color="#3D7A4A", fill_opacity=0.9).move_to(DOWN * 1.9)
        ll = label("the lowlands", 28, INK).move_to(swamp)
        tents = crowd(6, BLUE_C, 0.5, buff=0.35).move_to(DOWN * 0.7)
        self.play(FadeOut(VGroup(slope, path, grp)), FadeIn(swamp), FadeIn(ll), FadeIn(tents), run_time=0.8)
        self.cue("malaria")
        mz = VGroup(*[mosquito(1.6).move_to([x, y, 0]) for x, y in [(-3, 1.6), (-0.5, 2.2), (2.2, 1.4), (3.8, 2.0)]])
        ml = pill("MALARIA", RED_C, 34, INK).move_to(UP * 2.6 + RIGHT * 0.6)
        self.play(FadeOut(q), LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in mz], lag_ratio=0.15), FadeIn(ml))
        self.cue("invading")
        self.play(*[t.animate.set_color(MUTED).set_opacity(0.6) for t in tents[::2]],
                  *[m.animate.shift(DOWN * 0.4 + RIGHT * 0.2) for m in mz], run_time=1.2)
        self.finish()


class Ochterlony(TimedScene):
    def construct(self):
        oc = card([("David Ochterlony", 32, BLUE_C, BOLD), ("British general", 26, MUTED, NORMAL)], 3.6, BLUE_C).move_to(LEFT * 3.6 + UP * 2.3)
        self.play(FadeIn(oc, shift=RIGHT * 0.3))
        self.cue("slowly")
        steps = VGroup(*[peak(1.4, 1.0 + i * 0.35, PANEL, False).move_to([-4 + i * 1.6, -1.6 + (1.0 + i * 0.35) / 2, 0]) for i in range(5)])
        self.play(FadeIn(steps))
        flag = VGroup(Line(ORIGIN, UP * 0.7, color=INK, stroke_width=3),
                      Rectangle(width=0.4, height=0.25, stroke_width=0, fill_color=BLUE_C, fill_opacity=1).shift(UP * 0.57 + RIGHT * 0.2))
        flag.move_to(steps[0][0].get_vertices()[2] + UP * 0.35)
        self.play(FadeIn(flag))
        for s in steps[1:3]:
            self.play(flag.animate.move_to(s[0].get_vertices()[2] + UP * 0.35), run_time=0.7)
        self.cue("May")
        m = pill("May 1815: the west withdraws", ACCENT, 26).move_to(RIGHT * 2.6 + UP * 3.0)
        self.play(FadeIn(m))
        self.cue("Kathmandu")
        for s in steps[3:]:
            self.play(flag.animate.move_to(s[0].get_vertices()[2] + UP * 0.35), run_time=0.7)
        self.cue("Makwanpur")
        mk = pill("1816: Makwanpur", RED_C, 26, INK).next_to(m, DOWN, buff=0.2)
        self.play(FadeIn(mk))
        self.cue("peace")
        pz = title("PEACE TALKS", 64, INK).move_to(DOWN * 2.1 + RIGHT * 2.3)
        self.play(FadeIn(pz, scale=1.2))
        self.finish()


class Sugauli(TimedScene):
    def construct(self):
        doc = document(["Treaty of Sugauli", "March 1816"], 3.4, 28).scale(0.8).move_to(LEFT * 2.4 + UP * 2.6)
        self.play(FadeIn(doc, shift=UP * 0.3))
        self.cue("Sikkim")
        kw = dict(cx=83.2, cy=28.4, k=0.55, off=DOWN * 0.5)
        nep = region(NEPAL, ACCENT, 0.85, **kw)
        sk = region(SIKKIM, ACCENT, 0.85, **kw)
        w = region(WEST, ACCENT, 0.85, **kw)
        ter = region(TERAI, "#3D7A4A", 0.95, **kw)
        self.add(nep, sk, w, ter)
        self.play(FadeIn(VGroup(nep, sk, w, ter)), run_time=0.6)
        self.play(sk.animate.set_fill(RED_C, 0.35))
        self.cue("Kumaon")
        self.play(w.animate.set_fill(RED_C, 0.35))
        self.cue("Terai")
        self.play(ter.animate.set_fill(RED_C, 0.35))
        lost = label("given up", 30, RED_C, BOLD).move_to(LEFT * 3.0 + DOWN * 1.5)
        self.play(FadeIn(lost))
        self.cue("permanent")
        res = card([("British Resident", 28, BLUE_C, BOLD), ("in Kathmandu", 26, MUTED, NORMAL)], 3.0, BLUE_C).move_to(RIGHT * 2.4 + UP * 2.6)
        pin = Star(5, outer_radius=0.18, color=BLUE_C, fill_opacity=1).move_to(proj([(85.3, 27.7)], **kw)[0]).set_z_index(5)
        self.play(FadeIn(res), FadeIn(pin, scale=2))
        self.cue("shrank")
        self.play(FadeOut(sk), FadeOut(w), FadeOut(ter), FadeOut(lost), nep.animate.set_stroke(GREEN_C, 5))
        tl = label("roughly today's borders", 28, GREEN_C).move_to(RIGHT * 1.6 + DOWN * 1.9)
        self.play(FadeIn(tl))
        self.finish()


class Resident(TimedScene):
    def construct(self):
        house = VGroup(Rectangle(width=3.0, height=1.6, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1),
                       Polygon([-1.8, 0.8, 0], [1.8, 0.8, 0], [0, 1.7, 0], stroke_color=INK, stroke_width=3, fill_color="#5B4A3A", fill_opacity=1))
        house.move_to(LEFT * 3.4 + DOWN * 0.6)
        self.play(FadeIn(house))
        self.cue("Edward")
        eg = card([("Edward Gardner", 30, BLUE_C, BOLD), ("first Resident", 26, MUTED, NORMAL)], 3.2, BLUE_C).next_to(house, UP, buff=0.3)
        self.play(FadeIn(eg))
        self.cue("eye")
        eye = VGroup(Ellipse(width=1.4, height=0.7, stroke_color=INK, stroke_width=4),
                     Circle(radius=0.22, stroke_width=0, fill_color=BLUE_C, fill_opacity=1)).move_to(RIGHT * 2.8 + UP * 1.6)
        court = label("Nepali court", 28, ACCENT).next_to(eye, DOWN, buff=0.3)
        self.play(FadeIn(eye, scale=0.5), FadeIn(court))
        self.cue("relations")
        rel = pill("formal relations: 1816", ACCENT, 28).move_to(RIGHT * 2.8 + UP * 0.2)
        self.play(FadeIn(rel))
        self.cue("December")
        back = card([("December 1816", 28, GREEN_C, BOLD), ("Rapti to Koshi lowlands returned", 24, INK, NORMAL)], 3.6, GREEN_C).move_to(RIGHT * 2.8 + DOWN * 1.2)
        self.play(FadeIn(back, shift=UP * 0.2))
        self.finish()


class Question(TimedScene):
    def construct(self):
        q = title("WHY STOP?", 100, ACCENT).move_to(UP * 2.2)
        self.play(FadeIn(q, scale=1.3))
        self.cue("cost")
        sc = scales(0.25).move_to(DOWN * 0.6)
        lpan = coin_stack(6, RED_C, 0.7).move_to(sc[2].get_start() + DOWN * 0.5)
        rpan = coin_stack(2, GREEN_C, 0.7).move_to(sc[2].get_end() + DOWN * 0.3)
        ll = label("cost of ruling", 26, RED_C).next_to(lpan, DOWN, buff=0.2)
        rl = label("what it's worth", 26, GREEN_C).next_to(rpan, DOWN, buff=0.4)
        self.play(FadeIn(sc), FadeIn(lpan), FadeIn(rpan), FadeIn(ll), FadeIn(rl))
        self.cue("worth")
        self.play(Indicate(lpan, color=RED_C), Indicate(ll, color=RED_C))
        self.cue("without")
        self.play(FadeOut(VGroup(sc, lpan, rpan, ll, rl)))
        w = label("what Britain wanted:", 32, MUTED).move_to(UP * 0.8)
        box = card([("?", 60, ACCENT, BOLD)], 2.0).next_to(w, DOWN, buff=0.3)
        self.play(FadeIn(w), FadeIn(box, scale=0.7))
        self.finish()


class Soldiers(TimedScene):
    def construct(self):
        s = title("SOLDIERS", 100, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(s, scale=1.2))
        self.cue("impressed")
        nep = crowd(6, ACCENT, 0.8, cols=3, buff=0.2).move_to(LEFT * 3 + DOWN * 0.8)
        br = person(BLUE_C, 1.1).move_to(RIGHT * 3 + DOWN * 0.8)
        self.play(FadeIn(nep), FadeIn(br))
        self.cue("recruiting")
        arr = Arrow(LEFT * 1.2, RIGHT * 1.2, color=ACCENT, stroke_width=8).move_to(DOWN * 0.8)
        y = pill("1815", ACCENT, 28).next_to(arr, UP, buff=0.2)
        self.play(GrowArrow(arr), FadeIn(y))
        self.play(nep[0].animate.move_to(RIGHT * 1.9 + DOWN * 0.8), run_time=0.8)
        self.cue("Gurkhas")
        gk = title("GURKHAS", 80, ACCENT).move_to(DOWN * 2.3 + LEFT * 0.0)
        self.play(FadeIn(gk, scale=1.3))
        self.cue("ever")
        since = label("in the British Army ever since", 28, MUTED).next_to(s, DOWN, buff=0.2)
        self.play(FadeIn(since))
        self.finish()


class Gurkhas(TimedScene):
    def construct(self):
        doc = document(["Malaun terms, 1815", "Nepali troops free to", "enter British service"], 3.8, 24, ACCENT).move_to(LEFT * 3.4 + UP * 0.6)
        self.play(FadeIn(doc, shift=UP * 0.3))
        self.cue("1948")
        regs = VGroup(*[RoundedRectangle(corner_radius=0.1, width=1.0, height=1.3, stroke_color=INK, stroke_width=3,
                                         fill_color=c, fill_opacity=0.9) for c in (ACCENT, GREEN_C, BLUE_C, PURPLE_C)]).arrange(RIGHT, buff=0.2)
        regs.move_to(RIGHT * 2.6 + UP * 1.2)
        rl = label("4 regiments · 1948", 28, INK).next_to(regs, DOWN, buff=0.2)
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in regs], lag_ratio=0.15), FadeIn(rl))
        self.cue("Brigade")
        bg = pill("Brigade of Gurkhas", ACCENT, 30).next_to(rl, DOWN, buff=0.3)
        self.play(FadeIn(bg))
        self.cue("compete")
        young = crowd(8, INK, 0.5, buff=0.15).move_to(DOWN * 2.1)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in young], lag_ratio=0.1))
        self.play(Indicate(young[3], color=ACCENT))
        self.finish()


class Buffer(TimedScene):
    def construct(self):
        tib = Rectangle(width=12, height=1.5, stroke_width=0, fill_color=RED_C, fill_opacity=0.25).move_to(UP * 2.6)
        tl = label("Tibet · Chinese empire", 30, RED_C, BOLD).move_to(tib)
        ind = Rectangle(width=12, height=1.3, stroke_width=0, fill_color=BLUE_C, fill_opacity=0.25).move_to(DOWN * 2.0)
        il = label("British India", 30, BLUE_C, BOLD).move_to(ind)
        self.play(FadeIn(tib), FadeIn(tl), FadeIn(ind), FadeIn(il))
        self.cue("trade")
        nep = Rectangle(width=12, height=1.6, stroke_width=0, fill_color=ACCENT, fill_opacity=0.2).move_to(UP * 0.3)
        nl = label("Nepal", 30, ACCENT, BOLD).move_to(LEFT * 3.9 + UP * 0.3)
        route = DashedLine(DOWN * 1.4 + RIGHT * 1.5, UP * 2.0 + RIGHT * 1.5, color=ACCENT, dash_length=0.15)
        track = Line(DOWN * 1.4 + RIGHT * 1.5, UP * 2.0 + RIGHT * 1.5)
        cr = crate(0.45).move_to(track.get_start())
        self.play(FadeIn(nep), FadeIn(nl), Create(route))
        self.play(MoveAlongPath(cr, track), run_time=1.5)
        self.cue("wall")
        mts = range_([(-2.4, 1.3, 1.2), (-1.0, 1.4, 1.4), (0.3, 1.2, 1.1), (2.7, 1.3, 1.3), (3.9, 1.1, 1.0)], y=-0.4)
        self.play(FadeOut(cr), FadeIn(mts, shift=UP * 0.3))
        self.cue("gourd")
        g = gourd(0.6).move_to(LEFT * 3.9 + DOWN * 0.5)
        self.play(FadeIn(g, scale=0.4), nl.animate.shift(UP * 0.35))
        self.cue("useful")
        self.play(Indicate(tib, color=RED_C), Indicate(ind, color=BLUE_C), Flash(g.get_center(), color=GREEN_C))
        self.finish()


class Rebellion(TimedScene):
    def construct(self):
        y = year_title("1857", 90, INK)
        self.play(FadeIn(y))
        self.cue("uprising")
        up = pill("uprising against Company rule", RED_C, 28, INK).next_to(y, DOWN, buff=0.25)
        self.play(FadeIn(up))
        self.cue("Jang")
        jb = card([("Jang Bahadur Rana", 30, ACCENT, BOLD), ("prime minister of Nepal", 26, MUTED, NORMAL)], 3.6).move_to(LEFT * 3.6 + DOWN * 0.4)
        self.play(FadeIn(jb, shift=RIGHT * 0.3))
        self.cue("troops")
        tr = crowd(6, ACCENT, 0.45, cols=6, buff=0.1).move_to(RIGHT * 1.5 + DOWN * 0.4)
        self.play(FadeIn(tr), tr.animate.shift(RIGHT * 1.2))
        self.cue("1860")
        self.play(FadeOut(tr), FadeOut(up))
        kw = dict(cx=84.1, cy=28.2, k=0.9, off=RIGHT * 2.2 + DOWN * 0.6)
        nep = region(NEPAL, ACCENT, 0.7, **kw)
        nm = Polygon(*proj([(80.06, 28.6), (81.0, 28.3), (82.0, 27.7), (83.3, 27.35), (83.3, 27.0), (82.0, 27.35), (81.0, 27.95), (80.06, 28.25)], **kw),
                     stroke_color=INK, stroke_width=3, fill_color=GREEN_C, fill_opacity=0.95)
        nep.scale(0.8, about_point=RIGHT * 2.2 + DOWN * 0.6); nm.scale(0.8, about_point=RIGHT * 2.2 + DOWN * 0.6)
        y2 = pill("1860", GREEN_C, 30, BG).next_to(nep, UP, buff=0.3)
        self.play(FadeIn(nep), FadeIn(y2))
        self.play(FadeIn(nm, shift=UP * 0.4))
        self.cue("Naya")
        nml = label("Naya Muluk: \"the new country\"", 28, GREEN_C).next_to(nep, DOWN, buff=0.35)
        self.play(FadeIn(nml))
        self.finish()


class Myth(TimedScene):
    def construct(self):
        q = title("NEVER COLONIZED?", 84, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(q, scale=1.2))
        self.cue("true")
        ok = label("Britain never ruled it", 32, GREEN_C, BOLD).next_to(q, DOWN, buff=0.3)
        self.play(FadeIn(ok))
        self.cue("price")
        price = label("The price:", 30, RED_C, BOLD).move_to(LEFT * 3.9 + UP * 0.3, aligned_edge=LEFT)
        self.play(FadeIn(price))
        items = [("lost land", "land"), ("a British Resident", "Resident"), ("young men in British wars", "young")]
        rows = VGroup()
        for i, (t, cue) in enumerate(items):
            self.cue(cue)
            r = VGroup(Dot(color=RED_C, radius=0.09), label(t, 30, INK)).arrange(RIGHT, buff=0.25)
            r.move_to(LEFT * 3.9 + DOWN * (0.5 + i * 0.7), aligned_edge=LEFT)
            rows.add(r)
            self.play(FadeIn(r, shift=RIGHT * 0.2))
        self.cue("protectorate")
        pr = stamp("PROTECTORATE?", ACCENT, 44, -0.1).move_to(RIGHT * 2.6 + DOWN * 1.0)
        self.play(FadeIn(pr, scale=1.4))
        self.finish()


class Treaty(TimedScene):
    def construct(self):
        y = year_title("21 DECEMBER 1923", 76, INK)
        self.play(FadeIn(y))
        self.cue("Singha")
        hall = VGroup(Rectangle(width=6.0, height=1.6, stroke_color=INK, stroke_width=3, fill_color="#E9E2D3", fill_opacity=0.15),
                      *[Line(UP * 0.7, DOWN * 0.7, color=INK, stroke_width=4).shift(RIGHT * x) for x in np.linspace(-2.6, 2.6, 9)])
        hall.move_to(DOWN * 0.2)
        hl = label("Singha Durbar, Kathmandu", 28, MUTED).next_to(hall, DOWN, buff=0.2)
        self.play(FadeIn(hall), FadeIn(hl))
        self.cue("friendship")
        doc = document(["Treaty of Friendship", "Britain – Nepal"], 3.6, 28, GREEN_C).move_to(UP * 0.3).set_z_index(5)
        self.play(FadeOut(hall), FadeIn(doc, shift=UP * 0.3))
        self.cue("independence")
        i1 = pill("independence: internal", GREEN_C, 26, BG).move_to(LEFT * 3.4 + DOWN * 1.9)
        self.play(FadeIn(i1))
        self.cue("external")
        i2 = pill("and external", GREEN_C, 26, BG).move_to(RIGHT * 3.4 + DOWN * 1.9)
        self.play(FadeIn(i2))
        self.cue("plainly")
        self.play(Flash(doc.seal.get_center(), color=GREEN_C, flash_radius=0.8), Indicate(doc, color=GREEN_C, scale_factor=1.05))
        self.finish()


class Signatures(TimedScene):
    def construct(self):
        doc = document(["Treaty of Friendship", "1923"], 4.6, 30, GREEN_C).move_to(UP * 0.8)
        self.play(FadeIn(doc))
        self.cue("Chandra")
        a = card([("Chandra Shumsher Rana", 28, ACCENT, BOLD), ("for Nepal", 24, MUTED, NORMAL)], 3.6).move_to(LEFT * 3.4 + DOWN * 1.5)
        self.play(FadeIn(a, shift=UP * 0.2))
        self.cue("O'Connor")
        b = card([("Lt-Col. O'Connor", 28, BLUE_C, BOLD), ("for Britain", 24, MUTED, NORMAL)], 3.2, BLUE_C).move_to(RIGHT * 3.4 + DOWN * 1.5)
        self.play(FadeIn(b, shift=UP * 0.2))
        self.cue("1925")
        ln = pill("1925 · League of Nations", ACCENT, 28).to_edge(UP, buff=0.35)
        self.play(FadeIn(ln))
        self.cue("independent")
        st = stamp("INDEPENDENT", GREEN_C, 60, -0.1).move_to(doc).set_z_index(6)
        self.play(FadeIn(st, scale=1.4))
        self.finish()


class Callback(TimedScene):
    def construct(self):
        ground = Line(LEFT * 6 + DOWN * 1.5, RIGHT * 6 + DOWN * 1.5, color=MUTED, stroke_width=4)
        place = label("Nalapani, today", 32, MUTED).to_edge(UP, buff=0.4)
        self.play(Create(ground), FadeIn(place))
        self.cue("obelisks")
        o1 = obelisk(2.6).move_to(LEFT * 3.4 + DOWN * 0.1)
        o1.align_to(ground, DOWN).shift(UP * 0.12)
        o2 = obelisk(2.6).move_to(LEFT * 0.9).align_to(ground, DOWN).shift(UP * 0.12)
        self.play(FadeIn(o1, shift=UP * 0.3), FadeIn(o2, shift=UP * 0.3))
        self.cue("general")
        l1 = label("the British general", 26, BLUE_C).next_to(o1, UP, buff=0.2)
        self.play(FadeIn(l1))
        self.cue("enemy")
        self.play(o2.animate.set_fill(ACCENT, 1))
        self.cue("brave")
        insc = VGroup(label("\"our brave adversary", 28, ACCENT), label("Bul Buddur", 34, ACCENT, BOLD),
                      label("and his gallant men\"", 28, ACCENT)).arrange(DOWN, buff=0.08).next_to(o2, RIGHT, buff=0.25)
        if insc.get_right()[0] > 4.4:
            insc.shift(LEFT * (insc.get_right()[0] - 4.4))
        self.play(FadeIn(insc))
        self.cue("lost")
        self.play(FadeOut(VGroup(o1, o2, l1, insc, ground, place)))
        a = title("TOO COSTLY", 80, RED_C).move_to(UP * 1.3)
        self.play(FadeIn(a, scale=1.2))
        self.cue("useful")
        b = title("TOO USEFUL", 80, GREEN_C).next_to(a, DOWN, buff=0.3)
        self.play(FadeIn(b, scale=1.2))
        self.cue("own")
        n = title("NEPAL", 70, ACCENT).next_to(b, DOWN, buff=0.35)
        self.play(FadeIn(n, scale=1.3))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        head = label("Next time", 34, MUTED).to_edge(UP, buff=0.45)
        self.play(FadeIn(head))
        self.cue("moth")
        body = Ellipse(width=0.5, height=1.4, stroke_width=0, fill_color="#B8A58A", fill_opacity=1)
        wl = Ellipse(width=1.6, height=1.1, stroke_color=INK, stroke_width=2, fill_color="#8C7A62", fill_opacity=1).next_to(body, LEFT, buff=-0.2).rotate(0.3)
        wr = wl.copy().flip().next_to(body, RIGHT, buff=-0.2)
        moth = VGroup(wl, wr, body).move_to(UP * 0.4)
        self.play(FadeIn(moth, scale=0.5))
        self.cue("logbook")
        book = RoundedRectangle(corner_radius=0.08, width=4.2, height=2.6, stroke_color=MUTED, stroke_width=2,
                                fill_color="#E9E2D3", fill_opacity=1).move_to(UP * 0.4).set_z_index(-1)
        self.play(FadeIn(book))
        self.cue("bug")
        t = title("THE FIRST COMPUTER BUG", 64, ACCENT).move_to(DOWN * 2.0)
        self.play(FadeIn(t, scale=1.2))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: one huge mountain that stopped an empire. Max 3 big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.6 + DOWN * 0.4
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=0.06)
                        for r in np.linspace(1.2, 4.6, 10)]).move_to(c + UP * 0.6)
        self.add(glow)
        mt = Polygon(LEFT * 3.0, RIGHT * 3.0, UP * 5.2 + LEFT * 0.3, stroke_color=INK, stroke_width=6,
                     fill_color="#2A3B57", fill_opacity=1)
        top = mt.get_vertices()[2]
        snow = Polygon(top, top + DOWN * 1.5 + LEFT * 1.0, top + DOWN * 1.1 + LEFT * 0.2, top + DOWN * 1.6 + RIGHT * 0.5,
                       top + DOWN * 1.2 + RIGHT * 0.95, stroke_width=0, fill_color=INK, fill_opacity=1)
        m = VGroup(mt, snow).rotate(-0.06).move_to(c + UP * 0.1)
        self.add(m)
        # a red arrow (the empire) breaking against the mountain
        L, W, T = 2.6, 0.42, 0.95
        arr = Polygon([0, W / 2, 0], [L, W / 2, 0], [L, W * 1.35, 0], [L + T, 0, 0], [L, -W * 1.35, 0], [L, -W / 2, 0],
                      [0, -W / 2, 0], stroke_color=INK, stroke_width=4, fill_color=RED_C, fill_opacity=1)
        arr.rotate(0.62, about_point=ORIGIN).shift([-1.75, -3.55, 0])
        hit = arr.get_vertices()[3]
        burst = Star(8, outer_radius=0.75, inner_radius=0.32, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(hit + RIGHT * 0.15 + UP * 0.1)
        self.add(burst, arr)
        yr = Text("1814 · 1816", font=TITLE_FONT, font_size=50, color=BG, weight=TITLE_WEIGHT)
        p = RoundedRectangle(corner_radius=0.15, width=yr.width + 0.6, height=yr.height + 0.35,
                             stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yr.move_to(p))
        words = VGroup(Text("WHY NOT", font=TITLE_FONT, font_size=160, color=INK, weight=TITLE_WEIGHT),
                       Text("NEPAL?", font=TITLE_FONT, font_size=230, color=ACCENT, weight=TITLE_WEIGHT))
        words.arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.5)
        if left.width > 6.2:
            left.scale_to_fit_width(6.2).to_edge(LEFT, buff=0.5)
        self.add(left)
