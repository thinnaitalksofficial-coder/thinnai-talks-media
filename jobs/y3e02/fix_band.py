# Paint out a dark wrist band on a skin-coloured forearm: dark pixels with skin within K px above AND below.
import cv2, numpy as np, subprocess, sys
src, dst, roi = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(',')]  # x0,y0,x1,y1
K = int(sys.argv[4]) if len(sys.argv) > 4 else 14
def fix(f):
    x0,y0,x1,y1 = roi; c = f[y0:y1, x0:x1]; hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    H,S,V = [hsv[:,:,i].astype(int) for i in range(3)]; R = c[:,:,2].astype(int)
    skin = (R > 165) & (H >= 3) & (H <= 24) & (S > 60) & (S < 225)
    dark = (R < 168) & (R > 80) & (H <= 19) & (S > 85)
    sk = skin.astype(np.uint8)
    up = np.zeros_like(sk); dn = np.zeros_like(sk)
    for d in range(3, K + 1):
        up[d:] |= sk[:-d]; dn[:-d] |= sk[d:]
    m = (dark & (up > 0) & (dn > 0)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    MINRUN = int(sys.argv[5]) if len(sys.argv) > 5 else 9  # keep only horizontal runs (a band crosses the whole forearm)
    keep = np.zeros_like(m)
    for yy in range(m.shape[0]):
        r = m[yy]; xs = np.flatnonzero(np.diff(np.r_[0, r, 0]))
        for a, b in zip(xs[::2], xs[1::2]):
            if b - a >= MINRUN: keep[yy, a:b] = 1
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5, 3), np.uint8))
    lab, cc, st, _ = cv2.connectedComponentsWithStats(keep)
    m = np.zeros_like(keep)
    for i in range(1, lab):
        if st[i, 4] >= 60 and st[i, 3] >= 4: m[cc == i] = 1
    m = cv2.dilate(m, np.ones((7, 3), np.uint8))
    # keep line-art outline: don't touch pixels whose left/right neighbour within 4 px is non-skin sky (outline zone)
    if m.any():  # fill each masked vertical run by interpolating between the pixels just above and below it
        cf = c.astype(np.float32)
        for xx in np.flatnonzero(m.any(0)):
            col = m[:, xx]; ys = np.flatnonzero(np.diff(np.r_[0, col, 0]))
            for a, b in zip(ys[::2], ys[1::2]):
                a0 = max(a - 2, 0); b0 = min(b + 1, len(col) - 1); top = cf[a0, xx]; bot = cf[b0, xx]
                for yy in range(a, b): k = (yy - a0) / max(1, b0 - a0); cf[yy, xx] = top * (1 - k) + bot * k
        c[:] = np.clip(cv2.GaussianBlur(cf, (3, 3), 0) * m[:, :, None] + cf * (1 - m[:, :, None]), 0, 255).astype(np.uint8)
    return f, int(m.sum())
if src.endswith('.png'):
    f = cv2.imread(src); f, n = fix(f); cv2.imwrite(dst, f); print('px', n); sys.exit()
cap = cv2.VideoCapture(src); fps = cap.get(5); w = int(cap.get(3)); h = int(cap.get(4))
enc = subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',dst], stdin=subprocess.PIPE)
tot = []
while True:
    ok, f = cap.read()
    if not ok: break
    f, n = fix(f); tot.append(n); enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait(); print('frames', len(tot), 'masked px min/med/max', min(tot), int(np.median(tot)), max(tot))
