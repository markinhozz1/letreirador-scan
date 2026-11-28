from psd_tools import PSDImage
from PIL import Image

psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\01.psd')
ed = [l for l in psd if 'editado' in l.name.lower()][0]
comp = ed.composite()

# Save 3 sections of 01.psd
comp.crop((0, 1500, 800, 5000)).save(r'C:\Users\Mark\Desktop\p01_sec1.png')
comp.crop((0, 5000, 800, 9000)).save(r'C:\Users\Mark\Desktop\p01_sec2.png')
comp.crop((0, 9000, 800, 13310)).save(r'C:\Users\Mark\Desktop\p01_sec3.png')
print("Saved 3 sections of 01.psd")
