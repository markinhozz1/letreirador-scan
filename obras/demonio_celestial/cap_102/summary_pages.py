import json

with open(r'E:\Scan\Verdinha\Demonio celestial\102\psd_limpos\Cap 102 - Lockard.txt', encoding='utf-8-sig') as f:
    txt_lines = [l.strip() for l in f if l.strip()]

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\demonio_102\detected_bubbles_102.json', encoding='utf-8') as f:
    detected = json.load(f)

# Let's count bubbles per page
print("Page | Bubbles count")
total_b = 0
for p in range(1, 16):
    bubs = detected.get(str(p), [])
    valid = [b for b in bubs if not ('asura' in b['ocr'].lower() or 'discord' in b['ocr'].lower() or 'megie' in b['ocr'].lower())]
    print(f"P{p:02d}  | {len(valid)} bubbles (raw {len(bubs)})")
    total_b += len(valid)

print(f"\nTotal valid bubbles detected: {total_b} vs Total txt lines: {len(txt_lines)}")
