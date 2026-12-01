"""Record the same line in every English (+ Nepali, Hindi) Edge voice so you can compare them.

    python scripts/voice_samples.py out_dir
Writes one mp3 per voice, plus ALL_*.mp3 files with every sample back to back.
"""
import asyncio
import os
import subprocess
import sys

import edge_tts

LINE = ("October 29th, 1969. Ten thirty at night. A student at UCLA starts typing a word "
        "to a computer three hundred and fifty miles away. L. O. And then, the computer crashes.")
NE_LINE = "सन् १९६९, अक्टोबर २९। राति साढे दस बजे, एक विद्यार्थीले कम्प्युटरमा एउटा शब्द टाइप गर्न थाल्छ। अनि कम्प्युटर बिग्रन्छ।"
HI_LINE = "29 अक्टूबर 1969. रात के साढ़े दस बजे. एक छात्र कंप्यूटर पर एक शब्द टाइप करना शुरू करता है. और फिर, कंप्यूटर क्रैश हो जाता है."


# Hindi comparison: the same Hindi passage in every hi-IN voice and every Multilingual voice
# (multilingual voices can read Hindi and often sound more natural/expressive).
HI_PASSAGE = ("उन्नीस सौ अठहत्तर, नीदरलैंड्स की एक रेडियो वेधशाला। ऑस्ट्रेलियाई इंजीनियर जॉन ओ'सुलिवन "
              "ढूँढ रहे हैं एक ब्लैक होल, जो परमाणु से भी छोटा है, और फट रहा है। वो कभी नहीं मिला। "
              "आज तक किसी को नहीं। पर उस खोज के औज़ार आज अरबों डिवाइसों में हैं, शायद आपके हाथ में भी।")


async def hindi(out):
    os.makedirs(out, exist_ok=True)
    voices = await edge_tts.list_voices()
    picked = [v for v in voices if v["Locale"] == "hi-IN" or "Multilingual" in v["ShortName"]]
    picked.sort(key=lambda v: (v["Locale"] != "hi-IN", v["Gender"] != "Male", v["ShortName"]))
    files, order = [], []
    for v in picked:
        name = v["ShortName"]
        path = os.path.join(out, f"{len(files) + 1:02d}-{name}.mp3")
        try:
            await edge_tts.Communicate(HI_PASSAGE, name, rate="+8%").save(path)
        except Exception as e:
            print(f"skip {name}: {e}")
            continue
        files.append(path)
        order.append(f"{len(files)}. {name} ({v['Gender']})")
        print(f"ok {name} ({v['Gender']})")
    gap = os.path.join(out, "_gap.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                    "-t", "1.5", "-q:a", "9", gap], check=True)
    lst = os.path.join(out, "_hindi.txt")
    with open(lst, "w") as f:
        for p in files:
            f.write(f"file '{os.path.abspath(p)}'\nfile '{os.path.abspath(gap)}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-ar", "24000", "-ac", "1", "-b:a", "96k", os.path.join(out, "ALL_hindi.mp3")], check=True)
    with open(os.path.join(out, "ORDER.txt"), "w") as f:
        f.write("\n".join(order) + "\n")


async def main(out):
    os.makedirs(out, exist_ok=True)
    voices = await edge_tts.list_voices()
    picked = [v for v in voices if v["Locale"].startswith("en-") or v["Locale"] in ("ne-NP", "hi-IN")]
    picked.sort(key=lambda v: (v["Locale"] not in ("en-US", "en-GB"), v["Locale"], v["Gender"], v["ShortName"]))
    groups = {}
    for v in picked:
        name = v["ShortName"]
        short = name.split("-")[-1].replace("Neural", "").replace("Multilingual", " Multilingual")
        if v["Locale"] == "ne-NP":
            text = NE_LINE
        elif v["Locale"] == "hi-IN":
            text = HI_LINE
        else:
            text = f"{short}, {v['Locale']}. " + LINE
        path = os.path.join(out, f"{name}.mp3")
        try:
            await edge_tts.Communicate(text, name, rate="+4%").save(path)
        except Exception as e:
            print(f"skip {name}: {e}")
            continue
        print(f"ok {name} ({v['Gender']})")
        group = "en-US" if v["Locale"] == "en-US" else "en-GB" if v["Locale"] == "en-GB" else \
            "nepali-hindi" if v["Locale"] in ("ne-NP", "hi-IN") else "en-other"
        groups.setdefault(group, []).append(path)

    gap = os.path.join(out, "_gap.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                    "-t", "1.2", "-q:a", "9", gap], check=True)
    for group, files in groups.items():
        lst = os.path.join(out, f"_{group}.txt")
        with open(lst, "w") as f:
            for p in files:
                f.write(f"file '{os.path.abspath(p)}'\nfile '{os.path.abspath(gap)}'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                        "-ar", "24000", "-ac", "1", "-b:a", "64k", os.path.join(out, f"ALL_{group}.mp3")], check=True)


if os.environ.get("SAMPLES") == "hindi":
    asyncio.run(hindi(sys.argv[1] if len(sys.argv) > 1 else "voice_samples"))
else:
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "voice_samples"))
