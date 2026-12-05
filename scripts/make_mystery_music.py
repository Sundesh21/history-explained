"""Make the dark ambient bed used by the "case file" episodes (our own synthesis, no samples).

    python scripts/make_mystery_music.py assets/music/moods/mystery-drone.mp3

A 96-second seamless loop: a low D-minor drone that slowly breathes, soft filtered air,
and a quiet, distant bell every 12 seconds.
"""
import subprocess
import sys

import numpy as np

SR = 44100
LEN = 96.0  # every LFO period divides this, so the loop is seamless


def main(out):
    t = np.arange(int(SR * LEN)) / SR
    rng = np.random.default_rng(3)
    x = np.zeros_like(t)
    # drone: D2, A2, D3, F3 with soft harmonics, each breathing on its own slow cycle
    for f, amp, period in [(73.42, 0.30, 24), (110.0, 0.16, 32), (146.83, 0.10, 16), (174.61, 0.06, 48)]:
        lfo = 0.55 + 0.45 * np.sin(2 * np.pi * t / period + f)
        for h, ha in [(1, 1.0), (2, 0.35), (3, 0.12)]:
            x += amp * ha * lfo * np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6.28))
        x += amp * 0.5 * lfo * np.sin(2 * np.pi * (f * 1.004) * t)  # slight detune = slow beating
    # air: low-passed noise that swells
    n = rng.standard_normal(len(t))
    k = 400
    air = np.convolve(n, np.ones(k) / k, mode="same")
    air /= np.abs(air).max()
    x += 0.10 * air * (0.5 + 0.5 * np.sin(2 * np.pi * t / 48))
    # distant bell every 12 s (A4 / D5 alternating), long decay, wrapped so the loop stays seamless
    for i, start in enumerate(np.arange(4.0, LEN, 12.0)):
        f = 440.0 if i % 2 == 0 else 587.33
        d = (t - start) % LEN
        env = np.exp(-d / 3.2) * (d < 10)
        x += 0.07 * env * (np.sin(2 * np.pi * f * d) + 0.4 * np.sin(2 * np.pi * f * 2.76 * d))
    # simple stereo echo for space
    left = x.copy()
    right = np.roll(x, int(SR * 0.37)) * 0.9 + 0.2 * np.roll(x, int(SR * 0.71))
    st = np.stack([left, right], 1)
    st /= np.abs(st).max() * 1.12
    raw = (st * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-b:a", "160k", out], input=raw, check=True)


if __name__ == "__main__":
    main(sys.argv[1])
