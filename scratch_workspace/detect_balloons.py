import cv2
import numpy as np
from psd_tools import PSDImage

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\105\01.psd')
# Hide text layers to see the clean page
for l in psd.descendants():
    if l.kind == 'type':
        l.visible = False

comp = psd.composite()
img_np = np.array(comp.convert('RGB'))
gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)

# Invert threshold: white areas (> 240) become foreground (255)
_, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY)

# Find contours
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

balloons = []
h_img, w_img = gray.shape
for cnt in contours:
    x, y, w, h = cv2.boundingRect(cnt)
    area = cv2.contourArea(cnt)
    # Filter conditions for a text balloon:
    # w >= 80, h >= 50, not spanning full width (> 780), area >= 6000
    if w >= 70 and h >= 40 and w < 780 and area >= 5000:
        M = cv2.moments(cnt)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
        else:
            cx = x + w // 2
            cy = y + h // 2
        balloons.append({'bbox': (x, y, w, h), 'cx': cx, 'cy': cy, 'area': area})

balloons.sort(key=lambda b: b['cy'])

print(f"Total balloons detected by OpenCV: {len(balloons)}")
for i, b in enumerate(balloons):
    print(f"  Detected Balloon {i+1}: Center=({b['cx']}, {b['cy']}), Size={b['bbox'][2]}x{b['bbox'][3]}, Bbox={b['bbox']}")

print("\nActual Text Layers placed by user:")
actual_texts = []
for l in psd.descendants():
    if l.kind == 'type':
        actual_texts.append((l.bbox, l.text.replace('\r', ' ')))
actual_texts.sort(key=lambda x: x[0][1])
for i, (bbox, txt) in enumerate(actual_texts):
    cx = (bbox[0] + bbox[2]) // 2
    cy = (bbox[1] + bbox[3]) // 2
    print(f"  Actual Text {i+1}: Center=({cx}, {cy}), Bbox={bbox} -> {txt[:35]}...")
