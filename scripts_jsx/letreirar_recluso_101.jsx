// Script de Letreiramento - Recluso Supremo Cap 101
// Configurado com Justificacao / AutoLeading 110% em Falas Normais, Pensamentos e Gritos
#target photoshop
app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.PIXELS;
app.displayDialogs = DialogModes.NO;

var psdDir = 'E:/Scan/Verdinha/Recluso supremo/101';

function setAutoLeadingPercentage(doc, layer, percentVal) {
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

function addText(doc, textStr, fontName, fontSize, colR, colG, colB, left, top, width, height, isJust110) {
    var artLayer = doc.artLayers.add();
    artLayer.kind = LayerKind.TEXT;
    var txt = artLayer.textItem;
    txt.kind = TextType.PARAGRAPHTEXT;
    txt.position = [left, top];
    txt.width = width;
    txt.height = height;
    txt.font = fontName;
    txt.size = fontSize;
    txt.justification = Justification.CENTER;
    txt.antiAliasMethod = AntiAlias.SHARP;
    var c = new SolidColor();
    c.rgb.red = colR; c.rgb.green = colG; c.rgb.blue = colB;
    txt.color = c;
    txt.contents = textStr;
    
    if (isJust110) {
        txt.autoLeading = false;
        txt.leading = Math.round(fontSize * 1.10 * 10) / 10;
        setAutoLeadingPercentage(doc, artLayer, 1.10);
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
    var doc = app.open(file_01);
    doc.suspendHistory('Atualizar Tipografia 110% P01', 'letreirar_p01(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p01(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: false)
    addText(doc, "[UMA DUNGEON FOI DESCOBERTA.]", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 99, 2152, 417, 194, false);
    // Balloon 2 (just110: false)
    addText(doc, "[UMA DUNGEON FOI DESCOBERTA.]", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 319, 2461, 377, 180, false);
    // Balloon 3 (just110: false)
    addText(doc, "[UMA DUNGEON FOI DESCOBERTA.]", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 140, 2776, 329, 164, false);
    // Balloon 4 (just110: false)
    addText(doc, "DEPOIS QUE A MASSA DE SANGUE EXPLODIU E SEUS FRAGMENTOS CHOVERAM PELO MEU TERRIT\u00d3RIO\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 59, 5166, 561, 274, false);
    // Balloon 5 (just110: false)
    addText(doc, "NOVAS DUNGEONS COME\u00c7ARAM A SURGIR POR TODOS OS CANTOS\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 241, 7116, 477, 218, false);
    // Balloon 6 (just110: true)
    addText(doc, "MOSTRAR INFORMA\u00c7\u00d5ES DA DUNGEON.", "CCFontropolis-Regular", 36, 0, 0, 0, 199, 9289, 400, 150, true);
    // Balloon 7 (just110: false)
    addText(doc, "[DUNGEON RANK C]\r- CIDADE DOS VAMPIROS DE N\u00cdVEL INTERMEDI\u00c1RIO (0/20)", "GloucesterMT-ExtraCondensed", 46, 255, 255, 255, 130, 10363, 654, 406, false);
    // Balloon 8 (just110: true)
    addText(doc, "CIDADE DOS VAMPIROS DE N\u00cdVEL M\u00c9DIO?", "CCFontropolis-Regular", 36, 0, 0, 0, 360, 11299, 354, 212, true);
    // Balloon 9 (just110: true)
    addText(doc, "UMA DUNGEON DE RANK C.", "CCFontropolis-Regular", 36, 0, 0, 0, 127, 12203, 257, 175, true);
    // Balloon 10 (just110: false)
    addText(doc, "JULGANDO PELO NOME, PARECE SER UMA DUNGEON HABITADA POR VAMPIROS DE N\u00cdVEL M\u00c9DIO\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 258, 13464, 464, 302, false);
}

// ================= Page 02 =================
var file_02 = new File(psdDir + '/02.psd');
if (file_02.exists) {
    var doc = app.open(file_02);
    doc.suspendHistory('Atualizar Tipografia 110% P02', 'letreirar_p02(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p02(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: false)
    addText(doc, "MAS, APESAR DE EU N\u00c3O FAZER IDEIA DO QUE T\u00c1 ACONTECENDO POR AQUI\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 28, 106, 502, 219, false);
    // Balloon 2 (just110: false)
    addText(doc, "ISSO PODE N\u00c3O SER T\u00c3O RUIM QUANTO PENSEI\u2026?", "CCTallTales-Regular", 35, 0, 0, 0, 180, 1882, 438, 238, false);
    // Balloon 3 (just110: false)
    addText(doc, "VAMPIROS DE N\u00cdVEL M\u00c9DIO COSTUMAM SER MONSTROS ACIMA DO N\u00cdVEL 30.", "CCTallTales-Regular", 35, 0, 0, 0, 134, 4036, 552, 218, false);
    // Balloon 4 (just110: false)
    addText(doc, "NATURALMENTE, OS N\u00cdVEIS ELEVADOS SIGNIFICAM UMA QUANTIA GENEROSA DE EXP E FUNDOS DE RECOMPENSA\u2026", "CCTallTales-Regular", 34, 0, 0, 0, 78, 4845, 508, 274, false);
    // Balloon 5 (just110: false)
    addText(doc, "E, PELA MINHA EXPERI\u00caNCIA, CONCLUIR NOVAS DUNGEONS COSTUMA RENDER UMA QUANTIDADE GENEROSA DE CRISTAIS.", "CCTallTales-Regular", 34, 0, 0, 0, 198, 6996, 496, 326, false);
    // Balloon 6 (just110: false)
    addText(doc, "NO IN\u00cdCIO, QUANDO N\u00c3O SAB\u00cdAMOS COMO LIDAR COM VAMPIROS, ELES ERAM UMA AMEA\u00c7A,", "CCTallTales-Regular", 35, 0, 0, 0, 129, 7907, 518, 259, false);
    // Balloon 7 (just110: false)
    addText(doc, "MAS AGORA QUE NOS ACOSTUMAMOS A MAT\u00c1-LOS DEPOIS DE TANTAS BATALHAS\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 293, 9446, 431, 275, false);
    // Balloon 8 (just110: false)
    addText(doc, "UMA DUNGEON REPLETA DE VAMPIROS\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 179, 10234, 437, 185, false);
    // Balloon 9 (just110: false)
    addText(doc, "\u00c9 PRATICAMENTE UMA B\u00caN\u00c7\u00c3O!", "CCTallTales-Regular", 36, 0, 0, 0, 178, 11823, 465, 200, false);
    // Balloon 10 (just110: true)
    addText(doc, "PESSOAL\u2026", "CCFontropolis-Regular", 36, 0, 0, 0, 253, 13579, 322, 113, true);
    // Balloon 11 (just110: true)
    addText(doc, "TEM UMA COISA QUE EU GOSTARIA DE PEDIR A VOC\u00caS.", "CCFontropolis-Regular", 36, 0, 0, 0, 188, 14501, 408, 255, true);
}

// ================= Page 03 =================
var file_03 = new File(psdDir + '/03.psd');
if (file_03.exists) {
    var doc = app.open(file_03);
    doc.suspendHistory('Atualizar Tipografia 110% P03', 'letreirar_p03(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p03(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: false)
    addText(doc, "CRIAR \u00c1GUA.", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 161, 3375, 481, 138, false);
    // Balloon 2 (just110: false)
    addText(doc, "BOMBA DE \u00c1GUA.", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 175, 7792, 421, 138, false);
}

// ================= Page 04 =================
var file_04 = new File(psdDir + '/04.psd');
if (file_04.exists) {
    var doc = app.open(file_04);
    doc.suspendHistory('Atualizar Tipografia 110% P04', 'letreirar_p04(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p04(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: true)
    addText(doc, "GAAAGH\u2026!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 133, 96, 315, 165, true);
    // Balloon 2 (just110: true)
    addText(doc, "URRGH!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 398, 1717, 279, 161, true);
    // Balloon 3 (just110: true)
    addText(doc, "LEVANTEM. VOC\u00caS, VAMPIROS, N\u00c3O MORREM POR POUCA COISA ASSIM.", "CCFontropolis-Regular", 35, 0, 0, 0, 42, 5747, 502, 244, true);
    // Balloon 4 (just110: true)
    addText(doc, "N\u00c3O COM ESSA REGENERA\u00c7\u00c3O QUE VOC\u00caS T\u00caM.", "CCFontropolis-Regular", 35, 0, 0, 0, 278, 7190, 399, 204, true);
    // Balloon 5 (just110: true)
    addText(doc, "N\u00c3O TERIA GRA\u00c7A MORREREM T\u00c3O F\u00c1CIL S\u00d3 COM ISSO.", "CCFontropolis-Regular", 35, 0, 0, 0, 101, 8034, 407, 267, true);
    // Balloon 6 (just110: true)
    addText(doc, "A DIVERS\u00c3O DE VERDADE\u2026", "CCFontropolis-Regular", 36, 0, 0, 0, 247, 12714, 302, 168, true);
}

// ================= Page 05 =================
var file_05 = new File(psdDir + '/05.psd');
if (file_05.exists) {
    var doc = app.open(file_05);
    doc.suspendHistory('Atualizar Tipografia 110% P05', 'letreirar_p05(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p05(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: true)
    addText(doc, "A-AAAHH\u2026!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 182, 140, 410, 128, true);
    // Balloon 2 (just110: true)
    addText(doc, "COME\u00c7A AGORA.", "CCJimLee-BoldItalic", 44, 0, 0, 0, 249, 2842, 340, 218, true);
    // Balloon 3 (just110: true)
    addText(doc, "CABUM!", "CCPrinceOfDarkness-Regular", 54, 0, 0, 0, 234, 4264, 344, 169, true);
    // Balloon 4 (just110: true)
    addText(doc, "AAAARRGH!", "CCShoutOut-Bold", 48, 0, 0, 0, 122, 12055, 568, 230, true);
}

// ================= Page 06 =================
var file_06 = new File(psdDir + '/06.psd');
if (file_06.exists) {
    var doc = app.open(file_06);
    doc.suspendHistory('Atualizar Tipografia 110% P06', 'letreirar_p06(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p06(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: true)
    addText(doc, "URGH\u2026", "CCJimLee-BoldItalic", 38, 0, 0, 0, 86, 113, 287, 128, true);
    // Balloon 2 (just110: false)
    addText(doc, "*UH\u2026", "HandofSeanPro-Regular", 28, 0, 0, 0, 340, 826, 103, 108, false);
    // Balloon 3 (just110: true)
    addText(doc, "JUNHYEOK\u2026", "CCFontropolis-Regular", 36, 0, 0, 0, 421, 3606, 282, 111, true);
    // Balloon 4 (just110: false)
    addText(doc, "ELE \u00c9 MUITO MAIS CRUEL DO QUE O NECESS\u00c1RIO QUANDO LUTA CONTRA VAMPIROS.", "CCTallTales-Regular", 35, 0, 0, 0, 114, 4338, 567, 237, false);
    // Balloon 5 (just110: false)
    addText(doc, "ELE DISSE QUE TAVA BEM\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 220, 6323, 354, 197, false);
    // Balloon 6 (just110: false)
    addText(doc, "MAS AINDA N\u00c3O SUPEROU O QUE ACONTECEU NAQUELE DIA\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 191, 7336, 405, 250, false);
    // Balloon 7 (just110: true)
    addText(doc, "VAMOS.", "CCFontropolis-Regular", 36, 0, 0, 0, 222, 9773, 362, 122, true);
}

// ================= Page 07 =================
var file_07 = new File(psdDir + '/07.psd');
if (file_07.exists) {
    var doc = app.open(file_07);
    doc.suspendHistory('Atualizar Tipografia 110% P07', 'letreirar_p07(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p07(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: true)
    addText(doc, "CHEGAMOS.", "CCFontropolis-Regular", 36, 0, 0, 0, 257, 2131, 275, 204, true);
    // Balloon 2 (just110: true)
    addText(doc, "ENT\u00c3O ESSA \u00c9 A SALA DO CHEFE\u2026", "CCFontropolis-Regular", 36, 0, 0, 0, 108, 2966, 365, 210, true);
    // Balloon 3 (just110: true)
    addText(doc, "HAH\u2026!", "CCJimLee-BoldItalic", 40, 0, 0, 0, 242, 11528, 320, 181, true);
}

// ================= Page 08 =================
var file_08 = new File(psdDir + '/08.psd');
if (file_08.exists) {
    var doc = app.open(file_08);
    doc.suspendHistory('Atualizar Tipografia 110% P08', 'letreirar_p08(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p08(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: true)
    addText(doc, "N\u00c3O PODE SER\u2026! \u00c9-\u00c9 O\u2026!", "CCJimLee-BoldItalic", 40, 0, 0, 0, 102, 123, 352, 165, true);
    // Balloon 2 (just110: true)
    addText(doc, "FOI ELE QUE MATOU A AHYOUNG\u2026", "CCFontropolis-Regular", 36, 0, 0, 0, 122, 4137, 349, 173, true);
    // Balloon 3 (just110: true)
    addText(doc, "E O JITAE\u2026", "CCFontropolis-Regular", 36, 0, 0, 0, 291, 6227, 425, 125, true);
    // Balloon 4 (just110: true)
    addText(doc, "AQUELE VAMPIRO DE N\u00cdVEL ALTO\u2026!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 194, 7045, 463, 176, true);
    // Balloon 5 (just110: true)
    addText(doc, "COM CERTEZA A GENTE MATOU ELE NAQUELA \u00c9POCA. COMO ELE PODE ESTAR AQUI\u2026?", "CCFontropolis-Regular", 35, 0, 0, 0, 65, 10065, 399, 242, true);
    // Balloon 6 (just110: true)
    addText(doc, "PROVAVELMENTE S\u00d3 TEM A MESMA APAR\u00caNCIA.", "CCFontropolis-Regular", 36, 0, 0, 0, 328, 11138, 351, 205, true);
    // Balloon 7 (just110: true)
    addText(doc, "BOM, MESMO QUE ELE REALMENTE TENHA VOLTADO \u00c0 VIDA, N\u00c3O IMPORTA.", "CCFontropolis-Regular", 35, 0, 0, 0, 67, 11939, 400, 223, true);
}

// ================= Page 09 =================
var file_09 = new File(psdDir + '/09.psd');
if (file_09.exists) {
    var doc = app.open(file_09);
    doc.suspendHistory('Atualizar Tipografia 110% P09', 'letreirar_p09(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p09(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: true)
    addText(doc, "QUANTAS VEZES FOREM NECESS\u00c1RIAS.", "CCFontropolis-Regular", 36, 0, 0, 0, 217, 92, 332, 201, true);
    // Balloon 2 (just110: true)
    addText(doc, "EU S\u00d3 VOU CONTINUAR MATANDO ELE DE NOVO E DE NOVO!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 105, 2396, 585, 254, true);
    // Balloon 3 (just110: false)
    addText(doc, "CRIAR \u00c1GUA.", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 180, 10814, 450, 172, false);
}

// ================= Page 10 =================
var file_10 = new File(psdDir + '/10.psd');
if (file_10.exists) {
    var doc = app.open(file_10);
    doc.suspendHistory('Atualizar Tipografia 110% P10', 'letreirar_p10(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p10(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: false)
    addText(doc, "CONTROLAR \u00c1GUA!", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 169, 5381, 468, 129, false);
}

// ================= Page 11 =================
var file_11 = new File(psdDir + '/11.psd');
if (file_11.exists) {
    var doc = app.open(file_11);
    doc.suspendHistory('Atualizar Tipografia 110% P11', 'letreirar_p11(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p11(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: false)
    addText(doc, "BOMBA DE \u00c1GUA.", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 168, 4689, 477, 147, false);
}

// ================= Page 12 =================
var file_12 = new File(psdDir + '/12.psd');
if (file_12.exists) {
    var doc = app.open(file_12);
    doc.suspendHistory('Atualizar Tipografia 110% P12', 'letreirar_p12(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p12(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: false)
    addText(doc, "[VOC\u00ca CONCLUIU A DUNGEON.]", "GloucesterMT-ExtraCondensed", 48, 255, 255, 255, 155, 2954, 481, 208, false);
    // Balloon 2 (just110: false)
    addText(doc, "EU VENCI, COMPLETAMENTE SOZINHO\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 238, 5295, 348, 199, false);
    // Balloon 3 (just110: false)
    addText(doc, "T\u00c3O FACILMENTE\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 293, 7258, 383, 134, false);
    // Balloon 4 (just110: false)
    addText(doc, "NAQUELA \u00c9POCA\u2026 EU N\u00c3O TERIA CONSEGUIDO FAZER ISSO SOZINHO.", "CCTallTales-Regular", 35, 0, 0, 0, 76, 8191, 316, 194, false);
    // Balloon 5 (just110: false)
    addText(doc, "MESMO COM TODOS LUTANDO JUNTOS, MAL CONSEGUIMOS DERROT\u00c1-LO.", "CCTallTales-Regular", 35, 0, 0, 0, 264, 9592, 489, 258, false);
    // Balloon 6 (just110: false)
    addText(doc, "COMPARADO \u00c0QUELE VAMPIRO DE N\u00cdVEL ALTO\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 255, 10407, 331, 214, false);
    // Balloon 7 (just110: false)
    addText(doc, "EU ERA T\u00c3O FRACO\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 216, 12252, 353, 232, false);
    // Balloon 8 (just110: false)
    addText(doc, "E O PRE\u00c7O DESSA FRAQUEZA\u2026", "CCTallTales-Regular", 35, 0, 0, 0, 193, 13188, 391, 251, false);
    // Balloon 9 (just110: false)
    addText(doc, "FOI VER SHIN AHYOUNG E KIM JITAE MORREREM BEM DIANTE DOS MEUS OLHOS.", "CCTallTales-Regular", 34, 0, 0, 0, 171, 14665, 422, 256, false);
}

// ================= Page 13 =================
var file_13 = new File(psdDir + '/13.psd');
if (file_13.exists) {
    var doc = app.open(file_13);
    doc.suspendHistory('Atualizar Tipografia 110% P13', 'letreirar_p13(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p13(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: false)
    addText(doc, "EU TENHO CONSCI\u00caNCIA. O PODER QUE TENHO AGORA VEM DA HABILIDADE DAQUELE HOMEM QUE ME CONCEDEU PODER ESTELAR ANTES DE EU ENTRAR NA DUNGEON\u2026", "CCTallTales-Regular", 33, 0, 0, 0, 65, 525, 540, 346, false);
    // Balloon 2 (just110: false)
    addText(doc, "O SENHOR JAEHYUN.", "CCTallTales-Regular", 35, 0, 0, 0, 363, 1742, 376, 123, false);
    // Balloon 3 (just110: false)
    addText(doc, "MAS TINHA UM PENSAMENTO QUE EU SIMPLESMENTE N\u00c3O CONSEGUIA AFASTAR.", "CCTallTales-Regular", 35, 0, 0, 0, 189, 2487, 431, 211, false);
    // Balloon 4 (just110: false)
    addText(doc, "MESMO SABENDO QUE ESSE PODER N\u00c3O DEPENDEU DO MEU PR\u00d3PRIO ESFOR\u00c7O\u2026", "CCTallTales-Regular", 34, 0, 0, 0, 271, 4068, 455, 263, false);
    // Balloon 5 (just110: false)
    addText(doc, "EU CONTINUAVA ME PERGUNTANDO SE AS COISAS TERIAM SIDO DIFERENTES SE EU TIVESSE ME ESFOR\u00c7ADO MAIS.", "CCTallTales-Regular", 34, 0, 0, 0, 168, 5009, 512, 272, false);
    // Balloon 6 (just110: false)
    addText(doc, "PRECISO FICAR MAIS FORTE.", "CCTallTales-Regular", 35, 0, 0, 0, 213, 7087, 370, 184, false);
    // Balloon 7 (just110: true)
    addText(doc, "HM\u2026 JUNHYEOK, QUAL \u00c9 O PLANO A PARTIR DE AGORA\u2026?", "CCFontropolis-Regular", 35, 0, 0, 0, 64, 8646, 435, 201, true);
    // Balloon 8 (just110: true)
    addText(doc, "VOC\u00caS SABIAM?", "CCFontropolis-Regular", 36, 0, 0, 0, 137, 9774, 265, 176, true);
    // Balloon 9 (just110: true)
    addText(doc, "AS DUNGEONS SEMPRE T\u00caM O MESMO MAPA E O MESMO MONSTRO CHEFE TODAS AS VEZES.", "CCFontropolis-Regular", 34, 0, 0, 0, 231, 11177, 508, 269, true);
    // Balloon 10 (just110: true)
    addText(doc, "APRENDI ISSO ENQUANTO LIMPAVA A DUNGEON DOS HOMENS-LAGARTO COM A AHYOUNG E O JITAE.", "CCFontropolis-Regular", 34, 0, 0, 0, 122, 12194, 540, 217, true);
    // Balloon 11 (just110: true)
    addText(doc, "ISSO QUER DIZER QUE\u2026", "CCFontropolis-Regular", 36, 0, 0, 0, 98, 13698, 352, 171, true);
}

// ================= Page 14 =================
var file_14 = new File(psdDir + '/14.psd');
if (file_14.exists) {
    var doc = app.open(file_14);
    doc.suspendHistory('Atualizar Tipografia 110% P14', 'letreirar_p14(doc)');
    doc.save();
    doc.close(SaveOptions.SAVECHANGES);
}
function letreirar_p14(doc) {
    removePreviousTextLayers(doc);
    // Balloon 1 (just110: true)
    addText(doc, "SIM.", "CCJimLee-BoldItalic", 44, 0, 0, 0, 252, 95, 297, 184, true);
    // Balloon 2 (just110: true)
    addText(doc, "AINDA TEMOS MAIS NOVE ENTRADAS RESTANTES.", "CCJimLee-BoldItalic", 42, 0, 0, 0, 189, 1957, 466, 275, true);
    // Balloon 3 (just110: true)
    addText(doc, "DESSA VEZ\u2026", "CCJimLee-BoldItalic", 42, 0, 0, 0, 213, 3050, 395, 156, true);
    // Balloon 4 (just110: true)
    addText(doc, "ELE N\u00c3O VAI MORRER T\u00c3O F\u00c1CIL.", "CCJimLee-BoldItalic", 44, 0, 0, 0, 168, 5073, 469, 236, true);
}
