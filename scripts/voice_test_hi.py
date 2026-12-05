"""Hindi voice test: the same opening (episode 004 Hook + Reveal) in several candidate voices.

    python scripts/voice_test_hi.py out_dir

1. Microsoft Edge hi-IN-MadhurNeural: current settings, then tuned deeper/slower.
2. AI4Bharat Indic Parler-TTS (Apache-2.0, free, runs on the runner's CPU): Hindi speakers
   steered by a plain-language description. The model is gated on Hugging Face: it needs the
   HF_TOKEN secret from an account that has accepted the model's terms; without it this part is skipped.
3. Fish Audio (API, needs the FISH_API_KEY secret): each voice in FISH_VOICES below, on the free
   developer model, at normal speed and a little slower.

Writes one mp3 per voice plus ALL_voices.mp3 (all back to back, in the order in ORDER.txt).
"""
import asyncio
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "videos", "004-ariane5-overflow-hi", "script.json")

EDGE = [
    ("Edge Madhur, current settings (+12% speed)", "hi-IN-MadhurNeural", "+12%", "+0Hz"),
    ("Edge Madhur, tuned: slower, lower pitch", "hi-IN-MadhurNeural", "-6%", "-8Hz"),
    ("Edge Madhur, tuned: much slower, deeper", "hi-IN-MadhurNeural", "-12%", "-14Hz"),
]

PARLER = [
    ("Parler Rohit, deep and mysterious",
     "Rohit speaks slowly in a deep, low-pitched voice with a serious, mysterious and expressive tone. "
     "The recording is very clear and close, with no background noise."),
    ("Parler Rohit, calm documentary narrator",
     "Rohit speaks at a moderate pace with a slightly low-pitched, calm and expressive voice, "
     "like a documentary narrator. The recording is very clear and close, with no background noise."),
    ("Parler Aman, deep and slow",
     "Aman speaks slowly with a low-pitched, deep and expressive voice. "
     "The recording is very clear and close, with no background noise."),
]


# Fish Audio voice IDs: open a voice on fish.audio; the ID is the long code in its web address.
FISH_VOICES = [
    # ("short name", "voice id"),
]
FISH_MODEL = "s3-pro-free"


def opening_text():
    scenes = json.load(open(SCRIPT, encoding="utf-8"))["scenes"]
    return " ".join(s["narration"] for s in scenes if s["id"] in ("Hook", "Reveal"))


def sentences(text):
    parts = [p.strip() for p in re.split(r"(?<=[।?!])\s+", text) if p.strip()]
    return parts


def to_mp3(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ar", "24000", "-ac", "1",
                    "-b:a", "96k", dst], check=True)


async def edge(out, text, files, order):
    import edge_tts
    for name, voice, rate, pitch in EDGE:
        path = os.path.join(out, f"{len(files) + 1:02d}-{re.sub(r'[^A-Za-z0-9]+', '-', name).strip('-')}.mp3")
        for attempt in range(4):
            try:
                await edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(path)
                break
            except Exception as e:
                print(f"edge error {e.__class__.__name__}, retrying")
                time.sleep(5 * 2 ** attempt)
        else:
            continue
        files.append(path)
        order.append(f"{len(files)}. {name} ({voice}, rate {rate}, pitch {pitch})")
        print("ok", name)


def parler(out, text, files, order):
    if not os.environ.get("HF_TOKEN"):
        order.append("(Indic Parler-TTS skipped: no HF_TOKEN secret yet)")
        print("skip parler: no HF_TOKEN")
        return
    import numpy as np
    import soundfile as sf
    import torch
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer

    torch.set_num_threads(os.cpu_count() or 4)
    repo = "ai4bharat/indic-parler-tts"
    try:
        model = ParlerTTSForConditionalGeneration.from_pretrained(repo).to("cpu")
        tok = AutoTokenizer.from_pretrained(repo)
        desc_tok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
    except Exception as e:
        order.append(f"(Indic Parler-TTS skipped: could not load the model: {e.__class__.__name__}. "
                     "Has the Hugging Face account accepted the model's terms?)")
        print("parler load failed:", repo, e)
        return
    sr = model.config.sampling_rate
    gap = np.zeros(int(sr * 0.35), dtype=np.float32)
    for name, desc in PARLER:
        t0 = time.time()
        d = desc_tok(desc, return_tensors="pt")
        chunks = []
        for i, sent in enumerate(sentences(text)):
            torch.manual_seed(7 + i)
            p = tok(sent, return_tensors="pt")
            with torch.no_grad():
                g = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                                   prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
            chunks += [g.cpu().numpy().squeeze().astype(np.float32), gap]
        wav = os.path.join(out, "_tmp.wav")
        sf.write(wav, np.concatenate(chunks), sr)
        path = os.path.join(out, f"{len(files) + 1:02d}-{re.sub(r'[^A-Za-z0-9]+', '-', name).strip('-')}.mp3")
        to_mp3(wav, path)
        os.remove(wav)
        files.append(path)
        order.append(f"{len(files)}. {name}: \"{desc}\"")
        print(f"ok {name} in {time.time() - t0:.0f}s")


def fish(out, text, files, order):
    import urllib.request
    key = os.environ.get("FISH_API_KEY")
    if not key:
        order.append("(Fish Audio skipped: no FISH_API_KEY secret yet)")
        return
    if not FISH_VOICES:
        order.append("(Fish Audio skipped: no voice IDs in FISH_VOICES yet)")
        return
    for vname, vid in FISH_VOICES:
        for speed in (1.0, 0.9):
            name = f"Fish {vname}, speed {speed}"
            body = json.dumps({"text": text, "reference_id": vid, "format": "mp3", "latency": "normal",
                               "prosody": {"speed": speed}}).encode()
            req = urllib.request.Request("https://api.fish.audio/v1/tts", data=body, method="POST", headers={
                "Authorization": f"Bearer {key}", "Content-Type": "application/json", "model": FISH_MODEL})
            path = os.path.join(out, f"{len(files) + 1:02d}-{re.sub(r'[^A-Za-z0-9]+', '-', name).strip('-')}.mp3")
            try:
                with urllib.request.urlopen(req, timeout=180) as r, open(path, "wb") as f:
                    f.write(r.read())
            except Exception as e:
                detail = e.read().decode(errors="replace")[:200] if hasattr(e, "read") else ""
                order.append(f"({name} failed: {e} {detail})")
                print("fish failed", name, e, detail)
                continue
            files.append(path)
            order.append(f"{len(files)}. {name} (model {FISH_MODEL}, voice {vid})")
            print("ok", name)


def main(out):
    os.makedirs(out, exist_ok=True)
    text = opening_text()
    files, order = [], []
    asyncio.run(edge(out, text, files, order))
    fish(out, text, files, order)
    parler(out, text, files, order)
    gap = os.path.join(out, "_gap.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                    "-t", "1.5", "-q:a", "9", gap], check=True)
    lst = os.path.join(out, "_all.txt")
    with open(lst, "w") as f:
        for p in files:
            f.write(f"file '{os.path.abspath(p)}'\nfile '{os.path.abspath(gap)}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-ar", "24000", "-ac", "1", "-b:a", "96k", os.path.join(out, "ALL_voices.mp3")], check=True)
    os.remove(gap)
    os.remove(lst)
    with open(os.path.join(out, "ORDER.txt"), "w") as f:
        f.write("\n".join(order) + "\n")
    print("\n".join(order))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "voice_test")
