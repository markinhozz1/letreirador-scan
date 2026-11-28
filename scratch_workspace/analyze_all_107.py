import os
import cv2
import numpy as np
from psd_tools import PSDImage

folder = r'E:\Scan\Verdinha\Eunuco\107\psd_limpos'

def analyze_psd(psd_name):
    psd_path = os.path.join(folder, psd_name)
    psd = PSDImage.open(psd_path)
    
    ed_layer = [l for l in psd if 'editado' in l.name.lower()][0]
    orig_layer = [l for l in psd if 'original' in l.name.lower()][0]
    
    arr_ed = np.array(ed_layer.composite().convert('RGB'))
    arr_orig = np.array(orig_layer.composite().convert('RGB'))
    
    # Text difference mask
    diff = np.any(np.abs(arr_ed.astype(int) - arr_orig.astype(int)) > 15, axis=-1)
    diff_dilated = cv2.dilate(diff.astype(np.uint8), np.ones((15, 15), np.uint8))
    
    # White mask in editado
    gray_ed = cv2.cvtColor(arr_ed, cv2.COLOR_RGB2GRAY)
    white_mask = (gray_ed > 220).astype(np.uint8)
    
    contours, _ = cv2.findContours(white_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    
    # Skip warning header on first page
    min_y = 1400 if psd_name == '01.psd' else 0
    
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        area = cv2.contourArea(cnt)
        if y < min_y:
            continue
        if w >= 70 and h >= 35 and area >= 3500 and w < 780:
            reg_diff = diff_dilated[y:y+h, x:x+w]
            diff_count = np.count_nonzero(reg_diff)
            if diff_count > 80:
                M = cv2.moments(cnt)
                if M['m00'] != 0:
                    cx = int(M['m10'] / M['m00'])
                    cy = int(M['m01'] / M['m00'])
                else:
                    cx = x + w // 2
                    cy = y + h // 2
                balloons.append({
                    'cx': cx,
                    'cy': cy,
                    'x': x,
                    'y': y,
                    'w': w,
                    'h': h,
                    'area': area,
                    'diff': diff_count
                })
                
    # Sort in reading order: primarily by Y, but if Y is close (within 100px), sort by X
    balloons.sort(key=lambda b: (round(b['cy'] / 120), b['cx']))
    return balloons

all_balloons = {}
total_detected = 0
for i in range(1, 13):
    name = f'{i:02d}.psd'
    blist = analyze_psd(name)
    all_balloons[name] = blist
    total_detected += len(blist)
    print(f'{name}: {len(blist)} balloons detected')

print('Total detected balloons across all 12 PSDs:', total_detected)
