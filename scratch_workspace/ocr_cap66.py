import os, json, re
import easyocr
from PIL import Image
from psd_tools import PSDImage

cap = 66
psd_dir = rf'E:\Scan\Verdinha\guerra dos corpos\{cap}\psd_limpos'
out_dir = rf'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\guerra_66'

with open(os.path.join(out_dir, 'bubbles.json'), 'r') as f:
    bubbles_by_page = json.load(f)

reader = easyocr.Reader(['en'], gpu=False)

crops_dir = os.path.join(out_dir, 'crops')
os.makedirs(crops_dir, exist_ok=True)

results = {}

for p in range(1, 11):
    fname = f'{p:02d}.psd'
    fpath = os.path.join(psd_dir, fname)
    psd = PSDImage.open(fpath)
    l_orig = psd[0].composite()
    
    b_list = bubbles_by_page.get(str(p), [])
    results[p] = []
    
    for idx, b in enumerate(b_list, 1):
        x, y, w, h = b['x'], b['y'], b['w'], b['h']
        pad = 5
        x1 = max(0, x - pad)
        y1 = max(0, y - pad)
        x2 = min(l_orig.width, x + w + pad)
        y2 = min(l_orig.height, y + h + pad)
        
        crop = l_orig.crop((x1, y1, x2, y2))
        crop_path = os.path.join(crops_dir, f'p{p:02d}_b{idx:02d}.png')
        crop.save(crop_path)
        
        ocr_res = reader.readtext(crop_path, detail=0)
        text_ocr = ' '.join(ocr_res).strip()
        
        # Check if watermark
        is_wm = any(k in text_ocr.lower() for k in ['asurascans', 'reaper', 'flame', 'void', 'discord'])
        
        b_info = {
            'id': idx,
            'x': x, 'y': y, 'w': w, 'h': h,
            'cx': x + w // 2,
            'cy': y + h // 2,
            'ocr': text_ocr,
            'is_watermark': is_wm
        }
        results[p].append(b_info)
        print(f"P{p:02d} #{idx:02d}: {text_ocr[:50]} (wm={is_wm})")

with open(os.path.join(out_dir, 'ocr_bubbles.json'), 'w') as f:
    json.dump(results, f, indent=2)

print("Finished OCR for Cap 66!")
