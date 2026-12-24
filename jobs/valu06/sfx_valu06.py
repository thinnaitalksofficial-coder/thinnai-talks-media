#!/usr/bin/env python3
"""valu06 sound: p07 code-made sfx (pop, tick, ting, pad) + paper skitter, crinkle, purr, Valu's brass bell. Usage: sfx_valu06.py <voice_dir>"""
import os, subprocess, sys, wave
import numpy as np
SR = 48000; out = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, '..', 'p07', 'sfx_p07.py'), out], check=True)
rng = np.random.default_rng(6)
def save(name, a):
    a = np.clip(a, -1, 1); w = wave.open(f'{out}/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
t = lambda d: np.arange(int(SR * d)) / SR
def hp(x, k=8): return x - np.convolve(x, np.ones(k) / k, 'same')
# skitter: paper ball rolling, 0.9 s of small scratchy taps
x = t(0.9); s = 0.03 * hp(rng.standard_normal(len(x)))
for _ in range(26):
    i = rng.integers(0, len(x) - 900); s[i:i + 900] += hp(rng.standard_normal(900)) * np.exp(-np.arange(900) / 120) * rng.uniform(0.1, 0.35)
save('skitter', s * np.minimum(1, (0.9 - x) / 0.3))
# crinkle: paper crunch, 0.5 s
x = t(0.5); c = np.zeros(len(x))
for _ in range(60):
    i = rng.integers(0, len(x) - 400); c[i:i + 400] += hp(rng.standard_normal(400), 4) * np.exp(-np.arange(400) / 60) * rng.uniform(0.1, 0.5)
save('crinkle', c * 0.8)
# purr: ~25 Hz pulsed low rumble, 2 s
x = t(2.0); n = np.convolve(rng.standard_normal(len(x)), np.ones(60) / 60, 'same')
save('purr', 2.2 * n * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * x)) ** 2 * np.minimum(1, np.minimum(x, 2.0 - x) / 0.3))
# brass collar bell: brighter, quick
x = t(0.9); b = sum(A * np.sin(2 * np.pi * f * x) * np.exp(-x * d) for f, A, d in [(2650, 1, 7), (4090, .5, 10), (6230, .25, 14), (1320, .15, 6)])
save('bell', 0.35 * b / np.abs(b).max())
print('valu06 sfx ->', out)
