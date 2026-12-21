"""Soften the letter writing in s2/s3 (feathered blur on the paper only), so no writing is readable. Usage: blur_letters.py <img dir>"""
import sys, cv2, numpy as np
d = sys.argv[1]
for name, (x0, y0, x1, y1) in {'s2.png': (420, 1200, 790, 1460), 's3.png': (410, 940, 700, 1190)}.items():
    im = cv2.imread(f'{d}/orig/{name}'); bl = cv2.GaussianBlur(im, (0, 0), 7)
    m = np.zeros(im.shape[:2], np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), 12)[..., None]
    cv2.imwrite(f'{d}/{name}', (im * (1 - m) + bl * m).astype(np.uint8))
