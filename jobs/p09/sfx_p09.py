#!/usr/bin/env python3
"""p09 sound: p07 code-made sfx (pop, tick, ting, pad, riser, clap) + tawa sizzle 'சுர்ர்' (off-screen) + soft whoosh.
Usage: sfx_p09.py <voice_dir>"""
import os, subprocess, sys, wave
import numpy as np
SR = 48000; out = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, '..', 'p07', 'sfx_p07.py'), out], check=True)
rng = np.random.default_rng(5)
def save(name, a):
    a = np.clip(a, -1, 1); w = wave.open(f'{out}/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
t = lambda d: np.arange(int(SR * d)) / SR
# sizzle: band-passed noise with fast crackles, 0.7 s, quick attack and decay
x = t(0.7); n = rng.standard_normal(len(x))
from numpy.fft import rfft, irfft, rfftfreq
F = rfft(n); f = rfftfreq(len(n), 1 / SR); F[(f < 2500) | (f > 9000)] = 0; s = irfft(F, len(n)); s /= np.abs(s).max()
cr = np.zeros(len(x))
for _ in range(120): i = rng.integers(0, len(x) - 100); cr[i:i + 40] += rng.uniform(-1, 1) * np.exp(-np.arange(40) / 6)
env = np.minimum(1, x / 0.04) * np.exp(-np.maximum(0, x - 0.35) * 6)
save('sizzle', 0.32 * (s + 0.6 * cr) * env)
# whoosh: low-passed noise sweep 0.4 s
x = t(0.4); n = rng.standard_normal(len(x)); k = np.ones(60) / 60; w = np.convolve(n, k, 'same'); w /= np.abs(w).max()
save('whoosh', 0.35 * w * np.sin(np.pi * x / 0.4) ** 2)
print('p09 sfx ->', out)
