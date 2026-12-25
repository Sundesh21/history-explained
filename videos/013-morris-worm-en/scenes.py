from pipeline.style import *  # noqa: F401,F403

DIM = "#2A3550"
TERM_BG = "#0A101C"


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


def comp(name=None, col=BLUE_C, s=1.0, name_size=24):
    """Small workstation icon. .scr is the screen."""
    scr = RoundedRectangle(corner_radius=0.08, width=1.2, height=0.85, stroke_color=col, stroke_width=4,
                           fill_color=TERM_BG, fill_opacity=1)
    neck = Rectangle(width=0.16, height=0.14, stroke_width=0, fill_color=col, fill_opacity=1).next_to(scr, DOWN, buff=0)
    base = RoundedRectangle(corner_radius=0.04, width=0.6, height=0.08, stroke_width=0,
                            fill_color=col, fill_opacity=1).next_to(neck, DOWN, buff=0)
    g = VGroup(scr, neck, base)
    g.scale(s)
    if name:
        g.add(label(name, name_size, MUTED, BOLD).next_to(base, DOWN, buff=0.1))
    g.scr = scr
    return g


def worm(n=6, col=GREEN_C, r=0.16):
    segs = VGroup(*[Circle(radius=r * (1.0 if i < n - 1 else 1.25), stroke_width=0, fill_color=col,
                           fill_opacity=1 - 0.08 * (n - 1 - i)) for i in range(n)])
    for i, c in enumerate(segs):
        c.move_to(RIGHT * i * r * 1.5 + UP * (0.12 * r * 4 * np.sin(i * 1.3)))
    eye = Dot(radius=r * 0.3, color=BG).move_to(segs[-1].get_center() + UP * r * 0.35 + RIGHT * r * 0.35)
    return VGroup(segs, eye)


def screen(w=5.0, h=2.4, name=None, col=INK):
    s = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=col, stroke_width=3,
                         fill_color=TERM_BG, fill_opacity=1)
    g = VGroup(s)
    if name:
        g.add(label(name, 24, MUTED, BOLD).next_to(s, UP, buff=0.1).align_to(s, LEFT))
    g.s = s
    return g


def lines_in(box, texts, size=26, col=GREEN_C, buff=0.12):
    t = VGroup(*[mono(x, size, col) for x in texts]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    fit(t, box.width - 0.4)
    t.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.25)
    return t


def meter(frac, w=1.2, col=GREEN_C):
    bg = Rectangle(width=w, height=0.16, stroke_color=MUTED, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    fg = Rectangle(width=max(w * frac, 0.01), height=0.16, stroke_width=0, fill_color=col, fill_opacity=1)
    fg.align_to(bg, LEFT)
    return VGroup(bg, fg)


def door(name, col=ACCENT, w=1.6, h=2.3):
    fr = Rectangle(width=w, height=h, stroke_color=col, stroke_width=4, fill_color=PANEL, fill_opacity=1)
    knob = Dot(radius=0.07, color=col).move_to(fr.get_right() + LEFT * 0.25)
    t = label(name, 26, INK, BOLD).next_to(fr, DOWN, buff=0.15)
    fit(t, w + 0.6)
    return VGroup(fr, knob, t)


def net_positions():
    return [[-4.0, 1.4], [-1.6, 1.9], [1.2, 1.6], [3.9, 1.2], [-3.2, -0.4], [-0.4, 0.1],
            [2.4, -0.2], [-1.8, -1.9], [1.0, -1.8], [3.8, -1.6]]


NET_EDGES = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 6), (3, 6), (4, 5), (5, 6), (4, 7),
             (5, 8), (6, 9), (7, 8), (8, 9), (1, 4), (2, 5)]


def network(col=BLUE_C, s=0.7):
    cs = VGroup(*[comp(None, col, s).move_to([x, y, 0]) for x, y in net_positions()])
    es = VGroup(*[Line(cs[a].get_center(), cs[b].get_center(), color=MUTED, stroke_width=2.5, stroke_opacity=0.7)
                  for a, b in NET_EDGES]).set_z_index(-1)
    return cs, es


def clock(t="9:00 PM", col=ACCENT, size=40):
    return pill(t, PANEL, size, col)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        d = head("NOVEMBER 1988", 84, ACCENT)
        self.play(AddTextLetterByLetter(d), run_time=0.9)
        pl = pill("WEDNESDAY EVENING", PANEL, 28, INK).next_to(d, DOWN, buff=0.2)
        self.play(FadeIn(pl, shift=DOWN * 0.2))
        self.cue("computer rooms across America")
        cs = VGroup(*[comp(None, BLUE_C, 0.95) for _ in range(6)]).arrange_in_grid(2, 3, buff=(1.0, 0.6)).move_to(DOWN * 0.8)
        ms = VGroup(*[meter(0.2).next_to(c, DOWN, buff=0.12) for c in cs])
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cs], lag_ratio=0.1), FadeIn(ms))
        self.cue("slow down")
        self.play(*[m[1].animate.stretch_to_fit_width(0.7).align_to(m[0], LEFT).set_fill(ACCENT) for m in ms], run_time=1.0)
        self.cue("Then slower")
        self.play(*[m[1].animate.stretch_to_fit_width(1.1).align_to(m[0], LEFT).set_fill(RED_C) for m in ms], run_time=0.8)
        self.cue("stop answering")
        self.play(*[c.scr.animate.set_stroke(RED_C).set_fill(RED_C, 0.25) for c in cs], FadeOut(pl), run_time=0.6)
        self.cue("kill a strange program")
        w = worm(5, GREEN_C, 0.14).move_to(cs[1].scr)
        self.play(FadeIn(w, scale=0.5))
        x = cross(1.2).move_to(w)
        self.play(Create(x), run_time=0.4)
        self.play(FadeOut(w), FadeOut(x))
        self.cue("minutes later")
        ws = VGroup(*[worm(5, GREEN_C, 0.12).move_to(c.scr) for c in cs])
        back = title("IT'S BACK", 70, RED_C).move_to(UP * 1.85)
        self.play(LaggedStart(*[FadeIn(x, scale=0.4) for x in ws], lag_ratio=0.12), FadeIn(back, scale=1.3))
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        cs, es = network(BLUE_C, 0.6)
        cs.shift(DOWN * 0.4)
        es.shift(DOWN * 0.4)
        self.play(FadeIn(es), LaggedStart(*[FadeIn(c) for c in cs], lag_ratio=0.05))
        self.cue("by hand")
        p = person(INK, 1.0).move_to(LEFT * 5.6 + DOWN * 0.4)
        x = cross(1.0).move_to(p)
        self.play(FadeIn(p))
        self.play(Create(x))
        self.cue("copying itself")
        order = [0, 1, 4, 5, 2, 8, 7, 6, 3, 9]
        ws = VGroup()
        self.play(FadeOut(p), FadeOut(x))
        anims = []
        for i in order:
            wm = worm(4, GREEN_C, 0.1).move_to(cs[i].scr)
            ws.add(wm)
            anims.append(AnimationGroup(FadeIn(wm, scale=0.3), cs[i].scr.animate.set_stroke(GREEN_C)))
        self.play(LaggedStart(*anims, lag_ratio=0.25), run_time=2.6)
        self.cue("It was a worm")
        h = head("A WORM", 96, GREEN_C)
        self.play(FadeIn(h, shift=DOWN * 0.3))
        self.cue("written by a student")
        st = person(ACCENT, 1.0)
        c = card([("WRITTEN BY", 26, MUTED, BOLD), ("A STUDENT", 44, ACCENT, BOLD)], 3.6)
        grp = VGroup(st, c).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.3)
        self.play(FadeOut(VGroup(cs, es, ws)), FadeIn(grp, shift=UP * 0.2))
        self.cue("go back")
        back = title("◀◀ 1988", 90, MUTED).move_to(DOWN * 0.3)
        self.play(FadeOut(grp), FadeOut(h), FadeIn(back, shift=RIGHT * 0.6))
        self.finish()


class Internet1988(TimedScene):
    def construct(self):
        h = head("THE INTERNET, 1988", 72, ACCENT)
        self.play(FadeIn(h))
        self.cue("small and friendly")
        cs, es = network(BLUE_C, 0.6)
        cs.shift(DOWN * 0.5)
        es.shift(DOWN * 0.5)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in cs], lag_ratio=0.06), Create(es), run_time=1.5)
        self.cue("sixty thousand computers")
        n = pill("≈ 60,000 COMPUTERS", ACCENT, 34).next_to(h, DOWN, buff=0.2)
        self.play(FadeIn(n, scale=1.2))
        self.cue("universities and research labs")
        tags = VGroup(label("UNIVERSITIES", 26, INK, BOLD), label("RESEARCH LABS", 26, INK, BOLD))
        tags[0].next_to(cs[4], LEFT, buff=0.1).shift(UP * 0.55)
        tags[1].next_to(cs[6], RIGHT, buff=0.1).shift(UP * 0.55)
        for t in tags:
            fit(t, 2.6)
        tags[0].set_x(max(tags[0].get_x(), -4.6 + tags[0].width / 2))
        tags[1].set_x(min(tags[1].get_x(), 4.6 - tags[1].width / 2))
        self.play(FadeIn(tags))
        self.cue("People knew each other")
        self.play(LaggedStart(*[Indicate(c.scr, color=GREEN_C) for c in cs], lag_ratio=0.05))
        self.cue("trusted their neighbours")
        self.play(es.animate.set_stroke(GREEN_C, 4, 1), FadeOut(tags), run_time=0.8)
        self.cue("afterthought")
        lk = card([("SECURITY?", 40, RED_C, BOLD), ("an afterthought", 28, INK, NORMAL)], 3.6, RED_C).move_to(DOWN * 0.5)
        self.play(FadeIn(lk, scale=1.1))
        self.finish()


class WormVsVirus(TimedScene):
    def construct(self):
        h = head("VIRUS OR WORM?", 72, ACCENT)
        self.play(FadeIn(h))
        self.cue("Newspapers called it a virus")
        paper = Rectangle(width=4.2, height=2.6, stroke_width=0, fill_color="#EFE7D6", fill_opacity=1).move_to(DOWN * 0.3)
        hl = Text("COMPUTER VIRUS!", font=TITLE_FONT, font_size=48, color="#2A2420").move_to(paper.get_top() + DOWN * 0.5)
        fit(hl, 3.8)
        rows = VGroup(*[Line(LEFT * 1.8, RIGHT * 1.8, color="#8A8070", stroke_width=4) for _ in range(4)]).arrange(DOWN, buff=0.3).next_to(hl, DOWN, buff=0.3)
        self.play(FadeIn(VGroup(paper, hl, rows), shift=UP * 0.3))
        self.cue("not quite right")
        q = title("?", 120, RED_C).next_to(paper, RIGHT, buff=0.3)
        self.play(FadeIn(q, scale=1.4))
        self.cue("A virus hides")
        self.play(FadeOut(VGroup(paper, hl, rows, q)))
        prog = RoundedRectangle(corner_radius=0.1, width=3.0, height=1.6, stroke_color=BLUE_C, stroke_width=4,
                                fill_color=PANEL, fill_opacity=1).move_to(LEFT * 2.4 + DOWN * 0.2)
        pn = label("PROGRAM", 26, BLUE_C, BOLD).next_to(prog, UP, buff=0.1)
        vir = Star(n=8, outer_radius=0.35, inner_radius=0.18, stroke_width=0, fill_color=RED_C, fill_opacity=1).move_to(prog)
        vl = label("VIRUS", 30, RED_C, BOLD).next_to(prog, DOWN, buff=0.15)
        self.play(FadeIn(prog), FadeIn(pn), GrowFromCenter(vir), FadeIn(vl))
        self.cue("waits for you to run it")
        cur = Triangle(stroke_width=0, fill_color=INK, fill_opacity=1).scale(0.18).rotate(PI / 6).move_to(prog.get_corner(DR) + DR * 0.3)
        self.play(FadeIn(cur), cur.animate.move_to(prog.get_center() + DR * 0.25), run_time=0.8)
        self.cue("A worm is a complete program")
        w = worm(6, GREEN_C, 0.2).move_to(RIGHT * 2.4 + DOWN * 0.2)
        wl = label("WORM", 30, GREEN_C, BOLD).next_to(w, DOWN, buff=0.5)
        self.play(FadeIn(w, shift=LEFT * 0.4), FadeIn(wl))
        self.cue("travels on its own")
        self.play(FadeOut(VGroup(prog, pn, vir, vl, cur)), VGroup(w, wl).animate.move_to(DOWN * 1.9))
        a = comp("A", BLUE_C, 0.9).move_to(LEFT * 3.4 + UP * 0.6)
        b = comp("B", BLUE_C, 0.9).move_to(UP * 0.6)
        c = comp("C", BLUE_C, 0.9).move_to(RIGHT * 3.4 + UP * 0.6)
        ln = VGroup(Line(a.scr.get_right(), b.scr.get_left()), Line(b.scr.get_right(), c.scr.get_left())).set_stroke(MUTED, 3)
        self.play(FadeIn(VGroup(a, b, c, ln)))
        self.cue("from one machine to the next")
        m = worm(4, GREEN_C, 0.1).move_to(a.scr)
        self.play(FadeIn(m))
        self.play(m.animate.move_to(b.scr), b.scr.animate.set_stroke(GREEN_C), run_time=0.8)
        self.play(m.animate.move_to(c.scr), c.scr.animate.set_stroke(GREEN_C), run_time=0.8)
        self.cue("nobody clicking anything")
        nc = pill("NO CLICK NEEDED", GREEN_C, 30).next_to(h, DOWN, buff=0.25)
        self.play(FadeIn(nc, scale=1.2))
        self.finish()


class Morris(TimedScene):
    def construct(self):
        h = head("CORNELL UNIVERSITY", 72, ACCENT)
        self.play(FadeIn(h))
        self.cue("first-year graduate student")
        p = person(ACCENT, 1.8).move_to(LEFT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(p, shift=UP * 0.3))
        self.cue("Robert Tappan Morris")
        c = card([("ROBERT TAPPAN MORRIS", 38, ACCENT, BOLD), ("1st-year graduate student", 28, INK, NORMAL)], 5.2)
        c.next_to(p, RIGHT, buff=0.5)
        fit(c, 6.0)
        self.play(FadeIn(c, shift=LEFT * 0.3))
        self.cue("one job")
        self.play(FadeOut(p), FadeOut(c))
        steps = VGroup(*[pill(t, PANEL, 30, col) for t, col in
                         [("1  GET IN", INK), ("2  COPY ITSELF", GREEN_C), ("3  REPEAT", ACCENT)]]).arrange(RIGHT, buff=0.35)
        fit(steps, 8.8).move_to(UP * 1.2)
        a = comp(None, BLUE_C, 1.1).move_to(LEFT * 3 + DOWN * 1.2)
        b = comp(None, BLUE_C, 1.1).move_to(DOWN * 1.2)
        cc = comp(None, BLUE_C, 1.1).move_to(RIGHT * 3 + DOWN * 1.2)
        self.play(FadeIn(VGroup(a, b, cc)))
        w = worm(5, GREEN_C, 0.12).move_to(a.scr)
        self.play(FadeIn(w), FadeIn(steps[0]))
        self.cue("get into another computer")
        self.play(w.animate.move_to(b.scr), b.scr.animate.set_stroke(GREEN_C), Indicate(steps[0]), run_time=0.9)
        self.cue("copy itself there")
        w2 = w.copy()
        self.play(FadeIn(steps[1]), w2.animate.shift(DOWN * 0.0), run_time=0.4)
        self.cue("do it again")
        self.play(FadeIn(steps[2]), w2.animate.move_to(cc.scr), cc.scr.animate.set_stroke(GREEN_C), run_time=0.9)
        loop = Arc(radius=0.5, start_angle=0, angle=1.7 * PI, color=ACCENT, stroke_width=6).add_tip(tip_length=0.2).next_to(steps, DOWN, buff=0.2)
        self.play(Create(loop))
        self.finish()


class Father(TimedScene):
    def construct(self):
        h = head("AN IRONY", 80, ACCENT)
        self.play(FadeIn(h))
        self.cue("His father")
        f = person(BLUE_C, 2.0).move_to(LEFT * 3.2 + DOWN * 0.3)
        s = person(ACCENT, 1.4).move_to(LEFT * 1.8 + DOWN * 0.6)
        self.play(FadeIn(f), FadeIn(s))
        self.cue("Unix operating system")
        c1 = card([("BELL LABS", 34, BLUE_C, BOLD), ("worked on Unix", 28, INK, NORMAL)], 4.2, BLUE_C).move_to(RIGHT * 2.0 + UP * 0.9)
        self.play(FadeIn(c1, shift=LEFT * 0.3))
        self.cue("chief scientist")
        c2 = card([("CHIEF SCIENTIST", 34, ACCENT, BOLD), ("National Computer Security Center", 24, INK, NORMAL), ("part of the NSA", 24, MUTED, NORMAL)], 4.2)
        c2.next_to(c1, DOWN, buff=0.3).align_to(c1, LEFT)
        fit(c2, 5.0)
        self.play(FadeIn(c2, shift=LEFT * 0.3))
        self.cue("His son")
        self.play(Indicate(s, color=ACCENT, scale_factor=1.2))
        self.cue("how weak computer security")
        lock = VGroup(Arc(radius=0.35, start_angle=0, angle=PI, stroke_color=RED_C, stroke_width=8),
                      RoundedRectangle(corner_radius=0.08, width=1.0, height=0.8, stroke_width=0, fill_color=RED_C, fill_opacity=1))
        lock[0].next_to(lock[1], UP, buff=0).shift(RIGHT * 0.25 + UP * 0.1)
        lock.move_to(LEFT * 2.5 + UP * 1.6)
        self.play(FadeIn(lock, scale=1.3))
        self.play(lock[0].animate.shift(UP * 0.25 + RIGHT * 0.2).rotate(0.4), run_time=0.6)
        self.finish()


class Doors(TimedScene):
    def construct(self):
        h = head("FOUR WAYS IN", 76, ACCENT)
        self.play(FadeIn(h))
        ds = VGroup(door("SENDMAIL", BLUE_C), door("FINGER", PURPLE_C), door("TRUST", GREEN_C),
                    door("PASSWORDS", RED_C)).arrange(RIGHT, buff=0.55).move_to(DOWN * 0.4)
        fit(ds, 8.3)
        w = worm(5, GREEN_C, 0.14).move_to(LEFT * 5.0 + UP * 1.7)
        self.play(FadeIn(w))
        self.cue("debug mode in sendmail")
        self.play(FadeIn(ds[0], shift=UP * 0.3), w.animate.next_to(ds[0], UP, buff=0.15))
        env = VGroup(Rectangle(width=0.8, height=0.52, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1),
                     polyline([[-0.4, 0.26, 0], [0, -0.04, 0], [0.4, 0.26, 0]], INK, 3)).move_to(ds[0][0])
        self.cue("delivered email")
        self.play(FadeIn(env, scale=0.5))
        self.cue("A flaw in finger")
        self.play(FadeIn(ds[1], shift=UP * 0.3), w.animate.next_to(ds[1], UP, buff=0.15))
        self.cue("who is logged in")
        pp = VGroup(*[person(INK, 0.5) for _ in range(3)]).arrange(RIGHT, buff=0.1).move_to(ds[1][0])
        self.play(FadeIn(pp))
        self.cue("trusted each other")
        self.play(FadeIn(ds[2], shift=UP * 0.3), w.animate.next_to(ds[2], UP, buff=0.15))
        hs = VGroup(comp(None, GREEN_C, 0.45), comp(None, GREEN_C, 0.45)).arrange(DOWN, buff=0.25).move_to(ds[2][0])
        self.play(FadeIn(hs))
        self.cue("weak passwords")
        self.play(FadeIn(ds[3], shift=UP * 0.3), w.animate.next_to(ds[3], UP, buff=0.15))
        stars = mono("****", 30, RED_C).move_to(ds[3][0])
        self.play(FadeIn(stars))
        self.cue("could guess")
        q = mono("1234?", 30, ACCENT).move_to(ds[3][0])
        self.play(ReplacementTransform(stars, q))
        self.play(LaggedStart(*[d[0].animate.set_fill(ACCENT, 0.25) for d in ds], lag_ratio=0.15))
        self.finish()


class Sendmail(TimedScene):
    def construct(self):
        h = head("DOOR 1: SENDMAIL", 72, BLUE_C)
        self.play(FadeIn(h))
        a = comp("WORM HOST", GREEN_C, 1.2).move_to(LEFT * 3.4 + DOWN * 0.2)
        b = comp("TARGET", BLUE_C, 1.2).move_to(RIGHT * 3.4 + DOWN * 0.2)
        self.play(FadeIn(a), FadeIn(b))
        self.cue("debug mode")
        dbg = pill("DEBUG: ON", RED_C, 30, INK).next_to(b, UP, buff=0.3)
        self.play(FadeIn(dbg, scale=1.2))
        self.cue("by default")
        self.play(Indicate(dbg, color=ACCENT))
        self.cue("list of commands instead of a letter")
        cmd = VGroup(Rectangle(width=1.4, height=0.9, stroke_color=ACCENT, stroke_width=3, fill_color=PANEL, fill_opacity=1),
                     mono("$ run", 22, GREEN_C))
        cmd[1].move_to(cmd[0])
        cmd.move_to(a.scr)
        self.play(FadeIn(cmd, scale=0.5))
        self.play(cmd.animate.move_to(b.scr), run_time=1.1)
        self.cue("sendmail would run them")
        self.play(b.scr.animate.set_fill(GREEN_C, 0.35), FadeOut(cmd))
        self.cue("grappling hook")
        hook = VGroup(Line(ORIGIN, UP * 0.6, color=ACCENT, stroke_width=6),
                      Arc(radius=0.22, start_angle=PI, angle=PI, color=ACCENT, stroke_width=6).shift(DOWN * 0.0 + RIGHT * 0.22),
                      Arc(radius=0.22, start_angle=0, angle=-PI, color=ACCENT, stroke_width=6).shift(LEFT * 0.22)).move_to(b.scr)
        gl = label("tiny 'grappling hook'", 26, ACCENT, BOLD).next_to(b, DOWN, buff=0.25)
        self.play(FadeIn(hook, scale=0.5), FadeIn(gl))
        self.cue("pulled over the rest")
        rope = Line(b.scr.get_left(), a.scr.get_right(), color=ACCENT, stroke_width=4)
        self.play(Create(rope))
        w = worm(6, GREEN_C, 0.13).move_to(a.scr)
        self.play(FadeIn(w))
        self.play(w.animate.move_to(b.scr), FadeOut(hook), run_time=1.3)
        self.finish()


class Finger(TimedScene):
    def construct(self):
        h = head("DOOR 2: FINGER", 72, PURPLE_C)
        self.play(FadeIn(h))
        self.cue("fixed-size box of memory")
        cells = VGroup(*[Square(0.55, stroke_color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1) for _ in range(12)]).arrange(RIGHT, buff=0)
        cells.move_to(DOWN * 0.2)
        box = SurroundingRectangle(cells[:8], color=PURPLE_C, buff=0.06, stroke_width=5)
        bl = label("REQUEST BOX", 26, PURPLE_C, BOLD).next_to(box, UP, buff=0.15)
        nx = VGroup(*[mono("▶", 22, BLUE_C).move_to(c) for c in cells[8:]])
        nl = label("WHAT TO DO NEXT", 22, BLUE_C, BOLD).next_to(cells[8:], UP, buff=0.15)
        self.play(FadeIn(cells), Create(box), FadeIn(bl), FadeIn(nx), FadeIn(nl))
        self.cue("without checking its length")
        nc = pill("NO LENGTH CHECK", RED_C, 28, INK).next_to(cells, DOWN, buff=0.5)
        self.play(FadeIn(nc, scale=1.2))
        self.cue("far too long")
        letters = VGroup(*[mono("A", 26, ACCENT).move_to(c) for c in cells[:8]])
        self.play(LaggedStart(*[FadeIn(l, scale=0.4) for l in letters], lag_ratio=0.12), run_time=1.2)
        self.cue("spilled past the box")
        bad = VGroup(*[mono("X", 26, RED_C).move_to(c) for c in cells[8:]])
        self.play(LaggedStart(*[FadeOut(n) for n in nx], lag_ratio=0.1),
                  LaggedStart(*[FadeIn(b, scale=0.4) for b in bad], lag_ratio=0.15),
                  *[c.animate.set_fill(RED_C, 0.35) for c in cells[8:]], run_time=1.2)
        self.cue("overwrote what the computer would do next")
        self.play(Indicate(nl, color=RED_C), nl.animate.set_color(RED_C))
        self.cue("buffer overflow")
        bo = title("BUFFER OVERFLOW", 64, RED_C).move_to(UP * 1.9)
        self.play(FadeOut(bl), FadeOut(nl), FadeOut(h), FadeIn(bo, scale=1.2))
        self.finish()


class Passwords(TimedScene):
    def construct(self):
        h = head("TRICK 3: GUESSING", 72, RED_C)
        self.play(FadeIn(h))
        sc = screen(6.6, 3.4, "login: alice", INK).move_to(DOWN * 0.5)
        self.play(FadeIn(sc))
        tries = [("(no password)", "no password at all"), ("alice", "the user's name"),
                 ("alicealice", "the name twice"), ("ecila", "the name backwards")]
        rows = VGroup()
        for i, (t, c) in enumerate(tries):
            self.cue(c)
            r = VGroup(mono(t, 30, INK), cross(0.6)).arrange(RIGHT, buff=0.3)
            r.move_to(sc.s.get_top() + DOWN * (0.5 + 0.6 * i)).align_to(sc.s, LEFT).shift(RIGHT * 0.4)
            rows.add(r)
            self.play(FadeIn(r[0], shift=RIGHT * 0.2), run_time=0.4)
            self.play(Create(r[1]), run_time=0.3)
        self.cue("four hundred and thirty-two words")
        n = pill("432-WORD LIST", ACCENT, 32).move_to(RIGHT * 2.4 + DOWN * 0.3)
        self.play(FadeIn(n, scale=1.3))
        self.cue("whole dictionary")
        book = VGroup(Rectangle(width=1.2, height=1.5, stroke_width=0, fill_color=BLUE_C, fill_opacity=1),
                      label("DICT", 24, BG, BOLD))
        book[1].move_to(book[0])
        book.next_to(n, DOWN, buff=0.3)
        self.play(FadeIn(book, shift=UP * 0.2))
        self.finish()


class Hiding(TimedScene):
    def construct(self):
        h = head("HIDING IN PLAIN SIGHT", 70, ACCENT)
        self.play(FadeIn(h))
        sc = screen(6.8, 3.4, "running programs", INK).move_to(DOWN * 0.5)
        names = ["csh", "sendmail", "WORM", "lpd", "cron"]
        rows = VGroup(*[mono(n, 30, RED_C if n == "WORM" else INK) for n in names]).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        rows.move_to(sc.s).align_to(sc.s, LEFT).shift(RIGHT * 0.5)
        self.play(FadeIn(sc), FadeIn(rows))
        self.cue("named itself")
        sh = mono("sh", 30, INK).move_to(rows[2]).align_to(rows[2], LEFT)
        self.play(Transform(rows[2], sh))
        self.cue("looked harmless")
        ok = tick(0.7).next_to(rows[2], RIGHT, buff=0.4)
        self.play(Create(ok))
        self.cue("deleted its own files")
        f = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.6, height=0.8, stroke_color=MUTED, stroke_width=2,
                                      fill_color=PANEL, fill_opacity=1) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to(RIGHT * 2.2 + DOWN * 0.5)
        self.play(FadeIn(f))
        self.play(LaggedStart(*[FadeOut(x, shift=DOWN * 0.3) for x in f], lag_ratio=0.2))
        self.cue("split into a fresh copy")
        w = worm(5, GREEN_C, 0.15).move_to(RIGHT * 2.2 + DOWN * 0.2)
        self.play(FadeIn(w))
        w2 = w.copy()
        self.play(w2.animate.shift(DOWN * 0.7), w.animate.set_opacity(0.3), run_time=0.7)
        self.play(FadeOut(w))
        self.cue("ran for long")
        cl = pill("NEW EVERY FEW MINUTES", PANEL, 26, ACCENT).next_to(sc, DOWN, buff=-0.1)
        self.play(FadeIn(cl))
        self.finish()


class Mistake(TimedScene):
    def construct(self):
        h = head("THE CHECK", 76, ACCENT)
        self.play(FadeIn(h))
        c = comp(None, BLUE_C, 2.0).move_to(LEFT * 2.6 + DOWN * 0.3)
        old = worm(5, GREEN_C, 0.13).move_to(c.scr)
        self.play(FadeIn(c), FadeIn(old))
        self.cue("is a copy already running here")
        new = worm(5, ACCENT, 0.13).move_to(LEFT * 5.2 + UP * 1.4)
        q = label("ALREADY HERE?", 30, INK, BOLD).move_to(RIGHT * 2.2 + UP * 1.2)
        self.play(FadeIn(new), new.animate.next_to(c, UP, buff=0.1), FadeIn(q))
        self.cue("fake the answer")
        lie = pill("YES (FAKE)", RED_C, 28, INK).next_to(q, DOWN, buff=0.2)
        self.play(FadeIn(lie, scale=1.2))
        self.cue("one time in seven")
        dice = VGroup(*[Square(0.55, stroke_color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1) for _ in range(7)]).arrange(RIGHT, buff=0.08)
        dice.move_to(RIGHT * 2.2 + DOWN * 0.6)
        dice[6].set_fill(RED_C, 1)
        one7 = title("1 IN 7", 60, RED_C).next_to(dice, DOWN, buff=0.2)
        self.play(FadeOut(lie), LaggedStart(*[FadeIn(d, scale=0.5) for d in dice], lag_ratio=0.08), FadeIn(one7))
        self.cue("stayed anyway")
        self.play(new.animate.move_to(c.scr.get_center() + DOWN * 0.35), old.animate.shift(UP * 0.25))
        self.cue("quiet experiment into a flood")
        many = VGroup(*[worm(4, [GREEN_C, ACCENT, RED_C][i % 3], 0.08).move_to(
            c.scr.get_center() + RIGHT * ((i % 4) - 1.5) * 0.45 + UP * ((i // 4) - 1) * 0.35) for i in range(12)])
        self.play(FadeOut(VGroup(old, new)), LaggedStart(*[FadeIn(m, scale=0.3) for m in many], lag_ratio=0.06),
                  c.scr.animate.set_stroke(RED_C), run_time=1.4)
        fl = title("A FLOOD", 70, RED_C).move_to(RIGHT * 2.2 + UP * 1.2)
        self.play(FadeOut(q), FadeIn(fl, scale=1.3))
        self.finish()


class Launch(TimedScene):
    def construct(self):
        h = head("NOVEMBER 2, EVENING", 72, ACCENT)
        self.play(FadeIn(h))
        cs, es = network(BLUE_C, 0.6)
        cs.shift(DOWN * 0.5)
        es.shift(DOWN * 0.5)
        self.play(FadeIn(cs), FadeIn(es))
        self.cue("a computer at MIT")
        mit = label("MIT", 28, ACCENT, BOLD).next_to(cs[1], UP, buff=0.08)
        self.play(FadeIn(mit), Indicate(cs[1].scr, color=ACCENT))
        self.cue("Within hours")
        clk = clock("+ HOURS", ACCENT, 30).move_to(LEFT * 3.7 + UP * 2.05)
        self.play(FadeIn(clk))
        order = [1, 0, 2, 5, 4, 3, 6, 8, 7, 9]
        self.play(LaggedStart(*[cs[i].scr.animate.set_stroke(GREEN_C).set_fill(GREEN_C, 0.25) for i in order], lag_ratio=0.15), run_time=2.0)
        self.cue("copy after copy")
        dots = VGroup(*[Dot(radius=0.05, color=GREEN_C).move_to(cs[i].scr.get_center() + RIGHT * (k - 1) * 0.16)
                        for i in range(10) for k in range(3)])
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.02), run_time=1.2)
        self.cue("stole a little power")
        m = meter(0.15, 2.4).move_to(RIGHT * 2.9 + UP * 2.05)
        ml = label("CPU", 24, MUTED, BOLD).next_to(m, LEFT, buff=0.2)
        self.play(FadeIn(m), FadeIn(ml))
        self.play(m[1].animate.stretch_to_fit_width(2.0).align_to(m[0], LEFT).set_fill(ACCENT), run_time=1.0)
        self.cue("could do nothing else")
        self.play(m[1].animate.stretch_to_fit_width(3.0).align_to(m[0], LEFT).set_fill(RED_C),
                  *[c.scr.animate.set_stroke(RED_C).set_fill(RED_C, 0.35) for c in cs], dots.animate.set_color(RED_C), run_time=1.0)
        self.finish()


class Night(TimedScene):
    def construct(self):
        h = head("THAT NIGHT", 76, ACCENT)
        self.play(FadeIn(h))
        cs, es = network(RED_C, 0.6)
        cs.shift(DOWN * 0.5)
        es.shift(DOWN * 0.5)
        for c in cs:
            c.scr.set_fill(RED_C, 0.3)
        self.play(FadeIn(cs), FadeIn(es))
        self.cue("grind to a halt")
        self.play(LaggedStart(*[Wiggle(c, scale_value=1.05, rotation_angle=0.03 * TAU) for c in cs[:5]], lag_ratio=0.1))
        self.cue("unplugged from the network")
        cut = [e for k, e in enumerate(es) if 3 in NET_EDGES[k] or 9 in NET_EDGES[k] or 7 in NET_EDGES[k]]
        self.play(*[FadeOut(e) for e in cut], *[cs[i].animate.set_opacity(0.4) for i in (3, 7, 9)])
        self.cue("something had gone wrong")
        self.play(FadeOut(VGroup(cs, es)))
        p = person(ACCENT, 1.6).move_to(LEFT * 3.4 + DOWN * 0.3)
        q = title("!", 100, RED_C).next_to(p, UP, buff=0.1)
        self.play(FadeIn(p), FadeIn(q, scale=1.4))
        self.cue("anonymous message")
        msg = card([("ANONYMOUS MESSAGE", 30, ACCENT, BOLD), ("how to stop the worm", 26, INK, NORMAL)], 4.4).move_to(RIGHT * 1.6 + UP * 0.5)
        self.play(FadeIn(msg, shift=LEFT * 0.3))
        self.cue("network clogged")
        jam = VGroup(*[Dot(radius=0.09, color=RED_C).move_to(RIGHT * (0.0 + 0.35 * k) + DOWN * 1.3 + UP * 0.12 * np.sin(k)) for k in range(12)])
        jam.move_to(RIGHT * 1.6 + DOWN * 1.3)
        self.play(LaggedStart(*[FadeIn(j, scale=0.3) for j in jam], lag_ratio=0.05))
        self.cue("few people saw it in time")
        self.play(msg.animate.set_opacity(0.3), Create(cross(1.4).move_to(msg)))
        self.finish()


class Fightback(TimedScene):
    def construct(self):
        h = head("THE FIGHTBACK", 76, GREEN_C)
        self.play(FadeIn(h))
        self.cue("Berkeley and MIT")
        b = card([("BERKELEY", 36, BLUE_C, BOLD)], 3.0, BLUE_C).move_to(LEFT * 2.6 + UP * 1.2)
        m = card([("MIT", 36, ACCENT, BOLD)], 3.0).move_to(RIGHT * 2.6 + UP * 1.2)
        self.play(FadeIn(b, shift=DOWN * 0.2), FadeIn(m, shift=DOWN * 0.2))
        self.cue("took them apart")
        w = worm(6, GREEN_C, 0.2).move_to(DOWN * 0.4)
        self.play(FadeIn(w))
        parts = w[0]
        self.play(*[s.animate.shift(RIGHT * (i - 2.5) * 0.35 + UP * (0.25 if i % 2 else -0.25)) for i, s in enumerate(parts)], FadeOut(w[1]), run_time=0.9)
        self.cue("Just before six")
        clk = clock("5:58 AM", ACCENT, 40).move_to(DOWN * 0.4)
        self.play(FadeOut(parts), FadeIn(clk, scale=1.3))
        self.cue("Keith Bostic")
        kb = label("Keith Bostic, Berkeley", 30, INK, BOLD).next_to(clk, DOWN, buff=0.3)
        self.play(FadeIn(kb))
        self.cue("first fix")
        fx = pill("FIRST FIX POSTED", GREEN_C, 32).next_to(kb, DOWN, buff=0.25)
        self.play(FadeIn(fx, scale=1.2))
        self.cue("cut themselves off")
        self.play(FadeOut(VGroup(b, m)))
        cs = VGroup(*[comp(None, BLUE_C, 0.6) for _ in range(3)]).arrange(RIGHT, buff=1.6).move_to(UP * 1.3)
        ln = VGroup(*[DashedLine(cs[i].get_right(), cs[i + 1].get_left(), color=RED_C, stroke_width=3) for i in range(2)])
        self.play(FadeIn(cs), Create(ln))
        self.cue("help arrived slowly")
        snail = VGroup(Circle(radius=0.2, stroke_color=ACCENT, stroke_width=4), Line(LEFT * 0.35, RIGHT * 0.25, color=ACCENT, stroke_width=4).shift(DOWN * 0.2))
        snail.next_to(cs[0], RIGHT, buff=0.2).shift(DOWN * 0.1)
        self.play(FadeIn(snail))
        self.play(snail.animate.shift(RIGHT * 0.8), run_time=1.4, rate_func=linear)
        self.finish()


class Decompiled(TimedScene):
    def construct(self):
        h = head("NOVEMBER 4: INSIDE THE WORM", 64, ACCENT)
        self.play(FadeIn(h))
        self.cue("machine code")
        hexs = screen(3.8, 2.8, "machine code", MUTED).move_to(LEFT * 2.4 + DOWN * 0.3)
        hx = lines_in(hexs.s, ["8f 3a 01 c4", "d0 ef 2b 00", "9e 11 f0 7c", "c3 04 5a 88"], 28, MUTED)
        self.play(FadeIn(hexs), FadeIn(hx))
        self.cue("readable instructions")
        src = screen(3.8, 2.8, "readable code", GREEN_C).move_to(RIGHT * 2.4 + DOWN * 0.3)
        sx = lines_in(src.s, ["get_in(host);", "copy_self();", "if (rand()%7)", "  check();"], 28, GREEN_C)
        ar = Arrow(hexs.get_right(), src.get_left(), color=ACCENT, buff=0.1)
        self.play(GrowArrow(ar), FadeIn(src), FadeIn(sx))
        self.cue("no code to wipe disks")
        nope = VGroup(label("WIPE DISKS", 28, INK, BOLD), label("STEAL FILES", 28, INK, BOLD)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.3)
        bg = BackgroundRectangle(nope, color=PANEL, fill_opacity=1, buff=0.3)
        self.play(FadeOut(VGroup(hexs, hx, ar)), src.animate.set_opacity(0.3), sx.animate.set_opacity(0.3), FadeIn(bg), FadeIn(nope))
        xs = VGroup(*[cross(0.6).next_to(n, LEFT, buff=0.25) for n in nope])
        self.play(Create(xs))
        self.cue("not built to destroy")
        self.play(Indicate(nope, color=ACCENT))
        self.cue("its own copies piling up")
        self.play(FadeOut(VGroup(bg, nope, xs, src, sx)))
        pile = VGroup(*[worm(4, [GREEN_C, ACCENT, RED_C][i % 3], 0.1) for i in range(15)])
        for i, p in enumerate(pile):
            p.move_to(DOWN * 1.8 + UP * (i // 5) * 0.5 + RIGHT * ((i % 5) - 2) * 0.9 + RIGHT * 0.2 * (i // 5))
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.5) for p in pile], lag_ratio=0.08), run_time=1.6)
        self.finish()


class HowMany(TimedScene):
    def construct(self):
        h = head("HOW MANY?", 80, ACCENT)
        self.play(FadeIn(h))
        self.cue("six thousand")
        big = title("6,000", 150, RED_C).move_to(UP * 0.8)
        self.play(FadeIn(big, scale=1.3))
        self.cue("a tenth of the internet")
        grid = VGroup(*[Square(0.32, stroke_width=0, fill_color=RED_C if i == 0 else DIM, fill_opacity=1) for i in range(10)]).arrange(RIGHT, buff=0.08)
        grid.next_to(big, DOWN, buff=0.3)
        gl = label("1 in 10?", 28, INK, BOLD).next_to(grid, RIGHT, buff=0.3)
        self.play(FadeIn(grid), FadeIn(gl))
        self.cue("Paul Graham")
        pg = card([("PAUL GRAHAM", 32, ACCENT, BOLD), ("friend of Morris", 24, INK, NORMAL)], 3.6).move_to(DOWN * 1.85)
        self.play(FadeIn(pg, shift=UP * 0.2))
        self.cue("was a guess")
        g = pill("A GUESS", RED_C, 40, INK).rotate(0.12).move_to(big.get_center() + RIGHT * 2.6 + UP * 0.6)
        self.play(FadeIn(g, scale=1.6))
        self.cue("couple of thousand")
        alt = title("~2,000?", 90, BLUE_C).move_to(big)
        self.play(FadeOut(pg), Transform(big, alt), FadeOut(g))
        self.cue("Nobody really knows")
        q = title("?", 140, ACCENT).next_to(alt, RIGHT, buff=0.3)
        self.play(FadeOut(grid), FadeOut(gl), FadeIn(q, scale=1.5))
        self.finish()


class Cost(TimedScene):
    def construct(self):
        h = head("THE COST", 80, ACCENT)
        self.play(FadeIn(h))
        self.cue("Cleaning one site")
        c = comp("ONE SITE", BLUE_C, 1.3).move_to(LEFT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(c))
        self.cue("two hundred")
        lo = title("$200", 80, GREEN_C).move_to(RIGHT * 0.4 + UP * 0.6)
        self.play(FadeIn(lo))
        self.cue("fifty-three thousand dollars")
        hi = title("→ $53,000", 80, RED_C).next_to(lo, RIGHT, buff=0.3)
        g = VGroup(lo, hi)
        fit(g, 6.4).move_to(RIGHT * 1.6 + UP * 0.6)
        self.play(FadeIn(hi, shift=LEFT * 0.3))
        self.cue("Clifford Stoll")
        st = card([("CLIFFORD STOLL", 32, ACCENT, BOLD), ("for a US government report", 24, INK, NORMAL)], 4.0).move_to(RIGHT * 1.6 + DOWN * 1.2)
        self.play(FadeIn(st))
        self.cue("a hundred thousand")
        self.play(FadeOut(VGroup(c, g, st)))
        t1 = title("$100,000", 90, GREEN_C).move_to(UP * 0.7)
        self.play(FadeIn(t1))
        self.cue("ten million dollars")
        t2 = title("$10,000,000", 90, RED_C).next_to(t1, DOWN, buff=0.3)
        to = label("to", 30, MUTED).move_to(VGroup(t1, t2))
        VGroup(t1, t2).arrange(DOWN, buff=0.7).move_to(DOWN * 0.1)
        to.move_to(VGroup(t1, t2))
        self.play(FadeIn(t2, shift=UP * 0.3), FadeIn(to))
        self.finish()


class Trial(TimedScene):
    def construct(self):
        h = head("THE TRIAL", 80, ACCENT)
        self.play(FadeIn(h))
        self.cue("Computer Fraud and Abuse Act")
        law = card([("COMPUTER FRAUD", 36, INK, BOLD), ("AND ABUSE ACT · 1986", 36, INK, BOLD)], 5.6, BLUE_C).move_to(UP * 0.6)
        self.play(FadeIn(law, shift=DOWN * 0.2))
        self.cue("January 1990")
        d = pill("JANUARY 1990", PANEL, 32, ACCENT).next_to(law, DOWN, buff=0.35)
        self.play(FadeIn(d))
        self.cue("guilty")
        gv = title("GUILTY", 110, RED_C).move_to(DOWN * 0.3)
        self.play(FadeOut(law), FadeOut(d), FadeIn(gv, scale=1.4))
        self.cue("first felony conviction")
        f = pill("FIRST FELONY CONVICTION UNDER THE LAW", ACCENT, 28).next_to(gv, DOWN, buff=0.3)
        fit(f, 8.8)
        self.play(FadeIn(f, shift=UP * 0.2))
        self.cue("three years of probation")
        self.play(FadeOut(gv), FadeOut(f))
        items = VGroup(card([("3 YEARS", 44, ACCENT, BOLD), ("probation", 26, INK, NORMAL)], 2.7),
                       card([("400 HOURS", 44, ACCENT, BOLD), ("community service", 26, INK, NORMAL)], 2.7),
                       card([("$10,000", 44, ACCENT, BOLD), ("fine", 26, INK, NORMAL)], 2.7)).arrange(RIGHT, buff=0.3)
        fit(items, 9.0).move_to(DOWN * 0.3)
        self.play(FadeIn(items[0], shift=UP * 0.2))
        self.cue("four hundred hours")
        self.play(FadeIn(items[1], shift=UP * 0.2))
        self.cue("ten thousand dollar fine")
        self.play(FadeIn(items[2], shift=UP * 0.2))
        self.finish()


class CornellReport(TimedScene):
    def construct(self):
        h = head("CORNELL'S VERDICT", 72, ACCENT)
        self.play(FadeIn(h))
        self.cue("Its commission")
        doc = VGroup(Rectangle(width=2.0, height=2.6, stroke_width=0, fill_color="#EFE7D6", fill_opacity=1))
        doc.add(*[Line(LEFT * 0.7, RIGHT * 0.7, color="#8A8070", stroke_width=3).move_to(doc[0].get_top() + DOWN * (0.4 + 0.3 * i)) for i in range(7)])
        doc.move_to(LEFT * 3.4 + DOWN * 0.3)
        self.play(FadeIn(doc, shift=UP * 0.3))
        self.cue("creation of a genius")
        g = VGroup(label("A GENIUS", 34, INK, BOLD), cross(0.6)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 1.3 + UP * 1.1)
        self.play(FadeIn(g[0]), Create(g[1]))
        self.cue("act of a criminal")
        c = VGroup(label("A CRIMINAL", 34, INK, BOLD), cross(0.6)).arrange(RIGHT, buff=0.3).next_to(g, DOWN, buff=0.35).align_to(g, LEFT)
        self.play(FadeIn(c[0]), Create(c[1]))
        self.cue("did not want to clog")
        n = label("didn't mean to clog the machines", 28, MUTED).next_to(c, DOWN, buff=0.5).align_to(g, LEFT)
        fit(n, 5.6)
        self.play(FadeIn(n))
        self.cue("clearly should have known")
        s = pill("SHOULD HAVE KNOWN", RED_C, 32, INK).next_to(n, DOWN, buff=0.35).align_to(g, LEFT)
        self.play(FadeIn(s, scale=1.2))
        self.finish()


class Cert(TimedScene):
    def construct(self):
        h = head("A NEW DEFENCE", 76, GREEN_C)
        self.play(FadeIn(h))
        self.cue("The Pentagon's research agency")
        d = card([("DARPA", 40, BLUE_C, BOLD), ("Pentagon research agency", 24, INK, NORMAL)], 3.6, BLUE_C).move_to(LEFT * 2.6 + UP * 0.9)
        self.play(FadeIn(d, shift=RIGHT * 0.2))
        self.cue("Carnegie Mellon University")
        c = card([("CARNEGIE MELLON", 34, ACCENT, BOLD), ("University", 24, INK, NORMAL)], 3.6).move_to(RIGHT * 2.6 + UP * 0.9)
        ar = Arrow(d.get_right(), c.get_left(), color=MUTED, buff=0.1)
        self.play(GrowArrow(ar), FadeIn(c, shift=LEFT * 0.2))
        self.cue("emergency response team")
        cert = title("CERT", 110, GREEN_C).move_to(DOWN * 1.1)
        self.play(FadeIn(cert, scale=1.4))
        self.cue("around the world")
        dots = VGroup(*[Dot(radius=0.12, color=GREEN_C).move_to(cert.get_center() + 2.4 * np.array([np.cos(a), 0.45 * np.sin(a), 0]))
                        for a in np.linspace(0, TAU, 10, endpoint=False)])
        self.play(LaggedStart(*[GrowFromCenter(x) for x in dots], lag_ratio=0.08))
        self.finish()


class Afterlife(TimedScene):
    def construct(self):
        h = head("WHAT HAPPENED NEXT", 72, ACCENT)
        self.play(FadeIn(h))
        tl = Line(LEFT * 4.4, RIGHT * 4.4, color=MUTED, stroke_width=4).move_to(DOWN * 0.4)
        self.play(Create(tl))
        evs = [("PhD at Harvard", "HARVARD", "PhD", -3.6),
               ("Viaweb", "1998", "Viaweb → Yahoo", -1.2),
               ("Y Combinator", "2005", "Y Combinator", 1.2),
               ("professor at MIT", "MIT", "professor", 3.6)]
        for cue_t, top, bot, x in evs:
            self.cue(cue_t)
            dot = Dot(radius=0.13, color=ACCENT).move_to([x, -0.4, 0])
            t = label(top, 30, ACCENT, BOLD).next_to(dot, UP, buff=0.3)
            b = label(bot, 24, INK, BOLD).next_to(dot, DOWN, buff=0.3)
            fit(b, 2.2)
            self.play(GrowFromCenter(dot), FadeIn(t, shift=DOWN * 0.2), FadeIn(b, shift=UP * 0.2), run_time=0.6)
        self.finish()


class Today(TimedScene):
    def construct(self):
        h = head("THE DOORS TODAY", 72, ACCENT)
        self.play(FadeIn(h))
        self.cue("Buffer overflows")
        bo = pill("BUFFER OVERFLOWS: STILL COMMON", RED_C, 30, INK).next_to(h, DOWN, buff=0.3)
        fit(bo, 8.8)
        self.play(FadeIn(bo))
        self.cue("your devices get updates")
        ph = RoundedRectangle(corner_radius=0.25, width=1.8, height=3.2, stroke_color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to(LEFT * 2.8 + DOWN * 0.7)
        up = label("UPDATE", 26, GREEN_C, BOLD).move_to(ph.get_top() + DOWN * 0.6)
        bar = meter(0.1, 1.3).next_to(up, DOWN, buff=0.3)
        self.play(FadeIn(ph), FadeIn(up), FadeIn(bar))
        self.play(bar[1].animate.stretch_to_fit_width(1.3).align_to(bar[0], LEFT), run_time=1.2)
        self.cue("closes a door")
        dr = door("PATCHED", GREEN_C, 1.4, 2.0).move_to(RIGHT * 1.8 + DOWN * 0.6)
        lockt = tick(1.0).move_to(dr[0])
        self.play(FadeIn(dr), Create(lockt))
        self.cue("before a worm can find it")
        w = worm(5, GREEN_C, 0.14).move_to(RIGHT * 4.0 + DOWN * 0.6)
        self.play(FadeIn(w))
        self.play(w.animate.shift(LEFT * 0.6), run_time=0.5)
        self.play(w.animate.shift(RIGHT * 0.6).set_opacity(0.4), run_time=0.5)
        self.cue("trust a neighbour")
        nt = label("no more trust-by-default", 28, INK, BOLD).move_to(RIGHT * 1.6 + UP * 1.25)
        self.play(FadeIn(nt))
        self.finish()


class Callback(TimedScene):
    def construct(self):
        ph = RoundedRectangle(corner_radius=0.3, width=2.4, height=4.2, stroke_color=INK, stroke_width=5, fill_color=PANEL, fill_opacity=1).move_to(DOWN * 0.3)
        up = label("Security update", 24, INK, BOLD).move_to(ph.get_top() + DOWN * 0.8)
        btn = pill("INSTALL", GREEN_C, 26).next_to(up, DOWN, buff=0.4)
        self.play(FadeIn(ph), FadeIn(up))
        self.cue("security update")
        self.play(FadeIn(btn, scale=1.2))
        self.cue("Wednesday night in 1988")
        self.play(VGroup(ph, up, btn).animate.shift(LEFT * 3.2).scale(0.8))
        d = head("NOVEMBER 2, 1988", 72, ACCENT)
        self.play(FadeIn(d))
        self.cue("One small program")
        w = worm(6, GREEN_C, 0.18).move_to(RIGHT * 1.6 + UP * 1.1)
        self.play(FadeIn(w, scale=0.5))
        self.cue("one careless rule")
        r = title("1 IN 7", 72, RED_C).move_to(RIGHT * 1.6 + DOWN * 0.1)
        self.play(FadeIn(r, scale=1.3))
        self.cue("could not trust everyone")
        l = pill("TRUST NO ONE BY DEFAULT", ACCENT, 30).move_to(RIGHT * 1.6 + DOWN * 1.4)
        fit(l, 5.6)
        self.play(FadeIn(l, shift=UP * 0.2))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        h = head("NEXT TIME", 80, ACCENT)
        self.play(FadeIn(h))
        self.cue("every language on Earth")
        glyphs = VGroup(*[label(g, 72, c, BOLD) for g, c in [("A", INK), ("Ж", BLUE_C), ("ا", GREEN_C), ("中", ACCENT), ("Ω", PURPLE_C), ("あ", RED_C)]]).arrange(RIGHT, buff=0.55).move_to(UP * 0.4)
        self.play(LaggedStart(*[FadeIn(g, scale=0.5) for g in glyphs], lag_ratio=0.15))
        self.cue("into one phone")
        ph = RoundedRectangle(corner_radius=0.2, width=1.4, height=2.2, stroke_color=INK, stroke_width=4).move_to(DOWN * 1.2)
        self.play(FadeIn(ph), glyphs.animate.scale(0.35).move_to(DOWN * 1.2))
        self.cue("Unicode")
        u = title("UNICODE", 96, ACCENT).move_to(UP * 0.9)
        self.play(FadeIn(u, scale=1.3))
        self.finish()


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: a big red-eyed worm across a cracked screen, three big words."""
    def construct(self):
        self.camera.background_color = BG
        c = RIGHT * 3.2 + DOWN * 0.1
        scr = RoundedRectangle(corner_radius=0.3, width=6.0, height=4.4, stroke_color=RED_C, stroke_width=10,
                               fill_color=TERM_BG, fill_opacity=1).move_to(c).rotate(-0.08)
        crack = polyline([[c[0] - 1.8, 1.9, 0], [c[0] - 0.9, 0.7, 0], [c[0] - 1.3, -0.2, 0], [c[0] + 0.2, -1.1, 0], [c[0] + 0.0, -2.0, 0]], INK, 5)
        w = worm(7, GREEN_C, 0.5).rotate(0.22).move_to(c + DOWN * 0.1)
        for i, s in enumerate(w[0]):
            s.set_fill(interpolate_color(ManimColor("#1F8A57"), ManimColor(GREEN_C), i / 6), 1).set_stroke(BG, 5)
        w[1].set_color(RED_C).scale(1.3)
        self.add(scr, crack, w)
        yt = Text("1988", font=TITLE_FONT, font_size=56, color=BG)
        p = RoundedRectangle(corner_radius=.15, width=yt.width + .6, height=yt.height + .35, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, yt.move_to(p))
        words = VGroup(title("THE", 180, INK), title("INTERNET", 180, INK), title("GOT SICK", 180, RED_C)).arrange(DOWN, buff=.0, aligned_edge=LEFT)
        left = VGroup(words, tag).arrange(DOWN, buff=.3, aligned_edge=LEFT)
        left.scale_to_fit_height(6.8)
        fit(left, 5.6).to_edge(LEFT, buff=.5)
        self.add(left)
