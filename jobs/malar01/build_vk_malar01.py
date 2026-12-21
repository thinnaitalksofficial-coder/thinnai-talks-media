#!/usr/bin/env python3
"""malar01 copy of jobs/p07/build_vk_p07.py (+ "flicker" shadow box option, missing voice file = skipped with a warning). Vertical reel builder for 9:16 stills + optional video clips.
Usage: build_v.py <episode_dir>   (reads plan_v.json)
plan_v.json: {"dur":24,"out":"x.mp4","fps":24,
 "shots":[{"t0","t1","img":"s1.png","from":[cx,cy,z],"to":[cx,cy,z]} | {"t0","t1","clip":"train.mp4","ss":0.2,"vol":0.6}],
 "texts":[{"t0","t1","text","pos":"top"|"mid"|"low","size":60}],
 "voice":[{"id":"l1","t":0.3}], "amb":0.004}
cx,cy are 0..1 of the image; z>=1 zoom (1 = full width)."""
import json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
ep = os.path.abspath(sys.argv[1]); P = json.load(open(f'{ep}/' + (sys.argv[2] if len(sys.argv) > 2 else 'plan_v.json')))
W, H, FPS, SR = 1080, 1920, P.get('fps', 24), 48000
FONT = os.environ.get('TT_FONT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'NotoSansTamil.ttf'))
N = int(round(P['dur'] * FPS))

def ease(k): return k * k * (3 - 2 * k)

HC = P.get('cap_style') == 'hc'  # 20 Dec v11: high-contrast caption box (near-black, gold border, white text with dark stroke)
def placard(text, size, pos, bold=0):
    f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    lines = text.split('\n'); maxw = int(W * 0.86)
    while True:
        bbs = [f.getbbox(l) for l in lines]
        tw = max(b[2] - b[0] for b in bbs)
        if tw <= maxw - 60 or size < 34: break
        size -= 4; f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    lh = int(size * 1.45); bw = tw + 70; bh = lh * len(lines) + 40
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = int(H * pos) if isinstance(pos, (int, float)) else {'top': int(H * 0.08), 'mid': int(H * 0.40), 'cap': int(H * 0.60), 'low': int(H * 0.70), 'end': int(H * 0.80)}[pos]
    x0 = (W - bw) // 2
    if HC: d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 30, fill=(10, 8, 6, 232), outline=(255, 205, 70, 255), width=6)
    else: d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28, fill=(32, 20, 12, 200), outline=(232, 190, 110, 230), width=3)
    for i, l in enumerate(lines):
        b = f.getbbox(l); x = (W - (b[2] - b[0])) // 2 - b[0]
        y = y0 + 20 + i * lh + (lh - size) // 2 - b[1] // 2
        d.text((x + 2, y + 3), l, font=f, fill=(0, 0, 0, 160))
        if HC: d.text((x, y), l, font=f, fill=(255, 255, 255, 255), stroke_width=bold + 1, stroke_fill=(255, 255, 255, 255))
        else: d.text((x, y), l, font=f, fill=(255, 246, 228, 255), stroke_width=bold, stroke_fill=(255, 246, 228, 255))
    a = np.array(im); rgb = cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR); al = a[:, :, 3:4].astype(np.float32) / 255
    return rgb, al

texts = [(t['t0'], t['t1'], *placard(t['text'], t.get('size', 60), t.get('pos', 'low'), t.get('bold', 0))) for t in P.get('texts', [])]
imgs, caps = {}, {}
for s in P['shots']:
    if 'img' in s and s['img'] not in imgs:
        im = cv2.imread(f"{ep}/img/{s['img']}"); sc = (W * 2.2) / im.shape[1]
        imgs[s['img']] = cv2.resize(im, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
    if 'clip' in s and s['clip'] not in caps:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(s.get('ss', 0)), '-i', f"{ep}/img/{s['clip']}", '-t', str(s['t1'] - s['t0'] + 0.5),
                            '-vf', (f"crop=iw*{s['crop'][2]}:ih*{s['crop'][3]}:iw*{s['crop'][0]}:ih*{s['crop'][1]}," if 'crop' in s else '')+f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
        caps[s['clip']] = np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)

XF = P.get('xf', 0.3)
_pg = np.random.default_rng(21)
PET = [(_pg.uniform(0, W), _pg.uniform(-H, H), _pg.uniform(260, 520), _pg.uniform(9, 22), _pg.uniform(0, 6.28)) for _ in range(150)]
RAIN = None
if P.get('rain') or P.get('rain_strength'):
    _r = np.zeros((H, W), np.float32); _g = np.random.default_rng(7)
    for _ in range(420):
        x, y, L = int(_g.uniform(0, W)), int(_g.uniform(0, H)), int(_g.uniform(25, 70))
        cv2.line(_r, (x, y), (x - L // 6, y + L), float(_g.uniform(0.25, 0.6)), 2, cv2.LINE_AA)
    RAIN = (cv2.GaussianBlur(_r, (3, 3), 0) * float(P.get('rain') or P.get('rain_strength')))[:, :, None]
def shot_frame(s, t):
    if 'clip' in s:
        fr = caps[s['clip']]; return fr[min(len(fr) - 1, int((t - s['t0']) * FPS))]
    im = imgs[s['img']]; ih, iw = im.shape[:2]
    k = ease(min(1, max(0, (t - s['t0']) / (s['t1'] - s['t0']))))
    a, b = s['from'], s['to']; cx, cy, z = [a[i] + (b[i] - a[i]) * k for i in range(3)]
    cw = iw / z; ch = cw * H / W
    if ch > ih: ch = ih; cw = ch * W / H
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw); y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    if s.get('shake'):
        a = s['shake'] * iw / W; x0 = min(max(x0 + a * np.sin(t * 61), 0), iw - cw); y0 = min(max(y0 + a * np.cos(t * 47), 0), ih - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    fr = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR)
    if s.get('grade'):  # [brightness, cool shift]: darker/cooler pre-storm light
        g = s['grade']; fr = np.clip(fr.astype(np.float32) * np.float32([g[0] * (1 + g[1]), g[0], g[0] * (1 - g[1])]), 0, 255).astype(np.uint8)
    if s.get('rainbox') and RAIN is not None:  # rain only inside an image box (e.g. the doorway), fractions of the image
        bxs = s['rainbox'] if isinstance(s['rainbox'][0], list) else [s['rainbox']]; m = np.zeros((ih, iw), np.float32)
        for bx in bxs: m[int(bx[1] * ih):int(bx[3] * ih), int(bx[0] * iw):int(bx[2] * iw)] = 1
        m = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)), (31, 31), 0)[:, :, None]
        lay = np.roll(RAIN, int(t * 1400) % H, axis=0) * m
        fr = (fr * (1 - lay) + 235 * lay).astype(np.uint8)
    if s.get('glow'):  # growing headlight glow: {"xy":[fx,fy] of image,"r":[r0,r1] px of frame,"a":[a0,a1], pulse on horns}
        g = s['glow']; k2 = min(1, max(0, (t - s['t0']) / (s['t1'] - s['t0'])))
        gx = (g['xy'][0] * iw - x0) * W / cw; gy = (g['xy'][1] * ih - y0) * H / ch
        r = g['r'][0] + (g['r'][1] - g['r'][0]) * k2; amp = g['a'][0] + (g['a'][1] - g['a'][0]) * k2
        for hp in g.get('pulses', []):
            if 0 <= t - hp < 0.5: amp *= 1 + 0.6 * (1 - (t - hp) / 0.5)
        yy, xx = np.ogrid[:H, :W]; m = np.exp(-((xx - gx) ** 2 + (yy - gy) ** 2) / (2 * r * r)).astype(np.float32)[:, :, None] * min(1.0, amp)
        fr = np.clip(fr.astype(np.float32) + m * np.float32([170, 235, 255]), 0, 255).astype(np.uint8)
    if s.get('flicker'):  # malar01: flickering shadow inside an image box {"box":[x0,y0,x1,y1] fractions,"amp":0.25,"hz":7}
        fl = s['flicker']; bx = fl['box']; m = np.zeros((ih, iw), np.float32)
        m[int(bx[1] * ih):int(bx[3] * ih), int(bx[0] * iw):int(bx[2] * iw)] = 1
        m = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)), (81, 81), 0)[:, :, None]
        v = fl.get('amp', 0.25) * (0.6 * np.sin(t * 2 * np.pi * fl.get('hz', 7)) + 0.4 * np.sin(t * 2 * np.pi * fl.get('hz', 7) * 1.73 + 1.1))
        fr = np.clip(fr.astype(np.float32) * (1 + v * m), 0, 255).astype(np.uint8)
    if s.get('sat') is not None:  # 20 Dec v10: tone down saturation of one shot (0..1)
        hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[:, :, 1] *= s['sat']; fr = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    _fd, _fa = P.get('flash_dur', 0.25), P.get('flash_amp', 0.9)  # 20 Dec: gentler flash option (gate 2: <=35%, 2 frames)
    if s.get('flash') is not None and 0 <= t - s['flash'] < _fd:
        k = 1 - (t - s['flash']) / _fd; fr = cv2.addWeighted(fr, 1.0, np.full_like(fr, 255), _fa * k, 0)
    return fr

vig = np.fromfunction(lambda y, x: 1 - 0.28 * (((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 2, (H, W), dtype=np.float32)[:, :, None]
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', f'{ep}/video_v.mp4'], stdin=subprocess.PIPE)
for n in range(N):
    t = n / FPS
    cur = [s for s in P['shots'] if s['t0'] <= t < s['t1']] or [P['shots'][-1]]
    s = cur[0]; fr = shot_frame(s, t)
    i = P['shots'].index(s)
    if i > 0 and not s.get('cut') and t - s['t0'] < XF:
        prev = P['shots'][i - 1]; fr = cv2.addWeighted(shot_frame(prev, min(t, prev['t1'] - 1 / FPS)), 1 - (t - s['t0']) / XF, fr, (t - s['t0']) / XF, 0)
    fr = (fr.astype(np.float32) * vig)
    for pw in P.get('petals', []):  # falling jasmine particles [t0, t1, density]
        if pw[0] <= t < pw[1]:
            fade = min(1, (t - pw[0]) / 0.3, (pw[1] - t) / 0.3); lay = np.zeros((H, W), np.float32)
            for (px, py, sp, sz, ph) in PET[:int(len(PET) * pw[2])]:
                y = (py + sp * (t - pw[0])) % (H + 120) - 60; x = px + 28 * np.sin(ph + t * 2.2)
                r = sz * 0.45
                for k in range(5):
                    a = ph + t * 1.5 + k * 2 * np.pi / 5
                    cv2.circle(lay, (int(x + r * np.cos(a)), int(y + r * np.sin(a))), max(2, int(sz * 0.42)), 1.0, -1, cv2.LINE_AA)
                cv2.circle(lay, (int(x), int(y)), max(1, int(sz * 0.18)), 0.6, -1, cv2.LINE_AA)
            lay = cv2.GaussianBlur(lay, (3, 3), 0)[:, :, None] * 0.92 * fade
            fr = fr * (1 - lay) + np.float32([238, 250, 255]) * lay
    if RAIN is not None and P.get('rain'):  # optional moving rain streaks ("rain": strength 0..1 in plan)
        off = int(t * 1400) % H; lay = np.roll(RAIN, off, axis=0)
        fr = fr * (1 - lay) + 235 * lay
    for t0, t1, rgb, al in texts:
        if t0 <= t < t1:
            o = min(1, (t - t0) / 0.2 if (t0 > 0 and not P.get('no_fade_in')) else 1, (t1 - t) / 0.2 if (t1 < P['dur'] and not P.get('no_fade_out')) else 1); a = al * o
            fr = fr * (1 - a) + rgb * a
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()

def wav(f, ss=0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', f] + (['-t', str(dur)] if dur else []) + ['-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).astype(np.float64)
mix = np.zeros(int(SR * P['dur']))
def put(a, t):
    i = int(t * SR); mix[i:i + len(a)] += a[:max(0, len(mix) - i)]
for v in P.get('voice', []):
    if not os.path.exists(f"{ep}/voice/{v['id']}.wav"): print('WARNING missing voice', v['id']); continue
    a = wav(f"{ep}/voice/{v['id']}.wav", v.get('ss', 0), v.get('dur')); put(a * v.get('vol', 1.0), v['t'])
for s in P['shots']:
    if 'clip' in s and s.get('vol', 0) > 0:
        try: a = wav(f"{ep}/img/{s['clip']}", s.get('ss', 0), s['t1'] - s['t0']); n = len(a); fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.25 * SR)); put(a * fade * s['vol'], s['t0'])
        except Exception as e: print('no clip audio', e)
tt = np.arange(len(mix)) / SR; rng = np.random.default_rng(3)
mix += P.get('amb', 0.004) * rng.normal(0, 1, len(mix)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.2 * tt))  # soft air/breeze bed
for k in range(int(P['dur'] / 2.3) if P.get('birds', True) else 0):  # gentle bird chirps
    t0 = rng.uniform(0, P['dur'] - 1); n = int(0.12 * SR); x = np.arange(n) / SR
    f0 = rng.uniform(2800, 4200); put(np.sin(2 * np.pi * (f0 + 1800 * x / 0.12) * x) * np.exp(-x * 30) * 0.025, t0)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', f'{ep}/mix_v.wav'], input=np.clip(mix, -1, 1).tobytes(), check=True)
out = f"{ep}/{P['out']}"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{ep}/video_v.mp4', '-i', f'{ep}/mix_v.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', 'loudnorm=I=-13.6:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out], check=True)
print(out)
