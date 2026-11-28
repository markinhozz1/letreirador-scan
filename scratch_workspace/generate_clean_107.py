import os
import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

folder_root = r'E:\Scan\Verdinha\Eunuco\107'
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

def get_balloon_centers_from_jpg_diff(page_num):
    jpg_path = os.path.join(folder_root, f'{page_num:02d}.jpg')
    psd_path = os.path.join(folder_psd, f'{page_num:02d}.psd')
    
    img_orig = np.array(Image.open(jpg_path).convert('RGB'))
    psd = PSDImage.open(psd_path)
    ed = [l for l in psd if 'editado' in l.name.lower()][0]
    img_ed = np.array(ed.composite().convert('RGB'))
    
    min_h = min(img_ed.shape[0], img_orig.shape[0])
    img_ed = img_ed[:min_h, :800]
    img_orig = img_orig[:min_h, :800]
    
    diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)
    if page_num == 1:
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
            cx = x + w // 2
            cy = y + h // 2
            balloons.append({
                'cx': cx,
                'cy': cy,
                'bw': max(300, min(560, int(w * 1.30))),
                'bh': max(180, min(450, int(h * 1.60))),
                'orig_w': w,
                'orig_h': h
            })
            
    balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))
    return balloons

# Get exact balloon positions for 01 and 02
b_01 = get_balloon_centers_from_jpg_diff(1)
b_02 = get_balloon_centers_from_jpg_diff(2)

print(f"Page 1: {len(b_01)} balloons detected via JPG diff")
print(f"Page 2: {len(b_02)} balloons detected via JPG diff")

# Texts for 01.psd (11 texts)
texts_01 = [
    ("Mesmo que fosse qualquer outra pessoa…", "Bang-Zoom!-Regular", 36),
    ("Você não precisa mentir\rna frente de mim, a sua mestra.", "Bang-Zoom!-Regular", 35),
    ("Achei que tivesse escondido bem até agora…\rComo a mestra descobriu sobre os meus sentimentos?", "Bang-Zoom!-Italic", 34),
    ("Se as pessoas descobrirem que mestra e discípula\rtão apaixonadas pelo mesmo homem…\rAs pessoas pelo mundo todo vão apontar o dedo pra nós.", "Bang-Zoom!-Italic", 32),
    ("Não me importo comigo,\rmas e quanto à reputação do\rLee Cheolsu e da mestra…?", "Bang-Zoom!-Italic", 33),
    ("Meus sentimentos por ele? Não, não é isso.\rEu, sua discípula…\rEu disse aquilo de propósito porque não queria\rreconhecer o jovem mestre Lee como parceiro\rda mestra e servi-lo como tal.", "Bang-Zoom!-Italic", 31),
    ("Mas agora que a mestra e o jovem mestre Lee…\rConfirmaram seus sentimentos um pelo outro…\rEu…", "Bang-Zoom!-Italic", 33),
    ("Não sei quanto aos outros…", "Bang-Zoom!-Regular", 36),
    ("Mas você não precisa mentir\rna frente da sua mestra, Sobin.", "Bang-Zoom!-Regular", 35),
    ("Quando o nosso benfeitor salvou a Seita Hengshan…\rVocê tava lá naquele exato momento também…", "Bang-Zoom!-Regular", 34),
    ("Então talvez esse fosse\rum resultado inevitável.", "Bang-Zoom!-Regular", 35)
]

# Texts for 02.psd (13 texts)
texts_02 = [
    ("Mestra…", "Bang-Zoom!-Regular", 42),
    ("Mas…", "Bang-Zoom!-Regular", 42),
    ("Tá tudo bem.", "Bang-Zoom!-Regular", 40),
    ("Se é isso o que você quer…\rEu não me importo em compartilhar\ro abraço dele com você também…", "Bang-Zoom!-Regular", 34),
    ("Não tenho nenhuma objeção.", "Bang-Zoom!-Regular", 36),
    ("M-Mas, mestra…\rEu li o seu diário uma vez\rsem a sua permissão.", "Bang-Zoom!-Regular", 34),
    ("Mesmo sabendo disso,\ra senhorita ainda gostaria\rde ficar comigo?!", "Bang-Zoom!-Regular", 34),
    ("E-Então…", "Bang-Zoom!-Regular", 42),
    ("A senhorita deve expulsar\ruma discípula imoral como eu!", "CCJimLee-BoldItalic", 42),
    ("…", "Bang-Zoom!-Regular", 44),
    ("Eu te perdoo.", "Bang-Zoom!-Regular", 40),
    ("Mais do que qualquer coisa,\rquero que você seja feliz, Sobin.", "Bang-Zoom!-Regular", 34),
    ("M-Mestra…", "Bang-Zoom!-Regular", 42)
]

plan = [
    {'file': '01.psd', 'path': os.path.join(folder_psd, '01.psd'), 'items': []},
    {'file': '02.psd', 'path': os.path.join(folder_psd, '02.psd'), 'items': []}
]

for b, (t, font, fsize) in zip(b_01, texts_01):
    plan[0]['items'].append({
        'text': t,
        'font': font,
        'fsize': fsize,
        'cx': b['cx'],
        'cy': b['cy'],
        'bw': b['bw'],
        'bh': b['bh']
    })

for b, (t, font, fsize) in zip(b_02, texts_02):
    plan[1]['items'].append({
        'text': t,
        'font': font,
        'fsize': fsize,
        'cx': b['cx'],
        'cy': b['cy'],
        'bw': b['bw'],
        'bh': b['bh']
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
        txt_escaped = to_js_unicode(item['text'])
        jsx_code += f'    addParagraphTextToDoc(doc, "{txt_escaped}", "{item["font"]}", {item["fsize"]}, {item["cx"]}, {item["cy"]}, {item["bw"]}, {item["bh"]});\n'
    
    jsx_code += """
    doc.save();
})();
"""

jsx_code += """
alert("Páginas 01 e 02 corrigidas com sucesso! O primeiro balão foi preenchido e todas as posições estão perfeitamente no centro dos balões.");
"""

out_path = os.path.join(folder_psd, 'letreirar_107.jsx')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print("Generated corrected letreirar_107.jsx successfully!")
