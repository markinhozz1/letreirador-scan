import json

with open(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch\plan_106.json', 'r', encoding='utf-8') as f:
    plan = json.load(f)

jsx_code = """#target photoshop

app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.POINTS;

function addTextToDoc(doc, textContent, fontName, fontSize, cx, cy) {
    var textLayer = doc.artLayers.add();
    textLayer.kind = LayerKind.TEXT;
    var ti = textLayer.textItem;
    ti.contents = textContent;
    try {
        ti.font = fontName;
    } catch(e) {}
    ti.size = fontSize;
    ti.justification = Justification.CENTER;
    
    var textColor = new SolidColor();
    textColor.rgb.red = 0;
    textColor.rgb.green = 0;
    textColor.rgb.blue = 0;
    ti.color = textColor;
    
    // Auto-center vertically:
    var lines = textContent.split("\\r");
    var lineCount = lines.length;
    // approximate leading is ~15pt for 12pt font
    var leading = fontSize * 1.25;
    var halfHeight = ((lineCount - 1) * leading) / 2.0;
    var baselineOffset = fontSize * 0.35;
    var targetY = cy - halfHeight + baselineOffset;
    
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
    // Check if open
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
    
"""
    for item in p['items']:
        txt_escaped = item['wrapped'].replace('\r', '\\r').replace('"', '\\"')
        jsx_code += f'    addTextToDoc(doc, "{txt_escaped}", "{item["font"]}", {item["size"]}, {item["cx"]}, {item["cy"]});\n'
    
    jsx_code += """
    doc.save();
})();
"""

jsx_code += """
alert("Letreiramento do Capítulo 106 finalizado com sucesso nas páginas 01.psd e 02.psd!");
"""

out_jsx_path = r'E:\Scan\Verdinha\Eunuco\106\letreirar_106.jsx'
with open(out_jsx_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print(f"Generated JSX at {out_jsx_path}!")
