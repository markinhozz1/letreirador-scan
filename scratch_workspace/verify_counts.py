import re

with open(r'E:\Scan\Verdinha\guerra dos corpos\66\Cap. 66- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines66 = [l.strip() for l in f if l.strip()]

with open(r'E:\Scan\Verdinha\guerra dos corpos\66\letreirar_66.jsx', encoding='utf-8') as f:
    content66 = f.read()

matches66 = re.findall(r'addText\(doc, "(.*?)", "(.*?)", (\d+), (\d+), (\d+), (\d+), (\d+), (\d+), (\d+), (\d+), (true|false), (true|false)\);', content66)

print(f'Cap 66: {len(lines66)} txt lines, {len(matches66)} JSX addText calls')

with open(r'E:\Scan\Verdinha\guerra dos corpos\67\Cap. 67- Mysphinx.txt', encoding='utf-8-sig') as f:
    lines67 = [l.strip() for l in f if l.strip()]

with open(r'E:\Scan\Verdinha\guerra dos corpos\67\letreirar_67.jsx', encoding='utf-8') as f:
    content67 = f.read()

matches67 = re.findall(r'addText\(doc, "(.*?)", "(.*?)", (\d+), (\d+), (\d+), (\d+), (\d+), (\d+), (\d+), (\d+), (true|false), (true|false)\);', content67)

print(f'Cap 67: {len(lines67)} txt lines, {len(matches67)} JSX addText calls')
