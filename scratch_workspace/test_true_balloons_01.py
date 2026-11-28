import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
# Get composite of Editado layer
ed_layer = [l for l in psd if 'editado' in l.name.lower()][0]
img = np.array(ed_layer.composite().convert('RGB'))
gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

# Find white areas inside bubbles
# A bubble is bright white (> 235)
white = (gray > 235).astype(np.uint8)

# Close tiny gaps in white
white_closed = cv2.morphologyEx(white, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))

cnts, _ = cv2.findContours(white_closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

balloons = []
h_img, w_img = gray.shape

for c in cnts:
    x, y, w, h = cv2.boundingRect(c)
    area = cv2.contourArea(c)
    
    # 1. Skip top scan banner
    if y < 1600:
        continue
        
    # 2. Reject page borders / margins:
    # If a region touches x=0 and is tall (margin), or touches x+w=800 and is tall
    if x <= 5 and h > 500:
        continue
    if (x + w) >= 795 and h > 500:
        continue
        
    # 3. Minimum bubble size: w >= 120, h >= 90, area >= 12000
    if w >= 120 and h >= 90 and area >= 12000:
        # Check aspect ratio: manhwa balloons are reasonably shaped (h/w between 0.35 and 2.5)
        ratio = h / w
        if 0.35 <= ratio <= 2.8:
            M = cv2.moments(c)
            if M['m00'] != 0:
                cx = int(M['m10'] / M['m00'])
                cy = int(M['m01'] / M['m00'])
            else:
                cx = x + w // 2
                cy = y + h // 2
            balloons.append({'cx': cx, 'cy': cy, 'x': x, 'y': y, 'w': w, 'h': h, 'area': area})

# Sort reading order:
# We sort by Y in slices of ~180px, and within each slice sort by X
balloons.sort(key=lambda b: (round(b['cy'] / 180), b['cx']))

print(f"Total True Balloons in 01.psd: {len(balloons)}")
for i, b in enumerate(balloons):
    print(f"  B{i+1}: Center=({b['cx']}, {b['cy']}), Size={b['w']}x{b['h']}, Box=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
