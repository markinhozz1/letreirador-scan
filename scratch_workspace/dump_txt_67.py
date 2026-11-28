with open(r'E:\Scan\Verdinha\guerra dos corpos\67\Cap. 67- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines = [l.strip() for l in f if l.strip()]

for idx, l in enumerate(lines, 1):
    print(f"{idx:03d}: {l}")
