"""Build one video folder into build/<slug>/final.mp4 (+ thumbnail.png, captions.srt).

    python -m pipeline.build videos/001-internet-origin [--quality preview|final] [--only Hook,Reveal]

A video folder contains:
    script.json    {"voice", "rate", "scenes": [{"id": SceneClass, "narration": "..."}]}
    scenes.py      one TimedScene subclass per scene id
    metadata.json  {"title", "description", "tags", "thumbnail_text", "thumbnail_scene", ...}
"""
import argparse
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from pipeline.tts import audio_duration, synthesize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUALITY = {"preview": ("854,480", 15), "final": ("3840,2160", 30)}
# Intermediate files: near-lossless and fast. Final files: high quality, tuned for flat animation.
ENC_TMP = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "12"]
ENC_FINAL = {"preview": ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23"],
             "final": ["-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", "16",
                       "-profile:v", "high", "-g", "60", "-bf", "2"]}


def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def ff(*args):
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args])


def video_lang(video_dir):
    try:
        return json.load(open(os.path.join(video_dir, "script.json"))).get("language", "en")
    except (OSError, ValueError):
        return "en"


def render_scene(video_dir, scene_id, media_dir, res, fps, timings_path):
    env = dict(os.environ, TIMINGS_JSON=timings_path, PYTHONPATH=ROOT, VIDEO_LANG=video_lang(video_dir))
    proc = subprocess.run([sys.executable, "-m", "manim", "render", "--disable_caching", "--progress_bar", "none",
                           "-r", res, "--fps", str(fps), "--media_dir", media_dir, "-o", scene_id,
                           os.path.join(video_dir, "scenes.py"), scene_id], env=env, cwd=ROOT,
                          capture_output=True, text=True)
    for line in proc.stdout.splitlines():
        if "WARNING: cue" in line:
            print(line)
    if proc.returncode:
        print(proc.stdout[-3000:], proc.stderr[-3000:])
        raise RuntimeError(f"manim failed on {scene_id}")
    hits = glob.glob(os.path.join(media_dir, "videos", "scenes", "*", f"{scene_id}.mp4"))
    if not hits:
        raise RuntimeError(f"render produced no file for {scene_id}")
    return hits[0]


def render_still(video_dir, media_dir, out_png):
    """Render the episode's Thumbnail scene as a 1280x720 PNG."""
    env = dict(os.environ, PYTHONPATH=ROOT, VIDEO_LANG=video_lang(video_dir))
    run([sys.executable, "-m", "manim", "render", "-s", "--disable_caching", "--progress_bar", "none",
         "-r", "1280,720", "--media_dir", media_dir, "-o", "Thumbnail",
         os.path.join(video_dir, "scenes.py"), "Thumbnail"], env=env, cwd=ROOT, stdout=subprocess.DEVNULL)
    hits = glob.glob(os.path.join(media_dir, "images", "scenes", "Thumbnail*.png"))
    if not hits:
        raise RuntimeError("Thumbnail render produced no image")
    shutil.copy(hits[0], out_png)


def mux_segment(video, audio, out, fps):
    v, a = audio_duration(video), audio_duration(audio)
    length = max(v, a + 0.3)
    ff("-i", video, "-i", audio, "-filter_complex",
       f"[0:v]tpad=stop_mode=clone:stop_duration={length - v + 0.1:.3f},fps={fps},format=yuv420p[v];"
       f"[1:a]aresample=48000,apad[a]",
       "-map", "[v]", "-map", "[a]", "-t", f"{length:.3f}",
       *ENC_TMP, "-c:a", "aac", "-b:a", "192k",
       "-ac", "2", out)
    return length


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def write_captions(scene_ids, timings, offsets, lengths, path, max_words=6):
    cues = []
    for sid, off, length in zip(scene_ids, offsets, lengths):
        words = timings[sid]["words"]
        chunk = []
        for i, (w, t) in enumerate(words):
            chunk.append((w, t))
            last = i == len(words) - 1
            if len(chunk) >= max_words or w[-1] in ".,?!:;\u0964" or last:
                start = off + chunk[0][1]
                end = off + (words[i + 1][1] if not last else min(timings[sid]["duration"], length))
                cues.append((start, end, " ".join(x for x, _ in chunk)))
                chunk = []
    with open(path, "w") as f:
        for n, (a, b, text) in enumerate(cues, 1):
            f.write(f"{n}\n{srt_time(a)} --> {srt_time(b)}\n{text}\n\n")


def pick_music(slug):
    tracks = sorted(glob.glob(os.path.join(ROOT, "assets", "music", "*.mp3")))
    if not tracks:
        return None
    return tracks[int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(tracks)]


def build(video_dir, quality="final", only=None):
    video_dir = os.path.abspath(video_dir)
    slug = os.path.basename(video_dir)
    out = os.path.join(ROOT, "build", slug)
    if os.path.exists(out) and not only:
        shutil.rmtree(out)
    os.makedirs(out, exist_ok=True)
    script = json.load(open(os.path.join(video_dir, "script.json")))
    meta = json.load(open(os.path.join(video_dir, "metadata.json")))
    scenes = [s for s in script["scenes"] if not only or s["id"] in only]
    res, fps = QUALITY[quality]

    print(f"[{slug}] narration ({len(scenes)} scenes)")
    timings, engine = synthesize(scenes, script.get("voice", "en-US-AndrewNeural"),
                                 script.get("rate", "+0%"), os.path.join(out, "audio"),
                                 pitch=script.get("pitch", "+0Hz"))
    timings_path = os.path.join(out, "audio", "timings.json")

    print(f"[{slug}] rendering scenes at {res}@{fps}")
    media = os.path.join(out, "media")
    workers = max(1, (os.cpu_count() or 2))
    with ThreadPoolExecutor(workers) as pool:
        futs = {s["id"]: pool.submit(render_scene, video_dir, s["id"], media, res, fps, timings_path)
                for s in scenes}
        videos = {k: f.result() for k, f in futs.items()}

    print(f"[{slug}] assembling")
    segs, lengths = [], []
    for s in scenes:
        seg = os.path.join(out, f"seg_{s['id']}.mp4")
        lengths.append(mux_segment(videos[s["id"]], timings[s["id"]]["audio"], seg, fps))
        segs.append(seg)
    offsets = [sum(lengths[:i]) for i in range(len(lengths))]
    listfile = os.path.join(out, "concat.txt")
    with open(listfile, "w") as f:
        f.writelines(f"file '{p}'\n" for p in segs)
    joined = os.path.join(out, "joined.mp4")
    ff("-f", "concat", "-safe", "0", "-i", listfile, "-c", "copy", joined)

    srt = os.path.join(out, "captions.srt")
    write_captions([s["id"] for s in scenes], timings, offsets, lengths, srt)

    total = sum(lengths)
    fonts = os.path.join(ROOT, "assets", "fonts")
    cap_font = "Hind" if script.get("language") == "hi" else "Fira Sans"
    style = (f"FontName={cap_font},Bold=1,FontSize=13,PrimaryColour=&H00FFFFFF,"
             "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=16")
    vf = f"subtitles={srt}:fontsdir={fonts}:force_style='{style}'"
    final = os.path.join(out, "final.mp4")
    # script.json may name its own track ("music": "assets/music/moods/x.mp3") and level ("music_volume").
    music = os.path.join(ROOT, script["music"]) if script.get("music") else pick_music(slug)
    music_vol = script.get("music_volume", 0.07)
    args = ["-i", joined]
    if music:
        args += ["-stream_loop", "-1", "-i", music, "-filter_complex",
                 f"[0:v]{vf}[v];[1:a]volume={music_vol},afade=t=out:st={max(total - 3, 0):.2f}:d=3[m];"
                 f"[0:a][m]amix=inputs=2:duration=first:normalize=0[a]",
                 "-map", "[v]", "-map", "[a]"]
    else:
        args += ["-vf", vf, "-c:a", "copy"]
    ff(*args, "-t", f"{total:.3f}", *ENC_FINAL[quality],
       "-pix_fmt", "yuv420p", *(["-c:a", "aac", "-b:a", "192k"] if music else []),
       "-movflags", "+faststart", final)

    thumb_png = os.path.join(out, "thumbnail.png")
    if "class Thumbnail(" in open(os.path.join(video_dir, "scenes.py")).read():
        render_still(video_dir, media, thumb_png)
    else:
        from pipeline.thumbnail import make_thumbnail
        thumb_scene = meta.get("thumbnail_scene", scenes[0]["id"])
        frame_src = videos.get(thumb_scene, videos[scenes[0]["id"]])
        make_thumbnail(meta, frame_src, meta.get("thumbnail_time", 2.0), thumb_png)

    short_len = None
    if meta.get("short") and not only:
        from pipeline.short import build_short
        channel = json.load(open(os.path.join(ROOT, "channel.json")))
        print(f"[{slug}] building vertical short")
        _, short_len = build_short(meta, channel,
                                   {s["id"]: (seg, ln) for s, seg, ln in zip(scenes, segs, lengths)},
                                   timings, out, script.get("voice", "en-US-AndrewNeural"), script.get("rate", "+0%"),
                                   final_enc=ENC_FINAL[quality], tmp_enc=ENC_TMP,
                                   core_scenes=[s["id"] for s in scenes if s.get("core")])

    chapters = []
    for s, off in zip(scenes, offsets):
        name = meta.get("chapters", {}).get(s["id"])
        if name:
            m, sec = divmod(int(off), 60)
            chapters.append(f"{m}:{sec:02d} {name}")
    if chapters:
        chapters[0] = "0:00" + chapters[0][chapters[0].index(" "):]
    heading = "अध्याय" if script.get("language") == "hi" else "Chapters"
    description = meta["description"].replace("{chapters}", heading + "\n" + "\n".join(chapters) if chapters else "")
    with open(os.path.join(out, "build.json"), "w") as f:
        json.dump({"voice_engine": engine, "duration": total, "quality": quality,
                   "short_duration": short_len, "description": description}, f, indent=1)
    print(f"[{slug}] done: {final} ({total:.0f}s, voice={engine})")
    if engine != "edge":
        print("NOTE: preview voice used - do not upload this build.")
    return final


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video_dir")
    ap.add_argument("--quality", choices=QUALITY, default="final")
    ap.add_argument("--only", help="comma-separated scene ids (for quick tests)")
    a = ap.parse_args()
    build(a.video_dir, a.quality, a.only.split(",") if a.only else None)
