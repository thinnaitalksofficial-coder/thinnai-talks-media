#!/usr/bin/env python3
"""Code-made sound effects for malar01 (copy of jobs/p07/sfx_p07.py + dum sting) (no AI music): clap, pop, tick, ting, pad. Usage: sfx_p07.py <out_dir>"""
import os, sys, wave
import numpy as np
SR = 48000
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(4)
def save(name, a):
    a = np.clip(a, -1, 1); w = wave.open(f'{out}/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
def t(d): return np.arange(int(SR * d)) / SR
# clap: two short noise bursts, band-limited
def burst(d, decay):
    n = rng.standard_normal(int(SR * d)) * np.exp(-t(d) * decay)
    return np.convolve(n, np.ones(6) / 6, 'same')
c = np.zeros(int(SR * 0.25)); b = burst(0.12, 45); c[:len(b)] += b; c[int(SR * 0.012):int(SR * 0.012) + len(b)] += 0.7 * b
save('clap', 0.6 * c / np.abs(c).max())
# pop: falling sine blip
x = t(0.09); save('pop', 0.5 * np.sin(2 * np.pi * (900 - 5000 * x) * x) * np.exp(-x * 40))
# tick: woody click
x = t(0.06); save('tick', 0.55 * np.sin(2 * np.pi * 1800 * x) * np.exp(-x * 120) + 0.15 * burst(0.06, 150))
# ting: small bell (inharmonic partials)
x = t(1.2); bell = sum(a * np.sin(2 * np.pi * f * x) for f, a in [(1320, 1), (2650, .5), (3960, .25), (5300, .12)])
save('ting', 0.3 * bell * np.exp(-x * 4))
# pad: soft warm chord swell for the end card
x = t(3.0); env = np.minimum(1, x / 0.8) * np.minimum(1, (3.0 - x) / 0.8)
pad = sum(np.sin(2 * np.pi * f * x + 0.3 * np.sin(2 * np.pi * 0.25 * x)) for f in [220, 277.2, 329.6, 440])
save('pad', 0.06 * pad * env)
print('sfx ->', out)
# riser (20 Dec v9): soft rising whoosh for the 2 s thinking beat
x = t(2.0); f = 180 + 520 * (x / 2.0) ** 2
ris = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + 0.5 * np.convolve(rng.standard_normal(len(x)), np.ones(40) / 40, 'same')
save('riser', 0.18 * ris * (x / 2.0) ** 1.5 * np.minimum(1, (2.0 - x) / 0.05))
print('riser added')
# dum (malar01): soft low "dum" sting for the hook, not scary
x = t(0.9); save('dum', 0.55 * (np.sin(2 * np.pi * 70 * x) + 0.4 * np.sin(2 * np.pi * 105 * x)) * np.exp(-x * 5) * np.minimum(1, x / 0.01))
# boing (malar01): playful falling-rising blip for the rabbit shadow
x = t(0.35); save('boing', 0.35 * np.sin(2 * np.pi * np.cumsum(500 + 250 * np.sin(2 * np.pi * 9 * x)) / SR) * np.exp(-x * 7))
print('dum, boing added')
