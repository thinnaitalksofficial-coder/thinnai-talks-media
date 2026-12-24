#!/usr/bin/env python3
"""Code match for riddle #5: the dosa (cut from r5.png, un-squashed to a disc) rises from the bottom and covers the moon in r2.png exactly.
Usage: match_p09.py <work_dir>  -> <work_dir>/img/match.mp4 (0.9 s + 0.5 s pad, 24 fps, 1080x1920, silent)"""
import sys, subprocess, numpy as np, cv2
ep = sys.argv[1]; W, H, FPS = 1080, 1920, 24
r2 = cv2.imread(f'{ep}/img/r2.png'); r5 = cv2.imread(f'{ep}/img/r5_day.png')
# background: r2 cropped around the moon (moon at 728,202 r125 in r2)
x0, x1, y0, y1 = 391, 1066, 0, 1200; bg = cv2.resize(r2[y0:y1, x0:x1], (W, H), interpolation=cv2.INTER_CUBIC)
mx, my, mr = (728 - x0) * W / (x1 - x0), (202 - y0) * H / (y1 - y0), 125 * W / (x1 - x0)
# dosa ellipse in r5: centre (507,745), half-axes (300,143)
cx, cy, ax, ay = 507, 745, 300, 143
crop = r5[cy - ay:cy + ay, cx - ax:cx + ax]; D = int(2 * mr * 1.04)
disc = cv2.resize(crop, (D, D), interpolation=cv2.INTER_CUBIC)
m = np.zeros((D, D), np.float32); cv2.circle(m, (D // 2, D // 2), D // 2 - 3, 1, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (5, 5), 0)[:, :, None]
def ease(k): return k * k * (3 - 2 * k)
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'{ep}/img/match.mp4'], stdin=subprocess.PIPE)
N = int(1.4 * FPS)
for n in range(N):
    t = n / FPS; k = ease(min(1, t / 0.40))
    z = 1.0 + 0.05 * min(1, t / 1.4); fr = cv2.resize(bg, None, fx=z, fy=z)[int((H * z - H) * my / H):, int((W * z - W) * mx / W):][:H, :W].copy()
    py = (H + D) * (1 - k) + my * k; px = mx; ang = 25 * (1 - k)
    R = cv2.getRotationMatrix2D((D / 2, D / 2), ang, 1); dd = cv2.warpAffine(disc, R, (D, D)); mm = cv2.warpAffine(m, R, (D, D))[:, :, None]
    X, Y = int(px - D / 2), int(py - D / 2); xa, ya, xb, yb = max(X, 0), max(Y, 0), min(X + D, W), min(Y + D, H)
    if xb > xa and yb > ya:
        sub = fr[ya:yb, xa:xb].astype(np.float32); a = mm[ya - Y:yb - Y, xa - X:xb - X]
        fr[ya:yb, xa:xb] = (sub * (1 - a) + dd[ya - Y:yb - Y, xa - X:xb - X] * a).astype(np.uint8)
    if 0.40 <= t < 0.60:  # soft glow pulse when it locks over the moon
        g = 1 - (t - 0.40) / 0.2; fr = cv2.addWeighted(fr, 1, np.full_like(fr, 255), 0.25 * g, 0)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print(f'{ep}/img/match.mp4', 'moon at', round(mx), round(my), round(mr))
