from pipeline.style import *  # noqa: F401,F403

PAPER = "#E9E2D3"
INKPEN = "#1B2638"
MOTH_C = "#9C8462"
WING_C = "#6B5540"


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


def cross(m, color=RED_C, w=8, s=1.0):
    return VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(color, w).scale(0.35 * s).move_to(m)


def tick(color=GREEN_C, s=1.0):
    return VMobject(color=color, stroke_width=9).set_points_as_corners(
        [LEFT * 0.35 + UP * 0.02, DOWN * 0.3 + LEFT * 0.05, RIGHT * 0.45 + UP * 0.45]).scale(s)


def moth(s=1.0):
    body = Ellipse(width=0.32 * s, height=1.2 * s, stroke_width=0, fill_color=MOTH_C, fill_opacity=1)
    wl = Ellipse(width=1.35 * s, height=0.95 * s, stroke_color=INK, stroke_width=2, fill_color=WING_C,
                 fill_opacity=1).rotate(0.35).move_to(LEFT * 0.55 * s + UP * 0.12 * s)
    wl2 = Ellipse(width=0.9 * s, height=0.6 * s, stroke_color=INK, stroke_width=2, fill_color=WING_C,
                  fill_opacity=1).rotate(-0.5).move_to(LEFT * 0.42 * s + DOWN * 0.38 * s)
    wr, wr2 = wl.copy().flip(), wl2.copy().flip()
    wr.move_to(RIGHT * 0.55 * s + UP * 0.12 * s)
    wr2.move_to(RIGHT * 0.42 * s + DOWN * 0.38 * s)
    ant = VGroup(Line(UP * 0.55 * s, UP * 0.9 * s + LEFT * 0.25 * s), Line(UP * 0.55 * s, UP * 0.9 * s + RIGHT * 0.25 * s)).set_stroke(MOTH_C, 2.5)
    spots = VGroup(Dot(LEFT * 0.6 * s + UP * 0.15 * s, radius=0.07 * s, color="#5E4F3C"),
                   Dot(RIGHT * 0.6 * s + UP * 0.15 * s, radius=0.07 * s, color="#5E4F3C"))
    return VGroup(wl2, wr2, wl, wr, spots, ant, body)


def page(w=6.0, h=3.6, lines=8):
    sheet = Rectangle(width=w, height=h, stroke_color=MUTED, stroke_width=2, fill_color=PAPER, fill_opacity=1)
    rules = VGroup(*[Line(LEFT * w / 2 + RIGHT * 0.2, RIGHT * w / 2 + LEFT * 0.2, stroke_width=1, color="#B9B0A0")
                     .shift(UP * (h / 2 - (i + 1) * h / (lines + 1))) for i in range(lines)])
    margin = Line(UP * h / 2, DOWN * h / 2, color="#D08A8A", stroke_width=2).shift(LEFT * (w / 2 - 1.0))
    g = VGroup(sheet, rules.move_to(sheet), margin.move_to(sheet).shift(LEFT * (w / 2 - 1.0)))
    g.sheet = sheet
    return g


def hand(text, size=28, color=INKPEN):
    return Text(text, font=BODY_FONT, font_size=size, color=color, slant=ITALIC)


def tape(w=1.0, h=0.32, angle=0.0):
    return Rectangle(width=w, height=h, stroke_width=0, fill_color="#F7F1C8", fill_opacity=0.55).rotate(angle)


def cabinet(w=1.4, h=2.6, rows=6, cols=3, color=PANEL, name=None):
    box = RoundedRectangle(corner_radius=0.06, width=w, height=h, stroke_color=MUTED, stroke_width=2,
                           fill_color=color, fill_opacity=1)
    cells = VGroup(*[Square(w / (cols + 1.6), stroke_width=1, stroke_color=MUTED, fill_color="#22324A", fill_opacity=1)
                     for _ in range(rows * cols)]).arrange_in_grid(rows, cols, buff=w / (cols + 1.6) * 0.35)
    cells.move_to(box)
    g = VGroup(box, cells)
    if name:
        g.add(label(name, 26, INK, BOLD).next_to(box, UP, buff=0.1))
    g.box, g.cells = box, cells
    return g


def machine(n=6, w=1.25, h=2.4, names=None):
    cabs = VGroup(*[cabinet(w, h, name=(names[i] if names else None)) for i in range(n)]).arrange(RIGHT, buff=0.08)
    return cabs


def relay(scale=1.0):
    """Coil on the left, pivoting arm above it, contacts on the right. Returns group with parts."""
    core = Rectangle(width=0.7, height=1.4, stroke_width=0, fill_color="#5A6478", fill_opacity=1)
    turns = VGroup(*[Line(LEFT * 0.42, RIGHT * 0.42, color=ACCENT, stroke_width=5).shift(UP * (0.55 - i * 0.18))
                     for i in range(7)])
    coil = VGroup(core, turns).move_to(LEFT * 1.6 + DOWN * 0.6)
    pivot = Dot(LEFT * 2.4 + UP * 0.45, radius=0.1, color=INK)
    arm = Line(LEFT * 2.4 + UP * 0.45, RIGHT * 1.5 + UP * 0.45, color=INK, stroke_width=10)
    c_top = Rectangle(width=0.35, height=0.18, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to(RIGHT * 1.3 + UP * 0.3)
    c_bot = Rectangle(width=0.35, height=0.18, stroke_width=0, fill_color=ACCENT, fill_opacity=1).move_to(RIGHT * 1.3 + DOWN * 0.45)
    post = Line(RIGHT * 1.3 + DOWN * 0.54, RIGHT * 1.3 + DOWN * 1.5, color=MUTED, stroke_width=5)
    wire_out = polyline([RIGHT * 1.3 + DOWN * 1.5, RIGHT * 2.6 + DOWN * 1.5, RIGHT * 2.6 + UP * 1.4,
                         LEFT * 2.4 + UP * 1.4, LEFT * 2.4 + UP * 0.55], MUTED, 4)
    lamp = Circle(radius=0.28, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(RIGHT * 2.6 + UP * 0.2)
    g = VGroup(wire_out, lamp, coil, post, c_bot, arm, c_top, pivot).scale(scale)
    g.coil, g.arm, g.pivot, g.c_bot, g.c_top, g.lamp, g.wire = coil, arm, pivot, c_bot, c_top, lamp, wire_out
    g.close_angle = -np.arctan2(0.66, 3.7)
    return g


def book(title_lines, w=2.6, h=3.4, color="#7A4E2E"):
    cover = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=INK, stroke_width=3,
                             fill_color=color, fill_opacity=1)
    spine = Rectangle(width=0.22, height=h, stroke_width=0, fill_color="#5A381F", fill_opacity=1).align_to(cover, LEFT)
    txt = VGroup(*[label(s, 22, PAPER, BOLD) for s in title_lines]).arrange(DOWN, buff=0.1).move_to(cover).shift(RIGHT * 0.1)
    if txt.width > w - 0.5:
        txt.scale_to_fit_width(w - 0.5)
    return VGroup(cover, spine, txt)


def bars_compare(vals, names, colors, maxw=6.5, h=0.55):
    g = VGroup()
    m = max(vals)
    for v, n, c in zip(vals, names, colors):
        b = Rectangle(width=maxw * v / m, height=h, stroke_width=0, fill_color=c, fill_opacity=1)
        t = label(n, 28, INK, BOLD)
        row = VGroup(t, b).arrange(RIGHT, buff=0.3)
        b.align_to(row, LEFT).shift(RIGHT * 1.9)
        t.align_to(row, LEFT)
        g.add(row)
    g.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
    return g


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        date = year_title("SEPTEMBER 9, 1947", 80)
        self.play(AddTextLetterByLetter(date), run_time=1.0)
        self.cue("Harvard")
        place = pill("Harvard University", ACCENT, 30).next_to(date, DOWN, buff=0.25)
        self.play(FadeIn(place))
        self.cue("Mark II")
        names = ["A", "B", "C", "D", "E", "F"]
        m = machine(6, 1.2, 2.3, names).move_to(DOWN * 0.75)
        nm = label("THE MARK II", 28, MUTED).next_to(m, DOWN, buff=0.15)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in m], lag_ratio=0.1), FadeIn(nm))
        self.play(LaggedStart(*[c.cells.animate.set_fill(ACCENT, 0.7) for c in m], lag_ratio=0.1), run_time=0.8)
        self.play(*[c.cells.animate.set_fill("#22324A", 1) for c in m], run_time=0.4)
        self.cue("wrong answers")
        bad = VGroup(mono("ANSWER", 30, MUTED), mono("ERROR", 44, RED_C)).arrange(DOWN, buff=0.1)
        bad.move_to(place).set_y(place.get_y())
        self.play(FadeOut(place), FadeIn(bad, scale=1.2))
        self.play(*[c.box.animate.set_stroke(RED_C, 3) for c in m], run_time=0.5)
        self.cue("Panel F")
        f = m[5]
        self.play(*[c.animate.set_opacity(0.3) for c in m[:5]], f.box.animate.set_stroke(ACCENT, 6), FadeOut(bad))
        self.cue("seventy")
        cell = f.cells[7]
        ring = Circle(radius=0.3, color=ACCENT, stroke_width=6).move_to(cell)
        tag = pill("relay 70", ACCENT, 28).next_to(ring, LEFT, buff=0.3)
        self.play(Create(ring), FadeIn(tag))
        self.cue("wings")
        mo = moth(0.55).move_to(ring).rotate(0.3)
        self.play(FadeIn(mo, scale=0.2), Flash(ring.get_center(), color=ACCENT, flash_radius=0.6))
        self.play(mo.animate.scale(1.5), run_time=0.6)
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        mo = moth(1.6).move_to(UP * 0.4)
        self.play(FadeIn(mo, scale=0.4))
        w = title("A MOTH", 80, ACCENT).move_to(DOWN * 1.9)
        self.play(FadeIn(w))
        self.cue("taped")
        pg = page(7.0, 4.2).move_to(UP * 0.3).set_z_index(-1)
        self.play(FadeOut(w), FadeIn(pg), mo.animate.scale(0.45).move_to(pg.get_center() + UP * 0.6 + RIGHT * 1.6).rotate(-0.2))
        t1, t2 = tape(1.3, 0.34, 0.5).move_to(mo).shift(LEFT * 0.4 + UP * 0.25), tape(1.3, 0.34, 0.5).move_to(mo).shift(RIGHT * 0.4 + DOWN * 0.25)
        self.play(FadeIn(t1), FadeIn(t2))
        self.cue("first actual")
        note = hand("First actual case of bug being found.", 30).move_to(pg.get_center() + DOWN * 0.9)
        self.play(AddTextLetterByLetter(note), run_time=1.6)
        self.cue("computer bug")
        lab = pill("\"the first computer bug\"", ACCENT, 30).next_to(pg, DOWN, buff=0.25)
        self.play(FadeIn(lab, shift=UP * 0.2))
        self.cue("joke")
        all_ = VGroup(pg, mo, t1, t2, note)
        self.play(FadeOut(lab), all_.animate.scale(0.6).shift(UP * 0.4))
        j = pill("a joke", GREEN_C, 34).move_to(LEFT * 2.2 + DOWN * 1.6)
        self.play(FadeIn(j, scale=1.3))
        self.cue("myth")
        my = pill("a myth", RED_C, 34, INK).move_to(RIGHT * 2.2 + DOWN * 1.6)
        self.play(FadeIn(my, scale=1.3))
        self.cue("three years")
        self.play(FadeOut(VGroup(all_, j, my)))
        arrow = Arrow(RIGHT * 3.2, LEFT * 3.2, color=ACCENT, stroke_width=8).move_to(DOWN * 0.1)
        y1 = title("1947", 80, MUTED).next_to(arrow, UP, buff=0.3).align_to(arrow, RIGHT)
        y0 = title("1944", 80, ACCENT).next_to(arrow, UP, buff=0.3).align_to(arrow, LEFT)
        self.play(FadeIn(y1), GrowArrow(arrow))
        self.play(FadeIn(y0, shift=LEFT * 0.3))
        self.finish()


class Hopper(TimedScene):
    def construct(self):
        p = person(ACCENT, 2.4).move_to(LEFT * 2.2 + UP * 0.2)
        nm = title("GRACE HOPPER", 56, INK).next_to(p, DOWN, buff=0.3)
        if nm.get_left()[0] < -4.4:
            nm.shift(RIGHT * (-4.4 - nm.get_left()[0]))
        self.play(FadeIn(p, shift=UP * 0.3), FadeIn(nm))
        self.cue("mathematician")
        c1 = card([("Mathematician", 32, INK, BOLD), ("PhD, Yale", 28, ACCENT, NORMAL)], 3.8).move_to(RIGHT * 2.3 + UP * 1.8)
        self.play(FadeIn(c1, shift=LEFT * 0.3))
        self.cue("Vassar")
        c2 = card([("Teacher", 32, INK, BOLD), ("Vassar College", 28, ACCENT, NORMAL)], 3.8).next_to(c1, DOWN, buff=0.25)
        self.play(FadeIn(c2, shift=LEFT * 0.3))
        self.cue("Navy")
        c3 = card([("World War Two", 32, INK, BOLD), ("US Navy Reserve", 28, BLUE_C, NORMAL)], 3.8, BLUE_C).next_to(c2, DOWN, buff=0.25)
        self.play(FadeIn(c3, shift=LEFT * 0.3), p.animate.set_color(BLUE_C))
        self.cue("1944")
        self.play(FadeOut(VGroup(c1, c2, c3)), VGroup(p, nm).animate.scale(0.6).move_to(LEFT * 3.2 + UP * 1.6))
        yr = pill("1944", ACCENT, 34).next_to(VGroup(p, nm), DOWN, buff=0.3)
        self.play(FadeIn(yr))
        self.cue("brand new")
        m = machine(5, 1.0, 2.0).move_to(RIGHT * 1.2 + DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in m], lag_ratio=0.1))
        self.cue("Mark I")
        t = title("HARVARD MARK I", 64, ACCENT).next_to(m, DOWN, buff=0.3)
        self.play(FadeIn(t, scale=1.2))
        self.finish()


class MarkOne(TimedScene):
    def construct(self):
        m = machine(8, 1.2, 2.2).move_to(UP * 0.9)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in m], lag_ratio=0.08))
        self.cue("Aiken")
        a = card([("Idea", 26, MUTED, NORMAL), ("Howard Aiken", 30, INK, BOLD)], 3.2).move_to(LEFT * 3.6 + DOWN * 1.6)
        self.play(FadeIn(a, shift=UP * 0.2))
        self.cue("IBM")
        b = card([("Built by", 26, MUTED, NORMAL), ("IBM", 30, INK, BOLD)], 3.2).move_to(RIGHT * 3.6 + DOWN * 1.6)
        self.play(FadeIn(b, shift=UP * 0.2))
        self.cue("fifty-one")
        self.play(FadeOut(a), FadeOut(b))
        br = BraceBetweenPoints(m.get_corner(DL), m.get_corner(DR), DOWN, color=ACCENT)
        bt = label("51 feet  (about 16 m)", 32, ACCENT, BOLD).next_to(br, DOWN, buff=0.1)
        self.play(GrowFromCenter(br), FadeIn(bt))
        self.cue("five tons")
        stats = VGroup(pill("≈ 5 tons", BLUE_C, 30, INK)).next_to(bt, DOWN, buff=0.25)
        self.play(FadeIn(stats[0]))
        self.cue("seven hundred")
        s2 = pill("750,000 parts", BLUE_C, 30, INK)
        self.play(stats[0].animate.shift(LEFT * 2.4), FadeIn(s2.next_to(bt, DOWN, buff=0.25).shift(RIGHT * 1.0)))
        self.cue("five hundred miles")
        s3 = label("500 miles of wire", 30, INK, BOLD).next_to(VGroup(stats, s2), DOWN, buff=0.2)
        self.play(FadeIn(s3))
        self.cue("third")
        self.play(FadeOut(VGroup(br, bt, stats, s2, s3)))
        add = VGroup(title("+", 90, GREEN_C), label("1/3 second", 36, INK, BOLD)).arrange(RIGHT, buff=0.4).move_to(LEFT * 3.0 + DOWN * 1.6)
        self.play(FadeIn(add, shift=UP * 0.2))
        self.cue("whole second")
        mul = VGroup(title("×", 90, ACCENT), label("1 second", 36, INK, BOLD)).arrange(RIGHT, buff=0.4).move_to(RIGHT * 3.0 + DOWN * 1.6)
        self.play(FadeIn(mul, shift=UP * 0.2))
        self.finish()


class Manual(TimedScene):
    def construct(self):
        p = person(BLUE_C, 1.8).move_to(LEFT * 3.6 + UP * 0.3)
        nm = label("Grace Hopper", 30, INK, BOLD).next_to(p, DOWN, buff=0.2)
        self.play(FadeIn(p), FadeIn(nm))
        self.cue("first programmers")
        tapeb = VGroup(*[Rectangle(width=0.5, height=0.5, stroke_width=1, stroke_color=BG, fill_color=PAPER, fill_opacity=1) for _ in range(10)]).arrange(RIGHT, buff=0)
        holes = VGroup(*[Dot(sq.get_center() + UP * (0.12 if i % 3 else -0.12), radius=0.06, color=BG) for i, sq in enumerate(tapeb)])
        strip = VGroup(tapeb, holes).move_to(RIGHT * 1.0 + UP * 1.9)
        pl = label("programs on punched paper tape", 26, MUTED).next_to(strip, DOWN, buff=0.15)
        self.play(FadeIn(strip, shift=LEFT), FadeIn(pl))
        self.cue("Navy calculations")
        nums = VGroup(*[mono(s, 28, GREEN_C) for s in ["0.70711", "1.41421", "3.14159"]]).arrange(DOWN, buff=0.12).move_to(RIGHT * 3.6 + DOWN * 0.4)
        self.play(LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.3))
        self.cue("manual")
        bk = book(["A MANUAL", "OF OPERATION", "for the", "Automatic Sequence", "Controlled Calculator"], 2.8, 3.2).move_to(RIGHT * 0.6 + DOWN * 0.6)
        self.play(FadeOut(pl), FadeIn(bk, shift=UP * 0.3))
        self.cue("1946")
        yr = pill("1946", ACCENT, 30).next_to(bk, UP, buff=0.15)
        self.play(FadeIn(yr))
        self.cue("first computer manual")
        tag = label("often called the first computer manual", 26, ACCENT).next_to(bk, DOWN, buff=0.15)
        self.play(FadeIn(tag), FadeOut(strip))
        self.cue("civilian")
        self.play(FadeOut(nums))
        c = card([("After the war", 26, MUTED, NORMAL), ("research fellow", 30, INK, BOLD), ("at Harvard", 28, INK, NORMAL)], 3.0).move_to(RIGHT * 3.9 + DOWN * 0.4)
        self.play(FadeIn(c, shift=LEFT * 0.2), p.animate.set_color(ACCENT))
        self.finish()


class MarkTwo(TimedScene):
    def construct(self):
        head = label("The Navy wanted something faster", 34, MUTED).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        self.cue("Mark II")
        bars = bars_compare([1, 12], ["MARK I", "MARK II"], [MUTED, ACCENT], 5.6).move_to(UP * 0.8)
        bars[1][1].stretch_to_fit_width(0.01).align_to(bars[0][1], LEFT)
        self.play(FadeIn(bars[0]), FadeIn(bars[1][0]))
        self.cue("twelve times")
        full = Rectangle(width=5.6, height=0.55, stroke_width=0, fill_color=ACCENT, fill_opacity=1).align_to(bars[0][1], LEFT).set_y(bars[1][1].get_y())
        self.play(Transform(bars[1][1], full), run_time=1.2)
        x12 = title("× 12", 64, ACCENT).next_to(bars, DOWN, buff=0.3)
        self.play(FadeIn(x12, scale=1.3))
        self.cue("summer")
        yr = pill("summer 1947", GREEN_C, 30).move_to(LEFT * 2.6 + DOWN * 1.6)
        self.play(FadeIn(yr), FadeOut(x12))
        self.cue("Hopper")
        p = VGroup(person(ACCENT, 1.0), label("Hopper", 24, ACCENT)).arrange(DOWN, buff=0.1).move_to(RIGHT * 0.2 + DOWN * 1.5)
        self.play(FadeIn(p, shift=UP * 0.2))
        self.cue("relays")
        r = relay(0.38).move_to(RIGHT * 3.1 + DOWN * 1.5)
        rl = label("relays", 26, INK, BOLD).next_to(r, DOWN, buff=0.08)
        self.play(FadeIn(r), FadeIn(rl))
        self.finish()


class Relay(TimedScene):
    def construct(self):
        head = label("A relay: a switch that flips itself", 34, MUTED).to_edge(UP, buff=0.4)
        r = relay(1.0).move_to(DOWN * 0.3)
        self.play(FadeIn(head), FadeIn(r))
        self.cue("coil")
        cl = label("coil", 28, ACCENT, BOLD).next_to(r.coil, DOWN, buff=0.15)
        self.play(FadeIn(cl), r.coil[1].animate.set_stroke(RED_C), run_time=0.6)
        self.cue("magnet")
        arcs = VGroup(*[Arc(radius=0.9 + 0.25 * i, start_angle=PI * 0.35, angle=PI * 0.3, color=BLUE_C, stroke_width=4)
                        .move_to(r.coil.get_top() + UP * (0.05 + 0.12 * i)) for i in range(3)])
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.2))
        self.cue("pulls")
        self.play(Rotate(r.arm, r.close_angle, about_point=r.pivot.get_center()),
                  r.c_top.animate.shift(DOWN * 0.62), run_time=0.7)
        self.cue("closed")
        self.play(r.lamp.animate.set_fill(ACCENT, 1), r.wire.animate.set_stroke(ACCENT, 6))
        one = VGroup(label("closed", 30, GREEN_C, BOLD), title("1", 90, GREEN_C)).arrange(DOWN, buff=0.05).move_to(RIGHT * 3.8 + UP * 1.4)
        self.play(FadeIn(one, scale=1.2))
        self.cue("open")
        self.play(Rotate(r.arm, -r.close_angle, about_point=r.pivot.get_center()), r.c_top.animate.shift(UP * 0.62),
                  r.lamp.animate.set_fill(PANEL, 1), r.wire.animate.set_stroke(MUTED, 4), FadeOut(arcs),
                  r.coil[1].animate.set_stroke(ACCENT), run_time=0.7)
        zero = VGroup(label("open", 30, RED_C, BOLD), title("0", 90, RED_C)).arrange(DOWN, buff=0.05).move_to(LEFT * 3.8 + UP * 1.4)
        self.play(FadeIn(zero, scale=1.2))
        self.cue("Thousands")
        self.play(FadeOut(VGroup(r, cl, one, zero)))
        grid = VGroup(*[relay(0.16) for _ in range(40)]).arrange_in_grid(5, 8, buff=0.25).move_to(DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.02), run_time=1.0)
        rng = np.random.RandomState(2)
        for _ in range(4):
            idx = rng.choice(40, 14, replace=False)
            self.play(*[grid[i].lamp.animate.set_fill(ACCENT, 1) for i in idx], run_time=0.3)
            self.play(*[grid[i].lamp.animate.set_fill(PANEL, 1) for i in idx], run_time=0.3)
        self.finish()


class WhyMoth(TimedScene):
    def construct(self):
        r = relay(1.0).move_to(DOWN * 0.2)
        self.play(FadeIn(r))
        self.cue("moth")
        mo = moth(0.42).move_to(r.c_bot.get_center() + UP * 0.32 + RIGHT * 3.0)
        self.play(mo.animate.move_to(r.c_bot.get_center() + UP * 0.3), run_time=1.2)
        self.cue("can't close")
        self.play(r.coil[1].animate.set_stroke(RED_C), run_time=0.3)
        for _ in range(2):
            self.play(Rotate(r.arm, r.close_angle * 0.45, about_point=r.pivot.get_center()), r.c_top.animate.shift(DOWN * 0.28), run_time=0.35)
            self.play(Rotate(r.arm, -r.close_angle * 0.45, about_point=r.pivot.get_center()), r.c_top.animate.shift(UP * 0.28), run_time=0.35)
        self.cue("current")
        x = cross(r.wire.get_center() + RIGHT * 2.0 + UP * 1.1, s=1.2)
        nc = label("no current", 30, RED_C, BOLD).to_edge(UP, buff=0.5)
        self.play(Create(x), FadeIn(nc))
        self.cue("broken switch")
        self.play(Indicate(mo, color=RED_C, scale_factor=1.4))
        self.cue("wrong")
        self.play(FadeOut(nc), VGroup(r, mo, x).animate.scale(0.6).shift(LEFT * 2.6))
        sums = VGroup(mono("2 + 2 = 4", 40, GREEN_C), mono("2 + 2 = 0", 40, RED_C)).arrange(DOWN, buff=0.4).move_to(RIGHT * 2.8)
        self.play(FadeIn(sums[0]))
        self.play(ReplacementTransform(sums[0].copy(), sums[1]))
        self.play(sums[0].animate.set_opacity(0.3), Circumscribe(sums[1], color=RED_C))
        self.finish()


class Logbook(TimedScene):
    def construct(self):
        pg = page(8.4, 5.0, 9).move_to(UP * 0.5)
        hd = label("Operators' log", 30, MUTED).next_to(pg, UP, buff=0.1)
        self.play(FadeIn(pg), FadeIn(hd))
        self.cue("each run")
        rows = pg[1]
        scrib = VGroup()
        for i in range(4):
            y = rows[i].get_y() + 0.14
            s = VGroup(Line(ORIGIN, RIGHT * 0.6), Line(ORIGIN, RIGHT * (2.2 + 0.7 * (i % 3)))).set_stroke("#7D8799", 5)
            s[0].move_to([pg.get_left()[0] + 0.55, y, 0])
            s[1].move_to([pg.get_left()[0] + 1.4 + s[1].width / 2, y, 0])
            scrib.add(s)
        self.play(LaggedStart(*[Create(s) for s in scrib], lag_ratio=0.3), run_time=1.6)
        self.cue("fifteen")
        y = rows[4].get_y() + 0.16
        t = hand("1545", 30).move_to([pg.get_left()[0] + 0.55, y, 0])
        self.play(FadeIn(t))
        self.cue("relay number seventy")
        e1 = hand("Relay #70 Panel F", 32).next_to(t, RIGHT, buff=0.45)
        self.play(AddTextLetterByLetter(e1), run_time=1.0)
        self.cue("moth in relay")
        e2 = hand("(moth) in relay.", 32).next_to(e1, RIGHT, buff=0.2)
        self.play(AddTextLetterByLetter(e2), run_time=0.8)
        self.cue("Below")
        mo = moth(0.45).rotate(-0.25).move_to([pg.get_center()[0] + 0.3, rows[6].get_y() - 0.05, 0])
        self.play(FadeIn(mo, shift=DOWN * 0.3))
        self.cue("tape")
        t1 = tape(1.1, 0.3, 0.55).move_to(mo).shift(LEFT * 0.35 + UP * 0.2)
        t2 = tape(1.1, 0.3, 0.55).move_to(mo).shift(RIGHT * 0.35 + DOWN * 0.2)
        self.play(FadeIn(t1), FadeIn(t2))
        self.finish()


class Joke(TimedScene):
    def construct(self):
        q = VGroup(label("\"First", 52, INK), label("actual", 52, INK, BOLD), label("case of bug being found.\"", 52, INK)).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        if q.width > 9.0:
            q.scale_to_fit_width(9.0)
        q.move_to(UP * 1.6)
        self.play(FadeIn(q))
        self.cue("Actual")
        self.play(q[1].animate.set_color(ACCENT), Circumscribe(q[1], color=ACCENT))
        ul = Line(q[1].get_corner(DL), q[1].get_corner(DR), color=ACCENT, stroke_width=6).shift(DOWN * 0.12)
        self.play(Create(ul))
        self.cue("new word")
        nw = label("a new word?", 36, MUTED).move_to(LEFT * 2.6 + DOWN * 0.2)
        self.play(FadeIn(nw))
        self.play(Create(cross(nw, s=1.4)))
        self.cue("hidden fault")
        bw = card([("bug =", 30, MUTED, NORMAL), ("a hidden fault", 34, INK, BOLD)], 3.6).move_to(RIGHT * 2.4 + DOWN * 0.2)
        self.play(FadeIn(bw, shift=LEFT * 0.2))
        self.cue("real one")
        mo = moth(0.7).move_to(DOWN * 1.9)
        self.play(FadeIn(mo, scale=0.3))
        self.cue("joke")
        s = stamp("THE JOKE", GREEN_C, 60, -0.08).next_to(mo, RIGHT, buff=0.5)
        self.play(FadeIn(s, scale=1.5))
        self.finish()


class Edison(TimedScene):
    def construct(self):
        yr = year_title("1878", 90, ACCENT)
        self.play(FadeIn(yr, shift=DOWN * 0.2))
        self.cue("Edison")
        e = VGroup(person(INK, 1.6), label("Thomas Edison", 28, INK, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 3.4 + UP * 0.2)
        self.play(FadeIn(e, shift=RIGHT * 0.3))
        self.cue("Puskas")
        pu = VGroup(person(MUTED, 1.6), label("Theodore Puskas", 28, INK, BOLD)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.4 + UP * 0.2)
        env = Rectangle(width=0.9, height=0.6, stroke_color=INK, stroke_width=2, fill_color=PAPER, fill_opacity=1).move_to(e.get_center() + RIGHT * 1.2)
        flap = polyline([env.get_corner(UL), env.get_center(), env.get_corner(UR)], INKPEN, 2)
        letter = VGroup(env, flap)
        self.play(FadeIn(pu, shift=LEFT * 0.3), FadeIn(letter))
        self.play(letter.animate.move_to(pu.get_center() + LEFT * 1.2), run_time=1.0)
        self.cue("Bugs")
        self.play(FadeOut(letter), VGroup(e, pu).animate.scale(0.7).shift(UP * 0.7))
        qt = VGroup(label("\"Bugs\" — as such little faults", 40, INK),
                    label("and difficulties are called —", 40, INK),
                    label("show themselves.", 40, INK)).arrange(DOWN, buff=0.12)
        box = SurroundingRectangle(qt, color=ACCENT, buff=0.3, corner_radius=0.15, stroke_width=3).set_fill(PANEL, 1)
        g = VGroup(box, qt).move_to(DOWN * 1.45)
        if g.width > 9.0:
            g.scale_to_fit_width(9.0)
        self.play(FadeIn(g, shift=UP * 0.2))
        self.cue("show")
        self.play(qt[0].animate.set_color(ACCENT), run_time=0.4)
        self.finish()


class Intuition(TimedScene):
    def construct(self):
        head = label("How every invention goes, said Edison", 32, MUTED).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        self.cue("burst")
        s1 = VGroup(Star(8, outer_radius=0.8, inner_radius=0.35, color=ACCENT, fill_opacity=1), label("an idea", 30, INK, BOLD))
        s1[1].next_to(s1[0], DOWN, buff=0.2)
        s1.move_to(LEFT * 4.2 + UP * 0.2)
        self.play(FadeIn(s1, scale=0.3))
        self.cue("go wrong")
        xs = VGroup(*[cross(ORIGIN, s=0.8) for _ in range(3)]).arrange(RIGHT, buff=0.15)
        s2 = VGroup(xs, label("things go wrong", 30, INK, BOLD)).arrange(DOWN, buff=0.35).move_to(LEFT * 0.2 + UP * 0.2)
        a1 = Arrow(s1.get_right(), s2.get_left(), color=MUTED, buff=0.2)
        self.play(GrowArrow(a1), LaggedStart(*[Create(x) for x in xs], lag_ratio=0.3), FadeIn(s2[1]))
        self.cue("months")
        cal = VGroup(*[Square(0.32, stroke_color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1) for _ in range(12)]).arrange_in_grid(3, 4, buff=0.06)
        s3 = VGroup(cal, label("months of work", 30, INK, BOLD)).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.9 + UP * 0.2)
        a2 = Arrow(s2.get_right(), s3.get_left(), color=MUTED, buff=0.2)
        self.play(GrowArrow(a2), FadeIn(s3))
        self.play(LaggedStart(*[c.animate.set_fill(ACCENT, 0.8) for c in cal], lag_ratio=0.08), run_time=1.4)
        self.cue("bugs")
        b = title("= BUGS", 72, RED_C).next_to(s2, DOWN, buff=0.4)
        self.play(FadeIn(b, scale=1.3), Indicate(xs, color=RED_C))
        self.finish()


class OldBugs(TimedScene):
    def construct(self):
        axis = Line(LEFT * 6, RIGHT * 6, color=MUTED, stroke_width=4).move_to(DOWN * 0.2)
        self.play(Create(axis))
        pts = {"1878": -5.0, "1924": -1.7, "1931": 1.4, "WWII": 4.6}
        dots = {k: Dot([x, -0.2, 0], radius=0.12, color=ACCENT) for k, x in pts.items()}
        lab0 = label("1878 · Edison", 26, MUTED).next_to(dots["1878"], DOWN, buff=0.2)
        self.play(FadeIn(dots["1878"]), FadeIn(lab0))
        self.cue("1924")
        c1 = card([("1924", 30, ACCENT, BOLD), ("phone company", 24, INK, NORMAL), ("cartoon:", 24, INK, NORMAL), ("\"bug hunter\"", 26, INK, BOLD)], 2.6).next_to(dots["1924"], UP, buff=0.3)
        self.play(FadeIn(dots["1924"]), FadeIn(c1, shift=UP * 0.2))
        self.cue("1931")
        c2 = card([("1931", 30, ACCENT, BOLD), ("pinball ad:", 24, INK, NORMAL), ("\"No bugs in", 26, INK, BOLD), ("this game!\"", 26, INK, BOLD)], 2.6).next_to(dots["1931"], DOWN, buff=0.3)
        self.play(FadeIn(dots["1931"]), FadeIn(c2, shift=DOWN * 0.2))
        self.cue("World War Two")
        c3 = card([("WWII", 30, ACCENT, BOLD), ("faulty military", 24, INK, NORMAL), ("equipment:", 24, INK, NORMAL), ("\"bugs\"", 26, INK, BOLD)], 2.6).next_to(dots["WWII"], UP, buff=0.3)
        self.play(FadeIn(dots["WWII"]), FadeIn(c3, shift=UP * 0.2))
        self.cue("bugs")
        self.play(*[Indicate(c, color=ACCENT, scale_factor=1.05) for c in (c1, c2, c3)])
        self.finish()


class Debug(TimedScene):
    def construct(self):
        d = card([("debugging", 48, ACCENT, BOLD), ("older than the moth", 28, INK, NORMAL)], 5.0).move_to(UP * 1.8)
        self.play(FadeIn(d, shift=DOWN * 0.2))
        self.cue("1945")
        yr = pill("1945", GREEN_C, 34).next_to(d, RIGHT, buff=0.3)
        if yr.get_right()[0] > 6.6:
            yr.next_to(d, DOWN, buff=0.2)
        self.play(FadeIn(yr, scale=1.3))
        self.cue("Royal Aeronautical")
        j = label("Journal of the Royal Aeronautical Society", 28, MUTED).next_to(d, DOWN, buff=0.35)
        self.play(FadeIn(j))
        self.cue("engines")
        eng = VGroup(Circle(radius=0.55, stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1),
                     *[Line(ORIGIN, UP * 0.5, color=INK, stroke_width=4).rotate(a * TAU / 6, about_point=ORIGIN) for a in range(6)])
        eng.move_to(LEFT * 4.6 + DOWN * 1.3)
        self.play(FadeIn(eng), Rotate(eng, PI, run_time=1.2))
        self.cue("type test")
        steps = VGroup(pill("type test", BLUE_C, 28, INK), pill("flight test", BLUE_C, 28, INK), pill("debugging", ACCENT, 28)).arrange(RIGHT, buff=0.55)
        steps.next_to(eng, RIGHT, buff=0.5)
        arrs = VGroup(*[Arrow(steps[i].get_right(), steps[i + 1].get_left(), buff=0.05, color=MUTED, stroke_width=4) for i in range(2)])
        self.play(FadeIn(steps[0]))
        self.cue("flight test")
        self.play(GrowArrow(arrs[0]), FadeIn(steps[1]))
        self.cue("and debugging")
        self.play(GrowArrow(arrs[1]), FadeIn(steps[2], scale=1.3))
        self.finish()


class Myth(TimedScene):
    def construct(self):
        head = title("THE MYTH", 72, RED_C).to_edge(UP, buff=0.35)
        p = person(ACCENT, 1.8).move_to(LEFT * 3.3 + DOWN * 0.2)
        pn = label("Grace Hopper", 26, ACCENT, BOLD).next_to(p, DOWN, buff=0.15)
        self.play(FadeIn(head), FadeIn(p), FadeIn(pn))
        rows = VGroup(label("invented the word \"bug\"", 32, INK), label("found the moth", 32, INK),
                      label("wrote the logbook", 32, INK)).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(RIGHT * 1.3 + UP * 0.4)
        marks, extras = [], []
        for key, i in (("word bug", 0), ("find this moth", 1), ("not even hers", 2)):
            self.cue(key)
            mk = cross(ORIGIN, s=0.8).next_to(rows[i], LEFT, buff=0.3)
            extra = [label("probably not", 24, RED_C).next_to(rows[i], DOWN, buff=0.08).align_to(rows[i], LEFT)] if i == 2 else []
            self.play(FadeIn(rows[i]), Create(mk), *[FadeIn(x) for x in extra])
            marks.append(mk)
            extras += extra
        self.cue("loved the story")
        self.play(FadeOut(VGroup(rows, *marks, *extras, head)))
        bub = RoundedRectangle(corner_radius=0.3, width=2.4, height=1.4, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1).next_to(p, UR, buff=0.0).shift(LEFT * 0.3)
        mo = moth(0.45).move_to(bub)
        self.play(FadeIn(bub), FadeIn(mo))
        self.cue("decades")
        ring_dots = VGroup()
        for k, r in enumerate([1.6, 2.6, 3.6]):
            for a in np.linspace(0, TAU, 6 + 4 * k, endpoint=False):
                ring_dots.add(Dot(bub.get_center() + RIGHT * 1.6 + np.array([np.cos(a) * r, np.sin(a) * r * 0.6, 0]), radius=0.09, color=ACCENT))
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in ring_dots], lag_ratio=0.02), run_time=1.6)
        self.cue("spread")
        self.play(ring_dots.animate.set_color(INK), Flash(bub.get_center(), color=ACCENT, flash_radius=1.2))
        self.finish()


class DateMix(TimedScene):
    def construct(self):
        head = label("Even the date got scrambled", 34, MUTED).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        self.cue("1945")
        a = title("1945", 110, MUTED).move_to(LEFT * 2.8 + UP * 0.6)
        al = label("many retellings", 28, MUTED).next_to(a, DOWN, buff=0.1)
        self.play(FadeIn(a), FadeIn(al))
        self.cue("wasn't complete")
        m = pill("Mark II complete: summer 1947", BLUE_C, 28, INK).move_to(DOWN * 1.4)
        self.play(FadeIn(m), Create(cross(a, s=1.8)))
        self.cue("logbook page")
        b = title("1947", 110, GREEN_C).move_to(RIGHT * 2.8 + UP * 0.6)
        bl = label("the logbook page", 28, GREEN_C).next_to(b, DOWN, buff=0.1)
        self.play(FadeIn(b), FadeIn(bl))
        self.play(Create(tick(s=1.2).next_to(b, RIGHT, buff=0.2)))
        self.cue("1981")
        self.play(FadeOut(m))
        c = card([("1981", 30, ACCENT, BOLD), ("Hopper: \"The First Bug\"", 30, INK, BOLD), ("in a computing history journal", 24, MUTED, NORMAL)], 5.6).move_to(DOWN * 1.6)
        self.play(FadeIn(c, shift=UP * 0.2))
        self.finish()


class RealDebug(TimedScene):
    def construct(self):
        head = title("WHAT IS A BUG?", 70, INK).to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        self.cue("exactly")
        did = card([("what it does", 32, INK, BOLD)], 3.4, BLUE_C).move_to(LEFT * 2.4 + UP * 0.9)
        meant = card([("what you meant", 32, INK, BOLD)], 3.4, GREEN_C).move_to(RIGHT * 2.4 + UP * 0.9)
        self.play(FadeIn(did))
        self.cue("not what you meant")
        neq = title("≠", 90, RED_C).move_to(UP * 0.9)
        self.play(FadeIn(meant), FadeIn(neq, scale=1.4))
        self.cue("detective")
        self.play(FadeOut(VGroup(did, meant, neq)), Transform(head, title("DEBUGGING", 70, ACCENT).to_edge(UP, buff=0.35)))
        names = ["make it happen again", "narrow it down", "fix it", "test again"]
        boxes = VGroup(*[card([(n, 28, INK, BOLD)], 3.6, MUTED) for n in names])
        pos = [LEFT * 2.3 + UP * 0.9, RIGHT * 2.3 + UP * 0.9, RIGHT * 2.3 + DOWN * 1.0, LEFT * 2.3 + DOWN * 1.0]
        for b, p in zip(boxes, pos):
            b.move_to(p)
        arr = VGroup(Arrow(pos[0] + RIGHT * 1.9, pos[1] + LEFT * 1.9, buff=0, color=MUTED),
                     Arrow(pos[1] + DOWN * 0.45, pos[2] + UP * 0.45, buff=0, color=MUTED),
                     Arrow(pos[2] + LEFT * 1.9, pos[3] + RIGHT * 1.9, buff=0, color=MUTED),
                     Arrow(pos[3] + UP * 0.45, pos[0] + DOWN * 0.45, buff=0, color=MUTED))
        for i, key in enumerate(["happen again", "narrow down", "fix it", "test again"]):
            self.cue(key)
            anims = [FadeIn(boxes[i], shift=UP * 0.15), boxes[i][0].animate.set_stroke(ACCENT, 4)]
            if i > 0:
                anims += [GrowArrow(arr[i - 1]), boxes[i - 1][0].animate.set_stroke(MUTED, 3)]
            self.play(*anims, run_time=0.6)
        self.play(GrowArrow(arr[3]), run_time=0.5)
        self.finish()


class PanelF(TimedScene):
    def construct(self):
        m = machine(6, 1.2, 2.3).move_to(UP * 0.2)
        cap = label("the whole machine", 30, MUTED).to_edge(UP, buff=0.4)
        self.play(FadeIn(m), FadeIn(cap))
        self.cue("one panel")
        f = m[5]
        self.play(*[c.animate.set_opacity(0.15) for c in m[:5]], f.box.animate.set_stroke(ACCENT, 6),
                  Transform(cap, label("one panel", 30, ACCENT).to_edge(UP, buff=0.4)))
        self.cue("one relay")
        self.play(FadeOut(m[:5]), f.animate.scale(1.5).move_to(ORIGIN + DOWN * 0.1),
                  Transform(cap, label("one relay", 30, ACCENT).to_edge(UP, buff=0.4)))
        cell = f.cells[7]
        ring = Circle(radius=0.35, color=ACCENT, stroke_width=6).move_to(cell)
        self.play(Create(ring))
        self.cue("one insect")
        self.play(FadeOut(f), FadeOut(ring), Transform(cap, label("one insect", 30, ACCENT).to_edge(UP, buff=0.4)))
        mo = moth(1.3).move_to(UP * 0.2)
        self.play(FadeIn(mo, scale=0.3))
        self.cue("ruled something out")
        sus = VGroup(*[cross(ORIGIN, MUTED, 6, 0.7) for _ in range(5)]).arrange(RIGHT, buff=0.5).move_to(DOWN * 2.0)
        self.play(LaggedStart(*[Create(s) for s in sus], lag_ratio=0.2))
        self.cue("one suspect")
        self.play(Circumscribe(mo, color=ACCENT, shape=Circle))
        self.cue("same way")
        self.play(FadeOut(sus), FadeIn(label("every programmer, every day", 32, INK, BOLD).move_to(DOWN * 2.0)))
        self.finish()


class Modern(TimedScene):
    def construct(self):
        win = RoundedRectangle(corner_radius=0.15, width=8.4, height=4.6, stroke_color=MUTED, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(UP * 0.5)
        code = ["total = 0", "for x in prices:", "    total = total + x", "tax = total * 0.2", "print(total + tax)"]
        lines = VGroup(*[mono(c, 30, INK) for c in code]).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(win).shift(LEFT * 0.4 + UP * 0.1)
        nums = VGroup(*[mono(str(i + 1), 26, MUTED).next_to(lines[i], LEFT, buff=0.5) for i in range(5)])
        self.play(FadeIn(win), FadeIn(lines), FadeIn(nums))
        self.cue("breakpoint")
        bp = Dot(radius=0.14, color=RED_C).next_to(nums[2], LEFT, buff=0.2)
        self.play(FadeIn(bp, scale=2))
        bl = label("breakpoint: pause here", 26, RED_C).next_to(win, DOWN, buff=0.15)
        self.play(FadeIn(bl))
        self.cue("step through")
        hl = SurroundingRectangle(lines[0], color=ACCENT, buff=0.08)
        self.play(Create(hl))
        for i in range(1, 4):
            self.play(Transform(hl, SurroundingRectangle(lines[i], color=ACCENT, buff=0.08)), run_time=0.4)
        self.cue("logs")
        self.play(FadeOut(bl), FadeOut(hl), win.animate.set_opacity(0.4), lines.animate.set_opacity(0.4), nums.animate.set_opacity(0.4), bp.animate.set_opacity(0.4))
        lg = page(5.6, 2.4, 5).move_to(DOWN * 1.2)
        le = VGroup(mono("15:45 start", 24, INKPEN), mono("15:46 total = 120", 24, INKPEN)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(lg)
        self.play(FadeIn(lg, shift=UP * 0.3), FadeIn(le))
        self.cue("minutes")
        tm = pill("minutes", GREEN_C, 30).move_to(LEFT * 4.6 + UP * 2.6)
        self.play(FadeIn(tm))
        self.cue("weeks")
        tw = pill("weeks", RED_C, 30, INK).move_to(RIGHT * 4.6 + UP * 2.6)
        self.play(FadeIn(tw))
        self.cue("logbook")
        self.play(Indicate(lg, color=ACCENT, scale_factor=1.05))
        self.finish()


class Compiler(TimedScene):
    def construct(self):
        head = label("Hopper's real legacy", 34, MUTED).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        self.cue("1949")
        c = card([("1949", 30, ACCENT, BOLD), ("joins the company", 26, INK, NORMAL), ("building UNIVAC", 30, INK, BOLD)], 3.6).move_to(LEFT * 3.6 + UP * 1.4)
        self.play(FadeIn(c, shift=RIGHT * 0.2))
        self.cue("compilers")
        src = card([("ADD PRICE TO TOTAL", 26, INK, BOLD)], 3.6, BLUE_C).move_to(LEFT * 3.8 + DOWN * 1.0)
        comp = card([("COMPILER", 32, ACCENT, BOLD)], 2.4).move_to(DOWN * 1.0)
        out = VGroup(*[mono(s, 26, GREEN_C) for s in ["0110 1001", "1000 0111", "0011 1100"]]).arrange(DOWN, buff=0.1).move_to(RIGHT * 3.9 + DOWN * 1.0)
        self.play(FadeIn(comp, scale=1.2))
        self.cue("human-friendly")
        a1 = Arrow(src.get_right(), comp.get_left(), color=MUTED, buff=0.1)
        self.play(FadeIn(src), GrowArrow(a1))
        self.cue("machine code")
        a2 = Arrow(comp.get_right(), out.get_left(), color=MUTED, buff=0.15)
        self.play(GrowArrow(a2), LaggedStart(*[FadeIn(o) for o in out], lag_ratio=0.3))
        self.cue("COBOL")
        cb = card([("COBOL", 40, ACCENT, BOLD), ("1959", 30, INK, NORMAL)], 2.8).move_to(RIGHT * 3.4 + UP * 1.4)
        self.play(FadeIn(cb, scale=1.2))
        self.finish()


class Nanosecond(TimedScene):
    def construct(self):
        p = VGroup(person(ACCENT, 1.8), label("Grace Hopper", 26, ACCENT, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 4.2 + UP * 0.6)
        self.play(FadeIn(p))
        self.cue("faster")
        q = label("\"Why can't computers be faster?\"", 32, INK).move_to(RIGHT * 1.2 + UP * 2.2)
        self.play(FadeIn(q))
        self.cue("wire")
        w = Line(LEFT * 3.0, RIGHT * 3.0, color=ACCENT, stroke_width=10).move_to(RIGHT * 1.0 + DOWN * 0.1)
        self.play(Create(w), run_time=0.8)
        self.cue("thirty")
        br = Brace(w, DOWN, color=INK)
        bt = label("about 30 cm  (11.8 inches)", 30, INK, BOLD).next_to(br, DOWN, buff=0.1)
        self.play(GrowFromCenter(br), FadeIn(bt))
        self.cue("travels")
        sp = Dot(w.get_start(), radius=0.16, color=BLUE_C)
        self.play(FadeIn(sp))
        self.play(MoveAlongPath(sp, w), run_time=1.0, rate_func=linear)
        self.cue("nanosecond")
        ns = title("1 NANOSECOND", 70, BLUE_C).move_to(DOWN * 2.0).shift(UP * 0.0)
        self.play(FadeOut(br), FadeOut(bt), FadeIn(ns, scale=1.2))
        self.cue("billionth")
        bil = label("one billionth of a second", 30, MUTED).next_to(w, UP, buff=0.3)
        self.play(FadeIn(bil))
        self.finish()


class Admiral(TimedScene):
    def construct(self):
        p = VGroup(person(BLUE_C, 2.0), label("Rear Admiral Hopper", 28, INK, BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 3.8 + UP * 0.4)
        stars = VGroup(*[Star(5, outer_radius=0.14, color=ACCENT, fill_opacity=1) for _ in range(1)]).move_to(p[0][1].get_top() + DOWN * 0.25)
        self.play(FadeIn(p))
        self.cue("1986")
        c1 = card([("1986", 30, ACCENT, BOLD), ("retires, aged 79", 28, INK, NORMAL)], 4.6).move_to(RIGHT * 2.0 + UP * 2.0)
        self.play(FadeIn(c1, shift=LEFT * 0.2), FadeIn(stars, scale=2))
        self.cue("oldest")
        o = label("oldest commissioned officer in the US Navy", 24, MUTED).next_to(c1, DOWN, buff=0.12)
        self.play(FadeIn(o))
        self.cue("1992")
        c2 = card([("1992", 30, MUTED, BOLD), ("dies on New Year's Day", 28, INK, NORMAL)], 4.6).next_to(o, DOWN, buff=0.25)
        self.play(FadeIn(c2, shift=LEFT * 0.2))
        self.cue("2016")
        c3 = card([("2016", 30, ACCENT, BOLD), ("Presidential Medal of Freedom", 26, INK, NORMAL)], 4.6).next_to(c2, DOWN, buff=0.25)
        self.play(FadeIn(c3, shift=LEFT * 0.2))
        self.cue("destroyer")
        hull = Polygon([-1.6, 0, 0], [1.8, 0, 0], [1.4, -0.4, 0], [-1.3, -0.4, 0], stroke_width=0, fill_color="#5A6478", fill_opacity=1)
        deck = VGroup(Rectangle(width=0.9, height=0.35, stroke_width=0, fill_color="#5A6478", fill_opacity=1).move_to([-0.2, 0.17, 0]),
                      Rectangle(width=0.3, height=0.45, stroke_width=0, fill_color="#5A6478", fill_opacity=1).move_to([-0.1, 0.55, 0]))
        sh = VGroup(hull, deck).move_to(LEFT * 3.8 + DOWN * 2.0)
        sl = label("USS Hopper", 24, INK, BOLD).next_to(sh, RIGHT, buff=0.2)
        self.play(FadeIn(sh, shift=RIGHT * 0.4), FadeIn(sl))
        self.finish()


class Callback(TimedScene):
    def construct(self):
        frame = RoundedRectangle(corner_radius=0.1, width=7.0, height=4.4, stroke_color=ACCENT, stroke_width=6, fill_color=PANEL, fill_opacity=1).move_to(UP * 0.4)
        pg = page(6.2, 3.6, 7).move_to(frame)
        self.play(FadeIn(frame), FadeIn(pg))
        self.cue("Smithsonian")
        mu = VGroup(label("Smithsonian", 30, ACCENT, BOLD), label("National Museum of American History", 24, ACCENT)).arrange(DOWN, buff=0.06).next_to(frame, DOWN, buff=0.15)
        self.play(FadeIn(mu))
        self.cue("still taped")
        mo = moth(0.6).rotate(-0.2).move_to(pg.get_center() + UP * 0.3)
        t1 = tape(1.3, 0.34, 0.55).move_to(mo).shift(LEFT * 0.45 + UP * 0.25)
        t2 = tape(1.3, 0.34, 0.55).move_to(mo).shift(RIGHT * 0.45 + DOWN * 0.25)
        note = hand("First actual case of bug being found.", 28).move_to(pg.get_center() + DOWN * 1.0)
        self.play(FadeIn(mo, scale=0.5), FadeIn(t1), FadeIn(t2), FadeIn(note))
        self.cue("first bug")
        g = VGroup(frame, pg, mo, t1, t2, note)
        self.play(FadeOut(mu), g.animate.scale(0.55).move_to(UP * 1.9))
        nf = title("NOT THE FIRST BUG", 64, MUTED).move_to(DOWN * 0.4)
        self.play(FadeIn(nf))
        self.cue("seventy years")
        span = VGroup(title("1878", 50, MUTED), Arrow(LEFT, RIGHT, color=MUTED, stroke_width=5), title("1947", 50, MUTED)).arrange(RIGHT, buff=0.3).next_to(nf, DOWN, buff=0.3)
        self.play(FadeIn(span))
        self.cue("actual one")
        self.play(FadeOut(span), nf.animate.set_opacity(0.3))
        fa = title("THE FIRST ACTUAL ONE", 70, ACCENT).move_to(DOWN * 1.6)
        if fa.width > 8.8:
            fa.scale_to_fit_width(8.8)
        self.play(FadeIn(fa, scale=1.3))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        head = label("Next time", 34, MUTED).to_edge(UP, buff=0.45)
        self.play(FadeIn(head))
        self.cue("GPS")
        sat = VGroup(Square(0.6, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1),
                     Rectangle(width=1.1, height=0.4, stroke_width=2, stroke_color=INK, fill_color=BLUE_C, fill_opacity=1).shift(LEFT * 0.9),
                     Rectangle(width=1.1, height=0.4, stroke_width=2, stroke_color=INK, fill_color=BLUE_C, fill_opacity=1).shift(RIGHT * 0.9)).move_to(UP * 1.6).rotate(0.2)
        phone = RoundedRectangle(corner_radius=0.15, width=1.0, height=1.8, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(DOWN * 0.4)
        pin = Dot(phone.get_center(), radius=0.14, color=RED_C)
        beam = DashedLine(sat.get_bottom(), phone.get_top(), color=ACCENT)
        self.play(FadeIn(sat), FadeIn(phone), FadeIn(pin), Create(beam))
        self.cue("drift")
        self.play(pin.animate.shift(RIGHT * 0.3 + UP * 0.4), run_time=0.6)
        self.play(pin.animate.shift(LEFT * 0.5 + DOWN * 0.6), run_time=0.6)
        self.cue("Einstein")
        t = title("GPS NEEDS EINSTEIN", 64, ACCENT).move_to(DOWN * 2.1)
        self.play(FadeIn(t, scale=1.2))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: one huge moth, three big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.5 + UP * 0.1
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=0.06)
                        for r in np.linspace(1.0, 4.4, 10)]).move_to(c)
        pg = Rectangle(width=5.4, height=6.6, stroke_width=0, fill_color=PAPER, fill_opacity=1).rotate(0.08).move_to(c)
        rules = VGroup(*[Line(LEFT * 2.4, RIGHT * 2.4, color="#B9B0A0", stroke_width=2).shift(UP * (2.6 - i * 0.65)) for i in range(9)]).rotate(0.08).move_to(c)
        mo = moth(2.8).rotate(-0.25).move_to(c)
        t1 = tape(2.4, 0.6, 0.6).move_to(mo).shift(LEFT * 1.0 + UP * 0.9)
        t2 = tape(2.4, 0.6, 0.6).move_to(mo).shift(RIGHT * 1.0 + DOWN * 0.9)
        self.add(glow, pg, rules, mo, t1, t2)
        yr = Text("1947", font=TITLE_FONT, font_size=56, color=BG, weight=TITLE_WEIGHT)
        p = RoundedRectangle(corner_radius=0.15, width=yr.width + 0.6, height=yr.height + 0.35,
                             stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yr.move_to(p))
        words = VGroup(Text("NOT THE", font=TITLE_FONT, font_size=170, color=INK, weight=TITLE_WEIGHT),
                       Text("FIRST", font=TITLE_FONT, font_size=250, color=ACCENT, weight=TITLE_WEIGHT))
        words.arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.5)
        if left.width > 6.0:
            left.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.5)
        self.add(left)
