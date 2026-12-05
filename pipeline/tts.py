"""Narration: one audio file per scene + word timings for cues and captions.

TTS_ENGINE=edge   -> Microsoft Edge neural voices (free, needs internet). Used in CI.
TTS_ENGINE=espeak -> offline robotic voice, only for local previews.
TTS_ENGINE=auto   -> try edge, fall back to espeak (default).
"""
import asyncio
import json
import os
import re
import subprocess


def audio_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


async def _edge(text, voice, rate, out_path, pitch="+0Hz"):
    import edge_tts
    try:
        com = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    except TypeError:  # older edge-tts
        com = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    words = []
    with open(out_path, "wb") as f:
        async for chunk in com.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append([chunk["text"], chunk["offset"] / 1e7])
    if os.path.getsize(out_path) == 0:
        raise RuntimeError("edge-tts returned no audio")
    return words


def _edge_retry(text, voice, rate, path, tries=5, pitch="+0Hz"):
    """The free voice service sometimes drops a connection (ConnectionClosedBeforeAudio); wait and retry."""
    import time
    for attempt in range(tries):
        try:
            return asyncio.run(_edge(text, voice, rate, path, pitch))
        except Exception as e:
            if attempt == tries - 1:
                raise
            wait = 5 * 2 ** attempt
            print(f"voice service error ({e.__class__.__name__}); retrying in {wait}s")
            time.sleep(wait)


def _espeak(text, out_path, voice="en-US"):
    wav = out_path + ".wav"
    lang = "hi" if voice.startswith("hi-") else "en-us"
    subprocess.run(["espeak-ng", "-v", lang, "-s", "165", "-w", wav, text], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, out_path], check=True)
    os.remove(wav)
    return None  # word times estimated below


def _estimate_words(text, duration):
    tokens = text.split()
    total = sum(len(t) + 1 for t in tokens)
    pos, words = 0, []
    for t in tokens:
        words.append([t, 0.1 + (duration - 0.2) * pos / total])
        pos += len(t) + 1
    return words


def synthesize(scenes, voice, rate, out_dir, engine=None, pitch="+0Hz"):
    engine = engine or os.environ.get("TTS_ENGINE", "auto")
    os.makedirs(out_dir, exist_ok=True)
    timings, used = {}, None
    for s in scenes:
        text = re.sub(r"\s+", " ", s["narration"]).strip()
        path = os.path.join(out_dir, f"{s['id']}.mp3")
        words = None
        if engine in ("edge", "auto") and used != "espeak":
            try:
                words = _edge_retry(text, voice, rate, path, tries=5 if engine == "edge" else 1, pitch=pitch)
                used = "edge"
            except Exception as e:
                if engine == "edge":
                    raise
                print(f"WARNING: edge-tts unavailable ({e.__class__.__name__}); using espeak preview voice")
                used = "espeak"
        if used != "edge":
            _espeak(text, path, voice)
            used = "espeak"
        dur = audio_duration(path)
        if not words:
            words = _estimate_words(text, dur)
        timings[s["id"]] = {"duration": dur, "words": words, "audio": path}
    with open(os.path.join(out_dir, "timings.json"), "w") as f:
        json.dump(timings, f, indent=1)
    return timings, used
