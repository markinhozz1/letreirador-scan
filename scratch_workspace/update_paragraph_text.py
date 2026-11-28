import json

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

def get_harmonic_text_and_size(text, bw, bh):
    words = text.strip().split()
    n_words = len(words)
    
    if n_words <= 2:
        return text, min(46, max(40, int(bh * 0.12)))
    
    if n_words <= 4:
        if bh >= 260 and bw >= 320 and n_words >= 3:
            mid = n_words // 2
            wrapped = " ".join(words[:mid]) + "\r" + " ".join(words[mid:])
            return wrapped, min(42, max(38, int(bh * 0.11)))
        else:
            return text, min(42, max(38, int(bh * 0.12)))
    
    if n_words <= 9:
        max_c = max(18, min(24, int(bw / 22)))
        from test_wrap import wrap_balloon_text
        wrapped = wrap_balloon_text(text, max_chars_middle=max_c).replace('\n', '\r')
        lines = wrapped.split('\r')
        fsize = 37 if len(lines) <= 2 else 35
        return wrapped, fsize
    
    max_c = max(20, min(28, int(bw / 20)))
    from test_wrap import wrap_balloon_text
    wrapped = wrap_balloon_text(text, max_chars_middle=max_c).replace('\n', '\r')
    lines = wrapped.split('\r')
    fsize = 32 if len(lines) >= 4 else 34
    return wrapped, fsize

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\plan_106.json', 'r', encoding='utf-8') as f:
    plan = json.load(f)

sizes_01 = [
    (334, 379), (543, 404), (411, 278), (381, 289),
    (581, 387), (619, 424), (463, 309), (542, 348)
]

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
    item['bw'] = bw
    item['bh'] = bh

for idx, item in enumerate(plan[1]['items']):
    bw, bh = sizes_02[idx]
    w_text, fsize = get_harmonic_text_and_size(item['raw_text'], bw, bh)
    item['wrapped'] = w_text
    item['size_px'] = fsize
    item['bw'] = bw
    item['bh'] = bh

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

function addParagraphTextToDoc(doc, textContent, fontName, fontSizePx, cx, cy, bw, bh) {
    var textLayer = doc.artLayers.add();
    textLayer.kind = LayerKind.TEXT;
    var ti = textLayer.textItem;
    
    // Set to PARAGRAPH TEXT (Bounding Box / Area Text)
    ti.kind = TextType.PARAGRAPHTEXT;
    
    var lines = textContent.split("\\r");
    var lineCount = lines.length;
    var lineHeight = fontSizePx * 1.18;
    var textBlockHeight = ((lineCount - 1) * lineHeight) + fontSizePx;
    
    // Box dimensions: comfortable area matching balloon size
    var boxW = Math.round(bw * 0.76);
    var boxH = Math.round(Math.max(bh * 0.70, textBlockHeight + fontSizePx * 2));
    
    // Upper-left corner of the bounding box so that the text lines are vertically centered around cy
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
    
    // Black color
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
    
    // Clean old text layers from previous run
    removeExistingTypeLayers(doc);
    
"""
    for item in p['items']:
        txt_escaped = to_js_unicode(item['wrapped'])
        jsx_code += f'    addParagraphTextToDoc(doc, "{txt_escaped}", "{item["font"]}", {item["size_px"]}, {item["cx"]}, {item["cy"]}, {item["bw"]}, {item["bh"]});\n'
    
    jsx_code += """
    doc.save();
})();
"""

jsx_code += """
alert("Letreiramento atualizado com sucesso! Agora todos os textos usam CAIXA DE TEXTO (Paragraph Text) do tamanho dos balões.");
"""

out_jsx_path = r'E:\Scan\Verdinha\Eunuco\106\letreirar_106.jsx'
with open(out_jsx_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print(f"Updated JSX with Paragraph Text written to {out_jsx_path}!")
