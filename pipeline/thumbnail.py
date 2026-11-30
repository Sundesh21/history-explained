"""1280x720 thumbnail: a frame from the video + big bold text on the left."""
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets", "fonts", "Anton-Regular.ttf")
INK, ACCENT = (244, 239, 230), (245, 184, 61)


def _wrap(draw, words, font, max_w):
    lines, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        if cur and draw.textlength(test, font=font) > max_w:
            lines.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def make_thumbnail(meta, video, t, out):
    with tempfile.TemporaryDirectory() as tmp:
        frame = os.path.join(tmp, "f.png")
        if t < 0:  # negative = seconds before the end of the scene
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                        "-of", "csv=p=0", video], capture_output=True, text=True).stdout)
            t = max(dur + t, 0)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", video,
                        "-frames:v", "1", frame], check=True)
        shot = Image.open(frame).convert("RGB").resize((1280, 720))
    # slide the picture right so the left side is free for text
    img = Image.new("RGB", (1280, 720), (14, 21, 37))
    img.paste(shot, (330, 0))

    # darken the left side so the text pops
    shade = Image.new("L", (1280, 720))
    sd = ImageDraw.Draw(shade)
    for x in range(1280):
        sd.line([(x, 0), (x, 720)], fill=int(235 * max(0.0, min(1.0, (980 - x) / 500))))
    img = Image.composite(Image.new("RGB", img.size, (8, 12, 22)), img, shade)

    d = ImageDraw.Draw(img)
    text = meta.get("thumbnail_text", meta["title"]).upper()
    highlight = {w.upper() for w in meta.get("thumbnail_highlight", [])}
    size = 150
    while size > 60:
        font = ImageFont.truetype(FONT, size)
        lines = _wrap(d, text.split(), font, 700)
        if len(lines) * size * 1.05 <= 600:
            break
        size -= 8
    y = (720 - len(lines) * size * 1.05) / 2
    for line in lines:
        x = 60
        for w in line:
            color = ACCENT if w.strip(".,!?") in highlight else INK
            d.text((x + 5, y + 5), w, font=font, fill=(0, 0, 0))
            d.text((x, y), w, font=font, fill=color)
            x += d.textlength(w + " ", font=font)
        y += size * 1.05
    img.save(out)
    return out
