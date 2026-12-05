""""Case file" look: paper cut-outs with drop shadows on a dark desk, typed reports,
stamps, tape, pins and red evidence string.

    from pipeline.style import *
    from pipeline.paper import *

    class MyScene(FileScene):      # instead of TimedScene: adds the desk + vignette
        ...
"""
import numpy as np

from pipeline.style import *  # noqa: F401,F403

DESK = "#0A0F19"
PAPER = "#E9DFC8"
PAPER_2 = "#D8CAA8"
MANILA = "#C9A66B"
INK_D = "#211A12"
INK_SOFT = "#5B5040"
STRING = "#D23B33"
SHADOW_OFF = np.array([0.09, -0.11, 0])


def _vignette_image():
    h, w = 180, 320
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
    a = np.clip((d - 0.55) / 0.75, 0, 1) ** 1.6 * 235
    img = np.zeros((h, w, 4), dtype=np.uint8)
    img[..., 3] = a.astype(np.uint8)
    m = ImageMobject(img)
    m.stretch_to_fit_width(config.frame_width + 0.1).stretch_to_fit_height(config.frame_height + 0.1)
    return m


def desk_texture(seed=1):
    """Faint diagonal grain + a few soft light pools on the desk."""
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(46):
        x = -9 + i * 0.4
        g.add(Line([x, -5, 0], [x + 3, 5, 0], stroke_width=1, color="#1A2233", stroke_opacity=0.35))
    pools = VGroup(*[Circle(radius=r, stroke_width=0, fill_color="#1B2740", fill_opacity=0.18)
                     .move_to([rng.uniform(-5, 5), rng.uniform(-2, 2), 0]) for r in (3.2, 2.4)])
    return VGroup(pools, g)


class FileScene(TimedScene):
    def setup(self):
        super().setup()
        self.camera.background_color = DESK
        self.add(desk_texture(len(type(self).__name__)))
        self.add_foreground_mobject(_vignette_image())

    def clear_stage(self, run_time=0.5):
        """Fade out everything except the desk and vignette."""
        keep = self.mobjects[:1]
        gone = [m for m in self.mobjects if m not in keep and m not in self.foreground_mobjects]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)


# ---------- paper pieces ----------
def _rough_rect(w, h, jitter=0.025, seed=0):
    rng = np.random.default_rng(seed)
    pts = []
    n = max(4, int(w * 3)), max(4, int(h * 3))
    corners = [(-w / 2, h / 2), (w / 2, h / 2), (w / 2, -h / 2), (-w / 2, -h / 2)]
    for k in range(4):
        (x0, y0), (x1, y1) = corners[k], corners[(k + 1) % 4]
        steps = n[0] if k % 2 == 0 else n[1]
        for i in range(steps):
            f = i / steps
            pts.append([x0 + (x1 - x0) * f + rng.uniform(-jitter, jitter),
                        y0 + (y1 - y0) * f + rng.uniform(-jitter, jitter), 0])
    return pts


def sheet(w=4, h=3, color=PAPER, seed=0, shadow=True, angle=0.0):
    """A sheet of paper with a slightly uneven cut edge and a soft drop shadow."""
    pts = _rough_rect(w, h, seed=seed)
    top = Polygon(*pts, stroke_color=PAPER_2, stroke_width=1.5, fill_color=color, fill_opacity=1)
    g = VGroup()
    if shadow:
        sh = Polygon(*pts, stroke_width=0, fill_color=BLACK, fill_opacity=0.5).shift(SHADOW_OFF)
        g.add(sh)
    g.add(top)
    g.sheet = top
    if angle:
        g.rotate(angle)
    return g


def cutout(m, color=PAPER, stroke=INK_D, shadow=True):
    """Turn any shape (or group of shapes) into a paper cut-out with a shadow."""
    m.set_fill(color, 1).set_stroke(stroke, 2)
    if not shadow:
        return m
    sh = m.copy().set_fill(BLACK, 0.5).set_stroke(width=0).shift(SHADOW_OFF)
    g = VGroup(sh, m)
    g.body = m
    return g


def typed(text, size=28, color=INK_D, weight=NORMAL):
    return Text(text, font=MONO_FONT, font_size=size, color=color, weight=weight)


def note(lines, w=None, color=PAPER, seed=0, angle=0.0, pad=0.35, buff=0.14, align=LEFT):
    """Paper note with lines [(text, size, color, kind)] where kind is 'typed', 'title' or 'body'."""
    mobs = VGroup()
    for text, size, col, kind in lines:
        if kind == "typed":
            mobs.add(typed(text, size, col))
        elif kind == "title":
            mobs.add(title(text, size, col))
        else:
            mobs.add(label(text, size, col))
    mobs.arrange(DOWN, buff=buff, aligned_edge=align)
    W = max(w or 0, mobs.width + 2 * pad)
    H = mobs.height + 2 * pad
    s = sheet(W, H, color, seed)
    mobs.move_to(s.sheet)
    if align is LEFT:
        mobs.align_to(s.sheet, LEFT).shift(RIGHT * pad)
    g = VGroup(s, mobs)
    g.paper, g.text = s, mobs
    if angle:
        g.rotate(angle)
    return g


def tape(w=1.1, angle=0.12):
    t = Rectangle(width=w, height=0.32, stroke_width=0, fill_color="#F3EBD3", fill_opacity=0.55)
    return t.rotate(angle)


def pin(color=STRING, r=0.11):
    return VGroup(Circle(radius=r * 1.25, stroke_width=0, fill_color=BLACK, fill_opacity=0.45).shift(SHADOW_OFF * 0.6),
                  Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=1),
                  Circle(radius=r * 0.35, stroke_width=0, fill_color=WHITE, fill_opacity=0.6).shift(UL * r * 0.3))


def red_string(a, b, sag=0.25):
    a, b = np.array(a), np.array(b)
    mid = (a + b) / 2 + DOWN * sag
    return CubicBezier(a, (a + mid) / 2 + DOWN * sag * 0.4, (b + mid) / 2 + DOWN * sag * 0.4, b,
                       color=STRING, stroke_width=4)


def rubber_stamp(text, color=RED_C, size=64, angle=-0.12):
    t = title(text, size, color)
    box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.5, height=t.height + 0.4,
                           stroke_color=color, stroke_width=7)
    g = VGroup(box, t).rotate(angle)
    g.set_opacity(0.92)
    return g


def stamp_in(scene, st, run_time=0.35):
    """Slam a stamp down: big and faint -> sharp, with a small shake."""
    target = st.copy()
    st.scale(1.8).set_opacity(0)
    scene.play(Transform(st, target), run_time=run_time, rate_func=rush_into)
    scene.play(st.animate.shift(RIGHT * 0.04), rate_func=there_and_back, run_time=0.12)


def redaction(m, buff=0.06):
    return Rectangle(width=m.width + 2 * buff, height=m.height + 2 * buff, stroke_width=0,
                     fill_color=INK_D, fill_opacity=1).move_to(m)


def folder(label_text="CASE FILE", w=5.2, h=3.4, color=MANILA, seed=4):
    body = sheet(w, h, color, seed)
    tab = Polygon([-w / 2, h / 2 - 0.02, 0], [-w / 2 + 0.25, h / 2 + 0.42, 0], [-w / 2 + 2.1, h / 2 + 0.42, 0],
                  [-w / 2 + 2.35, h / 2 - 0.02, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    tab_sh = tab.copy().set_fill(BLACK, 0.5).shift(SHADOW_OFF)
    lab = typed(label_text, 26, INK_D, BOLD).move_to(tab).shift(DOWN * 0.03)
    if lab.width > 1.9:
        lab.scale_to_fit_width(1.9)
    g = VGroup(tab_sh, body, tab, lab)
    g.body = body
    return g


def drop_in(m, shift=UP * 0.35, run_time=0.6):
    """Paper drops onto the desk: slides down a little and shrinks into place as it fades in.
    (Rotate the piece before calling; combining FadeIn and Rotate on one mobject leaves it invisible.)"""
    return FadeIn(m, shift=-shift, scale=1.08, run_time=run_time)


# ---------- paper props ----------
def paper_rocket(h=4.0, color=PAPER, shadow=True):
    """Ariane 5-like cut-out: core stage, two boosters, a red band."""
    w = h * 0.16
    core = RoundedRectangle(corner_radius=w * 0.2, width=w, height=h * 0.78)
    nose = Polygon(core.get_corner(UL), core.get_corner(UR), core.get_top() + UP * h * 0.22)
    bw = w * 0.55
    parts = [core, nose]
    for side in (LEFT, RIGHT):
        b = RoundedRectangle(corner_radius=bw * 0.4, width=bw, height=h * 0.62)
        b.next_to(core, side, buff=0.02).align_to(core, DOWN).shift(DOWN * h * 0.02)
        tip = Triangle().stretch_to_fit_width(bw).stretch_to_fit_height(h * 0.1).next_to(b, UP, buff=0)
        parts += [b, tip]
    body = VGroup(*parts).set_fill(color, 1).set_stroke(INK_D, 2.5)
    band = Rectangle(width=w, height=h * 0.05, stroke_width=0, fill_color=STRING, fill_opacity=1).move_to(core).shift(UP * h * 0.12)
    window = Circle(radius=w * 0.16, stroke_color=INK_D, stroke_width=2, fill_color=BLUE_C, fill_opacity=1).move_to(core).shift(UP * h * 0.25)
    g = VGroup()
    if shadow:
        g.add(body.copy().set_fill(BLACK, 0.5).set_stroke(width=0).shift(SHADOW_OFF * (h / 3)))
    g.add(body, band, window)
    g.core, g.boosters = core, VGroup(parts[2], parts[4])
    return g


def paper_flame(width=0.5, height=1.0):
    outer = Polygon(LEFT * width / 2, RIGHT * width / 2, DOWN * height, stroke_width=0, fill_color=ACCENT, fill_opacity=1)
    inner = Polygon(LEFT * width / 4, RIGHT * width / 4, DOWN * height * 0.55, stroke_width=0, fill_color=STRING,
                    fill_opacity=1)
    return VGroup(outer, inner)


def flying_rocket(h=4.0):
    r = paper_rocket(h)
    fl = VGroup(*[paper_flame(0.3 * h / 4, 0.9 * h / 4).next_to(b, DOWN, buff=0) for b in r.boosters],
                paper_flame(0.36 * h / 4, 0.6 * h / 4).next_to(r.core, DOWN, buff=0))
    g = VGroup(fl, r)
    g.rocket, g.flames = r, fl
    return g


def bit_strip(n, cell=0.22, color=INK_D, fill=PAPER, rows=1):
    per = n // rows
    cells = VGroup(*[Square(cell, stroke_color=color, stroke_width=1.5, fill_color=fill, fill_opacity=1)
                     for _ in range(n)]).arrange_in_grid(rows, per, buff=0.0)
    frame = SurroundingRectangle(cells, color=color, buff=0.0, stroke_width=4)
    sh = Rectangle(width=cells.width, height=cells.height, stroke_width=0, fill_color=BLACK,
                   fill_opacity=0.5).move_to(cells).shift(SHADOW_OFF)
    g = VGroup(sh, cells, frame)
    g.cells, g.frame = cells, frame
    return g


def paper_satellite(s=0.6):
    body = Square(s)
    wings = VGroup(*[Rectangle(width=s * 1.25, height=s * 0.45).next_to(body, d, buff=0.08) for d in (LEFT, RIGHT)])
    wings.set_fill(BLUE_C, 1).set_stroke(INK_D, 2)
    body.set_fill(ACCENT, 1).set_stroke(INK_D, 2)
    sh = VGroup(body, wings).copy().set_fill(BLACK, 0.5).set_stroke(width=0).shift(SHADOW_OFF * 0.7)
    return VGroup(sh, wings, body)


def paper_person(color=PAPER_2, h=1.4):
    head = Circle(radius=h * 0.16)
    body = RoundedRectangle(corner_radius=h * 0.15, width=h * 0.5, height=h * 0.55)
    head.next_to(body, UP, buff=0.06)
    g = VGroup(head, body).set_fill(color, 1).set_stroke(INK_D, 2)
    sh = g.copy().set_fill(BLACK, 0.5).set_stroke(width=0).shift(SHADOW_OFF * 0.7)
    return VGroup(sh, g)


def polaroid(content, w=2.6, h=2.9, caption=None, angle=0.0, seed=2):
    """A photo print: white frame, dark picture area holding `content`, optional handwritten-ish caption."""
    s = sheet(w, h, "#F4F1E8", seed)
    pic = Rectangle(width=w - 0.3, height=h - 0.75, stroke_width=0, fill_color="#16202F", fill_opacity=1)
    pic.move_to(s.sheet).shift(UP * 0.2)
    content.move_to(pic)
    if content.width > pic.width - 0.2:
        content.scale_to_fit_width(pic.width - 0.2)
    if content.height > pic.height - 0.2:
        content.scale_to_fit_height(pic.height - 0.2)
    g = VGroup(s, pic, content)
    if caption:
        g.add(typed(caption, 22, INK_D).next_to(pic, DOWN, buff=0.12))
    if angle:
        g.rotate(angle)
    return g
