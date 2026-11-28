import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
ed = [l for l in psd if 'editado' in l.name.lower()][0]
img = np.array(ed.composite().convert('RGB'))

# Precise balloon coordinates for 01.psd
balloons_01 = [
    # 1. Top bubble above Master
    {"cx": 435, "cy": 2160, "bw": 460, "bh": 360, "font": "Bang-Zoom!-Regular", "fsize": 36},
    # 2. Bubble below Master's hands
    {"cx": 430, "cy": 4590, "bw": 520, "bh": 380, "font": "Bang-Zoom!-Regular", "fsize": 35},
    # 3. Sobin top-left spike
    {"cx": 375, "cy": 6340, "bw": 420, "bh": 340, "font": "Bang-Zoom!-Italic", "fsize": 33},
    # 4. Sobin mid-right spike
    {"cx": 525, "cy": 6800, "bw": 450, "bh": 360, "font": "Bang-Zoom!-Italic", "fsize": 32},
    # 5. Sobin lower-right spike
    {"cx": 510, "cy": 7650, "bw": 460, "bh": 380, "font": "Bang-Zoom!-Italic", "fsize": 33},
    # 6. Sobin lower-left spike
    {"cx": 290, "cy": 8150, "bw": 440, "bh": 350, "font": "Bang-Zoom!-Italic", "fsize": 31},
    # 7. Sobin crying face bottom spike
    {"cx": 430, "cy": 8920, "bw": 500, "bh": 380, "font": "Bang-Zoom!-Italic", "fsize": 33},
    # 8. Master cloud top bubble above blushing Sobin
    {"cx": 420, "cy": 9560, "bw": 450, "bh": 280, "font": "Bang-Zoom!-Regular", "fsize": 36},
    # 9. Master cloud bottom bubble above blushing Sobin
    {"cx": 430, "cy": 10020, "bw": 540, "bh": 360, "font": "Bang-Zoom!-Regular", "fsize": 35},
    # 10. Master second cloud top bubble
    {"cx": 410, "cy": 11380, "bw": 480, "bh": 300, "font": "Bang-Zoom!-Regular", "fsize": 34},
    # 11. Master second cloud bottom bubble
    {"cx": 425, "cy": 11920, "bw": 520, "bh": 360, "font": "Bang-Zoom!-Regular", "fsize": 35}
]

# Texts for 01.psd
texts_01 = [
    "Mesmo que fosse qualquer outra pessoa…",
    "Você não precisa mentir na frente de mim, a sua mestra.",
    "Achei que tivesse escondido bem até agora…\rComo a mestra descobriu sobre os meus sentimentos?",
    "Se as pessoas descobrirem que mestra e discípula\rtão apaixonadas pelo mesmo homem…\rAs pessoas pelo mundo todo vão apontar o dedo pra nós.",
    "Não me importo comigo,\rmas e quanto à reputação do\rLee Cheolsu e da mestra…?",
    "Meus sentimentos por ele? Não, não é isso.\rEu, sua discípula…\rEu disse aquilo de propósito porque não queria\rreconhecer o jovem mestre Lee como parceiro\rda mestra e servi-lo como tal.",
    "Mas agora que a mestra e o jovem mestre Lee…\rConfirmaram seus sentimentos um pelo outro…\rEu…",
    "Não sei quanto aos outros…",
    "Mas você não precisa mentir\rna frente da sua mestra, Sobin.",
    "Quando o nosso benfeitor salvou a Seita Hengshan…\rVocê tava lá naquele exato momento também…",
    "Então talvez esse fosse\rum resultado inevitável."
]

# Draw preview
canvas = img.copy()
for idx, (b, t) in enumerate(zip(balloons_01, texts_01)):
    cx, cy = b['cx'], b['cy']
    bw, bh = b['bw'], b['bh']
    cv2.circle(canvas, (cx, cy), 15, (0, 0, 255), -1)
    cv2.putText(canvas, str(idx+1), (cx-10, cy+10), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
    cv2.rectangle(canvas, (cx - bw//2, cy - bh//2), (cx + bw//2, cy + bh//2), (0, 255, 0), 3)

# Save preview sections
Image.fromarray(canvas[1500:5000]).save(r'C:\Users\Mark\Desktop\test_map_01_sec1.png')
Image.fromarray(canvas[5000:9200]).save(r'C:\Users\Mark\Desktop\test_map_01_sec2.png')
Image.fromarray(canvas[9200:13000]).save(r'C:\Users\Mark\Desktop\test_map_01_sec3.png')
print("Saved 3 mapped preview sections for 01.psd")
