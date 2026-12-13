#!/usr/bin/env python3
"""P27 copy of tools/reel_engine/build_vk.py: texts may also take "y" (0..1 top of panel), "alpha" (panel opacity) and "wide" (max panel width); set TT_FONT to the font path.
Vertical reel builder for 9:16 stills + optional video clips (Higgsfield shots).
Usage: build_v.py <episode_dir>   (reads plan_v.json)
plan_v.json: {"dur":24,"out":"x.mp4","fps":24,
 "shots":[{"t0","t1","img":"s1.png","from":[cx,cy,z],"to":[cx,cy,z]} | {"t0","t1","clip":"train.mp4","ss":0.2,"vol":0.6}],
 "texts":[{"t0","t1","text","pos":"top"|"mid"|"low","size":60}],
 "voice":[{"id":"l1","t":0.3}], "amb":0.004}
cx,cy are 0..1 of the image; z>=1 zoom (1 = full width)."""
import json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
ep = os.path.abspath(sys.argv[1]); P = json.load(open(f'{ep}/plan_v.json'))
W, H, FPS, SR = 1080, 1920, P.get('fps', 24), 48000
FONT = os.environ.get('TT_FONT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'NotoSansTamil.ttf'))
N = int(round(P['dur'] * FPS))

def ease(k): return k * k * (3 - 2 * k)

def placard(text, size, pos, y=None, alpha=200, wide=0.86, bg=(32, 20, 12), fg=(255, 246, 228)):
    f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    lines = text.split('\n'); maxw = int(W * wide)
    while True:
        bbs = [f.getbbox(l) for l in lines]
        tw = max(b[2] - b[0] for b in bbs)
        if tw <= maxw - 60 or size < 34: break
        size -= 4; f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    lh = int(size * 1.45); bw = tw + 70; bh = lh * len(lines) + 40
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = int(H * y) if y is not None else {'top': int(H * 0.08), 'mid': int(H * 0.40), 'low': int(H * 0.70), 'end': int(H * 0.80)}[pos]
    x0 = (W - bw) // 2
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28, fill=(*bg, alpha), outline=(232, 190, 110, 230), width=3)
    for i, l in enumerate(lines):
        b = f.getbbox(l); x = (W - (b[2] - b[0])) // 2 - b[0]
        y = y0 + 20 + i * lh + (lh - size) // 2 - b[1] // 2
        d.text((x + 2, y + 3), l, font=f, fill=(0, 0, 0, 160))
        d.text((x, y), l, font=f, fill=(*fg, 255))
    a = np.array(im); rgb = cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR); al = a[:, :, 3:4].astype(np.float32) / 255
    return rgb, al

texts = [(t['t0'], t['t1'], *placard(t['text'], t.get('size', 60), t.get('pos', 'low'), t.get('y'), t.get('alpha', 200), t.get('wide', 0.86), tuple(t.get('bg', (32, 20, 12))), tuple(t.get('fg', (255, 246, 228))))) for t in P.get('texts', [])]
imgs, caps = {}, {}
for s in P['shots']:
    if 'img' in s and s['img'] not in imgs:
        im = cv2.imread(f"{ep}/img/{s['img']}"); sc = (W * 2.2) / im.shape[1]
        imgs[s['img']] = cv2.resize(im, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
    if 'clip' in s and s['clip'] not in caps:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(s.get('ss', 0)), '-i', f"{ep}/img/{s['clip']}", '-t', str(s['t1'] - s['t0'] + 0.5),
                            '-vf', (f"crop=iw*{s['crop'][2]}:ih*{s['crop'][3]}:iw*{s['crop'][0]}:ih*{s['crop'][1]}," if 'crop' in s else '')+f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
        caps[s['clip']] = np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)

def shot_frame(s, t):
    if 'clip' in s:
        fr = caps[s['clip']]; return fr[min(len(fr) - 1, int((t - s['t0']) * FPS))]
    im = imgs[s['img']]; ih, iw = im.shape[:2]
    k = ease(min(1, max(0, (t - s['t0']) / (s['t1'] - s['t0']))))
    a, b = s['from'], s['to']; cx, cy, z = [a[i] + (b[i] - a[i]) * k for i in range(3)]
    cw = iw / z; ch = cw * H / W
    if ch > ih: ch = ih; cw = ch * W / H
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw); y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR)

vig = np.fromfunction(lambda y, x: 1 - 0.28 * (((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 2, (H, W), dtype=np.float32)[:, :, None]
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', f'{ep}/video_v.mp4'], stdin=subprocess.PIPE)
XF = P.get('xf', 0.3)
RAIN = None
if P.get('rain'):
    _r = np.zeros((H, W), np.float32); _g = np.random.default_rng(7)
    for _ in range(420):
        x, y, L = int(_g.uniform(0, W)), int(_g.uniform(0, H)), int(_g.uniform(25, 70))
        cv2.line(_r, (x, y), (x - L // 6, y + L), float(_g.uniform(0.25, 0.6)), 2, cv2.LINE_AA)
    RAIN = (cv2.GaussianBlur(_r, (3, 3), 0) * float(P['rain']))[:, :, None]
for n in range(N):
    t = n / FPS
    cur = [s for s in P['shots'] if s['t0'] <= t < s['t1']] or [P['shots'][-1]]
    s = cur[0]; fr = shot_frame(s, t)
    i = P['shots'].index(s)
    if i > 0 and not s.get('cut') and t - s['t0'] < XF:
        prev = P['shots'][i - 1]; fr = cv2.addWeighted(shot_frame(prev, min(t, prev['t1'] - 1 / FPS)), 1 - (t - s['t0']) / XF, fr, (t - s['t0']) / XF, 0)
    fr = (fr.astype(np.float32) * vig)
    if RAIN is not None:  # optional moving rain streaks ("rain": strength 0..1 in plan)
        off = int(t * 1400) % H; lay = np.roll(RAIN, off, axis=0)
        fr = fr * (1 - lay) + 235 * lay
    for ft in P.get('flash', []):
        if ft <= t < ft + 0.35: k = 1 - (t - ft) / 0.35; fr = fr * (1 - 0.85 * k) + 255 * 0.85 * k
    for t0, t1, rgb, al in texts:
        if t0 <= t < t1:
            o = min(1, (t - t0) / 0.2, (t1 - t) / 0.2); a = al * o
            fr = fr * (1 - a) + rgb * a
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()

def wav(f, ss=0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', f] + (['-t', str(dur)] if dur else []) + ['-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).astype(np.float64)
mix = np.zeros(int(SR * P['dur']))
def put(a, t):
    i = int(t * SR); mix[i:i + len(a)] += a[:max(0, len(mix) - i)]
for v in P.get('voice', []): put(wav(f"{ep}/voice/{v['id']}.wav") * v.get('vol', 1.0), v['t'])
for s in P['shots']:
    if 'clip' in s and s.get('vol', 0) > 0:
        try: a = wav(f"{ep}/img/{s['clip']}", s.get('ss', 0), s['t1'] - s['t0']); n = len(a); fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.25 * SR)); put(a * fade * s['vol'], s['t0'])
        except Exception as e: print('no clip audio', e)
tt = np.arange(len(mix)) / SR; rng = np.random.default_rng(3)
def sfx(kind):
    g = np.random.default_rng(11)
    if kind == 'tear':  # silk rip: crackly band noise, 0.55 s
        n = int(0.55 * SR); x = g.normal(0, 1, n); x = np.convolve(x, np.ones(6) / 6, 'same') - np.convolve(x, np.ones(60) / 60, 'same')
        crack = (g.random(n) < 0.04) * g.normal(0, 3, n); env = np.minimum(1, np.arange(n) / (0.02 * SR)) * np.exp(-np.arange(n) / (0.35 * SR)) * (0.6 + 0.4 * np.sin(np.arange(n) / SR * 2 * np.pi * 23))
        return (x + crack) * env * 0.35
    if kind == 'gasp':  # breathy inhale, 0.45 s
        n = int(0.45 * SR); x = g.normal(0, 1, n); x = np.convolve(x, np.ones(8) / 8, 'same') - np.convolve(x, np.ones(40) / 40, 'same')
        env = np.sin(np.pi * np.minimum(1, np.arange(n) / n)) ** 1.5; return x * env * 0.5
    if kind == 'shutter':  # camera click-clack
        n = int(0.12 * SR); x = g.normal(0, 1, n) * np.exp(-np.arange(n) / (0.006 * SR)); y = np.zeros(int(0.2 * SR)); y[:n] += x; y[int(0.07 * SR):int(0.07 * SR) + n] += 0.7 * x; return y * 0.5
    return np.zeros(1)
for e in P.get('sfx', []): put(sfx(e['type']) * e.get('vol', 1.0), e['t'])
mix += P.get('amb', 0.004) * rng.normal(0, 1, len(mix)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.2 * tt))  # soft air/breeze bed
for k in range(int(P['dur'] / 2.3)):  # gentle bird chirps
    t0 = rng.uniform(0, P['dur'] - 1); n = int(0.12 * SR); x = np.arange(n) / SR
    f0 = rng.uniform(2800, 4200); put(np.sin(2 * np.pi * (f0 + 1800 * x / 0.12) * x) * np.exp(-x * 30) * 0.025, t0)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', f'{ep}/mix_v.wav'], input=np.clip(mix, -1, 1).tobytes(), check=True)
out = f"{ep}/{P['out']}"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{ep}/video_v.mp4', '-i', f'{ep}/mix_v.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', 'loudnorm=I=-13.6:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out], check=True)
print(out)
