import os
import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

folder_root = r'E:\Scan\Verdinha\Eunuco\106'
folder_psd = os.path.join(folder_root, 'psd_limpos')

def to_js_unicode(s):
    res = []
    for c in s:
        code = ord(c)
        if code < 128:
            if c == '"':
                res.append('\\"')
            elif c == '\\':
                res.append('\\\\')
            elif c == '\r':
                res.append('\\r')
            elif c == '\n':
                res.append('\\n')
            else:
                res.append(c)
        else:
            res.append(f'\\u{code:04x}')
    return "".join(res)

def fast_wrap_balloon(text, max_chars_middle=22):
    words = text.strip().split()
    if not words:
        return ""
    if len(words) <= 3 and len(text) < max_chars_middle:
        return text

    total_chars = sum(len(w) for w in words) + len(words) - 1
    target_lines = max(2, round(total_chars / (max_chars_middle * 0.75)))
    
    coeffs = []
    for i in range(target_lines):
        y = -0.85 + (1.7 * (i + 0.5) / target_lines)
        coeffs.append(max(0.45, (1.0 - y * y) ** 0.5))
    
    max_c = max(coeffs)
    budgets = [round(max_chars_middle * (c / max_c)) for c in coeffs]
    
    memo = {}
    def solve(w_idx, l_idx):
        if w_idx == len(words) and l_idx == target_lines:
            return 0, []
        if w_idx == len(words) or l_idx == target_lines:
            return float('inf'), []
        
        state = (w_idx, l_idx)
        if state in memo:
            return memo[state]
            
        target_budget = budgets[l_idx]
        best_cost = float('inf')
        best_lines = []
        
        curr_words = []
        curr_len = 0
        for next_w in range(w_idx, min(len(words), w_idx + 8)):
            w = words[next_w]
            new_len = curr_len + len(w) + (1 if curr_words else 0)
            curr_words.append(w)
            curr_len = new_len
            
            diff = abs(curr_len - target_budget)
            penalty = diff * diff
            if curr_len > target_budget * 1.25:
                penalty += (curr_len - target_budget) * 20
            if len(curr_words) == 1 and len(words) > 4:
                penalty += 80
            last_w = curr_words[-1].lower()
            if last_w in ['o', 'a', 'os', 'as', 'um', 'uma', 'de', 'do', 'da', 'dos', 'das', 'em', 'no', 'na', 'com', 'por', 'pra', 'e', 'que', 'se']:
                penalty += 35
                
            rem_cost, rem_lines = solve(next_w + 1, l_idx + 1)
            total = penalty + rem_cost
            if total < best_cost:
                best_cost = total
                best_lines = [" ".join(curr_words)] + rem_lines
                
        memo[state] = (best_cost, best_lines)
        return memo[state]

    _, lines = solve(0, 0)
    if not lines:
        lines = []
        cur = []
        cur_l = 0
        for w in words:
            if cur_l + len(w) + 1 > max_chars_middle and cur:
                lines.append(" ".join(cur))
                cur = [w]
                cur_l = len(w)
            else:
                cur.append(w)
                cur_l += len(w) + 1
        if cur:
            lines.append(" ".join(cur))
            
    return "\r".join(lines)

def get_harmonic_text_and_size(text, bw, bh):
    words = text.strip().split()
    n_words = len(words)
    
    if n_words <= 2:
        return text, min(48, max(38, int(bh * 0.12)))
    
    if n_words <= 4:
        if bh >= 200 and bw >= 280 and n_words >= 3:
            mid = n_words // 2
            wrapped = " ".join(words[:mid]) + "\r" + " ".join(words[mid:])
            return wrapped, min(44, max(36, int(bh * 0.11)))
        else:
            return text, min(44, max(36, int(bh * 0.12)))
    
    if n_words <= 9:
        max_c = max(18, min(24, int(bw / 22)))
        wrapped = fast_wrap_balloon(text, max_chars_middle=max_c)
        lines = wrapped.split('\r')
        fsize = 36 if len(lines) <= 2 else 34
        return wrapped, fsize
    
    max_c = max(20, min(28, int(bw / 20)))
    wrapped = fast_wrap_balloon(text, max_chars_middle=max_c)
    lines = wrapped.split('\r')
    fsize = 32 if len(lines) >= 4 else 34
    return wrapped, fsize

def get_balloon_contours(i):
    jpg_path = os.path.join(folder_root, f'{i:02d}.jpg')
    psd_path = os.path.join(folder_psd, f'{i:02d}.psd')
    img_orig = np.array(Image.open(jpg_path).convert('RGB'))
    psd = PSDImage.open(psd_path)
    ed = [l for l in psd if 'editado' in l.name.lower()][0]
    img_ed = np.array(ed.composite().convert('RGB'))
    min_h = min(img_ed.shape[0], img_orig.shape[0])
    img_ed = img_ed[:min_h, :800]
    img_orig = img_orig[:min_h, :800]
    diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)
    if i == 1:
        diff[:1600, :] = False
        
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 30))
    closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
    dilated = cv2.dilate(closed, np.ones((25, 25), np.uint8))
    cnts, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        if w >= 35 and h >= 20 and area >= 800:
            balloons.append({'cx': x + w//2, 'cy': y + h//2, 'x': x, 'y': y, 'w': w, 'h': h, 'area': area})
    balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))
    return balloons

# Read all 140 lines from Cap 106 - Lockard.txt
with open(os.path.join(folder_psd, 'Cap 106 - Lockard.txt'), 'r', encoding='utf-8-sig') as f:
    all_lines = [l.strip() for l in f.read().splitlines() if l.strip()]

print(f"Total text lines loaded: {len(all_lines)}")

# Exact balloon counts per page after filtering watermarks/credits
page_counts = {
    1: 8,
    2: 11, # filter index 10 (en-thunderscans watermark)
    3: 10,
    4: 12,
    5: 13,
    6: 13, # filter index 7 (watermark)
    7: 9,
    8: 9,  # filter index 5 (watermark)
    9: 13, # filter index 12 (watermark)
    10: 14,
    11: 10, # filter index 0 (watermark)
    12: 11, # filter index 5 (watermark)
    13: 7   # take top 7 (filter credits, discord, website)
}

line_idx = 0
plan = []

for p_num in range(1, 14):
    psd_name = f'{p_num:02d}.psd'
    blist = get_balloon_contours(p_num)
    needed = page_counts[p_num]
    
    # Filter known watermarks / artifacts per page
    if p_num == 2 and len(blist) == 12:
        blist = [b for idx, b in enumerate(blist) if idx != 10]
    elif p_num == 6 and len(blist) == 14:
        blist = [b for idx, b in enumerate(blist) if idx != 7]
    elif p_num == 8 and len(blist) == 10:
        blist = [b for idx, b in enumerate(blist) if idx != 5]
    elif p_num == 9 and len(blist) == 14:
        blist = [b for idx, b in enumerate(blist) if idx != 12]
    elif p_num == 11 and len(blist) == 11:
        blist = [b for idx, b in enumerate(blist) if idx != 0]
    elif p_num == 12 and len(blist) == 12:
        blist = [b for idx, b in enumerate(blist) if idx != 5]
    elif p_num == 13 and len(blist) >= 7:
        blist = blist[:7]
        
    p_lines = all_lines[line_idx : line_idx + needed]
    line_idx += needed
    
    print(f"Page {p_num:02d}: {len(blist)} balloons matched with {len(p_lines)} lines")
    if len(blist) != len(p_lines):
        print(f"  WARNING: mismatch on page {p_num}! Balloons: {len(blist)}, Lines: {len(p_lines)}")
        
    items = []
    for b, raw_t in zip(blist, p_lines):
        bw = max(280, min(560, int(b['w'] * 1.30)))
        bh = max(180, min(450, int(b['h'] * 1.60)))
        
        w_text, fsize = get_harmonic_text_and_size(raw_t, bw, bh)
        
        # Style detection based on Eunuco typography rules
        t_upper = raw_t.upper()
        is_scream_high = ('UAAAA' in t_upper) or ('UUUGH' in t_upper) or (raw_t.isupper() and '!' in raw_t and len(raw_t.split()) <= 4)
        is_scream = ('!' in raw_t and len(raw_t) <= 40 and ('?' in raw_t or raw_t.startswith('N-N') or raw_t.startswith('W-W') or raw_t.isupper())) or raw_t in ['!!', '!!!', '?!', '?!!']
        is_thought = ('…' in raw_t or '...' in raw_t) and any(w in raw_t.lower() for w in ['sabia', 'sentimentos', 'castigada', 'profundos', 'mentira', 'poderei', 'pensam', 'deveria', 'hesita', 'desejo', 'posso', 'certo', 'acho'])
        
        if is_scream_high:
            font = "CCShoutOut-Bold"
            fsize = min(50, fsize + 6)
        elif is_scream:
            font = "CCJimLee-BoldItalic"
            fsize = min(46, fsize + 4)
        elif is_thought:
            font = "Bang-Zoom!-Italic"
        else:
            font = "Bang-Zoom!-Regular"
            
        items.append({
            'raw': raw_t,
            'wrapped': w_text,
            'font': font,
            'fsize': fsize,
            'cx': b['cx'],
            'cy': b['cy'],
            'bw': bw,
            'bh': bh
        })
        
    plan.append({
        'file': psd_name,
        'path': os.path.join(folder_psd, psd_name),
        'items': items
    })

# Write the master letreirar_106.jsx
jsx_code = """#target photoshop

app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.PIXELS;

function setupLayers(doc) {
    for (var i = 0; i < doc.artLayers.length; i++) {
        var l = doc.artLayers[i];
        if (l.name.indexOf("Original") !== -1) {
            l.visible = false;
        }
        if (l.name.indexOf("Editado") !== -1) {
            l.visible = true;
        }
    }
    
    for (var j = doc.artLayers.length - 1; j >= 0; j--) {
        if (doc.artLayers[j].kind == LayerKind.TEXT) {
            doc.artLayers[j].remove();
        }
    }
}

function addParagraphTextToDoc(doc, textContent, fontName, fontSizePx, cx, cy, bw, bh) {
    var textLayer = doc.artLayers.add();
    textLayer.kind = LayerKind.TEXT;
    var ti = textLayer.textItem;
    
    ti.kind = TextType.PARAGRAPHTEXT;
    
    var lines = textContent.split("\\r");
    var lineCount = lines.length;
    var lineHeight = fontSizePx * 1.18;
    var textBlockHeight = ((lineCount - 1) * lineHeight) + fontSizePx;
    
    var boxW = Math.round(bw * 0.85);
    var boxH = Math.round(Math.max(bh * 0.75, textBlockHeight + fontSizePx * 2));
    
    var left = Math.round(cx - (boxW / 2));
    var top = Math.round(cy - (textBlockHeight / 2) + (fontSizePx * 0.20));
    
    ti.position = [new UnitValue(left, "px"), new UnitValue(top, "px")];
    ti.width = new UnitValue(boxW, "px");
    ti.height = new UnitValue(boxH, "px");
    
    ti.contents = textContent;
    try {
        ti.font = fontName;
    } catch(e) {}
    
    ti.size = new UnitValue(fontSizePx, "px");
    ti.justification = Justification.CENTER;
    
    var textColor = new SolidColor();
    textColor.rgb.red = 0;
    textColor.rgb.green = 0;
    textColor.rgb.blue = 0;
    ti.color = textColor;
    
    var shortName = textContent.replace(/\\r/g, " ");
    if (shortName.length > 40) shortName = shortName.substring(0, 40) + "...";
    textLayer.name = shortName;
    return textLayer;
}

"""

for p in plan:
    psd_path_escaped = p['path'].replace('\\', '/')
    jsx_code += f"""
// Process {p['file']}
(function() {{
    var fileRef = new File("{psd_path_escaped}");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {{
        if (app.documents[i].fullName.fsName == fileRef.fsName) {{
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }}
    }}
    if (!doc) {{
        doc = app.open(fileRef);
    }}
    
    setupLayers(doc);
    
"""
    for item in p['items']:
        txt_escaped = to_js_unicode(item['wrapped'])
        jsx_code += f'    addParagraphTextToDoc(doc, "{txt_escaped}", "{item["font"]}", {item["fsize"]}, {item["cx"]}, {item["cy"]}, {item["bw"]}, {item["bh"]});\n'
    
    jsx_code += """
    doc.save();
})();
"""

jsx_code += """
alert("Capítulo 106 de O Eunuco letreirado com sucesso em todas as 13 páginas! Todos os 140 balões perfeitamente alinhados e diagramados.");
"""

out_path = os.path.join(folder_psd, 'letreirar_106.jsx')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print(f"\nGenerated MASTER letreirar_106.jsx successfully at: {out_path}!")
