import json

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\guerra_67\ocr_bubbles.json') as f:
    b_by_page = json.load(f)

for p in range(1, 11):
    bubbles = [b for b in b_by_page[str(p)] if not b['is_watermark']]
    print(f"\n=== PAGE {p:02d} ({len(bubbles)} bubbles) ===")
    for b in bubbles:
        ocr_str = b['ocr'].replace('\n', ' ') if b['ocr'] else '(empty)'
        print(f"  #{b['id']:02d} Y={b['y']:5d} X={b['x']:3d} W={b['w']:3d} H={b['h']:3d} OCR: {ocr_str[:50]}")
