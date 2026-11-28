import cv2
import numpy as np
from PIL import Image

img = np.array(Image.open(r'C:\Users\Mark\Desktop\p01_sec2.png'))
gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
edges = cv2.Canny(gray, 30, 100)
dil = cv2.dilate(edges, np.ones((7, 7), np.uint8))
cnts, _ = cv2.findContours(dil, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

balloons = []
for c in cnts:
    x, y, w, h = cv2.boundingRect(c)
    area = cv2.contourArea(c)
    if w >= 250 and h >= 180 and w < 790 and area >= 20000:
        cx = x + w // 2
        cy = y + 5000 + h // 2
        balloons.append({'cx': cx, 'cy': cy, 'x': x, 'y': y + 5000, 'w': w, 'h': h})

balloons.sort(key=lambda b: b['cy'])
print(f"Balloons found in sec2: {len(balloons)}")
for i, b in enumerate(balloons):
    print(f"  B{i+1}: Center=({b['cx']}, {b['cy']}), Size={b['w']}x{b['h']}, Box=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
