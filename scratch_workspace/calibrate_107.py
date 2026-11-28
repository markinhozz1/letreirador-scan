import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage
import os

folder = r'E:\Scan\Verdinha\Eunuco\107\psd_limpos'

def detect_clean_balloons(psd_name):
    psd_path = os.path.join(folder, psd_name)
    psd = PSDImage.open(psd_path)
    ed = [l for l in psd if 'editado' in l.name.lower()][0]
    img = np.array(ed.composite().convert('RGB'))
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    
    # White threshold
    white = (gray > 235).astype(np.uint8)
    # Morph close small gaps
    white_closed = cv2.morphologyEx(white, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    
    cnts, _ = cv2.findContours(white_closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    balloons = []
    # Only skip the actual warning banner at the very top of 01.psd (y < 1500)
    # The first real balloon in 01.psd is at y ~ 1930
    min_y = 1600 if psd_name == '01.psd' else 0
    
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        
        if y < min_y:
            continue
            
        # Reject background / outer margin stripes:
        # A balloon does not touch the page border unless it's a massive bleed
        # If it touches x <= 5 or x+w >= 795 and is very tall or very narrow, reject!
        if (x <= 5 or (x + w) >= 795) and (h > 450 or w < 300):
            continue
            
        # Minimum bubble dimension
        if w >= 110 and h >= 70 and area >= 8000:
            # Check aspect ratio
            ratio = h / w
            if 0.35 <= ratio <= 3.2:
                # If it's a tall connected double balloon (h > 500 and area > 100000),
                # split it into top half and bottom half!
                if h >= 550 and ratio >= 1.4:
                    # Double balloon!
                    h_half = h // 2
                    balloons.append({
                        'cx': x + w // 2,
                        'cy': y + h_half // 2,
                        'bw': w,
                        'bh': h_half,
                        'x': x,
                        'y': y,
                        'w': w,
                        'h': h_half
                    })
                    balloons.append({
                        'cx': x + w // 2,
                        'cy': y + h_half + h_half // 2,
                        'bw': w,
                        'bh': h_half,
                        'x': x,
                        'y': y + h_half,
                        'w': w,
                        'h': h_half
                    })
                else:
                    M = cv2.moments(c)
                    if M['m00'] != 0:
                        cx = int(M['m10'] / M['m00'])
                        cy = int(M['m01'] / M['m00'])
                    else:
                        cx = x + w // 2
                        cy = y + h // 2
                    balloons.append({
                        'cx': cx,
                        'cy': cy,
                        'bw': w,
                        'bh': h,
                        'x': x,
                        'y': y,
                        'w': w,
                        'h': h
                    })
                    
    # Sort reading order: strictly top to bottom
    balloons.sort(key=lambda b: (round(b['cy'] / 140), b['cx']))
    return balloons

print("Calibrating balloon detection across 107...")
for i in range(1, 4):
    name = f'{i:02d}.psd'
    blist = detect_clean_balloons(name)
    print(f'{name}: {len(blist)} balloons detected')
    for idx, b in enumerate(blist):
        print(f'   B{idx+1}: Center=({b["cx"]}, {b["cy"]}), Size={b["bw"]}x{b["bh"]}')
