"""21 Dec v2 still fixes. Usage: fix_v2_stills.py <img dir>
- s5v2.png: Kandasamy's olive/green forearms re-toned to his hand skin hue (feathered mask on the two forearm boxes, greenish pixels only).
- s2b.png: letter close-up made from s2b_raw.png: crop on hands + letter (doorway figure out of frame), writing blurred."""
import sys, cv2, numpy as np
d = sys.argv[1]
im = cv2.imread(f'{d}/s5v2.png'); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
m = np.zeros(im.shape[:2], np.float32)
for (x0, y0, x1, y1) in [(100, 930, 290, 1060), (460, 975, 545, 1060)]:
    m[y0:y1, x0:x1] = 1
green = ((hsv[..., 0] > 14) & (hsv[..., 0] < 50) & (hsv[..., 2] < 150) & (hsv[..., 1] > 60)).astype(np.float32)
m = cv2.GaussianBlur(m * green, (0, 0), 6)
h2 = hsv.copy(); h2[..., 0] = 10; h2[..., 1] = np.clip(hsv[..., 1] * 1.05, 0, 255)
fix = cv2.cvtColor(h2.astype(np.uint8), cv2.COLOR_HSV2BGR)
cv2.imwrite(f'{d}/s5.png', (im * (1 - m[..., None]) + fix * m[..., None]).astype(np.uint8))
r = cv2.imread(f'{d}/s2b_raw.png'); H, W = r.shape[:2]
x0, y0, x1, y1 = 40, 600, 1080, 1700  # hands + letter, doorway figure out of frame
c = r[y0:y1, x0:x1]
bl = cv2.GaussianBlur(c, (0, 0), 9); mm = np.zeros(c.shape[:2], np.float32); mm[250:820, 330:960] = 1
mm = cv2.GaussianBlur(mm, (0, 0), 14)[..., None]
c = (c * (1 - mm) + bl * mm).astype(np.uint8)
s = max(W / c.shape[1], H / c.shape[0]); c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
oy, ox = (c.shape[0] - H) // 2, (c.shape[1] - W) // 2
cv2.imwrite(f'{d}/s2b.png', c[oy:oy + H, ox:ox + W])
