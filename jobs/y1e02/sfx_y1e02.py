#!/usr/bin/env python3
"""Code-made sound effects for y1e02 (no AI music): door thud, door creak, bicycle bell, soft string pad.
Usage: sfx_y1e02.py <out_dir>"""
import os, sys, wave
import numpy as np
SR = 48000
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(5)
def save(name, a):
    a = np.clip(a, -1, 1); w = wave.open(f'{out}/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
def t(d): return np.arange(int(SR * d)) / SR
# thud: low wooden door slam (low sine drop + filtered noise knock)
x = t(0.6)
body = np.sin(2 * np.pi * (95 - 40 * x) * x) * np.exp(-x * 9)
knock = np.convolve(rng.standard_normal(len(x)), np.ones(30) / 30, 'same') * np.exp(-x * 60)
save('thud', 0.9 * (0.8 * body + 1.6 * knock) / np.abs(0.8 * body + 1.6 * knock).max())
# creak: short rising squeak of an old hinge (0.45 s)
x = t(0.45); f = 420 + 260 * np.sin(np.pi * x / 0.45) + 30 * np.sin(2 * np.pi * 23 * x)
cr = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * 0.2
cr = np.convolve(cr, np.ones(8) / 8, 'same') * np.minimum(1, x / 0.05) * np.minimum(1, (0.45 - x) / 0.1)
save('creak', 0.18 * cr)
# bell: bicycle bell, two quick rings (inharmonic partials)
def ring(d=0.9):
    x = t(d); return sum(a * np.sin(2 * np.pi * fr * x) for fr, a in [(2100, 1), (2900, .6), (4300, .35), (5600, .15)]) * np.exp(-x * 5)
b = np.zeros(int(SR * 1.3)); r = ring(); b[:len(r)] += r; i = int(SR * 0.22); b[i:i + len(r)] += 0.85 * r[:len(b) - i]
save('bell', 0.16 * b)
# pad: soft warm string-like swell (detuned saws, low-passed), 8 s
x = t(8.0); env = np.minimum(1, x / 1.5) * np.minimum(1, (8.0 - x) / 1.5)
pad = np.zeros_like(x)
for fr in [196.0, 246.9, 293.7, 392.0]:
    for dt in (-0.6, 0.6):
        ph = 2 * np.pi * (fr + dt) * x + 0.2 * np.sin(2 * np.pi * 5 * x)
        pad += sum(np.sin(k * ph) / k for k in range(1, 6))
pad = np.convolve(pad, np.ones(24) / 24, 'same')
save('pad', 0.022 * pad * env)
print('sfx ->', out)
