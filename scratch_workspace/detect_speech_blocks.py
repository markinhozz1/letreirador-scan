import os
import cv2
import numpy as np
from psd_tools import PSDImage

folder = r'E:\Scan\Verdinha\Eunuco\108\psd_limpos'

def find_sub_balloons(psd_name):
    psd_path = os.path.join(folder, psd_name)
    psd = PSDImage.open(psd_path)
    ed_layer = [l for l in psd if 'editado' in l.name.lower()][0]
    orig_layer = [l for l in psd if 'original' in l.name.lower()][0]
    
    arr_ed = np.array(ed_layer.composite().convert('RGB'))
    arr_orig = np.array(orig_layer.composite().convert('RGB'))
    
    diff = np.any(np.abs(arr_ed.astype(int) - arr_orig.astype(int)) > 15, axis=-1)
    
    # Connected components of cleaned text directly!
    # Dilate text strokes slightly (3x3) so a sentence is a connected block
    diff_closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    # Dilate horizontally more than vertically so lines in same balloon merge
    diff_merged = cv2.dilate(diff_closed, np.ones((15, 25), np.uint8))
    
    cnts, _ = cv2.findContours(diff_merged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    min_y = 1400 if psd_name == '01.psd' else 0
    text_blocks = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        if y < min_y:
            continue
        # A text speech block typically has w >= 50, h >= 25, area >= 1200
        if w >= 45 and h >= 20 and area >= 1000:
            cx = x + w // 2
            cy = y + h // 2
            text_blocks.append((cx, cy, x, y, w, h))
            
    text_blocks.sort(key=lambda b: (round(b[1] / 120), b[0]))
    return text_blocks

for i in range(1, 14):
    p_name = f'{i:02d}.psd'
    blocks = find_sub_balloons(p_name)
    print(f'{p_name}: {len(blocks)} cleaned speech blocks')
