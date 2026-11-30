from pipeline.style import *  # noqa: F401,F403


# ---------- local building blocks ----------
def black_hole(r=0.6, glow=ACCENT):
    halo = VGroup(*[Circle(radius=r * k, stroke_width=0, fill_color=glow, fill_opacity=0.07)
                    for k in np.linspace(1.3, 2.6, 6)])
    ring = Annulus(inner_radius=r, outer_radius=r * 1.28, fill_color=glow, fill_opacity=0.95, stroke_width=0)
    core = Circle(radius=r, stroke_width=0, fill_color="#000000", fill_opacity=1)
    g = VGroup(halo, ring, core)
    g.core = core
    return g


def dish(scale=1.0, color=INK):
    bowl = Arc(radius=1.0, start_angle=PI + 0.35, angle=PI - 0.7, color=color, stroke_width=7)
    rim = Line(bowl.get_start(), bowl.get_end(), color=color, stroke_width=2, stroke_opacity=0.5)
    feed = Line(bowl.point_from_proportion(0.5), bowl.point_from_proportion(0.5) + UP * 0.75,
                color=color, stroke_width=3)
    tip = Dot(feed.get_end(), radius=0.07, color=ACCENT)
    leg_top = bowl.point_from_proportion(0.5)
    legs = VGroup(Line(leg_top, leg_top + DOWN * 0.8 + LEFT * 0.45, color=MUTED, stroke_width=5),
                  Line(leg_top, leg_top + DOWN * 0.8 + RIGHT * 0.45, color=MUTED, stroke_width=5))
    g = VGroup(legs, bowl, rim, feed, tip).rotate(-0.35, about_point=leg_top)
    g.scale(scale)
    g.tip = tip
    return g


def wave(freq=3.0, amp=0.35, width=4.0, color=BLUE_C, stroke=4, phase=0.0):
    return FunctionGraph(lambda x: amp * np.sin(freq * x + phase), x_range=[-width / 2, width / 2],
                         color=color, stroke_width=stroke)


def messy_wave(width=4.4, amp=0.28, color=INK):
    f = lambda x: amp * (np.sin(2.1 * x) + 0.8 * np.sin(5.3 * x + 1) + 0.6 * np.sin(9.7 * x + 2))
    return FunctionGraph(f, x_range=[-width / 2, width / 2], color=color, stroke_width=4)


def noise_line(width=9.0, amp=0.25, seed=4, blip_at=None, color=MUTED):
    import random
    rnd = random.Random(seed)
    xs = np.linspace(-width / 2, width / 2, 160)
    pts = []
    for x in xs:
        y = rnd.uniform(-amp, amp)
        if blip_at is not None and abs(x - blip_at) < 0.05:
            y = amp * 4.2
        pts.append([x, y, 0])
    line = VMobject(color=color, stroke_width=2.5)
    line.set_points_as_corners([np.array(p) for p in pts])
    return line


def wifi_arcs(center=ORIGIN, n=3, color=ACCENT, r0=0.35, step=0.32, width=7):
    return VGroup(*[Arc(radius=r0 + i * step, start_angle=PI / 2 - 0.7, angle=1.4, arc_center=center,
                        color=color, stroke_width=width) for i in range(n)])


def laptop(w=2.2, color=INK):
    screen = RoundedRectangle(corner_radius=0.08, width=w, height=w * 0.62, stroke_color=color, stroke_width=4,
                              fill_color=PANEL, fill_opacity=1)
    base = Polygon(screen.get_corner(DL) + LEFT * 0.25, screen.get_corner(DR) + RIGHT * 0.25,
                   screen.get_corner(DR) + RIGHT * 0.25 + DOWN * 0.16, screen.get_corner(DL) + LEFT * 0.25 + DOWN * 0.16,
                   stroke_color=color, stroke_width=3, fill_color=MUTED, fill_opacity=1)
    g = VGroup(screen, base)
    g.screen = screen
    return g


def phone(h=1.2, color=INK):
    body = RoundedRectangle(corner_radius=h * 0.1, width=h * 0.52, height=h, stroke_color=color, stroke_width=3,
                            fill_color=PANEL, fill_opacity=1)
    return body


def router(color=INK):
    box = RoundedRectangle(corner_radius=0.12, width=2.0, height=0.6, stroke_color=color, stroke_width=4,
                           fill_color=PANEL, fill_opacity=1)
    ants = VGroup(Line(box.get_corner(UL) + RIGHT * 0.35, box.get_corner(UL) + RIGHT * 0.2 + UP * 0.8,
                       color=color, stroke_width=5),
                  Line(box.get_corner(UR) + LEFT * 0.35, box.get_corner(UR) + LEFT * 0.2 + UP * 0.8,
                       color=color, stroke_width=5))
    leds = VGroup(*[Dot(box.get_center() + RIGHT * (i - 1.5) * 0.3, radius=0.05, color=GREEN_C) for i in range(4)])
    return VGroup(ants, box, leds)


def chip(text="FFT", size=1.6, color=ACCENT):
    body = RoundedRectangle(corner_radius=0.1, width=size, height=size, stroke_color=color, stroke_width=4,
                            fill_color=PANEL, fill_opacity=1)
    pins = VGroup()
    for i in range(5):
        off = (i - 2) * size / 6
        for d in (UP, DOWN, LEFT, RIGHT):
            perp = np.array([d[1], d[0], 0])
            start = body.get_center() + d * size / 2 + perp * off
            pins.add(Line(start, start + d * 0.18, color=MUTED, stroke_width=4))
    t = Text(text, font=MONO_FONT, font_size=int(34 * size / 1.6), color=INK, weight=BOLD).move_to(body)
    g = VGroup(pins, body, t)
    g.body = body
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


def year_title(text, size=80, color=INK):
    return title(text, size, color).to_edge(UP, buff=0.35)


# ---------- scenes ----------
class Hook(TimedScene):
    def construct(self):
        date = year_title("1978", 96)
        place = label("a radio observatory in the Netherlands", 30, MUTED).next_to(date, DOWN, buff=0.12)
        self.play(AddTextLetterByLetter(date), run_time=0.8)
        self.play(FadeIn(place, shift=DOWN * 0.2), run_time=0.6)

        d = dish(1.35).move_to(LEFT * 3.6 + DOWN * 0.9)
        self.cue("observatory")
        self.play(FadeIn(d, shift=UP * 0.3), run_time=0.8)
        self.cue("John")
        who = VGroup(title("JOHN O'SULLIVAN", 56, ACCENT), label("young Australian engineer", 26, MUTED))
        who.arrange(DOWN, buff=0.08).move_to(RIGHT * 3.0 + DOWN * 1.85)
        self.play(FadeIn(who, shift=UP * 0.2))

        self.cue("hunting")
        sky = RIGHT * 3.4 + UP * 0.4
        q = title("?", 140, MUTED).move_to(sky)
        rays = VGroup(*[DashedLine(sky + LEFT * 0.6 + DOWN * 0.3 * i, d.tip.get_center(), color=MUTED,
                                   stroke_width=2) for i in range(-1, 2)])
        self.play(FadeIn(q), Create(rays), run_time=1.0)

        self.cue("black hole")
        bh = black_hole(0.22).move_to(sky)
        self.play(ReplacementTransform(q, bh), run_time=0.7)
        self.cue("smaller than")
        atom = label("smaller than an atom", 28, INK).next_to(bh, DOWN, buff=0.5)
        self.play(FadeIn(atom, shift=UP * 0.15), bh.animate.scale(1.6))

        self.cue("exploding")
        self.play(Flash(bh, color=ACCENT, flash_radius=1.4, num_lines=18, line_length=0.5),
                  bh.animate.scale(0.1).set_opacity(0), run_time=0.5)
        boom = Circle(radius=0.2, color=ACCENT, stroke_width=10).move_to(sky)
        self.play(boom.animate.scale(9).set_stroke(opacity=0), run_time=0.8)
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        s = stamp("NEVER FOUND", RED_C, 104)
        self.play(FadeIn(s, scale=2), run_time=0.35)
        self.cue("Nobody")
        nob = label("Nobody has. Not then, not since.", 34, MUTED).next_to(s, DOWN, buff=0.4)
        self.play(FadeIn(nob))

        self.cue("tools")
        self.play(FadeOut(s), FadeOut(nob))
        tools = VGroup(dish(0.7), chip("FFT", 1.2)).arrange(RIGHT, buff=0.9).shift(UP * 1.6)
        self.play(FadeIn(tools, shift=DOWN * 0.2))
        self.cue("billions")
        grid = VGroup(*[phone(0.6) for _ in range(24)]).arrange_in_grid(3, 8, buff=(0.35, 0.25)).shift(DOWN * 1.0)
        arrows = Arrow(tools.get_bottom(), grid.get_top(), color=ACCENT, buff=0.15)
        self.play(GrowArrow(arrows), LaggedStart(*[FadeIn(p, scale=0.5) for p in grid], lag_ratio=0.03),
                  run_time=1.3)
        self.cue("your hand")
        star = grid[11]
        arcs = wifi_arcs(star.get_top() + UP * 0.25, 3, ACCENT, 0.15, 0.13, 4)
        self.play(star.animate.set_stroke(ACCENT, 6).scale(1.5), FadeIn(arcs))

        self.cue("go back")
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.4)
        year = ValueTracker(1978)
        counter = always_redraw(lambda: title(str(int(round(year.get_value()))), 170, INK))
        self.add(counter)
        self.play(year.animate.set_value(1974), run_time=1.6, rate_func=smooth)
        self.finish()


class Hawking(TimedScene):
    def construct(self):
        head = VGroup(title("1974", 72, ACCENT), label("Stephen Hawking predicts…", 30, INK))
        head.arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.35)
        self.play(FadeIn(head, shift=DOWN * 0.2))

        self.cue("tiny black holes")
        bh = black_hole(0.45).move_to(LEFT * 3.8 + UP * 0.3)
        self.play(GrowFromCenter(bh))
        self.cue("Big Bang")
        bb = label("left over from the Big Bang", 26, MUTED).next_to(bh, DOWN, buff=0.7)
        self.play(FadeIn(bb))

        self.cue("leak")
        dirs = [np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(0, TAU, 12, endpoint=False)]
        sparks = VGroup(*[Dot(bh.get_center(), radius=0.05, color=ACCENT) for _ in dirs])
        self.play(*[s.animate.move_to(bh.get_center() + 1.4 * d).set_opacity(0) for s, d in zip(sparks, dirs)],
                  bh.animate.scale(0.6), run_time=1.6)
        self.cue("explode")
        self.play(Flash(bh, color=ACCENT, flash_radius=1.2, num_lines=16), bh.animate.scale(0.05).set_opacity(0),
                  run_time=0.6)

        self.cue("radio pulse")
        axis = Line(LEFT * 1.2, RIGHT * 5.6, color=MUTED, stroke_width=2).shift(UP * 0.3)
        spike = polyline([[-1.2, 0.3, 0], [1.6, 0.3, 0], [1.75, 1.9, 0], [1.9, 0.3, 0], [5.6, 0.3, 0]], ACCENT, 5)
        tag = label("a split-second radio pulse", 28, ACCENT).next_to(axis, DOWN, buff=0.3).shift(RIGHT * 0.6)
        self.play(Create(spike), FadeIn(tag), run_time=1.0)

        self.cue("searched")
        noise = noise_line(9.5, 0.32, seed=11).shift(DOWN * 1.6)
        self.play(FadeOut(spike), FadeOut(tag), FadeOut(bb), FadeOut(axis), Create(noise), run_time=1.0)
        lens = VGroup(Circle(radius=0.55, color=INK, stroke_width=5),
                      Line(ORIGIN, DR * 0.5, color=INK, stroke_width=7).shift(DR * 0.42))
        lens.move_to(noise.get_left() + RIGHT * 0.6 + UP * 0.1)
        hunt = label("mountains of radio noise", 30, INK).next_to(noise, UP, buff=0.6)
        self.play(FadeIn(lens), FadeIn(hunt))
        self.play(lens.animate.shift(RIGHT * 8.2), run_time=2.4, rate_func=there_and_back)
        self.finish()


class Evaporate(TimedScene):
    def construct(self):
        bh = black_hole(1.0).shift(LEFT * 3.2 + DOWN * 0.1)
        self.play(GrowFromCenter(bh))
        self.cue("swallow")
        arrows = VGroup(*[Arrow(bh.get_center() + 2.4 * np.array([np.cos(a), np.sin(a), 0]),
                                bh.get_center() + 1.5 * np.array([np.cos(a), np.sin(a), 0]),
                                color=MUTED, buff=0, stroke_width=4) for a in np.linspace(0, TAU, 8, endpoint=False)])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.08), run_time=1.0)
        forever = label("swallow everything, forever", 30, MUTED).to_edge(UP, buff=0.5)
        self.play(FadeIn(forever))

        self.cue("quantum")
        self.play(FadeOut(arrows), FadeOut(forever))
        q = label("quantum effects: black holes slowly glow", 30, ACCENT).to_edge(UP, buff=0.5)
        self.play(FadeIn(q), bh[0].animate.set_fill(opacity=0.16))
        self.cue("shrink")
        self.play(bh.animate.scale(0.75), run_time=1.0)

        self.cue("big black hole")
        bar_big = Rectangle(width=5.0, height=0.45, stroke_width=0, fill_color=BLUE_C, fill_opacity=1)
        bar_big.move_to(RIGHT * 2.9 + UP * 1.0)
        bar_age = Rectangle(width=0.5, height=0.45, stroke_width=0, fill_color=MUTED, fill_opacity=1)
        bar_age.next_to(bar_big, DOWN, buff=0.75).align_to(bar_big, LEFT)
        t_big = label("a big black hole's lifetime: far longer", 24, INK).next_to(bar_big, UP, buff=0.12).align_to(bar_big, LEFT)
        t_age = label("age of the universe", 24, MUTED).next_to(bar_age, UP, buff=0.12).align_to(bar_age, LEFT)
        self.play(GrowFromEdge(bar_big, LEFT), FadeIn(t_big), run_time=1.0)
        self.cue("age")
        self.play(GrowFromEdge(bar_age, LEFT), FadeIn(t_age))

        self.cue("tiny one")
        self.play(FadeOut(VGroup(bar_big, bar_age, t_big, t_age)))
        mountain = Polygon(RIGHT * 1.0 + DOWN * 1.4, RIGHT * 2.9 + UP * 1.0, RIGHT * 4.8 + DOWN * 1.4,
                           stroke_color=INK, stroke_width=4, fill_color="#2A3B5C", fill_opacity=1)
        snow = Polygon(RIGHT * 2.5 + UP * 0.5, RIGHT * 2.9 + UP * 1.0, RIGHT * 3.3 + UP * 0.5,
                       stroke_width=0, fill_color=INK, fill_opacity=1)
        tiny = black_hole(0.12).move_to(RIGHT * 2.9 + DOWN * 0.4)
        eq = label("as heavy as a mountain", 28, INK).next_to(mountain, UP, buff=0.3)
        self.play(FadeIn(VGroup(mountain, snow), shift=UP * 0.2), FadeIn(eq))
        self.cue("mountain")
        self.play(FadeIn(tiny, scale=0.3))
        self.cue("final flash")
        self.play(Flash(tiny, color=ACCENT, flash_radius=0.9, num_lines=14), tiny.animate.set_opacity(0),
                  run_time=0.6)
        now = label("…could be happening right now", 28, ACCENT).move_to(RIGHT * 2.9 + DOWN * 2.0)
        self.play(FadeIn(now))
        self.finish()


class Search(TimedScene):
    def construct(self):
        paper = card([("NATURE · 1978", 34, ACCENT, BOLD),
                      ("O'Sullivan, Ekers & Shaver", 28, INK, NORMAL),
                      ("Limits on cosmic radio bursts", 24, MUTED, NORMAL),
                      ("with microsecond time scales", 24, MUTED, NORMAL)], w=6.4)
        paper.move_to(UP * 1.4)
        self.cue("Nature")
        self.play(FadeIn(paper, shift=UP * 0.3))

        self.cue("millionths")
        burst = polyline([[-4, -1.2, 0], [-0.1, -1.2, 0], [0, 0.0, 0], [0.1, -1.2, 0], [4, -1.2, 0]], ACCENT, 5)
        bt = label("a burst lasting millionths of a second", 26, ACCENT).next_to(burst, DOWN, buff=0.3)
        self.play(Create(burst), FadeIn(bt))

        self.cue("nothing")
        flat = Line(LEFT * 4 + DOWN * 1.2, RIGHT * 4 + DOWN * 1.2, color=MUTED, stroke_width=5)
        self.play(Transform(burst, flat), FadeOut(bt))
        none = stamp("NOTHING", RED_C, 90).move_to(DOWN * 1.0)
        self.play(FadeIn(none, scale=1.8), run_time=0.35)

        self.cue("Westerbork")
        self.play(FadeOut(VGroup(paper, burst, none)))
        row = VGroup(*[dish(0.5) for _ in range(8)]).arrange(RIGHT, buff=0.25).move_to(UP * 1.4)
        wt = VGroup(title("WESTERBORK", 56, INK), label("a line of radio dishes · 1981", 26, MUTED))
        wt.arrange(DOWN, buff=0.08).next_to(row, DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in row], lag_ratio=0.08), FadeIn(wt), run_time=1.2)

        self.cue("film")
        strip = Rectangle(width=11.5, height=0.9, stroke_color=INK, stroke_width=3, fill_color="#111111",
                          fill_opacity=1).move_to(DOWN * 1.9)
        holes = VGroup(*[Square(0.1, stroke_width=0, fill_color=INK, fill_opacity=0.8).move_to(
            strip.get_left() + RIGHT * (0.3 + 0.45 * i) + UP * s * 0.34) for i in range(25) for s in (1, -1)])
        squig = noise_line(11.0, 0.18, seed=21, color=GREEN_C).move_to(strip)
        self.play(FadeIn(strip), FadeIn(holes), Create(squig), run_time=1.0)
        self.play(holes.animate.shift(LEFT * 0.45), run_time=1.0, rate_func=linear)
        self.cue("noise")
        nl = label("hundreds of meters of film", 26, MUTED).next_to(strip, UP, buff=0.12)
        self.play(FadeIn(nl))
        self.finish()


class Fourier(TimedScene):
    def construct(self):
        head = title("THE FAST FOURIER TRANSFORM", 60, ACCENT).to_edge(UP, buff=0.4)
        self.cue("Fast Fourier Transform")
        self.play(FadeIn(head, shift=DOWN * 0.2))

        self.cue("messy")
        mess = messy_wave(3.8).move_to(LEFT * 3.8 + DOWN * 0.3)
        mt = label("messy signal", 26, MUTED).next_to(mess, DOWN, buff=0.5)
        self.play(Create(mess), FadeIn(mt), run_time=1.0)
        box = chip("FFT", 1.4).move_to(DOWN * 0.3)
        a1 = Arrow(mess.get_right(), box.get_left(), color=INK, buff=0.25)
        self.play(GrowArrow(a1), FadeIn(box))

        self.cue("frequencies")
        cols = [BLUE_C, GREEN_C, PURPLE_C]
        bars = VGroup(*[Rectangle(width=0.5, height=h, stroke_width=0, fill_color=c, fill_opacity=1)
                        for h, c in zip([1.8, 1.4, 1.0], cols)])
        bars.arrange(RIGHT, buff=0.4, aligned_edge=DOWN).move_to(RIGHT * 3.9 + DOWN * 0.3)
        a2 = Arrow(box.get_right(), bars.get_left(), color=INK, buff=0.25)
        ft = label("the frequencies inside", 26, MUTED).next_to(bars, DOWN, buff=0.35)
        self.play(GrowArrow(a2), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2), FadeIn(ft))

        self.cue("chord")
        self.play(FadeOut(VGroup(a1, a2, box, ft, mt)), mess.animate.move_to(LEFT * 3.2 + DOWN * 0.3))
        notes = VGroup(*[VGroup(wave(f, 0.22, 3.6, c), label(n, 30, c, BOLD))
                         for f, c, n in zip([2.1, 5.3, 9.7], cols, ["C", "E", "G"])])
        for n in notes:
            n[1].next_to(n[0], RIGHT, buff=0.3)
        notes.arrange(DOWN, buff=0.45).move_to(RIGHT * 3.1 + DOWN * 0.3)
        self.play(ReplacementTransform(bars, notes), run_time=1.0)
        self.cue("naming")
        self.play(LaggedStart(*[Indicate(n[1], color=ACCENT, scale_factor=1.5) for n in notes], lag_ratio=0.3))
        self.finish()


class SkyPictures(TimedScene):
    def construct(self):
        dishes = VGroup(*[dish(0.7) for _ in range(3)]).arrange(RIGHT, buff=0.4).move_to(LEFT * 3.3 + DOWN * 1.0)
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.2) for d in dishes], lag_ratio=0.2))
        self.cue("photos")
        cam = label("no photos", 30, RED_C, BOLD).next_to(dishes, UP, buff=1.6)
        self.play(FadeIn(cam))
        self.cue("collects waves")
        waves = VGroup(*[wave(4, 0.15, 2.6, BLUE_C, 3).rotate(-PI / 2).move_to(d.tip.get_center() + UP * 1.5)
                         for d in dishes])
        self.play(FadeOut(cam), LaggedStart(*[Create(w) for w in waves], lag_ratio=0.2), run_time=1.2)

        self.cue("Fourier math")
        frame = Square(3.0, stroke_color=INK, stroke_width=4, fill_color="#05080F", fill_opacity=1)
        frame.move_to(RIGHT * 3.4 + UP * 0.2)
        arrow = Arrow(dishes.get_right() + UP * 1.2, frame.get_left(), color=ACCENT, buff=0.2)
        fl = label("Fourier math", 26, ACCENT).next_to(arrow, UP, buff=0.1)
        blob = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=0.18)
                        for r in (1.1, 0.8, 0.5)]).move_to(frame)
        self.play(GrowArrow(arrow), FadeIn(fl), FadeIn(frame), FadeIn(blob))
        self.cue("pictures of the sky")
        pic = label("a picture of the sky", 26, MUTED).next_to(frame, DOWN, buff=0.25)
        self.play(FadeIn(pic))

        self.cue("1977")
        sharp = VGroup(Dot(frame.get_center() + LEFT * 0.5 + UP * 0.3, radius=0.16, color=ACCENT),
                       Dot(frame.get_center() + RIGHT * 0.6 + DOWN * 0.2, radius=0.12, color=ACCENT),
                       Dot(frame.get_center() + DOWN * 0.7 + LEFT * 0.2, radius=0.09, color=INK))
        self.play(Transform(blob, sharp), run_time=1.2)
        note = pill("1977 · paper on sharpening radio images", ACCENT, 26).to_edge(UP, buff=0.5)
        self.play(FadeIn(note, shift=DOWN * 0.2))
        self.finish()


class Chip(TimedScene):
    def construct(self):
        comp = RoundedRectangle(corner_radius=0.1, width=3.2, height=2.4, stroke_color=INK, stroke_width=4,
                                fill_color=PANEL, fill_opacity=1).move_to(LEFT * 3.4 + UP * 0.4)
        reels = VGroup(*[Circle(radius=0.42, color=MUTED, stroke_width=4).move_to(comp.get_center() + UP * 0.45 + RIGHT * x)
                         for x in (-0.7, 0.7)])
        track = Rectangle(width=2.6, height=0.25, stroke_color=MUTED, stroke_width=2).move_to(comp.get_center() + DOWN * 0.6)
        fill = Rectangle(width=0.01, height=0.25, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        fill.align_to(track, LEFT).align_to(track, DOWN)
        ct = label("1970s computer", 26, MUTED).next_to(comp, DOWN, buff=0.25)
        self.play(FadeIn(VGroup(comp, reels, track, ct)))
        self.cue("painfully slow")
        slow = label("painfully slow…", 30, RED_C, BOLD).next_to(comp, UP, buff=0.3)
        self.add(fill)
        self.play(FadeIn(slow), Rotate(reels[0], -TAU), Rotate(reels[1], -TAU),
                  fill.animate.stretch_to_fit_width(0.5).align_to(track, LEFT), run_time=2.5, rate_func=linear)

        self.cue("hardware")
        c = chip("FFT", 2.0).move_to(RIGHT * 3.4 + UP * 0.4)
        arr = Arrow(comp.get_right(), c.get_left(), color=ACCENT, buff=0.35)
        self.play(GrowArrow(arr), FadeIn(c, scale=0.6))
        self.cue("Australia")
        au = label("back in Australia", 26, MUTED).next_to(c, DOWN, buff=0.35)
        self.play(FadeIn(au))

        self.cue("1988")
        tag = card([("1988", 36, ACCENT, BOLD), ("Fourier transform chip", 26, INK, NORMAL),
                    ("Austek, developed with CSIRO", 24, MUTED, NORMAL)], w=4.6)
        tag.next_to(c, DOWN, buff=0.35)
        if tag.get_bottom()[1] < SAFE_BOTTOM:
            tag.shift(UP * (SAFE_BOTTOM - tag.get_bottom()[1]))
        self.play(FadeOut(au), FadeIn(tag, shift=UP * 0.2), Indicate(c.body, color=ACCENT))
        self.finish()


class Cables(TimedScene):
    def construct(self):
        yr = year_title("1990", 96)
        self.play(FadeIn(yr, shift=DOWN * 0.2))
        self.cue("CSIRO")
        org = label("CSIRO · Australia's national science agency", 30, MUTED).next_to(yr, DOWN, buff=0.12)
        self.play(FadeIn(org))

        self.cue("Laptops")
        lt = laptop(2.4).move_to(LEFT * 3.4 + DOWN * 0.7)
        wall = Rectangle(width=0.7, height=1.0, stroke_color=INK, stroke_width=3, fill_color=PANEL,
                         fill_opacity=1).move_to(RIGHT * 4.6 + DOWN * 0.7)
        nt = label("network", 24, MUTED).next_to(wall, DOWN, buff=0.15)
        cable = CubicBezier(lt.get_right() + DOWN * 0.3, lt.get_right() + RIGHT * 2 + DOWN * 1.2,
                            wall.get_left() + LEFT * 2 + DOWN * 1.0, wall.get_left(), color=BLUE_C, stroke_width=6)
        self.play(FadeIn(lt, shift=UP * 0.2), FadeIn(wall), FadeIn(nt))
        self.play(Create(cable))

        self.cue("without cables")
        cut = Cross(stroke_color=RED_C, stroke_width=8).scale(0.4).move_to(cable.point_from_proportion(0.5))
        self.play(FadeIn(cut, scale=1.5))
        self.play(FadeOut(cable), FadeOut(cut))
        arcs = wifi_arcs(lt.screen.get_top() + UP * 0.1, 3, ACCENT)
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.2))

        self.cue("speed of cables")
        goal = label("…as fast as a cable", 40, ACCENT, BOLD).move_to(RIGHT * 2.2 + UP * 0.9)
        self.play(FadeIn(goal, shift=UP * 0.2))
        self.finish()


class Team(TimedScene):
    def construct(self):
        head = title("THE TEAM", 64, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        names = ["Terry Percival", "John Deane", "Graham Daniels", "Diet Ostry", "John O'Sullivan"]
        people = VGroup()
        for i, n in enumerate(names):
            col = ACCENT if i == 4 else BLUE_C
            c = Circle(radius=0.55, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=5)
            ini = label("".join(w[0] for w in n.replace("O'", "O").split()), 30, col, BOLD).move_to(c)
            nm = label(n, 24, INK).next_to(c, DOWN, buff=0.15)
            people.add(VGroup(c, ini, nm))
        people.arrange(RIGHT, buff=0.35).move_to(UP * 0.7)
        if people.width > 12:
            people.scale_to_fit_width(12)
        self.cue("Terry")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in people[:4]], lag_ratio=0.25), run_time=1.6)
        self.cue("charge")
        lead = label("lead", 24, ACCENT, BOLD).next_to(people[4], UP, buff=0.1)
        self.play(FadeIn(people[4], scale=1.2), FadeIn(lead))

        self.cue("Companies")
        rivals = label("Companies worldwide were chasing the same goal", 28, MUTED).move_to(DOWN * 0.9)
        self.play(FadeIn(rivals))
        self.cue("1997")
        bar = Rectangle(width=0.6, height=0.5, stroke_width=0, fill_color=RED_C, fill_opacity=1)
        btxt = label("1997 standard: 2 million bits per second", 30, INK, BOLD)
        row = VGroup(bar, btxt).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.9)
        self.play(FadeOut(rivals), GrowFromEdge(bar, LEFT), FadeIn(btxt))
        self.finish()


class Echoes(TimedScene):
    def construct(self):
        room = Rectangle(width=10.0, height=3.0, stroke_color=INK, stroke_width=4).move_to(UP * 1.5)
        rl = label("an office", 24, MUTED).next_to(room, UP, buff=0.08).align_to(room, LEFT)
        tx = Dot(room.get_left() + RIGHT * 1.3 + DOWN * 0.2, radius=0.18, color=ACCENT)
        rx = Dot(room.get_right() + LEFT * 1.3 + DOWN * 0.2, radius=0.18, color=GREEN_C)
        self.play(Create(room), FadeIn(rl), FadeIn(tx), FadeIn(rx))

        self.cue("bounce")
        top, bot = room.get_top()[1], room.get_bottom()[1]
        a, b = tx.get_center(), rx.get_center()
        direct = Line(a, b, color=ACCENT, stroke_width=4)
        up_path = polyline([a, [0, top, 0], b], BLUE_C, 3)
        dn_path = polyline([a, [-1.2, bot, 0], b], PURPLE_C, 3)
        up2 = polyline([a, [-2.4, top, 0], [1.0, bot, 0], b], RED_C, 3)
        paths = [direct, up_path, dn_path, up2]
        self.play(LaggedStart(*[Create(p) for p in paths], lag_ratio=0.3), run_time=1.6)

        self.cue("several times")
        axis = Line(LEFT * 5 + DOWN * 1.6, RIGHT * 5 + DOWN * 1.6, color=MUTED, stroke_width=2)
        al = label("time at the receiver", 24, MUTED).next_to(axis, DOWN, buff=0.1).align_to(axis, RIGHT)
        cols = [ACCENT, BLUE_C, PURPLE_C, RED_C]
        hits = VGroup(*[Rectangle(width=0.5, height=0.7 - 0.12 * i, stroke_width=0, fill_color=c, fill_opacity=0.9)
                        .move_to(axis.get_left() + RIGHT * (1.0 + 0.45 * i) + UP * (0.35 - 0.06 * i))
                        for i, c in enumerate(cols)])
        self.play(Create(axis), FadeIn(al), LaggedStart(*[FadeIn(h, shift=RIGHT * 0.3) for h in hits], lag_ratio=0.3))

        self.cue("Send data fast")
        bits = VGroup(*[Rectangle(width=0.5, height=0.7, stroke_width=2, stroke_color=INK, fill_color=ACCENT,
                                  fill_opacity=0.9).move_to(axis.get_left() + RIGHT * (1.0 + 0.6 * i) + UP * 0.35)
                        for i in range(14)])
        self.play(FadeOut(hits), LaggedStart(*[FadeIn(x) for x in bits], lag_ratio=0.05), run_time=0.9)
        self.cue("smear")
        echoes = VGroup()
        for k, c in enumerate(cols[1:], 1):
            echoes.add(bits.copy().set_fill(c, 0.45).set_stroke(width=0).shift(RIGHT * 0.33 * k + UP * 0.02 * k))
        self.play(LaggedStart(*[FadeIn(e, shift=RIGHT * 0.3) for e in echoes], lag_ratio=0.2), run_time=1.2)
        self.cue("mush")
        mush = title("MUSH", 90, RED_C).next_to(axis, UP, buff=0.05).shift(RIGHT * 2.8 + UP * 0.1)
        bg = BackgroundRectangle(mush, color=BG, fill_opacity=0.85, buff=0.1)
        self.play(FadeIn(bg), FadeIn(mush, scale=1.5), run_time=0.4)
        self.finish()


class DeadSpots(TimedScene):
    def construct(self):
        head = label("signal strength across frequencies", 28, MUTED).to_edge(UP, buff=0.5)
        heights = [1.6] * 20
        bars = VGroup(*[Rectangle(width=0.36, height=h, stroke_width=0, fill_color=BLUE_C, fill_opacity=1)
                        for h in heights]).arrange(RIGHT, buff=0.12, aligned_edge=DOWN).move_to(UP * 1.2)
        self.play(FadeIn(head), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03))
        self.cue("cancel")
        dead = [4, 5, 12, 17]
        self.play(*[bars[i].animate.stretch_to_fit_height(0.08, about_edge=DOWN).set_fill(RED_C) for i in dead],
                  run_time=1.0)
        self.cue("dead spots")
        tags = VGroup(*[label("×", 34, RED_C, BOLD).next_to(bars[i], DOWN, buff=0.15) for i in dead])
        self.play(FadeIn(tags))

        self.cue("walks")
        person = VGroup(Circle(radius=0.16, color=INK, fill_color=INK, fill_opacity=1),
                        Line(ORIGIN, DOWN * 0.5, color=INK, stroke_width=6).shift(DOWN * 0.16))
        person.move_to(LEFT * 5 + DOWN * 1.3)
        self.play(FadeIn(person))
        new_dead = [2, 9, 10, 15]
        anims = [bars[i].animate.stretch_to_fit_height(1.6, about_edge=DOWN).set_fill(BLUE_C) for i in dead]
        anims += [bars[i].animate.stretch_to_fit_height(0.08, about_edge=DOWN).set_fill(RED_C) for i in new_dead]
        new_tags = VGroup(*[label("×", 34, RED_C, BOLD).next_to(bars[i], DOWN, buff=0.15)
                            .align_to(tags[0], DOWN) for i in new_dead])
        self.play(person.animate.shift(RIGHT * 10), *anims, Transform(tags, new_tags), run_time=2.2)

        self.cue("cathedral")
        self.play(FadeOut(VGroup(bars, tags, head, person)))
        arch = VMobject(stroke_color=INK, stroke_width=6)
        arch.set_points_as_corners([[-2.0, -1.6, 0], [-2.0, 0.8, 0], [0, 2.8, 0], [2.0, 0.8, 0], [2.0, -1.6, 0]])
        num = mono("555 0123", 44, ACCENT).move_to(DOWN * 0.2)
        ghosts = VGroup(*[num.copy().set_opacity(0.35 - 0.08 * k).shift(RIGHT * 0.18 * k + UP * 0.12 * k)
                          for k in range(1, 4)])
        self.play(Create(arch), FadeIn(num))
        self.play(LaggedStart(*[FadeIn(g) for g in ghosts], lag_ratio=0.3), run_time=1.2)
        self.finish()


class Split(TimedScene):
    def construct(self):
        head = title("THE FIX", 64, GREEN_C).to_edge(UP, buff=0.35)
        self.play(FadeIn(head))
        self.cue("one fast stream")
        fast = VGroup(*[Rectangle(width=0.18, height=0.5, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
                        for _ in range(28)]).arrange(RIGHT, buff=0.08).move_to(UP * 1.2)
        ft = label("one fast stream", 26, MUTED).next_to(fast, DOWN, buff=0.15)
        self.play(LaggedStart(*[FadeIn(x) for x in fast], lag_ratio=0.02), FadeIn(ft), run_time=0.8)
        self.cue("Split")
        cols = [ACCENT, BLUE_C, GREEN_C, PURPLE_C, RED_C, ACCENT, BLUE_C, GREEN_C]
        lanes = VGroup()
        for i, c in enumerate(cols):
            y = 1.9 - i * 0.52
            line = Line(LEFT * 4.6 + UP * y, RIGHT * 5.4 + UP * y, color=MUTED, stroke_width=1.5, stroke_opacity=0.5)
            blocks = VGroup(*[Rectangle(width=1.6, height=0.32, stroke_width=0, fill_color=c, fill_opacity=0.95)
                              .move_to(LEFT * 3.4 + RIGHT * 2.0 * k + UP * y) for k in range(4)])
            tag = label(f"f{i + 1}", 22, c, BOLD).next_to(line, LEFT, buff=0.2)
            lanes.add(VGroup(line, blocks, tag))
        self.play(FadeOut(head), FadeOut(ft), ReplacementTransform(fast, VGroup(*[l[1] for l in lanes])),
                  FadeIn(VGroup(*[VGroup(l[0], l[2]) for l in lanes])), run_time=1.4)
        self.cue("all at once")
        self.play(*[l[1].animate.shift(RIGHT * 0.8) for l in lanes], run_time=1.2, rate_func=linear)
        self.cue("echoes to fade")
        echoes = VGroup(*[b.copy().set_fill(opacity=0.3).stretch(0.25, 0, about_edge=RIGHT).shift(RIGHT * 0.4)
                          for l in lanes for b in l[1]])
        self.play(FadeIn(echoes, shift=RIGHT * 0.1))
        ok = label("echoes fade inside each slow piece", 30, GREEN_C, BOLD).move_to(DOWN * 2.3)
        self.play(FadeIn(ok, shift=UP * 0.2))
        self.finish()


class Highway(TimedScene):
    def construct(self):
        def car(c):
            return RoundedRectangle(corner_radius=0.08, width=0.55, height=0.3, stroke_width=0, fill_color=c,
                                    fill_opacity=1)
        road = Rectangle(width=11, height=0.8, stroke_color=MUTED, stroke_width=3, fill_color=PANEL,
                         fill_opacity=1).move_to(UP * 1.4)
        self.play(FadeIn(road))
        self.cue("One lane")
        cars = VGroup(*[car(ACCENT).move_to(road.get_left() + RIGHT * (0.5 + 0.7 * i)) for i in range(6)])
        self.play(FadeIn(cars))
        self.play(cars.animate.shift(RIGHT * 5.5), run_time=0.8, rate_func=linear)
        self.cue("pothole")
        hole = Ellipse(width=0.6, height=0.3, color=RED_C, fill_color="#000000", fill_opacity=1).move_to(
            road.get_center() + RIGHT * 4.2)
        self.play(FadeIn(hole))
        self.play(*[c.animate.move_to(hole.get_center() + LEFT * 0.25 * i + UP * 0.06 * ((-1) ** i)).rotate(0.4 * i)
                    for i, c in enumerate(cars)], run_time=0.7)
        self.play(cars.animate.set_fill(RED_C), Flash(hole, color=RED_C))

        self.cue("dozens of lanes")
        multi = VGroup()
        for i in range(8):
            r = Rectangle(width=11, height=0.36, stroke_color=MUTED, stroke_width=1.5, fill_color=PANEL,
                          fill_opacity=1).move_to(DOWN * (0.3 + 0.38 * i) + UP * 0.6)
            multi.add(r)
        slow = VGroup(*[car(BLUE_C).scale(0.8).move_to(lane.get_left() + RIGHT * (0.6 + 1.2 * k))
                        for lane in multi for k in range(3)])
        self.play(FadeOut(VGroup(road, cars, hole)), FadeIn(multi), FadeIn(slow))
        self.play(slow.animate.shift(RIGHT * 2.0), run_time=1.6, rate_func=linear)
        self.cue("only troubles")
        bad = multi[3]
        self.play(bad.animate.set_stroke(RED_C, 3), *[c.animate.set_fill(RED_C) for c in slow[9:12]])
        self.play(VGroup(*slow[:9], *slow[12:]).animate.shift(RIGHT * 2.0), run_time=1.4, rate_func=linear)

        self.cue("orthogonal")
        self.play(FadeOut(VGroup(multi, slow)))
        big = title("OFDM", 140, ACCENT).shift(UP * 0.6)
        full = label("orthogonal frequency division multiplexing", 30, INK).next_to(big, DOWN, buff=0.3)
        self.play(FadeIn(big, scale=1.3), FadeIn(full))
        self.finish()


class SameMath(TimedScene):
    def construct(self):
        c = chip("FFT", 1.8).move_to(UP * 0.6)
        self.play(FadeIn(c, scale=0.6))
        self.cue("splits")
        data = VGroup(*[Square(0.28, stroke_width=0, fill_color=ACCENT, fill_opacity=1) for _ in range(8)])
        data.arrange(RIGHT, buff=0.06).move_to(LEFT * 4.3 + UP * 0.6)
        lines = VGroup(*[wave(2 + i, 0.08, 3.0, [BLUE_C, GREEN_C, PURPLE_C, ACCENT][i % 4], 3)
                         .move_to(RIGHT * 4.2 + UP * (1.6 - 0.32 * i)) for i in range(7)])
        self.play(FadeIn(data))
        self.play(data.animate.move_to(c).scale(0.2).set_opacity(0), run_time=0.8)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.1), run_time=1.0)
        self.cue("cheap chip")
        cheap = label("one cheap chip", 28, ACCENT).next_to(c, DOWN, buff=0.35)
        self.play(FadeIn(cheap))

        self.cue("astronomers")
        d = dish(0.8).move_to(LEFT * 4.2 + DOWN * 1.5)
        same = label("same math as the astronomers", 28, INK).next_to(d, RIGHT, buff=0.4)
        self.play(FadeOut(cheap), FadeIn(d), FadeIn(same))
        self.play(Indicate(c.body, color=ACCENT))

        self.cue("error-correcting")
        shield = pill("+ error-correcting codes", GREEN_C, 28).next_to(c, UP, buff=0.4)
        self.play(FadeIn(shield, shift=DOWN * 0.2))
        self.cue("cable")
        self.play(FadeOut(VGroup(d, same, lines, c, shield)))
        lt1 = laptop(1.8).move_to(LEFT * 3.0 + DOWN * 0.3)
        arcs = wifi_arcs(lt1.screen.get_top() + UP * 0.1, 3, ACCENT, 0.3, 0.26, 6)
        eq = title("=", 110, INK).move_to(DOWN * 0.2)
        lt2 = laptop(1.8).move_to(RIGHT * 3.0 + DOWN * 0.3)
        cab = Line(lt2.get_right() + DOWN * 0.3, lt2.get_right() + RIGHT * 1.6 + DOWN * 0.3, color=BLUE_C,
                   stroke_width=6)
        self.play(FadeIn(VGroup(lt1, arcs, eq, lt2, cab)))
        self.finish()


class Rescue(TimedScene):
    def construct(self):
        head = label("8 frequencies", 28, MUTED).to_edge(UP, buff=0.5)
        cols = VGroup()
        for i in range(8):
            cells = VGroup(*[Square(0.5, stroke_color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1)
                             for _ in range(4)]).arrange(DOWN, buff=0.08)
            cols.add(cells)
        cols.arrange(RIGHT, buff=0.3).move_to(UP * 0.4)
        self.play(FadeIn(head), FadeIn(cols))
        self.cue("shuffled")
        msg = VGroup(*[Square(0.5, stroke_width=0, fill_color=ACCENT, fill_opacity=1) for _ in range(8)])
        msg.arrange(RIGHT, buff=0.04).move_to(DOWN * 2.0)
        ml = label("one message", 24, MUTED).next_to(msg, LEFT, buff=0.3)
        self.play(FadeIn(msg), FadeIn(ml))
        self.play(*[m.animate.move_to(cols[i][i % 4]) for i, m in enumerate(msg)], FadeOut(ml), run_time=1.4)
        self.cue("wipes out")
        hit = cols[5]
        self.play(hit.animate.set_fill(RED_C, 0.9), msg[5].animate.set_fill(RED_C).set_opacity(0.2),
                  Flash(hit, color=RED_C, flash_radius=1.2))
        lost = label("dead spot", 24, RED_C, BOLD).next_to(hit, DOWN, buff=0.2)
        self.play(FadeIn(lost))
        self.cue("rebuild")
        fixed = Square(0.5, stroke_width=0, fill_color=GREEN_C, fill_opacity=1).move_to(msg[5])
        self.play(FadeIn(fixed, scale=1.6), Flash(fixed, color=GREEN_C))
        ok = label("the extra code bits rebuild it", 30, GREEN_C, BOLD).move_to(DOWN * 2.1)
        self.play(FadeIn(ok, shift=UP * 0.2))
        self.finish()


class Patent(TimedScene):
    def construct(self):
        doc = RoundedRectangle(corner_radius=0.1, width=3.2, height=4.0, stroke_color=INK, stroke_width=4,
                               fill_color=PANEL, fill_opacity=1).move_to(LEFT * 3.6 + UP * 0.5)
        dt = title("PATENT", 54, ACCENT).move_to(doc.get_top() + DOWN * 0.6)
        lines = VGroup(*[Line(LEFT * 1.1, RIGHT * 1.1, color=MUTED, stroke_width=3) for _ in range(5)])
        lines.arrange(DOWN, buff=0.3).next_to(dt, DOWN, buff=0.35)
        yr = label("filed 1992 · Australia", 26, INK).next_to(doc, DOWN, buff=0.2)
        self.play(FadeIn(doc), FadeIn(dt), LaggedStart(*[Create(l) for l in lines], lag_ratio=0.1), FadeIn(yr))
        self.cue("1992")
        self.play(Indicate(yr, color=ACCENT))
        self.cue("standards")
        badges = VGroup(*[pill(s, c, 36) for s, c in [("802.11a", BLUE_C), ("802.11g", GREEN_C),
                                                      ("802.11n", PURPLE_C)]])
        badges.arrange(DOWN, buff=0.35).move_to(RIGHT * 3.4 + UP * 0.6)
        self.play(LaggedStart(*[FadeIn(b, shift=LEFT * 0.4) for b in badges], lag_ratio=0.3), run_time=1.2)
        self.cue("many-frequency")
        tag = label("many frequencies at once", 28, ACCENT).next_to(badges, DOWN, buff=0.4)
        arr = Arrow(doc.get_right(), badges.get_left(), color=ACCENT, buff=0.3)
        self.play(GrowArrow(arr), FadeIn(tag))
        self.finish()


class Radiata(TimedScene):
    def construct(self):
        us = card([("US PATENT 5,487,069", 34, ACCENT, BOLD), ("granted 23 January 1996", 26, INK, NORMAL)], w=6)
        us.to_edge(UP, buff=0.4)
        self.play(FadeIn(us, shift=DOWN * 0.2))
        self.cue("Radiata")
        parents = VGroup(pill("CSIRO", BLUE_C, 28), pill("Macquarie University", GREEN_C, 28)).arrange(RIGHT, buff=0.6)
        parents.move_to(UP * 0.6)
        rad = title("RADIATA", 70, INK).move_to(DOWN * 0.9)
        links = VGroup(*[Line(p.get_bottom(), rad.get_top(), color=MUTED, stroke_width=3, buff=0.1) for p in parents])
        self.play(FadeIn(parents), Create(links), FadeIn(rad, shift=UP * 0.2))
        self.cue("2000")
        c = chip("2000", 1.3).next_to(rad, RIGHT, buff=0.8)
        self.play(FadeIn(c, scale=0.5))
        self.cue("Cisco")
        bought = label("bought by Cisco", 30, ACCENT, BOLD).next_to(rad, DOWN, buff=0.35)
        self.play(FadeIn(bought, shift=UP * 0.2))
        self.finish()


class Court(TimedScene):
    def construct(self):
        roof = Polygon(LEFT * 2.4 + UP * 1.6, RIGHT * 2.4 + UP * 1.6, UP * 2.7, stroke_color=INK, stroke_width=4,
                       fill_color=PANEL, fill_opacity=1)
        cols = VGroup(*[Rectangle(width=0.35, height=2.2, stroke_color=INK, stroke_width=3, fill_color=PANEL,
                                  fill_opacity=1) for _ in range(5)]).arrange(RIGHT, buff=0.55).next_to(roof, DOWN, buff=0.08)
        step = Rectangle(width=5.0, height=0.3, stroke_color=INK, stroke_width=3).next_to(cols, DOWN, buff=0.05)
        court = VGroup(roof, cols, step).move_to(LEFT * 3.4 + UP * 0.4)
        self.cue("court")
        self.play(FadeIn(court, shift=UP * 0.2))
        self.cue("without paying")
        devs = VGroup(laptop(1.2), phone(1.0), router().scale(0.6)).arrange(RIGHT, buff=0.4).move_to(RIGHT * 3.3 + UP * 1.4)
        unpaid = label("no licence paid", 26, RED_C, BOLD).next_to(devs, DOWN, buff=0.3)
        self.play(FadeIn(devs), FadeIn(unpaid))

        self.cue("2012")
        amount = ValueTracker(0)
        money = always_redraw(lambda: title(f"${int(amount.get_value())} MILLION+", 64, GREEN_C)
                              .move_to(RIGHT * 3.0 + DOWN * 1.2))
        by = label("by 2012", 26, MUTED).move_to(RIGHT * 3.0 + DOWN * 2.1)
        self.add(money)
        self.play(FadeIn(by), amount.animate.set_value(430), run_time=2.2, rate_func=smooth)
        self.finish()


class Fight(TimedScene):
    def construct(self):
        head = title("THE LONG FIGHT", 60, INK).to_edge(UP, buff=0.4)
        line = Line(LEFT * 5.6, RIGHT * 5.6, color=MUTED, stroke_width=4).shift(DOWN * 0.2)
        self.play(FadeIn(head), Create(line))
        events = [("2005", "sues Buffalo\nin Texas", -4.5, "2005"),
                  ("2007", "judge rules\nfor CSIRO", -1.5, "2007"),
                  ("2009", "14 companies\nsettle", 1.5, "2009"),
                  ("2012", "AT&T, Verizon,\nT-Mobile + more", 4.5, "2012")]
        for i, (yr, txt, x, cue) in enumerate(events):
            self.cue(cue)
            dot = Dot(RIGHT * x + DOWN * 0.2, radius=0.14, color=ACCENT)
            y = title(yr, 54, ACCENT).next_to(dot, UP, buff=0.25)
            t = label(txt, 24, INK).next_to(dot, DOWN, buff=0.3)
            self.play(FadeIn(dot, scale=1.5), FadeIn(y, shift=DOWN * 0.2), FadeIn(t), run_time=0.7)
            if i == 1:
                self.cue("Appeals")
                ap = label("appeals…", 26, MUTED).move_to(DOWN * 2.2)
                self.play(FadeIn(ap))
        self.finish()


class Twist(TimedScene):
    def construct(self):
        self.cue("twist")
        claim = label("Australia invented Wi-Fi?", 52, INK, BOLD).shift(UP * 1.6)
        self.play(Write(claim), run_time=1.0)
        self.cue("not")
        s = stamp("NOT ALONE", RED_C, 104).next_to(claim, DOWN, buff=0.4)
        self.play(FadeIn(s, scale=2), run_time=0.35)

        self.cue("many inventions")
        self.play(FadeOut(s), claim.animate.scale(0.6).to_edge(UP, buff=0.4).set_opacity(0.5))
        tiles = VGroup()
        cols = [BLUE_C, GREEN_C, PURPLE_C, BLUE_C, ACCENT, GREEN_C, PURPLE_C, BLUE_C, GREEN_C]
        for i, c in enumerate(cols):
            tiles.add(RoundedRectangle(corner_radius=0.1, width=1.5, height=1.0, stroke_color=INK, stroke_width=2,
                                       fill_color=c, fill_opacity=0.25 if c != ACCENT else 0.95))
        tiles.arrange_in_grid(3, 3, buff=0.15).move_to(LEFT * 2.6 + DOWN * 0.3)
        self.play(LaggedStart(*[FadeIn(t, scale=0.5) for t in tiles], lag_ratio=0.08), run_time=1.2)
        wifi = label("Wi-Fi", 30, INK, BOLD).next_to(tiles, DOWN, buff=0.2)
        self.play(FadeIn(wifi))

        self.cue("piece")
        piece = tiles[4]
        arrow = Arrow(piece.get_right(), RIGHT * 1.6 + DOWN * 0.3, color=ACCENT, buff=0.15)
        what = VGroup(label("CSIRO's piece:", 30, ACCENT, BOLD), label("fast, indoors", 30, INK))
        what.arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(arrow, RIGHT, buff=0.2)
        self.play(Indicate(piece, color=ACCENT), GrowArrow(arrow), FadeIn(what))
        self.finish()


class Myth(TimedScene):
    def construct(self):
        a = card([("802.11b", 40, BLUE_C, BOLD), ("the first Wi-Fi hit", 26, INK, NORMAL),
                  ("no CSIRO patent", 26, MUTED, NORMAL)], w=5.0, color=BLUE_C)
        b = card([("Wi-LAN · Canada", 40, PURPLE_C, BOLD), ("its own earlier patent", 26, INK, NORMAL),
                  ("multi-frequency wireless", 26, MUTED, NORMAL)], w=5.0, color=PURPLE_C)
        VGroup(a, b).arrange(RIGHT, buff=0.7).move_to(UP * 0.4)
        self.cue("popular")
        self.play(FadeIn(a, shift=UP * 0.3))
        self.cue("Canadian")
        self.play(FadeIn(b, shift=UP * 0.3))
        self.finish()


class Today(TimedScene):
    def construct(self):
        r = router().move_to(LEFT * 4.6 + DOWN * 0.4)
        p = phone(1.8).move_to(RIGHT * 4.8 + DOWN * 0.2)
        self.play(FadeIn(r), FadeIn(p))
        self.cue("spreads")
        start, end = r.get_right() + RIGHT * 0.2, p.get_left() + LEFT * 0.2
        n = 18
        paths = VGroup(*[Line(start, np.array([0, 2.2 - 4.0 * i / (n - 1), 0]), stroke_width=2,
                              color=[BLUE_C, GREEN_C, PURPLE_C, ACCENT][i % 4]) for i in range(n)])
        self.play(LaggedStart(*[Create(l) for l in paths], lag_ratio=0.04), run_time=1.2)
        self.cue("hundreds")
        hl = label("hundreds of frequencies", 30, INK, BOLD).to_edge(UP, buff=0.4)
        self.play(FadeIn(hl))
        self.cue("Fourier")
        c = chip("FFT", 1.1).move_to(RIGHT * 2.6 + DOWN * 0.2)
        back = VGroup(*[Line(np.array([0, 2.2 - 4.0 * i / (n - 1), 0]), c.get_left(), stroke_width=2,
                             color=[BLUE_C, GREEN_C, PURPLE_C, ACCENT][i % 4]) for i in range(n)])
        self.play(FadeIn(c), LaggedStart(*[Create(l) for l in back], lag_ratio=0.04), run_time=1.2)
        self.cue("together")
        link = Arrow(c.get_right(), p.get_left(), color=ACCENT, buff=0.1)
        self.play(GrowArrow(link), p.animate.set_fill("#2A3B5C"), Flash(p, color=ACCENT, flash_radius=1.4))
        self.finish()


class Everywhere(TimedScene):
    def construct(self):
        tv = RoundedRectangle(corner_radius=0.08, width=1.8, height=1.1, stroke_color=INK, stroke_width=4,
                              fill_color=PANEL, fill_opacity=1)
        fridge = RoundedRectangle(corner_radius=0.08, width=0.9, height=1.6, stroke_color=INK, stroke_width=4,
                                  fill_color=PANEL, fill_opacity=1)
        items = VGroup(phone(1.3), laptop(1.6), tv, fridge).arrange(RIGHT, buff=0.7, aligned_edge=DOWN)
        names = VGroup(*[label(t, 24, MUTED).next_to(m, DOWN, buff=0.15)
                         for t, m in zip(["phones", "laptops", "TVs", "fridges"], items)])
        grp = VGroup(items, names).move_to(UP * 1.0)
        self.cue("Phones")
        self.play(LaggedStart(*[FadeIn(VGroup(m, t), shift=UP * 0.2) for m, t in zip(items, names)], lag_ratio=0.25),
                  run_time=1.6)
        self.cue("five billion")
        big = title("5,000,000,000+ DEVICES", 64, ACCENT).move_to(DOWN * 1.3)
        self.play(FadeIn(big, scale=1.3))
        self.cue("4G")
        self.play(FadeOut(grp), big.animate.scale(0.6).to_edge(UP, buff=0.4))
        tower = VGroup(Line(DOWN * 1.2 + LEFT * 0.5, UP * 0.8, color=INK, stroke_width=5),
                       Line(DOWN * 1.2 + RIGHT * 0.5, UP * 0.8, color=INK, stroke_width=5),
                       Line(LEFT * 0.3 + DOWN * 0.4, RIGHT * 0.3 + DOWN * 0.4, color=INK, stroke_width=4))
        tower.move_to(LEFT * 1.6 + DOWN * 0.3)
        tarcs = wifi_arcs(tower.get_top() + UP * 0.1, 3, BLUE_C, 0.3, 0.28, 5)
        gl = label("same trick in 4G and 5G", 32, BLUE_C, BOLD).next_to(tower, RIGHT, buff=0.6)
        self.play(FadeIn(tower), Create(tarcs), FadeIn(gl))

        self.cue("2009")
        self.play(FadeOut(VGroup(tower, tarcs, gl, big)))

        def medal(yr, txt, col):
            disc = Circle(radius=0.9, color=col, fill_color=col, fill_opacity=0.9, stroke_width=0)
            y = title(yr, 56, BG).move_to(disc)
            t = label(txt, 26, INK).next_to(disc, DOWN, buff=0.25)
            return VGroup(disc, y, t)
        m1 = medal("2009", "Prime Minister's Prize\nfor Science", ACCENT).move_to(LEFT * 3.0 + UP * 0.6)
        self.play(FadeIn(m1, scale=0.6))
        self.cue("European Inventor Award")
        m2 = medal("2012", "European Inventor\nAward", BLUE_C).move_to(RIGHT * 3.0 + UP * 0.6)
        self.play(FadeIn(m2, scale=0.6))
        self.finish()


class Ending(TimedScene):
    def construct(self):
        bh = black_hole(0.5).move_to(RIGHT * 3.6 + UP * 0.6).set_opacity(0.35)
        q = title("?", 120, MUTED).move_to(bh)
        self.play(FadeIn(bh))
        self.cue("Still not found")
        self.play(FadeIn(q, scale=1.4))
        self.cue("empty")
        flat = Line(LEFT * 5.5 + UP * 0.6, LEFT * 0.5 + UP * 0.6, color=MUTED, stroke_width=4)
        self.play(Create(flat))
        self.cue("tools")
        c = chip("FFT", 1.4).move_to(LEFT * 3.0 + DOWN * 1.2)
        self.play(FadeIn(c, shift=UP * 0.3))
        self.cue("videos")
        arcs = wifi_arcs(c.get_top() + UP * 0.1, 4, ACCENT, 0.4, 0.35, 7)
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.2))
        self.cue("world")
        globe = VGroup(Circle(radius=1.1, color=BLUE_C, fill_color="#1B3A63", fill_opacity=1, stroke_width=3),
                       Ellipse(width=2.2, height=0.8, color=BLUE_C, stroke_width=2),
                       Ellipse(width=0.9, height=2.2, color=BLUE_C, stroke_width=2)).move_to(RIGHT * 2.6 + DOWN * 1.2)
        dots = VGroup(*[Dot(globe.get_center() + 0.75 * np.array([np.cos(a), np.sin(a), 0]), radius=0.08,
                            color=ACCENT) for a in np.linspace(0, TAU, 7, endpoint=False)])
        self.play(FadeOut(q), bh.animate.set_opacity(0.15), FadeIn(globe), LaggedStart(*[FadeIn(d, scale=2) for d in dots],
                                                                                         lag_ratio=0.1))
        self.finish()


class NextTime(TimedScene):
    def construct(self):
        nxt = label("NEXT TIME", 32, MUTED, BOLD).shift(UP * 2.0)
        topic = title("WHY QWERTY?", 110, ACCENT).next_to(nxt, DOWN, buff=0.3)
        self.play(FadeIn(nxt), FadeIn(topic, shift=UP * 0.3))
        self.cue("Q")
        keys = VGroup()
        for ch in "QWERTY":
            k = RoundedRectangle(corner_radius=0.1, width=0.9, height=0.9, stroke_color=INK, stroke_width=3,
                                 fill_color=PANEL, fill_opacity=1)
            keys.add(VGroup(k, title(ch, 54, INK).move_to(k)))
        keys.arrange(RIGHT, buff=0.15).next_to(topic, DOWN, buff=0.6)
        self.play(LaggedStart(*[FadeIn(k, shift=DOWN * 0.2) for k in keys], lag_ratio=0.15), run_time=1.4)
        self.finish(tail=1.5)


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: one focal image + max 4 big words."""
    def construct(self):
        self.camera.background_color = BG
        center = RIGHT * 3.5 + DOWN * 0.1
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ACCENT, fill_opacity=0.05)
                        for r in np.linspace(1.6, 5.5, 10)]).move_to(center)
        self.add(glow)
        ring = Annulus(inner_radius=1.55, outer_radius=2.05, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        disk = Ellipse(width=6.4, height=1.3, stroke_color=ACCENT, stroke_width=14).rotate(-0.25)
        core = Circle(radius=1.55, stroke_width=0, fill_color="#000000", fill_opacity=1)
        hole = VGroup(ring, disk, core).move_to(center)
        arcs = VGroup(*[Arc(radius=0.45 + i * 0.4, start_angle=PI / 2 - 0.75, angle=1.5,
                            arc_center=center + DOWN * 0.55, color=INK, stroke_width=16) for i in range(3)])
        dot = Dot(center + DOWN * 0.55, radius=0.16, color=INK)
        self.add(hole, arcs, dot)

        year = Text("1978", font=TITLE_FONT, font_size=64, color=BG)
        p = RoundedRectangle(corner_radius=0.15, width=year.width + 0.6, height=year.height + 0.35,
                             stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(p, year.move_to(p))
        words = VGroup(Text("THEY FOUND", font=TITLE_FONT, font_size=150, color=INK),
                       Text("NOTHING", font=TITLE_FONT, font_size=190, color=ACCENT)).arrange(DOWN, buff=0.05,
                                                                                         aligned_edge=LEFT)
        left = VGroup(tag, words).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.55)
        if left.width > 6.2:
            left.scale_to_fit_width(6.2).to_edge(LEFT, buff=0.55)
        self.add(left)
