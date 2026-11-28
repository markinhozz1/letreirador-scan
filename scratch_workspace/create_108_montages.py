import os, cv2, numpy as np
from PIL import Image
from psd_tools import PSDImage

folder_root = r'E:\Scan\Verdinha\Eunuco\108'
folder_psd = os.path.join(folder_root, 'psd_limpos')

def get_balloons(i):
    jpg_path = os.path.join(folder_root, f'{i:02d}.jpg')
    psd_path = os.path.join(folder_psd, f'{i:02d}.psd')
    img_orig = np.array(Image.open(jpg_path).convert('RGB'))
    psd = PSDImage.open(psd_path)
    ed = [l for l in psd if 'editado' in l.name.lower()][0]
    img_ed = np.array(ed.composite().convert('RGB'))
    
    if i == 1:
        img_orig = img_orig[1583:, :800]
    elif i == 13:
        img_orig = img_orig[:11308, :800]
    else:
        min_h = min(img_ed.shape[0], img_orig.shape[0])
        img_ed = img_ed[:min_h, :800]
        img_orig = img_orig[:min_h, :800]
        
    diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)
    
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 30))
    closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
    dilated = cv2.dilate(closed, np.ones((25, 25), np.uint8))
    
    cnts, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        if w >= 35 and h >= 20 and area >= 800:
            balloons.append({'cx': x + w//2, 'cy': y + h//2, 'w': w, 'h': h, 'x': x, 'y': y, 'area': area})
    balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))
    return balloons

for p in range(1, 14):
    blist = get_balloons(p)
    psd_p = os.path.join(folder_psd, f'{p:02d}.psd')
    psd = PSDImage.open(psd_p)
    # Use Original layer from PSD to see English text at EXACT PSD coordinates
    orig_l = [l for l in psd if 'original' in l.name.lower()][0]
    img = orig_l.composite()
    
    crops = []
    for b in blist:
        cx, cy, w, h = b['cx'], b['cy'], b['w'], b['h']
        box = (max(0, cx - w//2 - 20), max(0, cy - h//2 - 20), min(800, cx + w//2 + 20), min(img.height, cy + h//2 + 20))
        crops.append(img.crop(box))
    if crops:
        total_h = sum(c.height + 10 for c in crops)
        montage = Image.new('RGB', (800, total_h), (200, 200, 200))
        y_off = 0
        for c in crops:
            montage.paste(c, (0, y_off))
            y_off += c.height + 10
        montage.save(fr'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\108_p{p:02d}.png')
    print(f'Page {p:02d}: saved montage with {len(blist)} balloons')
