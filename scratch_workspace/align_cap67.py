with open(r'E:\Scan\Verdinha\guerra dos corpos\67\Cap. 67- Mysphinx.txt', encoding='utf-8-sig') as f:
    txt_lines = [l.strip() for l in f if l.strip()]

from generate_guerra_67 import plan_67

plan_lines = []
for p in sorted(plan_67.keys()):
    for it in plan_67[p]:
        plan_lines.append((p, it['text']))

print(f"Txt total: {len(txt_lines)}, Plan total: {len(plan_lines)}")

# Let's inspect differences
import difflib
s = difflib.SequenceMatcher(None, [t.lower() for t in txt_lines], [p[1].lower() for p in plan_lines])
for tag, i1, i2, j1, j2 in s.get_opcodes():
    if tag != 'equal':
        print(f"\nOp: {tag}")
        print(f"  Txt [{i1}:{i2}]:")
        for k in range(i1, i2):
            print(f"    txt {k+1:03d}: {repr(txt_lines[k])}")
        print(f"  Plan [{j1}:{j2}]:")
        for k in range(j1, j2):
            print(f"    plan (P{plan_lines[k][0]}): {repr(plan_lines[k][1])}")
