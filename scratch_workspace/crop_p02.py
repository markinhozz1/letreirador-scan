from psd_tools import PSDImage
psd = PSDImage.open(r'E:\Scan\Verdinha\Eunuco\107\psd_limpos\02.psd')
ed = [l for l in psd if 'editado' in l.name.lower()][0]
comp = ed.composite()
comp.crop((0, 0, 800, 3000)).save(r'C:\Users\Mark\Desktop\p02_top.png')
print("Saved p02_top.png")
