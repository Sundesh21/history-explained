"""Shared look and timing helpers for every video's scenes.py.

Every scene subclasses TimedScene. Its length follows the narration:
    self.cue("some words")  -> wait until the narrator reaches those words
    self.finish()           -> hold until the narration for this scene ends

Keep content inside SAFE area (y from -2.6 to 3.6): the bottom strip is
reserved for burned-in captions.
"""
import json
import os
import re
import unicodedata

from manim import *  # noqa: F401,F403

# ---------- palette & fonts ----------
BG = "#0E1525"
PANEL = "#16223A"
INK = "#F4EFE6"
MUTED = "#8A93A6"
ACCENT = "#F5B83D"
RED_C = "#E5484D"
BLUE_C = "#4CA3FF"
GREEN_C = "#3DD68C"
PURPLE_C = "#A78BFA"

# Language of the episode (set by pipeline.build from script.json "language").
LANG = os.environ.get("VIDEO_LANG", "en")
if LANG == "hi":  # Devanagari: Khand (condensed display, like Anton) + Hind (body, like Fira Sans)
    TITLE_FONT, TITLE_WEIGHT, BODY_FONT = "Khand", "BOLD", "Hind"
else:
    TITLE_FONT, TITLE_WEIGHT, BODY_FONT = "Anton", "NORMAL", "Fira Sans"
MONO_FONT = "DejaVu Sans Mono"

SAFE_TOP = 3.6
SAFE_BOTTOM = -2.6


def _norm(word):
    """Lower-case letters, digits and vowel signs only (works for Latin and Devanagari).
    NFKD + dropping the nukta makes "ज़" and "ज़" (two Unicode spellings) match."""
    s = unicodedata.normalize("NFKD", word.lower())
    return "".join(c for c in s if unicodedata.category(c)[0] in "LNM" and c not in "\u093c\u0301")


class TimedScene(Scene):
    def setup(self):
        self.camera.background_color = BG
        with open(os.environ["TIMINGS_JSON"]) as f:
            data = json.load(f)[type(self).__name__]
        self.total = data["duration"]
        self.words = data["words"]  # [[word, start_seconds], ...]
        self._wi = 0

    def now(self):
        return self.renderer.time

    def wait_until(self, t):
        d = t - self.now()
        if d > 1 / 30:
            self.wait(d)

    def cue(self, phrase, lead=0.15):
        target = [_norm(w) for w in phrase.split()]
        ws = [_norm(w) for w, _ in self.words]
        for i in range(self._wi, len(ws) - len(target) + 1):
            if ws[i:i + len(target)] == target:
                self._wi = i + 1
                self.wait_until(self.words[i][1] - lead)
                return
        # Fallback: the voice service may split/merge words differently ("1st" vs "first").
        # Match the longest word of the phrase, or a word that contains it.
        key = max(target, key=len)
        for i in range(self._wi, len(ws)):
            if key and (ws[i] == key or key in ws[i] or (len(ws[i]) > 3 and ws[i] in key)):
                self._wi = i + 1
                self.wait_until(self.words[i][1] - lead)
                return
        print(f"WARNING: cue {phrase!r} not found in {type(self).__name__}; not waiting")

    def finish(self, tail=0.5):
        self.wait_until(self.total + tail)


# ---------- building blocks ----------
def title(text, size=96, color=INK):
    return Text(text, font=TITLE_FONT, font_size=size, color=color, weight=TITLE_WEIGHT)


def label(text, size=32, color=INK, weight=NORMAL):
    return Text(text, font=BODY_FONT, font_size=size, color=color, weight=weight)


def mono(text, size=40, color=GREEN_C):
    return Text(text, font=MONO_FONT, font_size=size, color=color)


def node(name=None, color=BLUE_C, r=0.2, size=22):
    dot = Circle(radius=r, color=color, fill_color=color, fill_opacity=0.9, stroke_width=2)
    g = VGroup(dot)
    if name:
        g.add(label(name, size, MUTED).next_to(dot, DOWN, buff=0.12))
    g.dot = dot
    return g


def terminal(name, w=2.6, h=1.7):
    screen = RoundedRectangle(corner_radius=0.12, width=w, height=h,
                              stroke_color=INK, stroke_width=3,
                              fill_color=PANEL, fill_opacity=1)
    neck = Rectangle(width=0.3, height=0.25, stroke_width=0, fill_color=MUTED, fill_opacity=1)
    neck.next_to(screen, DOWN, buff=0)
    base = RoundedRectangle(corner_radius=0.05, width=1.2, height=0.12,
                            stroke_width=0, fill_color=MUTED, fill_opacity=1)
    base.next_to(neck, DOWN, buff=0)
    name_t = label(name, 30, INK, BOLD).next_to(base, DOWN, buff=0.2)
    g = VGroup(screen, neck, base, name_t)
    g.screen = screen
    return g


def packet(text, n, color=ACCENT):
    box = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.6,
                           stroke_color=color, stroke_width=3,
                           fill_color=PANEL, fill_opacity=1)
    t = mono(text, 24, INK).move_to(box)
    badge = Circle(radius=0.16, color=color, fill_color=color, fill_opacity=1)
    badge.move_to(box.get_corner(UL))
    num = label(str(n), 18, BG, BOLD).move_to(badge)
    g = VGroup(box, t, badge, num)
    g.n = n
    return g


def mesh(rows, cols, width=10, height=4, center=ORIGIN, color=BLUE_C, r=0.13, seed=3):
    """Grid-like 'fishing net' of nodes. Returns (nodes dict[(i,j)], edges dict[frozenset])."""
    import random
    rnd = random.Random(seed)
    nodes, edges = {}, {}
    for i in range(rows):
        for j in range(cols):
            x = -width / 2 + j * width / max(cols - 1, 1) + rnd.uniform(-0.18, 0.18)
            y = height / 2 - i * height / max(rows - 1, 1) + rnd.uniform(-0.15, 0.15)
            nodes[(i, j)] = Dot(np.array([x, y, 0]) + center, radius=r, color=color)
    for (i, j) in nodes:
        for (di, dj) in [(0, 1), (1, 0), (1, 1)]:
            k = (i + di, j + dj)
            if k in nodes and (di, dj) != (1, 1) or (k in nodes and rnd.random() < 0.35):
                edges[frozenset([(i, j), k])] = Line(nodes[(i, j)].get_center(), nodes[k].get_center(),
                                                     color=MUTED, stroke_width=2, stroke_opacity=0.6)
    return nodes, edges


def shortest_path(nodes, edges, start, goal, dead=()):
    from collections import deque
    adj = {k: [] for k in nodes}
    for e in edges:
        a, b = tuple(e)
        if a in dead or b in dead:
            continue
        adj[a].append(b)
        adj[b].append(a)
    prev, q = {start: None}, deque([start])
    while q:
        cur = q.popleft()
        if cur == goal:
            break
        for nb in adj[cur]:
            if nb not in prev:
                prev[nb] = cur
                q.append(nb)
    path, cur = [], goal
    while cur is not None:
        path.append(cur)
        cur = prev.get(cur)
    return path[::-1]


def polyline(points, color=ACCENT, width=6):
    p = VMobject(color=color, stroke_width=width)
    p.set_points_as_corners([np.array(x) for x in points])
    return p
