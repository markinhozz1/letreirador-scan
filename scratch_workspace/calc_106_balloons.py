from psd_tools import PSDImage
import numpy as np
import cv2

def get_balloon_centers(psd_path):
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
                'x': x + limpo.bbox[0],
                'y': y + limpo.bbox[1],
                'w': w,
                'h': h,
                'area': area
            })
    balloons.sort(key=lambda b: b['cy'])
    return balloons

print("=== 01.psd Balloons ===")
b1 = get_balloon_centers(r'E:\Scan\Verdinha\Eunuco\106\01.psd')
for i, b in enumerate(b1):
    print(f"  B{i+1}: Center=({b['cx']}, {b['cy']}), Size={b['w']}x{b['h']}, Bbox=({b['x']}, {b['y']}, {b['w']}, {b['h']})")

print("\n=== 02.psd Balloons ===")
b2 = get_balloon_centers(r'E:\Scan\Verdinha\Eunuco\106\02.psd')
for i, b in enumerate(b2):
    print(f"  B{i+1}: Center=({b['cx']}, {b['cy']}), Size={b['w']}x{b['h']}, Bbox=({b['x']}, {b['y']}, {b['w']}, {b['h']})")
