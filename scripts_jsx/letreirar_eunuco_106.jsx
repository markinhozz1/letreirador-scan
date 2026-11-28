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

function addParagraphTextToDoc(doc, textContent, fontName, fontSizePx, cx, cy, bw, bh) {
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
    } catch(e) {}
    
    ti.size = new UnitValue(fontSizePx, "px");
    ti.justification = Justification.CENTER;
    
    var textColor = new SolidColor();
    textColor.rgb.red = 0;
    textColor.rgb.green = 0;
    textColor.rgb.blue = 0;
    ti.color = textColor;
    
    var shortName = textContent.replace(/\r/g, " ");
    if (shortName.length > 40) shortName = shortName.substring(0, 40) + "...";
    textLayer.name = shortName;
    return textLayer;
}


// Process 01.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/01.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "H\u00e3?", "Bang-Zoom!-Regular", 38, 511, 4307, 280, 180);
    addParagraphTextToDoc(doc, "Algu\u00e9m t\u00e1 saindo \u00e0s\rpressas do anexo.", "Bang-Zoom!-Regular", 36, 432, 5070, 475, 216);
    addParagraphTextToDoc(doc, "\u00c9 a Sobin?", "Bang-Zoom!-Regular", 36, 347, 7159, 369, 180);
    addParagraphTextToDoc(doc, "Sobin\u2026", "Bang-Zoom!-Regular", 38, 345, 9100, 288, 180);
    addParagraphTextToDoc(doc, "No passado, a Sobin\rconfessou seus sentimentos\rpelo meu lorde.", "Bang-Zoom!-Regular", 34, 369, 10164, 490, 254);
    addParagraphTextToDoc(doc, "Na \u00e9poca, parecia\rque ela achava que tava\rfazendo aquilo por mim\u2026", "Bang-Zoom!-Regular", 34, 384, 11909, 560, 270);
    addParagraphTextToDoc(doc, "Mas eu sabia.", "Bang-Zoom!-Regular", 36, 468, 13133, 409, 180);
    addParagraphTextToDoc(doc, "A Sobin tamb\u00e9m\rtinha sentimentos\rpelo meu lorde.", "Bang-Zoom!-Regular", 34, 356, 14676, 543, 235);

    doc.save();
})();

// Process 02.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/02.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "Benfeitor, sinto muito, mas\u2026", "Bang-Zoom!-Regular", 36, 280, 275, 473, 180);
    addParagraphTextToDoc(doc, "Poderia pedir\rque voc\u00ea cuide da\rminha disc\u00edpula?", "Bang-Zoom!-Regular", 34, 486, 1781, 514, 214);
    addParagraphTextToDoc(doc, "N\u00e3o seria melhor se a\rS\u00eanior Imperatriz da Espada\rfosse no meu lugar?", "Bang-Zoom!-Regular", 34, 370, 2364, 560, 260);
    addParagraphTextToDoc(doc, "N\u00e3o. Se eu for at\u00e9\rminha disc\u00edpula agora, s\u00f3\rvai piorar as coisas.", "Bang-Zoom!-Regular", 34, 349, 4216, 560, 283);
    addParagraphTextToDoc(doc, "Nesse momento\u2026", "Bang-Zoom!-Regular", 38, 401, 4851, 374, 248);
    addParagraphTextToDoc(doc, "Ela precisa\rde voc\u00ea, benfeitor.", "Bang-Zoom!-Regular", 36, 472, 6376, 409, 200);
    addParagraphTextToDoc(doc, "Entendi.", "Bang-Zoom!-Regular", 38, 290, 7075, 399, 180);
    addParagraphTextToDoc(doc, "Ent\u00e3o, com licen\u00e7a\rpor um momento.", "Bang-Zoom!-Regular", 36, 509, 8573, 436, 200);
    addParagraphTextToDoc(doc, "T\u00f4 sendo castigada\u2026?", "Bang-Zoom!-Italic", 36, 523, 10854, 378, 180);
    addParagraphTextToDoc(doc, "Quando foi\rque meus\rsentimentos pelo\rLee Cheolsu\u2026", "Bang-Zoom!-Italic", 34, 282, 12074, 416, 180);
    addParagraphTextToDoc(doc, "Ficaram t\u00e3o profundos?", "Bang-Zoom!-Regular", 36, 475, 13135, 458, 180);

    doc.save();
})();

// Process 03.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/03.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "A mentira que comecei\rpor n\u00e3o querer servir\ra um mestre um ano mais\rnovo do que eu\u2026", "Bang-Zoom!-Italic", 32, 404, 295, 560, 321);
    addParagraphTextToDoc(doc, "Cresceu cada\rvez mais como\ruma bola de neve.", "Bang-Zoom!-Regular", 34, 352, 1888, 468, 206);
    addParagraphTextToDoc(doc, "Agora que a mestra\re o Lee Cheolsu\rconfirmaram os sentimentos\rum pelo outro\u2026", "Bang-Zoom!-Italic", 32, 421, 2618, 560, 246);
    addParagraphTextToDoc(doc, "Eu nunca mais\rvou poder\u2026", "Bang-Zoom!-Regular", 36, 328, 4012, 412, 180);
    addParagraphTextToDoc(doc, "O que voc\u00ea\rt\u00e1 fazendo?", "Bang-Zoom!-Regular", 36, 437, 5653, 345, 180);
    addParagraphTextToDoc(doc, "J-Jovem Mestre?!", "CCJimLee-BoldItalic", 42, 343, 8898, 348, 180);
    addParagraphTextToDoc(doc, "A s\u00eanior t\u00e1\rmuito preocupada\rcom voc\u00ea.", "Bang-Zoom!-Regular", 34, 456, 9485, 399, 198);
    addParagraphTextToDoc(doc, "Vamos voltar pro anexo.", "Bang-Zoom!-Regular", 36, 323, 10879, 409, 180);
    addParagraphTextToDoc(doc, "N-N\u00e3o!", "CCJimLee-BoldItalic", 42, 516, 11485, 390, 180);
    addParagraphTextToDoc(doc, "Por que voc\u00ea\rt\u00e1 fugindo?", "Bang-Zoom!-Regular", 36, 395, 14671, 555, 275);

    doc.save();
})();

// Process 04.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/04.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "S-Se eu n\u00e3o fugir\u2026", "Bang-Zoom!-Regular", 36, 393, 1618, 345, 180);
    addParagraphTextToDoc(doc, "N\u00e3o consigo evitar.", "Bang-Zoom!-Regular", 36, 570, 1859, 425, 180);
    addParagraphTextToDoc(doc, "Eu fiz\ralgo terr\u00edvel\u2026", "Bang-Zoom!-Regular", 36, 360, 2401, 356, 240);
    addParagraphTextToDoc(doc, "Pra voc\u00ea\re pra mestra\u2026", "Bang-Zoom!-Regular", 36, 447, 3877, 448, 180);
    addParagraphTextToDoc(doc, "A Pequena\rImperatriz da Espada\rpode at\u00e9 ter feito muitas\rcoisas desprez\u00edveis.", "Bang-Zoom!-Regular", 32, 369, 4529, 547, 324);
    addParagraphTextToDoc(doc, "Mas eu j\u00e1 perdoei ela\re deixei isso no passado.\rEnt\u00e3o por que ela t\u00e1\ragindo assim?", "Bang-Zoom!-Regular", 32, 415, 5902, 560, 318);
    addParagraphTextToDoc(doc, "Do que voc\u00ea\rt\u00e1 falando?", "Bang-Zoom!-Regular", 36, 277, 6547, 314, 196);
    addParagraphTextToDoc(doc, "Eu j\u00e1 perdoei voc\u00ea.", "Bang-Zoom!-Regular", 36, 474, 6772, 396, 180);
    addParagraphTextToDoc(doc, "P-Por que voc\u00ea\rt\u00e1 sendo t\u00e3o\rgentil comigo?", "Bang-Zoom!-Regular", 34, 434, 8718, 492, 283);
    addParagraphTextToDoc(doc, "S-Se continuar assim\u2026", "Bang-Zoom!-Regular", 36, 458, 10115, 430, 180);
    addParagraphTextToDoc(doc, "Eu nunca vou\rconseguir desistir dos meus\rsentimentos por voc\u00ea!", "Bang-Zoom!-Regular", 34, 375, 10776, 560, 328);
    addParagraphTextToDoc(doc, "!!", "CCJimLee-BoldItalic", 42, 299, 12959, 280, 196);

    doc.save();
})();

// Process 05.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/05.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "Voc\u00ea n\u00e3o tem medo de ser\rcondenado por todos?", "Bang-Zoom!-Regular", 36, 404, 226, 560, 302);
    addParagraphTextToDoc(doc, "N\u00e3o tem medo\rda desgra\u00e7a de ser taxado\rcomo um tarado que fica\rtanto com a mestra quanto\rcom a disc\u00edpula?!", "Bang-Zoom!-Regular", 32, 404, 2370, 560, 388);
    addParagraphTextToDoc(doc, "\u2026", "Bang-Zoom!-Regular", 38, 231, 2921, 280, 180);
    addParagraphTextToDoc(doc, "Medo de ser\rtaxado como\rum tarado?", "Bang-Zoom!-Regular", 34, 436, 3129, 416, 211);
    addParagraphTextToDoc(doc, "Sim.", "Bang-Zoom!-Regular", 38, 333, 4609, 280, 180);
    addParagraphTextToDoc(doc, "Eu n\u00e3o tenho\rmedo do que os\routros pensam.", "Bang-Zoom!-Regular", 34, 472, 6602, 496, 198);
    addParagraphTextToDoc(doc, "Se voc\u00ea t\u00e1 preocupada\rcom a desgra\u00e7a, ent\u00e3o\rvou me tornar um her\u00f3i\rgrande o suficiente\rpra ofusc\u00e1-la.", "Bang-Zoom!-Regular", 32, 464, 8199, 530, 312);
    addParagraphTextToDoc(doc, "Assim ningu\u00e9m\rvai poder\rnos criticar.", "Bang-Zoom!-Regular", 34, 294, 8721, 403, 211);
    addParagraphTextToDoc(doc, "Ugh\u2026 Uuugh\u2026", "CCShoutOut-Bold", 44, 494, 9779, 393, 180);
    addParagraphTextToDoc(doc, "I-Isso n\u00e3o \u00e9 normal!", "Bang-Zoom!-Regular", 36, 389, 10297, 491, 190);
    addParagraphTextToDoc(doc, "Voc\u00ea n\u00e3o pode deixar\ro medo das consequ\u00eancias\rimpedir voc\u00ea de fazer\ro que quer.", "Bang-Zoom!-Regular", 32, 449, 12365, 560, 256);
    addParagraphTextToDoc(doc, "Se eu t\u00f4 destinado\ra me tornar o maior\rmestre do Dao da Lux\u00faria,\rn\u00e3o tem nada de estranho\rem tomar tanto a mestra\rquanto a disc\u00edpula como\rminhas mulheres.", "Bang-Zoom!-Regular", 32, 403, 13820, 560, 400);
    addParagraphTextToDoc(doc, "Na verdade, \u00e9\rperfeitamente normal.", "Bang-Zoom!-Regular", 36, 345, 14628, 444, 180);

    doc.save();
})();

// Process 06.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/06.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "Se, como voc\u00ea disse,\rtodos a condenarem\u2026", "Bang-Zoom!-Regular", 36, 316, 1130, 536, 206);
    addParagraphTextToDoc(doc, "N\u00e3o s\u00f3 a sua reputa\u00e7\u00e3o\rvai ser prejudicada,\rmas as suas chances\rde casamento tamb\u00e9m v\u00e3o\rser arruinadas.", "Bang-Zoom!-Regular", 32, 472, 1412, 518, 310);
    addParagraphTextToDoc(doc, "Ent\u00e3o eu\rvou assumir\ra responsabilidade.", "Bang-Zoom!-Regular", 34, 353, 1992, 438, 180);
    addParagraphTextToDoc(doc, "O-O qu\u00ea\u2026?", "Bang-Zoom!-Regular", 38, 465, 3616, 464, 180);
    addParagraphTextToDoc(doc, "Se voc\u00ea acabar em apuros\rpor minha causa\u2026", "Bang-Zoom!-Regular", 36, 362, 4148, 500, 220);
    addParagraphTextToDoc(doc, "Eu vou assumir\ra responsabilidade por\rvoc\u00ea como um homem.", "Bang-Zoom!-Regular", 34, 472, 5636, 478, 195);
    addParagraphTextToDoc(doc, "!!!", "CCJimLee-BoldItalic", 42, 397, 6275, 280, 180);
    addParagraphTextToDoc(doc, "Ele vai se tornar\rum her\u00f3i\u2026", "Bang-Zoom!-Regular", 36, 289, 7854, 336, 180);
    addParagraphTextToDoc(doc, "Pra assumir a\rresponsabilidade por mim\re pela mestra\u2026", "Bang-Zoom!-Regular", 34, 427, 8115, 484, 289);
    addParagraphTextToDoc(doc, "S-Se ele diz\ralgo assim\u2026", "Bang-Zoom!-Regular", 36, 339, 9795, 468, 216);
    addParagraphTextToDoc(doc, "E-Ent\u00e3o eu realmente posso\u2026", "Bang-Zoom!-Italic", 36, 412, 10452, 403, 180);
    addParagraphTextToDoc(doc, "Ficar com voc\u00ea\rmesmo que a mestra\rtamb\u00e9m esteja?", "Bang-Zoom!-Regular", 34, 401, 12221, 434, 227);
    addParagraphTextToDoc(doc, "Sim.", "Bang-Zoom!-Regular", 38, 470, 14242, 280, 180);

    doc.save();
})();

// Process 07.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/07.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "Ah\u2026 Com a mestra,\re com esse homem\u2026", "Bang-Zoom!-Regular", 36, 354, 1234, 535, 180);
    addParagraphTextToDoc(doc, "N-N\u00e3o!", "CCJimLee-BoldItalic", 42, 423, 3901, 280, 180);
    addParagraphTextToDoc(doc, "Eu n\u00e3o sou uma mulher\rt\u00e3o pervertida\u2026", "Bang-Zoom!-Regular", 36, 409, 5273, 495, 238);
    addParagraphTextToDoc(doc, "Ent\u00e3o vamos agora.", "Bang-Zoom!-Regular", 36, 371, 5911, 284, 180);
    addParagraphTextToDoc(doc, "T\u00e1 frio.", "Bang-Zoom!-Regular", 38, 246, 6135, 286, 180);
    addParagraphTextToDoc(doc, "T-Tudo bem.", "Bang-Zoom!-Regular", 38, 417, 7594, 280, 180);
    addParagraphTextToDoc(doc, "\u00d3timo. Pelo\rmenos parece que ela\rrecuperou o \u00e2nimo.", "Bang-Zoom!-Regular", 34, 453, 9485, 517, 252);
    addParagraphTextToDoc(doc, "Eu nunca imaginaria\rque o Jovem Mestre\rYoo era, na verdade,\ruma mulher.", "Bang-Zoom!-Regular", 32, 482, 13162, 539, 272);
    addParagraphTextToDoc(doc, "A Senhorita Seo sabia?", "Bang-Zoom!-Regular", 36, 279, 14402, 393, 180);

    doc.save();
})();

// Process 08.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/08.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "Quem sabe?", "Bang-Zoom!-Regular", 38, 353, 136, 348, 180);
    addParagraphTextToDoc(doc, "Ent\u00e3o voc\u00ea sabia. Bom\u2026", "Bang-Zoom!-Italic", 36, 292, 1464, 382, 180);
    addParagraphTextToDoc(doc, "Devia ser um segredo\rda sua seita, ent\u00e3o\reu entendo.", "Bang-Zoom!-Regular", 34, 467, 1727, 481, 268);
    addParagraphTextToDoc(doc, "Irm\u00e3 J\u00fanior,\rvoc\u00ea me chamou?", "Bang-Zoom!-Regular", 36, 371, 3590, 421, 180);
    addParagraphTextToDoc(doc, "Faz tempo, Irm\u00e3o S\u00eanior\u2026", "Bang-Zoom!-Regular", 36, 466, 8641, 452, 180);
    addParagraphTextToDoc(doc, "Sim.", "Bang-Zoom!-Regular", 38, 241, 9979, 280, 180);
    addParagraphTextToDoc(doc, "Mais importante,\ro que t\u00e1\racontecendo?", "Bang-Zoom!-Regular", 34, 387, 10164, 447, 180);
    addParagraphTextToDoc(doc, "E chamou a Senhorita\rSeo tamb\u00e9m.", "Bang-Zoom!-Regular", 36, 317, 10618, 414, 180);
    addParagraphTextToDoc(doc, "A Senhorita Seo\ragora tamb\u00e9m \u00e9 uma das\rnossas na seita.", "Bang-Zoom!-Regular", 34, 366, 12563, 552, 198);

    doc.save();
})();

// Process 09.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/09.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "Hmph, n\u00e3o vou\rnegar isso.", "Bang-Zoom!-Regular", 36, 349, 180, 403, 180);
    addParagraphTextToDoc(doc, "Enfim, eu ainda\rsou a serva pessoal\rdo Lee Cheolsu!", "Bang-Zoom!-Regular", 34, 395, 1257, 504, 200);
    addParagraphTextToDoc(doc, "S\u00eanior, vou\rdireto ao ponto.", "Bang-Zoom!-Regular", 36, 357, 1959, 507, 232);
    addParagraphTextToDoc(doc, "O fato de voc\u00ea\rter revelado seu g\u00eanero\rna frente de todos\u2026", "Bang-Zoom!-Regular", 34, 400, 3642, 538, 265);
    addParagraphTextToDoc(doc, "Significa que\rvoc\u00ea t\u00e1\rse preparando\u2026", "Bang-Zoom!-Regular", 34, 401, 4186, 401, 236);
    addParagraphTextToDoc(doc, "Pra se tornar\roficialmente a\resposa leg\u00edtima\rdo Irm\u00e3o S\u00eanior?", "Bang-Zoom!-Regular", 32, 459, 6169, 471, 270);
    addParagraphTextToDoc(doc, "I-Isso \u00e9\u2026", "Bang-Zoom!-Regular", 38, 449, 7548, 354, 180);
    addParagraphTextToDoc(doc, "A Irm\u00e3 J\u00fanior\rparece mais fria do\rque o normal hoje\u2026", "Bang-Zoom!-Regular", 34, 320, 9148, 432, 265);
    addParagraphTextToDoc(doc, "N\u00e3o \u00e9 como se eu\rquisesse ser a esposa\rleg\u00edtima ou algo assim\u2026", "Bang-Zoom!-Regular", 34, 441, 9464, 534, 260);
    addParagraphTextToDoc(doc, "Eu devia\rdizer que n\u00e3o.", "Bang-Zoom!-Regular", 36, 424, 10608, 466, 180);
    addParagraphTextToDoc(doc, "Mas\u2026", "Bang-Zoom!-Regular", 38, 402, 11339, 280, 180);
    addParagraphTextToDoc(doc, "A verdade \u00e9 que eu\rtamb\u00e9m quero ser a esposa\rleg\u00edtima dele.", "Bang-Zoom!-Regular", 34, 360, 12366, 466, 276);
    addParagraphTextToDoc(doc, "Eu quero ser\ra mulher dele!", "Bang-Zoom!-Regular", 36, 499, 13415, 413, 180);

    doc.save();
})();

// Process 10.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/10.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "\u2026", "Bang-Zoom!-Regular", 38, 318, 152, 280, 180);
    addParagraphTextToDoc(doc, "Consigo ver\ro desejo e a hesita\u00e7\u00e3o\rda S\u00eanior.", "Bang-Zoom!-Regular", 34, 414, 1194, 475, 206);
    addParagraphTextToDoc(doc, "Eu desejo\ro Irm\u00e3o S\u00eanior\rna mesma medida.", "Bang-Zoom!-Regular", 34, 321, 1712, 483, 201);
    addParagraphTextToDoc(doc, "Mas\u2026", "Bang-Zoom!-Regular", 38, 434, 1970, 280, 180);
    addParagraphTextToDoc(doc, "Por enquanto, preciso apoi\u00e1-la.", "Bang-Zoom!-Regular", 36, 404, 3283, 560, 180);
    addParagraphTextToDoc(doc, "Porque, entre\rn\u00f3s, a S\u00eanior \u00e9 a \u00fanica\rcapaz de enfrentar\u2026", "Bang-Zoom!-Regular", 34, 402, 4374, 560, 264);
    addParagraphTextToDoc(doc, "A S\u00eanior\rImperatriz da Espada\re a Jeok Sawol.", "Bang-Zoom!-Regular", 34, 457, 6832, 504, 192);
    addParagraphTextToDoc(doc, "S\u00eanior Yoo\u2026", "Bang-Zoom!-Regular", 38, 573, 8276, 321, 180);
    addParagraphTextToDoc(doc, "Eu n\u00e3o tenho\ra inten\u00e7\u00e3o de me tornar\ra esposa leg\u00edtima\rdo Irm\u00e3o S\u00eanior.", "Bang-Zoom!-Regular", 32, 375, 8805, 546, 259);
    addParagraphTextToDoc(doc, "Em vez disso, pretendo\rfazer de voc\u00ea a esposa\rleg\u00edtima dele.", "Bang-Zoom!-Regular", 34, 402, 10167, 510, 233);
    addParagraphTextToDoc(doc, "D-De verdade?!", "CCJimLee-BoldItalic", 42, 482, 10746, 435, 180);
    addParagraphTextToDoc(doc, "M-Mas como algu\u00e9m\rcomo eu ousaria\u2026", "Bang-Zoom!-Regular", 36, 343, 12217, 560, 190);
    addParagraphTextToDoc(doc, "N\u00e3o posso entregar\ra posi\u00e7\u00e3o de senhora\rda seita a uma forasteira\rcomo a S\u00eanior Imperatriz\rda Espada\u2026", "Bang-Zoom!-Italic", 32, 348, 12796, 560, 286);
    addParagraphTextToDoc(doc, "Ou a algu\u00e9m\rdo caminho n\u00e3o ortodoxo\rcomo a Jeok Sawol.", "Bang-Zoom!-Regular", 34, 511, 13132, 530, 264);

    doc.save();
})();

// Process 11.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/11.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "Em compara\u00e7\u00e3o\ra essas duas mulheres,\rn\u00e3o foi a S\u00eanior Yoo quem\rconstruiu um v\u00ednculo\rmais forte com ele?", "Bang-Zoom!-Regular", 32, 402, 2207, 560, 316);
    addParagraphTextToDoc(doc, "Irm\u00e3 J\u00fanior\u2026", "Bang-Zoom!-Regular", 38, 271, 2741, 280, 187);
    addParagraphTextToDoc(doc, "Por que voc\u00ea t\u00e1\rdizendo essas coisas?", "Bang-Zoom!-Regular", 36, 246, 4289, 481, 203);
    addParagraphTextToDoc(doc, "Eu tamb\u00e9m gosto\rdo Irm\u00e3o S\u00eanior.", "Bang-Zoom!-Regular", 36, 398, 4856, 395, 180);
    addParagraphTextToDoc(doc, "Mas sei\ro meu lugar.", "Bang-Zoom!-Regular", 36, 522, 6377, 417, 193);
    addParagraphTextToDoc(doc, "Por isso, quero\rme tornar a segunda\resposa dele\u2026", "Bang-Zoom!-Regular", 34, 399, 6925, 425, 352);
    addParagraphTextToDoc(doc, "E dar \u00e0 luz\rseus filhos.", "Bang-Zoom!-Regular", 36, 391, 8676, 460, 182);
    addParagraphTextToDoc(doc, "\u2026!", "Bang-Zoom!-Regular", 38, 547, 9215, 280, 180);
    addParagraphTextToDoc(doc, "Certo. Se eu n\u00e3o\rpuder curar a minha\rconstitui\u00e7\u00e3o est\u00e9ril\u2026", "Bang-Zoom!-Italic", 34, 394, 10698, 486, 216);
    addParagraphTextToDoc(doc, "Ent\u00e3o talvez seja\rmelhor a minha irm\u00e3\rde seita ter os filhos\rdele em meu lugar.", "Bang-Zoom!-Regular", 32, 401, 12496, 560, 308);

    doc.save();
})();

// Process 12.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/12.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "E-Espera um minuto!", "Bang-Zoom!-Regular", 36, 336, 180, 391, 180);
    addParagraphTextToDoc(doc, "D-Do que voc\u00eas\rt\u00e3o falando?!", "CCJimLee-BoldItalic", 40, 509, 472, 445, 238);
    addParagraphTextToDoc(doc, "O que acha de se tornar\ra terceira esposa dele,\rSenhorita Seo?", "Bang-Zoom!-Regular", 34, 314, 2190, 509, 264);
    addParagraphTextToDoc(doc, "N\u00f3s tr\u00eas, a S\u00eanior\rYoo, voc\u00ea e eu, podemos\rpreencher a posi\u00e7\u00e3o\rdas tr\u00eas esposas entre\ras suas tr\u00eas esposas\re concubinas\u2026", "Bang-Zoom!-Regular", 32, 401, 2891, 560, 283);
    addParagraphTextToDoc(doc, "E viver o resto\rde nossas vidas juntas\rcom o Irm\u00e3o S\u00eanior.", "Bang-Zoom!-Regular", 34, 385, 4295, 560, 252);
    addParagraphTextToDoc(doc, "Q-Quem deu a voc\u00ea\ro direito de decidir\ro meu futuro?!", "Bang-Zoom!-Regular", 34, 447, 6031, 560, 344);
    addParagraphTextToDoc(doc, "Voc\u00ea n\u00e3o tem\rsentimentos pelo Irm\u00e3o\rS\u00eanior tamb\u00e9m?", "Bang-Zoom!-Regular", 34, 296, 6639, 525, 280);
    addParagraphTextToDoc(doc, "I-Isso \u00e9\u2026", "Bang-Zoom!-Regular", 38, 323, 8592, 332, 180);
    addParagraphTextToDoc(doc, "Ent\u00e3o\u2026", "Bang-Zoom!-Regular", 38, 283, 9148, 280, 180);
    addParagraphTextToDoc(doc, "Voc\u00ea deveria\rapoiar a S\u00eanior\rYoo tamb\u00e9m.", "Bang-Zoom!-Regular", 34, 503, 10584, 466, 220);
    addParagraphTextToDoc(doc, "Sobin, voc\u00ea acompanhou\ro nosso benfeitor\rdireitinho at\u00e9 a sa\u00edda?", "Bang-Zoom!-Regular", 34, 473, 12616, 526, 192);

    doc.save();
})();

// Process 13.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/106/psd_limpos/13.psd");
    var doc;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].fullName.fsName == fileRef.fsName) {
            doc = app.documents[i];
            app.activeDocument = doc;
            break;
        }
    }
    if (!doc) {
        doc = app.open(fileRef);
    }
    
    setupLayers(doc);
    
    addParagraphTextToDoc(doc, "De agora em diante\u2026", "Bang-Zoom!-Regular", 36, 317, 225, 468, 180);
    addParagraphTextToDoc(doc, "Acho que nunca mais\rvou conseguir me sentir\rfeliz diante da mestra\rcomo antes.", "Bang-Zoom!-Regular", 32, 381, 1814, 560, 254);
    addParagraphTextToDoc(doc, "Sobre os\rseus sentimentos\rpor ele\u2026", "Bang-Zoom!-Italic", 34, 439, 2396, 396, 219);
    addParagraphTextToDoc(doc, "T\u00f4 perguntando se voc\u00ea\rconversou sobre isso\rcom o nosso benfeitor.", "Bang-Zoom!-Regular", 34, 420, 3773, 560, 275);
    addParagraphTextToDoc(doc, "M-Mestra\u2026 Do que\ra senhora t\u00e1 falando?\rMeus sentimentos?\rO que quer dizer?", "Bang-Zoom!-Italic", 32, 395, 5810, 560, 392);
    addParagraphTextToDoc(doc, "Mesmo que fosse\rqualquer outra pessoa\u2026", "Bang-Zoom!-Regular", 36, 437, 6403, 462, 180);
    addParagraphTextToDoc(doc, "Voc\u00ea n\u00e3o precisa\rmentir na frente de mim,\ra sua mestra.", "Bang-Zoom!-Regular", 34, 354, 8878, 560, 222);

    doc.save();
})();

alert("Capítulo 106 de O Eunuco letreirado com sucesso em todas as 13 páginas! Todos os 140 balões perfeitamente alinhados e diagramados.");
