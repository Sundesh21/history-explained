"""Vertical 9:16 version (TikTok / Instagram Reels / YouTube Shorts), cut from the episode's scenes.

The same vertical video goes to all three platforms, so it must stay under 3:00 (YouTube Shorts limit).
By default it uses every scene marked "core": true in script.json, in order. Episodes are written so
the core scenes alone tell the complete story (~2:30-2:50); the other scenes add depth on YouTube only.

metadata.json -> "short": {
    "title": "Shorts title",
    "overlay": "BIG WORDS SHOWN ABOVE THE VIDEO",
    "parts": [...]   # optional override: [{"scene": "Hook"}, {"scene": "X", "from": "...", "until": "..."}]
    "outro": "..."   # optional closing line over the follow card
}
"""
import json
import os
import re
import subprocess
import unicodedata

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")
W, H = 1080, 1920
VID_H = 720
VID_Y = 590
BG = (14, 21, 37)
INK = (244, 239, 230)
ACCENT = (245, 184, 61)
MUTED = (138, 147, 166)
CAPTION_Y = VID_Y + VID_H + 70


def _norm(w):
    s = unicodedata.normalize("NFKD", w.lower())
    return "".join(c for c in s if unicodedata.category(c)[0] in "LNM" and c not in "\u093c\u0301")


# Fonts and fixed texts per language (set from metadata.json "language" in build_short).
LANGS = {
    "en": {"title": "Anton-Regular.ttf", "bold": "FiraSans-Bold.ttf", "semi": "FiraSans-SemiBold.ttf",
           "caption": "Fira Sans", "follow": "FOLLOW FOR MORE", "lh": 1.08},
    "hi": {"title": "Khand-Bold.ttf", "bold": "Hind-Bold.ttf", "semi": "Hind-SemiBold.ttf",
           "caption": "Hind", "follow": "और कहानियों के लिए फ़ॉलो करें", "lh": 1.3},
}
L = dict(LANGS["en"], code="en")
BREAKS = ".,?!:;\u0964"  # \u0964 = Devanagari danda


def _ff(*args):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True)


def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True)
    return float(out.stdout)


def find_phrase(words, phrase, start=0):
    """Return (first_index, last_index) of phrase in words, tolerant of tokenisation."""
    ws = [_norm(w) for w, _ in words]
    target = [_norm(w) for w in phrase.split() if _norm(w)]
    for i in range(start, len(ws) - len(target) + 1):
        if ws[i:i + len(target)] == target:
            return i, i + len(target) - 1
    key = max(target, key=len)
    for i in range(start, len(ws)):
        if ws[i] == key or key in ws[i]:
            return i, i
    raise ValueError(f"short: phrase {phrase!r} not found")


def _font(name, size):
    name = L.get(name, name)
    try:  # Raqm shapes Devanagari (conjuncts, vowel signs) correctly
        return ImageFont.truetype(os.path.join(FONTS, name), size, layout_engine=ImageFont.Layout.RAQM)
    except Exception:
        return ImageFont.truetype(os.path.join(FONTS, name), size)


def _wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        test = (cur + " " + word).strip()
        if cur and draw.textlength(test, font=font) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = test
    return lines + ([cur] if cur else [])


def _centered(draw, y, text, font, fill, shadow=True):
    x = (W - draw.textlength(text, font=font)) / 2
    if shadow:
        draw.text((x + 4, y + 4), text, font=font, fill=(0, 0, 0))
    draw.text((x, y), text, font=font, fill=fill)


def make_overlay(text, channel, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pill_f = _font("bold", 34)
    label = channel["name"].upper()
    tw = d.textlength(label, font=pill_f)
    d.rounded_rectangle(((W - tw) / 2 - 24, 120, (W + tw) / 2 + 24, 176), radius=28, fill=ACCENT)
    d.text(((W - tw) / 2, 126), label, font=pill_f, fill=BG)
    size = 112
    while size > 60:
        f = _font("title", size)
        lines = _wrap(d, text.upper(), f, 960)
        if len(lines) * size * L["lh"] <= VID_Y - 240:
            break
        size -= 6
    y = 210 + (VID_Y - 230 - len(lines) * size * L["lh"]) / 2
    for i, line in enumerate(lines):
        _centered(d, y, line, f, ACCENT if i == len(lines) - 1 else INK)
        y += size * L["lh"]
    img.save(path)


def make_outro_card(thumb, channel, path):
    """Closing card: channel logo + follow prompt (works on every platform)."""
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    logo = os.path.join(ROOT, "assets", "brand", "avatar.png")
    if os.path.exists(logo):
        size = 520
        l = Image.open(logo).convert("RGB").resize((size, size))
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
        img.paste(l, ((W - size) // 2, 230), mask)
    _centered(d, 820, L["follow"], _font("title", 112 if len(L["follow"]) < 20 else 88), INK)
    _centered(d, 960, channel["name"].upper(), _font("title", 150), ACCENT)
    _centered(d, 1150, channel.get("tagline_" + L["code"], channel.get("tagline", "")),
              _font("semi", 44), MUTED, shadow=False)
    img.save(path)


def _ass_time(t):
    cs = int(round(t * 100))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02}:{s:02}.{cs:02}"


def write_ass(words, total, path, max_words=4):
    """words: [[text, start_seconds_in_short], ...]"""
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{L["caption"]},74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,6,0,8,60,60,{CAPTION_Y},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines, chunk = [], []
    for i, (w, t) in enumerate(words):
        chunk.append((w, t))
        last = i == len(words) - 1
        if len(chunk) >= max_words or w[-1] in BREAKS or last:
            end = words[i + 1][1] if not last else total
            text = " ".join(x for x, _ in chunk).replace("{", "").replace("}", "")
            lines.append(f"Dialogue: 0,{_ass_time(chunk[0][1])},{_ass_time(end)},Cap,,0,0,0,,{text}")
            chunk = []
    with open(path, "w") as f:
        f.write(head + "\n".join(lines) + "\n")


def build_short(meta, channel, segments, timings, out_dir, voice, rate, final_enc=None, tmp_enc=None,
                core_scenes=None):
    """segments: {scene_id: (segment_mp4, length)}; timings: tts timings (word starts relative to segment)."""
    from pipeline.tts import synthesize
    final_enc = final_enc or ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20"]
    tmp_enc = tmp_enc or ["-c:v", "libx264", "-preset", "veryfast", "-crf", "12"]
    lang = meta.get("language", "en")
    L.clear()
    L.update(LANGS.get(lang, LANGS["en"]), code=lang)
    spec = meta["short"]
    work = os.path.join(out_dir, "short")
    os.makedirs(work, exist_ok=True)

    cut_files, words, t0 = [], [], 0.0
    parts = spec.get("parts") or [{"scene": sid} for sid in (core_scenes or [])]
    if not parts:
        raise ValueError("short: no parts and no scenes marked core in script.json")
    for n, part in enumerate(parts):
        sid = part["scene"]
        seg, length = segments[sid]
        ws = timings[sid]["words"]
        a_idx, start = 0, 0.0
        if part.get("from"):
            a_idx, _ = find_phrase(ws, part["from"])
            start = max(ws[a_idx][1] - 0.15, 0)
        end, b_idx = length, len(ws) - 1
        if part.get("until"):
            _, b_idx = find_phrase(ws, part["until"], a_idx)
            end = ws[b_idx + 1][1] - 0.05 if b_idx + 1 < len(ws) else min(timings[sid]["duration"] + 0.35, length)
        clip = os.path.join(work, f"part{n}.mp4")
        _ff("-ss", f"{start:.3f}", "-to", f"{end:.3f}", "-i", seg, *tmp_enc, "-c:a", "aac", "-ar", "48000", "-ac", "2", clip)
        real = _dur(clip)
        for w, t in ws[a_idx:b_idx + 1]:
            if start <= t < end:
                words.append([w, t0 + t - start])
        cut_files.append(clip)
        t0 += real

    # body: horizontal parts -> vertical frame with title band
    lst = os.path.join(work, "parts.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\n" for p in cut_files)
    body_h = os.path.join(work, "body_h.mp4")
    _ff("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body_h)
    overlay = os.path.join(work, "overlay.png")
    make_overlay(spec["overlay"], channel, overlay)
    body_v = os.path.join(work, "body_v.mp4")
    _ff("-i", body_h, "-i", overlay, "-filter_complex",
        f"[0:v]crop=ih*3/2:ih,scale={W}:{VID_H}:flags=lanczos,pad={W}:{H}:0:{VID_Y}:color=0x0E1525,fps=30,format=yuv420p[b];[b][1:v]overlay=0:0[v]",
        "-map", "[v]", "-map", "0:a", *tmp_enc,
        "-c:a", "aac", "-ar", "48000", "-ac", "2", body_v)
    body_len = _dur(body_v)

    # outro: narration over a card
    pieces = [body_v]
    if spec.get("outro"):
        ot, _ = synthesize([{"id": "Outro", "narration": spec["outro"]}], voice, rate, os.path.join(work, "outro"))
        card = os.path.join(work, "outro.png")
        make_outro_card(os.path.join(out_dir, "thumbnail.png"), channel, card)
        outro_v = os.path.join(work, "outro.mp4")
        olen = ot["Outro"]["duration"] + 0.8
        _ff("-loop", "1", "-framerate", "30", "-i", card, "-i", ot["Outro"]["audio"], "-filter_complex",
            "[0:v]format=yuv420p[v];[1:a]aresample=48000,apad[a]", "-map", "[v]", "-map", "[a]",
            "-t", f"{olen:.3f}", *tmp_enc, "-c:a", "aac",
            "-ac", "2", outro_v)
        words += [[w, body_len + t] for w, t in ot["Outro"]["words"]]
        pieces.append(outro_v)

    total = sum(_dur(p) for p in pieces)
    ass = os.path.join(work, "captions.ass")
    write_ass(words, total, ass)
    inputs, labels = [], ""
    for i, p in enumerate(pieces):
        inputs += ["-i", p]
        labels += f"[{i}:v][{i}:a]"
    final = os.path.join(out_dir, "short.mp4")
    _ff(*inputs, "-filter_complex",
        f"{labels}concat=n={len(pieces)}:v=1:a=1[cv][a];[cv]ass={ass}:fontsdir={FONTS}[v]",
        "-map", "[v]", "-map", "[a]", *final_enc,
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final)
    if total > 179:
        print(f"WARNING: vertical video is {total:.0f}s - over YouTube Shorts' 3:00 limit; trim core scenes")
    return final, total
