import os, json
import easyocr

cand_dir = r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\candidates'
with open(os.path.join(cand_dir, 'report.json')) as f:
    report = json.load(f)

reader = easyocr.Reader(['en'], gpu=True)

ocr_results = {}
for p, items in report.items():
    ocr_results[p] = []
    for item in items:
        img_path = os.path.join(cand_dir, item['file'])
        res = reader.readtext(img_path, detail=0)
        text = ' '.join(res).strip()
        item['ocr'] = text
        ocr_results[p].append(item)
        print(f"P{int(p):02d} #{item['id']:02d}: {text[:70]} | box={item['box']}")

with open(os.path.join(cand_dir, 'ocr_report.json'), 'w') as f:
    json.dump(ocr_results, f, indent=2)

print("OCR complete!")
