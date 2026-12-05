from pipeline.style import *  # noqa: F401,F403
from pipeline.paper import *  # noqa: F401,F403


def case_label(text, size=26):
    """Small typed label on a paper strip, e.g. 'EXHIBIT A'."""
    return note([(text, size, INK_D, "typed")], pad=0.16, seed=len(text))


def counter_title(value, fmt, size=64, color=INK):
    return title(fmt.format(value), size, color)


# ---------- scenes ----------
class Hook(FileScene):
    def construct(self):
        date = note([("04 JUNE 1996", 46, INK_D, "typed")], seed=1, pad=0.25).rotate(-0.04).to_edge(UP, buff=0.35)
        self.play(drop_in(date))
        self.cue("Kourou")
        place = case_label("KOUROU, FRENCH GUIANA").rotate(0.05).next_to(date, DOWN, buff=0.15).shift(RIGHT * 1.2)
        ground = VGroup(*[cutout(Polygon([-6.5, -2.3, 0], [x - 0.9, -1.5 - 0.3 * (i % 2), 0], [x, -1.2 - 0.25 * (i % 3), 0],
                                         [x + 0.9, -1.6, 0], [6.5, -2.3, 0]), "#1E3B2C", "#0E1F17", shadow=False)
                          for i, x in enumerate([-5, -2.6, 2.8, 5.2])])
        pad = cutout(Rectangle(width=2.4, height=0.3), PAPER_2).move_to(DOWN * 2.15)
        self.play(FadeIn(place, shift=DOWN * 0.2), FadeIn(ground, shift=UP * 0.3), FadeIn(pad))
        self.cue("Ariane")
        ship = flying_rocket(2.8)
        ship.flames.set_opacity(0)
        ship.next_to(pad, UP, buff=0)
        self.play(FadeIn(ship.rocket, shift=UP * 0.3))
        self.cue("first")
        self.play(ship.flames.animate.set_opacity(1), run_time=0.3)
        self.play(ship.animate.shift(UP * 0.9), FadeOut(place), run_time=1.6, rate_func=rush_into)
        self.cue("seconds")
        clock = ValueTracker(0)
        t = always_redraw(lambda: title(f"T+{int(clock.get_value()):02d}s", 70, GREEN_C).move_to(LEFT * 4.2 + DOWN * 0.3))
        ok = typed("NOMINAL", 30, GREEN_C).move_to(LEFT * 4.2 + DOWN * 1.1)
        self.add(t)
        self.play(clock.animate.set_value(37), FadeIn(ok), ship.animate.shift(UP * 0.15).scale(0.85), run_time=2.2)
        self.cue("sideways")
        self.remove(t)
        t2 = title("T+37s", 70, RED_C).move_to(LEFT * 4.2 + DOWN * 0.3)
        self.add(t2)
        self.play(FadeOut(ok), Rotate(ship, -1.2), ship.animate.shift(RIGHT * 0.5), run_time=0.8)
        self.cue("apart")
        c = ship.get_center()
        scraps = VGroup(*[sheet(0.35, 0.25, col, seed=i, shadow=False).move_to(c)
                          for i, col in enumerate([PAPER, PAPER_2, ACCENT, PAPER, STRING, PAPER_2, PAPER, ACCENT, PAPER])])
        self.play(Flash(c, color=ACCENT, flash_radius=1.6, num_lines=22), FadeOut(ship), run_time=0.45)
        rng = np.random.RandomState(4)
        self.add(scraps)
        self.play(*[s.animate.shift([rng.uniform(-2.6, 2.6), rng.uniform(-1.4, 1.6), 0]).rotate(rng.uniform(-3, 3))
                    for s in scraps], run_time=1.3)
        self.finish()


class Reveal(FileScene):
    def construct(self):
        board_items = [("ENGINE FAILURE?", -3.7, 1.5, -0.05), ("BAD WEATHER?", 1.3, 1.8, 0.04)]
        notes = VGroup()
        for i, (txt, x, y, a) in enumerate(board_items):
            n = note([(txt, 28, INK_D, "typed")], seed=i + 3, pad=0.22).rotate(a).move_to([x, y, 0])
            notes.add(n)
        self.play(drop_in(notes[0]))
        self.cue("failed")
        x0 = Cross(notes[0], stroke_color=STRING, stroke_width=7)
        self.play(Create(x0), run_time=0.4)
        self.cue("weather")
        self.play(drop_in(notes[1]))
        x1 = Cross(notes[1], stroke_color=STRING, stroke_width=7)
        self.play(Create(x1), run_time=0.4)
        self.cue("single")
        num = typed("32,768", 72, INK_D, BOLD)
        card_ = note([("32,768", 72, INK_D, "typed")], seed=9, pad=0.3, align=ORIGIN).rotate(0.03).move_to(LEFT * 2.2 + DOWN * 1.0)
        p = pin().move_to(card_.get_top() + DOWN * 0.15)
        self.play(drop_in(card_), FadeIn(p, scale=1.5))
        self.cue("box")
        box = cutout(Rectangle(width=2.0, height=1.1), "#16202F", BLUE_C).move_to(RIGHT * 3.4 + DOWN * 1.0)
        bl = typed("16-BIT BOX", 24, BLUE_C).next_to(box, DOWN, buff=0.15)
        self.play(FadeIn(box, shift=LEFT * 0.3), FadeIn(bl))
        s = red_string(p.get_center(), box.get_left() + UP * 0.3)
        self.play(Create(s))
        self.play(Wiggle(card_), box.body.animate.set_stroke(STRING))
        self.cue("open")
        fold = folder("ARIANE 501").move_to(DOWN * 0.2)
        self.play(FadeOut(VGroup(notes, x0, x1, card_, p, box, bl, s)), FadeIn(fold, shift=UP * 0.4))
        conf = rubber_stamp("CASE FILE", RED_C, 54, -0.1).move_to(fold.body.get_center() + DOWN * 0.3)
        stamp_in(self, conf)
        self.finish()


class CaseFile(FileScene):
    def construct(self):
        fold = folder("ARIANE 501", 9.6, 4.6).move_to(DOWN * 0.3)
        self.play(FadeIn(fold))
        self.cue("powerful")
        photo = polaroid(paper_rocket(2.4, shadow=False), 2.8, 3.3, "ARIANE 5", angle=-0.06).move_to(LEFT * 2.8 + DOWN * 0.2)
        tp = tape().move_to(photo.get_top() + DOWN * 0.05)
        self.play(drop_in(photo), FadeIn(tp))
        self.cue("heaviest")
        spec = note([("PURPOSE:", 24, INK_SOFT, "typed"), ("heaviest satellites", 28, INK_D, "typed"),
                     ("into orbit", 28, INK_D, "typed")], seed=5).rotate(0.04).move_to(RIGHT * 2.3 + UP * 0.6)
        self.play(drop_in(spec))
        self.cue("Gleick")
        src = typed("source: James Gleick", 22, INK_D).next_to(spec, DOWN, buff=0.12).align_to(spec, LEFT)
        self.play(FadeIn(src))
        self.cue("ten")
        a = note([("~10 YEARS", 34, INK_D, "typed")], seed=6, pad=0.2).rotate(-0.05).move_to(RIGHT * 1.0 + DOWN * 1.75)
        self.play(drop_in(a))
        self.cue("seven")
        b = note([("~$7 BILLION", 34, STRING, "typed")], seed=7, pad=0.2).rotate(0.06).move_to(RIGHT * 3.9 + DOWN * 1.85)
        self.play(drop_in(b))
        self.finish()


class Payload(FileScene):
    def construct(self):
        sats = VGroup(*[paper_satellite(0.5) for _ in range(4)])
        for s_, pos in zip(sats, [LEFT * 4.8 + UP * 1.5, LEFT * 3.3 + UP * 1.9, LEFT * 4.4 + UP * 0.4, LEFT * 2.9 + UP * 0.8]):
            s_.move_to(pos)
        lab = note([("CLUSTER", 40, INK_D, "title"), ("4 ESA satellites", 24, INK_SOFT, "typed")], seed=2,
                   align=ORIGIN).rotate(-0.04).move_to(LEFT * 3.8 + DOWN * 1.3)
        self.play(LaggedStart(*[FadeIn(s_, shift=DOWN * 0.3) for s_ in sats], lag_ratio=0.2), drop_in(lab))
        self.cue("formation")
        lines = VGroup(*[DashedLine(sats[i].get_center(), sats[j].get_center(), color=MUTED, stroke_width=2)
                         for i, j in [(0, 1), (1, 3), (3, 2), (2, 0)]])
        self.play(Create(lines))
        self.cue("solar")
        sun = cutout(Circle(radius=1.0), ACCENT, "#B07A12").move_to(RIGHT * 5.4 + UP * 0.4)
        earth = cutout(Circle(radius=0.45), BLUE_C, "#1E4E86").move_to(RIGHT * 0.9 + UP * 0.4)
        self.play(FadeIn(sun, scale=0.8), FadeIn(earth, scale=0.8))
        winds = VGroup(*[Arrow(RIGHT * 4.3 + UP * y, RIGHT * 2.4 + UP * y, color=ACCENT, stroke_width=4, buff=0)
                         for y in (1.3, 0.8, 0.3, -0.2, -0.7)])
        self.play(LaggedStart(*[GrowArrow(w) for w in winds], lag_ratio=0.12))
        self.cue("magnetic")
        field = VGroup(*[Ellipse(width=1.5 + i * 0.7, height=1.2 + i * 0.5, color=BLUE_C, stroke_width=3)
                         .move_to(earth).shift(LEFT * i * 0.2) for i in range(3)])
        self.play(LaggedStart(*[Create(f) for f in field], lag_ratio=0.2))
        self.play(Indicate(field, color=ACCENT), winds.animate.shift(LEFT * 0.25))
        self.finish()


class Brain(FileScene):
    def construct(self):
        rk = paper_rocket(3.6).move_to(LEFT * 3.6 + DOWN * 0.3)
        self.play(FadeIn(rk, shift=UP * 0.2))
        self.cue("balance")
        self.play(Rotate(rk, 0.2), run_time=0.5)
        self.play(Rotate(rk, -0.4), run_time=0.6)
        self.play(Rotate(rk, 0.2), run_time=0.5)
        self.cue("computer")
        unit = note([("INERTIAL", 26, INK_D, "typed"), ("REFERENCE UNIT", 26, INK_D, "typed")], seed=3,
                    align=ORIGIN).move_to(RIGHT * 2.6 + UP * 0.9)
        gyro = VGroup(Circle(radius=0.38, color=INK_D, stroke_width=3), Ellipse(width=0.76, height=0.25, color=INK_D, stroke_width=3),
                      Dot(color=STRING)).next_to(unit.text, UP, buff=0.12)
        unit.add(gyro)
        self.play(drop_in(unit))
        link = red_string(rk.core.get_center(), unit.get_left(), sag=0.4)
        self.play(Create(link), Rotate(gyro[1], PI), run_time=0.9)
        self.cue("pointing")
        a1 = Arc(radius=2.2, start_angle=PI / 2 - 0.35, angle=0.7, color=ACCENT, stroke_width=5).move_arc_center_to(rk.get_center())
        q1 = typed("WHICH WAY?", 24, ACCENT).next_to(a1, UP, buff=0.08)
        self.play(Create(a1), FadeIn(q1))
        self.cue("fast")
        q2 = typed("HOW FAST?", 24, GREEN_C).move_to(LEFT * 1.4 + DOWN * 1.6)
        sp = Arrow(rk.get_right() + DOWN * 0.6, q2.get_top(), color=GREEN_C, buff=0.1, stroke_width=4)
        self.play(GrowArrow(sp), FadeIn(q2))
        self.cue("borrowed")
        tag = note([("SOFTWARE: COPIED", 26, INK_D, "typed"), ("FROM ARIANE 4", 26, STRING, "typed")], seed=8).rotate(0.05)
        tag.move_to(RIGHT * 2.8 + DOWN * 1.3)
        self.play(drop_in(tag))
        self.finish()


class HowItSteers(FileScene):
    def construct(self):
        head = title("INERTIAL REFERENCE SYSTEM", 60, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(head, shift=DOWN * 0.2))
        self.cue("gyroscopes")
        gyro = VGroup(Circle(radius=0.75, color=BLUE_C, stroke_width=5), Ellipse(width=1.5, height=0.45, color=BLUE_C, stroke_width=4),
                      Dot(color=BLUE_C))
        g_card = polaroid(gyro, 2.4, 2.6, "TURNS", angle=-0.05).move_to(LEFT * 4.3 + UP * 0.2)
        self.play(drop_in(g_card))
        self.play(Rotate(gyro[1], PI), run_time=0.7)
        self.cue("Accelerometers")
        acc = VGroup(Rectangle(width=1.4, height=0.8, color=GREEN_C, stroke_width=5),
                     Square(0.35, stroke_width=0, fill_color=GREEN_C, fill_opacity=1))
        a_card = polaroid(acc, 2.4, 2.6, "SPEED", angle=0.05).move_to(LEFT * 1.6 + UP * 0.2)
        self.play(drop_in(a_card))
        self.play(acc[1].animate.shift(RIGHT * 0.4), rate_func=there_and_back, run_time=0.6)
        self.cue("two")
        self.play(FadeOut(VGroup(g_card, a_card)))
        u1 = note([("UNIT 1 · ACTIVE", 26, GREEN_C, "typed")], seed=1).move_to(LEFT * 4.0 + UP * 0.9)
        u2 = note([("UNIT 2 · BACKUP", 26, INK_SOFT, "typed")], seed=2).move_to(LEFT * 4.0 + DOWN * 0.8)
        self.play(drop_in(u1))
        self.cue("backup")
        self.play(drop_in(u2))
        self.cue("main")
        obc = note([("FLIGHT", 28, INK_D, "typed"), ("COMPUTER", 28, INK_D, "typed")], seed=4, align=ORIGIN).move_to(RIGHT * 0.9)
        ar = Arrow(u1.get_right(), obc.get_left(), color=GREEN_C, buff=0.1)
        self.play(drop_in(obc), GrowArrow(ar))
        self.cue("nozzles")
        noz = VGroup(*[cutout(Polygon(LEFT * 0.35, RIGHT * 0.35, RIGHT * 0.55 + DOWN * 0.8, LEFT * 0.55 + DOWN * 0.8), PAPER_2)
                       for _ in range(2)]).arrange(RIGHT, buff=0.5).move_to(RIGHT * 4.5 + UP * 0.2)
        ar2 = Arrow(obc.get_right(), noz.get_left(), color=ACCENT, buff=0.1)
        self.play(GrowArrow(ar2), FadeIn(noz))
        for ang in (0.15, -0.3, 0.15):
            self.play(*[Rotate(n, ang, about_point=n.get_top()) for n in noz], run_time=0.4)
        self.finish()


class Reuse(FileScene):
    def construct(self):
        old = note([("ARIANE 4 CODE", 30, INK_D, "typed"), ("flown for years", 24, GREEN_C, "typed"),
                    ("0 failures", 24, GREEN_C, "typed")], seed=3).rotate(-0.04).move_to(LEFT * 3.4 + UP * 1.6)
        self.play(drop_in(old))
        self.cue("rewrite")
        cp = old.copy()
        self.play(cp.animate.move_to(RIGHT * 2.6 + UP * 1.6).rotate(0.08), run_time=0.9)
        lab = case_label("COPY → ARIANE 5").rotate(0.05).next_to(cp, DOWN, buff=0.1)
        self.play(FadeIn(lab))
        self.cue("checked")
        paper = sheet(10.5, 2.7, PAPER, seed=11).move_to(DOWN * 1.2)
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=9.2, y_length=2.1, tips=False,
                  axis_config={"color": INK_SOFT, "stroke_width": 2}).move_to(paper.sheet).shift(DOWN * 0.05)
        c4 = ax.plot(lambda x: 0.05 * x ** 2, x_range=[0, 10], color=BLUE_C, stroke_width=5)
        l4 = typed("ARIANE 4 PATH", 20, BLUE_C).next_to(c4.get_end(), LEFT, buff=0.2).shift(DOWN * 0.25)
        self.play(FadeIn(paper, shift=UP * 0.2), Create(ax))
        self.play(Create(c4), FadeIn(l4))
        self.cue("fly")
        c5 = ax.plot(lambda x: 0.25 * x ** 2, x_range=[0, 6.3], color=STRING, stroke_width=6)
        l5 = typed("ARIANE 5", 20, STRING).next_to(c5.get_end(), RIGHT, buff=0.15)
        self.play(Create(c5), FadeIn(l5))
        q = rubber_stamp("UNTESTED", STRING, 44, 0.12).move_to(RIGHT * 3.4 + DOWN * 0.7)
        stamp_in(self, q)
        self.finish()


class Alignment(FileScene):
    def construct(self):
        doc = sheet(11.2, 4.8, PAPER, seed=21).move_to(DOWN * 0.1)
        head = typed("ROUTINE: ALIGNMENT", 34, INK_D, BOLD).move_to(doc.sheet.get_top() + DOWN * 0.45)
        sub = typed("sets direction before launch", 22, INK_SOFT).next_to(head, DOWN, buff=0.1)
        self.play(FadeIn(doc, shift=UP * 0.2), FadeIn(head))
        self.play(FadeIn(sub))
        line = NumberLine(x_range=[-20, 50, 10], length=10, color=INK_D, include_numbers=False).move_to(DOWN * 0.6)
        lt = VGroup(*[typed(t, 20, INK_SOFT).next_to(line.n2p(v), DOWN, buff=0.12)
                      for v, t in [(-20, "-20s"), (0, "LIFTOFF"), (20, "+20s"), (40, "+40s")]])
        self.cue("forty")
        self.play(Create(line), FadeIn(lt))
        pre = Rectangle(width=line.n2p(0)[0] - line.n2p(-20)[0], height=0.36, stroke_width=0, fill_color=BLUE_C,
                        fill_opacity=0.9).move_to((line.n2p(-20) + line.n2p(0)) / 2 + UP * 0.4)
        post = Rectangle(width=line.n2p(40)[0] - line.n2p(0)[0], height=0.36, stroke_width=0, fill_color=BLUE_C,
                         fill_opacity=0.45).move_to((line.n2p(0) + line.n2p(40)) / 2 + UP * 0.4)
        self.play(GrowFromEdge(pre, LEFT))
        self.play(GrowFromEdge(post, LEFT))
        self.cue("countdown")
        why = typed("Ariane 4: in case a countdown stops", 22, BLUE_C).next_to(post, UP, buff=0.12)
        self.play(FadeIn(why))
        self.cue("job")
        x = Cross(post, stroke_color=STRING, stroke_width=6)
        a5 = typed("Ariane 5: no job after liftoff", 22, STRING).move_to(why)
        self.play(Create(x), ReplacementTransform(why, a5))
        self.cue("anyway")
        self.play(FadeOut(x), post.animate.set_fill(STRING, 0.85))
        st = rubber_stamp("STILL RUNNING", STRING, 40, -0.08).move_to(RIGHT * 3.0 + DOWN * 1.65)
        stamp_in(self, st)
        self.finish()


class Boxes(FileScene):
    def construct(self):
        head = title("EVERY NUMBER LIVES IN A BOX", 64, INK).to_edge(UP, buff=0.35)
        self.play(FadeIn(head, shift=DOWN * 0.2))
        self.cue("sixty-four")
        b64 = bit_strip(64, 0.17, rows=2).move_to(UP * 0.7 + RIGHT * 0.6)
        l64 = case_label("64-BIT").next_to(b64, LEFT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in b64.cells], lag_ratio=0.008), FadeIn(b64[0]), Create(b64.frame),
                  FadeIn(l64), run_time=1.2)
        self.cue("enormous")
        big = typed("up to 9,223,372,036,854,775,807", 26, GREEN_C).next_to(b64, DOWN, buff=0.18)
        self.play(FadeIn(big))
        self.cue("sixteen")
        b16 = bit_strip(16, 0.32).move_to(DOWN * 1.35 + RIGHT * 0.6)
        l16 = case_label("16-BIT").next_to(b16, LEFT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in b16.cells], lag_ratio=0.03), FadeIn(b16[0]), Create(b16.frame), FadeIn(l16))
        self.cue("thirty-two")
        mx = typed("MAX 32,767", 40, STRING, BOLD).next_to(b16, RIGHT, buff=0.3)
        self.play(FadeIn(mx, shift=LEFT * 0.2), Indicate(b16.frame, color=STRING))
        self.finish()


class Odometer(FileScene):
    def construct(self):
        def dial(digits, color=INK):
            cells = VGroup()
            for d in digits:
                box = RoundedRectangle(corner_radius=0.08, width=0.8, height=1.0, stroke_color=PAPER_2, stroke_width=3,
                                       fill_color="#05080F", fill_opacity=1)
                cells.add(VGroup(box, Text(d, font=MONO_FONT, font_size=60, color=color, weight=BOLD).move_to(box)))
            return cells.arrange(RIGHT, buff=0.06)
        frame = cutout(RoundedRectangle(corner_radius=0.3, width=5.4, height=2.0), "#2A2F3A", PAPER_2).move_to(UP * 0.7)
        od = dial("99998").move_to(frame.body)
        cap = typed("ODOMETER · 5 DIGITS", 24, MUTED).next_to(frame, UP, buff=0.2)
        self.play(FadeIn(frame), FadeIn(od), FadeIn(cap))
        self.cue("ninety-nine")
        self.play(Transform(od, dial("99999").move_to(od)))
        self.cue("zero")
        self.play(Transform(od, dial("00000", STRING).move_to(od)), run_time=0.6)
        self.play(Wiggle(od))
        self.cue("silently")
        sil = typed("some programs: silently wrong", 26, MUTED).next_to(frame, DOWN, buff=0.35)
        self.play(FadeIn(sil))
        self.cue("Ada")
        ada = case_label("LANGUAGE: ADA").rotate(-0.05).move_to(LEFT * 3.4 + DOWN * 1.8)
        self.play(drop_in(ada))
        self.cue("error")
        err = note([("ERROR", 40, STRING, "title"), ("value out of range", 22, INK_D, "typed")], seed=5, align=ORIGIN)
        err.rotate(0.05).move_to(RIGHT * 2.8 + DOWN * 1.7)
        self.play(FadeOut(sil), drop_in(err))
        self.finish()


class Conversion(FileScene):
    def construct(self):
        b64 = bit_strip(64, 0.12, rows=2).move_to(LEFT * 3.0 + UP * 0.8)
        b16 = bit_strip(16, 0.24, rows=2).move_to(RIGHT * 3.6 + UP * 0.8)
        l64 = typed("64-BIT", 24, INK).next_to(b64, UP, buff=0.2)
        l16 = typed("16-BIT", 24, INK).next_to(b16, UP, buff=0.2)
        self.play(FadeIn(b64), FadeIn(l64))
        self.cue("sideways")
        rk = paper_rocket(1.8).rotate(-0.3).move_to(LEFT * 3.4 + DOWN * 1.3)
        side = Arrow(rk.get_right(), rk.get_right() + RIGHT * 1.4, color=ACCENT, buff=0.05)
        sl = typed("SIDEWAYS SPEED", 22, ACCENT).next_to(side, RIGHT, buff=0.1)
        self.play(FadeIn(rk), GrowArrow(side), FadeIn(sl))
        self.cue("squeezed")
        val = typed("1,250", 40, STRING, BOLD).next_to(b64, DOWN, buff=0.2).set_z_index(10)
        self.play(FadeIn(val, scale=1.3))
        code = note([("int16(horizontal_bias)", 24, INK_D, "typed")], seed=6).rotate(-0.03).move_to(UP * 2.4)
        arr = Arrow(b64.get_right(), b16.get_left(), color=INK, buff=0.2)
        self.play(FadeIn(b16), FadeIn(l16), GrowArrow(arr), drop_in(code))
        self.play(val.animate.next_to(b16, DOWN, buff=0.2), run_time=0.9)
        self.cue("limit")
        ok = rubber_stamp("FITS ✓ (ARIANE 4)", GREEN_C, 34, 0.06).next_to(b16, DOWN, buff=1.0)
        stamp_in(self, ok)
        self.finish()


class Faster(FileScene):
    def construct(self):
        paper = sheet(8.2, 4.6, PAPER, seed=31).move_to(LEFT * 1.8 + DOWN * 0.1)
        ax = Axes(x_range=[0, 40, 10], y_range=[0, 10, 2], x_length=6.8, y_length=3.3, tips=False,
                  axis_config={"color": INK_SOFT, "stroke_width": 2}).move_to(paper.sheet).shift(UP * 0.15)
        xl = typed("seconds", 20, INK_SOFT).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = typed("sideways speed", 20, INK_SOFT).next_to(ax.y_axis, UP, buff=0.05).shift(RIGHT * 0.9)
        c4 = ax.plot(lambda x: 0.04 * x, x_range=[0, 40], color=BLUE_C, stroke_width=5)
        l4 = typed("ARIANE 4", 20, BLUE_C).next_to(c4.get_end(), UP, buff=0.1).shift(LEFT * 0.4)
        self.play(FadeIn(paper, shift=UP * 0.2), Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(c4), FadeIn(l4))
        self.cue("inquiry")
        c5 = ax.plot(lambda x: 0.2 * x, x_range=[0, 40], color=STRING, stroke_width=6)
        l5 = typed("ARIANE 5", 20, STRING).next_to(c5.get_end(), LEFT, buff=0.15)
        self.play(Create(c5), FadeIn(l5), run_time=1.2)
        self.cue("five")
        x5 = title("5×", 120, ACCENT).move_to(RIGHT * 4.3 + UP * 1.0)
        self.play(FadeIn(x5, scale=1.5))
        self.cue("grew")
        b16 = bit_strip(16, 0.2, rows=2).move_to(RIGHT * 4.3 + DOWN * 1.0)
        n = ValueTracker(9000)
        num = always_redraw(lambda: typed(f"{int(n.get_value()):,}", 34, STRING if n.get_value() > 32767 else INK_D, BOLD)
                            .next_to(b16, UP, buff=0.2).set_z_index(10))
        self.play(FadeIn(b16))
        self.add(num)
        self.play(n.animate.set_value(41000), run_time=2.2, rate_func=linear)
        self.cue("overflow")
        self.play(b16.frame.animate.set_color(STRING), Wiggle(b16))
        ov = rubber_stamp("OVERFLOW", STRING, 60, -0.12).move_to(RIGHT * 4.2 + UP * 2.4)
        stamp_in(self, ov)
        self.finish()


class Unprotected(FileScene):
    def construct(self):
        name = note([("VARIABLE: BH", 30, INK_D, "typed"), ("= HORIZONTAL BIAS", 26, INK_SOFT, "typed")], seed=4)
        name.rotate(-0.03).to_edge(UP, buff=0.3)
        self.play(drop_in(name))
        self.cue("seven")
        boxes = VGroup(*[bit_strip(16, 0.11, rows=2) for _ in range(7)]).arrange(RIGHT, buff=0.35).move_to(UP * 0.4)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in boxes], lag_ratio=0.1))
        self.cue("Four")
        shields = VGroup(*[typed("SAFE", 20, GREEN_C).next_to(b, DOWN, buff=0.15) for b in boxes[:4]])
        self.play(*[b.frame.animate.set_color(GREEN_C) for b in boxes[:4]], FadeIn(shields))
        self.cue("Three")
        opens = VGroup(*[typed("EXPOSED", 20, STRING).next_to(b, DOWN, buff=0.15) for b in boxes[4:]])
        self.play(*[b.frame.animate.set_color(STRING) for b in boxes[4:]], FadeIn(opens))
        self.cue("eighty")
        load = VGroup(Rectangle(width=6, height=0.4, stroke_color=INK, stroke_width=3),
                      Rectangle(width=4.8, height=0.4, stroke_width=0, fill_color=ACCENT, fill_opacity=1))
        load[1].align_to(load[0], LEFT)
        load.move_to(DOWN * 1.2)
        ll = typed("CPU LOAD TARGET < 80%", 24, ACCENT).next_to(load, UP, buff=0.12)
        self.play(FadeIn(load[0]), GrowFromEdge(load[1], LEFT), FadeIn(ll))
        self.cue("assumed")
        assume = typed('"can never get that big"', 26, MUTED).next_to(load, DOWN, buff=0.2)
        self.play(FadeIn(assume))
        self.cue("catch")
        self.play(FadeOut(VGroup(load, ll, assume)))
        st = rubber_stamp("NO ERROR HANDLER", STRING, 46, 0.05).move_to(DOWN * 1.3)
        stamp_in(self, st)
        self.play(Indicate(boxes[4], color=STRING))
        self.finish()


class Shutdown(FileScene):
    def construct(self):
        t = title("T+36.7 SECONDS", 72, ACCENT).to_edge(UP, buff=0.35)
        self.play(FadeIn(t, shift=DOWN * 0.2))
        u2 = note([("UNIT 2 · BACKUP", 28, INK_D, "typed"), ("STATUS: ON", 24, GREEN_C, "typed")], seed=1).move_to(LEFT * 3.3 + DOWN * 0.2)
        u1 = note([("UNIT 1 · MAIN", 28, INK_D, "typed"), ("STATUS: ON", 24, GREEN_C, "typed")], seed=2).move_to(RIGHT * 3.3 + DOWN * 0.2)
        self.play(drop_in(u2), drop_in(u1))
        self.cue("Overflow")
        ov = typed("OVERFLOW", 40, STRING, BOLD).move_to(UP * 1.4)
        self.play(FadeIn(ov, scale=1.4))
        self.cue("backup")
        off2 = typed("STATUS: OFF", 24, STRING).move_to(u2.text[1]).align_to(u2.text[1], LEFT)
        self.play(Transform(u2.text[1], off2), u2.paper.sheet.animate.set_fill(PAPER_2))
        s2 = rubber_stamp("FAILED", STRING, 40, -0.15).move_to(u2).shift(DOWN * 0.1)
        stamp_in(self, s2)
        self.cue("milliseconds")
        ms = note([("+72 ms", 34, INK_D, "typed")], seed=7, pad=0.2).move_to(DOWN * 0.2)
        self.play(drop_in(ms))
        self.cue("follows")
        off1 = typed("STATUS: OFF", 24, STRING).move_to(u1.text[1]).align_to(u1.text[1], LEFT)
        self.play(Transform(u1.text[1], off1), u1.paper.sheet.animate.set_fill(PAPER_2))
        s1 = rubber_stamp("FAILED", STRING, 40, 0.12).move_to(u1).shift(DOWN * 0.1)
        stamp_in(self, s1)
        self.cue("identical")
        same = typed("SAME SOFTWARE. SAME BUG.", 30, INK).move_to(DOWN * 1.9)
        link = red_string(u2.get_bottom(), u1.get_bottom(), sag=0.7)
        self.play(Create(link), FadeIn(same))
        self.finish()


class Garbage(FileScene):
    def construct(self):
        unit = note([("UNIT 1", 28, INK_D, "typed")], seed=1, align=ORIGIN).move_to(LEFT * 4.4 + UP * 0.8)
        obc = note([("FLIGHT", 28, INK_D, "typed"), ("COMPUTER", 28, INK_D, "typed")], seed=2, align=ORIGIN).move_to(RIGHT * 0.2 + UP * 0.8)
        self.play(drop_in(unit), drop_in(obc))
        self.cue("code")
        msg = note([("1011 0110 1110", 26, STRING, "typed"), ("(error code)", 20, INK_SOFT, "typed")], seed=3, pad=0.18, align=ORIGIN)
        msg.rotate(0.05).next_to(unit, DOWN, buff=0.35)
        self.play(drop_in(msg))
        self.cue("real")
        self.play(msg.animate.next_to(obc, DOWN, buff=0.35).rotate(-0.1), run_time=0.9)
        lbl = typed('"flight data"', 26, ACCENT).next_to(obc, UP, buff=0.25)
        self.play(FadeIn(lbl))
        self.cue("nozzles")
        noz = VGroup(*[cutout(Polygon(LEFT * 0.32, RIGHT * 0.32, RIGHT * 0.5 + DOWN * 0.75, LEFT * 0.5 + DOWN * 0.75), PAPER_2)
                       for _ in range(3)]).arrange(RIGHT, buff=0.25).move_to(RIGHT * 4.5 + UP * 0.9)
        ar = Arrow(obc.get_right(), noz.get_left(), color=ACCENT, buff=0.1)
        self.play(GrowArrow(ar), FadeIn(noz))
        self.cue("hard")
        self.play(*[Rotate(n, 0.65, about_point=n.get_top()) for n in noz], run_time=0.5)
        full = typed("FULL DEFLECTION", 26, STRING).next_to(noz, DOWN, buff=0.6)
        self.play(FadeIn(full))
        self.finish()


class Breakup(FileScene):
    def construct(self):
        ship = flying_rocket(3.4).move_to(LEFT * 1.0 + DOWN * 0.2)
        vert = DashedLine(ship.get_center() + DOWN * 2.0, ship.get_center() + UP * 2.4, color=MUTED)
        self.play(FadeIn(ship), Create(vert))
        self.cue("twenty")
        self.play(Rotate(ship, -0.45, about_point=ship.get_center()), run_time=1.0)
        ang = Arc(radius=1.8, start_angle=PI / 2 - 0.45, angle=0.45, color=ACCENT, stroke_width=6).move_arc_center_to(ship.get_center())
        a_t = title(">20°", 76, ACCENT).move_to(RIGHT * 2.0 + UP * 2.0)
        self.play(Create(ang), FadeIn(a_t))
        self.cue("air")
        winds = VGroup(*[Arrow(RIGHT * 5.6 + UP * y, RIGHT * 2.2 + UP * y, color=BLUE_C, stroke_width=5, buff=0)
                         for y in (0.6, 0.0, -0.6, -1.2)])
        self.play(LaggedStart(*[GrowArrow(w) for w in winds], lag_ratio=0.1))
        self.play(Wiggle(ship, rotation_angle=0.05))
        self.cue("self-destruct")
        c = ship.get_center()
        scraps = VGroup(*[sheet(0.4, 0.3, col, seed=i, shadow=False).move_to(c)
                          for i, col in enumerate([PAPER, PAPER_2, ACCENT, PAPER, STRING, PAPER_2, PAPER, ACCENT, PAPER, STRING])])
        self.play(Flash(c, color=ACCENT, flash_radius=2.0, num_lines=26), FadeOut(ship), FadeOut(ang), FadeOut(vert), run_time=0.5)
        self.add(scraps)
        rng = np.random.RandomState(8)
        self.play(*[s.animate.shift([rng.uniform(-3, 3), rng.uniform(-1.8, 1.8), 0]).rotate(rng.uniform(-3, 3))
                    for s in scraps], FadeOut(winds), run_time=1.2)
        self.cue("four")
        alt = note([("ALTITUDE ≈ 4 KM", 34, INK_D, "typed")], seed=9).rotate(-0.04).move_to(LEFT * 3.8 + DOWN * 1.6)
        self.play(drop_in(alt))
        self.finish()


class Loss(FileScene):
    def construct(self):
        sats = VGroup(*[paper_satellite(0.55) for _ in range(4)]).arrange(RIGHT, buff=0.75).move_to(UP * 1.5)
        self.play(LaggedStart(*[FadeIn(s) for s in sats], lag_ratio=0.15))
        st = rubber_stamp("LOST", STRING, 70, -0.1).move_to(sats)
        stamp_in(self, st)
        self.cue("board")
        crew = typed("CREW: NONE", 30, INK).move_to(DOWN * 0.1)
        self.play(FadeIn(crew))
        self.cue("estimated")
        cost = note([("EST. LOSS", 26, INK_SOFT, "typed"), ("$370 MILLION+", 56, STRING, "title")], seed=4, align=ORIGIN)
        cost.rotate(0.03).move_to(DOWN * 1.4)
        self.play(FadeOut(crew), drop_in(cost))
        self.cue("expensive")
        tag = case_label("AMONG THE COSTLIEST BUGS EVER").rotate(-0.05).move_to(UP * 0.2)
        self.play(drop_in(tag))
        self.finish()


class Irony(FileScene):
    def construct(self):
        page = sheet(11.0, 4.8, PAPER, seed=41).move_to(DOWN * 0.1)
        head = typed("FINDING", 30, INK_SOFT, BOLD).move_to(page.sheet.get_top() + DOWN * 0.4)
        self.play(FadeIn(page, shift=UP * 0.2), FadeIn(head))
        line = NumberLine(x_range=[-20, 40, 10], length=9.6, color=INK_D, include_numbers=False).move_to(DOWN * 0.9)
        lt = typed("LIFTOFF", 22, INK_D).next_to(line.n2p(0), DOWN, buff=0.15)
        mark = Line(line.n2p(0) + DOWN * 0.25, line.n2p(0) + UP * 1.6, color=INK_D, stroke_width=3)
        self.play(Create(line), FadeIn(lt), Create(mark))
        self.cue("before")
        pre = Rectangle(width=line.n2p(0)[0] - line.n2p(-20)[0], height=0.45, stroke_width=0, fill_color=GREEN_C,
                        fill_opacity=0.9).move_to((line.n2p(-20) + line.n2p(0)) / 2 + UP * 0.45)
        pl = typed("NEEDED", 22, "#1D7A4D").next_to(pre, UP, buff=0.12)
        self.play(GrowFromEdge(pre, LEFT), FadeIn(pl))
        self.cue("ground")
        post = Rectangle(width=line.n2p(37)[0] - line.n2p(0)[0], height=0.45, stroke_width=0, fill_color=STRING,
                         fill_opacity=0.8).move_to((line.n2p(0) + line.n2p(37)) / 2 + UP * 0.45)
        self.play(GrowFromEdge(post, LEFT))
        self.cue("purpose")
        pt = typed("USELESS · STILL RUNNING", 22, STRING).next_to(post, UP, buff=0.12)
        boom = Star(7, outer_radius=0.4, inner_radius=0.18, stroke_width=0, fill_color=STRING, fill_opacity=1).move_to(
            line.n2p(37) + UP * 0.45)
        self.play(FadeIn(pt), GrowFromCenter(boom))
        st = rubber_stamp("NOT NEEDED", STRING, 50, -0.1).move_to(RIGHT * 2.5 + UP * 1.45)
        stamp_in(self, st)
        self.finish()


class Inquiry(FileScene):
    def construct(self):
        rep = note([("INQUIRY BOARD REPORT", 26, INK_D, "typed"), ("ARIANE 5 FLIGHT 501", 22, INK_SOFT, "typed"),
                    ("PARIS · 19 JULY 1996", 22, INK_SOFT, "typed")], w=5.2, seed=3).rotate(-0.03).move_to(LEFT * 3.4 + UP * 1.3)
        self.play(drop_in(rep))
        self.cue("chaired")
        who = polaroid(paper_person(PAPER_2, 1.3), 2.2, 2.5, "J.-L. LIONS", angle=0.05).move_to(LEFT * 4.0 + DOWN * 1.1)
        self.play(drop_in(who))
        self.cue("recommendation")
        r1 = note([("R1", 26, STRING, "typed"), ("Switch off alignment", 24, INK_D, "typed"),
                   ("right after liftoff", 24, INK_D, "typed")], w=4.6, seed=5).rotate(0.03).move_to(RIGHT * 2.8 + UP * 1.1)
        self.play(drop_in(r1))
        self.cue("sensor")
        r3 = note([("R3", 26, STRING, "typed"), ("No sensor may stop", 24, INK_D, "typed"),
                   ("sending best data", 24, INK_D, "typed")], w=4.6, seed=6).rotate(-0.04).move_to(RIGHT * 2.4 + DOWN * 1.2)
        self.play(drop_in(r3))
        self.play(Create(red_string(rep.get_right(), r1.get_left(), 0.2)), Create(red_string(rep.get_right(), r3.get_left(), 0.3)))
        self.finish()


class Testing(FileScene):
    def construct(self):
        spec = note([("SOFTWARE REQUIREMENTS", 26, INK_D, "typed"), ("✓ Ariane 4 data", 24, "#1D7A4D", "typed"),
                     ("✗ Ariane 5 flight path", 24, STRING, "typed")], seed=2).rotate(-0.03).move_to(LEFT * 3.3 + UP * 1.0)
        spec.text[2].set_opacity(0)
        self.play(drop_in(spec))
        self.cue("never")
        self.play(spec.text[2].animate.set_opacity(1), Indicate(spec.text[2], color=STRING))
        self.cue("ground")
        lab = note([("GROUND TEST RIG", 26, INK_D, "typed"), ("unit + flight computer", 22, INK_SOFT, "typed")], seed=4).rotate(0.04)
        lab.move_to(RIGHT * 2.8 + UP * 1.2)
        self.play(drop_in(lab))
        self.cue("trajectory")
        paper = sheet(5.0, 1.6, PAPER, seed=12).move_to(RIGHT * 2.8 + DOWN * 1.1)
        traj = polyline([[0.6, -1.7, 0], [1.6, -1.5, 0], [3.0, -1.0, 0], [4.8, -0.5, 0]], STRING, 5)
        tl = typed("real Ariane 5 path", 20, STRING).move_to(paper.sheet).shift(UP * 0.5 + LEFT * 1.0)
        self.play(FadeIn(paper), Create(traj), FadeIn(tl))
        self.cue("caught")
        st = rubber_stamp("WOULD HAVE BEEN CAUGHT", "#1D7A4D", 36, 0.06).move_to(LEFT * 3.2 + DOWN * 1.4)
        stamp_in(self, st)
        self.finish()


class Lesson(FileScene):
    def construct(self):
        head = title("THE LESSON", 90, ACCENT).to_edge(UP, buff=0.4)
        self.play(FadeIn(head, scale=1.1))
        self.cue("old")
        old = note([("OLD CODE", 34, INK_D, "typed")], seed=3).rotate(-0.05).move_to(LEFT * 3.8 + DOWN * 0.3)
        self.play(drop_in(old))
        self.cue("new")
        new = paper_rocket(2.4).move_to(RIGHT * 3.8 + DOWN * 0.4)
        ar = Arrow(old.get_right(), new.get_left(), color=INK, buff=0.3)
        self.play(FadeIn(new), GrowArrow(ar))
        self.cue("reality")
        chk = rubber_stamp("TEST IT FIRST", "#1D7A4D", 44, 0.05).next_to(ar, DOWN, buff=0.55)
        stamp_in(self, chk)
        self.finish()


class Classroom(FileScene):
    def construct(self):
        board = cutout(RoundedRectangle(corner_radius=0.1, width=7.4, height=3.0), "#1F3A2E", "#5B4630").move_to(UP * 0.9)
        txt = VGroup(Text("ARIANE 501", font=TITLE_FONT, font_size=46, color=INK),
                     typed("int16( float64 )", 32, ACCENT)).arrange(DOWN, buff=0.25).move_to(board.body)
        self.play(FadeIn(board), FadeIn(txt))
        studs = VGroup(*[paper_person(PAPER_2, 0.8) for _ in range(6)]).arrange(RIGHT, buff=0.6).next_to(board, DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in studs], lag_ratio=0.1))
        self.cue("careless")
        self.play(FadeOut(txt))
        nobody = typed("NO CARELESS PROGRAMMER", 32, INK).move_to(board.body)
        self.play(FadeIn(nobody))
        self.cue("decision")
        self.play(FadeOut(nobody))
        steps = VGroup(*[note([(t, 22, INK_D, "typed")], seed=i, pad=0.15) for i, t in enumerate(("REUSE", "80% LOAD", "NO SIM TEST"))])
        steps.arrange(RIGHT, buff=0.8).move_to(board.body)
        self.play(LaggedStart(*[drop_in(s) for s in steps], lag_ratio=0.2))
        self.cue("gaps")
        gaps = VGroup(*[title("?", 54, STRING).move_to((steps[i].get_right() + steps[i + 1].get_left()) / 2) for i in range(2)])
        self.play(FadeIn(gaps, scale=1.5))
        self.finish()


class Comeback(FileScene):
    def construct(self):
        ship = flying_rocket(3.2).move_to(LEFT * 3.4 + DOWN * 0.4)
        self.play(FadeIn(ship))
        self.cue("came")
        self.play(ship.animate.shift(UP * 0.6), run_time=0.8)
        self.cue("seventeen")
        n = ValueTracker(1)
        cnt = always_redraw(lambda: title(str(int(n.get_value())), 110, ACCENT).move_to(RIGHT * 2.4 + UP * 1.5))
        cl = typed("FLIGHTS", 28, INK).move_to(RIGHT * 2.4 + UP * 0.5)
        self.add(cnt)
        self.play(n.animate.set_value(117), FadeIn(cl), run_time=1.6)
        self.cue("Christmas")
        date = case_label("25 DEC 2021").rotate(0.04).move_to(RIGHT * 2.4 + DOWN * 0.4)
        self.play(drop_in(date))
        self.cue("Webb")
        hexes = VGroup(*[RegularPolygon(6, stroke_color=BG, stroke_width=2, fill_color=ACCENT, fill_opacity=1).scale(0.22)
                         for _ in range(7)])
        for i in range(6):
            hexes[i + 1].move_to(rotate_vector(RIGHT * 0.4, i * PI / 3 + PI / 6))
        jw = polaroid(hexes, 2.0, 2.2, "JWST", angle=-0.05).move_to(RIGHT * 4.8 + DOWN * 1.1)
        self.play(drop_in(jw))
        self.finish()


class Cluster(FileScene):
    def construct(self):
        sats = VGroup(*[paper_satellite(0.5) for _ in range(4)]).arrange(RIGHT, buff=0.6).move_to(UP * 1.6)
        head = case_label("CLUSTER II").next_to(sats, UP, buff=0.3)
        self.play(FadeIn(head), LaggedStart(*[FadeIn(s, scale=0.5) for s in sats], lag_ratio=0.2))
        self.cue("pairs")
        yr = case_label("2000 · SOYUZ · 2 + 2").rotate(-0.03).move_to(UP * 0.2)
        self.play(drop_in(yr))
        self.play(sats[:2].animate.shift(LEFT * 0.4 + UP * 0.2), sats[2:].animate.shift(RIGHT * 0.4 + UP * 0.2))
        self.cue("final")
        last = note([("FINAL FLIGHT", 26, INK_SOFT, "typed"), ("5 JULY 2023", 40, INK_D, "title")], seed=3, align=ORIGIN)
        last.rotate(0.03).move_to(DOWN * 1.5)
        self.play(drop_in(last))
        self.finish()


class Ending(FileScene):
    def construct(self):
        rk = paper_rocket(3.0).move_to(LEFT * 3.8 + DOWN * 0.3)
        self.play(FadeIn(rk))
        self.cue("Billions")
        money = case_label("$ BILLIONS").rotate(0.05).next_to(rk, UP, buff=0.2)
        self.play(drop_in(money))
        self.cue("number")
        b16 = bit_strip(16, 0.3, rows=2).move_to(RIGHT * 2.6 + UP * 0.3)
        num = typed("> 32,767", 44, STRING, BOLD).next_to(b16, UP, buff=0.3).set_z_index(10)
        self.play(FadeIn(b16), FadeIn(num, scale=0.6))
        self.play(num.animate.move_to(b16.cells).scale(1.2), b16.frame.animate.set_color(STRING), b16.cells.animate.set_opacity(0.15))
        self.cue("nobody")
        tag = typed("...in code nobody needed", 30, ACCENT).next_to(b16, DOWN, buff=0.4)
        self.play(FadeIn(tag), rk.animate.rotate(-0.4))
        self.cue("closed")
        fold = folder("ARIANE 501", 6.0, 3.6).move_to(DOWN * 0.1)
        self.play(FadeOut(VGroup(rk, money, b16, num, tag)), FadeIn(fold, shift=UP * 0.3))
        st = rubber_stamp("CASE CLOSED", STRING, 64, -0.1).move_to(fold.body)
        stamp_in(self, st)
        self.finish()


class NextTime(FileScene):
    def construct(self):
        head = case_label("NEXT FILE").to_edge(UP, buff=0.45)
        self.play(drop_in(head))
        self.cue("machine")
        rotors = VGroup(*[VGroup(cutout(RoundedRectangle(corner_radius=0.1, width=0.8, height=2.2), PAPER_2),
                                 Text(c, font=MONO_FONT, font_size=40, color=INK_D, weight=BOLD))
                          for c in "QXM"]).arrange(RIGHT, buff=0.15).move_to(UP * 0.4)
        for r in rotors:
            r[1].move_to(r[0].body)
        self.play(FadeIn(rotors, shift=UP * 0.2))
        self.cue("unbreakable")
        lock = rubber_stamp("UNBREAKABLE?", STRING, 44, -0.06).next_to(rotors, DOWN, buff=0.35)
        stamp_in(self, lock)
        for chars in ("RYB", "KAE"):
            new = VGroup(*[Text(c, font=MONO_FONT, font_size=40, color=INK_D, weight=BOLD).move_to(r[1]) for c, r in zip(chars, rotors)])
            self.play(*[Transform(r[1], n) for r, n in zip(rotors, new)], run_time=0.3)
        self.cue("Polish")
        pl = VGroup(*[paper_person(c, 0.9) for c in (PAPER, PAPER_2, PAPER)]).arrange(RIGHT, buff=0.3).move_to(RIGHT * 4.3 + UP * 0.3)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pl], lag_ratio=0.2))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: a case-file photo of the rocket breaking up + 2 huge words."""
    def construct(self):
        self.camera.background_color = DESK
        self.add(desk_texture(3))
        center = RIGHT * 3.3 + DOWN * 0.1
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=STRING, fill_opacity=0.06)
                        for r in np.linspace(1.4, 5.0, 9)]).move_to(center)
        self.add(glow)
        ship = flying_rocket(4.6).rotate(-0.6)
        boom = VGroup(*[Star(9, outer_radius=r, inner_radius=r * 0.55, stroke_width=0, fill_color=col, fill_opacity=1)
                        for r, col in [(1.15, STRING), (0.8, ACCENT), (0.38, PAPER)]]).move_to(ship.rocket.core.get_center() + RIGHT * 0.15)
        photo = polaroid(VGroup(ship, boom), 5.0, 5.6, angle=0.07).move_to(center)
        self.add(photo, tape(1.6, -0.1).move_to(photo.get_top() + DOWN * 0.1))
        st = rubber_stamp("37 SEC", STRING, 70, -0.2).move_to(center + RIGHT * 1.4 + DOWN * 2.0)
        self.add(st)
        words = VGroup(Text("ONE", font=TITLE_FONT, font_size=200, color=INK),
                       Text("NUMBER.", font=TITLE_FONT, font_size=170, color=STRING))
        words.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        yr = note([("CASE FILE · 1996", 40, INK_D, "typed")], seed=2, pad=0.18)
        left = VGroup(yr, words).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.55)
        if left.width > 6.2:
            left.scale_to_fit_width(6.2).to_edge(LEFT, buff=0.55)
        self.add(left)
