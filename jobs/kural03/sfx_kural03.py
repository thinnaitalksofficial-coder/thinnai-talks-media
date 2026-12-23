#!/usr/bin/env python3
"""kural03 sound: p07 code-made sfx (pop, tick, ting, pad, riser) + phone crackle, call-cut beep,
and a phone-filtered copy of the caller line l1 -> l1p.wav. Usage: sfx_kural03.py <voice_dir>"""
import os, subprocess, sys, wave
import numpy as np
SR = 48000; out = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, '..', 'p07', 'sfx_p07.py'), out], check=True)
rng = np.random.default_rng(9)
def save(name, a):
    a = np.clip(a, -1, 1); w = wave.open(f'{out}/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
t = lambda d: np.arange(int(SR * d)) / SR
# crackle: sparse clicks over faint hiss, 0.6 s
x = t(0.6); c = 0.02 * rng.standard_normal(len(x))
for _ in range(40): i = rng.integers(0, len(x) - 200); c[i:i + 60] += rng.uniform(-0.4, 0.4) * np.exp(-np.arange(60) / 12)
save('crackle', c * np.minimum(1, (0.6 - x) / 0.2))
# call-cut beep: two short 425 Hz tones
x = t(0.18); tone = 0.25 * np.sin(2 * np.pi * 425 * x) * np.minimum(1, np.minimum(x, 0.18 - x) / 0.01)
save('beep', np.concatenate([tone, np.zeros(int(SR * 0.12)), tone]))
# phone filter for the caller line
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{out}/l1.wav', '-af', 'highpass=f=350,lowpass=f=3200,acompressor=threshold=0.1:ratio=4,volume=1.3', '-ar', str(SR), '-ac', '1', f'{out}/l1p.wav'], check=True)
print('kural03 sfx ->', out)
