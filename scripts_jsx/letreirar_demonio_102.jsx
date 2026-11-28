// Script de Letreiramento - Demonio Celestial Cap 102
#target photoshop
app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.PIXELS;
app.displayDialogs = DialogModes.NO;

var psdDir = 'E:/Scan/Verdinha/Demonio celestial/102/psd_limpos';

function setAutoLeadingPercentage(layer, percentVal) {
    try {
        var desc = new ActionDescriptor();
        var ref = new ActionReference();
        ref.putEnumerated(charIDToTypeID("TxLr"), charIDToTypeID("Ordn"), charIDToTypeID("Trgt"));
        desc.putReference(charIDToTypeID("null"), ref);
        var textDesc = new ActionDescriptor();
        var pStyleDesc = new ActionDescriptor();
        pStyleDesc.putDouble(stringIDToTypeID("autoLeadingPercentage"), percentVal);
        var pList = new ActionList();
        var rangeDesc = new ActionDescriptor();
        rangeDesc.putInteger(stringIDToTypeID("from"), 0);
        rangeDesc.putInteger(stringIDToTypeID("to"), 9999);
        rangeDesc.putObject(stringIDToTypeID("paragraphStyle"), stringIDToTypeID("paragraphStyle"), pStyleDesc);
        pList.putObject(stringIDToTypeID("paragraphStyleRange"), rangeDesc);
        textDesc.putList(stringIDToTypeID("paragraphStyleRange"), pList);
        desc.putObject(charIDToTypeID("T   "), charIDToTypeID("TxLr"), textDesc);
        executeAction(charIDToTypeID("setd"), desc, DialogModes.NO);
    } catch(e) {}
}

function addText(doc, textStr, fontName, fontSize, colR, colG, colB, left, top, width, height, isJust110, isTT) {
    var artLayer = doc.artLayers.add();
    artLayer.kind = LayerKind.TEXT;
    var txt = artLayer.textItem;
    txt.kind = TextType.PARAGRAPHTEXT;
    txt.position = [left, top];
    txt.width = width;
    txt.height = height;
    try {
        txt.font = fontName;
    } catch(e) {
        txt.font = "Arial";
    }
    txt.size = fontSize;
    txt.justification = Justification.CENTER;
    txt.antiAliasMethod = AntiAlias.SHARP;
    var c = new SolidColor();
    c.rgb.red = colR; c.rgb.green = colG; c.rgb.blue = colB;
    txt.color = c;
    
    if (isTT) {
        try {
            txt.capitalization = TextCase.ALLCAPS;
        } catch(e) {}
    }
    
    txt.contents = textStr;
    
    if (isJust110) {
        txt.autoLeading = false;
        txt.leading = Math.round(fontSize * 1.10 * 10) / 10;
        setAutoLeadingPercentage(artLayer, 1.10);
    } else {
        txt.autoLeading = true;
    }
    return artLayer;
}

function removePreviousTextLayers(doc) {
    for (var i = doc.artLayers.length - 1; i >= 0; i--) {
        if (doc.artLayers[i].kind == LayerKind.TEXT) {
            doc.artLayers[i].remove();
        }
    }
}

// ================= Page 01 =================
var file_01 = new File(psdDir + '/01.psd');
if (file_01.exists) {
    var currentDoc = app.open(file_01);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P01', 'letreirar_p01()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p01() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "3\u2026 6\u2026 7\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 170, 3667, 257, 71, true, false);
    // Balloon 2
    addText(doc, "Par! \u00c9 par!", "CCAdamKubert-Bold", 42, 0, 0, 0, 334, 5638, 338, 77, true, false);
    // Balloon 3
    addText(doc, "O Mestre\rByeok venceu!", "CCAdamKubert-Bold", 44, 0, 0, 0, 150, 6013, 422, 127, true, false);
    // Balloon 4
    addText(doc, "Uaaaau!", "HandofSeanPro-Regular", 28, 0, 0, 0, 298, 6267, 204, 63, false, false);
    // Balloon 5
    addText(doc, "\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 449, 6956, 142, 71, true, false);
    // Balloon 6
    addText(doc, "Mestre Byeok!\rA gente\rvenceu!", "HandofSeanPro-Regular", 28, 0, 0, 0, 144, 8923, 272, 130, false, false);
    // Balloon 7
    addText(doc, "Os dados\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 374, 10857, 291, 71, true, false);
    // Balloon 8
    addText(doc, "N\u00e3o foi\rvoc\u00ea quem\rmexeu neles?", "CCOriginStory-Regular", 35, 0, 0, 0, 161, 11582, 285, 147, true, false);
    // Balloon 9
    addText(doc, "Mas eu\rtinha certeza\u2026\rNaquela hora,\rvoc\u00ea\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 351, 12288, 314, 186, true, false);
    // Balloon 10
    addText(doc, "Eu n\u00e3o\rmexi neles.", "CCOriginStory-Regular", 36, 0, 0, 0, 230, 13864, 332, 111, true, false);
}

// ================= Page 02 =================
var file_02 = new File(psdDir + '/02.psd');
if (file_02.exists) {
    var currentDoc = app.open(file_02);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P02', 'letreirar_p02()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p02() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Em vez\rdisso, eu mexi\rcom voc\u00ea.", "CCOriginStory-Regular", 35, 0, 0, 0, 219, 1250, 364, 147, true, false);
    // Balloon 2
    addText(doc, "\u2026?!!", "CCOriginStory-Regular", 36, 0, 0, 0, 380, 2196, 200, 71, true, false);
    // Balloon 3
    addText(doc, "Do in\u00edcio ao\rfim, fui a \u00fanica\ra mover os dados.", "CCOriginStory-Regular", 35, 0, 0, 0, 138, 3790, 414, 147, true, false);
    // Balloon 4
    addText(doc, "ENT\u00c3O, EU TAVA\u2026\rCAINDO DIRETO\rNAS M\u00c3OS DELE\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 271, 4198, 394, 144, true, true);
    // Balloon 5
    addText(doc, "ORQUESTRANDO\rA MINHA\rPR\u00d3PRIA DERROTA?", "CCOriginStory-Italic", 34, 0, 0, 0, 192, 5646, 425, 144, true, true);
    // Balloon 6
    addText(doc, "Bom! Agora\rque o jogo acabou\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 126, 6802, 360, 108, true, false);
    // Balloon 7
    addText(doc, "Podemos acertar\ras contas?", "CCOriginStory-Regular", 36, 0, 0, 0, 314, 8104, 337, 111, true, false);
    // Balloon 8
    addText(doc, "Senhor, Nok\rCheonhak chegou.", "CCOriginStory-Regular", 36, 0, 0, 0, 186, 12510, 426, 111, true, false);
}

// ================= Page 03 =================
var file_03 = new File(psdDir + '/03.psd');
if (file_03.exists) {
    var currentDoc = app.open(file_03);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P03', 'letreirar_p03()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p03() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Manda ele\rentrar.", "CCOriginStory-Regular", 36, 0, 0, 0, 297, 439, 238, 111, true, false);
    // Balloon 2
    addText(doc, "Eu o sa\u00fado,\rmeu lorde.", "CCOriginStory-Regular", 36, 0, 0, 0, 234, 1978, 345, 111, true, false);
    // Balloon 3
    addText(doc, "Espero que tenha\rpassado bem.", "CCOriginStory-Regular", 36, 0, 0, 0, 222, 3759, 378, 111, true, false);
    // Balloon 4
    addText(doc, "Sim.", "CCOriginStory-Regular", 36, 0, 0, 0, 152, 4661, 227, 71, true, false);
    // Balloon 5
    addText(doc, "Como t\u00e3o\rprogredindo as coisas\rcom as tropas\rque teriam sido\rdeixadas pra tr\u00e1s\rpor Hyeokryeon Hwi\re Hyeokryeon Gyun?", "CCOriginStory-Regular", 34, 0, 0, 0, 124, 4926, 482, 293, true, false);
    // Balloon 6
    addText(doc, "A reorganiza\u00e7\u00e3o\rdelas t\u00e1\rocorrendo sem\rnenhum problema\respec\u00edfico.", "CCOriginStory-Regular", 35, 0, 0, 0, 112, 6960, 393, 224, true, false);
    // Balloon 7
    addText(doc, "Tamb\u00e9m t\u00f4\rseparando aqueles\rque possam\rser \u00fateis.", "CCOriginStory-Regular", 35, 0, 0, 0, 264, 7358, 377, 186, true, false);
    // Balloon 8
    addText(doc, "Todos os homens\rrestantes se juntaram\ra n\u00f3s?", "CCOriginStory-Regular", 35, 0, 0, 0, 129, 8316, 376, 147, true, false);
    // Balloon 9
    addText(doc, "Nem todos.", "CCOriginStory-Regular", 36, 0, 0, 0, 371, 8923, 295, 71, true, false);
    // Balloon 10
    addText(doc, "Alguns se juntaram\r\u00e0 Guilda Mercante\rda Lua Dourada,\rjurando vingar seu\rantigo lorde.", "CCOriginStory-Regular", 34, 0, 0, 0, 167, 10726, 502, 219, true, false);
    // Balloon 11
    addText(doc, "Ving\u00e1-lo?", "CCOriginStory-Regular", 36, 0, 0, 0, 149, 11459, 280, 71, true, false);
    // Balloon 12
    addText(doc, "Sim.", "CCOriginStory-Regular", 36, 0, 0, 0, 178, 13590, 172, 71, true, false);
    // Balloon 13
    addText(doc, "A essa\raltura, eles\rprovavelmente t\u00e3o\ra caminho de atacar\rByeok Taesan\rjunto com a Seita\rdos Nove Drag\u00f5es\rda Guilda Mercante\rda Lua Dourada.", "CCOriginStory-Regular", 34, 0, 0, 0, 190, 13779, 469, 368, true, false);
}

// ================= Page 04 =================
var file_04 = new File(psdDir + '/04.psd');
if (file_04.exists) {
    var currentDoc = app.open(file_04);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P04', 'letreirar_p04()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p04() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Ouvi dizer\rque o l\u00edder\rda guilda mercante,\rPyeong Jarim, ficou\rt\u00e3o furioso por ter\rperdido sua casa\rde apostas que reuniu\rtodos os homens sob\rseu comando.", "CCOriginStory-Regular", 34, 0, 0, 0, 144, 1909, 513, 368, true, false);
    // Balloon 2
    addText(doc, "Ele declarou que,\rdessa vez, pegaria\rByeok Taesan\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 171, 4079, 462, 147, true, false);
    // Balloon 3
    addText(doc, "Heh.", "CCOriginStory-Regular", 36, 0, 0, 0, 459, 5574, 189, 71, true, false);
    // Balloon 4
    addText(doc, "Uahahaha!", "CCAdamKubert-Bold", 44, 0, 0, 0, 244, 6675, 347, 79, true, false);
    // Balloon 5
    addText(doc, "Aqueles tolos\rpat\u00e9ticos acham\rque conseguem\rderrotar Byeok\rTaesan?!", "CCOriginStory-Regular", 35, 0, 0, 0, 146, 8854, 401, 224, true, false);
    // Balloon 6
    addText(doc, "T\u00e3o correndo\r\u00e0s cegas\rpra pr\u00f3pria morte!", "CCOriginStory-Regular", 35, 0, 0, 0, 230, 9366, 438, 147, true, false);
    // Balloon 7
    addText(doc, "\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 190, 10140, 137, 71, true, false);
    // Balloon 8
    addText(doc, "Haah\u2026\rMuito bem.", "CCOriginStory-Regular", 36, 0, 0, 0, 408, 11770, 287, 111, true, false);
    // Balloon 9
    addText(doc, "Se est\u00e3o t\u00e3o\ransiosos pra morrer,\rvou us\u00e1-los\rcom prazer.", "CCOriginStory-Regular", 35, 0, 0, 0, 190, 13842, 450, 186, true, false);
}

// ================= Page 05 =================
var file_05 = new File(psdDir + '/05.psd');
if (file_05.exists) {
    var currentDoc = app.open(file_05);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P05', 'letreirar_p05()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p05() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Enquanto eles\ratacam Byeok\rTaesan, n\u00f3s\ratacaremos Wuhan.", "CCOriginStory-Regular", 35, 0, 0, 0, 194, 167, 416, 186, true, false);
    // Balloon 2
    addText(doc, "N\u00e3o importa\ro qu\u00e3o forte ele\rseja, n\u00e3o pode\restar em dois\rlugares ao\rmesmo tempo.", "CCOriginStory-Regular", 35, 0, 0, 0, 188, 1442, 425, 262, true, false);
    // Balloon 3
    addText(doc, "E agora,\ro que voc\u00ea\rvai fazer,\rByeok Taesan?", "CCOriginStory-Regular", 35, 0, 0, 0, 244, 2455, 369, 186, true, false);
    // Balloon 4
    addText(doc, "Vai lutar\rcontra os inimigos\r\u00e0 sua frente ou\rdefender Wuhan?", "CCOriginStory-Regular", 35, 0, 0, 0, 196, 3441, 408, 186, true, false);
    // Balloon 5
    addText(doc, "GUILDA MERCANTE\rDO C\u00c9U\rSOMBRIO.", "CCTallTales-Regular", 36, 0, 0, 0, 260, 8602, 292, 157, false, true);
}

// ================= Page 06 =================
var file_06 = new File(psdDir + '/06.psd');
if (file_06.exists) {
    var currentDoc = app.open(file_06);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P06', 'letreirar_p06()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p06() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "DESDE QUE VOLTEI\rDO CL\u00c3 HWANGBO,\rMEU CONTROLE\rSOBRE A ENERGIA\rDA ALMA SE TORNOU\rMAIS REFINADO.", "CCOriginStory-Italic", 34, 0, 0, 0, 182, 266, 448, 256, true, true);
    // Balloon 2
    addText(doc, "O HOMEM\rQUE CONHECI L\u00c1\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 238, 1440, 328, 106, true, true);
    // Balloon 3
    addText(doc, "N\u00c3O DESPERDI\u00c7AVA\rNEM UM RESQU\u00cdCIO\rDE ENERGIA\rDA ALMA.", "CCOriginStory-Italic", 34, 0, 0, 0, 212, 3134, 405, 181, true, true);
    // Balloon 4
    addText(doc, "DEPOIS QUE VOLTEI,\rTENTEI APLICAR\rESSE MESMO\rM\u00c9TODO ECON\u00d4MICO\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 223, 3921, 476, 181, true, true);
    // Balloon 5
    addText(doc, "E AGORA\rCONSIGO OCULTAR\rA PRESEN\u00c7A AT\u00c9 MESMO\rDE UMA HOSPEDARIA\rDESSE TAMANHO.", "CCOriginStory-Italic", 34, 0, 0, 0, 130, 5256, 434, 219, true, true);
    // Balloon 6
    addText(doc, "AGORA, S\u00d3\rPRECISO TESTAR AT\u00c9\rQUE PONTO CONSIGO\rENGANAR A PERCEP\u00c7\u00c3O\rDAS PESSOAS\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 238, 5658, 437, 219, true, true);
    // Balloon 7
    addText(doc, "\u2026!!", "CCOriginStory-Regular", 36, 0, 0, 0, 298, 7672, 187, 71, true, false);
    // Balloon 8
    addText(doc, "Haa\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 148, 8528, 204, 71, true, false);
    // Balloon 9
    addText(doc, "Eles n\u00e3o\rconseguem me\rdeixar em paz nem\rpor um momento?", "CCOriginStory-Regular", 35, 0, 0, 0, 282, 9313, 392, 186, true, false);
    // Balloon 10
    addText(doc, "Bom, isso veio\rem boa hora.", "CCOriginStory-Regular", 35, 0, 0, 0, 232, 11979, 357, 108, true, false);
    // Balloon 11
    addText(doc, "Posso aproveitar\ressa chance\rpra testar.", "CCOriginStory-Regular", 35, 0, 0, 0, 233, 12865, 374, 147, true, false);
}

// ================= Page 07 =================
var file_07 = new File(psdDir + '/07.psd');
if (file_07.exists) {
    var currentDoc = app.open(file_07);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P07', 'letreirar_p07()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p07() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "O-O\rque diabos\rt\u00e1 acontecendo?!", "CCAdamKubert-Bold", 42, 0, 0, 0, 330, 4960, 333, 169, true, false);
    // Balloon 2
    addText(doc, "L\u00cdDER DA\rSEITA DOS\rNOVE DRAG\u00d5ES,\rGU CHEOL.", "CCTallTales-Regular", 35, 0, 0, 0, 264, 6160, 307, 196, false, true);
    // Balloon 3
    addText(doc, "Tenho certeza\rde que \u00e9 aqui\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 142, 7120, 356, 108, true, false);
    // Balloon 4
    addText(doc, "Onde diabos\rfoi parar?", "CCOriginStory-Regular", 35, 0, 0, 0, 332, 8507, 334, 108, true, false);
    // Balloon 5
    addText(doc, "Uma guilda\rmercante daquele\rtamanho n\u00e3o sumiria\rsimplesmente da noite\rpro dia\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 204, 9482, 453, 219, true, false);
    // Balloon 6
    addText(doc, "Urgh!", "CCAdamKubert-Bold", 42, 0, 0, 0, 470, 9941, 200, 77, true, false);
    // Balloon 7
    addText(doc, "Ugh\u2026!", "CCOriginStory-Regular", 36, 0, 0, 0, 396, 11480, 222, 71, true, false);
    // Balloon 8
    addText(doc, "L-L\u00edder da\rseita! O\rque houve?!", "CCAdamKubert-Bold", 40, 0, 0, 0, 72, 11915, 312, 163, true, false);
    // Balloon 9
    addText(doc, "Droga, \u00e9\ruma forma\u00e7\u00e3o!", "CCAdamKubert-Bold", 42, 0, 0, 0, 322, 12858, 332, 123, true, false);
    // Balloon 10
    addText(doc, "Tragam\rum mestre\rde\rencantamentos\rimediatamente!", "CCAdamKubert-Bold", 42, 0, 0, 0, 322, 13166, 336, 262, true, false);
}

// ================= Page 08 =================
var file_08 = new File(psdDir + '/08.psd');
if (file_08.exists) {
    var currentDoc = app.open(file_08);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P08', 'letreirar_p08()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p08() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Hmm\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 440, 108, 200, 71, true, false);
    // Balloon 2
    addText(doc, "Que estranho\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 269, 1578, 200, 71, true, false);
    // Balloon 3
    addText(doc, "Isso\u2026 N\u00e3o \u00e9\ruma forma\u00e7\u00e3o.", "CCOriginStory-Regular", 35, 0, 0, 0, 178, 2239, 408, 108, true, false);
    // Balloon 4
    addText(doc, "O qu\u00ea? N\u00e3o \u00e9\ruma forma\u00e7\u00e3o?", "CCAdamKubert-Bold", 42, 0, 0, 0, 214, 3632, 391, 123, true, false);
    // Balloon 5
    addText(doc, "Ent\u00e3o t\u00e1\rme dizendo\rque t\u00e1 simplesmente\rinvis\u00edvel?!", "CCAdamKubert-Bold", 42, 0, 0, 0, 188, 4296, 425, 216, true, false);
    // Balloon 6
    addText(doc, "Sim. N\u00e3o\rtem sinal\rde uma forma\u00e7\u00e3o ou\rde qualquer mecanismo.", "CCOriginStory-Regular", 35, 0, 0, 0, 179, 5521, 442, 186, true, false);
    // Balloon 7
    addText(doc, "Pe\u00e7o desculpas,\rmas n\u00e3o\rsei explicar\resse fen\u00f4meno.", "CCOriginStory-Regular", 35, 0, 0, 0, 188, 6211, 425, 186, true, false);
    // Balloon 8
    addText(doc, "Voc\u00ea\rchama isso\rde explica\u2014", "CCAdamKubert-Bold", 42, 0, 0, 0, 132, 6769, 398, 169, true, false);
    // Balloon 9
    addText(doc, "Hm, l\u00edder\rda seita?", "CCOriginStory-Regular", 36, 0, 0, 0, 184, 7889, 213, 111, true, false);
    // Balloon 10
    addText(doc, "O qu\u00ea?!", "CCAdamKubert-Bold", 44, 0, 0, 0, 464, 8118, 200, 79, true, false);
    // Balloon 11
    addText(doc, "Se n\u00e3o \u00e9\ruma forma\u00e7\u00e3o,\rn\u00e3o podemos s\u00f3\rentrar andando?", "CCOriginStory-Regular", 35, 0, 0, 0, 132, 8380, 399, 186, true, false);
    // Balloon 12
    addText(doc, "S\u00f3 entrar\randando?", "CCOriginStory-Regular", 36, 0, 0, 0, 274, 9230, 291, 111, true, false);
    // Balloon 13
    addText(doc, "ELE TEM\rUM PONTO. N\u00c3O\rSINTO NENHUMA\rENERGIA PARTICULARMENTE\rPERIGOSA.", "CCOriginStory-Italic", 34, 0, 0, 0, 186, 11770, 424, 219, true, true);
    // Balloon 14
    addText(doc, "AL\u00c9M DISSO,\rSE EU VOLTAR\rDE M\u00c3OS VAZIAS,\rO COMANDANTE\rDO ESQUADR\u00c3O VAI\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 210, 13285, 409, 219, true, true);
}

// ================= Page 09 =================
var file_09 = new File(psdDir + '/09.psd');
if (file_09.exists) {
    var currentDoc = app.open(file_09);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P09', 'letreirar_p09()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p09() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Muito bem.", "CCOriginStory-Regular", 36, 0, 0, 0, 186, 116, 229, 71, true, false);
    // Balloon 2
    addText(doc, "Todos os membros\rda Seita\rdos Nove\rDrag\u00f5es, avancem\rcom m\u00e1xima\rvigil\u00e2ncia!", "CCAdamKubert-Bold", 42, 0, 0, 0, 198, 330, 444, 308, true, false);
    // Balloon 3
    addText(doc, "Sim, senhor!", "CCAdamKubert-Bold", 44, 0, 0, 0, 398, 1648, 125, 79, true, false);
    // Balloon 4
    addText(doc, "\u00c9 maior\rdo que\reu esperava.", "CCOriginStory-Regular", 35, 0, 0, 0, 314, 12088, 264, 147, true, false);
    // Balloon 5
    addText(doc, "Vamos nos\rseparar e\rvasculhar a\rpartir daqui.", "CCOriginStory-Regular", 35, 0, 0, 0, 189, 12401, 328, 186, true, false);
    // Balloon 6
    addText(doc, "Terceiro e\rQuarto Drag\u00f5es,\rv\u00e3o pela\rdireita. O\rresto, v\u00e1\rpela esquerda\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 208, 13356, 395, 262, true, false);
    // Balloon 7
    addText(doc, "H\u00e3?", "CCOriginStory-Regular", 36, 0, 0, 0, 498, 13728, 181, 71, true, false);
}

// ================= Page 10 =================
var file_10 = new File(psdDir + '/10.psd');
if (file_10.exists) {
    var currentDoc = app.open(file_10);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P10', 'letreirar_p10()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p10() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "As unidades\rdo Terceiro\re Quarto\rDrag\u00f5es sumiram\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 206, 1463, 389, 186, true, false);
    // Balloon 2
    addText(doc, "A-As outras\runidades\rtamb\u00e9m?!", "CCAdamKubert-Bold", 42, 0, 0, 0, 236, 3166, 344, 169, true, false);
    // Balloon 3
    addText(doc, "O que\rdiabos t\u00e1\racontecendo?!", "CCAdamKubert-Bold", 42, 0, 0, 0, 147, 4001, 317, 169, true, false);
    // Balloon 4
    addText(doc, "Pra onde\rtodo mundo\rsumiu num\respa\u00e7o aberto\rdesses?!", "CCAdamKubert-Bold", 42, 0, 0, 0, 299, 4368, 385, 262, true, false);
    // Balloon 5
    addText(doc, "Eu tamb\u00e9m\rn\u00e3o sei!\rDe repente,\reles simplesmente\u2026", "CCAdamKubert-Bold", 42, 0, 0, 0, 130, 5937, 402, 216, true, false);
    // Balloon 6
    addText(doc, "Bom, os\radvers\u00e1rios foram\rdivididos em\rgrupos adequados.", "CCOriginStory-Regular", 35, 0, 0, 0, 112, 6825, 380, 186, true, false);
    // Balloon 7
    addText(doc, "Isso deve\rrender uma\rdisputa marcial\rbem decente.", "CCOriginStory-Regular", 35, 0, 0, 0, 252, 7209, 378, 186, true, false);
    // Balloon 8
    addText(doc, "Ent\u00e3o, podemos\rcome\u00e7ar?", "CCOriginStory-Regular", 36, 0, 0, 0, 196, 9046, 422, 111, true, false);
    // Balloon 9
    addText(doc, "Q-Quem\rs\u00e3o voc\u00eas?!\rDe onde\rvoc\u00eas surgiram\u2026?", "CCAdamKubert-Bold", 42, 0, 0, 0, 272, 12171, 378, 216, true, false);
    // Balloon 10
    addText(doc, "Harin, chegou\ra hora de testar\ra esgrima\rque voc\u00ea aprimorou.", "CCOriginStory-Regular", 35, 0, 0, 0, 115, 13126, 433, 186, true, false);
}

// ================= Page 11 =================
var file_11 = new File(psdDir + '/11.psd');
if (file_11.exists) {
    var currentDoc = app.open(file_11);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P11', 'letreirar_p11()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p11() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Hehehe\u2026 Eu\rtamb\u00e9m tava\rtorcendo por\risso, Anci\u00e3o.", "CCOriginStory-Regular", 35, 0, 0, 0, 201, 2079, 397, 186, true, false);
    // Balloon 2
    addText(doc, "\u2026?!!", "CCOriginStory-Regular", 36, 0, 0, 0, 518, 2786, 124, 71, true, false);
    // Balloon 3
    addText(doc, "NAQUELA NOITE\u2026", "CCTallTales-Regular", 36, 0, 0, 0, 256, 4876, 298, 71, false, true);
    // Balloon 4
    addText(doc, "O TILINTAR\rDAS L\u00c2MINAS RESSOOU\rSEM PARAR PELO\rCAMPO DE TREINAMENTO\rDA GUILDA MERCANTE\rDO C\u00c9U SOMBRIO.", "CCTallTales-Regular", 35, 0, 0, 0, 136, 5792, 521, 280, false, true);
    // Balloon 5
    addText(doc, "COMPARTILHANDO O\rMESMO ESPA\u00c7O,\rMAS INCAPAZES\rDE SENTIR UNS\rAOS OUTROS\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 172, 8908, 456, 238, false, true);
    // Balloon 6
    addText(doc, "ELES CA\u00cdRAM\u2026", "CCTallTales-Regular", 36, 0, 0, 0, 157, 10147, 264, 71, false, true);
    // Balloon 7
    addText(doc, "SE LEVANTARAM\rNOVAMENTE\u2026", "CCTallTales-Regular", 36, 0, 0, 0, 373, 10647, 328, 114, false, true);
    // Balloon 8
    addText(doc, "ENT\u00c3O CA\u00cdRAM,\rE SE LEVANTARAM\rMAIS UMA VEZ.", "CCTallTales-Regular", 35, 0, 0, 0, 198, 14582, 400, 154, false, true);
}

// ================= Page 12 =================
var file_12 = new File(psdDir + '/12.psd');
if (file_12.exists) {
    var currentDoc = app.open(file_12);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P12', 'letreirar_p12()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p12() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "COMO SE PRA PROVAR\rQUE O TREINO\rDELES N\u00c3O TINHA\rSIDO EM V\u00c3O\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 168, 643, 460, 196, false, true);
    // Balloon 2
    addText(doc, "OS COMPANHEIROS\rDE BYEOK TAESAN\rCONTINUAVAM SUPERANDO\rSEUS LIMITES.", "CCTallTales-Regular", 35, 0, 0, 0, 168, 2466, 463, 196, false, true);
    // Balloon 3
    addText(doc, "AQUELA NOITE\rINTENSA PASSOU\u2026", "CCTallTales-Regular", 36, 0, 0, 0, 126, 3745, 363, 114, false, true);
    // Balloon 4
    addText(doc, "E QUANDO\rA PRIMEIRA LUZ\rSE INFILTROU\rNO C\u00c9U AO LESTE\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 294, 5647, 389, 196, false, true);
    // Balloon 5
    addText(doc, "OS \u00daNICOS AINDA\rDE P\u00c9 NO CAMPO\rDE TREINAMENTO\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 203, 6554, 420, 154, false, true);
    // Balloon 6
    addText(doc, "ERAM O POVO\rDO BYEOK TAESAN.", "CCTallTales-Regular", 36, 0, 0, 0, 172, 13433, 470, 114, false, true);
}

// ================= Page 13 =================
var file_13 = new File(psdDir + '/13.psd');
if (file_13.exists) {
    var currentDoc = app.open(file_13);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P13', 'letreirar_p13()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p13() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Ah, o senhor\rt\u00e1 aqui,\rMestre Byeok!", "CCOriginStory-Regular", 36, 0, 0, 0, 327, 1979, 319, 150, true, false);
    // Balloon 2
    addText(doc, "Olha! No\rfim das\rcontas, n\u00f3s\u2014", "CCOriginStory-Regular", 36, 0, 0, 0, 289, 3067, 351, 150, true, false);
    // Balloon 3
    addText(doc, "Harin, voc\u00ea\rainda tem o h\u00e1bito\rde avan\u00e7ar\rsem pensar.", "CCOriginStory-Regular", 35, 0, 0, 0, 233, 3738, 451, 186, true, false);
    // Balloon 4
    addText(doc, "O qu\u00ea?", "CCOriginStory-Regular", 36, 0, 0, 0, 101, 4904, 224, 71, true, false);
    // Balloon 5
    addText(doc, "Na Chunggil,\rdesde que aprendeu\ra Espada da Mente,\rvoc\u00ea ficou fixado\rdemais nesse\r\u00fanico golpe.", "CCOriginStory-Regular", 34, 0, 0, 0, 231, 5380, 450, 256, true, false);
    // Balloon 6
    addText(doc, "B-Bom\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 157, 5950, 200, 71, true, false);
    // Balloon 7
    addText(doc, "E mais importante,\rpor que insistir\rem aguentar\rtodos os ataques\rque o advers\u00e1rio\rdesfere contra voc\u00ea?", "CCOriginStory-Regular", 34, 0, 0, 0, 115, 7548, 463, 256, true, false);
    // Balloon 8
    addText(doc, "Tudo o\rque precisa\rfazer \u00e9\racert\u00e1-los antes\rque eles\rte acertem.", "CCOriginStory-Regular", 35, 0, 0, 0, 333, 7946, 348, 262, true, false);
    // Balloon 9
    addText(doc, "Todos voc\u00eas\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 82, 9318, 233, 71, true, false);
    // Balloon 10
    addText(doc, "Se continuarem\rassim,\rv\u00e3o acabar\rmorrendo.", "CCOriginStory-Regular", 35, 0, 0, 0, 329, 10524, 343, 186, true, false);
    // Balloon 11
    addText(doc, "Haa\u2026", "HandofSeanPro-Regular", 28, 0, 0, 0, 250, 12062, 200, 63, false, false);
    // Balloon 12
    addText(doc, "Bom, ainda\rassim\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 179, 13329, 309, 111, true, false);
    // Balloon 13
    addText(doc, "Pelo menos\ragora podem\rse chamar de meus\rhomens sem\rme envergonhar.", "CCOriginStory-Regular", 34, 0, 0, 0, 251, 13636, 399, 219, true, false);
}

// ================= Page 14 =================
var file_14 = new File(psdDir + '/14.psd');
if (file_14.exists) {
    var currentDoc = app.open(file_14);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P14', 'letreirar_p14()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p14() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "E-Ele elogiou\ra gente,\rn\u00e3o elogiou?", "CCOriginStory-Regular", 35, 0, 0, 0, 146, 3282, 309, 147, true, false);
    // Balloon 2
    addText(doc, "N\u00e3o tenho\rcerteza. Acho\rque sim?", "CCOriginStory-Regular", 35, 0, 0, 0, 385, 4248, 314, 147, true, false);
    // Balloon 3
    addText(doc, "Ele tamb\u00e9m\rpareceu\rum pouco\rirritado.", "HandofSeanPro-Regular", 28, 0, 0, 0, 244, 4404, 237, 164, false, false);
    // Balloon 4
    addText(doc, "AQUELA EXPRESS\u00c3O\rNO ROSTO\rDELE AGORA\rH\u00c1 POUCO\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 392, 4889, 269, 181, true, true);
    // Balloon 5
    addText(doc, "QUANDO EU\rERA PEQUENA, EU\rVIA ISSO DE VEZ\rEM QUANDO, MAS S\u00d3\rQUANDO ELE TAVA\rREALMENTE FELIZ.", "CCOriginStory-Italic", 34, 0, 0, 0, 210, 6112, 413, 256, true, true);
    // Balloon 6
    addText(doc, "A PARTIR DE CERTO\rMOMENTO, ELE\rPAROU COMPLETAMENTE\rDE FAZER\rESSA CARA.", "CCOriginStory-Italic", 34, 0, 0, 0, 298, 7307, 380, 219, true, true);
    // Balloon 7
    addText(doc, "EU FICAVA\rPREOCUPADA\rEM SEGREDO\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 304, 8320, 354, 144, true, true);
    // Balloon 8
    addText(doc, "MAS AGORA\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 159, 9429, 280, 69, true, true);
    // Balloon 9
    addText(doc, "ELE FINALMENTE\rT\u00c1 SORRINDO DESSE\rJEITO DE NOVO.", "CCOriginStory-Italic", 34, 0, 0, 0, 208, 10426, 394, 144, true, true);
    // Balloon 10
    addText(doc, "QUE AL\u00cdVIO.", "CCOriginStory-Italic", 35, 0, 0, 0, 234, 12390, 244, 70, true, true);
}

// ================= Page 15 =================
var file_15 = new File(psdDir + '/15.psd');
if (file_15.exists) {
    var currentDoc = app.open(file_15);
    currentDoc.suspendHistory('Letreirar Demonio Celestial P15', 'letreirar_p15()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p15() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Ent\u00e3o essa\r\u00e9 Wuhan.", "CCOriginStory-Regular", 36, 0, 0, 0, 376, 1733, 298, 111, true, false);
    // Balloon 2
    addText(doc, "Byeok Taesan.\rEnquanto voc\u00ea\restiver fora, vou\rdestruir tudo\ro que voc\u00ea preza.", "CCOriginStory-Regular", 35, 0, 0, 0, 112, 3659, 442, 224, true, false);
    // Balloon 3
    addText(doc, "Quando voc\u00ea\rvoltar\u2026 N\u00e3o vai\rrestar nada.", "CCOriginStory-Regular", 35, 0, 0, 0, 188, 5680, 425, 147, true, false);
}
