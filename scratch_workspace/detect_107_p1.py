import cv2
import numpy as np
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
editado_layer = [l for l in psd if 'editado' in l.name.lower()][0]
orig_layer = [l for l in psd if 'original' in l.name.lower()][0]

arr_ed = np.array(editado_layer.composite().convert('RGB'))
arr_orig = np.array(orig_layer.composite().convert('RGB'))

# Find difference where text was cleaned
diff = np.any(np.abs(arr_ed.astype(int) - arr_orig.astype(int)) > 15, axis=-1)
diff_dilated = cv2.dilate(diff.astype(np.uint8), np.ones((15, 15), np.uint8))

gray_ed = cv2.cvtColor(arr_ed, cv2.COLOR_RGB2GRAY)
white_mask = (gray_ed > 220).astype(np.uint8)

contours, _ = cv2.findContours(white_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
balloons = []
for cnt in contours:
    x, y, w, h = cv2.boundingRect(cnt)
    area = cv2.contourArea(cnt)
    if y < 1400: # skip warning / scan header
        continue
    if w >= 70 and h >= 40 and area >= 4000 and w < 780:
        reg_diff = diff_dilated[y:y+h, x:x+w]
        diff_count = np.count_nonzero(reg_diff)
        if diff_count > 100: # Has cleaned text!
            M = cv2.moments(cnt)
            if M['m00'] != 0:
                cx = int(M['m10'] / M['m00'])
                cy = int(M['m01'] / M['m00'])
            else:
                cx = x + w // 2
                cy = y + h // 2
            balloons.append({'cx': cx, 'cy': cy, 'x': x, 'y': y, 'w': w, 'h': h, 'area': area, 'diff': diff_count})

balloons.sort(key=lambda b: b['cy'])
print(f"Total verified balloons with cleaned text in 01.psd: {len(balloons)}")
for i, b in enumerate(balloons):
    print(f"  B{i+1}: Center=({b['cx']}, {b['cy']}), Size={b['w']}x{b['h']}, Bbox=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
