import os
import cv2
import numpy as np
from psd_tools import PSDImage

folder = r'E:\Scan\Verdinha\Eunuco\108\psd_limpos'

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
        return text, min(48, max(42, int(bh * 0.12)))
    
    if n_words <= 4:
        if bh >= 260 and bw >= 300 and n_words >= 3:
            mid = n_words // 2
            wrapped = " ".join(words[:mid]) + "\r" + " ".join(words[mid:])
            return wrapped, min(44, max(38, int(bh * 0.11)))
        else:
            return text, min(44, max(38, int(bh * 0.12)))
    
    if n_words <= 9:
        max_c = max(18, min(24, int(bw / 22)))
        wrapped = fast_wrap_balloon(text, max_chars_middle=max_c)
        lines = wrapped.split('\r')
        fsize = 37 if len(lines) <= 2 else 35
        return wrapped, fsize
    
    max_c = max(20, min(28, int(bw / 20)))
    wrapped = fast_wrap_balloon(text, max_chars_middle=max_c)
    lines = wrapped.split('\r')
    fsize = 32 if len(lines) >= 4 else 34
    return wrapped, fsize

def analyze_psd(psd_name):
    psd_path = os.path.join(folder, psd_name)
    psd = PSDImage.open(psd_path)
    
    ed_layer = [l for l in psd if 'editado' in l.name.lower()][0]
    orig_layer = [l for l in psd if 'original' in l.name.lower()][0]
    
    arr_ed = np.array(ed_layer.composite().convert('RGB'))
    arr_orig = np.array(orig_layer.composite().convert('RGB'))
    
    diff = np.any(np.abs(arr_ed.astype(int) - arr_orig.astype(int)) > 15, axis=-1)
    diff_dilated = cv2.dilate(diff.astype(np.uint8), np.ones((15, 15), np.uint8))
    
    gray_ed = cv2.cvtColor(arr_ed, cv2.COLOR_RGB2GRAY)
    white_mask = (gray_ed > 220).astype(np.uint8)
    
    contours, _ = cv2.findContours(white_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    min_y = 1400 if psd_name == '01.psd' else 0
    
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        area = cv2.contourArea(cnt)
        if y < min_y:
            continue
        if w >= 70 and h >= 35 and area >= 3500 and w < 780:
            reg_diff = diff_dilated[y:y+h, x:x+w]
            diff_count = np.count_nonzero(reg_diff)
            if diff_count > 70:
                M = cv2.moments(cnt)
                if M['m00'] != 0:
                    cx = int(M['m10'] / M['m00'])
                    cy = int(M['m01'] / M['m00'])
                else:
                    cx = x + w // 2
                    cy = y + h // 2
                balloons.append({
                    'cx': cx,
                    'cy': cy,
                    'x': x,
                    'y': y,
                    'w': w,
                    'h': h,
                    'area': area
                })
                
    balloons.sort(key=lambda b: (round(b['cy'] / 120), b['cx']))
    return balloons

print("Reading texts...")
with open(os.path.join(folder, 'Cap 108 - Lockard.txt'), 'r', encoding='utf-8-sig') as f:
    text_content = f.read()

raw_paras = [p.strip().replace('\n', ' ') for p in text_content.split('\n\n') if p.strip()]

pages = [f'{i:02d}.psd' for i in range(1, 14)]
psd_balloons = {}
total_b = 0
for p in pages:
    blist = analyze_psd(p)
    psd_balloons[p] = blist
    total_b += len(blist)
    print(f'Analyzed {p}: {len(blist)} balloons')

print(f'Total balloons detected: {total_b}')

paras = list(raw_paras)
while len(paras) > total_b:
    best_idx = -1
    min_len = 999
    for i in range(len(paras) - 1):
        if len(paras[i+1].split()) <= 2 and len(paras[i+1]) < min_len:
            min_len = len(paras[i+1])
            best_idx = i
        elif len(paras[i].split()) <= 2 and len(paras[i]) < min_len:
            min_len = len(paras[i])
            best_idx = i
            
    if best_idx != -1:
        paras[best_idx] = paras[best_idx] + " " + paras[best_idx + 1]
        paras.pop(best_idx + 1)
    else:
        break

text_idx = 0
plan = []
for p_name in pages:
    blist = psd_balloons[p_name]
    n_b = len(blist)
    p_texts = paras[text_idx : text_idx + n_b]
    text_idx += n_b
    
    items = []
    for b, t in zip(blist, p_texts):
        w_text, fsize = get_harmonic_text_and_size(t, b['w'], b['h'])
        
        is_scream = ('!' in t and len(t) < 30 and t.isupper()) or ('O QUÊ' in t.upper())
        is_thought = ('…' in t or '...' in t) and (any(w in t.lower() for w in ['achei', 'sabia', 'bom...', 'talvez', 'será', 'tô pensando']))
        
        if is_scream:
            font = 'CCJimLee-BoldItalic'
            fsize = min(50, fsize + 6)
        elif is_thought:
            font = 'Bang-Zoom!-Italic'
        else:
            font = 'Bang-Zoom!-Regular'
            
        items.append({
            'raw_text': t,
            'wrapped': w_text,
            'font': font,
            'size_px': fsize,
            'cx': b['cx'],
            'cy': b['cy'],
            'bw': b['w'],
            'bh': b['h']
        })
    
    plan.append({
        'file': p_name,
        'path': os.path.join(folder, p_name),
        'items': items
    })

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
    
    var boxW = Math.round(bw * 0.76);
    var boxH = Math.round(Math.max(bh * 0.70, textBlockHeight + fontSizePx * 2));
    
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
        jsx_code += f'    addParagraphTextToDoc(doc, "{txt_escaped}", "{item["font"]}", {item["size_px"]}, {item["cx"]}, {item["cy"]}, {item["bw"]}, {item["bh"]});\n'
    
    jsx_code += """
    doc.save();
})();
"""

jsx_code += """
alert("Capítulo 108 completo letreirado com sucesso nas 13 páginas! Camadas organizadas e caixas de texto ajustadas.");
"""

out_path = os.path.join(folder, 'letreirar_108.jsx')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print(f"Generated letreirar_108.jsx successfully!")
