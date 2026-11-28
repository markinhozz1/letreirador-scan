import cv2
import numpy as np
from PIL import Image

img = np.array(Image.open(r'C:\Users\Mark\Desktop\p01_sec2.png'))
gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
white = (gray > 245).astype(np.uint8)

cnts, _ = cv2.findContours(white, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
bubbles = []
for c in cnts:
    x, y, w, h = cv2.boundingRect(c)
    area = cv2.contourArea(c)
    if w >= 100 and h >= 80 and area >= 8000 and w < 780:
        cx = x + w // 2
        cy = y + 5000 + h // 2
        bubbles.append({'cx': cx, 'cy': cy, 'x': x, 'y': y + 5000, 'w': w, 'h': h, 'area': area})

bubbles.sort(key=lambda b: (round(b['cy'] / 200), b['cx']))
print(f"Total bubbles in sec2: {len(bubbles)}")
for idx, b in enumerate(bubbles):
    print(f"  B{idx+1}: Center=({b['cx']}, {b['cy']}), Size={b['w']}x{b['h']}, Box=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
