import json

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\guerra_66\ocr_bubbles.json') as f:
    b_by_page = json.load(f)

for b in b_by_page['3']:
    print(f"#{b['id']:02d} Y={b['y']} X={b['x']} W={b['w']} H={b['h']} OCR={repr(b['ocr'])}")
