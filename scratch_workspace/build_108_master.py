import os
import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

folder_root = r'E:\Scan\Verdinha\Eunuco\108'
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
    
    if i == 1:
        img_orig = img_orig[1583:, :800]
    elif i == 13:
        img_orig = img_orig[:11308, :800]
    else:
        min_h = min(img_ed.shape[0], img_orig.shape[0])
        img_ed = img_ed[:min_h, :800]
        img_orig = img_orig[:min_h, :800]
        
    diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)
    
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 30))
    closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
    dilated = cv2.dilate(closed, np.ones((25, 25), np.uint8))
    
    cnts, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        if w >= 35 and h >= 20 and area >= 800:
            balloons.append({'cx': x + w//2, 'cy': y + h//2, 'w': w, 'h': h, 'x': x, 'y': y, 'area': area})
    balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))
    return balloons

# Load lines from Cap 108 - Lockard.txt
with open(os.path.join(folder_psd, 'Cap 108 - Lockard.txt'), 'r', encoding='utf-8') as f:
    raw_lines = [l.strip().replace('\xad', '').replace('\ufeff', '') for l in f if l.strip().replace('\xad', '').replace('\ufeff', '')]

print(f"Total lines in txt: {len(raw_lines)}")

# Verified mapping per page
page_lines = {
    1: raw_lines[0:12],
    2: raw_lines[12:26],
    3: raw_lines[26:42],
    4: raw_lines[42:57],
    5: raw_lines[57:75],
    6: raw_lines[75:78] + raw_lines[79:85], # skip index 78 ('!' drawn in art)
    7: raw_lines[85:92],
    8: raw_lines[92:102],
    9: raw_lines[102:111],
    10: raw_lines[111:125],
    11: raw_lines[125:136],
    12: raw_lines[136:147],
    13: raw_lines[147:151]
}

plan = []

for p_num in range(1, 14):
    psd_name = f'{p_num:02d}.psd'
    blist = get_balloon_contours(p_num)
    
    # Page-specific filtering & adjustments
    if p_num == 1:
        # Filter B11 (teacup SFX) at index 10
        blist = [b for idx, b in enumerate(blist) if idx != 10]
    elif p_num == 5:
        # B02 and B20 are watermarks; B11 and B12 are 'You will,' 'right?' -> merge
        # Filter watermarks first
        blist = [b for idx, b in enumerate(blist) if idx not in [2, 20]]
        # In the remaining list, items at index 10 and 11 correspond to B11 and B12
        b10 = blist[10]
        b11 = blist[11]
        merged_b = {
            'cx': (b10['cx'] + b11['cx']) // 2,
            'cy': (b10['cy'] + b11['cy']) // 2,
            'w': 380,
            'h': 95,
            'area': 3000
        }
        blist = blist[:10] + [merged_b] + blist[12:]
    elif p_num == 9:
        # B02 is watermark, B10 is bottom seam of page 10 balloon
        blist = [b for idx, b in enumerate(blist) if idx not in [2, 10]]
    elif p_num == 10:
        # B14 (last) is watermark
        blist = blist[:14]
    elif p_num == 13:
        # Take first 4 (filter credits & Studio Lico)
        blist = blist[:4]
        
    p_texts = page_lines[p_num]
    print(f"Page {p_num:02d}: {len(blist)} balloons matched with {len(p_texts)} text lines")
    if len(blist) != len(p_texts):
        print(f"  WARNING: mismatch on page {p_num}! Balloons: {len(blist)}, Lines: {len(p_texts)}")
        
    items = []
    for idx_item, (b, raw_t) in enumerate(zip(blist, p_texts)):
        bw = max(280, min(560, int(b['w'] * 1.30)))
        bh = max(180, min(450, int(b['h'] * 1.60)))
        
        w_text, fsize = get_harmonic_text_and_size(raw_t, bw, bh)
        
        # Typography styling based on Eunuco rules
        t_upper = raw_t.upper()
        is_scream_high = ('UAAAA' in t_upper) or ('UUUGH' in t_upper) or (raw_t.isupper() and '!' in raw_t and len(raw_t.split()) <= 4)
        is_scream = ('!' in raw_t and len(raw_t) <= 45 and ('?' in raw_t or raw_t.startswith('N-N') or raw_t.startswith('D-D') or raw_t.startswith('W-W') or raw_t.isupper())) or raw_t in ['!!', '!!!', '?!', '?!!', 'O quê?!', 'O qu?!']
        is_thought = ('…' in raw_t or '...' in raw_t) and any(w in raw_t.lower() for w in ['sabia', 'sentimentos', 'castigada', 'profundos', 'mentira', 'poderei', 'pensam', 'deveria', 'hesita', 'desejo', 'posso', 'certo', 'acho', 'me ferrei', 'pensando bem'])
        is_outside = raw_t.startswith('*') or (p_num == 9 and idx_item in [5, 6]) # "Vá pra Seita do Monte Mao" & "Enquanto você ganha tempo..."
        is_small = raw_t.startswith('*')
        
        color = [0, 0, 0] # default black text
        tracking = 0
        
        if p_num == 9 and idx_item in [5, 6]:
            # Demon voice outside / Fala Fora: Dominican, red text
            font = "Dominican"
            fsize = 40
            tracking = -30
            color = [192, 28, 28] # Blood red
        elif is_scream_high:
            font = "CCShoutOut-Bold"
            fsize = min(50, fsize + 6)
        elif is_scream:
            font = "CCJimLee-BoldItalic"
            fsize = min(46, fsize + 4)
        elif is_outside and is_small:
            font = "HandofSeanPro-Regular"
            fsize = 28
            w_text = w_text.lstrip('*')
        elif is_thought:
            font = "Bang-Zoom!-Italic"
            fsize = 33
        else:
            font = "Bang-Zoom!-Regular"
            fsize = 35
            
        items.append({
            'raw': raw_t,
            'wrapped': w_text,
            'font': font,
            'fsize': fsize,
            'tracking': tracking,
            'color': color,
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

# Generate ExtendScript JSX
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

function addParagraphTextToDoc(doc, textContent, fontName, fontSizePx, trackingVal, colorRgb, cx, cy, bw, bh) {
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
    } catch(e) {
        ti.font = "Arial";
    }
    ti.size = new UnitValue(fontSizePx, "px");
    ti.justification = Justification.CENTER;
    
    if (trackingVal !== 0) {
        try {
            ti.tracking = trackingVal;
        } catch(e) {}
    }
    
    var textColor = new SolidColor();
    textColor.rgb.red = colorRgb[0];
    textColor.rgb.green = colorRgb[1];
    textColor.rgb.blue = colorRgb[2];
    ti.color = textColor;
}

function processPage(filePath, items) {
    var fileRef = new File(filePath);
    if (!fileRef.exists) {
        return;
    }
    
    var doc = app.open(fileRef);
    setupLayers(doc);
    
    for (var k = 0; k < items.length; k++) {
        var it = items[k];
        addParagraphTextToDoc(doc, it.text, it.font, it.size, it.tracking, it.color, it.cx, it.cy, it.bw, it.bh);
    }
    
    doc.save();
    doc.close(SaveOptions.DONOTSAVECHANGES);
}

function main() {
"""

for p in plan:
    psd_escaped = p['path'].replace('\\', '/')
    jsx_code += f"\n    // --- {p['file']} ---\n"
    jsx_code += f"    var items_{p['file'][:2]} = [\n"
    for it in p['items']:
        u_text = to_js_unicode(it['wrapped'])
        u_font = to_js_unicode(it['font'])
        tracking = it['tracking']
        rgb = it['color']
        jsx_code += f'        {{ text: "{u_text}", font: "{u_font}", size: {it["fsize"]}, tracking: {tracking}, color: [{rgb[0]}, {rgb[1]}, {rgb[2]}], cx: {it["cx"]}, cy: {it["cy"]}, bw: {it["bw"]}, bh: {it["bh"]} }},\n'
    jsx_code += "    ];\n"
    jsx_code += f'    processPage("{psd_escaped}", items_{p["file"][:2]});\n'

jsx_code += """
    alert("Capítulo 108 letreirado com sucesso com tipografia harmonizada!");
}

main();
"""

out_jsx_path = os.path.join(folder_psd, 'letreirar_108.jsx')
with open(out_jsx_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print(f"\nSuccessfully generated {out_jsx_path} ({len(jsx_code)} bytes)")
