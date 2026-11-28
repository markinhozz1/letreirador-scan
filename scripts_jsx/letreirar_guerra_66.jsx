// Script de Letreiramento - Guerra dos Corpos Cap 66
#target photoshop
app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.PIXELS;
app.displayDialogs = DialogModes.NO;

var psdDir = 'E:/Scan/Verdinha/guerra dos corpos/66/psd_limpos';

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
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P01', 'letreirar_p01()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p01() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "AQUELA BREVE\rABERTURA\u2026", "SSRosehip-Regular", 36, 0, 0, 0, 274, 1354, 271, 114, false, true);
    // Balloon 2
    addText(doc, "SE TORNOU\rA COISA\rQUE DECIDIU\rO DESFECHO\rDA PARTIDA.", "SSRosehip-Regular", 36, 0, 0, 0, 258, 5211, 332, 244, false, true);
    // Balloon 3
    addText(doc, "Haha\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 365, 11146, 196, 71, true, false);
    // Balloon 4
    addText(doc, "Haha\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 557, 11559, 187, 71, true, false);
}

// ================= Page 02 =================
var file_02 = new File(psdDir + '/02.psd');
if (file_02.exists) {
    var currentDoc = app.open(file_02);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P02', 'letreirar_p02()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p02() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "O CAVALEIRO\rDO BORAK N\u00c3O\rCONSEGUIU AGUENTAR\rA VELOCIDADE\rQUE SUPERAVA\rA VELOCIDADE\rDO SOM.", "SSRosehip-Regular", 35, 0, 0, 0, 187, 7722, 406, 322, false, true);
    // Balloon 2
    addText(doc, "N\u00c3O\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 377, 8962, 146, 69, true, true);
    // Balloon 3
    addText(doc, "MESMO QUE\rO SEU\rCORPO ESTIVESSE\rIMPEC\u00c1VEL\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 179, 9510, 309, 181, true, true);
    // Balloon 4
    addText(doc, "NAQUELE BREVE\rINSTANTE\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 138, 11596, 238, 106, true, true);
    // Balloon 5
    addText(doc, "O SHIRAK\rJ\u00c1 TINHA\rCALCULADO TUDO\rE ESTAVA\rCOMPLETAMENTE\rPREPARADO.", "CCOriginStory-Italic", 34, 0, 0, 0, 393, 11797, 284, 256, true, true);
    // Balloon 6
    addText(doc, "MAS, NO FIM\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 268, 12591, 187, 69, true, true);
    // Balloon 7
    addText(doc, "NA MINHA\rOPINI\u00c3O, VOC\u00ca\rN\u00c3O PODERIA\rSE TORNAR\rO VENCEDOR\rAPENAS SENDO\rO MAIS R\u00c1PIDO.", "CCOriginStory-Italic", 34, 0, 0, 0, 233, 13689, 377, 293, true, true);
}

// ================= Page 03 =================
var file_03 = new File(psdDir + '/03.psd');
if (file_03.exists) {
    var currentDoc = app.open(file_03);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P03', 'letreirar_p03()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p03() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Sr. Borak,\rent\u00e3o voc\u00ea\restava aqui!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 232, 176, 409, 169, true, false);
    // Balloon 2
    addText(doc, "S-Shirak?! O\rque te traz\rat\u00e9 aqui\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 207, 1730, 308, 150, true, false);
    // Balloon 3
    addText(doc, "Aquilo foi\rincr\u00edvel!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 241, 2906, 247, 123, true, false);
    // Balloon 4
    addText(doc, "Foi\rrealmente,\rrealmente\ruma partida\rincr\u00edvel!!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 383, 3148, 342, 262, true, false);
    // Balloon 5
    addText(doc, "Se me permite\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 105, 4006, 240, 71, true, false);
    // Balloon 6
    addText(doc, "Eu gostaria\rde conversar\rsobre v\u00e1rias\rcoisas\rcom voc\u00ea\re receber\ralguns conselhos\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 322, 4174, 354, 301, true, false);
    // Balloon 7
    addText(doc, "Tudo bem\rpor voc\u00ea?!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 310, 5593, 328, 123, true, false);
    // Balloon 8
    addText(doc, "\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 510, 6870, 96, 71, true, false);
    // Balloon 9
    addText(doc, "Voc\u00ea aplicou\ro conceito\rde uma\rpulga?", "CCOriginStory-Regular", 36, 0, 0, 0, 236, 8234, 311, 190, true, false);
    // Balloon 10
    addText(doc, "S-Sim\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 439, 8962, 200, 71, true, false);
    // Balloon 11
    addText(doc, "Ao inv\u00e9s\rde utilizar\ros m\u00fasculos\rsimplesmente como\ruma for\u00e7a\rde tra\u00e7\u00e3o, eu\ras usei como\rum \u201creservat\u00f3rio\rel\u00e1stico\u201d que\rguarda energia\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 116, 9902, 391, 406, true, false);
    // Balloon 12
    addText(doc, "Assim como\ruma pulga\rcomprime a sua\rfor\u00e7a em uma\rprote\u00edna chamada\rde \u201cresilina\u201d\re a libera\rde uma \u00fanica vez.", "CCOriginStory-Regular", 34, 0, 0, 0, 325, 10299, 410, 331, true, false);
    // Balloon 13
    addText(doc, "Eu condensei\ra energia\rnos tend\u00f5es\re as usei\rcomo molas.", "CCOriginStory-Regular", 35, 0, 0, 0, 358, 12013, 301, 224, true, false);
    // Balloon 14
    addText(doc, "N\u00e3o\ruma contra\u00e7\u00e3o\rdos m\u00fasculos,\rmas usando\rresposta el\u00e1stica\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 104, 12764, 369, 224, true, false);
    // Balloon 15
    addText(doc, "Essa \u00e9\ruma ideia\rextraordin\u00e1ria.", "CCOriginStory-Regular", 36, 0, 0, 0, 458, 13079, 236, 150, true, false);
    // Balloon 16
    addText(doc, "Talvez usando\ruma estrutura\rde cavidade nasal\rde um falc\u00e3o\rpra criar\rv\u00f3rtices no fluxo\rde ar\rdos arredores\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 264, 13858, 370, 331, true, false);
}

// ================= Page 04 =================
var file_04 = new File(psdDir + '/04.psd');
if (file_04.exists) {
    var currentDoc = app.open(file_04);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P04', 'letreirar_p04()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p04() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Ah!! Eu\rtamb\u00e9m tentei\risso, mas\rnessa parte\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 382, 139, 320, 186, true, false);
    // Balloon 2
    addText(doc, "Oh,\rcertamente\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 135, 1124, 241, 111, true, false);
    // Balloon 3
    addText(doc, "Obrigado!!!", "CCJimLee-BoldItalic", 44, 0, 0, 0, 236, 7364, 325, 79, true, false);
    // Balloon 4
    addText(doc, "J\u00e1 faz\rmuito tempo\rdesde que tive\ruma conversa\rque fluiu t\u00e3o\rbem assim.", "CCOriginStory-Regular", 35, 0, 0, 0, 84, 8887, 344, 262, true, false);
    // Balloon 5
    addText(doc, "Eu aprendi\rmuito gra\u00e7as\ra voc\u00ea.", "CCOriginStory-Regular", 36, 0, 0, 0, 438, 9213, 290, 150, true, false);
    // Balloon 6
    addText(doc, "EU\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 296, 11160, 223, 69, true, true);
    // Balloon 7
    addText(doc, "Fui \u00fatil\rpra voc\u00ea?", "CCOriginStory-Regular", 36, 0, 0, 0, 180, 12759, 408, 111, true, false);
    // Balloon 8
    addText(doc, "Com certeza!!", "CCJimLee-BoldItalic", 44, 0, 0, 0, 227, 13560, 316, 79, true, false);
}

// ================= Page 05 =================
var file_05 = new File(psdDir + '/05.psd');
if (file_05.exists) {
    var currentDoc = app.open(file_05);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P05', 'letreirar_p05()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p05() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Voc\u00ea \u00e9\rum dos\rmaiores\rnecromantes que\rj\u00e1 conheci!", "CCJimLee-BoldItalic", 38, 0, 0, 0, 270, 853, 321, 240, true, false);
    // Balloon 2
    addText(doc, "Espero poder\rlutar contra\rvoc\u00ea de novo\ralgum dia.", "CCOriginStory-Regular", 36, 0, 0, 0, 182, 1611, 376, 190, true, false);
    // Balloon 3
    addText(doc, "O que planeja\rfazer agora?", "CCOriginStory-Regular", 36, 0, 0, 0, 399, 2715, 264, 111, true, false);
    // Balloon 4
    addText(doc, "AGORA\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 191, 4730, 202, 69, true, true);
    // Balloon 5
    addText(doc, "A MINHA VIDA\rINTEIRA\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 302, 6646, 256, 106, true, true);
    // Balloon 6
    addText(doc, "TUDO QUE EU\rQUERIA ERA ME\rTORNAR ALGU\u00c9M\rCOMO VOC\u00ca.", "CCOriginStory-Italic", 34, 0, 0, 0, 229, 8397, 376, 181, true, true);
    // Balloon 7
    addText(doc, "MAS ME FALTAVA\rHABILIDADE\rPRA ISSO\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 94, 9199, 298, 144, true, true);
    // Balloon 8
    addText(doc, "ACHO\rQUE S\u00d3\rAGORA CONSIGO\rENXERGAR ISSO\rCLARAMENTE.", "CCOriginStory-Italic", 34, 0, 0, 0, 378, 9446, 331, 219, true, true);
    // Balloon 9
    addText(doc, "MESMO ASSIM\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 290, 10582, 223, 69, true, true);
    // Balloon 10
    addText(doc, "J\u00c1 QUE EU FUI CAPAZ\rDE SER RECONHECIDO\rPOR VOC\u00ca\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 200, 11323, 422, 144, true, true);
}

// ================= Page 06 =================
var file_06 = new File(psdDir + '/06.psd');
if (file_06.exists) {
    var currentDoc = app.open(file_06);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P06', 'letreirar_p06()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p06() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "NESTE MOMENTO,\rEU ME SINTO\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 146, 12107, 349, 106, true, true);
    // Balloon 2
    addText(doc, "A PESSOA\rMAIS FELIZ\rDO MUNDO.", "CCOriginStory-Italic", 35, 0, 0, 0, 290, 13320, 289, 147, true, true);
    // Balloon 3
    addText(doc, "J\u00e1 se decidiu?", "CCOriginStory-Regular", 36, 0, 0, 0, 242, 4078, 331, 71, true, false);
    // Balloon 4
    addText(doc, "Sim.", "CCOriginStory-Regular", 36, 0, 0, 0, 311, 4855, 212, 71, true, false);
    // Balloon 5
    addText(doc, "Esse \u00e9\ro mais longe\rque vou.", "CCOriginStory-Regular", 36, 0, 0, 0, 148, 6402, 266, 150, true, false);
    // Balloon 6
    addText(doc, "A minha luta.", "CCOriginStory-Regular", 36, 0, 0, 0, 375, 6687, 237, 71, true, false);
    // Balloon 7
    addText(doc, "POR QUE\rEU DEMOREI\rTANTO TEMPO\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 250, 8377, 280, 144, true, true);
    // Balloon 8
    addText(doc, "PRA CHEGAR\rA ESSA DECIS\u00c3O?", "CCOriginStory-Italic", 34, 0, 0, 0, 259, 9543, 295, 106, true, true);
    // Balloon 9
    addText(doc, "Ainda assim, foi\ruma luta divertida,\rn\u00e3o foi?", "CCOriginStory-Regular", 36, 0, 0, 0, 180, 11649, 452, 150, true, false);
    // Balloon 10
    addText(doc, "Diver\u2026 tido\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 215, 13270, 273, 71, true, false);
    // Balloon 11
    addText(doc, "Est\u00e1 me\rperguntando se\ra luta\rfoi divertida?", "CCOriginStory-Regular", 36, 0, 0, 0, 240, 14312, 356, 190, true, false);
}

// ================= Page 07 =================
var file_07 = new File(psdDir + '/07.psd');
if (file_07.exists) {
    var currentDoc = app.open(file_07);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P07', 'letreirar_p07()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p07() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Sim.", "CCOriginStory-Regular", 36, 0, 0, 0, 290, 6680, 200, 71, true, false);
    // Balloon 2
    addText(doc, "Sim, foi uma\rluta divertida.", "CCOriginStory-Regular", 36, 0, 0, 0, 220, 8229, 358, 111, true, false);
    // Balloon 3
    addText(doc, "Que tipo\rde luta\rvoc\u00ea espera\rna pr\u00f3xima vez?", "CCOriginStory-Regular", 36, 0, 0, 0, 109, 10100, 293, 190, true, false);
    // Balloon 4
    addText(doc, "Tem uma\rcoisa que\reu gostaria\rde tentar.\r\u00c9 relacionado\raos necromantes\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 313, 10679, 332, 256, true, false);
    // Balloon 5
    addText(doc, "Mas n\u00e3o\rtenho certeza\rse vai\rdar certo\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 476, 11063, 242, 181, true, false);
    // Balloon 6
    addText(doc, "N\u00e3o\rse preocupe~", "CDXAmraam-Regular", 34, 0, 0, 0, 125, 11493, 200, 106, true, false);
    // Balloon 7
    addText(doc, "Do jeito\rque est\u00e1\ragora, voc\u00ea vai\rficar bem.", "CCOriginStory-Regular", 35, 0, 0, 0, 240, 12976, 353, 186, true, false);
    // Balloon 8
    addText(doc, "Eu n\u00e3o\rentendo.", "CCOriginStory-Regular", 36, 0, 0, 0, 290, 14270, 200, 111, true, false);
}

// ================= Page 08 =================
var file_08 = new File(psdDir + '/08.psd');
if (file_08.exists) {
    var currentDoc = app.open(file_08);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P08', 'letreirar_p08()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p08() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Por que\rparar depois\rde chegar\rt\u00e3o longe?", "CCOriginStory-Regular", 36, 0, 0, 0, 88, 569, 298, 190, true, false);
    // Balloon 2
    addText(doc, "Sinto que\rvoc\u00ea poderia\rfazer ainda\rmelhor da\rpr\u00f3xima vez.", "CCOriginStory-Regular", 35, 0, 0, 0, 426, 812, 273, 224, true, false);
    // Balloon 3
    addText(doc, "Pr\u00f3xima vez?", "CCOriginStory-Regular", 36, 0, 0, 0, 136, 1978, 256, 71, true, false);
    // Balloon 4
    addText(doc, "\u201cNa pr\u00f3xima\rvez vai\rser diferente.\u201d,\r\u201cNa pr\u00f3xima\rvez vai\rser melhor.\u201d", "CCOriginStory-Regular", 35, 0, 0, 0, 110, 2517, 356, 262, true, false);
    // Balloon 5
    addText(doc, "Sabe quantos\ranos eu\rdesperdicei\rpensando\rnesse tipo\rde coisa?", "CCOriginStory-Regular", 35, 0, 0, 0, 376, 3582, 298, 262, true, false);
    // Balloon 6
    addText(doc, "E n\u00e3o\racho que eu\rconsiga fazer\rmelhor do\rque isso.", "CCOriginStory-Regular", 35, 0, 0, 0, 137, 4206, 271, 224, true, false);
    // Balloon 7
    addText(doc, "Agora, eu\rme sinto\restranhamente\raliviado.", "CCOriginStory-Regular", 36, 0, 0, 0, 398, 5314, 287, 190, true, false);
    // Balloon 8
    addText(doc, "Voc\u00ea lutou\rmelhor do\rque qualquer\rum.", "CCOriginStory-Regular", 36, 0, 0, 0, 231, 6969, 237, 190, true, false);
    // Balloon 9
    addText(doc, "Borak.", "CCOriginStory-Regular", 36, 0, 0, 0, 454, 7234, 200, 71, true, false);
    // Balloon 10
    addText(doc, "Vem aqui.", "CCOriginStory-Regular", 36, 0, 0, 0, 215, 9417, 251, 71, true, false);
    // Balloon 11
    addText(doc, "Isso n\u00e3o\rparece et\u00e9reo?", "CCOriginStory-Regular", 36, 0, 0, 0, 86, 10673, 293, 111, true, false);
    // Balloon 12
    addText(doc, "Esse \u00e9\ro melhor lugar\ronde voc\u00ea\rconsegue ver\ra cidade toda.", "CCOriginStory-Regular", 35, 0, 0, 0, 372, 12090, 339, 224, true, false);
    // Balloon 13
    addText(doc, "Eu vinha\raqui toda\rnoite e olhava\rpra cidade sob\ros meus p\u00e9s\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 139, 12978, 348, 219, true, false);
    // Balloon 14
    addText(doc, "Como se eu\rfosse uma\rgrande pessoa.", "CCOriginStory-Regular", 35, 0, 0, 0, 130, 14158, 329, 147, true, false);
    // Balloon 15
    addText(doc, "E preenchi\ra minha\rautoestima\rinsignificante.", "CCOriginStory-Regular", 35, 0, 0, 0, 378, 14462, 305, 186, true, false);
}

// ================= Page 09 =================
var file_09 = new File(psdDir + '/09.psd');
if (file_09.exists) {
    var currentDoc = app.open(file_09);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P09', 'letreirar_p09()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p09() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "Mas quanto\rmais eu\rfazia isso\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 165, 178, 235, 147, true, false);
    // Balloon 2
    addText(doc, "Farfalha", "DJBJournalingFont", 28, 0, 0, 0, 650, 922, 130, 63, false, false);
    // Balloon 3
    addText(doc, "Eu odiava\ro mundo\rpor n\u00e3o me dar\ruma chance\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 110, 1592, 313, 186, true, false);
    // Balloon 4
    addText(doc, "Culpava o mundo\rpor n\u00e3o\rme reconhecer\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 127, 2920, 365, 147, true, false);
    // Balloon 5
    addText(doc, "E desprezava\ro meu\reu pat\u00e9tico.", "CCOriginStory-Regular", 35, 0, 0, 0, 418, 3255, 279, 147, true, false);
    // Balloon 6
    addText(doc, "Me encolhendo\renquanto olhava\ras costas\rdaqueles\rque passavam\rna minha\rfrente.", "CCOriginStory-Regular", 34, 0, 0, 0, 116, 4751, 301, 293, true, false);
    // Balloon 7
    addText(doc, "E sofri\rpor causa disso.", "CCOriginStory-Regular", 35, 0, 0, 0, 434, 5081, 227, 108, true, false);
    // Balloon 8
    addText(doc, "Eu odiei\rDeus e o mundo\rque me causou\ressa dor\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 170, 5735, 335, 186, true, false);
    // Balloon 9
    addText(doc, "Eu me\resforcei\rdesesperadamente\rtoda noite.", "CCOriginStory-Regular", 35, 0, 0, 0, 360, 6911, 337, 186, true, false);
    // Balloon 10
    addText(doc, "Aquele que\rme causou\ressa dor\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 186, 7685, 264, 147, true, false);
    // Balloon 11
    addText(doc, "N\u00e3o foi\rDeus e nem\ro mundo.", "CCOriginStory-Regular", 35, 0, 0, 0, 378, 8575, 288, 147, true, false);
    // Balloon 12
    addText(doc, "Aquele\rque continuava\rsegurando\ressa dor\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 315, 10058, 327, 186, true, false);
    // Balloon 13
    addText(doc, "Era eu mesmo.", "CCOriginStory-Regular", 36, 0, 0, 0, 290, 13218, 234, 71, true, false);
}

// ================= Page 10 =================
var file_10 = new File(psdDir + '/10.psd');
if (file_10.exists) {
    var currentDoc = app.open(file_10);
    currentDoc.suspendHistory('Letreirar Guerra dos Corpos P10', 'letreirar_p10()');
    currentDoc.save();
    currentDoc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p10() {
    var doc = app.activeDocument;
    removePreviousTextLayers(doc);
    // Balloon 1
    addText(doc, "ALGO QUE PODERIA\rSE DISSIPAR\rSE EU SOLTASSE.", "CCOriginStory-Italic", 34, 0, 0, 0, 143, 1140, 532, 144, true, true);
    // Balloon 2
    addText(doc, "Como seu\rprimeiro companheiro,\re agora\rcomo algu\u00e9m\rque est\u00e1\rindo embora\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 215, 3640, 374, 256, true, false);
    // Balloon 3
    addText(doc, "Tem uma coisa\rque eu gostaria\rde te pedir\rpela primeira\re \u00faltima vez.", "CCOriginStory-Regular", 35, 0, 0, 0, 336, 4940, 377, 224, true, false);
    // Balloon 4
    addText(doc, "Pode fazer\risso por mim?", "CCOriginStory-Regular", 36, 0, 0, 0, 218, 5797, 309, 111, true, false);
    // Balloon 5
    addText(doc, "O que deseja?", "CCOriginStory-Regular", 36, 0, 0, 0, 230, 8176, 339, 71, true, false);
}
