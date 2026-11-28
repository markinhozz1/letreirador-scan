import os, json, re

def wrap_balloon_text(text, max_chars_middle=20):
    words = text.strip().split()
    if not words:
        return ""
    if len(words) <= 3 and len(text) <= max_chars_middle:
        return text

    total_chars = sum(len(w) for w in words) + len(words) - 1
    target_lines = max(2, round(total_chars / (max_chars_middle * 0.75)))
    
    coeffs = []
    for i in range(target_lines):
        y = -0.85 + (1.7 * (i + 0.5) / target_lines)
        w_factor = max(0.45, (1.0 - y * y) ** 0.5)
        coeffs.append(w_factor)
    
    best_lines = None
    min_penalty = float('inf')
    
    def evaluate(split_indices):
        lines = []
        last = 0
        for idx in split_indices:
            lines.append(" ".join(words[last:idx]))
            last = idx
        lines.append(" ".join(words[last:]))
        
        penalty = 0
        max_len = max(len(l) for l in lines)
        if max_len > max_chars_middle * 1.25:
            penalty += 1000 * (max_len - max_chars_middle)
            
        for i, line in enumerate(lines):
            expected_ratio = coeffs[i] / max(coeffs)
            actual_ratio = len(line) / max(1, max_len)
            diff = (actual_ratio - expected_ratio)
            penalty += diff * diff * 50
            if len(line.split()) == 1 and len(words) > 4:
                penalty += 150
            last_w = line.split()[-1].lower()
            if last_w in ['o', 'a', 'os', 'as', 'um', 'uma', 'de', 'do', 'da', 'dos', 'das', 'em', 'no', 'na', 'nos', 'nas', 'com', 'por', 'pra', 'pro', 'e', 'que', 'se']:
                penalty += 40
        return penalty, lines

    from itertools import combinations
    n_words = len(words)
    if n_words - 1 >= target_lines - 1:
        for cuts in combinations(range(1, n_words), target_lines - 1):
            p, lines = evaluate(cuts)
            if p < min_penalty:
                min_penalty = p
                best_lines = lines
    
    if not best_lines:
        return text
    return "\n".join(best_lines)

def to_js_unicode(s):
    out = []
    for c in s:
        code = ord(c)
        if c == '\n':
            out.append(r'\r')
        elif c == '\r':
            out.append(r'\r')
        elif c == '\\':
            out.append(r'\\')
        elif c == '"':
            out.append(r'\"')
        elif 32 <= code <= 126:
            out.append(c)
        else:
            out.append(f'\\u{code:04x}')
    return ''.join(out)

def create_chapter_jsx(cap_num, pages_plan, output_jsx_path):
    psd_dir = f'E:/Scan/Verdinha/guerra dos corpos/{cap_num}/psd_limpos'
    
    jsx_lines = []
    jsx_lines.append(f"// Script de Letreiramento - Guerra dos Corpos Cap {cap_num}")
    jsx_lines.append("#target photoshop")
    jsx_lines.append("app.preferences.rulerUnits = Units.PIXELS;")
    jsx_lines.append("app.preferences.typeUnits = TypeUnits.PIXELS;")
    jsx_lines.append("app.displayDialogs = DialogModes.NO;")
    jsx_lines.append("")
    jsx_lines.append(f"var psdDir = '{psd_dir}';")
    jsx_lines.append("")
    jsx_lines.append("function setAutoLeadingPercentage(layer, percentVal) {")
    jsx_lines.append("    try {")
    jsx_lines.append("        var desc = new ActionDescriptor();")
    jsx_lines.append("        var ref = new ActionReference();")
    jsx_lines.append('        ref.putEnumerated(charIDToTypeID("TxLr"), charIDToTypeID("Ordn"), charIDToTypeID("Trgt"));')
    jsx_lines.append('        desc.putReference(charIDToTypeID("null"), ref);')
    jsx_lines.append("        var textDesc = new ActionDescriptor();")
    jsx_lines.append("        var pStyleDesc = new ActionDescriptor();")
    jsx_lines.append('        pStyleDesc.putDouble(stringIDToTypeID("autoLeadingPercentage"), percentVal);')
    jsx_lines.append("        var pList = new ActionList();")
    jsx_lines.append("        var rangeDesc = new ActionDescriptor();")
    jsx_lines.append('        rangeDesc.putInteger(stringIDToTypeID("from"), 0);')
    jsx_lines.append('        rangeDesc.putInteger(stringIDToTypeID("to"), 9999);')
    jsx_lines.append('        rangeDesc.putObject(stringIDToTypeID("paragraphStyle"), stringIDToTypeID("paragraphStyle"), pStyleDesc);')
    jsx_lines.append('        pList.putObject(stringIDToTypeID("paragraphStyleRange"), rangeDesc);')
    jsx_lines.append('        textDesc.putList(stringIDToTypeID("paragraphStyleRange"), pList);')
    jsx_lines.append('        desc.putObject(charIDToTypeID("T   "), charIDToTypeID("TxLr"), textDesc);')
    jsx_lines.append('        executeAction(charIDToTypeID("setd"), desc, DialogModes.NO);')
    jsx_lines.append("    } catch(e) {}")
    jsx_lines.append("}")
    jsx_lines.append("")
    jsx_lines.append("function addText(doc, textStr, fontName, fontSize, colR, colG, colB, left, top, width, height, isJust110, isTT) {")
    jsx_lines.append("    var artLayer = doc.artLayers.add();")
    jsx_lines.append("    artLayer.kind = LayerKind.TEXT;")
    jsx_lines.append("    var txt = artLayer.textItem;")
    jsx_lines.append("    txt.kind = TextType.PARAGRAPHTEXT;")
    jsx_lines.append("    txt.position = [left, top];")
    jsx_lines.append("    txt.width = width;")
    jsx_lines.append("    txt.height = height;")
    jsx_lines.append("    try {")
    jsx_lines.append("        txt.font = fontName;")
    jsx_lines.append("    } catch(e) {")
    jsx_lines.append('        txt.font = "Arial";')
    jsx_lines.append("    }")
    jsx_lines.append("    txt.size = fontSize;")
    jsx_lines.append("    txt.justification = Justification.CENTER;")
    jsx_lines.append("    txt.antiAliasMethod = AntiAlias.SHARP;")
    jsx_lines.append("    var c = new SolidColor();")
    jsx_lines.append("    c.rgb.red = colR; c.rgb.green = colG; c.rgb.blue = colB;")
    jsx_lines.append("    txt.color = c;")
    jsx_lines.append("    ")
    jsx_lines.append("    if (isTT) {")
    jsx_lines.append("        try {")
    jsx_lines.append("            txt.capitalization = TextCase.ALLCAPS;")
    jsx_lines.append("        } catch(e) {}")
    jsx_lines.append("    }")
    jsx_lines.append("    ")
    jsx_lines.append("    txt.contents = textStr;")
    jsx_lines.append("    ")
    jsx_lines.append("    if (isJust110) {")
    jsx_lines.append("        txt.autoLeading = false;")
    jsx_lines.append("        txt.leading = Math.round(fontSize * 1.10 * 10) / 10;")
    jsx_lines.append("        setAutoLeadingPercentage(artLayer, 1.10);")
    jsx_lines.append("    } else {")
    jsx_lines.append("        txt.autoLeading = true;")
    jsx_lines.append("    }")
    jsx_lines.append("    return artLayer;")
    jsx_lines.append("}")
    jsx_lines.append("")
    jsx_lines.append("function removePreviousTextLayers(doc) {")
    jsx_lines.append("    for (var i = doc.artLayers.length - 1; i >= 0; i--) {")
    jsx_lines.append("        if (doc.artLayers[i].kind == LayerKind.TEXT) {")
    jsx_lines.append("            doc.artLayers[i].remove();")
    jsx_lines.append("        }")
    jsx_lines.append("    }")
    jsx_lines.append("}")
    jsx_lines.append("")
    
    for p in range(1, 11):
        fname = f"{p:02d}.psd"
        items = pages_plan.get(p, [])
        jsx_lines.append(f"// ================= Page {p:02d} =================")
        jsx_lines.append(f"var file_{p:02d} = new File(psdDir + '/{fname}');")
        jsx_lines.append(f"if (file_{p:02d}.exists) {{")
        jsx_lines.append(f"    var currentDoc = app.open(file_{p:02d});")
        jsx_lines.append(f"    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P{p:02d}', 'letreirar_p{p:02d}()');")
        jsx_lines.append("    currentDoc.save();")
        jsx_lines.append("    currentDoc.close(SaveOptions.SAVECHANGES);")
        jsx_lines.append("}")
        jsx_lines.append(f"function letreirar_p{p:02d}() {{")
        jsx_lines.append("    var doc = app.activeDocument;")
        jsx_lines.append("    removePreviousTextLayers(doc);")
        
        for idx, item in enumerate(items, 1):
            text_str = item["text"]
            font = item["font"]
            size = item["size"]
            cr, cg, cb = item["color"]
            x, y, w, h = item["x"], item["y"], item["w"], item["h"]
            
            # Determine TT / Uppercase:
            is_thought = (font == "CCOriginStory-Italic")
            is_narration = item.get("is_uppercase", False) or (font == "SSRosehip-Regular")
            is_tt = is_thought or is_narration or item.get("is_tt", False)
            
            if is_tt:
                text_formatted = text_str.upper()
            else:
                text_formatted = text_str
                
            # Balanced wrapping
            target_chars = min(22, max(14, int((w * 0.70) / max(1, (size * 0.52)))))
            wrapped = wrap_balloon_text(text_formatted, max_chars_middle=target_chars)
            lines = wrapped.split('\n')
            n_lines = len(lines)
            
            # Calculate vertical and horizontal centering in balloon
            is_just110 = item.get("is_just110", False)
            leading = size * 1.10 if is_just110 else size * 1.20
            text_h = (n_lines - 1) * leading + size
            
            cx = x + (w / 2.0)
            cy = y + (h / 2.0)
            
            b_width = int(round(min(w, max(w * 0.85, 200))))
            b_left = max(0, int(round(cx - (b_width / 2.0))))
            b_top = max(0, int(round(cy - (text_h / 2.0) - 4)))
            b_height = int(round(text_h + 35))
            
            txt_escaped = to_js_unicode('\r'.join(lines))
            just110_flag = "true" if is_just110 else "false"
            tt_flag = "true" if is_tt else "false"
            
            jsx_lines.append(f"    // Balloon {idx}")
            jsx_lines.append(f'    addText(doc, "{txt_escaped}", "{font}", {size}, {cr}, {cg}, {cb}, {b_left}, {b_top}, {b_width}, {b_height}, {just110_flag}, {tt_flag});')
        
        jsx_lines.append("}")
        jsx_lines.append("")

    jsx_content = '\n'.join(jsx_lines)
    with open(output_jsx_path, 'w', encoding='utf-8') as f:
        f.write(jsx_content)
    print(f"Created JSX at: {output_jsx_path}")
