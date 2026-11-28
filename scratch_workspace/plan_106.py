import os
import json
import cv2
import numpy as np
from psd_tools import PSDImage

def wrap_balloon_text(text, max_chars_middle=22):
    """
    Harmonic balloon wrap algorithm (diamond/ellipse shape).
    """
    words = text.strip().split()
    if not words:
        return ""
    if len(words) <= 3 and len(text) < max_chars_middle:
        return text

    total_chars = sum(len(w) for w in words) + len(words) - 1
    target_lines = max(2, round(total_chars / (max_chars_middle * 0.75)))
    
    coeffs = []
    for i in range(target_lines):
        y = -0.85 + (1.7 * (i + 0.5) / target_lines)
        w_factor = max(0.45, (1.0 - y * y) ** 0.5)
        coeffs.append(w_factor)
    
    from itertools import combinations
    n_words = len(words)
    best_lines = None
    min_penalty = float('inf')

    def evaluate(split_indices):
        lines = []
        last = 0
        for idx in split_indices:
            lines.append(" ".join(words[last:idx]))
            last = idx
        lines.append(" ".join(words[last:]))
        
        penalty = 0
        max_len = max(len(l) for l in lines)
        if max_len > max_chars_middle * 1.3:
            penalty += 1000 * (max_len - max_chars_middle)
            
        for i, line in enumerate(lines):
            expected_ratio = coeffs[i] / max(coeffs)
            actual_ratio = len(line) / max(1, max_len)
            diff = (actual_ratio - expected_ratio)
            penalty += diff * diff * 50
            if len(line.split()) == 1 and len(words) > 4:
                penalty += 150
            last_w = line.split()[-1].lower()
            if last_w in ['o', 'a', 'os', 'as', 'um', 'uma', 'de', 'do', 'da', 'dos', 'das', 'em', 'no', 'na', 'nos', 'nas', 'com', 'por', 'pra', 'pro', 'e', 'que', 'se']:
                penalty += 40
        return penalty, lines

    if n_words - 1 >= target_lines - 1:
        for cuts in combinations(range(1, n_words), target_lines - 1):
            p, lines = evaluate(cuts)
            if p < min_penalty:
                min_penalty = p
                best_lines = lines
    
    if not best_lines:
        return text
    return "\r".join(best_lines)

def detect_balloons(psd_path):
    psd = PSDImage.open(psd_path)
    limpo = [l for l in psd if l.name.lower() == 'limpo'][0]
    arr = np.array(limpo.composite())
    alpha = (arr[:, :, 3] > 0).astype(np.uint8) * 255
    
    contours, _ = cv2.findContours(alpha, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        area = cv2.contourArea(cnt)
        if area >= 3000 and w >= 50 and h >= 30:
            M = cv2.moments(cnt)
            if M['m00'] != 0:
                cx = int(M['m10'] / M['m00']) + limpo.bbox[0]
                cy = int(M['m01'] / M['m00']) + limpo.bbox[1]
            else:
                cx = x + w // 2 + limpo.bbox[0]
                cy = y + h // 2 + limpo.bbox[1]
            balloons.append({
                'cx': cx,
                'cy': cy,
                'w': w,
                'h': h,
                'area': area
            })
    balloons.sort(key=lambda b: b['cy'])
    return balloons

# Texts for 01 and 02
texts_01 = [
    "Hã?",
    "Alguém tá saindo às pressas do anexo.",
    "É a Sobin?",
    "Sobin…",
    "No passado, a Sobin confessou seus sentimentos pelo meu lorde.",
    "Na época, parecia que ela achava que tava fazendo aquilo por mim…",
    "Mas eu sabia.",
    "A Sobin também tinha sentimentos pelo meu lorde."
]

texts_02 = [
    "Benfeitor, sinto muito, mas…",
    "Poderia pedir que você cuide da minha discípula?",
    "Não seria melhor se a Sênior Imperatriz da Espada fosse no meu lugar?",
    "Não. Se eu for até minha discípula agora, só vai piorar as coisas.",
    "Nesse momento…",
    "Ela precisa de você, benfeitor.",
    "Entendi.",
    "Então, com licença por um momento.",
    "Tô sendo castigada…?",
    "Quando foi que meus sentimentos pelo Lee Cheolsu…",
    "Ficaram tão profundos?"
]

b_01 = detect_balloons(r'E:\Scan\Verdinha\Eunuco\106\01.psd')
b_02 = detect_balloons(r'E:\Scan\Verdinha\Eunuco\106\02.psd')

plan = [
    {'file': '01.psd', 'path': r'E:\Scan\Verdinha\Eunuco\106\01.psd', 'items': []},
    {'file': '02.psd', 'path': r'E:\Scan\Verdinha\Eunuco\106\02.psd', 'items': []}
]

for idx, (t, b) in enumerate(zip(texts_01, b_01)):
    # max chars based on width
    max_c = max(16, min(28, int(b['w'] / 20)))
    wrapped = wrap_balloon_text(t, max_chars_middle=max_c)
    # Check if thought
    is_thought = idx in [4, 5, 6, 7] # Monólogo interno da Imperatriz
    plan[0]['items'].append({
        'raw_text': t,
        'wrapped': wrapped,
        'cx': b['cx'],
        'cy': b['cy'],
        'font': 'Bang-Zoom!-Italic' if is_thought else 'Bang-Zoom!-Regular',
        'size': 12
    })

for idx, (t, b) in enumerate(zip(texts_02, b_02)):
    max_c = max(16, min(28, int(b['w'] / 20)))
    wrapped = wrap_balloon_text(t, max_chars_middle=max_c)
    is_thought = idx in [8, 9, 10] # Pensamento da Sobin
    plan[1]['items'].append({
        'raw_text': t,
        'wrapped': wrapped,
        'cx': b['cx'],
        'cy': b['cy'],
        'font': 'Bang-Zoom!-Italic' if is_thought else 'Bang-Zoom!-Regular',
        'size': 12
    })

print("Plan prepared successfully!")
for p in plan:
    print(f"=== {p['file']} ({len(p['items'])} texts) ===")
    for item in p['items']:
        preview = item['wrapped'].replace('\r', ' / ')
        print(f"  Center=({item['cx']}, {item['cy']}) [{item['font']}] -> {preview}")

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\plan_106.json', 'w', encoding='utf-8') as f:
    json.dump(plan, f, ensure_ascii=False, indent=2)
