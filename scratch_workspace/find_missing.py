import json

# Cap 66
with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\guerra_66\plan_66.json') as f:
    plan66 = json.load(f)

with open(r'E:\Scan\Verdinha\guerra dos corpos\66\Cap. 66- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines66 = [l.strip() for l in f if l.strip()]

plan66_texts = []
for p in range(1, 11):
    for item in plan66[str(p)]:
        plan66_texts.append(item['text'])

print(f"Plan 66 has {len(plan66_texts)} items vs {len(lines66)} txt lines")
if len(plan66_texts) != len(lines66):
    for i in range(min(len(plan66_texts), len(lines66))):
        if plan66_texts[i] != lines66[i]:
            print(f"Diff at index {i}:")
            print(f"  Plan: {plan66_texts[i]}")
            print(f"  Txt:  {lines66[i]}")
            break
    if len(plan66_texts) < len(lines66):
        print("Missing at end:")
        for j in range(len(plan66_texts), len(lines66)):
            print(f"  Index {j}: {lines66[j]}")

# Cap 67
with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\guerra_67\plan_67.json') as f:
    plan67 = json.load(f)

with open(r'E:\Scan\Verdinha\guerra dos corpos\67\Cap. 67- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines67 = [l.strip() for l in f if l.strip()]

plan67_texts = []
for p in range(1, 11):
    for item in plan67[str(p)]:
        plan67_texts.append(item['text'])

print(f"\nPlan 67 has {len(plan67_texts)} items vs {len(lines67)} txt lines")
if len(plan67_texts) != len(lines67):
    for i in range(min(len(plan67_texts), len(lines67))):
        if plan67_texts[i] != lines67[i]:
            print(f"Diff at index {i}:")
            print(f"  Plan: {plan67_texts[i]}")
            print(f"  Txt:  {lines67[i]}")
            break
    if len(plan67_texts) < len(lines67):
        print("Missing at end or in pages:")
        print(f"Plan len: {len(plan67_texts)}, Txt len: {len(lines67)}")
