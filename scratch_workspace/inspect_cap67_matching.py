import json

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\guerra_67\ocr_bubbles.json') as f:
    b_by_page = json.load(f)

with open(r'E:\Scan\Verdinha\guerra dos corpos\67\Cap. 67- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines = [l.strip() for l in f if l.strip()]

print('Total lines in Cap 67:', len(lines))
for p in range(1, 11):
    items = [b for b in b_by_page[str(p)] if not b['is_watermark'] and b['ocr']]
    print(f'=== Page {p:02d} ({len(items)} bubbles) ===')
    for b in items:
        ocr_clean = b['ocr'].replace('\n', ' ')
        print(f"  #{b['id']:02d} Y={b['y']} X={b['x']} W={b['w']} H={b['h']}: {ocr_clean[:65]}")
