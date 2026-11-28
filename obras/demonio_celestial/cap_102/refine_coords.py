import numpy as np
from psd_tools import PSDImage

def find_white_blobs(page_num, y_start, y_end):
    psd_path = rf'E:\Scan\Verdinha\Demonio celestial\102\psd_limpos\{page_num:02d}.psd'
    psd = PSDImage.open(psd_path)
    ed = np.array(psd[1].composite().convert('RGB'))[y_start:y_end, :]
    white = (ed[:, :, 0] > 240) & (ed[:, :, 1] > 240) & (ed[:, :, 2] > 240)
    import scipy.ndimage as ndi
    labels, num = ndi.label(white)
    print(f"P{page_num:02d} Y={y_start}..{y_end}: found {num} blobs")
    for lbl in range(1, num + 1):
        rows, cols = np.where(labels == lbl)
        if len(rows) > 500:
            y1, y2 = y_start + rows.min(), y_start + rows.max()
            x1, x2 = cols.min(), cols.max()
            print(f"   Blob {lbl}: Y={y1}..{y2} (H={y2-y1}), X={x1}..{x2} (W={x2-x1}), Center=({(x1+x2)//2}, {(y1+y2)//2})")

print("Checking P05...")
find_white_blobs(5, 1000, 4500)
print("\nChecking P08...")
find_white_blobs(8, 1000, 7500)
print("\nChecking P15...")
find_white_blobs(15, 1000, 7000)
