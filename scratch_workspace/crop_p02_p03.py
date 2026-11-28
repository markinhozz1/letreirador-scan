from PIL import Image
from psd_tools import PSDImage

psd2 = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\02.psd')
ed2 = [l for l in psd2 if 'editado' in l.name.lower()][0]
comp2 = ed2.composite()
comp2.crop((0, comp2.height - 3500, 800, comp2.height)).save(r'C:\Users\Mark\Desktop\p02_bottom.png')

psd3 = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\03.psd')
ed3 = [l for l in psd3 if 'editado' in l.name.lower()][0]
comp3 = ed3.composite()
comp3.crop((0, 0, 800, 3000)).save(r'C:\Users\Mark\Desktop\p03_top.png')

print("Saved p02_bottom and p03_top")
