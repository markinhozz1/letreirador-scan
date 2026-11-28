import re
import struct

with open(r'E:\Scan\Tpl\Guerra dos corpos.tpl', 'rb') as f:
    data = f.read()

out_lines = []

for i in range(1, 12):
    pattern = f'{i}.'.encode('utf-16le')
    pos = 0
    while True:
        idx = data.find(pattern, pos)
        if idx == -1:
            break
        end_title = data.find(b'\x00\x00\x00', idx)
        title = data[idx:end_title+1].decode('utf-16le', errors='ignore').strip()
        block = data[idx:idx+5000]
        
        ps_name = ''
        ps_idx = block.find(b'fontPostScriptNameTEXT')
        if ps_idx != -1:
            length = struct.unpack('>I', block[ps_idx+22:ps_idx+26])[0]
            raw_s = block[ps_idx+26 : ps_idx+26 + (length * 2)]
            ps_name = raw_s.decode('utf-16be', errors='ignore').strip('\x00')
                
        # Color search in textStyle
        ts_idx = block.find(b'textStyleObjc')
        col = [0, 0, 0]
        size_val = None
        trk_val = 0
        if ts_idx != -1:
            ts_block = block[ts_idx:ts_idx+1500]
            s_idx = ts_block.find(b'sizeUntF#Pxl')
            if s_idx != -1:
                size_val = round(struct.unpack('>d', ts_block[s_idx+12:s_idx+20])[0], 1)
            t_idx = ts_block.find(b'trackinglong')
            if t_idx != -1:
                trk_val = struct.unpack('>i', ts_block[t_idx+12:t_idx+16])[0]
            r_idx = ts_block.find(b'Rd  doub')
            g_idx = ts_block.find(b'Grn doub')
            b_idx = ts_block.find(b'Bl  doub')
            if r_idx != -1 and g_idx != -1 and b_idx != -1:
                col[0] = int(struct.unpack('>d', ts_block[r_idx+8:r_idx+16])[0])
                col[1] = int(struct.unpack('>d', ts_block[g_idx+8:g_idx+16])[0])
                col[2] = int(struct.unpack('>d', ts_block[b_idx+8:b_idx+16])[0])
                
        out_lines.append(f'{title} | Font="{ps_name}" | Size={size_val} | Trk={trk_val} | Color={col}')
        break

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\guerra_presets.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out_lines))

print('Saved guerra presets details.')
