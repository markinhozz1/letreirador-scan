import os, json
import numpy as np
from PIL import Image
from psd_tools import PSDImage
import scipy.ndimage as ndi
import easyocr

psd_dir = r'E:\Scan\Verdinha\Demonio celestial\102\psd_limpos'
scratch_dir = r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\demonio_102'
crops_dir = os.path.join(scratch_dir, 'crops')
os.makedirs(crops_dir, exist_ok=True)

reader = easyocr.Reader(['en'], gpu=False)

all_bubbles = {}

for p in range(1, 16):
    psd_path = os.path.join(psd_dir, f'{p:02d}.psd')
    if not os.path.exists(psd_path):
        print(f"Skipping {psd_path} (not found)")
        continue
    
    print(f"\n================ Processing Page {p:02d} ================")
    psd = PSDImage.open(psd_path)
    # Layer 0 is Original, Layer 1 is Editado
    l_orig = psd[0].composite().convert('RGB')
    l_ed = psd[1].composite().convert('RGB')
    
    arr_orig = np.array(l_orig, dtype=np.int16)
    arr_ed = np.array(l_ed, dtype=np.int16)
    
    # Calculate difference where layer 1 was modified (cleaned)
    diff = np.abs(arr_orig - arr_ed).max(axis=2) > 15
    
    # Dilate slightly to connect letters within the same bubble
    struct = np.ones((15, 15), dtype=bool)
    dilated = ndi.binary_dilation(diff, structure=struct)
    
    labels, num = ndi.label(dilated)
    print(f"Page {p:02d}: found {num} raw regions")
    
    raw_bubbles = []
    for lbl in range(1, num + 1):
        rows, cols = np.where(labels == lbl)
        if len(rows) < 80:  # ignore tiny noise
            continue
        y1, y2 = int(rows.min()), int(rows.max())
        x1, x2 = int(cols.min()), int(cols.max())
        w = x2 - x1
        h = y2 - y1
        if w < 18 or h < 18:
            continue
        
        # Don't keep regions that are full-width watermarks (like asura banner) unless it's a bubble
        is_watermark = False
        if y1 < 250 and w > 700:
            is_watermark = True
        if y1 > arr_orig.shape[0] - 300 and w > 700:
            is_watermark = True
            
        raw_bubbles.append({
            'x': x1, 'y': y1, 'w': w, 'h': h,
            'cx': (x1 + x2) // 2, 'cy': (y1 + y2) // 2,
            'area': len(rows),
            'is_watermark': is_watermark
        })
    
    # Merge overlapping or very close bounding boxes (vertical gap < 35, horizontal overlap)
    merged = []
    # sort by top Y
    raw_bubbles.sort(key=lambda b: b['y'])
    
    for b in raw_bubbles:
        if b['is_watermark']:
            continue
        absorbed = False
        for m in merged:
            # check vertical and horizontal proximity
            v_overlap = not (b['y'] > m['y'] + m['h'] + 35 or b['y'] + b['h'] < m['y'] - 35)
            h_overlap = not (b['x'] > m['x'] + m['w'] + 30 or b['x'] + b['h'] < m['x'] - 30)
            if v_overlap and h_overlap:
                nx1 = min(m['x'], b['x'])
                ny1 = min(m['y'], b['y'])
                nx2 = max(m['x'] + m['w'], b['x'] + b['w'])
                ny2 = max(m['y'] + m['h'], b['y'] + b['h'])
                m['x'] = nx1
                m['y'] = ny1
                m['w'] = nx2 - nx1
                m['h'] = ny2 - ny1
                m['cx'] = (nx1 + nx2) // 2
                m['cy'] = (ny1 + ny2) // 2
                absorbed = True
                break
        if not absorbed:
            merged.append(b)
            
    # Sort merged in natural reading order (Y then X)
    merged.sort(key=lambda b: (b['cy'], b['cx']))
    
    # Expand slightly to encompass full bubble boundary on Layer 1
    page_bubbles = []
    for idx, b in enumerate(merged, 1):
        pad_x = 12
        pad_y = 10
        bx1 = max(0, b['x'] - pad_x)
        by1 = max(0, b['y'] - pad_y)
        bx2 = min(800, b['x'] + b['w'] + pad_x)
        by2 = min(arr_orig.shape[0], b['y'] + b['h'] + pad_y)
        bw = bx2 - bx1
        bh = by2 - by1
        
        # Crop from Layer 0 for OCR
        crop_orig = l_orig.crop((bx1, by1, bx2, by2))
        crop_fname = f'p{p:02d}_b{idx:02d}.png'
        crop_path = os.path.join(crops_dir, crop_fname)
        crop_orig.save(crop_path)
        
        # Run OCR
        ocr_res = reader.readtext(np.array(crop_orig))
        ocr_text = " ".join([r[1] for r in ocr_res]).strip()
        
        b_info = {
            'id': idx,
            'x': bx1,
            'y': by1,
            'w': bw,
            'h': bh,
            'cx': (bx1 + bx2) // 2,
            'cy': (by1 + by2) // 2,
            'ocr': ocr_text,
            'crop': crop_fname
        }
        page_bubbles.append(b_info)
        print(f"  #{idx:02d} Y={by1:5d} X={bx1:3d} W={bw:3d} H={bh:3d} | OCR: {ocr_text[:60]}")
        
    all_bubbles[p] = page_bubbles

out_json = os.path.join(scratch_dir, 'detected_bubbles_102.json')
with open(out_json, 'w', encoding='utf-8') as f:
    json.dump(all_bubbles, f, indent=2, ensure_ascii=False)
print(f"\nAll done! Saved {out_json}")
