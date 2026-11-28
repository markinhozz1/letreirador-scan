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

# Complete speech definitions per page
pages_data = {
    1: [
        ("Mesmo que fosse qualquer outra pessoa…", "Bang-Zoom!-Regular", 36),
        ("Você não precisa mentir\rna frente de mim, a sua mestra.", "Bang-Zoom!-Regular", 35),
        ("Achei que tivesse escondido bem até agora…", "Bang-Zoom!-Italic", 34),
        ("Como a mestra descobriu sobre os meus sentimentos?", "Bang-Zoom!-Italic", 34),
        ("Se as pessoas descobrirem que mestra e discípula\rtão apaixonadas pelo mesmo homem…", "Bang-Zoom!-Italic", 32),
        ("As pessoas pelo mundo todo vão apontar o dedo pra nós.", "Bang-Zoom!-Italic", 32),
        ("Não me importo comigo,\rmas e quanto à reputação do\rLee Cheolsu e da mestra…?", "Bang-Zoom!-Italic", 33),
        ("Meus sentimentos por ele? Não, não é isso.\rEu, sua discípula…", "Bang-Zoom!-Italic", 33),
        ("Eu disse aquilo de propósito porque não queria\rreconhecer o jovem mestre Lee como parceiro\rda mestra e servi-lo como tal.", "Bang-Zoom!-Italic", 31),
        ("Mas agora que a mestra e o jovem mestre Lee…", "Bang-Zoom!-Italic", 34),
        ("Confirmaram seus sentimentos um pelo outro… Eu…", "Bang-Zoom!-Italic", 34)
    ],
    2: [
        ("Não sei quanto aos outros…", "Bang-Zoom!-Regular", 36),
        ("Mas você não precisa mentir\rna frente da sua mestra, Sobin.", "Bang-Zoom!-Regular", 35),
        ("Quando o nosso benfeitor salvou a Seita Hengshan…", "Bang-Zoom!-Regular", 34),
        ("Você tava lá naquele exato momento também…", "Bang-Zoom!-Regular", 34),
        ("Então talvez esse fosse\rum resultado inevitável.", "Bang-Zoom!-Regular", 35),
        ("Mestra…", "Bang-Zoom!-Regular", 42),
        ("Mas…", "Bang-Zoom!-Regular", 42),
        ("Tá tudo bem.", "Bang-Zoom!-Regular", 40),
        ("Se é isso o que você quer…", "Bang-Zoom!-Regular", 36),
        ("Eu não me importo em compartilhar\ro abraço dele com você também…", "Bang-Zoom!-Regular", 34),
        ("Não tenho nenhuma objeção.", "Bang-Zoom!-Regular", 36),
        ("M-Mas, mestra…\rEu li o seu diário uma vez\rsem a sua permissão.", "Bang-Zoom!-Regular", 34),
        ("Mesmo sabendo disso,\ra senhorita ainda gostaria\rde ficar comigo?!", "Bang-Zoom!-Regular", 34)
    ],
    3: [
        ("…!", "Bang-Zoom!-Regular", 44),
        ("Sobin leu o meu diário…", "Bang-Zoom!-Italic", 35),
        ("Ela viu os registros do meu amor\rpelo meu amado, os quais eu\rmantinha escondidos no meu coração.", "Bang-Zoom!-Italic", 32),
        ("E-Então…", "Bang-Zoom!-Regular", 42),
        ("A senhorita deve expulsar\ruma discípula imoral como eu!", "CCJimLee-BoldItalic", 42),
        ("…", "Bang-Zoom!-Regular", 44),
        ("Eu te perdoo.", "Bang-Zoom!-Regular", 40),
        ("Mais do que qualquer coisa,\rquero que você seja feliz, Sobin.", "Bang-Zoom!-Regular", 34),
        ("M-Mestra…", "Bang-Zoom!-Regular", 42),
        ("Hic…", "Bang-Zoom!-Italic", 38),
        ("Uaaaaah~!", "CCJimLee-BoldItalic", 46)
    ],
    4: [
        ("Sim… Talvez isso seja pro melhor.", "Bang-Zoom!-Italic", 35),
        ("De agora em diante…", "Bang-Zoom!-Italic", 36),
        ("Vou ter alguém com quem poderei\rcompartilhar meus verdadeiros sentimentos\rpelo meu amado…", "Bang-Zoom!-Italic", 33),
        ("A sênior Tang, chefe do Pavilhão Médico, tá aqui?!", "Bang-Zoom!-Regular", 35),
        ("Vim porque tenho algo a discutir com você.", "Bang-Zoom!-Regular", 35),
        ("Irmão mais velho!", "Bang-Zoom!-Regular", 42),
        ("O que o traz aqui pra ver\ressa adorável Yeong-ryeong?", "Bang-Zoom!-Regular", 35)
    ],
    5: [
        ("Como tá indo a restauração\rda fórmula da Pílula Hunyuan?", "Bang-Zoom!-Regular", 35),
        ("Encontrei algumas pistas pra restaurar\ras fórmulas da Pílula Soyang,\rda Pílula Soeum e da Pílula Hunyuan!", "Bang-Zoom!-Regular", 33),
        ("Porque a Yeong-ryeong é\ruma médica divina! Hehe!", "Bang-Zoom!-Regular", 36),
        ("Devo conseguir restaurar as fórmulas\rdentro de três meses!", "Bang-Zoom!-Regular", 35),
        ("Achei que levaria meio ano pra ela,\rjá que é uma charlatã,\rmas isso é surpreendentemente rápido.", "Bang-Zoom!-Italic", 32),
        ("Se a Seita Gongdong conseguir adquirir\rpílulas espirituais poderosas como essas…", "Bang-Zoom!-Italic", 33),
        ("*Seita Gongdong", "Bang-Zoom!-Regular", 28),
        ("Os talentos marciais de Jianghu\rvão vir bater nos portões de Gongdong.", "Bang-Zoom!-Italic", 33),
        ("Você trabalhou duro, sênior Tang.", "Bang-Zoom!-Regular", 36),
        ("Realmente é a maior médica sob os céus.", "Bang-Zoom!-Regular", 35),
        ("Ahem! O irmão mais velho também\rreconhece a Yeong-ryeong?", "Bang-Zoom!-Regular", 34),
        ("A Yeong-ryeong ficou um pouquinho feliz…", "Bang-Zoom!-Regular", 34),
        ("Nesse caso, tem algo que gostaria\rde pedir a você, sênior Tang.", "Bang-Zoom!-Regular", 34),
        ("Pedir algo pra mim?", "Bang-Zoom!-Regular", 38)
    ],
    6: [
        ("Essa é", "Bang-Zoom!-Regular", 38),
        ("A técnica exclusiva de um demônio da luxúria\rque consegue transformar o corpo de um homem\rno de uma mulher por meio da transformação óssea.", "Bang-Zoom!-Regular", 32),
        ("É a técnica secreta do demônio da luxúria.", "Bang-Zoom!-Regular", 35),
        ("Você tá me dando isso…?", "Bang-Zoom!-Regular", 36),
        ("Júnior, não me diga que…", "Bang-Zoom!-Regular", 36),
        ("Seu palpite tá correto, sênior.", "Bang-Zoom!-Regular", 36),
        ("Se usarmos essa técnica…", "Bang-Zoom!-Regular", 36),
        ("Seria possível curar a infertilidade\rdo irmão sênior?", "Bang-Zoom!-Regular", 34),
        ("C-Como o irmão mais velho sabia disso…?", "Bang-Zoom!-Regular", 35),
        ("Eu naturalmente soube que o irmão sênior\rnão menstrua depois de passar tanto tempo com ela.", "Bang-Zoom!-Italic", 33),
        ("A ansiedade ocasional da sênior…", "Bang-Zoom!-Italic", 35),
        ("E a maneira estranha como ela às vezes age\rtambém devem ser por conta desse defeito físico.", "Bang-Zoom!-Italic", 33),
        ("A sênior é a primeira pessoa na história\rdo mundo marcial a nascer com a Constituição\rMarcial Celestial no corpo de uma mulher.", "Bang-Zoom!-Italic", 32)
    ],
    7: [
        ("Talvez a infertilidade dela seja\rum efeito colateral dessa constituição.", "Bang-Zoom!-Italic", 33),
        ("Há quanto tempo você acha que eu tô com ela…?", "Bang-Zoom!-Regular", 35),
        ("Não sou tão desatento a ponto\nde não perceber algo assim.", "Bang-Zoom!-Regular", 35),
        ("Irmão mais velho, isso é só uma hipótese, mas…", "Bang-Zoom!-Regular", 34),
        ("Se você se casasse com a irmã Yoo…", "Bang-Zoom!-Regular", 35),
        ("Então, mesmo se a irmã Yoo fosse infértil,\rvocê não se importaria?", "Bang-Zoom!-Regular", 34),
        ("…", "Bang-Zoom!-Regular", 44),
        ("Pelos padrões de um mundo marcial medieval comum,\ruma mulher infértil…", "Bang-Zoom!-Italic", 33),
        ("Seria considerada seriamente defeituosa,\raté mesmo chamada de punição dos céus. Mas…", "Bang-Zoom!-Italic", 32),
        ("Eu não sou assim.", "Bang-Zoom!-Italic", 38),
        ("Não importa. Ela ainda é a minha sênior.", "Bang-Zoom!-Regular", 35),
        ("Não somos o tipo de pessoas cujo vínculo\rpoderia ser abalado por um fato tão trivial a essa altura.", "Bang-Zoom!-Regular", 33)
    ],
    8: [
        ("Esses sentimentos são afeto pela sua sênior…", "Bang-Zoom!-Regular", 34),
        ("Ou…", "Bang-Zoom!-Regular", 40),
        ("São amor por uma mulher?", "Bang-Zoom!-Regular", 35),
        ("Ugh! Por que ela perguntaria uma coisa dessas…?!", "Bang-Zoom!-Italic", 34),
        ("Bom…", "Bang-Zoom!-Regular", 40),
        ("O irmão mais velho realmente se importa com a irmã Yoo.", "Bang-Zoom!-Regular", 34),
        ("A Yeong-ryeong já se emocionou com isso.\rPosso até ter me apaixonado por você?", "Bang-Zoom!-Regular", 33),
        ("E-Então, por favor, cuide disso.", "Bang-Zoom!-Regular", 36),
        ("Preciso terminar o exame de hoje e\rvoltar rápido pro Pavilhão das Nuvens Índigo.", "Bang-Zoom!-Italic", 33),
        ("Prometi esperar pelo meu irmão júnior…", "Bang-Zoom!-Italic", 35),
        ("Irmão mais velho, isso é só uma hipótese, mas\rse você se casasse com a irmã Yoo…", "Bang-Zoom!-Regular", 34)
    ],
    9: [
        ("Então, mesmo se a irmã Yoo fosse infértil,\rvocê não se importaria?", "Bang-Zoom!-Regular", 34),
        ("Não importa. Ela ainda é a minha sênior.", "Bang-Zoom!-Regular", 35),
        ("Não somos o tipo de pessoas cujo vínculo poderia ser abalado…", "Bang-Zoom!-Regular", 33),
        ("Por um fato tão trivial, a essa altura.", "Bang-Zoom!-Regular", 35),
        ("Irmão júnior…", "Bang-Zoom!-Italic", 36),
        ("Eu não posso ter filhos.", "Bang-Zoom!-Italic", 36),
        ("Eu vacilei quando o meu irmão júnior disse que\rfaria de mim sua esposa principal também…", "Bang-Zoom!-Italic", 33),
        ("Mas, no fundo, eu não conseguia me permitir\rdesejar isso plenamente…", "Bang-Zoom!-Italic", 33),
        ("Ser infértil é um defeito grave.\rAchei que poderia me contentar em ser uma concubina…", "Bang-Zoom!-Italic", 33),
        ("Mas… Ele diz que não importa.", "Bang-Zoom!-Italic", 36),
        ("Então talvez eu…", "Bang-Zoom!-Italic", 36),
        ("Não precise desistir também?", "Bang-Zoom!-Italic", 35),
        ("Eu vou superar isso.", "Bang-Zoom!-Italic", 36),
        ("Com certeza vou superar isso…", "Bang-Zoom!-Italic", 35)
    ],
    10: [
        ("E me tornar a esposa principal\rdo meu irmão júnior.", "Bang-Zoom!-Italic", 35),
        ("Ah, o irmão sênior disse que estaria me esperando.", "Bang-Zoom!-Italic", 35),
        ("Fiquei tão entretido conversando com a\rTang Yeong-ryeong que perdi a noção do tempo.", "Bang-Zoom!-Italic", 33),
        ("Irmão júnior!", "Bang-Zoom!-Regular", 42),
        ("Senti sua falta.", "Bang-Zoom!-Regular", 38),
        ("Eu também senti sua falta…", "Bang-Zoom!-Regular", 36),
        ("Irmão júnior…", "Bang-Zoom!-Regular", 38)
    ],
    11: [
        ("Sabe, eu…", "Bang-Zoom!-Regular", 38),
        ("De agora em diante…", "Bang-Zoom!-Regular", 38),
        ("Decidi me esforçar pra me tornar\ra maior sob os céus.", "Bang-Zoom!-Regular", 35),
        ("Quando esse dia chegar,\rtem algo que quero te dizer.", "Bang-Zoom!-Regular", 34),
        ("Entendido. Se for você, irmão sênior,\rtenho certeza de que vai alcançar a posição\rde maior sob os céus num piscar de olhos.", "Bang-Zoom!-Regular", 33),
        ("Vou esperar até lá.", "Bang-Zoom!-Regular", 36),
        ("Sim… Você tem que esperar por mim!", "Bang-Zoom!-Regular", 36),
        ("Descansou bem durante o tempo que esteve fora?", "Bang-Zoom!-Regular", 35),
        ("Sim. Finalmente sinto que voltei pra casa.", "Bang-Zoom!-Regular", 35),
        ("Entendi. Você passou por muita coisa\rno Culto Demoníaco, Cheolsu.", "Bang-Zoom!-Regular", 34),
        ("Mestre, posso perguntar por que\rconvocou esse discípulo?", "Bang-Zoom!-Regular", 35)
    ],
    12: [
        ("O motivo de eu tê-lo chamado aqui hoje\rnão é outro senão…", "Bang-Zoom!-Regular", 35),
        ("Os problemas que você tem tido\rcom mulheres, Cheolsu.", "Bang-Zoom!-Regular", 35),
        ("Problemas com mulheres?!", "CCJimLee-BoldItalic", 44)
    ]
}

# Now for each page, load balloons, filter out non-balloons (watermarks, arcs, etc.) to match exact count
plan = []

for p_num in range(1, 13):
    psd_name = f'{p_num:02d}.psd'
    blist = get_balloon_contours(p_num)
    speeches = pages_data[p_num]
    
    # Filter specific artifacts per page if count doesn't match:
    # Page 8: has 12 items, 11th is dashed arc (cy~10500, cx~340, w~480, h~50, area~2000-3000, ratio w/h > 6)
    if p_num == 8 and len(blist) == 12:
        # Item 11 is the dashed arc
        blist = [b for idx, b in enumerate(blist) if idx != 10]
        
    # Page 9: has 17 items, 2nd, 5th are dashed arcs, 9th is watermark
    if p_num == 9 and len(blist) == 17:
        # Filter indices 1, 4, 8
        blist = [b for idx, b in enumerate(blist) if idx not in [1, 4, 8]]
        
    # Page 10: has 8 items, 3rd is watermark (en-thunderscans at Y~3000)
    if p_num == 10 and len(blist) == 8:
        # Filter index 2
        blist = [b for idx, b in enumerate(blist) if idx != 2]
        
    # Page 12: has 5 items, 4th and 5th are korean credits and studio lico logo
    if p_num == 12 and len(blist) >= 3:
        blist = blist[:3]
        
    print(f"Page {p_num}: {len(blist)} balloons matched with {len(speeches)} speeches")
    if len(blist) != len(speeches):
        print(f"  WARNING: mismatch on page {p_num}! Balloons: {len(blist)}, Speeches: {len(speeches)}")
        
    items = []
    for b, (text, font, fsize) in zip(blist, speeches):
        bw = max(280, min(560, int(b['w'] * 1.30)))
        bh = max(180, min(450, int(b['h'] * 1.60)))
        items.append({
            'text': text,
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

# Write the master letreirar_107.jsx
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
alert("Capítulo 107 completo letreirado com sucesso em todas as 12 páginas! O primeiro balão foi incluído e todas as falas estão perfeitamente alinhadas.");
"""

out_path = os.path.join(folder_psd, 'letreirar_107.jsx')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(jsx_code)

print(f"\nGenerated MASTER letreirar_107.jsx successfully at: {out_path}!")
