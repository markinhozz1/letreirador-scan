import os
import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

folder_root = r'E:\Scan\Verdinha\Eunuco\107'
folder_psd = os.path.join(folder_root, 'psd_limpos')

def get_balloons(i):
    jpg_path = os.path.join(folder_root, f'{i:02d}.jpg')
    psd_path = os.path.join(folder_psd, f'{i:02d}.psd')
    img_orig = np.array(Image.open(jpg_path).convert('RGB'))
    psd = PSDImage.open(psd_path)
    ed = [l for l in psd if 'editado' in l.name.lower()][0]
    img_ed = np.array(ed.composite().convert('RGB'))
    min_h = min(img_ed.shape[0], img_orig.shape[0])
    img_ed = img_ed[:min_h, :800]
    img_orig = img_orig[:min_h, :800]
    diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)
    if i == 1:
        diff[:1600, :] = False
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 30))
    closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
    dilated = cv2.dilate(closed, np.ones((25, 25), np.uint8))
    cnts, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        if w >= 35 and h >= 20 and area >= 800:
            balloons.append({'cx': x + w//2, 'cy': y + h//2, 'x': x, 'y': y, 'w': w, 'h': h})
    balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))
    return balloons

for i in [1, 2, 3]:
    b = get_balloons(i)
    print(f'Page {i}: {len(b)} balloons')
    for idx, item in enumerate(b):
        print(f"  B{idx+1}: cy={item['cy']}, cx={item['cx']}, w={item['w']}, h={item['h']}")
