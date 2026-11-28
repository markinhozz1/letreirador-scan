import cv2
import numpy as np
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
ed = [l for l in psd if 'editado' in l.name.lower()][0]
orig = [l for l in psd if 'original' in l.name.lower()][0]

arr_ed = np.array(ed.composite().convert('RGB'))
arr_orig = np.array(orig.composite().convert('RGB'))

gray_orig = cv2.cvtColor(arr_orig, cv2.COLOR_RGB2GRAY)
gray_ed = cv2.cvtColor(arr_ed, cv2.COLOR_RGB2GRAY)

# Pixels that were dark in Original (text: < 80) AND became bright white in Editado (> 230)
cleaned_text_mask = ((gray_orig < 90) & (gray_ed > 230)).astype(np.uint8)

# Ignore top scan banner (Y < 1600)
cleaned_text_mask[:1600, :] = 0

print('Total cleaned text pixels in 01.psd:', np.count_nonzero(cleaned_text_mask))

# Dilate cleaned text letters into cohesive speech clusters
# Text letters are close together within a balloon (within 20px)
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (35, 30))
text_blobs = cv2.morphologyEx(cleaned_text_mask, cv2.MORPH_CLOSE, kernel)
text_blobs = cv2.dilate(text_blobs, np.ones((25, 25), np.uint8))

cnts, _ = cv2.findContours(text_blobs, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

real_balloons = []
for c in cnts:
    x, y, w, h = cv2.boundingRect(c)
    area = cv2.contourArea(c)
    # Filter noise (isolated dust)
    # A speech bubble text has at least ~30px width, ~20px height, area >= 1200
    if w >= 40 and h >= 25 and area >= 1500:
        M = cv2.moments(c)
        if M['m00'] != 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
        else:
            cx = x + w // 2
            cy = y + h // 2
        real_balloons.append({'cx': cx, 'cy': cy, 'x': x, 'y': y, 'w': w, 'h': h, 'area': area})

# Sort reading order: top to bottom
# If Y is very close (within 120px), sort left to right (X)
real_balloons.sort(key=lambda b: (round(b['cy'] / 140), b['cx']))

print(f"REAL Speech Balloons detected in 01.psd: {len(real_balloons)}")
for i, b in enumerate(real_balloons):
    print(f"  Real B{i+1}: Center=({b['cx']}, {b['cy']}), Text Box=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
