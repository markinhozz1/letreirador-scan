import sys
sys.path.append(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch')
from generate_guerra_66 import plan_66
from generate_guerra_67 import plan_67

print("=== CHECKING CAP 66 ===")
with open(r'E:\Scan\Verdinha\guerra dos corpos\66\Cap. 66- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines66 = [l.strip() for l in f if l.strip()]

p66_texts = []
for p in sorted(plan_66.keys()):
    for it in plan_66[p]:
        p66_texts.append(it['text'])

print(f"Cap 66: plan has {len(p66_texts)}, txt has {len(lines66)}")
for i in range(min(len(p66_texts), len(lines66))):
    # Normalize unicode quotes/ellipses for comparison
    t1 = p66_texts[i].replace('…', '...').replace('”', '"').replace('“', '"')
    t2 = lines66[i].replace('…', '...').replace('”', '"').replace('“', '"')
    if t1.lower() != t2.lower():
        print(f"Mismatch at index {i} (Page {i}):")
        print(f"  Plan: {p66_texts[i]}")
        print(f"  Txt:  {lines66[i]}")
        break
else:
    if len(p66_texts) < len(lines66):
        print(f"Remaining in txt: {lines66[len(p66_texts):]}")

print("\n=== CHECKING CAP 67 ===")
with open(r'E:\Scan\Verdinha\guerra dos corpos\67\Cap. 67- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines67 = [l.strip() for l in f if l.strip()]

p67_texts = []
for p in sorted(plan_67.keys()):
    for it in plan_67[p]:
        p67_texts.append(it['text'])

print(f"Cap 67: plan has {len(p67_texts)}, txt has {len(lines67)}")
for i in range(min(len(p67_texts), len(lines67))):
    t1 = p67_texts[i].replace('…', '...').replace('”', '"').replace('“', '"')
    t2 = lines67[i].replace('…', '...').replace('”', '"').replace('“', '"')
    if t1.lower() != t2.lower():
        print(f"Mismatch at index {i}:")
        print(f"  Plan: {p67_texts[i]}")
        print(f"  Txt:  {lines67[i]}")
        break
else:
    if len(p67_texts) < len(lines67):
        print(f"Remaining in txt: {lines67[len(p67_texts):]}")
