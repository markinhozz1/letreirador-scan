import os
import cv2
import numpy as np
from psd_tools import PSDImage

folder = r'E:\Scan\Verdinha\Eunuco\108\psd_limpos'

with open(os.path.join(folder, 'Cap 108 - Lockard.txt'), 'r', encoding='utf-8-sig') as f:
    text = f.read()

paras = [p.strip().replace('\n', ' ') for p in text.split('\n\n') if p.strip()]
print('Total speech paragraphs:', len(paras))

# Let's see the texts at boundaries of pages or look at diff clusters
# In 01.psd, we have 12 detected balloons
print('First 15 paragraphs:')
for i in range(15):
    print(f'[{i+1}] {paras[i][:45]}...')
