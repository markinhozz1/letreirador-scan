import json
from PIL import Image

with open(r'E:\Scan\Verdinha\Demonio celestial\102\psd_limpos\Cap 102 - Lockard.txt', encoding='utf-8-sig') as f:
    txt_lines = [l.strip() for l in f if l.strip()]

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\demonio_102\detected_bubbles_102.json', encoding='utf-8') as f:
    detected = json.load(f)

# Let's write an interactive matching analyzer
print(f"Total lines: {len(txt_lines)}")
