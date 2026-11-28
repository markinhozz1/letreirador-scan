import os
import json

output_jsx = r"E:\Scan\Verdinha\Recluso supremo\101\letreirar_101.jsx"

# Definition of all 14 pages and balloons for Recluso Supremo Cap 101
pages_data = {
    1: [
        {"text": "[Uma dungeon foi descoberta.]", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [2158, 2310, 109, 506], "just110": False},
        {"text": "[Uma dungeon foi descoberta.]", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [2467, 2605, 329, 686], "just110": False},
        {"text": "[Uma dungeon foi descoberta.]", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [2782, 2904, 150, 459], "just110": False},
        {"text": "Depois que a massa de sangue explodiu e seus fragmentos choveram pelo meu território…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [5172, 5404, 69, 610], "just110": False},
        {"text": "Novas dungeons começaram a surgir por todos os cantos…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [7122, 7298, 251, 708], "just110": False},
        {"text": "Mostrar informações da dungeon.", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [9295, 9403, 209, 589], "just110": True},
        {"text": "[Dungeon Rank C]\r- Cidade dos Vampiros de Nível Intermediário (0/20)", "font": "GloucesterMT-ExtraCondensed", "size": 46, "color": [255, 255, 255], "box": [10369, 10733, 140, 774], "just110": False},
        {"text": "Cidade dos vampiros de nível médio?", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [11305, 11475, 370, 704], "just110": True},
        {"text": "Uma dungeon de rank C.", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [12209, 12342, 137, 374], "just110": True},
        {"text": "Julgando pelo nome, parece ser uma dungeon habitada por vampiros de nível médio…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [13470, 13730, 268, 712], "just110": False}
    ],
    2: [
        {"text": "Mas, apesar de eu não fazer ideia do que tá acontecendo por aqui…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [112, 289, 38, 520], "just110": False},
        {"text": "Isso pode não ser tão ruim quanto pensei…?", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [1888, 2084, 190, 608], "just110": False},
        {"text": "Vampiros de nível médio costumam ser monstros acima do nível 30.", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [4042, 4218, 144, 676], "just110": False},
        {"text": "Naturalmente, os níveis elevados significam uma quantia generosa de EXP e fundos de recompensa…", "font": "CCTallTales-Regular", "size": 34, "color": [0, 0, 0], "box": [4851, 5083, 88, 576], "just110": False},
        {"text": "E, pela minha experiência, concluir novas dungeons costuma render uma quantidade generosa de cristais.", "font": "CCTallTales-Regular", "size": 34, "color": [0, 0, 0], "box": [7002, 7286, 208, 684], "just110": False},
        {"text": "No início, quando não sabíamos como lidar com vampiros, eles eram uma ameaça,", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [7913, 8130, 139, 637], "just110": False},
        {"text": "Mas agora que nos acostumamos a matá-los depois de tantas batalhas…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [9452, 9685, 303, 714], "just110": False},
        {"text": "Uma dungeon repleta de vampiros…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [10240, 10383, 189, 606], "just110": False},
        {"text": "É praticamente uma bênção!", "font": "CCTallTales-Regular", "size": 36, "color": [0, 0, 0], "box": [11829, 11987, 188, 633], "just110": False},
        {"text": "Pessoal…", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [13585, 13656, 263, 565], "just110": True},
        {"text": "Tem uma coisa que eu gostaria de pedir a vocês.", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [14507, 14720, 198, 586], "just110": True}
    ],
    3: [
        {"text": "Criar água.", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [3381, 3477, 171, 632], "just110": False},
        {"text": "Bomba de água.", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [7798, 7894, 185, 586], "just110": False}
    ],
    4: [
        {"text": "Gaaagh…!", "font": "CCJimLee-BoldItalic", "size": 42, "color": [0, 0, 0], "box": [102, 225, 143, 438], "just110": True},
        {"text": "Urrgh!", "font": "CCJimLee-BoldItalic", "size": 42, "color": [0, 0, 0], "box": [1723, 1842, 408, 667], "just110": True},
        {"text": "Levantem. Vocês, vampiros, não morrem por pouca coisa assim.", "font": "CCFontropolis-Regular", "size": 35, "color": [0, 0, 0], "box": [5753, 5955, 52, 534], "just110": True},
        {"text": "Não com essa regeneração que vocês têm.", "font": "CCFontropolis-Regular", "size": 35, "color": [0, 0, 0], "box": [7196, 7358, 288, 667], "just110": True},
        {"text": "Não teria graça morrerem tão fácil só com isso.", "font": "CCFontropolis-Regular", "size": 35, "color": [0, 0, 0], "box": [8040, 8265, 111, 498], "just110": True},
        {"text": "A diversão de verdade…", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [12720, 12846, 257, 539], "just110": True}
    ],
    5: [
        {"text": "A-Aaahh…!", "font": "CCJimLee-BoldItalic", "size": 42, "color": [0, 0, 0], "box": [146, 232, 192, 582], "just110": True},
        {"text": "Começa agora.", "font": "CCJimLee-BoldItalic", "size": 44, "color": [0, 0, 0], "box": [2848, 3024, 259, 579], "just110": True},
        {"text": "Cabum!", "font": "CCPrinceOfDarkness-Regular", "size": 54, "color": [0, 0, 0], "box": [4270, 4397, 244, 568], "just110": True},
        {"text": "Aaaarrgh!", "font": "CCShoutOut-Bold", "size": 48, "color": [0, 0, 0], "box": [12061, 12249, 132, 680], "just110": True}
    ],
    6: [
        {"text": "Urgh…", "font": "CCJimLee-BoldItalic", "size": 38, "color": [0, 0, 0], "box": [119, 205, 96, 363], "just110": True},
        {"text": "*Uh…", "font": "HandofSeanPro-Regular", "size": 28, "color": [0, 0, 0], "box": [832, 898, 350, 433], "just110": False},
        {"text": "Junhyeok…", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [3612, 3681, 431, 693], "just110": True},
        {"text": "Ele é muito mais cruel do que o necessário quando luta contra vampiros.", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [4344, 4539, 124, 671], "just110": False},
        {"text": "Ele disse que tava bem…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [6329, 6484, 230, 564], "just110": False},
        {"text": "Mas ainda não superou o que aconteceu naquele dia…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [7342, 7550, 201, 586], "just110": False},
        {"text": "Vamos.", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [9779, 9859, 232, 574], "just110": True}
    ],
    7: [
        {"text": "Chegamos.", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [2137, 2299, 267, 522], "just110": True},
        {"text": "Então essa é a sala do chefe…", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [2972, 3140, 118, 463], "just110": True},
        {"text": "Hah…!", "font": "CCJimLee-BoldItalic", "size": 40, "color": [0, 0, 0], "box": [11534, 11673, 252, 552], "just110": True}
    ],
    8: [
        {"text": "Não pode ser…! É-É o…!", "font": "CCJimLee-BoldItalic", "size": 40, "color": [0, 0, 0], "box": [129, 252, 112, 444], "just110": True},
        {"text": "Foi ele que matou a Ahyoung…", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [4143, 4274, 132, 461], "just110": True},
        {"text": "E o Jitae…", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [6233, 6316, 301, 706], "just110": True},
        {"text": "Aquele vampiro de nível alto…!", "font": "CCJimLee-BoldItalic", "size": 42, "color": [0, 0, 0], "box": [7051, 7185, 204, 647], "just110": True},
        {"text": "Com certeza a gente matou ele naquela época. Como ele pode estar aqui…?", "font": "CCFontropolis-Regular", "size": 35, "color": [0, 0, 0], "box": [10071, 10271, 75, 454], "just110": True},
        {"text": "Provavelmente só tem a mesma aparência.", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [11144, 11307, 338, 669], "just110": True},
        {"text": "Bom, mesmo que ele realmente tenha voltado à vida, não importa.", "font": "CCFontropolis-Regular", "size": 35, "color": [0, 0, 0], "box": [11945, 12126, 77, 457], "just110": True}
    ],
    9: [
        {"text": "Quantas vezes forem necessárias.", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [98, 257, 227, 539], "just110": True},
        {"text": "Eu só vou continuar matando ele de novo e de novo!", "font": "CCJimLee-BoldItalic", "size": 42, "color": [0, 0, 0], "box": [2402, 2614, 115, 680], "just110": True},
        {"text": "Criar água.", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [10820, 10950, 190, 620], "just110": False}
    ],
    10: [
        {"text": "Controlar água!", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [5387, 5474, 179, 627], "just110": False}
    ],
    11: [
        {"text": "Bomba de água.", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [4695, 4800, 178, 635], "just110": False}
    ],
    12: [
        {"text": "[Você concluiu a dungeon.]", "font": "GloucesterMT-ExtraCondensed", "size": 48, "color": [255, 255, 255], "box": [2960, 3126, 165, 626], "just110": False},
        {"text": "Eu venci, completamente sozinho…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [5301, 5458, 248, 576], "just110": False},
        {"text": "Tão facilmente…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [7264, 7356, 303, 666], "just110": False},
        {"text": "Naquela época… Eu não teria conseguido fazer isso sozinho.", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [8197, 8349, 86, 382], "just110": False},
        {"text": "Mesmo com todos lutando juntos, mal conseguimos derrotá-lo.", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [9598, 9814, 274, 743], "just110": False},
        {"text": "Comparado àquele vampiro de nível alto…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [10413, 10585, 265, 576], "just110": False},
        {"text": "Eu era tão fraco…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [12258, 12448, 226, 559], "just110": False},
        {"text": "E o preço dessa fraqueza…", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [13194, 13403, 203, 574], "just110": False},
        {"text": "Foi ver Shin Ahyoung e Kim Jitae morrerem bem diante dos meus olhos.", "font": "CCTallTales-Regular", "size": 34, "color": [0, 0, 0], "box": [14671, 14885, 181, 583], "just110": False}
    ],
    13: [
        {"text": "Eu tenho consciência. O poder que tenho agora vem da habilidade daquele homem que me concedeu poder estelar antes de eu entrar na dungeon…", "font": "CCTallTales-Regular", "size": 33, "color": [0, 0, 0], "box": [531, 835, 75, 595], "just110": False},
        {"text": "O senhor Jaehyun.", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [1748, 1829, 373, 729], "just110": False},
        {"text": "Mas tinha um pensamento que eu simplesmente não conseguia afastar.", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [2493, 2662, 199, 610], "just110": False},
        {"text": "Mesmo sabendo que esse poder não dependeu do meu próprio esforço…", "font": "CCTallTales-Regular", "size": 34, "color": [0, 0, 0], "box": [4074, 4295, 281, 716], "just110": False},
        {"text": "Eu continuava me perguntando se as coisas teriam sido diferentes se eu tivesse me esforçado mais.", "font": "CCTallTales-Regular", "size": 34, "color": [0, 0, 0], "box": [5015, 5245, 178, 670], "just110": False},
        {"text": "Preciso ficar mais forte.", "font": "CCTallTales-Regular", "size": 35, "color": [0, 0, 0], "box": [7093, 7235, 223, 573], "just110": False},
        {"text": "Hm… Junhyeok, qual é o plano a partir de agora…?", "font": "CCFontropolis-Regular", "size": 35, "color": [0, 0, 0], "box": [8652, 8811, 74, 489], "just110": True},
        {"text": "Vocês sabiam?", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [9780, 9914, 147, 392], "just110": True},
        {"text": "As dungeons sempre têm o mesmo mapa e o mesmo monstro chefe todas as vezes.", "font": "CCFontropolis-Regular", "size": 34, "color": [0, 0, 0], "box": [11183, 11410, 241, 729], "just110": True},
        {"text": "Aprendi isso enquanto limpava a dungeon dos homens-lagarto com a Ahyoung e o Jitae.", "font": "CCFontropolis-Regular", "size": 34, "color": [0, 0, 0], "box": [12200, 12375, 132, 652], "just110": True},
        {"text": "Isso quer dizer que…", "font": "CCFontropolis-Regular", "size": 36, "color": [0, 0, 0], "box": [13704, 13833, 108, 440], "just110": True}
    ],
    14: [
        {"text": "Sim.", "font": "CCJimLee-BoldItalic", "size": 44, "color": [0, 0, 0], "box": [101, 243, 262, 539], "just110": True},
        {"text": "Ainda temos mais nove entradas restantes.", "font": "CCJimLee-BoldItalic", "size": 42, "color": [0, 0, 0], "box": [1963, 2196, 199, 645], "just110": True},
        {"text": "Dessa vez…", "font": "CCJimLee-BoldItalic", "size": 42, "color": [0, 0, 0], "box": [3056, 3170, 223, 598], "just110": True},
        {"text": "Ele não vai morrer tão fácil.", "font": "CCJimLee-BoldItalic", "size": 44, "color": [0, 0, 0], "box": [5079, 5273, 178, 627], "just110": True}
    ]
}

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

jsx_lines = []
jsx_lines.append("// Script de Letreiramento - Recluso Supremo Cap 101")
jsx_lines.append("// Configurado com Justificacao / AutoLeading 110% em Falas Normais, Pensamentos e Gritos")
jsx_lines.append("#target photoshop")
jsx_lines.append("app.preferences.rulerUnits = Units.PIXELS;")
jsx_lines.append("app.preferences.typeUnits = TypeUnits.PIXELS;")
jsx_lines.append("app.displayDialogs = DialogModes.NO;")
jsx_lines.append("")
jsx_lines.append("var psdDir = 'E:/Scan/Verdinha/Recluso supremo/101';")
jsx_lines.append("")
jsx_lines.append("function setAutoLeadingPercentage(doc, layer, percentVal) {")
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
jsx_lines.append("function addText(doc, textStr, fontName, fontSize, colR, colG, colB, left, top, width, height, isJust110) {")
jsx_lines.append("    var artLayer = doc.artLayers.add();")
jsx_lines.append("    artLayer.kind = LayerKind.TEXT;")
jsx_lines.append("    var txt = artLayer.textItem;")
jsx_lines.append("    txt.kind = TextType.PARAGRAPHTEXT;")
jsx_lines.append("    txt.position = [left, top];")
jsx_lines.append("    txt.width = width;")
jsx_lines.append("    txt.height = height;")
jsx_lines.append("    txt.font = fontName;")
jsx_lines.append("    txt.size = fontSize;")
jsx_lines.append("    txt.justification = Justification.CENTER;")
jsx_lines.append("    txt.antiAliasMethod = AntiAlias.SHARP;")
jsx_lines.append("    var c = new SolidColor();")
jsx_lines.append("    c.rgb.red = colR; c.rgb.green = colG; c.rgb.blue = colB;")
jsx_lines.append("    txt.color = c;")
jsx_lines.append("    txt.contents = textStr;")
jsx_lines.append("    ")
jsx_lines.append("    if (isJust110) {")
jsx_lines.append("        txt.autoLeading = false;")
jsx_lines.append("        txt.leading = Math.round(fontSize * 1.10 * 10) / 10;")
jsx_lines.append("        setAutoLeadingPercentage(doc, artLayer, 1.10);")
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

for p in range(1, 15):
    fname = f"{p:02d}.psd"
    items = pages_data.get(p, [])
    jsx_lines.append(f"// ================= Page {p:02d} =================")
    jsx_lines.append(f"var file_{p:02d} = new File(psdDir + '/{fname}');")
    jsx_lines.append(f"if (file_{p:02d}.exists) {{")
    jsx_lines.append(f"    var doc = app.open(file_{p:02d});")
    jsx_lines.append(f"    doc.suspendHistory('Atualizar Tipografia 110% P{p:02d}', 'letreirar_p{p:02d}(doc)');")
    jsx_lines.append("    doc.save();")
    jsx_lines.append("    doc.close(SaveOptions.SAVECHANGES);")
    jsx_lines.append("}")
    jsx_lines.append(f"function letreirar_p{p:02d}(doc) {{")
    jsx_lines.append("    removePreviousTextLayers(doc);")
    
    for idx, item in enumerate(items, 1):
        txt_escaped = to_js_unicode(item["text"].upper())
        font = item["font"]
        size = item["size"]
        cr, cg, cb = item["color"]
        y1, y2, x1, x2 = item["box"]
        just110_flag = "true" if item.get("just110", False) else "false"
        
        pad_x = 10
        pad_y = 6
        b_left = max(0, x1 - pad_x)
        b_top = max(0, y1 - pad_y)
        b_width = (x2 - x1) + (2 * pad_x)
        b_height = (y2 - y1) + (2 * pad_y) + 30
        
        jsx_lines.append(f"    // Balloon {idx} (just110: {just110_flag})")
        jsx_lines.append(f'    addText(doc, "{txt_escaped}", "{font}", {size}, {cr}, {cg}, {cb}, {b_left}, {b_top}, {b_width}, {b_height}, {just110_flag});')
    
    jsx_lines.append("}")
    jsx_lines.append("")

jsx_content = '\n'.join(jsx_lines)

with open(output_jsx, 'w', encoding='utf-8') as f:
    f.write(jsx_content)

print(f"Generated updated JSX successfully at: {output_jsx}")
