import os
import cv2
import numpy as np
from psd_tools import PSDImage

folder = r'E:\Scan\Verdinha\Eunuco\108\psd_limpos'

def get_balloon_clusters(psd_name):
    psd_path = os.path.join(folder, psd_name)
    psd = PSDImage.open(psd_path)
    ed = [l for l in psd if 'editado' in l.name.lower()][0]
    orig = [l for l in psd if 'original' in l.name.lower()][0]

    arr_ed = np.array(ed.composite().convert('RGB'))
    arr_orig = np.array(orig.composite().convert('RGB'))

    # Difference where text was cleaned
    diff = np.any(np.abs(arr_ed.astype(int) - arr_orig.astype(int)) > 15, axis=-1)
    
    # Close characters in same line and consecutive lines
    # Dilate horizontally ~25px, vertically ~18px
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 20))
    diff_closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
    diff_dilated = cv2.dilate(diff_closed, np.ones((25, 25), np.uint8))

    cnts, _ = cv2.findContours(diff_dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    min_y = 1400 if psd_name == '01.psd' else 0
    clusters = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        if y < min_y:
            continue
        # Filter noise
        if w >= 40 and h >= 25 and area >= 1200:
            cx = x + w // 2
            cy = y + h // 2
            clusters.append({'cx': cx, 'cy': cy, 'x': x, 'y': y, 'w': w, 'h': h, 'area': area})

    # Sort in reading order: top-to-bottom, left-to-right
    clusters.sort(key=lambda b: (round(b['cy'] / 140), b['cx']))
    return clusters

total = 0
for i in range(1, 14):
    p_name = f'{i:02d}.psd'
    cl = get_balloon_clusters(p_name)
    total += len(cl)
    print(f'{p_name}: {len(cl)} clusters')
print('Total detected clusters across 13 PSDs:', total)
