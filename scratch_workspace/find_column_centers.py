from PIL import Image
import numpy as np

# Load 01.psd editado
from psd_tools import PSDImage
psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
ed = [l for l in psd if 'editado' in l.name.lower()][0]
img = np.array(ed.composite().convert('RGB'))

# Let's inspect exact pixel positions of the balloon centers:
# Balloon 1: Top oval above master
# X is center of page ~ 430
# Let's find vertical bounds where Y is inside the balloon (around Y=2100)
# Look at column X=430
col = img[:, 430]
# Balloon 1:
# Let's search around Y=1900..2400 for white pixels
b1_y = np.where(np.all(col[1900:2400] > 240, axis=-1))[0] + 1900
print(f"B1 Y range: {b1_y[0]}..{b1_y[-1]}, Center Y = {(b1_y[0]+b1_y[-1])//2}")

# Balloon 2: Below master hands around Y=4300..4800
b2_y = np.where(np.all(col[4300:4800] > 240, axis=-1))[0] + 4300
print(f"B2 Y range: {b2_y[0]}..{b2_y[-1]}, Center Y = {(b2_y[0]+b2_y[-1])//2}")

# Balloon 3: Top spiky balloon around Y=6500..7100
b3_y = np.where(np.all(col[6500:7100] > 240, axis=-1))[0] + 6500
print(f"B3 Y range: {b3_y[0]}..{b3_y[-1]}, Center Y = {(b3_y[0]+b3_y[-1])//2}")

# Balloon 4: Mid spiky balloon around Y=7300..7900
b4_y = np.where(np.all(col[7300:7900] > 240, axis=-1))[0] + 7300
print(f"B4 Y range: {b4_y[0]}..{b4_y[-1]}, Center Y = {(b4_y[0]+b4_y[-1])//2}")

# Balloon 5: Lower spiky balloon around Y=8300..8800
b5_y = np.where(np.all(col[8300:8800] > 240, axis=-1))[0] + 8300
print(f"B5 Y range: {b5_y[0]}..{b5_y[-1]}, Center Y = {(b5_y[0]+b5_y[-1])//2}")

# Balloon 6: Crying face spiky balloon around Y=9300..9800
b6_y = np.where(np.all(col[9300:9800] > 240, axis=-1))[0] + 9300
print(f"B6 Y range: {b6_y[0]}..{b6_y[-1]}, Center Y = {(b6_y[0]+b6_y[-1])//2}")
