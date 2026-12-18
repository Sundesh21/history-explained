from pipeline.style import *  # noqa: F401,F403

SAND = "#D9B97A"
SAND_D = "#B8975B"
SEA = "#1F5F8B"
SEA_L = "#4C8DB8"
GUM = "#F2D14B"
GUM_INK = "#3A3226"
STEEL = "#5A6478"
LASER = "#FF3B3B"
PAPER = "#EFE7D6"
PAPER_INK = "#2A2420"

CODE = "012345678905"  # a made-up but valid UPC-A number (check digit 5)
L_CODES = ["0001101", "0011001", "0010011", "0111101", "0100011",
           "0110001", "0101111", "0111011", "0110111", "0001011"]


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


def upc_bits(code=CODE):
    bits = "101"
    for d in code[:6]:
        bits += L_CODES[int(d)]
    bits += "01010"
    for d in code[6:]:
        bits += "".join("1" if b == "0" else "0" for b in L_CODES[int(d)])
    return bits + "101"


def barcode(w=4.0, h=2.4, code=CODE, color=BLACK, bg=WHITE, numbers=True, quiet=0.35):
    """A real UPC-A pattern for `code` (95 modules), guard bars taller, digits underneath."""
    bits = upc_bits(code)
    m = w / 95
    guards = set(range(0, 3)) | set(range(45, 50)) | set(range(92, 95))
    bars = VGroup()
    i = 0
    while i < 95:
        if bits[i] == "1":
            j = i
            while j < 95 and bits[j] == "1" and ((j in guards) == (i in guards)):
                j += 1
            hh = h if i in guards else h * 0.9
            bars.add(Rectangle(width=(j - i) * m, height=hh, stroke_width=0, fill_color=color, fill_opacity=1)
                     .move_to([-w / 2 + (i + j) / 2 * m, h / 2 - hh / 2, 0]))
            i = j
        else:
            i += 1
    k = w / 4.0
    back = Rectangle(width=w + 2 * quiet, height=h + (0.62 if numbers else 0.3) * k, stroke_width=0,
                     fill_color=bg, fill_opacity=1)
    back.align_to(bars, UP).shift(UP * 0.15 * k).set_x(bars.get_x())
    g = VGroup(back, bars)
    if numbers:
        ny = -h / 2 - 0.22 * k
        nums = VGroup(mono(code[0], 26, color), mono(" ".join(code[1:6]), 26, color),
                      mono(" ".join(code[6:11]), 26, color), mono(code[11], 26, color))
        for t in nums:
            t.scale(k)
        nums[0].move_to([-w / 2 - quiet * 0.55, ny, 0])
        nums[1].move_to([-w / 4 + m * 1, ny, 0])
        nums[2].move_to([w / 4 - m * 1, ny, 0])
        nums[3].move_to([w / 2 + quiet * 0.55, ny, 0])
        g.add(nums)
        g.nums = nums
    g.bars = bars
    g.back = back
    return g


def gum_pack(s=1.0, code=True):
    body = RoundedRectangle(corner_radius=0.12, width=3.6, height=1.5, stroke_color=GUM_INK, stroke_width=3,
                            fill_color=GUM, fill_opacity=1)
    stripe = Rectangle(width=3.6, height=0.32, stroke_width=0, fill_color="#E39B2D", fill_opacity=1).move_to(body).shift(UP * 0.38)
    name = Text("GUM", font=TITLE_FONT, font_size=48, color=GUM_INK).move_to(body).shift(LEFT * 0.75 + DOWN * 0.15)
    pk = Text("10 PACK", font=BODY_FONT, font_size=20, color=GUM_INK, weight=BOLD).next_to(name, DOWN, buff=0.04)
    g = VGroup(body, stripe, name, pk)
    if code:
        bc = barcode(1.3, 0.62, numbers=False, quiet=0.08).move_to(body).shift(RIGHT * 0.95 + DOWN * 0.18)
        g.add(bc)
        g.bc = bc
    return g.scale(s)


def scanner(w=5.0):
    top = RoundedRectangle(corner_radius=0.15, width=w, height=0.55, stroke_color=INK, stroke_width=3,
                           fill_color=STEEL, fill_opacity=1)
    glass = RoundedRectangle(corner_radius=0.06, width=w * 0.42, height=0.28, stroke_width=0,
                             fill_color="#0A101C", fill_opacity=1).move_to(top)
    front = Polygon([-w / 2, 0, 0], [w / 2, 0, 0], [w / 2 - 0.3, -1.1, 0], [-w / 2 + 0.3, -1.1, 0],
                    stroke_width=0, fill_color="#434C5E", fill_opacity=1).next_to(top, DOWN, buff=0)
    g = VGroup(front, top, glass)
    g.glass = glass
    return g


def till(text="0.00", color=GREEN_C):
    box = RoundedRectangle(corner_radius=0.12, width=2.8, height=1.1, stroke_color=MUTED, stroke_width=3,
                           fill_color="#0A101C", fill_opacity=1)
    return VGroup(box, mono(text, 64, color).move_to(box))


def wave_band(y=0.0, w=14.5, amp=0.12, color=SEA, h=1.2, phase=0.0):
    xs = np.linspace(-w / 2, w / 2, 60)
    top = [[x, y + amp * np.sin(x * 1.6 + phase), 0] for x in xs]
    pts = top + [[w / 2, y - h, 0], [-w / 2, y - h, 0]]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=1)


def beach():
    sky = Rectangle(width=14.6, height=3.2, stroke_width=0, fill_color="#16304F", fill_opacity=1).move_to(UP * 2.5)
    sea = Rectangle(width=14.6, height=1.3, stroke_width=0, fill_color=SEA, fill_opacity=1).move_to(UP * 0.4)
    foam = wave_band(-0.25, amp=0.08, color=SEA_L, h=0.25)
    sand = Rectangle(width=14.6, height=4.6, stroke_width=0, fill_color=SAND, fill_opacity=1).move_to(DOWN * 2.6)
    sun = Circle(radius=0.55, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to(RIGHT * 4.6 + UP * 2.4)
    return VGroup(sky, sun, sea, foam, sand)


def groove(p0, p1, w=0.22):
    """A finger mark in the sand: a dot or a dash pressed into it."""
    p0, p1 = np.array(p0, dtype=float), np.array(p1, dtype=float)
    ln = np.linalg.norm(p1 - p0)
    if ln < 0.05:
        m = Circle(radius=w * 0.7, stroke_color="#8C6A35", stroke_width=2, fill_color=SAND_D, fill_opacity=1)
    else:
        m = RoundedRectangle(corner_radius=w * 0.6, width=ln + w * 1.2, height=w * 1.2, stroke_color="#8C6A35",
                             stroke_width=2, fill_color=SAND_D, fill_opacity=1)
    return m.move_to((p0 + p1) / 2)


def bullseye(r=1.6, n=6, color=BLACK, bg=WHITE, seed=2):
    rng = np.random.default_rng(seed)
    g = VGroup(Circle(radius=r + 0.15, stroke_width=0, fill_color=bg, fill_opacity=1))
    rad = r
    while rad > 0.12:
        wdt = rng.choice([0.06, 0.13]) * r / 1.6
        g.add(Annulus(inner_radius=max(rad - wdt, 0.0), outer_radius=rad, stroke_width=0, fill_color=color, fill_opacity=1))
        rad -= wdt + rng.choice([0.07, 0.13]) * r / 1.6
    return g


def doc(lines, w=3.6, h=4.4, color=PAPER):
    p = Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1)
    t = VGroup(*[Text(s, font=BODY_FONT, font_size=sz, color=PAPER_INK, weight=wt) for s, sz, wt in lines]).arrange(DOWN, buff=0.18)
    fit(t, w - 0.4).move_to(p).align_to(p, UP).shift(DOWN * 0.35)
    g = VGroup(p, t)
    g.p = p
    return g


def bulb(s=1.0, on=True):
    col = ACCENT if on else "#3A4458"
    g = VGroup()
    if on:
        g.add(*[Circle(radius=.45 + i * .15, stroke_width=0, fill_color=ACCENT, fill_opacity=.1) for i in range(3)])
    g.add(Circle(radius=.36, stroke_width=0, fill_color=col, fill_opacity=1),
          RoundedRectangle(corner_radius=.04, width=.3, height=.25, stroke_width=0, fill_color=MUTED, fill_opacity=1).shift(DOWN * .42))
    return g.scale(s)


def tube(s=1.0):
    glass = RoundedRectangle(corner_radius=0.35, width=0.8, height=1.8, stroke_color=INK, stroke_width=3,
                             fill_color="#22324F", fill_opacity=1)
    base = Rectangle(width=0.8, height=0.4, stroke_width=0, fill_color=MUTED, fill_opacity=1).next_to(glass, DOWN, buff=0)
    pins = VGroup(*[Line(UP * 0, DOWN * 0.25, stroke_width=4, color=MUTED).move_to(base.get_bottom() + DOWN * 0.12 + RIGHT * x) for x in (-0.2, 0, 0.2)])
    grid = VGroup(*[Line(LEFT * 0.25, RIGHT * 0.25, stroke_width=2, color=MUTED).move_to(glass).shift(UP * y) for y in (-0.3, 0, 0.3)])
    return VGroup(glass, grid, base, pins).scale(s)


def wagon(color="#7A3B2E", w=4.4):
    body = Rectangle(width=w, height=1.6, stroke_color=INK, stroke_width=2, fill_color=color, fill_opacity=1)
    ribs = VGroup(*[Line(UP * 0.8, DOWN * 0.8, stroke_width=2, color="#5C2B21").move_to(body).shift(RIGHT * x) for x in np.linspace(-w / 2 + 0.4, w / 2 - 0.4, 8)])
    wheels = VGroup(*[Circle(radius=0.3, stroke_color=INK, stroke_width=3, fill_color="#20252F", fill_opacity=1).next_to(body, DOWN, buff=-0.1).shift(RIGHT * x) for x in (-w / 2 + 0.7, -w / 2 + 1.4, w / 2 - 1.4, w / 2 - 0.7)])
    cols = [RED_C, BLUE_C, INK, RED_C, "#2A2F3A", BLUE_C, INK, "#2A2F3A", RED_C, BLUE_C]
    lab = VGroup(*[Rectangle(width=0.6, height=0.1, stroke_width=0, fill_color=c, fill_opacity=1) for c in cols]).arrange(DOWN, buff=0.03)
    lab.move_to(body).shift(RIGHT * 0.2)
    g = VGroup(body, ribs, wheels, lab)
    g.lab = lab
    return g


def press(s=1.0):
    r1 = Circle(radius=0.6, stroke_color=INK, stroke_width=4, fill_color=STEEL, fill_opacity=1).shift(UP * 0.62)
    r2 = Circle(radius=0.6, stroke_color=INK, stroke_width=4, fill_color=STEEL, fill_opacity=1).shift(DOWN * 0.62)
    ax = VGroup(Dot(r1.get_center(), color=INK), Dot(r2.get_center(), color=INK))
    return VGroup(r1, r2, ax).scale(s)


def store(w=6.4, h=2.6):
    wall = Rectangle(width=w, height=h, stroke_width=0, fill_color="#434C5E", fill_opacity=1)
    sign = Rectangle(width=w, height=0.6, stroke_width=0, fill_color=RED_C, fill_opacity=1).next_to(wall, UP, buff=0)
    st = Text("SUPERMARKET", font=TITLE_FONT, font_size=40, color=INK).move_to(sign)
    door = Rectangle(width=1.3, height=1.6, stroke_color=INK, stroke_width=3, fill_color=SEA_L, fill_opacity=.6).move_to(wall).align_to(wall, DOWN)
    wins = VGroup(*[Rectangle(width=1.5, height=1.0, stroke_color=INK, stroke_width=3, fill_color=ACCENT, fill_opacity=.5).move_to(wall).shift(RIGHT * x + UP * 0.35) for x in (-2.2, 2.2)])
    return VGroup(wall, sign, st, door, wins)


def laser_beam(a, b, width=6):
    return VGroup(Line(a, b, color=LASER, stroke_width=width * 3, stroke_opacity=0.25),
                  Line(a, b, color=LASER, stroke_width=width))


def morse_row(pattern, x0, y, unit=0.45, w=0.22):
    """pattern like '.-' ; returns list of (start, end) points for grooves."""
    segs, x = [], x0
    for c in pattern:
        if c == ".":
            segs.append(([x, y, 0], [x + 0.001, y, 0]))
            x += unit
        elif c == "-":
            segs.append(([x, y, 0], [x + unit * 1.6, y, 0]))
            x += unit * 2.6
        else:
            x += unit
    return segs


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        d = head("JUNE 26, 1974", 84, ACCENT)
        self.play(AddTextLetterByLetter(d), run_time=1.1)
        self.cue("Troy")
        pl = pill("TROY, OHIO  ·  8 A.M.", PANEL, 30, INK).next_to(d, DOWN, buff=0.25)
        self.play(FadeIn(pl, shift=DOWN * 0.2))
        self.cue("Marsh")
        sc = scanner(6.0).move_to(DOWN * 1.3)
        self.play(FadeIn(sc, shift=UP * 0.3))
        self.cue("Juicy")
        g = gum_pack(1.0).move_to(LEFT * 5.2 + DOWN * 0.15)
        self.play(FadeIn(g, shift=RIGHT * 0.5))
        self.cue("slides")
        self.play(g.animate.move_to(RIGHT * 0.2 + DOWN * 0.15), run_time=1.2, rate_func=smooth)
        self.cue("red")
        beams = VGroup(*[laser_beam(sc.glass.get_center() + RIGHT * x * 0.6, g.bc.get_center() + RIGHT * x * 0.35, 4) for x in (-1, 0, 1)])
        self.play(FadeIn(beams), run_time=0.2)
        for _ in range(3):
            self.play(beams.animate.set_opacity(0.2), run_time=0.12)
            self.play(beams.animate.set_opacity(1), run_time=0.12)
        self.cue("Beep")
        bp = title("BEEP!", 90, GREEN_C).move_to(RIGHT * 3.3 + UP * 1.0)
        self.play(FadeOut(beams), FadeIn(bp, scale=1.6), run_time=0.35)
        self.cue("Sixty-seven")
        t = till("$0.67").scale(0.9).move_to(LEFT * 3.0 + UP * 0.95)
        self.play(FadeIn(t, scale=1.2), FadeOut(bp), run_time=0.5)
        self.cue("Nobody")
        hand = VGroup(*[RoundedRectangle(corner_radius=.08, width=.5, height=.4, stroke_color=MUTED, stroke_width=2,
                                         fill_color=PANEL, fill_opacity=1) for _ in range(6)]).arrange_in_grid(2, 3, buff=.08)
        hand.next_to(t, RIGHT, buff=0.4)
        self.play(FadeIn(hand), run_time=0.3)
        self.play(FadeIn(cross(2.0).move_to(hand)), run_time=0.4)
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        t = title("THE FIRST SCAN", 110, ACCENT).move_to(UP * 2.4)
        self.play(FadeIn(t, scale=1.3), run_time=0.6)
        bc = barcode(5.0, 2.4).move_to(DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in [bc.back, *bc.bars]], lag_ratio=0.02), run_time=1.2)
        self.play(FadeIn(bc.nums), run_time=0.3)
        self.cue("twenty-six")
        tl = VGroup(title("1948", 72, MUTED), Arrow(LEFT, RIGHT * 1.2, color=ACCENT), title("1974", 72, ACCENT)).arrange(RIGHT, buff=0.3)
        tl.move_to(UP * 2.4)
        self.play(FadeOut(t), FadeIn(tl))
        self.cue("beach")
        self.play(FadeOut(bc), run_time=0.4)
        b = beach().scale(0.5).move_to(DOWN * 0.3)
        frame = RoundedRectangle(corner_radius=0.15, width=b.width, height=b.height, stroke_color=INK, stroke_width=4).move_to(b)
        self.play(FadeIn(b), Create(frame))
        p = person(INK, 0.9).move_to(b.get_center() + DOWN * 0.55 + LEFT * 0.6)
        self.play(FadeIn(p, shift=DOWN * 0.2))
        self.cue("go back")
        self.play(FadeOut(VGroup(b, frame, p, tl)), run_time=0.5)
        ph = title("PHILADELPHIA", 96, INK).move_to(UP * 0.5)
        yr = title("1948", 120, ACCENT).next_to(ph, DOWN, buff=0.3)
        self.play(FadeIn(ph, shift=UP * 0.2))
        self.cue("1948")
        self.play(FadeIn(yr, scale=1.4), run_time=0.5)
        self.finish()


class Problem(TimedScene):
    def construct(self):
        t = head("DREXEL INSTITUTE OF TECHNOLOGY", 64, MUTED)
        self.play(FadeIn(t))
        self.cue("Bernard")
        s = VGroup(person(BLUE_C, 1.6), label("Bernard Silver", 30, BLUE_C, BOLD)).arrange(DOWN, buff=0.2).move_to(LEFT * 3.6 + DOWN * 0.4)
        self.play(FadeIn(s, shift=UP * 0.2))
        self.cue("supermarket")
        boss = VGroup(person(ACCENT, 1.8), label("supermarket boss", 28, ACCENT, BOLD)).arrange(DOWN, buff=0.2).move_to(RIGHT * 0.6 + DOWN * 0.3)
        dean = VGroup(person(INK, 1.8), label("dean", 28, INK, BOLD)).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.4 + DOWN * 0.3)
        self.play(FadeIn(boss), FadeIn(dean))
        self.cue("machine")
        bub = card([("a machine that reads", 28, INK, BOLD), ("what shoppers buy", 28, INK, BOLD)], 3.6).move_to(RIGHT * 1.6 + UP * 1.75)
        fit(bub, 4.2)
        self.play(FadeIn(bub, shift=UP * 0.2))
        self.play(Indicate(s[0], color=BLUE_C), run_time=0.6)
        self.cue("said no")
        no = title("NO.", 90, RED_C).move_to(RIGHT * 3.4 + UP * 1.75)
        self.play(FadeOut(bub), FadeIn(no, scale=1.5), run_time=0.4)
        self.cue("Silver told")
        self.play(FadeOut(VGroup(boss, dean, no)), s.animate.move_to(LEFT * 1.8 + DOWN * 0.4))
        self.cue("Woodland")
        w = VGroup(person(GREEN_C, 1.6), label("Joe Woodland", 30, GREEN_C, BOLD)).arrange(DOWN, buff=0.2).move_to(RIGHT * 1.8 + DOWN * 0.4)
        ar = Arrow(s[0].get_right(), w[0].get_left(), color=ACCENT, buff=0.3)
        self.play(FadeIn(w, shift=LEFT * 0.3), GrowArrow(ar))
        self.finish()


class Checkout(TimedScene):
    def construct(self):
        t = head("THE OLD CHECKOUT", 72, ACCENT)
        self.play(FadeIn(t))
        self.cue("calculator")
        keys = VGroup(*[RoundedRectangle(corner_radius=.08, width=.65, height=.5, stroke_color=MUTED, stroke_width=2,
                                         fill_color=PANEL, fill_opacity=1) for _ in range(12)]).arrange_in_grid(4, 3, buff=.1)
        nums = VGroup(*[label(str(d), 26, INK, BOLD).move_to(k) for d, k in zip([7, 8, 9, 4, 5, 6, 1, 2, 3, 0, ".", "+"], keys)])
        reg = VGroup(keys, nums).move_to(LEFT * 2.6 + DOWN * 0.4)
        disp = till("0.00").scale(0.7).next_to(reg, UP, buff=0.3)
        self.play(FadeIn(reg), FadeIn(disp))
        self.cue("price sticker")
        tag = VGroup(RoundedRectangle(corner_radius=.1, width=1.8, height=0.9, stroke_width=0, fill_color=ACCENT, fill_opacity=1),
                     label("29¢", 40, BG, BOLD)).move_to(RIGHT * 2.6 + UP * 0.6)
        tag[1].move_to(tag[0])
        can = VGroup(RoundedRectangle(corner_radius=.15, width=1.8, height=2.2, stroke_color=INK, stroke_width=3, fill_color=RED_C, fill_opacity=1)).move_to(RIGHT * 2.6 + DOWN * 0.6)
        self.play(FadeIn(can), FadeIn(tag, shift=DOWN * 0.2))
        self.cue("typed")
        for k in (nums[7], nums[11 - 2]):
            self.play(Indicate(k, color=ACCENT), run_time=0.3)
        d2 = till("0.29").scale(0.7).move_to(disp)
        self.play(Transform(disp, d2), run_time=0.3)
        self.cue("mistake")
        d3 = till("2.90", RED_C).scale(0.7).move_to(disp)
        self.play(Transform(disp, d3), run_time=0.3)
        self.play(Wiggle(disp), run_time=0.6)
        self.cue("queue")
        self.play(FadeOut(VGroup(can, tag)))
        q = VGroup(*[person(c, 1.0) for c in [INK, MUTED, INK, MUTED, INK]]).arrange(RIGHT, buff=0.25).move_to(RIGHT * 2.4 + DOWN * 0.4)
        self.play(LaggedStart(*[FadeIn(p, shift=LEFT * 0.4) for p in q], lag_ratio=0.2), run_time=1.2)
        self.finish()


class Ink(TimedScene):
    def construct(self):
        t = head("IDEA ONE: GLOWING INK", 72, PURPLE_C)
        self.play(FadeIn(t))
        self.cue("glows")
        lamp = VGroup(RoundedRectangle(corner_radius=.1, width=1.6, height=0.5, stroke_width=0, fill_color=PURPLE_C, fill_opacity=1),
                      label("UV", 26, BG, BOLD)).move_to(LEFT * 2.8 + UP * 1.3)
        lamp[1].move_to(lamp[0])
        mark = VGroup(*[Rectangle(width=w, height=1.2, stroke_width=0, fill_color=PURPLE_C, fill_opacity=1) for w in (0.1, 0.25, 0.1, 0.1, 0.25)]).arrange(RIGHT, buff=0.15)
        mark.move_to(LEFT * 2.8 + DOWN * 0.6)
        rays = VGroup(*[Line(lamp.get_bottom(), mark.get_top() + RIGHT * x, color=PURPLE_C, stroke_width=3, stroke_opacity=0.5) for x in (-0.6, 0, 0.6)])
        self.play(FadeIn(lamp), Create(rays), FadeIn(mark))
        self.cue("faded")
        self.play(mark.animate.set_opacity(0.15), run_time=1.0)
        self.cue("expensive")
        ex = pill("$$$", RED_C, 40, INK).next_to(mark, DOWN, buff=0.3)
        self.play(FadeIn(ex, scale=1.4), run_time=0.4)
        self.cue("convinced")
        self.play(FadeOut(VGroup(lamp, rays, mark, ex)), FadeOut(t))
        w = VGroup(person(GREEN_C, 1.6), label("Woodland", 30, GREEN_C, BOLD)).arrange(DOWN, buff=0.2).move_to(LEFT * 3.0 + DOWN * 0.3)
        self.play(FadeIn(w))
        self.cue("stock market")
        ch = polyline([[0.3, -0.6, 0], [0.9, -0.2, 0], [1.5, -0.5, 0], [2.1, 0.3, 0], [2.7, 0.1, 0], [3.4, 0.9, 0]], GREEN_C, 7)
        self.play(Create(ch), run_time=0.8)
        self.cue("quit")
        qj = label("quits his teaching job", 32, ACCENT, BOLD).move_to(RIGHT * 1.9 + UP * 1.7)
        self.play(FadeIn(qj), FadeOut(ch))
        self.cue("Florida")
        fl = VGroup(title("FLORIDA", 90, ACCENT), label("grandfather's apartment", 30, INK)).arrange(DOWN, buff=0.15).move_to(RIGHT * 1.9 + DOWN * 0.3)
        self.play(FadeIn(fl, shift=UP * 0.2))
        self.cue("think")
        sun = Circle(radius=0.4, stroke_width=0, fill_color=ACCENT, fill_opacity=1).next_to(fl, UP, buff=0.2).shift(RIGHT * 2.0)
        self.play(FadeIn(sun, scale=0.5))
        self.finish()


class Morse(TimedScene):
    def construct(self):
        t = head("MORSE CODE", 80, ACCENT)
        self.play(FadeIn(t))
        self.cue("dot")
        dot = Dot(radius=0.25, color=INK).move_to(LEFT * 2 + UP * 1.0)
        dash = RoundedRectangle(corner_radius=0.12, width=1.4, height=0.25, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(RIGHT * 1.6 + UP * 1.0)
        self.play(FadeIn(dot, scale=1.5))
        self.cue("dash")
        self.play(FadeIn(dash, scale=1.3))
        self.cue("every letter")
        rows = VGroup()
        for letter, code in [("A", ".-"), ("B", "-..."), ("C", "-.-.")]:
            r = VGroup(title(letter, 56, ACCENT))
            for c in code:
                r.add(Dot(radius=0.12, color=INK) if c == "." else RoundedRectangle(corner_radius=.06, width=.6, height=.12, stroke_width=0, fill_color=INK, fill_opacity=1))
            r.arrange(RIGHT, buff=0.22)
            rows.add(r)
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(DOWN * 1.0)
        self.play(VGroup(dot, dash).animate.scale(0.6).shift(UP * 0.4), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), run_time=1.2)
        self.cue("beach")
        self.play(FadeOut(VGroup(t, dot, dash, rows)), run_time=0.4)
        b = beach()
        self.play(FadeIn(b))
        self.cue("four fingers")
        hand = VGroup(*[RoundedRectangle(corner_radius=0.12, width=0.28, height=1.2, stroke_width=0, fill_color="#C68A5E", fill_opacity=1).shift(RIGHT * i * 0.34) for i in range(4)])
        hand.move_to(LEFT * 2.0 + DOWN * 0.3)
        self.play(FadeIn(hand, shift=DOWN * 0.3))
        self.cue("drew")
        ys = [-1.05, -1.45, -1.85, -2.25]
        pattern = ". - . .  - -"
        gs = VGroup()
        x = -3.6
        for c in pattern.replace(" ", ""):
            for y in ys:
                if c == ".":
                    gs.add(groove([x, y, 0], [x + 0.01, y, 0]))
                else:
                    gs.add(groove([x, y, 0], [x + 0.7, y, 0]))
            x += 0.55 if c == "." else 1.2
        gs.move_to(DOWN * 1.65)
        self.play(hand.animate.move_to(RIGHT * 3.4 + DOWN * 0.9), LaggedStart(*[FadeIn(g) for g in gs], lag_ratio=0.03), run_time=1.6)
        self.finish()


class Sand(TimedScene):
    def construct(self):
        b = beach()
        self.add(b)
        xs = [-3.0, -2.0, -0.6, 0.4, 1.4, 2.6]
        kinds = [".", "-", ".", ".", "-", "."]
        y0 = 0.0 - 0.9
        marks = VGroup()
        for x, k in zip(xs, kinds):
            if k == ".":
                marks.add(groove([x, y0, 0], [x + 0.01, y0, 0]))
            else:
                marks.add(groove([x, y0, 0], [x + 0.75, y0, 0]))
        self.play(FadeIn(marks))
        self.cue("pulled")
        lines = VGroup()
        for x, k in zip(xs, kinds):
            wdt = 0.16 if k == "." else 0.6
            cx = x if k == "." else x + 0.375
            lines.add(Rectangle(width=wdt, height=2.0, stroke_width=0, fill_color=SAND_D, fill_opacity=1).move_to([cx, y0 - 0.95, 0]))
        hand = VGroup(*[RoundedRectangle(corner_radius=0.12, width=0.28, height=1.2, stroke_width=0, fill_color="#C68A5E", fill_opacity=1).shift(RIGHT * i * 0.34) for i in range(4)]).move_to(RIGHT * 0.2 + DOWN * 0.3)
        self.play(FadeIn(hand))
        self.play(hand.animate.shift(DOWN * 1.8), ReplacementTransform(marks, lines), run_time=1.6)
        self.play(FadeOut(hand))
        self.cue("extended")
        q = card([("“I just extended the dots and dashes", 30, INK, NORMAL),
                  ("downwards and made narrow lines", 30, INK, NORMAL),
                  ("and wide lines out of them.”", 30, INK, NORMAL),
                  ("Joe Woodland", 26, ACCENT, BOLD)], 7.4).move_to(UP * 2.3)
        fit(q, 8.8)
        self.play(FadeIn(q, shift=DOWN * 0.2))
        self.cue("narrow")
        self.play(*[Indicate(lines[i], color=INK) for i in (0, 2, 3, 5)], run_time=0.8)
        self.cue("wide")
        self.play(*[Indicate(lines[i], color=INK) for i in (1, 4)], run_time=0.8)
        self.cue("first barcode")
        self.play(FadeOut(q))
        tt = fit(title("THE FIRST BARCODE", 84, INK), 7.4).move_to(UP * 2.4 + LEFT * 0.7)
        self.play(FadeIn(tt, scale=1.3), lines.animate.set_fill(BG), run_time=0.6)
        self.finish()


class Bullseye(TimedScene):
    def construct(self):
        t = head("ANY WAY ROUND?", 76, ACCENT)
        self.play(FadeIn(t))
        can = VGroup(RoundedRectangle(corner_radius=.15, width=2.0, height=2.6, stroke_color=INK, stroke_width=3, fill_color=RED_C, fill_opacity=1))
        stripes = VGroup(*[Rectangle(width=w, height=1.0, stroke_width=0, fill_color=INK, fill_opacity=1) for w in (0.08, 0.2, 0.08, 0.08, 0.2)]).arrange(RIGHT, buff=0.08)
        can.add(stripes.move_to(can[0]))
        can.move_to(LEFT * 2.8 + DOWN * 0.3)
        self.play(FadeIn(can))
        self.cue("any way")
        self.play(Rotate(can, PI / 2), run_time=0.6)
        self.play(Rotate(can, PI / 3), run_time=0.5)
        q = title("?", 120, RED_C).next_to(can, RIGHT, buff=0.3)
        self.play(FadeIn(q))
        self.cue("circles")
        be = bullseye(1.6).move_to(RIGHT * 2.4 + DOWN * 0.3)
        self.play(FadeOut(q), LaggedStart(*[GrowFromCenter(r) for r in be], lag_ratio=0.12), run_time=1.3)
        self.cue("target")
        self.play(Indicate(be, scale_factor=1.08, color=ACCENT), run_time=0.7)
        self.cue("every direction")
        arrows = VGroup(*[Arrow(be.get_center() + np.array([np.cos(a), np.sin(a), 0]) * 2.7, be.get_center() + np.array([np.cos(a), np.sin(a), 0]) * 1.9,
                                color=GREEN_C, buff=0, stroke_width=6) for a in np.linspace(0, 2 * PI, 8, endpoint=False)])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.1), Rotate(be, PI), run_time=1.4)
        self.finish()


class Prototype(TimedScene):
    def construct(self):
        t = head("BORROWED FROM THE CINEMA", 70, ACCENT)
        self.play(FadeIn(t))
        self.cue("sound films")
        film = Rectangle(width=2.4, height=5.0, stroke_width=0, fill_color="#20252F", fill_opacity=1).move_to(DOWN * 0.2)
        holes = VGroup(*[Square(0.16, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([sx, y, 0]) for sx in (-1.05, 1.05) for y in np.linspace(-2.4, 2.0, 10)])
        frames = VGroup(*[Rectangle(width=1.3, height=0.95, stroke_width=0, fill_color=SEA_L, fill_opacity=.7).move_to([-0.25, y, 0]) for y in (1.4, 0.2, -1.0, -2.2)])
        film_g = VGroup(film, holes, frames).move_to(LEFT * 3.5 + DOWN * 0.3)
        self.play(FadeIn(film_g))
        self.cue("soundtrack")
        rng = np.random.default_rng(4)
        track = VGroup(*[Rectangle(width=0.32, height=0.05 + rng.uniform(0, 0.12), stroke_width=0, fill_color=INK, fill_opacity=rng.uniform(.2, 1)) for _ in range(40)]).arrange(DOWN, buff=0.06)
        track.stretch_to_fit_height(4.6).move_to(frames.get_right() + RIGHT * 0.45).set_y(film.get_y())
        film_g.add(track)
        self.play(FadeIn(track, shift=DOWN * 0.2))
        self.play(Indicate(track, color=ACCENT), run_time=0.6)
        self.cue("five-hundred-watt")
        bl = VGroup(bulb(1.3), label("500 watts", 28, ACCENT, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 0.6 + UP * 1.0)
        self.play(FadeIn(bl, scale=0.6))
        self.cue("stripes")
        sh = VGroup(*[Rectangle(width=w, height=1.0, stroke_width=0, fill_color=BLACK, fill_opacity=1) for w in (0.08, 0.2, 0.08, 0.08, 0.2)]).arrange(RIGHT, buff=0.08)
        paper = VGroup(Rectangle(width=1.6, height=1.4, stroke_width=0, fill_color=WHITE, fill_opacity=1), sh)
        sh.move_to(paper[0])
        paper.move_to(RIGHT * 1.6 + DOWN * 0.8)
        self.play(FadeIn(paper))
        ray = Line(bl[0].get_center(), paper.get_center(), color=ACCENT, stroke_width=8, stroke_opacity=.7)
        self.play(Create(ray), run_time=0.4)
        self.cue("tube")
        tb = VGroup(tube(1.0), label("RCA 935", 26, INK, BOLD)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.9 + UP * 0.7)
        ray2 = Line(paper.get_center(), tb[0].get_left(), color=ACCENT, stroke_width=6, stroke_opacity=.6)
        self.play(FadeIn(tb), Create(ray2))
        self.cue("fire")
        flames = VGroup(*[Triangle(stroke_width=0, fill_color=c, fill_opacity=.9).scale(s).move_to(paper.get_bottom() + RIGHT * x + UP * s * .4)
                          for x, s, c in [(-0.5, .35, RED_C), (0, .5, ACCENT), (0.5, .3, RED_C)]])
        self.play(FadeIn(flames, shift=UP * 0.2), paper[0].animate.set_fill("#E8C898"), run_time=0.5)
        self.play(Wiggle(flames), run_time=0.8)
        self.finish()


class Patent(TimedScene):
    def construct(self):
        d = doc([("UNITED STATES PATENT", 26, BOLD), ("2,612,994", 34, BOLD), ("Classifying Apparatus", 24, NORMAL), ("and Method", 24, NORMAL)], 3.8, 4.6)
        be = bullseye(0.75, seed=3).move_to(d.p).shift(DOWN * 0.95 + LEFT * 0.8)
        ln = VGroup(*[Rectangle(width=w, height=1.1, stroke_width=0, fill_color=BLACK, fill_opacity=1) for w in (.06, .14, .06, .06, .14, .06)]).arrange(RIGHT, buff=.06).move_to(d.p).shift(DOWN * 0.95 + RIGHT * 0.9)
        pat = VGroup(d, be, ln).move_to(LEFT * 3.0 + DOWN * 0.2).rotate(0.04)
        self.play(FadeIn(pat, shift=UP * 0.3))
        self.cue("October")
        c1 = pill("FILED  OCT 1949", PANEL, 30, INK).move_to(RIGHT * 2.2 + UP * 1.6)
        self.play(FadeIn(c1, shift=LEFT * 0.2))
        self.cue("1952")
        c2 = pill("GRANTED  1952", GREEN_C, 30).next_to(c1, DOWN, buff=0.3)
        self.play(FadeIn(c2, shift=LEFT * 0.2))
        self.cue("huge lamp")
        prob = VGroup(bulb(0.7), label("huge lamp", 28, INK, BOLD)).arrange(RIGHT, buff=0.2)
        prob2 = VGroup(tube(0.4), label("costly electronics", 28, INK, BOLD)).arrange(RIGHT, buff=0.3)
        prob3 = VGroup(cross(0.8), label("no shop computers", 28, INK, BOLD)).arrange(RIGHT, buff=0.3)
        pr = VGroup(prob, prob2, prob3).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 2.2 + DOWN * 1.0)
        self.play(FadeIn(prob, shift=UP * 0.2))
        self.cue("electronics")
        self.play(FadeIn(prob2, shift=UP * 0.2))
        self.cue("computer")
        self.play(FadeIn(prob3, shift=UP * 0.2))
        self.cue("sold")
        self.play(FadeOut(VGroup(c1, c2, pr)))
        sold = VGroup(title("SOLD", 110, RED_C), title("$15,000", 90, ACCENT)).arrange(DOWN, buff=0.15).move_to(RIGHT * 2.3 + DOWN * 0.1)
        self.play(FadeIn(sold[0], scale=1.5), run_time=0.4)
        self.cue("fifteen")
        self.play(FadeIn(sold[1], shift=UP * 0.2))
        self.finish()


class Silver(TimedScene):
    def construct(self):
        t = head("WHERE THE PATENT WENT", 70)
        self.play(FadeIn(t))
        self.cue("Philco")
        a = card([("Silver & Woodland", 30, INK, BOLD)], 3.0).move_to(LEFT * 3.4 + UP * 1.1)
        b = card([("Philco", 34, ACCENT, BOLD)], 2.2).move_to(UP * 1.1)
        c = card([("RCA", 34, BLUE_C, BOLD)], 2.2, BLUE_C).move_to(RIGHT * 3.3 + UP * 1.1)
        self.play(FadeIn(a), FadeIn(b), GrowArrow(Arrow(a.get_right(), b.get_left(), color=ACCENT, buff=0.1)))
        self.cue("RCA")
        self.play(FadeIn(c), GrowArrow(Arrow(b.get_right(), c.get_left(), color=ACCENT, buff=0.1)))
        self.cue("quiet")
        self.play(*[m.animate.set_opacity(0.3) for m in self.mobjects if m is not t], run_time=0.6)
        self.cue("died")
        s = VGroup(person(BLUE_C, 1.5), label("Bernard Silver", 30, BLUE_C, BOLD), label("1924 – 1963", 28, MUTED)).arrange(DOWN, buff=0.15).move_to(LEFT * 2.6 + DOWN * 1.0)
        self.play(FadeIn(s, shift=UP * 0.2))
        self.cue("thirty-eight")
        ag = title("AGED 38", 80, INK).move_to(RIGHT * 2.0 + DOWN * 0.6)
        self.play(FadeIn(ag, scale=1.3), run_time=0.5)
        self.cue("ran out")
        ex = pill("PATENT EXPIRES  1969", RED_C, 30, INK).next_to(ag, DOWN, buff=0.35)
        self.play(FadeIn(ex, shift=UP * 0.2))
        self.finish()


class KarTrak(TimedScene):
    def construct(self):
        t = head("MEANWHILE, ON THE RAILWAYS", 68, ACCENT)
        self.play(FadeIn(t))
        self.cue("David")
        p = VGroup(person(INK, 1.2), label("David Collins", 28, INK, BOLD), label("Sylvania", 26, MUTED)).arrange(DOWN, buff=0.12).move_to(LEFT * 4.0 + UP * 0.6)
        self.play(FadeIn(p))
        self.cue("wagons")
        wg = wagon().move_to(RIGHT * 0.9 + UP * 0.5)
        rail = Line(LEFT * 7, RIGHT * 7, color=MUTED, stroke_width=6).next_to(wg, DOWN, buff=0.35)
        self.play(FadeIn(wg, shift=LEFT * 1.0), Create(rail))
        self.cue("KarTrak")
        lb = label("KarTrak", 30, ACCENT, BOLD).next_to(wg.lab, RIGHT, buff=0.3)
        self.play(Indicate(wg.lab, scale_factor=1.3, color=ACCENT), FadeIn(lb))
        self.cue("1967")
        rq = pill("REQUIRED FROM 1967", GREEN_C, 28).move_to(DOWN * 1.6)
        self.play(FadeIn(rq, shift=UP * 0.2))
        self.cue("dirty")
        dirt = VGroup(*[Circle(radius=r, stroke_width=0, fill_color="#3B2E22", fill_opacity=.85).move_to(wg.lab.get_center() + np.array([dx, dy, 0]))
                        for r, dx, dy in [(.25, -.1, .2), (.2, .15, -.15), (.18, -.2, -.3), (.22, .2, .35)]])
        self.play(FadeIn(dirt, scale=0.4), FadeOut(lb), run_time=0.6)
        self.cue("couldn't")
        x = cross(1.6).move_to(wg.lab)
        self.play(Create(x), run_time=0.4)
        self.cue("abandoned")
        ab = pill("ABANDONED BY ABOUT 1977", RED_C, 28, INK).move_to(rq)
        self.play(FadeOut(rq), FadeIn(ab, scale=1.2))
        self.finish()


class Laser(TimedScene):
    def construct(self):
        t = head("WHAT CHANGED?", 76, ACCENT)
        self.play(FadeIn(t))
        self.cue("laser")
        src = VGroup(RoundedRectangle(corner_radius=.1, width=1.8, height=0.7, stroke_color=INK, stroke_width=3, fill_color=STEEL, fill_opacity=1),
                     label("LASER 1960", 22, INK, BOLD)).move_to(LEFT * 4.0 + UP * 1.3)
        src[1].move_to(src[0])
        self.play(FadeIn(src))
        self.cue("mirror")
        mir = Line(LEFT * 0.4, RIGHT * 0.4, color=INK, stroke_width=8).rotate(PI / 4).move_to(LEFT * 1.2 + UP * 1.3)
        b1 = laser_beam(src.get_right(), mir.get_center())
        self.play(Create(mir), Create(b1), run_time=0.5)
        bc = barcode(3.2, 1.6, numbers=False).move_to(RIGHT * 2.2 + DOWN * 0.4)
        self.play(FadeIn(bc))
        self.cue("split")
        bt = ValueTracker(-1.5)
        b2 = always_redraw(lambda: laser_beam(mir.get_center(), bc.bars.get_center() + RIGHT * bt.get_value(), 4))
        self.add(b2)
        self.play(bt.animate.set_value(1.5), run_time=0.6, rate_func=there_and_back)
        self.play(bt.animate.set_value(-1.5), run_time=0.6, rate_func=there_and_back)
        self.cue("sensor")
        sens = VGroup(Circle(radius=0.3, stroke_color=INK, stroke_width=3, fill_color=GREEN_C, fill_opacity=.8),
                      label("sensor", 24, INK, BOLD)).arrange(DOWN, buff=0.1).move_to(LEFT * 2.6 + DOWN * 1.2)
        self.play(FadeIn(sens))
        self.cue("dark bar")
        sig = polyline([[-4.4, -2.2, 0], [-4.0, -2.2, 0], [-4.0, -1.8, 0], [-3.7, -1.8, 0], [-3.7, -2.2, 0], [-3.2, -2.2, 0], [-3.2, -1.8, 0], [-2.4, -1.8, 0], [-2.4, -2.2, 0], [-2.0, -2.2, 0]], GREEN_C, 5)
        sig.next_to(sens, RIGHT, buff=0.3)
        self.play(Create(sig), run_time=1.0)
        self.cue("computers")
        self.remove(b2)
        self.play(FadeOut(VGroup(src, mir, b1, sens, sig)), bc.animate.scale(0.7).move_to(LEFT * 2.6 + DOWN * 0.3))
        chip = VGroup(Square(1.4, stroke_width=0, fill_color="#20252F", fill_opacity=1),
                      *[Line(ORIGIN, RIGHT * 0.25, stroke_width=4, color=MUTED).move_to([sx * 0.82, y, 0]) for sx in (-1, 1) for y in (-0.45, -0.15, 0.15, 0.45)],
                      label("CPU", 26, INK, BOLD)).move_to(RIGHT * 1.6 + DOWN * 0.3)
        self.play(FadeIn(chip, scale=0.7), GrowArrow(Arrow(bc.get_right(), chip.get_left(), color=ACCENT)))
        self.cue("price")
        pr = till("$0.67").scale(0.6).next_to(chip, RIGHT, buff=0.4)
        self.play(FadeIn(pr, shift=LEFT * 0.2))
        self.cue("badly")
        self.play(Indicate(pr, color=GREEN_C), run_time=0.6)
        self.finish()


class Kroger(TimedScene):
    def construct(self):
        t = head("1970: ONE CODE FOR EVERYTHING?", 64, INK)
        self.play(FadeIn(t))
        self.cue("committee")
        table = Ellipse(width=5.0, height=1.4, stroke_width=0, fill_color=PANEL, fill_opacity=1).move_to(DOWN * 0.4)
        ppl = VGroup(*[person(c, 0.9).move_to(table.get_center() + np.array([x, 0.85, 0])) for x, c in zip([-1.8, -0.6, 0.6, 1.8], [INK, MUTED, INK, MUTED])])
        self.play(FadeIn(table), LaggedStart(*[FadeIn(p) for p in ppl], lag_ratio=0.15), run_time=1.0)
        self.cue("RCA")
        self.play(FadeOut(VGroup(table, ppl)))
        rca = card([("RCA", 40, BLUE_C, BOLD), ("owns the bullseye", 28, INK, NORMAL)], 3.6, BLUE_C).move_to(LEFT * 2.8 + UP * 0.6)
        be = bullseye(1.2, seed=5).move_to(RIGHT * 2.6 + UP * 0.4)
        self.play(FadeIn(rca), FadeIn(be, scale=0.6))
        self.cue("July")
        st = store(5.6, 2.0).scale(0.75).move_to(LEFT * 2.6 + DOWN * 1.2)
        self.play(rca.animate.shift(UP * 0.7), FadeIn(st, shift=UP * 0.2))
        self.cue("eighteen-month")
        pl = pill("18-MONTH TEST · 1972", ACCENT, 28).move_to(RIGHT * 2.5 + DOWN * 1.5)
        self.play(FadeIn(pl, shift=UP * 0.2))
        self.cue("Cincinnati")
        ci = label("Kroger, Cincinnati", 32, INK, BOLD).next_to(pl, DOWN, buff=0.2)
        self.play(FadeIn(ci))
        self.finish()


class Smudge(TimedScene):
    def construct(self):
        t = head("THE BULLSEYE'S WEAKNESS", 70, RED_C)
        self.play(FadeIn(t))
        be = bullseye(1.3, seed=6).move_to(LEFT * 2.8 + DOWN * 0.2)
        self.play(FadeIn(be))
        self.cue("Printing")
        pr = press(1.0).move_to(RIGHT * 2.3 + DOWN * 0.2)
        self.play(FadeIn(pr), run_time=0.4)
        self.play(Rotate(pr, PI / 2), run_time=0.6)
        self.cue("direction")
        ar = Arrow(RIGHT * 4.0 + DOWN * 1.6, RIGHT * 0.6 + DOWN * 1.6, color=ACCENT, stroke_width=8)
        al = label("paper runs this way", 26, ACCENT, BOLD).next_to(ar, DOWN, buff=0.12)
        self.play(GrowArrow(ar), FadeIn(al))
        self.cue("smeared")
        sm = be.copy().set_opacity(0.35).stretch(1.12, 0).shift(LEFT * 0.25)
        self.play(FadeIn(sm), run_time=0.6)
        self.cue("misread")
        self.play(FadeIn(cross(2.6).move_to(be)), run_time=0.4)
        self.cue("George")
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
        lp = VGroup(person(BLUE_C, 1.6), label("George Laurer, IBM", 28, BLUE_C, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 3.4 + DOWN * 0.3)
        self.play(FadeIn(lp, shift=UP * 0.2))
        self.cue("straight")
        bc = barcode(3.4, 1.8, numbers=False).move_to(RIGHT * 1.6 + UP * 0.6)
        self.play(FadeIn(bc, shift=DOWN * 0.2))
        self.cue("along")
        ar2 = Arrow(bc.get_bottom() + DOWN * 1.4 + RIGHT * 0.0, bc.get_bottom() + DOWN * 0.15, color=ACCENT, stroke_width=8, buff=0)
        ar2.next_to(bc, DOWN, buff=0.15)
        self.play(GrowArrow(ar2))
        self.cue("longer")
        self.play(bc.bars.animate.stretch(1.12, 1, about_edge=UP), run_time=0.6)
        ok = tick(1.2).next_to(bc, RIGHT, buff=0.3)
        self.play(Create(ok), run_time=0.4)
        self.finish()


class UPC(TimedScene):
    def construct(self):
        d = head("APRIL 1973", 84, ACCENT)
        self.play(FadeIn(d))
        bc = barcode(4.6, 2.3).move_to(DOWN * 0.1)
        self.cue("IBM's")
        self.play(FadeIn(bc, scale=0.8))
        self.cue("Universal")
        u = title("UNIVERSAL PRODUCT CODE", 70, INK)
        fit(u, 8.8).next_to(d, DOWN, buff=0.15)
        self.play(FadeIn(u, shift=UP * 0.2))
        self.cue("Woodland")
        self.play(bc.animate.scale(0.8).shift(RIGHT * 2.0 + DOWN * 0.2))
        w = VGroup(person(GREEN_C, 1.4), label("Woodland at IBM", 28, GREEN_C, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 3.0 + DOWN * 0.4)
        self.play(FadeIn(w, shift=UP * 0.2))
        self.cue("beach idea")
        be = bullseye(0.75, seed=2).move_to(LEFT * 0.4 + DOWN * 0.3)
        self.play(FadeIn(be, scale=0.5))
        self.cue("straight line")
        self.play(ReplacementTransform(be, bc.bars.copy().set_opacity(0.0)), Indicate(bc, color=ACCENT, scale_factor=1.05), run_time=0.8)
        self.finish()


class HowItWorks(TimedScene):
    def construct(self):
        t = head("HOW IT WORKS", 80, ACCENT)
        self.play(FadeIn(t))
        bc = barcode(5.6, 2.2).move_to(UP * 0.5)
        self.play(FadeIn(bc))
        self.cue("twelve")
        self.play(Indicate(bc.nums, color="#C47F00", scale_factor=1.15), run_time=0.8)

        def tag(sub, text, col):
            br = Brace(sub, DOWN, color=col, buff=0.1)
            lb = label(text, 26, col, BOLD).next_to(br, DOWN, buff=0.08)
            return VGroup(br, lb)
        self.cue("type")
        t0 = tag(bc.nums[0], "type", INK)
        self.play(FadeIn(t0))
        self.cue("maker")
        t1 = tag(bc.nums[1], "maker", BLUE_C)
        self.play(FadeIn(t1))
        self.cue("item")
        t2 = tag(bc.nums[2], "item", GREEN_C)
        self.play(FadeIn(t2))
        self.cue("check")
        t3 = tag(bc.nums[3], "check", RED_C)
        t3[1].shift(RIGHT * 0.2)
        self.play(FadeIn(t3))
        self.cue("two bars")
        self.play(FadeOut(VGroup(t0, t1, t2, t3)), bc.animate.scale(0.55).move_to(LEFT * 3.0 + UP * 0.6))
        bits = L_CODES[1]
        slots = VGroup(*[Rectangle(width=0.62, height=2.0, stroke_color=MUTED, stroke_width=2, fill_color=BLACK if b == "1" else WHITE, fill_opacity=1) for b in bits]).arrange(RIGHT, buff=0)
        slots.move_to(RIGHT * 2.0 + UP * 0.5)
        dl = label("one digit = 7 slots", 28, INK, BOLD).next_to(slots, UP, buff=0.2)
        self.play(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=0.1), FadeIn(dl), run_time=1.0)
        self.cue("gaps")
        br = VGroup(label("gap", 24, MUTED, BOLD).next_to(slots[0:2], DOWN, buff=0.1),
                    label("bar", 24, ACCENT, BOLD).next_to(slots[2:4], DOWN, buff=0.1),
                    label("gap", 24, MUTED, BOLD).next_to(slots[4:6], DOWN, buff=0.1),
                    label("bar", 24, ACCENT, BOLD).next_to(slots[6], DOWN, buff=0.1))
        self.play(FadeIn(br))
        self.cue("widths")
        bt = ValueTracker(slots.get_left()[0])
        beam = always_redraw(lambda: Line([bt.get_value(), slots.get_top()[1] + 0.1, 0], [bt.get_value(), slots.get_bottom()[1] - 0.1, 0], color=LASER, stroke_width=6))
        self.add(beam)
        self.play(bt.animate.set_value(slots.get_right()[0]), run_time=1.2, rate_func=linear)
        self.remove(beam)
        res = title("= 1", 80, GREEN_C).next_to(slots, DOWN, buff=0.6)
        self.play(FadeIn(res, scale=1.3))
        self.finish()


class CheckDigit(TimedScene):
    def construct(self):
        t = head("THE CHECK DIGIT", 76, RED_C)
        self.play(FadeIn(t))
        ds = VGroup(*[VGroup(RoundedRectangle(corner_radius=.08, width=0.62, height=0.8, stroke_color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1),
                             mono(c, 40, INK)) for c in CODE[:11]]).arrange(RIGHT, buff=0.08).move_to(UP * 1.6)
        for g in ds:
            g[1].move_to(g[0])
        chk = VGroup(RoundedRectangle(corner_radius=.08, width=0.62, height=0.8, stroke_color=RED_C, stroke_width=3, fill_color=PANEL, fill_opacity=1), mono("?", 40, RED_C))
        chk[1].move_to(chk[0])
        chk.next_to(ds, RIGHT, buff=0.25)
        self.play(FadeIn(ds), FadeIn(chk))
        self.cue("odd")
        odd = VGroup(*[ds[i] for i in range(0, 11, 2)])
        self.play(*[g[0].animate.set_stroke(ACCENT, 4) for g in odd])
        s1 = label("0+2+4+6+8+0 = 20   × 3 = 60", 32, ACCENT, BOLD).move_to(UP * 0.4)
        self.play(FadeIn(s1))
        self.cue("even")
        ev = VGroup(*[ds[i] for i in range(1, 11, 2)])
        self.play(*[g[0].animate.set_stroke(BLUE_C, 4) for g in ev])
        s2 = label("1+3+5+7+9 = 25", 32, BLUE_C, BOLD).next_to(s1, DOWN, buff=0.25)
        self.play(FadeIn(s2))
        self.cue("round")
        s3 = label("60 + 25 = 85   →   90", 36, INK, BOLD).next_to(s2, DOWN, buff=0.25)
        self.play(FadeIn(s3))
        five = mono("5", 40, GREEN_C).move_to(chk[1])
        self.play(Transform(chk[1], five), chk[0].animate.set_stroke(GREEN_C), run_time=0.5)
        self.cue("misread")
        bad = mono("7", 40, RED_C).move_to(ds[4][1])
        self.play(Transform(ds[4][1], bad), run_time=0.4)
        x = cross(1.0).next_to(s3, RIGHT, buff=0.3)
        self.play(Create(x), run_time=0.4)
        self.cue("tries again")
        rt = pill("SCAN AGAIN", ACCENT, 30).move_to(DOWN * 2.0)
        self.play(FadeIn(rt, scale=1.2))
        self.finish()


class Upside(TimedScene):
    def construct(self):
        t = head("WHICH WAY IS UP?", 76, ACCENT)
        self.play(FadeIn(t))
        bc = barcode(5.6, 2.4).move_to(DOWN * 0.1)
        self.play(FadeIn(bc))
        self.cue("tall bars")
        g = [b for b in bc.bars if b.height > 2.3]
        self.play(*[b.animate.set_fill(ACCENT) for b in g], run_time=0.5)
        self.play(*[Indicate(b, color=ACCENT) for b in g], run_time=0.6)
        self.cue("left")
        lr = VGroup(Rectangle(width=2.6, height=2.6, stroke_color=BLUE_C, stroke_width=5).move_to(bc.bars.get_center() + LEFT * 1.45),
                    Rectangle(width=2.6, height=2.6, stroke_color=GREEN_C, stroke_width=5).move_to(bc.bars.get_center() + RIGHT * 1.45))
        self.play(Create(lr[0]))
        self.cue("right")
        self.play(Create(lr[1]))
        ll = VGroup(label("starts with a gap", 26, BLUE_C, BOLD).next_to(lr[0], UP, buff=0.12),
                    label("starts with a bar", 26, GREEN_C, BOLD).next_to(lr[1], UP, buff=0.12))
        self.play(FadeOut(t), FadeIn(ll))
        self.cue("upside")
        self.play(Rotate(VGroup(bc, lr), PI), run_time=1.2)
        self.cue("knows")
        ok = tick(1.4).move_to(DOWN * 2.0 + RIGHT * 3.6)
        self.play(Create(ok), run_time=0.5)
        self.finish()


class FirstScan(TimedScene):
    def construct(self):
        t = head("TROY, OHIO  ·  JUNE 26, 1974", 66, ACCENT)
        self.play(FadeIn(t))
        st = store().scale(0.9).move_to(DOWN * 0.3)
        self.play(FadeIn(st, shift=UP * 0.2))
        self.cue("laser")
        self.play(FadeOut(st), run_time=0.4)
        sc = scanner(6.0).move_to(DOWN * 1.3)
        self.play(FadeIn(sc))
        self.cue("gum")
        g = gum_pack(1.0).move_to(LEFT * 5.2 + DOWN * 0.15)
        self.play(FadeIn(g))
        self.play(g.animate.move_to(RIGHT * 0.2 + DOWN * 0.15), run_time=1.0)
        beams = VGroup(*[laser_beam(sc.glass.get_center() + RIGHT * x * 0.6, g.bc.get_center() + RIGHT * x * 0.35, 4) for x in (-1, 0, 1)])
        self.play(FadeIn(beams), run_time=0.2)
        self.cue("sixty-seven")
        tl = till("$0.67").scale(0.9).move_to(LEFT * 3.0 + UP * 0.95)
        self.play(FadeOut(beams), FadeIn(tl, scale=1.2), run_time=0.5)
        self.cue("history")
        hs = title("HISTORY", 100, GREEN_C).move_to(RIGHT * 2.6 + UP * 1.0)
        self.play(FadeIn(hs, scale=1.4), run_time=0.5)
        self.finish()


class Slow(TimedScene):
    def construct(self):
        t = head("NOT EVERYONE CHEERED", 72, RED_C)
        self.play(FadeIn(t))
        self.cue("prices")
        tag = VGroup(RoundedRectangle(corner_radius=.1, width=1.8, height=0.9, stroke_width=0, fill_color=ACCENT, fill_opacity=1),
                     label("29¢", 40, BG, BOLD)).move_to(LEFT * 3.0 + UP * 0.6)
        tag[1].move_to(tag[0])
        self.play(FadeIn(tag))
        cx = cross(1.6).move_to(tag)
        self.play(FadeIn(cx), run_time=0.4)
        self.cue("mark")
        mk = card([("“the mark", 34, INK, BOLD), ("of the beast”", 34, INK, BOLD)], 3.4, RED_C).move_to(RIGHT * 2.4 + UP * 0.6)
        self.play(FadeIn(mk, scale=1.2))
        self.cue("hesitated")
        self.play(FadeOut(VGroup(tag, mk, cx)))
        axis = Line(LEFT * 4.2 + DOWN * 1.8, RIGHT * 4.2 + DOWN * 1.8, color=MUTED, stroke_width=3)
        self.play(Create(axis))
        self.cue("one percent")
        b1 = Rectangle(width=1.6, height=0.06, stroke_width=0, fill_color=RED_C, fill_opacity=1).move_to(LEFT * 2.2 + DOWN * 1.77)
        l1 = VGroup(title("1%", 64, RED_C), label("end of the 1970s", 26, INK, BOLD)).arrange(DOWN, buff=0.1).next_to(b1, UP, buff=0.2)
        self.play(GrowFromEdge(b1, DOWN), FadeIn(l1))
        self.cue("half")
        b2 = Rectangle(width=1.6, height=2.6, stroke_width=0, fill_color=GREEN_C, fill_opacity=1).move_to(RIGHT * 2.2).align_to(axis, DOWN)
        l2 = VGroup(title("50%+", 64, GREEN_C), label("about a decade later", 26, INK, BOLD)).arrange(DOWN, buff=0.1).next_to(b2, UP, buff=0.2)
        self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), run_time=0.8)
        self.finish()


class Woodland(TimedScene):
    def construct(self):
        w = VGroup(person(GREEN_C, 2.0), label("Joe Woodland", 34, GREEN_C, BOLD), label("1921 – 2012", 28, MUTED)).arrange(DOWN, buff=0.15).move_to(LEFT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(w, shift=UP * 0.2))
        self.cue("IBM")
        c1 = pill("IBM until 1987", BLUE_C, 30).move_to(RIGHT * 2.0 + UP * 1.6)
        self.play(FadeIn(c1, shift=LEFT * 0.2))
        self.cue("Medal")
        medal = VGroup(Polygon([-0.3, 0.9, 0], [0, 0.3, 0], [0.3, 0.9, 0], stroke_width=0, fill_color=BLUE_C, fill_opacity=1),
                       Circle(radius=0.55, stroke_color=INK, stroke_width=3, fill_color=ACCENT, fill_opacity=1).shift(DOWN * 0.2))
        md = VGroup(medal, label("National Medal of Technology, 1992", 28, INK, BOLD)).arrange(DOWN, buff=0.2).move_to(RIGHT * 2.0 + DOWN * 0.2)
        fit(md, 6.0)
        self.play(FadeIn(md, scale=0.8))
        self.cue("ninety-one")
        self.play(w[1].animate.set_color(INK), FadeOut(c1))
        self.cue("covered")
        mini = VGroup(*[barcode(0.9, 0.45, numbers=False, quiet=0.06).move_to([x, y, 0]) for x, y in [(-4.5, 2.6), (-2.6, 2.9), (-0.6, 2.6), (1.4, 2.9), (3.4, 2.6), (4.6, 1.8)]])
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in mini], lag_ratio=0.12), run_time=1.0)
        self.finish()


class Today(TimedScene):
    def construct(self):
        big = title("10 BILLION", 120, ACCENT).move_to(UP * 2.0)
        sub = label("scans a day", 40, INK, BOLD).next_to(big, DOWN, buff=0.1)
        self.play(FadeIn(big, scale=1.3), FadeIn(sub), run_time=0.6)
        self.cue("food")
        items = VGroup()
        box = VGroup(Square(1.5, stroke_width=0, fill_color="#A87842", fill_opacity=1), Line(LEFT * 0.75, RIGHT * 0.75, color="#E1C28B", stroke_width=6))
        pill_b = VGroup(RoundedRectangle(corner_radius=.1, width=1.1, height=1.6, stroke_width=0, fill_color=INK, fill_opacity=1),
                        Rectangle(width=1.1, height=0.4, stroke_width=0, fill_color=RED_C, fill_opacity=1).shift(UP * 0.6))
        ticket = RoundedRectangle(corner_radius=.1, width=1.9, height=1.0, stroke_width=0, fill_color=BLUE_C, fill_opacity=1)
        for obj in (gum_pack(0.5, code=False), box, pill_b, ticket):
            bc = barcode(0.8, 0.38, numbers=False, quiet=0.05).move_to(obj.get_center() + DOWN * 0.05)
            items.add(VGroup(obj, bc))
        items.arrange(RIGHT, buff=0.5).move_to(DOWN * 0.7)
        fit(items, 8.6)
        self.play(FadeIn(items[0], shift=UP * 0.3))
        self.cue("parcels")
        self.play(FadeIn(items[1], shift=UP * 0.3))
        self.cue("medicines")
        self.play(FadeIn(items[2], shift=UP * 0.3))
        self.cue("boarding")
        self.play(FadeIn(items[3], shift=UP * 0.3))
        self.cue("every beep")
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
        b = beach()
        self.play(FadeIn(b))
        self.cue("four fingers")
        lines = VGroup(*[Rectangle(width=w, height=2.0, stroke_width=0, fill_color=SAND_D, fill_opacity=1).move_to([x, -1.8, 0])
                         for x, w in [(-2.6, .16), (-1.6, .6), (-0.4, .16), (0.4, .16), (1.4, .6), (2.5, .16)]])
        self.play(LaggedStart(*[GrowFromEdge(l, UP) for l in lines], lag_ratio=0.15), run_time=1.4)
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        nt = head("NEXT TIME", 80, ACCENT)
        self.play(FadeIn(nt))
        self.cue("noon")
        clocks = VGroup()
        for i, ang in enumerate([0, -0.3, 0.25, -0.15]):
            c = Circle(radius=0.75, stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1)
            h = Line(ORIGIN, UP * 0.45, stroke_width=7, color=INK).rotate(ang, about_point=ORIGIN)
            m = Line(ORIGIN, UP * 0.62, stroke_width=5, color=ACCENT).rotate(ang * 6, about_point=ORIGIN)
            clocks.add(VGroup(c, h, m))
        clocks.arrange(RIGHT, buff=0.5).move_to(UP * 0.3)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in clocks], lag_ratio=0.15), run_time=1.0)
        self.cue("railways")
        rail = Line(LEFT * 5, RIGHT * 5, color=MUTED, stroke_width=6).move_to(DOWN * 1.6)
        tr = RoundedRectangle(corner_radius=0.15, width=2.0, height=0.8, stroke_width=0, fill_color=RED_C, fill_opacity=1).next_to(rail, UP, buff=0.05).shift(LEFT * 4.0)
        self.play(Create(rail), FadeIn(tr))
        self.play(tr.animate.shift(RIGHT * 8.0), run_time=1.6)
        self.cue("time zones")
        tz = title("TIME ZONES", 96, ACCENT).move_to(UP * 0.3)
        self.play(*[c.animate.become(c.copy().set_opacity(0.15)) for c in clocks], FadeIn(tz, scale=1.3))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: a huge barcode drawn in sand, three big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.3 + UP * 0.0
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=.06) for r in np.linspace(1.0, 4.6, 10)]).move_to(c)
        patch = RoundedRectangle(corner_radius=0.3, width=5.6, height=4.8, stroke_width=0, fill_color=SAND, fill_opacity=1)
        rng = np.random.default_rng(7)
        grains = VGroup(*[Dot(radius=0.03, color=SAND_D).move_to([rng.uniform(-2.6, 2.6), rng.uniform(-2.2, 2.2), 0]) for _ in range(120)])
        ws = [.16, .5, .16, .16, .5, .16, .5, .16]
        bars = VGroup(*[Rectangle(width=w, height=3.4, stroke_width=0, fill_color="#8C6A35", fill_opacity=1) for w in ws]).arrange(RIGHT, buff=0.18)
        tips = VGroup(*[Circle(radius=0.14, stroke_width=0, fill_color="#C68A5E", fill_opacity=1).next_to(b, DOWN, buff=0.05) for b in bars[2:6]])
        art = VGroup(patch, grains, bars.move_to(patch).shift(UP * 0.2), tips).rotate(-0.07).move_to(c)
        self.add(glow, art)
        yt = Text("MIAMI BEACH · 1948", font=TITLE_FONT, font_size=50, color=BG)
        p = RoundedRectangle(corner_radius=.15, width=yt.width + .6, height=yt.height + .35, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yt.move_to(p))
        words = VGroup(title("DRAWN", 190, INK), title("IN SAND", 190, ACCENT)).arrange(DOWN, buff=.05, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=.3, aligned_edge=LEFT)
        fit(left, 5.6).to_edge(LEFT, buff=.5)
        self.add(left)
