import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
ed = [l for l in psd if 'editado' in l.name.lower()][0]
img_ed = np.array(ed.composite().convert('RGB'))

img_orig = np.array(Image.open(r'E:\Scan\Verdinha\Eunuco\107\01.jpg'))

# Diff between raw English chapter and cleaned PSD
diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)

# Ignore top scan banner (Y < 1600)
diff[:1600, :] = False

print("Total cleaned pixels between 01.jpg and cleaned PSD:", np.count_nonzero(diff))

# Dilate text strokes into cohesive balloon centers
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 30))
closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
dilated = cv2.dilate(closed, np.ones((25, 25), np.uint8))

cnts, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
balloons = []
for c in cnts:
    x, y, w, h = cv2.boundingRect(c)
    area = cv2.contourArea(c)
    if w >= 40 and h >= 20 and area >= 1000:
        cx = x + w // 2
        cy = y + h // 2
        balloons.append({'cx': cx, 'cy': cy, 'x': x, 'y': y, 'w': w, 'h': h, 'area': area})

balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))

print(f"PERFECT BALLOONS DETECTED: {len(balloons)}")
for idx, b in enumerate(balloons):
    print(f"  Balloon {idx+1}: Center=({b['cx']}, {b['cy']}), Box=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
