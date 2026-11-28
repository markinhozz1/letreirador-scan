import json

def get_harmonic_text_and_size(text, bw, bh):
    """
    Calculates harmonic text wrap and font size in pixels
    based on balloon width (bw) and height (bh).
    """
    words = text.strip().split()
    n_words = len(words)
    total_chars = len(text)
    
    # 1 or 2 words (e.g. "Hã?", "Entendi.", "Sobin…")
    if n_words <= 2:
        return text, min(48, max(42, int(bh * 0.13)))
    
    # 3 or 4 words (e.g. "É a Sobin?", "Mas eu sabia.", "Ficaram tão profundos?")
    if n_words <= 4:
        # If balloon is tall, split in 2 lines for harmony
        if bh >= 260 and bw >= 320 and n_words >= 3:
            mid = n_words // 2
            wrapped = " ".join(words[:mid]) + "\r" + " ".join(words[mid:])
            return wrapped, min(44, max(40, int(bh * 0.11)))
        else:
            return text, min(44, max(38, int(bh * 0.12)))
    
    # Medium texts (5 to 9 words)
    if n_words <= 9:
        # 2 or 3 lines
        # Target ~18-24 chars per line
        max_c = max(18, min(24, int(bw / 22)))
        from test_wrap import wrap_balloon_text
        wrapped = wrap_balloon_text(text, max_chars_middle=max_c).replace('\n', '\r')
        lines = wrapped.split('\r')
        # font size 36 - 39px
        fsize = 37 if len(lines) <= 2 else 35
        return wrapped, fsize
    
    # Long texts (10+ words)
    max_c = max(20, min(28, int(bw / 20)))
    from test_wrap import wrap_balloon_text
    wrapped = wrap_balloon_text(text, max_chars_middle=max_c).replace('\n', '\r')
    lines = wrapped.split('\r')
    if len(lines) >= 4:
        fsize = 32
    else:
        fsize = 34
    return wrapped, fsize

# Load plan
with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\plan_106.json', 'r', encoding='utf-8') as f:
    plan = json.load(f)

# Balloon sizes calculated earlier:
# 01.psd:
# B1: Size=334x379
# B2: Size=543x404
# B3: Size=411x278
# B4: Size=381x289
# B5: Size=581x387
# B6: Size=619x424
# B7: Size=463x309
# B8: Size=542x348
sizes_01 = [
    (334, 379), (543, 404), (411, 278), (381, 289),
    (581, 387), (619, 424), (463, 309), (542, 348)
]

# 02.psd:
# B1: Size=429x417
# B2: Size=474x437
# B3: Size=573x480
# B4: Size=606x518
# B5: Size=479x353
# B6: Size=419x332
# B7: Size=381x339
# B8: Size=438x406
# B9: Size=421x310
# B10: Size=394x273
# B11: Size=524x376
sizes_02 = [
    (429, 417), (474, 437), (573, 480), (606, 518),
    (479, 353), (419, 332), (381, 339), (438, 406),
    (421, 310), (394, 273), (524, 376)
]

for idx, item in enumerate(plan[0]['items']):
    bw, bh = sizes_01[idx]
    w_text, fsize = get_harmonic_text_and_size(item['raw_text'], bw, bh)
    item['wrapped'] = w_text
    item['size_px'] = fsize

for idx, item in enumerate(plan[1]['items']):
    bw, bh = sizes_02[idx]
    w_text, fsize = get_harmonic_text_and_size(item['raw_text'], bw, bh)
    item['wrapped'] = w_text
    item['size_px'] = fsize

print("Updated Plan with Pixels and Harmonic Sizing:")
for p in plan:
    print(f"=== {p['file']} ===")
    for item in p['items']:
        preview = item['wrapped'].replace('\r', ' / ')
        print(f"  [{item['size_px']}px] {item['font']}: {preview}")

# Generate improved JSX
jsx_code = """#target photoshop

// Set units to PIXELS
app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.PIXELS;

function removeExistingTypeLayers(doc) {
    for (var i = doc.artLayers.length - 1; i >= 0; i--) {
        if (doc.artLayers[i].kind == LayerKind.TEXT) {
            doc.artLayers[i].remove();
        }
    }
}

function addTextToDoc(doc, textContent, fontName, fontSizePx, cx, cy) {
    var textLayer = doc.artLayers.add();
    textLayer.kind = LayerKind.TEXT;
    var ti = textLayer.textItem;
    
    ti.contents = textContent;
    try {
        ti.font = fontName;
    } catch(e) {}
    
    // Explicitly set size in PIXELS
    ti.size = new UnitValue(fontSizePx, "px");
    ti.justification = Justification.CENTER;
    
    // Black color
    var textColor = new SolidColor();
    textColor.rgb.red = 0;
    textColor.rgb.green = 0;
    textColor.rgb.blue = 0;
    ti.color = textColor;
    
    // Vertical centering calculation
    var lines = textContent.split("\\r");
    var lineCount = lines.length;
    var lineHeight = fontSizePx * 1.18;
    var halfBlock = ((lineCount - 1) * lineHeight) / 2.0;
    var baselineCorrection = fontSizePx * 0.35;
    var targetY = cy - halfBlock + baselineCorrection;
    
    ti.position = [cx, targetY];
    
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
    
    // Clean old text layers from previous run if any
    removeExistingTypeLayers(doc);
    
"""
    for item in p['items']:
        txt_escaped = item['wrapped'].replace('\r', '\\r').replace('"', '\\"')
        jsx_code += f'    addTextToDoc(doc, "{txt_escaped}", "{item["font"]}", {item["size_px"]}, {item["cx"]}, {item["cy"]});\n'
    
    jsx_code += """
    doc.save();
})();
"""

jsx_code += """
alert("Letreiramento atualizado com sucesso! Unidades em PX e tamanhos harmonizados com os balões.");
"""

out_jsx_path = r'E:\Scan\Verdinha\Eunuco\106\letreirar_106.jsx'
with open(out_jsx_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print(f"Updated JSX written to {out_jsx_path}")
