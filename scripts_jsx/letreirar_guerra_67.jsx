// Script de Letreiramento - Guerra dos Corpos Cap 67
#target photoshop
app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.PIXELS;
app.displayDialogs = DialogModes.NO;

var psdDir = 'E:/Scan/Verdinha/guerra dos corpos/67/psd_limpos';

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
    addText(doc, "Um favor?", "CCOriginStory-Regular", 36, 0, 0, 0, 350, 1333, 253, 71, true, false);
    // Balloon 2
    addText(doc, "Como algu\u00e9m\rque tem estado\rao seu lado\rat\u00e9 agora\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 260, 2017, 373, 186, true, false);
    // Balloon 3
    addText(doc, "Eu tenho\rte visto\ransioso, e\rtamb\u00e9m ego\u00edsta\r\u00e0s vezes\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 298, 3070, 298, 224, true, false);
    // Balloon 4
    addText(doc, "Mas tamb\u00e9m\rvi que voc\u00ea \u00e9\ro tipo de pessoa\rque trabalha mais\rduro que qualquer\rum quando\rse compromete\ra fazer\ralguma coisa.", "CCOriginStory-Regular", 34, 0, 0, 0, 116, 3681, 428, 368, true, false);
    // Balloon 5
    addText(doc, "Mesmo que voc\u00ea\rseja estranho\re dif\u00edcil\rde entender\r\u00e0s vezes\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 358, 4816, 353, 224, true, false);
    // Balloon 6
    addText(doc, "Eu tive\ra sensa\u00e7\u00e3o\rque voc\u00ea \u00e9\ruma pessoa\rbem gentil.", "CCOriginStory-Regular", 35, 0, 0, 0, 278, 6490, 334, 224, true, false);
    // Balloon 7
    addText(doc, "Voc\u00ea nunca\rfoi reconhecido\rna sua\rvida\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 122, 7397, 311, 186, true, false);
    // Balloon 8
    addText(doc, "E teve\ruma inf\u00e2ncia\rinfeliz, mas\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 305, 7670, 320, 147, true, false);
    // Balloon 9
    addText(doc, "Mesmo assim,\rvoc\u00ea ainda sabe\rcomo reconhecer\ros outros\rpelo seu\rtrabalho duro\re suas habilidades\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 90, 8688, 403, 293, true, false);
    // Balloon 10
    addText(doc, "E voc\u00ea\rn\u00e3o desconta\ro seu\rressentimento nas\routras pessoas.", "CCOriginStory-Regular", 35, 0, 0, 0, 312, 9048, 388, 224, true, false);
    // Balloon 11
    addText(doc, "Useu, voc\u00ea\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 280, 9970, 243, 71, true, false);
    // Balloon 12
    addText(doc, "\u00c9 uma pessoa\rmais admir\u00e1vel\rdo que\rconsegue imaginar.", "CCOriginStory-Regular", 35, 0, 0, 0, 206, 10824, 380, 186, true, false);
    // Balloon 13
    addText(doc, "Esse \u00e9\ro primeiro\re \u00faltimo favor\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 116, 12674, 264, 147, true, false);
    // Balloon 14
    addText(doc, "Que estou\rte pedindo.", "CCOriginStory-Regular", 36, 0, 0, 0, 358, 13607, 201, 111, true, false);
    // Balloon 15
    addText(doc, "Voc\u00ea pode\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 254, 14566, 314, 71, true, false);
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
    addText(doc, "Se amar um pouco\rmais do que agora?", "CCOriginStory-Regular", 35, 0, 0, 0, 192, 1342, 447, 108, true, false);
    // Balloon 2
    addText(doc, "EU\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 355, 3882, 91, 69, true, true);
    // Balloon 3
    addText(doc, "AINDA N\u00c3O SOU\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 146, 5541, 228, 69, true, true);
    // Balloon 4
    addText(doc, "A PESSOA\rADMIR\u00c1VEL QUE VOC\u00ca\rACHA QUE SOU.", "CCOriginStory-Italic", 34, 0, 0, 0, 279, 5746, 348, 144, true, true);
    // Balloon 5
    addText(doc, "PORQUE AINDA\rN\u00c3O CONSEGUI\rPROVAR ISSO.", "CCOriginStory-Italic", 34, 0, 0, 0, 232, 6529, 369, 144, true, true);
    // Balloon 6
    addText(doc, "AINDA N\u00c3O\rCONSEGUI\rENCONTRAR\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 117, 7864, 338, 144, true, true);
    // Balloon 7
    addText(doc, "NENHUMA PROVA\rQUE SOU\rCOMPETENTE.", "CCOriginStory-Italic", 34, 0, 0, 0, 352, 8130, 296, 144, true, true);
    // Balloon 8
    addText(doc, "MAS N\u00c3O\rSE PREOCUPE.", "CCOriginStory-Italic", 34, 0, 0, 0, 259, 8897, 217, 106, true, true);
    // Balloon 9
    addText(doc, "N\u00c3O FALTA MUITO.", "CCOriginStory-Italic", 34, 0, 0, 0, 322, 9959, 382, 69, true, true);
    // Balloon 10
    addText(doc, "SE EU ME TORNAR\rO PRIMEIRO\rAQUI E ME\rTORNAR ALGU\u00c9M\rQUE NINGU\u00c9M\rPOSSA IGNORAR\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 206, 10794, 407, 256, true, true);
    // Balloon 11
    addText(doc, "ENT\u00c3O EU\rFINALMENTE VOU\rSER CAPAZ\rDE ME AMAR.", "CCOriginStory-Italic", 34, 0, 0, 0, 261, 12506, 331, 181, true, true);
    // Balloon 12
    addText(doc, "ESPERA S\u00d3.", "CCOriginStory-Italic", 34, 0, 0, 0, 144, 13385, 329, 69, true, true);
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
    addText(doc, "Estou\rquase l\u00e1!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 270, 732, 307, 123, true, false);
    // Balloon 2
    addText(doc, "Acha que\rvai conseguir\rfazer isso?", "CCOriginStory-Regular", 36, 0, 0, 0, 271, 4983, 350, 150, true, false);
    // Balloon 3
    addText(doc, "Voc\u00ea n\u00e3o\r\u00e9 nada!", "CCJimLee-BoldItalic", 44, 0, 0, 0, 103, 5759, 361, 127, true, false);
    // Balloon 4
    addText(doc, "PORRA, AQUELE\rDESGRA\u00c7ADO\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 146, 7465, 207, 106, true, true);
    // Balloon 5
    addText(doc, "ELE SEMPRE\rFOI T\u00c3O\rGRANDE ASSIM?", "CCOriginStory-Italic", 34, 0, 0, 0, 384, 8310, 291, 144, true, true);
    // Balloon 6
    addText(doc, "AINDA ASSIM,\rVAI FICAR\rTUDO BEM.\rAGORA N\u00c3O\rESTOU MAIS\rT\u00c3O LONGE.", "CCOriginStory-Italic", 34, 0, 0, 0, 218, 9853, 337, 256, true, true);
    // Balloon 7
    addText(doc, "EU\u2026", "CCOriginStory-Italic", 34, 0, 0, 0, 331, 10812, 160, 69, true, true);
    // Balloon 8
    addText(doc, "ESTOU\rQUASE L\u00c1.", "CCOriginStory-Italic", 34, 0, 0, 0, 282, 12321, 266, 106, true, true);
    // Balloon 9
    addText(doc, "O N\u00daMERO\rATUAL\rDE JOGADORES,\rEXCLUINDO\rA CAMPE\u00c3\u2026", "SSRosehip-Regular", 36, 0, 0, 0, 222, 14634, 324, 244, false, true);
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
    addText(doc, "\u00c9 DOZE.", "SSRosehip-Regular", 36, 0, 0, 0, 274, 776, 290, 71, false, true);
    // Balloon 2
    addText(doc, "AS SEIS\rPESSOAS\rQUE VENCEREM\rESSA PARTIDA\u2026", "SSRosehip-Regular", 35, 0, 0, 0, 174, 1574, 262, 196, false, true);
    // Balloon 3
    addText(doc, "ALCAN\u00c7AR\u00c3O\rO RANK RUBI\u2026", "SSRosehip-Regular", 35, 0, 0, 0, 335, 1801, 331, 112, false, true);
    // Balloon 4
    addText(doc, "E OS SEIS\rPERDEDORES\u2026", "SSRosehip-Regular", 35, 0, 0, 0, 427, 2781, 215, 112, false, true);
    // Balloon 5
    addText(doc, "V\u00c3O\rPARTICIPAR DE\rUMA PARTIDA\rDE RANK.", "SSRosehip-Regular", 35, 0, 0, 0, 138, 3324, 228, 196, false, true);
    // Balloon 6
    addText(doc, "OS TR\u00caS\rVENCEDORES DESSA\rPARTIDA N\u00c3O\rV\u00c3O SER\rCAPAZES DE\rAVAN\u00c7AR MAIS,", "SSRosehip-Regular", 34, 0, 0, 0, 127, 4402, 340, 273, false, true);
    // Balloon 7
    addText(doc, "MAS SER\u00c3O\rRANQUEADOS DO SETE\rAO DEZ (UM\rRANK QUE INCLUI\rO CAMPE\u00c3O)\rE SER\u00c3O CLASSIFICADOS\rCOMO RUBIS.", "SSRosehip-Regular", 34, 0, 0, 0, 265, 4657, 429, 314, false, true);
    // Balloon 8
    addText(doc, "A partida\rde rank s\u00f3\rdecide quem vai\rse classificar\rcomo rubi\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 100, 5466, 377, 224, true, false);
    // Balloon 9
    addText(doc, "Ent\u00e3o, se\rquisermos continuar\ravan\u00e7ando, temos\rque vencer\ra pr\u00f3xima partida\rcom certeza, certo?", "CCOriginStory-Regular", 34, 0, 0, 0, 242, 6698, 457, 256, true, false);
    // Balloon 10
    addText(doc, "Isso mesmo!", "CCOriginStory-Regular", 36, 0, 0, 0, 229, 7415, 306, 71, true, false);
    // Balloon 11
    addText(doc, "Ei, acho\rque j\u00e1 te falei\rque ia cortar\ressa coisa\restranha fora!!!", "CCOriginStory-Regular", 35, 0, 0, 0, 108, 9012, 378, 224, true, false);
    // Balloon 12
    addText(doc, "Que tal, useu?", "CCOriginStory-Regular", 36, 0, 0, 0, 194, 10138, 279, 71, true, false);
    // Balloon 13
    addText(doc, "Est\u00e1 fofo\re confort\u00e1vel,\rn\u00e9?", "CCOriginStory-Regular", 35, 0, 0, 0, 362, 10338, 301, 147, true, false);
    // Balloon 14
    addText(doc, "Hm\u2026 Mhm\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 161, 11147, 270, 71, true, false);
    // Balloon 15
    addText(doc, "\u00c9 mais\rfofo do que\reu esperava\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 370, 12134, 332, 147, true, false);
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
    addText(doc, "Uuuuugh!!!", "CCJimLee-BoldItalic", 44, 0, 0, 0, 208, 160, 391, 79, true, false);
    // Balloon 2
    addText(doc, "Ei!!!\rColoca for\u00e7a\rnisso!!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 134, 1745, 343, 169, true, false);
    // Balloon 3
    addText(doc, "Sniff\u2026 sim,\rmadame.", "DJBJournalingFont", 28, 0, 0, 0, 469, 3046, 213, 97, false, false);
    // Balloon 4
    addText(doc, "Essa guerra\rdos corpos\rteve muitas\rvari\u00e1veis\re situa\u00e7\u00f5es\rinesperadas.", "CCOriginStory-Regular", 35, 0, 0, 0, 142, 3679, 348, 262, true, false);
    // Balloon 5
    addText(doc, "Soube que\rtem sido\respecialmente\rpopular.", "CCOriginStory-Regular", 35, 0, 0, 0, 408, 3988, 307, 186, true, false);
    // Balloon 6
    addText(doc, "Entre todos,\rclaro que a\rpessoa chamando\rmais aten\u00e7\u00e3o\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 326, 5045, 377, 186, true, false);
    // Balloon 7
    addText(doc, "Sou eu!", "CCOriginStory-Regular", 36, 0, 0, 0, 337, 6634, 130, 71, true, false);
    // Balloon 8
    addText(doc, "Kya! Isso\rmesmo! \u00c9\rvoc\u00ea, bonit\u00e3o!", "CCOriginStory-Regular", 35, 0, 0, 0, 416, 7344, 264, 147, true, false);
    // Balloon 9
    addText(doc, "Wham", "DJBJournalingFont", 32, 0, 0, 0, 100, 8436, 298, 67, false, false);
    // Balloon 10
    addText(doc, "Mas n\u00e3o\rposso baixar\ra minha guarda.", "CCOriginStory-Regular", 35, 0, 0, 0, 173, 9970, 259, 147, true, false);
    // Balloon 11
    addText(doc, "O inimigo\rmais poderoso\rque temos\ragora \u00e9 a\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 290, 10223, 346, 186, true, false);
    // Balloon 12
    addText(doc, "\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 540, 11444, 70, 71, true, false);
    // Balloon 13
    addText(doc, "Aira.", "CCOriginStory-Regular", 36, 0, 0, 0, 352, 13104, 126, 71, true, false);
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
    addText(doc, "Isso mesmo.\rE j\u00e1 que ela\rpode ser\ra nossa\rpr\u00f3xima oponente\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 175, 98, 362, 224, true, false);
    // Balloon 2
    addText(doc, "Provavelmente\rdever\u00edamos\restar\rpreparados.", "CCOriginStory-Regular", 35, 0, 0, 0, 419, 380, 241, 186, true, false);
    // Balloon 3
    addText(doc, "N\u00e3o tem\rnenhum jeito\rde lutar\rcontra ela?", "CCOriginStory-Regular", 36, 0, 0, 0, 372, 1472, 236, 190, true, false);
    // Balloon 4
    addText(doc, "Na verdade\u2026\ressa \u00e9\ra primeira\rvez que vejo\rum caso\rcomo o\rdela tamb\u00e9m.", "CCOriginStory-Regular", 34, 0, 0, 0, 172, 2238, 319, 293, true, false);
    // Balloon 5
    addText(doc, "N\u00e3o tenho\rcerteza de\rcomo lidar\rcom isso.", "CCOriginStory-Regular", 35, 0, 0, 0, 427, 2532, 249, 186, true, false);
    // Balloon 6
    addText(doc, "Podemos\rnos preparar\rminuciosamente, mas\ras suas\rt\u00e1ticas v\u00e3o\rmudar infinitamente\u2026", "CCOriginStory-Regular", 34, 0, 0, 0, 117, 3655, 386, 256, true, false);
    // Balloon 7
    addText(doc, "Dependendo\rdos oponentes\rque o\rseu cavaleiro\rdevorar.", "CCOriginStory-Regular", 35, 0, 0, 0, 383, 3964, 293, 224, true, false);
    // Balloon 8
    addText(doc, "Al\u00e9m disso,\ragora as batalhas\rs\u00e3o todas entre\ros jogadores\rque s\u00e3o\rrealmente habilidosos.", "CCOriginStory-Regular", 34, 0, 0, 0, 90, 4682, 427, 256, true, false);
    // Balloon 9
    addText(doc, "N\u00e3o consigo\rimaginar qu\u00e3o\rforte o\rcavaleiro dela\rvai ficar\rdepois de\rdevorar oponentes\rt\u00e3o formid\u00e1veis.", "CCOriginStory-Regular", 34, 0, 0, 0, 299, 5920, 395, 331, true, false);
    // Balloon 10
    addText(doc, "Ent\u00e3o voc\u00ea\rest\u00e1 dizendo\rque\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 286, 6766, 241, 150, true, false);
    // Balloon 11
    addText(doc, "Por enquanto,\rn\u00e3o temos\routra escolha\rsen\u00e3o rezar\rpra n\u00e3o\rlutarmos contra\ra Aira\rna pr\u00f3xima.", "CCOriginStory-Regular", 34, 0, 0, 0, 315, 7788, 330, 331, true, false);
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
    addText(doc, "Useu!", "CCOriginStory-Regular", 36, 0, 0, 0, 156, 112, 160, 71, true, false);
    // Balloon 2
    addText(doc, "AGORA VAMOS TE\rDAR AS INFORMA\u00c7\u00d5ES\rSOBRE O JOGADOR\rQUE FOI PAREADO\rCOM VOC\u00ca PARA\rESSA RODADA!", "SSRosehip-Regular", 35, 0, 0, 0, 212, 302, 470, 280, false, true);
    // Balloon 3
    addText(doc, "TODAS\rAS COMBINA\u00c7\u00d5ES\rFORAM VERIFICADAS\rCOMPLETAMENTE\rPARA SEREM\rJUSTAS\rE ALEAT\u00d3RIAS.", "SSRosehip-Regular", 35, 0, 0, 0, 227, 2220, 354, 322, false, true);
    // Balloon 4
    addText(doc, "VOC\u00ca PODE\rCONFERIR\rOS DETALHES\rDO PROCESSO\rDE SELE\u00c7\u00c3O\rATRAV\u00c9S DOS\rDOCUMENTOS OFICIAIS\rEM UMA\rDATA POSTERIOR.", "SSRosehip-Regular", 35, 0, 0, 0, 308, 3274, 372, 406, false, true);
    // Balloon 5
    addText(doc, "COM ISSO,\rO OPONENTE\rQUE IR\u00c1\rENFRENTAR AGORA\u2026", "SSRosehip-Regular", 35, 0, 0, 0, 402, 4204, 310, 196, false, true);
    // Balloon 6
    addText(doc, "\u00c9 Valmor.", "CCOriginStory-Regular", 36, 0, 0, 0, 271, 8192, 269, 71, true, false);
    // Balloon 7
    addText(doc, "Ufa\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 315, 9874, 205, 71, true, false);
    // Balloon 8
    addText(doc, "Useu?", "CCOriginStory-Regular", 36, 0, 0, 0, 235, 10566, 172, 71, true, false);
    // Balloon 9
    addText(doc, "Que sorte\ra minha.\rPeguei\rum fraquinho.", "CCOriginStory-Regular", 35, 0, 0, 0, 356, 11719, 266, 186, true, false);
    // Balloon 10
    addText(doc, "Vou\raproveitar essa\roportunidade\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 178, 12470, 269, 147, true, false);
    // Balloon 11
    addText(doc, "Pra te\rmostrar o\rque \u00e9\rfor\u00e7a de\rverdade, garoto.", "CCOriginStory-Regular", 35, 0, 0, 0, 388, 13510, 276, 224, true, false);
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
    addText(doc, "Vou te ensinar\ruma li\u00e7\u00e3o\rde verdade!!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 164, 1050, 456, 169, true, false);
    // Balloon 2
    addText(doc, "N\u00e3ooooo!!!", "CCJimLee-BoldItalic", 46, 0, 0, 0, 171, 2940, 473, 81, true, false);
    // Balloon 3
    addText(doc, "Temos\rum vencedor!!!", "CCJimLee-BoldItalic", 44, 0, 0, 0, 195, 4000, 400, 127, true, false);
    // Balloon 4
    addText(doc, "Incr\u00edvel!!! Useu\rsai vitorioso\rnovamente!!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 183, 5753, 455, 169, true, false);
    // Balloon 5
    addText(doc, "Com isso,\ruseu est\u00e1\rum passo\rmais perto\rda partida final!!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 100, 6538, 429, 262, true, false);
    // Balloon 6
    addText(doc, "Huff", "DJBJournalingFont", 28, 0, 0, 0, 124, 7585, 149, 63, false, false);
    // Balloon 7
    addText(doc, "E assim ele\rse classifica\rpara o\rrank rubi!!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 343, 7795, 360, 216, true, false);
    // Balloon 8
    addText(doc, "Huff", "DJBJournalingFont", 28, 0, 0, 0, 507, 8488, 134, 63, false, false);
    // Balloon 9
    addText(doc, "Bom trabalho.\rConseguimos\rassegurar o\rrank rubi.", "CCOriginStory-Regular", 35, 0, 0, 0, 88, 11140, 371, 186, true, false);
    // Balloon 10
    addText(doc, "Tivemos\rsorte. Aquela\rpartida n\u00e3o\rfoi f\u00e1cil.", "CCOriginStory-Regular", 35, 0, 0, 0, 410, 12161, 296, 186, true, false);
    // Balloon 11
    addText(doc, "Mas o rank\rrubi \u00e9 t\u00e3o\rbom assim?", "CCOriginStory-Regular", 36, 0, 0, 0, 469, 13029, 261, 150, true, false);
    // Balloon 12
    addText(doc, "\u00c9 o rank\rlogo abaixo\rdo campe\u00e3o,\rent\u00e3o tem muito\rmais benef\u00edcios\rque os outros~", "CCOriginStory-Regular", 34, 0, 0, 0, 98, 13338, 382, 256, true, false);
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
    addText(doc, "!!!", "CCJimLee-BoldItalic", 42, 0, 0, 0, 564, 2803, 200, 77, true, false);
    // Balloon 2
    addText(doc, "Oh!! S-Sinto\rmuito!!!", "CCJimLee-BoldItalic", 40, 0, 0, 0, 168, 1754, 277, 119, true, false);
    // Balloon 3
    addText(doc, "\u00c9\ruma emerg\u00eancia,\rent\u00e3o t\u00f4\rcom pressa\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 418, 1946, 280, 186, true, false);
    // Balloon 4
    addText(doc, "Voc\u00ea est\u00e1\rbem? Est\u00e1\rmachucado\u2014", "CCOriginStory-Regular", 35, 0, 0, 0, 296, 5648, 348, 147, true, false);
    // Balloon 5
    addText(doc, "Como ousa,\rseu pirralho\rde rank\rouro?", "CCJimLee-BoldItalic", 40, 0, 0, 0, 114, 6340, 345, 207, true, false);
    // Balloon 6
    addText(doc, "Olha por onde\randa\u2014", "CCJimLee-BoldItalic", 40, 0, 0, 0, 347, 7556, 351, 119, true, false);
    // Balloon 7
    addText(doc, "T-T\u00e1 tudo\rbem. S\u00f3 toma\rmais cuidado\rna pr\u00f3xima.", "CCOriginStory-Regular", 35, 0, 0, 0, 120, 9633, 266, 186, true, false);
    // Balloon 8
    addText(doc, "Oh! Voc\u00ea \u00e9\ro useu, n\u00e9?!", "CCOriginStory-Regular", 36, 0, 0, 0, 143, 10840, 239, 111, true, false);
    // Balloon 9
    addText(doc, "Eu gostei\rdemais\rda sua\rpartida!! Vou\rcontinuar torcendo\rpor voc\u00ea!!!", "CCOriginStory-Regular", 35, 0, 0, 0, 272, 11030, 337, 262, true, false);
    // Balloon 10
    addText(doc, "*SE QUISER\rSER SUPERIOR, ISSO\rSIGNIFICA QUE ALGU\u00c9M\rTEM QUE SER INFERIOR\rA VOC\u00ca.", "CCOriginStory-Italic", 34, 0, 0, 0, 174, 13480, 454, 219, true, true);
    // Balloon 11
    addText(doc, "ENT\u00c3O,\rAO QUERER\rSER SUPERIOR,\rNATURALMENTE\rQUER DIZER\rQUE VOC\u00ca\rQUER MENOSPREZAR\rOS OUTROS.", "CCOriginStory-Italic", 34, 0, 0, 0, 247, 14309, 341, 331, true, true);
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
    addText(doc, "ACHA MESMO\rQUE VOC\u00ca\r\u00c9 DIFERENTE\rDE MIM?", "CCOriginStory-Italic", 34, 0, 0, 0, 268, 897, 298, 181, true, true);
    // Balloon 2
    addText(doc, "\u2026", "CCOriginStory-Regular", 36, 0, 0, 0, 348, 4039, 70, 71, true, false);
    // Balloon 3
    addText(doc, "Obrigado\rpor esperarem\rtanto.", "CCOriginStory-Regular", 36, 0, 0, 0, 286, 5339, 277, 150, true, false);
    // Balloon 4
    addText(doc, "Deixe-me anunciar\ro seu\rpr\u00f3ximo confronto,\rAira. O\rseu oponente\rvai ser\u2026", "CCOriginStory-Regular", 35, 0, 0, 0, 332, 6757, 365, 262, true, false);
    // Balloon 5
    addText(doc, "Rudin.", "CCOriginStory-Regular", 36, 0, 0, 0, 268, 9755, 238, 71, true, false);
    // Balloon 6
    addText(doc, "*Continua\u2026", "DJBJournalingFont", 28, 0, 0, 0, 212, 13409, 377, 63, false, false);
}
