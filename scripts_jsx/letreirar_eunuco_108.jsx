#target photoshop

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
    
    var lines = textContent.split("\r");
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

    // --- 01.psd ---
    var items_01 = [
        { text: "O motivo de eu\rt\u00ea-lo chamado aqui hoje\rn\u00e3o \u00e9 outro sen\u00e3o\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 489, cy: 629, bw: 501, bh: 286 },
        { text: "Os problemas\rque voc\u00ea tem tido com\rmulheres, Cheolsu.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 400, cy: 2522, bw: 560, bh: 286 },
        { text: "Problemas com mulheres?!", font: "CCJimLee-BoldItalic", size: 40, tracking: 0, color: [0, 0, 0], cx: 383, cy: 4385, bw: 560, bh: 190 },
        { text: "M-Meus\u2026 Problemas com mulheres?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 370, cy: 5228, bw: 435, bh: 180 },
        { text: "Sim, suas mulheres.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 490, cy: 6434, bw: 431, bh: 190 },
        { text: "A irm\u00e3 s\u00eanior\rImperatriz da Espada,\r\u00e9 claro, e a Rainha\rdas Chamas Jeok Sawol\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 326, cy: 7040, bw: 517, bh: 252 },
        { text: "Jin Hwi,\rHarin, Seomun\rCheongha e at\u00e9 mesmo\ra Pequena Imperatriz\rda Espada\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 578, cy: 8116, bw: 417, bh: 300 },
        { text: "Todas s\u00e3o\rmulheres que foram\ratra\u00eddas por voc\u00ea.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 343, cy: 9610, bw: 525, bh: 291 },
        { text: "N\u00e3o vai me dizer que voc\u00ea\rn\u00e3o fazia ideia at\u00e9 agora?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 484, cy: 9909, bw: 560, bh: 257 },
        { text: "Bom\u2026 Isso \u00e9 verdade\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 516, cy: 10525, bw: 382, bh: 180 },
        { text: "A Seita Gongdong\rn\u00e3o possui nenhuma regra\rque pro\u00edba o casamento.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 292, cy: 11785, bw: 516, bh: 280 },
        { text: "Portanto, n\u00e3o\rhaveria problema algum\rmesmo se um disc\u00edpulo\rtivesse tr\u00eas esposas\re quatro concubinas.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 443, cy: 12088, bw: 560, bh: 316 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/01.psd", items_01);

    // --- 02.psd ---
    var items_02 = [
        { text: "Mas t\u00f4 preocupado\rde que uma luta possa\reclodir entre artistas\rmarciais por sua causa\rse isso continuar.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 369, cy: 751, bw: 560, bh: 385 },
        { text: "Voc\u00ea tem algum\rplano pro futuro?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 509, cy: 1084, bw: 448, bh: 222 },
        { text: "Compreendo suas\rpreocupa\u00e7\u00f5es, mestre.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 394, cy: 1664, bw: 514, bh: 232 },
        { text: "Mas n\u00e3o acho\rque agora seja\ro momento certo.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 373, cy: 3499, bw: 444, bh: 305 },
        { text: "N\u00e3o \u00e9 o\rmomento certo?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 348, cy: 3987, bw: 466, bh: 180 },
        { text: "Pretendo assumir\ra responsabilidade\rpor cada mulher que tenha\rsentimentos por mim.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 326, cy: 5672, bw: 560, bh: 259 },
        { text: "Mas\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 434, cy: 5963, bw: 280, bh: 180 },
        { text: "Agora n\u00e3o \u00e9 hora\rpra isso, mestre.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 318, cy: 7182, bw: 449, bh: 233 },
        { text: "Como o senhor deve\rter ouvido do relat\u00f3rio\rdo irm\u00e3o s\u00eanior depois\rda nossa miss\u00e3o ao\rCulto Demon\u00edaco\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 326, cy: 7780, bw: 544, bh: 376 },
        { text: "O Culto de Sangue\rmanipulou o Culto\rDemon\u00edaco no passado\re causou um banho de sangue\rem nossa seita\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 465, cy: 8137, bw: 556, bh: 345 },
        { text: "E eles\rressurgiram recentemente\re retomaram\rsuas atividades.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 9776, bw: 478, bh: 344 },
        { text: "Com o destino das Nove\rProv\u00edncias e dos Oito\rErmos por um fio\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 418, cy: 11805, bw: 520, bh: 300 },
        { text: "N\u00e3o me casarei\rat\u00e9 que tenha erradicado\ro Culto de Sangue e o\rDem\u00f4nio de Sangue\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 317, cy: 12143, bw: 525, bh: 310 },
        { text: "Os inimigos\rda nossa seita.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 373, cy: 13824, bw: 491, bh: 185 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/02.psd", items_02);

    // --- 03.psd ---
    var items_03 = [
        { text: "Voc\u00ea t\u00e1 falando s\u00e9rio?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 312, cy: 170, bw: 474, bh: 185 },
        { text: "Pretende matar\ro Dem\u00f4nio de Sangue?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 493, cy: 1425, bw: 482, bh: 241 },
        { text: "Sim.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 376, cy: 1879, bw: 280, bh: 180 },
        { text: "Nesse caso\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 413, cy: 4031, bw: 291, bh: 180 },
        { text: "Muito bem.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 560, cy: 4982, bw: 280, bh: 180 },
        { text: "Agora que ouvi\rsua resposta, posso\rfinalmente ter certeza.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 457, cy: 5245, bw: 530, bh: 252 },
        { text: "Voc\u00ea, Cheolsu\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 332, cy: 5833, bw: 357, bh: 180 },
        { text: "Decidi torn\u00e1-lo\ro disc\u00edpulo principal\rda Seita Gongdong\rem vez da Jin Hwi.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 402, cy: 7251, bw: 507, bh: 385 },
        { text: "O qu\u00ea?!", font: "CCJimLee-BoldItalic", size: 42, tracking: 0, color: [0, 0, 0], cx: 420, cy: 7781, bw: 390, bh: 180 },
        { text: "D-Disc\u00edpulo principal?! Mestre!", font: "CCJimLee-BoldItalic", size: 40, tracking: 0, color: [0, 0, 0], cx: 345, cy: 9139, bw: 560, bh: 180 },
        { text: "Mas o irm\u00e3o\rs\u00eanior \u00e9 o\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 461, cy: 9372, bw: 449, bh: 276 },
        { text: "J\u00e1 conversei com seu\rirm\u00e3o s\u00eanior ontem.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 311, cy: 10022, bw: 488, bh: 265 },
        { text: "Jin Hwi disse que\racredita que o Cheolsu \u00e9\rmais adequado pra se tornar\ro disc\u00edpulo principal\rdo que ela\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 499, cy: 11315, bw: 523, bh: 364 },
        { text: "E que t\u00e1 disposta\ra abrir m\u00e3o.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 404, cy: 11636, bw: 499, bh: 241 },
        { text: "N\u00e3\u00e3\u00e3o\u2026!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 322, cy: 12206, bw: 416, bh: 180 },
        { text: "Qualquer coisa,\rmenos me tornar\ro disc\u00edpulo\rprincipal.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 432, cy: 13446, bw: 422, bh: 264 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/03.psd", items_03);

    // --- 04.psd ---
    var items_04 = [
        { text: "Que tipo\rde cargo \u00e9 esse?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 317, cy: 234, bw: 438, bh: 233 },
        { text: "\u00c9 a posi\u00e7\u00e3o\rde ficar bem \u00e0 frente\re carregar toda\ra responsabilidade.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 429, cy: 523, bw: 513, bh: 291 },
        { text: "\u00c9 o exato oposto\rdo meu sonho de tornar\ro irm\u00e3o s\u00eanior o poder\rpor tr\u00e1s do mundo\rmarcial ortodoxo!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 400, cy: 1988, bw: 560, bh: 450 },
        { text: "Mas a reputa\u00e7\u00e3o\rdo irm\u00e3o s\u00eanior \u00e9 maior\rque a minha, e as artes\rmarciais dela tamb\u00e9m s\u00e3o\rmais avan\u00e7adas, n\u00e3o s\u00e3o?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 419, cy: 2844, bw: 560, bh: 366 },
        { text: "Ainda n\u00e3o t\u00f4\rpronto pra assumir\ra responsabilidade pela\rmilenar Seita Gongdong\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 498, cy: 4193, bw: 543, bh: 275 },
        { text: "As artes marciais\rde um l\u00edder de seita s\u00e3o\rcertamente importantes\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 322, cy: 4777, bw: 543, bh: 240 },
        { text: "Mas voc\u00ea n\u00e3o precisa\rser extraordinariamente\rhabilidoso.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 496, cy: 6128, bw: 512, bh: 272 },
        { text: "Voc\u00ea j\u00e1 superou\ro n\u00edvel dos artistas\rmarciais comuns o suficiente\rpra conquistar o t\u00edtulo\rde maior artista marcial\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 334, cy: 6845, bw: 560, bh: 336 },
        { text: "Entre a gera\u00e7\u00e3o jovem\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 471, cy: 7149, bw: 518, bh: 180 },
        { text: "Ent\u00e3o t\u00e1 qualificado\rpra se tornar o\rdisc\u00edpulo principal.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 421, cy: 8352, bw: 542, bh: 280 },
        { text: "Mas, mestre,\ros boatos sobre mim\rque circulam por todo\ro mundo marcial n\u00e3o s\u00e3o\rexatamente favor\u00e1veis.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 335, cy: 8952, bw: 560, bh: 404 },
        { text: "Diante dos\rboatos embara\u00e7osos\rde que sou\rum mulherengo\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 501, cy: 9299, bw: 440, bh: 358 },
        { text: "Por favor,\rreconsidere me nomear\rdisc\u00edpulo principal\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 400, cy: 10702, bw: 479, bh: 219 },
        { text: "Cheolsu.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 305, cy: 11251, bw: 423, bh: 180 },
        { text: "Tanto a Jin Hwi quanto\reu sabemos que os boatos\rque circulam sobre voc\u00ea\rn\u00e3o s\u00e3o verdadeiros.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 413, cy: 12976, bw: 560, bh: 334 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/04.psd", items_04);

    // --- 05.psd ---
    var items_05 = [
        { text: "Se voc\u00ea erradicar\ro Culto de Sangue,\rvai se tornar um her\u00f3i\rdo mundo marcial\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 444, cy: 223, bw: 560, bh: 273 },
        { text: "E essas manchas\rv\u00e3o ser naturalmente\resquecidas.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 294, cy: 569, bw: 484, bh: 280 },
        { text: "Olhando mais\radiante, voc\u00ea, Cheolsu,\r\u00e9 a pessoa mais indicada\rpra se tornar o l\u00edder\rda nossa seita.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 412, cy: 2573, bw: 560, bh: 376 },
        { text: "Ha\u2026 Haha\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 489, cy: 3335, bw: 366, bh: 180 },
        { text: "Me ferrei\u2026 N\u00e3o\rimporta o que eu diga,\rele n\u00e3o parece disposto\ra mudar de ideia.", font: "Bang-Zoom!-Italic", size: 33, tracking: 0, color: [0, 0, 0], cx: 441, cy: 4515, bw: 560, bh: 323 },
        { text: "Ainda assim,\rpensando bem\u2026", font: "Bang-Zoom!-Italic", size: 33, tracking: 0, color: [0, 0, 0], cx: 277, cy: 5114, bw: 456, bh: 204 },
        { text: "Tornar-se o disc\u00edpulo\rprincipal n\u00e3o \u00e9 necessariamente\ruma coisa ruim.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 459, cy: 5381, bw: 560, bh: 264 },
        { text: "Se eu me tornar\ro l\u00edder da seita, vou\rpoder ser considerado\roficialmente da mesma\rgera\u00e7\u00e3o que a Imperatriz\rda Espada\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 460, cy: 6726, bw: 560, bh: 382 },
        { text: "Al\u00e9m disso,\rse eu recusar\rainda mais\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 268, cy: 7413, bw: 387, bh: 206 },
        { text: "Como ficaria\ra dignidade do mestre?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 466, cy: 7650, bw: 508, bh: 204 },
        { text: "Voc\u00ea vai, n\u00e9?", font: "HandofSeanPro-Regular", size: 28, tracking: 0, color: [0, 0, 0], cx: 523, cy: 8103, bw: 494, bh: 180 },
        { text: "N\u00e3o tenho escolha\ra n\u00e3o ser aceitar\ressa proposta.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 455, cy: 8737, bw: 504, bh: 204 },
        { text: "Posso dar um jeito de me\rdivertir de alguma forma.", font: "HandofSeanPro-Regular", size: 28, tracking: 0, color: [0, 0, 0], cx: 474, cy: 8902, bw: 560, bh: 257 },
        { text: "J\u00e1 que a vontade\rdo mestre \u00e9 t\u00e3o firme\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 281, cy: 9507, bw: 494, bh: 220 },
        { text: "Obedecerei como seu disc\u00edpulo.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 445, cy: 9759, bw: 425, bh: 180 },
        { text: "Hoho, muito bem.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 303, cy: 11263, bw: 380, bh: 180 },
        { text: "A partir de hoje\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 435, cy: 11791, bw: 383, bh: 188 },
        { text: "Voc\u00ea \u00e9 o\rdisc\u00edpulo principal\rda nossa seita.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 323, cy: 12069, bw: 439, bh: 180 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/05.psd", items_05);

    // --- 06.psd ---
    var items_06 = [
        { text: "Algu\u00e9m como\reu \u00e9 o disc\u00edpulo\rprincipal\u2026?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 442, cy: 1105, bw: 481, bh: 204 },
        { text: "Isso t\u00e1 realmente\rtudo bem?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 1960, bw: 434, bh: 180 },
        { text: "Irm\u00e3o j\u00fanior\u2026\rQuanto tempo\rele vai ficar\rl\u00e1 dentro?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 483, cy: 4759, bw: 418, bh: 227 },
        { text: "S\u00eanior, voc\u00ea\rtava esperando\rpor mim?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 309, cy: 7234, bw: 392, bh: 206 },
        { text: "Irm\u00e3o j\u00fanior, sua\rreuni\u00e3o a s\u00f3s com o\rmestre correu bem?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 395, cy: 7927, bw: 487, bh: 259 },
        { text: "Sim, correu bem.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 315, cy: 9928, bw: 399, bh: 180 },
        { text: "Eu tamb\u00e9m\raceitei o cargo de\rdisc\u00edpulo principal.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 342, cy: 11462, bw: 470, bh: 201 },
        { text: "Sinto muito, irm\u00e3o j\u00fanior.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 269, cy: 12049, bw: 478, bh: 180 },
        { text: "Por passar o meu\rfardo pra voc\u00ea\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 396, cy: 13604, bw: 479, bh: 244 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/06.psd", items_06);

    // --- 07.psd ---
    var items_07 = [
        { text: "Bom\u2026 T\u00e1 tudo bem.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 559, cy: 938, bw: 387, bh: 180 },
        { text: "Acredito que tanto\ro mestre quanto\ro irm\u00e3o s\u00eanior tomaram\ressa decis\u00e3o pelo bem\rda Seita Gongdong.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 376, cy: 1505, bw: 560, bh: 404 },
        { text: "Aham!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 403, cy: 3088, bw: 280, bh: 180 },
        { text: "Irm\u00e3o j\u00fanior,\respero que as Nove\rProv\u00edncias e os Oito\rErmos reconhe\u00e7am o seu\rverdadeiro valor.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 388, cy: 5194, bw: 555, bh: 384 },
        { text: "Afinal, uma esposa\rdeve apoiar o marido.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 473, cy: 5529, bw: 560, bh: 203 },
        { text: "Irm\u00e3o j\u00fanior, meu\rquerido irm\u00e3o j\u00fanior.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 328, cy: 7054, bw: 560, bh: 180 },
        { text: "De agora em\rdiante, vou ajud\u00e1-lo\ra crescer.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 8061, bw: 494, bh: 268 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/07.psd", items_07);

    // --- 08.psd ---
    var items_08 = [
        { text: "Vida longa ao Dem\u00f4nio\rde Sangue! Vida longa ao\rCulto de Sangue! Dez mil\ranos! Dez mil anos! Dez\rmil, dez mil anos!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 400, cy: 215, bw: 560, bh: 355 },
        { text: "Presto minhas\rhomenagens ao Supremo\rDem\u00f4nio de Sangue!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 405, cy: 3228, bw: 552, bh: 312 },
        { text: "Qual \u00e9 a situa\u00e7\u00e3o?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 286, cy: 3825, bw: 335, bh: 180 },
        { text: "Relato humildemente\rque o plano falhou.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 396, cy: 6077, bw: 560, bh: 246 },
        { text: "O Lorde\rDem\u00f4nio do Fluxo\rde Sangue morreu\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 528, cy: 7339, bw: 482, bh: 201 },
        { text: "E todos os ap\u00f3stolos\re tropas enviados\rao Culto Demon\u00edaco\rforam aniquilados.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 415, cy: 7648, bw: 508, bh: 376 },
        { text: "Nunca imaginei\rque a Rainha das Chamas\rJeok Sawol, aquela\rvelha monstra\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 334, cy: 8245, bw: 504, bh: 267 },
        { text: "Tivesse se disfar\u00e7ado\rde jovem artista\rmarcial e se infiltrado\rno Culto Demon\u00edaco.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 501, cy: 10101, bw: 548, bh: 310 },
        { text: "A Rainha das Chamas\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 288, cy: 12009, bw: 354, bh: 180 },
        { text: "Foi um\rfracasso imperdo\u00e1vel.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 371, cy: 13754, bw: 432, bh: 236 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/08.psd", items_08);

    // --- 09.psd ---
    var items_09 = [
        { text: "Vossa Emin\u00eancia, por\rfavor, tenha miseric\u00f3rdia\re perdoe-me!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 416, cy: 1329, bw: 544, bh: 201 },
        { text: "O resultado \u00e9\rdiferente do futuro\rque vislumbrei.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 405, cy: 1999, bw: 560, bh: 204 },
        { text: "O fluxo do Mandato\rCelestial agora\rfoi completamente\rdistorcido.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 406, cy: 4022, bw: 560, bh: 264 },
        { text: "S\u00f3 tem uma pessoa\rque poderia tornar algo\rassim poss\u00edvel\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 389, cy: 4917, bw: 560, bh: 264 },
        { text: "Outra exist\u00eancia\rdesafiadora dos c\u00e9us,\rLee Cheolsu.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 420, cy: 7115, bw: 456, bh: 264 },
        { text: "V\u00e1 pra Seita\rdo Monte Mao.", font: "Dominican", size: 40, tracking: -30, color: [192, 28, 28], cx: 438, cy: 8921, bw: 512, bh: 214 },
        { text: "Enquanto voc\u00ea ganha\rtempo, vou executar o plano\rde conting\u00eancia.", font: "Dominican", size: 40, tracking: -30, color: [192, 28, 28], cx: 427, cy: 11086, bw: 560, bh: 318 },
        { text: "\u00c0s suas ordens!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 292, cy: 11750, bw: 362, bh: 185 },
        { text: "Vou cumprir essa\rmiss\u00e3o sem falhar!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 472, cy: 13176, bw: 552, bh: 254 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/09.psd", items_09);

    // --- 10.psd ---
    var items_10 = [
        { text: "Dois anos\rat\u00e9 que o plano\rde conting\u00eancia seja\rcolocado em a\u00e7\u00e3o!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 333, cy: 36, bw: 439, bh: 180 },
        { text: "N\u00e3o vou desperdi\u00e7ar\rnem um \u00fanico momento\rdesse tempo!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 402, cy: 1184, bw: 544, bh: 204 },
        { text: "Depois da\rmiss\u00e3o ao\rCulto Demon\u00edaco\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 266, cy: 3321, bw: 340, bh: 248 },
        { text: "Dois anos se passaram.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 423, cy: 3556, bw: 440, bh: 198 },
        { text: "Esses\rdois anos\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 255, cy: 5887, bw: 321, bh: 209 },
        { text: "Me transformaram\rnum homem\rcompleto\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 400, cy: 6123, bw: 400, bh: 184 },
        { text: "E em um aut\u00eantico\rdisc\u00edpulo principal\rda Seita Gongdong.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 502, cy: 7465, bw: 512, bh: 260 },
        { text: "O mestre e eu\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 265, cy: 8147, bw: 391, bh: 180 },
        { text: "Decidimos n\u00e3o abrir\ros port\u00f5es da Seita\rGongdong ainda.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 448, cy: 8437, bw: 560, bh: 256 },
        { text: "Embora a Seita\rGongdong agora possa\rser considerada\rtotalmente restaurada\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 348, cy: 10273, bw: 499, bh: 356 },
        { text: "N\u00e3o podemos\rbaixar a guarda\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 501, cy: 10572, bw: 483, bh: 185 },
        { text: "At\u00e9 que a\rcampanha contra\ro Culto de Sangue\rtenha terminado.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 11764, bw: 434, bh: 238 },
        { text: "Gaga, ouvi dizer\rque em Pequim\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 305, cy: 12587, bw: 469, bh: 236 },
        { text: "Sua Alteza,\ra Terceira Princesa,\rfoi oficialmente nomeada\rPrincesa Herdeira.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 453, cy: 12897, bw: 560, bh: 259 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/10.psd", items_10);

    // --- 11.psd ---
    var items_11 = [
        { text: "Isso \u00e9 verdade?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 302, cy: 157, bw: 318, bh: 192 },
        { text: "Aparentemente, esses\rdois anos foram\rsignificativos\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 324, cy: 1429, bw: 517, bh: 180 },
        { text: "N\u00e3o s\u00f3 pra mim, mas\rpra imperatriz tamb\u00e9m.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 3866, bw: 560, bh: 286 },
        { text: "A imperatriz, agora\ratuando como Princesa\rHerdeira, recebeu autoridade\rdo atual imperador\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 447, cy: 5995, bw: 560, bh: 312 },
        { text: "E come\u00e7ou a governar\ro pa\u00eds em seu nome.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 7835, bw: 560, bh: 323 },
        { text: "A primeira ordem\rsecreta enviada\rpela imperatriz\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 274, cy: 10163, bw: 444, bh: 252 },
        { text: "Depois de iniciar\ra reg\u00eancia foi\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 451, cy: 10431, bw: 501, bh: 180 },
        { text: "Yoo Jin-hwi da Seita\rGongdong, ou\u00e7a!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 445, cy: 11933, bw: 560, bh: 216 },
        { text: "Sua Alteza, a Princesa\rHerdeira, deseja\rv\u00ea-la em segredo\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 460, cy: 12703, bw: 560, bh: 294 },
        { text: "Portanto,\rdirija-se \u00e0 Pequim\rimediatamente e receba\rsuas ordens!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 321, cy: 13019, bw: 560, bh: 307 },
        { text: "Convocar o irm\u00e3o\rs\u00eanior pra Pequim.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 476, cy: 14087, bw: 495, bh: 180 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/11.psd", items_11);

    // --- 12.psd ---
    var items_12 = [
        { text: "N\u00e3o consigo imaginar\rpor que ela convocou o irm\u00e3o\rs\u00eanior em vez de mim\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 197, bw: 560, bh: 270 },
        { text: "Mas j\u00e1 que \u00e9\ra ordem da imperatriz,\ra \u00fanica pessoa nesse\rmundo em quem\rconfio plenamente\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 310, cy: 2007, bw: 533, bh: 384 },
        { text: "Acredito que\rela deve ter\rum plano.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 532, cy: 3293, bw: 412, bh: 291 },
        { text: "Dois anos nos quais\ralgumas pessoas fizeram\rum progresso tremendo.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 405, cy: 4142, bw: 560, bh: 264 },
        { text: "Mas ainda tem um problema\rque n\u00e3o consegui resolver\rdurante esse tempo.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 407, cy: 5409, bw: 560, bh: 264 },
        { text: "O selo do Culto de Sangue\rcolocado na Imperatriz\rdem\u00f4nio de m\u00e3os nuas.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 389, cy: 6156, bw: 560, bh: 264 },
        { text: "Pro que t\u00e1\rpor vir\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 295, cy: 8064, bw: 423, bh: 180 },
        { text: "Preciso trazer\ra Imperatriz dem\u00f4nio\rde m\u00e3os nuas pro nosso\rlado, que alcan\u00e7ou\ro Reino Transcendente,\rsem falhas.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 430, cy: 8339, bw: 497, bh: 372 },
        { text: "Existe alguma forma?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 469, cy: 9761, bw: 343, bh: 180 },
        { text: "Hmm?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 408, cy: 12100, bw: 280, bh: 180 },
        { text: "Um pombo-correio\ra essa hora?", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 476, cy: 13179, bw: 509, bh: 232 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/12.psd", items_12);

    // --- 13.psd ---
    var items_13 = [
        { text: "Deve ser\ruma boa not\u00edcia\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 366, cy: 189, bw: 479, bh: 180 },
        { text: "Gaga, chegou um relat\u00f3rio\rde intelig\u00eancia.", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 358, cy: 3245, bw: 520, bh: 225 },
        { text: "Tem uma t\u00e9cnica\rsecreta capaz de remover\ro selo da Imperatriz\rdem\u00f4nio de m\u00e3os nuas\u2026", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 320, cy: 5016, bw: 560, bh: 292 },
        { text: "Dizem que t\u00e1 na Seita\rdo Monte Mao!", font: "Bang-Zoom!-Regular", size: 35, tracking: 0, color: [0, 0, 0], cx: 401, cy: 6301, bw: 470, bh: 241 },
    ];
    processPage("E:/Scan/Verdinha/Eunuco/108/psd_limpos/13.psd", items_13);

    alert("Capítulo 108 letreirado com sucesso com tipografia harmonizada!");
}

main();
