from pipeline.style import *  # noqa: F401,F403


class Hook(TimedScene):
    def construct(self):
        date = title("OCTOBER 29, 1969", 80).to_edge(UP, buff=0.5)
        clock = label("10:30 PM", 30, MUTED).next_to(date, DOWN, buff=0.15)
        self.play(AddTextLetterByLetter(date), run_time=1.4)
        self.play(FadeIn(clock, shift=DOWN * 0.2), run_time=0.5)

        ucla = terminal("UCLA").scale(1.3).move_to(LEFT * 4.2 + DOWN * 0.7)
        sri = terminal("SRI").scale(1.3).move_to(RIGHT * 4.2 + DOWN * 0.7)
        self.cue("A student")
        self.play(FadeIn(ucla, shift=UP * 0.3))
        self.cue("three hundred")
        wire = DashedLine(ucla.screen.get_right(), sri.screen.get_left(), color=MUTED, buff=0.2)
        dist = label("350 miles", 28, MUTED).next_to(wire, UP, buff=0.15)
        self.play(FadeIn(sri, shift=UP * 0.3), Create(wire), FadeIn(dist))

        typed = VGroup()
        for word_cue, ch in (("L.", "L"), ("O.", "O")):
            self.cue(word_cue)
            letter = mono(ch, 84).move_to(ucla.screen.get_center() + RIGHT * 0.6 * len(typed) + LEFT * 0.3)
            typed.add(letter)
            self.play(FadeIn(letter, scale=1.6), run_time=0.3)
            traveller = letter.copy()
            self.play(traveller.animate.move_to(sri.screen.get_center() + RIGHT * 0.6 * (len(typed) - 1)
                                                + LEFT * 0.3), run_time=0.7)

        self.cue("crashes")
        self.play(sri.screen.animate.set_fill(RED_C, opacity=0.85), Flash(sri.screen, color=RED_C,
                  flash_radius=1.8, num_lines=14), run_time=0.6)
        crash = title("CRASH", 120, RED_C).move_to(DOWN * 0.3)
        self.play(FadeIn(crash, scale=2.5), run_time=0.35)
        self.play(Wiggle(crash, scale_value=1.15), run_time=0.8)
        self.finish()


class Reveal(TimedScene):
    def construct(self):
        lo = mono("LO", 200).shift(UP * 0.8)
        self.play(FadeIn(lo, scale=0.6), run_time=0.8)
        self.cue("first message")
        tag = label("the first message ever sent on the network", 36, INK).next_to(lo, DOWN, buff=0.4)
        self.play(Write(tag), run_time=1.2)
        self.cue("internet")
        net = title("THAT BECAME THE INTERNET", 60, ACCENT).next_to(tag, DOWN, buff=0.35)
        self.play(FadeIn(net, shift=UP * 0.2))

        self.cue("go back")
        year = ValueTracker(1969)
        counter = always_redraw(lambda: title(str(int(round(year.get_value()))), 150, INK))
        self.play(FadeOut(VGroup(lo, tag, net)), run_time=0.4)
        self.play(FadeIn(counter), run_time=0.4)
        self.play(year.animate.set_value(1957), run_time=2.2, rate_func=smooth)
        self.cue("beeping")
        ball = Circle(radius=0.35, color=INK, fill_color=GREY_B, fill_opacity=1).next_to(counter, DOWN, buff=0.5)
        self.play(FadeIn(ball, scale=0.3))
        self.play(Broadcast(Circle(radius=1.0, color=ACCENT), focal_point=ball.get_center(), n_mobs=3), run_time=1.5)
        self.finish()


def sputnik_mob():
    body = Circle(radius=0.16, color=INK, fill_color=GREY_B, fill_opacity=1, stroke_width=2)
    antennas = VGroup(*[Line(ORIGIN, 0.55 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=2)
                        .shift(body.get_center()) for a in (2.6, 2.9, 3.3, 3.6)])
    return VGroup(antennas, body)


class Sputnik(TimedScene):
    def construct(self):
        earth = Circle(radius=1.6, color=BLUE_C, fill_color="#1B3A63", fill_opacity=1, stroke_width=3)
        earth.shift(DOWN * 0.3)
        usa = label("USA", 26, INK, BOLD).move_to(earth.get_center() + LEFT * 0.6 + UP * 0.5)
        ussr = label("USSR", 26, INK, BOLD).move_to(earth.get_center() + RIGHT * 0.6 + UP * 0.7)
        self.play(GrowFromCenter(earth), FadeIn(usa), FadeIn(ussr), run_time=1)

        self.cue("Sputnik")
        orbit = Ellipse(width=6.4, height=3.6, color=MUTED, stroke_width=2).move_to(earth)
        orbit.set_stroke(opacity=0.5)
        sat = sputnik_mob().move_to(orbit.point_from_proportion(0))
        name = VGroup(title("SPUTNIK 1", 54, ACCENT), label("4 October 1957", 26, MUTED)).arrange(DOWN, buff=0.1)
        name.to_edge(UP, buff=0.3).to_edge(LEFT, buff=0.6)
        self.play(Create(orbit), FadeIn(sat, scale=0.4), FadeIn(name, shift=RIGHT * 0.3))

        self.cue("circles")
        period = label("one orbit ≈ 96 minutes", 28, INK).to_edge(UP, buff=0.4).to_edge(RIGHT, buff=0.6)
        self.play(MoveAlongPath(sat, orbit), FadeIn(period), run_time=3, rate_func=linear)
        self.cue("beeping")
        self.play(Broadcast(Circle(radius=0.9, color=ACCENT), focal_point=sat.get_center(), n_mobs=3),
                  MoveAlongPath(sat, orbit), run_time=3, rate_func=linear)

        self.cue("nuclear warhead")
        launch = earth.get_center() + RIGHT * 0.6 + UP * 1.1
        targets = [earth.get_center() + np.array([x, y, 0]) for x, y in
                   [(-0.9, 0.9), (-1.2, -0.2), (-0.3, -1.1), (0.9, -0.9)]]
        arcs = VGroup(*[ArcBetweenPoints(launch, t, angle=-PI / 2.2, color=RED_C, stroke_width=4) for t in targets])
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3), run_time=1.8)
        hits = VGroup(*[Dot(t, color=RED_C, radius=0.09) for t in targets])
        self.play(LaggedStart(*[Flash(h, color=RED_C, flash_radius=0.35) for h in hits], lag_ratio=0.2),
                  FadeIn(hits))
        self.cue("anywhere")
        warn = label("almost anywhere on Earth", 34, RED_C, BOLD).next_to(earth, DOWN, buff=0.35)
        self.play(FadeIn(warn, shift=UP * 0.2))
        self.finish()


class Arpa(TimedScene):
    def construct(self):
        self.cue("panics")
        alarm = title("PANIC", 140, RED_C)
        self.play(FadeIn(alarm, scale=1.6), run_time=0.4)
        self.play(Wiggle(alarm), run_time=0.8)
        self.cue("ARPA")
        arpa = title("ARPA", 170, ACCENT).shift(UP * 0.9)
        full = label("Advanced Research Projects Agency  ·  1958", 32, MUTED).next_to(arpa, DOWN, buff=0.2)
        self.play(FadeOut(alarm, scale=0.5), FadeIn(arpa, shift=DOWN * 0.3), run_time=0.6)
        self.play(Write(full), run_time=1)
        self.cue("one job")
        job = label("Mission: never be caught by surprise again.", 40, INK, BOLD).next_to(full, DOWN, buff=0.6)
        box = SurroundingRectangle(job, color=ACCENT, buff=0.25, corner_radius=0.1)
        self.play(FadeIn(job, shift=UP * 0.2), Create(box))
        self.finish()


class Hubs(TimedScene):
    def construct(self):
        head = title("THE WEAK SPOT", 64, INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(head))
        self.cue("centralized")
        hub = Circle(radius=0.55, color=ACCENT, fill_color=ACCENT, fill_opacity=1).shift(DOWN * 0.2)
        hub_t = label("SWITCHING\nCENTER", 16, BG, BOLD).move_to(hub)
        pts = [hub.get_center() + 2.7 * np.array([np.cos(a), np.sin(a) * 0.82, 0])
               for a in np.linspace(0, TAU, 10, endpoint=False)]
        cities = VGroup(*[Dot(p, radius=0.16, color=BLUE_C) for p in pts])
        spokes = VGroup(*[Line(hub.get_center(), p, color=MUTED, stroke_width=3) for p in pts])
        self.play(Create(spokes), FadeIn(cities), GrowFromCenter(hub), FadeIn(hub_t), run_time=1.5)

        self.cue("Calls")
        calls = VGroup(*[Dot(p, radius=0.08, color=GREEN_C) for p in pts])
        self.play(*[MoveAlongPath(c, Line(p, hub.get_center())) for c, p in zip(calls, pts)],
                  run_time=1.4, rate_func=linear)
        self.remove(calls)
        self.cue("Destroy")
        boom = Circle(radius=0.6, color=RED_C, fill_color=RED_C, fill_opacity=1).move_to(hub)
        self.play(Flash(hub, color=RED_C, flash_radius=1.2, num_lines=16),
                  Transform(hub, boom), FadeOut(hub_t), run_time=0.6)
        self.play(spokes.animate.set_color(GREY_D).set_stroke(opacity=0.4),
                  cities.animate.set_color(GREY_D), run_time=1)
        self.cue("silent")
        silent = title("NO SIGNAL", 72, RED_C).next_to(hub, DOWN, buff=0.15).shift(DOWN * 0.1)
        bg = BackgroundRectangle(silent, color=BG, fill_opacity=0.85, buff=0.15)
        self.play(FadeIn(bg), FadeIn(silent, scale=1.3))
        self.finish()


class Baran(TimedScene):
    def construct(self):
        who = VGroup(title("PAUL BARAN", 60, ACCENT), label("RAND Corporation · early 1960s", 26, MUTED))
        who.arrange(DOWN, buff=0.1).to_edge(UP, buff=0.3)
        self.play(FadeIn(who, shift=DOWN * 0.2))
        self.cue("Forget hubs")
        nodes, edges = mesh(4, 7, width=10.5, height=3.6, center=DOWN * 0.85)
        self.play(LaggedStart(*[Create(e) for e in edges.values()], lag_ratio=0.02),
                  LaggedStart(*[FadeIn(n, scale=0.3) for n in nodes.values()], lag_ratio=0.02), run_time=2)
        tag = label("a distributed network", 28, INK).next_to(who, DOWN, buff=0.2)
        self.play(FadeIn(tag))

        self.cue("Knock out")
        dead = [(1, 2), (2, 3), (1, 4), (2, 4)]
        crosses = VGroup()
        for k in dead:
            nodes[k].set_color(RED_C)
            crosses.add(Cross(nodes[k], stroke_color=RED_C, scale_factor=2.2))
        dead_edges = [e for key, e in edges.items() if any(k in key for k in dead)]
        self.play(LaggedStart(*[Flash(nodes[k], color=RED_C, flash_radius=0.4) for k in dead], lag_ratio=0.15),
                  FadeIn(crosses), *[e.animate.set_stroke(opacity=0.08) for e in dead_edges], run_time=1.2)

        self.cue("find a way")
        path = shortest_path(nodes, edges, (2, 0), (1, 6), dead=dead)
        route = polyline([nodes[k].get_center() for k in path], ACCENT, 7)
        msg = Dot(nodes[(2, 0)].get_center(), radius=0.12, color=ACCENT)
        self.play(Create(route), MoveAlongPath(msg, route), run_time=2.2, rate_func=linear)
        self.play(Flash(nodes[(1, 6)], color=GREEN_C), nodes[(1, 6)].animate.set_color(GREEN_C))
        self.finish()


class Packets(TimedScene):
    def construct(self):
        message = mono("HELLO, WORLD", 72, INK).move_to(UP * 0.6)
        frame = SurroundingRectangle(message, color=INK, buff=0.2, corner_radius=0.1)
        self.play(FadeIn(message), Create(frame))

        self.cue("Chop it")
        chunks = ["HEL", "LO,", "WOR", "LD"]
        pk = VGroup(*[packet(c, i + 1) for i, c in enumerate(chunks)]).arrange(RIGHT, buff=0.35)
        pk.move_to(message)
        self.play(FadeOut(frame), ReplacementTransform(message, pk), run_time=1)

        self.cue("find its own")
        nodes, edges = mesh(3, 6, width=8.6, height=3.2, center=DOWN * 0.9, r=0.13, seed=7)
        net = VGroup(*edges.values(), *nodes.values())
        self.play(FadeIn(net), pk.animate.scale(0.75).move_to(LEFT * 5.8 + DOWN * 0.9), run_time=1)
        routes = [[(1, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 5)],
                  [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5)],
                  [(1, 0), (2, 1), (2, 2), (2, 3), (2, 4), (1, 5)],
                  [(1, 0), (0, 1), (1, 2), (2, 3), (1, 4), (1, 5)]]
        start = LEFT * 5.8 + DOWN * 0.9
        end = RIGHT * 5.9 + DOWN * 0.9
        paths = [polyline([start] + [nodes[k].get_center() for k in r] + [end]) for r in routes]
        times = [3.0, 2.2, 2.6, 3.4]
        arrivals = [RIGHT * 6.1 + UP * (1.2 - 0.62 * i) + DOWN * 0.9 for i in range(4)]
        order = sorted(range(4), key=lambda i: times[i])  # they arrive out of order
        anims = []
        for i, p in enumerate(pk):
            anims.append(Succession(MoveAlongPath(p, paths[i], run_time=times[i], rate_func=linear),
                                    p.animate(run_time=0.3).move_to(arrivals[order.index(i)])))
        self.play(*anims)

        self.cue("back in order")
        self.play(FadeOut(net), pk.animate.scale(1 / 0.75).arrange(RIGHT, buff=0.35).move_to(DOWN * 0.6),
                  run_time=1.2)
        rebuilt = mono("HELLO, WORLD", 60, GREEN_C).next_to(pk, DOWN, buff=0.4)
        self.play(FadeIn(rebuilt, shift=UP * 0.2))

        self.cue("Donald Davies")
        davies = VGroup(title("DONALD DAVIES", 54, BLUE_C), label("National Physical Laboratory, UK", 24, MUTED))
        davies.arrange(DOWN, buff=0.1).to_edge(UP, buff=0.5)
        self.play(FadeIn(davies, shift=DOWN * 0.2))
        self.cue("Packets.")
        big = title("PACKETS", 130, ACCENT).move_to(DOWN * 0.3)
        self.play(FadeOut(rebuilt), FadeOut(pk), FadeIn(big, scale=1.4), run_time=0.6)
        self.finish()


class Twist(TimedScene):
    def construct(self):
        self.cue("twist")
        claim = label("Built to survive a nuclear war?", 48, INK, BOLD).shift(UP * 1.6)
        self.play(Write(claim), run_time=1.2)
        self.cue("not actually")
        stamp = title("NOT QUITE", 110, RED_C).rotate(0.12).next_to(claim, DOWN, buff=0.4)
        box = SurroundingRectangle(stamp, color=RED_C, buff=0.15, stroke_width=8)
        self.play(FadeIn(VGroup(stamp, box), scale=2), run_time=0.35)

        self.cue("share")
        self.play(FadeOut(VGroup(stamp, box)), claim.animate.scale(0.7).to_edge(UP, buff=0.4).set_opacity(0.4))
        spots = {"UCLA": LEFT * 3.8 + DOWN * 1.4, "UCSB": LEFT * 4.6 + UP * 0.4,
                 "SRI": LEFT * 1.4 + UP * 1.0, "UTAH": RIGHT * 2.6 + UP * 0.6}
        comps = {k: terminal(k, 1.5, 1.0).scale(0.85).move_to(v) for k, v in spots.items()}
        links = VGroup(*[Line(comps[a].screen.get_center(), comps[b].screen.get_center(), color=ACCENT,
                              stroke_width=4) for a, b in [("UCLA", "SRI"), ("UCLA", "UCSB"),
                                                           ("SRI", "UCSB"), ("SRI", "UTAH")]])
        links.set_z_index(-1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in comps.values()], lag_ratio=0.2),
                  Create(links), run_time=1.6)
        cost = label("expensive computers, shared", 30, ACCENT).to_edge(RIGHT, buff=0.6).shift(DOWN * 1.4)
        self.play(FadeIn(cost))

        self.cue("built on")
        why = label("built on packet switching → hard to break", 32, GREEN_C, BOLD).next_to(cost, DOWN, buff=0.3)
        why.to_edge(RIGHT, buff=0.6)
        self.play(FadeIn(why, shift=UP * 0.2))
        self.finish()


class Growth(TimedScene):
    def construct(self):
        yr = title("1969: 4 NODES", 64, INK).to_edge(UP, buff=0.4)
        core = VGroup(*[Dot(p, radius=0.16, color=ACCENT) for p in
                        [LEFT * 0.6 + UP * 0.1, RIGHT * 0.5 + UP * 0.4, LEFT * 0.2 + DOWN * 0.6, RIGHT * 0.7 + DOWN * 0.5]])
        core_l = VGroup(*[Line(core[a].get_center(), core[b].get_center(), color=ACCENT)
                          for a, b in [(0, 1), (0, 2), (1, 2), (1, 3)]])
        self.play(FadeIn(yr), FadeIn(core), Create(core_l))

        self.cue("other networks")
        clusters = VGroup()
        for center, col in [(LEFT * 4.5 + UP * 0.8, BLUE_C), (LEFT * 3.8 + DOWN * 1.7, GREEN_C),
                            (RIGHT * 4.4 + UP * 0.9, PURPLE_C), (RIGHT * 4.0 + DOWN * 1.6, RED_C)]:
            dots = VGroup(*[Dot(center + 0.75 * np.array([np.cos(a), np.sin(a), 0]), radius=0.12, color=col)
                            for a in np.linspace(0, TAU, 5, endpoint=False)])
            ring = VGroup(*[Line(dots[i].get_center(), dots[(i + 1) % 5].get_center(), color=col, stroke_width=2)
                            for i in range(5)])
            clusters.add(VGroup(ring, dots))
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in clusters], lag_ratio=0.2), run_time=1.5)
        q = label("?", 60, MUTED)
        qs = VGroup(*[q.copy().move_to((c.get_center() + core.get_center()) / 2) for c in clusters])
        self.play(FadeIn(qs))

        self.cue("first of January")
        new_yr = title("1 JANUARY 1983", 64, ACCENT).to_edge(UP, buff=0.4)
        self.play(Transform(yr, new_yr), FadeOut(qs))
        self.cue("shared language")
        tcp = label("TCP/IP", 40, INK, BOLD).next_to(core, DOWN, buff=0.35)
        self.play(FadeIn(tcp, scale=1.3))
        bridges = VGroup(*[Line(c.get_center(), core.get_center(), color=INK, stroke_width=3) for c in clusters])
        bridges.set_z_index(-1)
        self.cue("join")
        self.play(LaggedStart(*[Create(b) for b in bridges], lag_ratio=0.15), run_time=1.2)

        self.cue("network of networks")
        everything = VGroup(core, core_l, clusters, bridges, tcp)
        self.play(everything.animate.scale(0.75).shift(DOWN * 0.4), FadeOut(yr))
        self.cue("inter")
        word = title("INTER  ·  NET", 110, ACCENT).to_edge(UP, buff=0.3)
        self.play(FadeIn(word, scale=1.3), run_time=0.6)
        self.finish()


class Today(TimedScene):
    def construct(self):
        server = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.6, height=0.4, color=MUTED,
                                           fill_color=PANEL, fill_opacity=1) for _ in range(4)]).arrange(DOWN, buff=0.08)
        server.move_to(LEFT * 5 + DOWN * 0.2)
        server_t = label("video server", 24, MUTED).next_to(server, DOWN, buff=0.2)
        phone = RoundedRectangle(corner_radius=0.3, width=2.0, height=3.8, color=INK, stroke_width=4,
                                 fill_color=PANEL, fill_opacity=1).move_to(RIGHT * 5 + DOWN * 0.2)
        play_btn = Triangle(color=ACCENT, fill_color=ACCENT, fill_opacity=1).scale(0.3).rotate(-PI / 2).move_to(phone)
        self.play(FadeIn(server), FadeIn(server_t), FadeIn(phone), FadeIn(play_btn))

        self.cue("thousands")
        start, end = server.get_right(), phone.get_left()
        paths = [ArcBetweenPoints(start, end, angle=a) for a in (-0.9, -0.45, 0.0, 0.45, 0.9)]
        for p in paths:
            p.set_stroke(MUTED, 1.5, 0.35)
        self.play(*[Create(p) for p in paths], run_time=0.6)
        colors = [ACCENT, BLUE_C, GREEN_C, PURPLE_C]
        bits = [Square(0.14, fill_color=colors[i % 4], fill_opacity=1, stroke_width=0).move_to(start)
                for i in range(30)]
        self.play(LaggedStart(*[MoveAlongPath(b, paths[i % 5], rate_func=linear, run_time=1.3)
                                for i, b in enumerate(bits)], lag_ratio=0.08), run_time=4)
        self.remove(*bits)

        self.cue("rebuilt")
        self.play(phone.animate.set_fill("#2A3B5C"), Flash(phone, color=ACCENT, flash_radius=2.2))
        self.cue("fraction")
        fast = label("in a fraction of a second", 34, ACCENT, BOLD).to_edge(UP, buff=0.6)
        self.play(FadeIn(fast, shift=DOWN * 0.2))
        self.finish()


class Ending(TimedScene):
    def construct(self):
        ucla = terminal("UCLA").scale(1.3).move_to(LEFT * 4.2 + DOWN * 0.4)
        sri = terminal("SRI").scale(1.3).move_to(RIGHT * 4.2 + DOWN * 0.4)
        wire = DashedLine(ucla.screen.get_right(), sri.screen.get_left(), color=MUTED, buff=0.2)
        self.play(FadeIn(ucla), FadeIn(sri), Create(wire))
        self.cue("hour later")
        later = label("about an hour later…", 32, MUTED).to_edge(UP, buff=0.6)
        self.play(FadeIn(later))
        self.cue("LOGIN")
        word = mono("LOGIN", 56).move_to(ucla.screen)
        self.play(AddTextLetterByLetter(word), run_time=0.8)
        copy = word.copy()
        self.play(copy.animate.move_to(sri.screen), run_time=0.8)
        tick = label("✓", 72, GREEN_C, BOLD).next_to(sri, UP, buff=0.1)
        self.play(sri.screen.animate.set_stroke(GREEN_C), FadeIn(tick, scale=1.5))

        self.cue("Next time")
        self.play(*[FadeOut(m) for m in self.mobjects])
        nxt = label("NEXT TIME", 32, MUTED, BOLD).shift(UP * 1.5)
        topic = title("BLACK HOLES → WI-FI", 100, ACCENT).next_to(nxt, DOWN, buff=0.3)
        self.play(FadeIn(nxt), FadeIn(topic, shift=UP * 0.3))
        self.finish(tail=1.5)


class Thumbnail(Scene):
    """Designed 1280x720 thumbnail: one focal image + max 4 big words."""
    def construct(self):
        self.camera.background_color = BG
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=RED_C, fill_opacity=0.05)
                        for r in np.linspace(1.0, 5.5, 10)]).move_to(RIGHT * 3.6 + DOWN * 0.2)
        self.add(glow)

        screen = RoundedRectangle(corner_radius=0.2, width=5.6, height=3.8, stroke_color=INK, stroke_width=8,
                                  fill_color=RED_C, fill_opacity=1)
        neck = Rectangle(width=0.6, height=0.5, stroke_width=0, fill_color=MUTED, fill_opacity=1).next_to(screen, DOWN, buff=0)
        base = RoundedRectangle(corner_radius=0.08, width=2.6, height=0.22, stroke_width=0,
                                fill_color=MUTED, fill_opacity=1).next_to(neck, DOWN, buff=0)
        lo = Text("LO", font=MONO_FONT, font_size=200, color=INK, weight=BOLD).move_to(screen).shift(LEFT * 0.4)
        crack = VMobject(stroke_color=BG, stroke_width=7).set_points_as_corners(
            [screen.get_corner(UR) + LEFT * 0.9, screen.get_center() + RIGHT * 1.6 + UP * 0.4,
             screen.get_center() + RIGHT * 0.9 + DOWN * 0.2, screen.get_center() + RIGHT * 1.5 + DOWN * 0.9,
             screen.get_corner(DR) + LEFT * 1.2])
        monitor = VGroup(screen, neck, base, lo, crack).rotate(-0.06).move_to(RIGHT * 3.4 + DOWN * 0.1)
        self.add(monitor)

        year = Text("1969", font=TITLE_FONT, font_size=64, color=BG)
        pill = RoundedRectangle(corner_radius=0.15, width=year.width + 0.6, height=year.height + 0.35,
                                stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        tag = VGroup(pill, year.move_to(pill))
        words = VGroup(Text("IT", font=TITLE_FONT, font_size=190, color=INK),
                       Text("CRASHED", font=TITLE_FONT, font_size=190, color=ACCENT)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        left = VGroup(tag, words).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.55)
        if left.width > 6.4:
            left.scale_to_fit_width(6.4).to_edge(LEFT, buff=0.55)
        self.add(left)
