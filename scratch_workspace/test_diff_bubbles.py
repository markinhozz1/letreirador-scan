import cv2
import numpy as np
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
ed = [l for l in psd if 'editado' in l.name.lower()][0]
orig = [l for l in psd if 'original' in l.name.lower()][0]

arr_ed = np.array(ed.composite().convert('RGB'))
arr_orig = np.array(orig.composite().convert('RGB'))

# Find difference where text was cleaned
diff = np.any(np.abs(arr_ed.astype(int) - arr_orig.astype(int)) > 20, axis=-1)

# In 01.psd, banner is from Y=0 to Y=1600.
diff[:1600, :] = False

# Dilate text strokes horizontally ~30px, vertically ~20px to form cohesive speech bubbles
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (35, 25))
diff_closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
diff_dilated = cv2.dilate(diff_closed, np.ones((25, 25), np.uint8))

cnts, _ = cv2.findContours(diff_dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

bubbles = []
for c in cnts:
    x, y, w, h = cv2.boundingRect(c)
    area = cv2.contourArea(c)
    # Filter small noise / stray pixels
    if w >= 40 and h >= 25 and area >= 1500:
        cx = x + w // 2
        cy = y + h // 2
        bubbles.append({'cx': cx, 'cy': cy, 'x': x, 'y': y, 'w': w, 'h': h, 'area': area})

# Sort reading order:
# Primary sort: Y bucket (round to 150px)
# Secondary sort: X (left to right)
bubbles.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))

print(f"Total cleaned bubbles found in 01.psd: {len(bubbles)}")
for i, b in enumerate(bubbles):
    print(f"  Bubble {i+1}: Center=({b['cx']}, {b['cy']}), Box=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
