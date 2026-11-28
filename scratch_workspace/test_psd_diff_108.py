import cv2
import numpy as np
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\108\psd_limpos\01.psd')
orig = [l for l in psd if 'original' in l.name.lower()][0]
ed = [l for l in psd if 'editado' in l.name.lower()][0]

img_orig = np.array(orig.composite().convert('RGB'))
img_ed = np.array(ed.composite().convert('RGB'))

diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 30))
closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
dilated = cv2.dilate(closed, np.ones((25, 25), np.uint8))

cnts, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
balloons = []
for c in cnts:
    x, y, w, h = cv2.boundingRect(c)
    area = cv2.contourArea(c)
    if w >= 35 and h >= 20 and area >= 800:
        balloons.append({'cx': x + w//2, 'cy': y + h//2, 'w': w, 'h': h, 'area': area})

balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))
print('01.psd balloons detected directly from PSD layers:', len(balloons))
for idx, b in enumerate(balloons):
    print(f"  B{idx+1}: cy={b['cy']}, cx={b['cx']}, w={b['w']}, h={b['h']}")
