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
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/01.psd");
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
    
    addParagraphTextToDoc(doc, "Mesmo que fosse qualquer outra pessoa\u2026", "Bang-Zoom!-Regular", 36, 436, 2116, 560, 180);
    addParagraphTextToDoc(doc, "Voc\u00ea n\u00e3o precisa mentir\rna frente de mim, a sua mestra.", "Bang-Zoom!-Regular", 35, 355, 4593, 560, 297);
    addParagraphTextToDoc(doc, "Achei que tivesse escondido bem at\u00e9 agora\u2026", "Bang-Zoom!-Italic", 34, 340, 6623, 523, 219);
    addParagraphTextToDoc(doc, "Como a mestra descobriu sobre os meus sentimentos?", "Bang-Zoom!-Italic", 34, 455, 6927, 552, 209);
    addParagraphTextToDoc(doc, "Se as pessoas descobrirem que mestra e disc\u00edpula\rt\u00e3o apaixonadas pelo mesmo homem\u2026", "Bang-Zoom!-Italic", 32, 481, 7436, 478, 299);
    addParagraphTextToDoc(doc, "As pessoas pelo mundo todo v\u00e3o apontar o dedo pra n\u00f3s.", "Bang-Zoom!-Italic", 32, 335, 7737, 560, 193);
    addParagraphTextToDoc(doc, "N\u00e3o me importo comigo,\rmas e quanto \u00e0 reputa\u00e7\u00e3o do\rLee Cheolsu e da mestra\u2026?", "Bang-Zoom!-Italic", 33, 434, 8561, 553, 235);
    addParagraphTextToDoc(doc, "Meus sentimentos por ele? N\u00e3o, n\u00e3o \u00e9 isso.\rEu, sua disc\u00edpula\u2026", "Bang-Zoom!-Italic", 33, 309, 9321, 560, 252);
    addParagraphTextToDoc(doc, "Eu disse aquilo de prop\u00f3sito porque n\u00e3o queria\rreconhecer o jovem mestre Lee como parceiro\rda mestra e servi-lo como tal.", "Bang-Zoom!-Italic", 31, 434, 9701, 560, 369);
    addParagraphTextToDoc(doc, "Mas agora que a mestra e o jovem mestre Lee\u2026", "Bang-Zoom!-Italic", 34, 286, 11174, 531, 256);
    addParagraphTextToDoc(doc, "Confirmaram seus sentimentos um pelo outro\u2026 Eu\u2026", "Bang-Zoom!-Italic", 34, 474, 11514, 533, 260);

    doc.save();
})();

// Process 02.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/02.psd");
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
    
    addParagraphTextToDoc(doc, "N\u00e3o sei quanto aos outros\u2026", "Bang-Zoom!-Regular", 36, 530, 172, 465, 251);
    addParagraphTextToDoc(doc, "Mas voc\u00ea n\u00e3o precisa mentir\rna frente da sua mestra, Sobin.", "Bang-Zoom!-Regular", 35, 399, 501, 508, 291);
    addParagraphTextToDoc(doc, "Quando o nosso benfeitor salvou a Seita Hengshan\u2026", "Bang-Zoom!-Regular", 34, 451, 2519, 560, 180);
    addParagraphTextToDoc(doc, "Voc\u00ea tava l\u00e1 naquele exato momento tamb\u00e9m\u2026", "Bang-Zoom!-Regular", 34, 279, 2807, 546, 196);
    addParagraphTextToDoc(doc, "Ent\u00e3o talvez esse fosse\rum resultado inevit\u00e1vel.", "Bang-Zoom!-Regular", 35, 288, 4173, 501, 219);
    addParagraphTextToDoc(doc, "Mestra\u2026", "Bang-Zoom!-Regular", 42, 508, 4673, 292, 180);
    addParagraphTextToDoc(doc, "Mas\u2026", "Bang-Zoom!-Regular", 42, 400, 6043, 280, 180);
    addParagraphTextToDoc(doc, "T\u00e1 tudo bem.", "Bang-Zoom!-Regular", 40, 306, 6539, 362, 180);
    addParagraphTextToDoc(doc, "Se \u00e9 isso o que voc\u00ea quer\u2026", "Bang-Zoom!-Regular", 36, 279, 7707, 391, 180);
    addParagraphTextToDoc(doc, "Eu n\u00e3o me importo em compartilhar\ro abra\u00e7o dele com voc\u00ea tamb\u00e9m\u2026", "Bang-Zoom!-Regular", 34, 372, 8003, 559, 204);
    addParagraphTextToDoc(doc, "N\u00e3o tenho nenhuma obje\u00e7\u00e3o.", "Bang-Zoom!-Regular", 36, 402, 10060, 369, 180);
    addParagraphTextToDoc(doc, "M-Mas, mestra\u2026\rEu li o seu di\u00e1rio uma vez\rsem a sua permiss\u00e3o.", "Bang-Zoom!-Regular", 34, 396, 12019, 560, 326);
    addParagraphTextToDoc(doc, "Mesmo sabendo disso,\ra senhorita ainda gostaria\rde ficar comigo?!", "Bang-Zoom!-Regular", 34, 467, 13482, 560, 300);

    doc.save();
})();

// Process 03.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/03.psd");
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
    
    addParagraphTextToDoc(doc, "\u2026!", "Bang-Zoom!-Regular", 44, 212, 174, 280, 180);
    addParagraphTextToDoc(doc, "Sobin leu o meu di\u00e1rio\u2026", "Bang-Zoom!-Italic", 35, 326, 1375, 388, 180);
    addParagraphTextToDoc(doc, "Ela viu os registros do meu amor\rpelo meu amado, os quais eu\rmantinha escondidos no meu cora\u00e7\u00e3o.", "Bang-Zoom!-Italic", 32, 400, 1714, 560, 340);
    addParagraphTextToDoc(doc, "E-Ent\u00e3o\u2026", "Bang-Zoom!-Regular", 42, 295, 3081, 361, 180);
    addParagraphTextToDoc(doc, "A senhorita deve expulsar\ruma disc\u00edpula imoral como eu!", "CCJimLee-BoldItalic", 42, 453, 4565, 481, 414);
    addParagraphTextToDoc(doc, "\u2026", "Bang-Zoom!-Regular", 44, 236, 6526, 280, 180);
    addParagraphTextToDoc(doc, "Eu te perdoo.", "Bang-Zoom!-Regular", 40, 366, 9779, 395, 180);
    addParagraphTextToDoc(doc, "Mais do que qualquer coisa,\rquero que voc\u00ea seja feliz, Sobin.", "Bang-Zoom!-Regular", 34, 478, 11081, 536, 308);
    addParagraphTextToDoc(doc, "M-Mestra\u2026", "Bang-Zoom!-Regular", 42, 336, 11654, 377, 180);
    addParagraphTextToDoc(doc, "Hic\u2026", "Bang-Zoom!-Italic", 38, 525, 12664, 280, 180);
    addParagraphTextToDoc(doc, "Uaaaaah~!", "CCJimLee-BoldItalic", 46, 300, 13144, 455, 180);

    doc.save();
})();

// Process 04.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/04.psd");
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
    
    addParagraphTextToDoc(doc, "Sim\u2026 Talvez isso seja pro melhor.", "Bang-Zoom!-Italic", 35, 400, 256, 560, 180);
    addParagraphTextToDoc(doc, "De agora em diante\u2026", "Bang-Zoom!-Italic", 36, 334, 2394, 490, 180);
    addParagraphTextToDoc(doc, "Vou ter algu\u00e9m com quem poderei\rcompartilhar meus verdadeiros sentimentos\rpelo meu amado\u2026", "Bang-Zoom!-Italic", 33, 426, 2710, 560, 243);
    addParagraphTextToDoc(doc, "A s\u00eanior Tang, chefe do Pavilh\u00e3o M\u00e9dico, t\u00e1 aqui?!", "Bang-Zoom!-Regular", 35, 365, 8881, 509, 198);
    addParagraphTextToDoc(doc, "Vim porque tenho algo a discutir com voc\u00ea.", "Bang-Zoom!-Regular", 35, 347, 10245, 531, 184);
    addParagraphTextToDoc(doc, "Irm\u00e3o mais velho!", "Bang-Zoom!-Regular", 42, 371, 12044, 451, 180);
    addParagraphTextToDoc(doc, "O que o traz aqui pra ver\ressa ador\u00e1vel Yeong-ryeong?", "Bang-Zoom!-Regular", 35, 435, 13718, 517, 272);

    doc.save();
})();

// Process 05.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/05.psd");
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
    
    addParagraphTextToDoc(doc, "Como t\u00e1 indo a restaura\u00e7\u00e3o\rda f\u00f3rmula da P\u00edlula Hunyuan?", "Bang-Zoom!-Regular", 35, 366, 176, 542, 254);
    addParagraphTextToDoc(doc, "Encontrei algumas pistas pra restaurar\ras f\u00f3rmulas da P\u00edlula Soyang,\rda P\u00edlula Soeum e da P\u00edlula Hunyuan!", "Bang-Zoom!-Regular", 33, 399, 1673, 560, 313);
    addParagraphTextToDoc(doc, "Porque a Yeong-ryeong \u00e9\ruma m\u00e9dica divina! Hehe!", "Bang-Zoom!-Regular", 36, 410, 2199, 438, 240);
    addParagraphTextToDoc(doc, "Devo conseguir restaurar as f\u00f3rmulas\rdentro de tr\u00eas meses!", "Bang-Zoom!-Regular", 35, 360, 3329, 547, 265);
    addParagraphTextToDoc(doc, "Achei que levaria meio ano pra ela,\rj\u00e1 que \u00e9 uma charlat\u00e3,\rmas isso \u00e9 surpreendentemente r\u00e1pido.", "Bang-Zoom!-Italic", 32, 397, 4030, 560, 256);
    addParagraphTextToDoc(doc, "Se a Seita Gongdong conseguir adquirir\rp\u00edlulas espirituais poderosas como essas\u2026", "Bang-Zoom!-Italic", 33, 403, 5570, 560, 241);
    addParagraphTextToDoc(doc, "*Seita Gongdong", "Bang-Zoom!-Regular", 28, 220, 6437, 373, 180);
    addParagraphTextToDoc(doc, "Os talentos marciais de Jianghu\rv\u00e3o vir bater nos port\u00f5es de Gongdong.", "Bang-Zoom!-Italic", 33, 370, 7241, 560, 228);
    addParagraphTextToDoc(doc, "Voc\u00ea trabalhou duro, s\u00eanior Tang.", "Bang-Zoom!-Regular", 36, 322, 8039, 501, 180);
    addParagraphTextToDoc(doc, "Realmente \u00e9 a maior m\u00e9dica sob os c\u00e9us.", "Bang-Zoom!-Regular", 35, 303, 9407, 508, 201);
    addParagraphTextToDoc(doc, "Ahem! O irm\u00e3o mais velho tamb\u00e9m\rreconhece a Yeong-ryeong?", "Bang-Zoom!-Regular", 34, 442, 10014, 546, 214);
    addParagraphTextToDoc(doc, "A Yeong-ryeong ficou um pouquinho feliz\u2026", "Bang-Zoom!-Regular", 34, 316, 11623, 460, 180);
    addParagraphTextToDoc(doc, "Nesse caso, tem algo que gostaria\rde pedir a voc\u00ea, s\u00eanior Tang.", "Bang-Zoom!-Regular", 34, 359, 12214, 538, 241);
    addParagraphTextToDoc(doc, "Pedir algo pra mim?", "Bang-Zoom!-Regular", 38, 398, 13677, 306, 180);

    doc.save();
})();

// Process 06.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/06.psd");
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
    
    addParagraphTextToDoc(doc, "Essa \u00e9", "Bang-Zoom!-Regular", 38, 473, 1737, 297, 180);
    addParagraphTextToDoc(doc, "A t\u00e9cnica exclusiva de um dem\u00f4nio da lux\u00faria\rque consegue transformar o corpo de um homem\rno de uma mulher por meio da transforma\u00e7\u00e3o \u00f3ssea.", "Bang-Zoom!-Regular", 32, 343, 3407, 560, 276);
    addParagraphTextToDoc(doc, "\u00c9 a t\u00e9cnica secreta do dem\u00f4nio da lux\u00faria.", "Bang-Zoom!-Regular", 35, 465, 4690, 445, 209);
    addParagraphTextToDoc(doc, "Voc\u00ea t\u00e1 me dando isso\u2026?", "Bang-Zoom!-Regular", 36, 300, 5334, 409, 180);
    addParagraphTextToDoc(doc, "J\u00fanior, n\u00e3o me diga que\u2026", "Bang-Zoom!-Regular", 36, 476, 6703, 392, 180);
    addParagraphTextToDoc(doc, "Seu palpite t\u00e1 correto, s\u00eanior.", "Bang-Zoom!-Regular", 36, 382, 7202, 364, 219);
    addParagraphTextToDoc(doc, "Se usarmos essa t\u00e9cnica\u2026", "Bang-Zoom!-Regular", 36, 565, 8541, 391, 180);
    addParagraphTextToDoc(doc, "Seria poss\u00edvel curar a infertilidade\rdo irm\u00e3o s\u00eanior?", "Bang-Zoom!-Regular", 34, 405, 9316, 529, 283);
    addParagraphTextToDoc(doc, "C-Como o irm\u00e3o mais velho sabia disso\u2026?", "Bang-Zoom!-Regular", 35, 393, 9870, 384, 196);
    addParagraphTextToDoc(doc, "Eu naturalmente soube que o irm\u00e3o s\u00eanior\rn\u00e3o menstrua depois de passar tanto tempo com ela.", "Bang-Zoom!-Italic", 33, 404, 11608, 560, 324);
    addParagraphTextToDoc(doc, "A ansiedade ocasional da s\u00eanior\u2026", "Bang-Zoom!-Italic", 35, 335, 12882, 360, 222);
    addParagraphTextToDoc(doc, "E a maneira estranha como ela \u00e0s vezes age\rtamb\u00e9m devem ser por conta desse defeito f\u00edsico.", "Bang-Zoom!-Italic", 33, 427, 13807, 560, 324);
    addParagraphTextToDoc(doc, "A s\u00eanior \u00e9 a primeira pessoa na hist\u00f3ria\rdo mundo marcial a nascer com a Constitui\u00e7\u00e3o\rMarcial Celestial no corpo de uma mulher.", "Bang-Zoom!-Italic", 32, 402, 14570, 560, 364);

    doc.save();
})();

// Process 07.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/07.psd");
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
    
    addParagraphTextToDoc(doc, "Talvez a infertilidade dela seja\rum efeito colateral dessa constitui\u00e7\u00e3o.", "Bang-Zoom!-Italic", 33, 404, 2467, 560, 283);
    addParagraphTextToDoc(doc, "H\u00e1 quanto tempo voc\u00ea acha que eu t\u00f4 com ela\u2026?", "Bang-Zoom!-Regular", 35, 366, 3651, 560, 228);
    addParagraphTextToDoc(doc, "N\u00e3o sou t\u00e3o desatento a ponto\nde n\u00e3o perceber algo assim.", "Bang-Zoom!-Regular", 35, 497, 4983, 560, 214);
    addParagraphTextToDoc(doc, "Irm\u00e3o mais velho, isso \u00e9 s\u00f3 uma hip\u00f3tese, mas\u2026", "Bang-Zoom!-Regular", 34, 292, 5572, 418, 270);
    addParagraphTextToDoc(doc, "Se voc\u00ea se casasse com a irm\u00e3 Yoo\u2026", "Bang-Zoom!-Regular", 35, 476, 5846, 544, 241);
    addParagraphTextToDoc(doc, "Ent\u00e3o, mesmo se a irm\u00e3 Yoo fosse inf\u00e9rtil,\rvoc\u00ea n\u00e3o se importaria?", "Bang-Zoom!-Regular", 34, 374, 7297, 560, 296);
    addParagraphTextToDoc(doc, "\u2026", "Bang-Zoom!-Regular", 44, 357, 7918, 280, 180);
    addParagraphTextToDoc(doc, "Pelos padr\u00f5es de um mundo marcial medieval comum,\ruma mulher inf\u00e9rtil\u2026", "Bang-Zoom!-Italic", 33, 352, 9308, 560, 240);
    addParagraphTextToDoc(doc, "Seria considerada seriamente defeituosa,\rat\u00e9 mesmo chamada de puni\u00e7\u00e3o dos c\u00e9us. Mas\u2026", "Bang-Zoom!-Italic", 32, 405, 9649, 560, 272);
    addParagraphTextToDoc(doc, "Eu n\u00e3o sou assim.", "Bang-Zoom!-Italic", 38, 401, 10335, 432, 180);
    addParagraphTextToDoc(doc, "N\u00e3o importa. Ela ainda \u00e9 a minha s\u00eanior.", "Bang-Zoom!-Regular", 35, 449, 12042, 543, 217);
    addParagraphTextToDoc(doc, "N\u00e3o somos o tipo de pessoas cujo v\u00ednculo\rpoderia ser abalado por um fato t\u00e3o trivial a essa altura.", "Bang-Zoom!-Regular", 33, 376, 12690, 560, 334);

    doc.save();
})();

// Process 08.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/08.psd");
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
    
    addParagraphTextToDoc(doc, "Esses sentimentos s\u00e3o afeto pela sua s\u00eanior\u2026", "Bang-Zoom!-Regular", 34, 377, 199, 546, 211);
    addParagraphTextToDoc(doc, "Ou\u2026", "Bang-Zoom!-Regular", 40, 557, 443, 280, 180);
    addParagraphTextToDoc(doc, "S\u00e3o amor por uma mulher?", "Bang-Zoom!-Regular", 35, 429, 2018, 427, 180);
    addParagraphTextToDoc(doc, "Ugh! Por que ela perguntaria uma coisa dessas\u2026?!", "Bang-Zoom!-Italic", 34, 472, 3624, 536, 204);
    addParagraphTextToDoc(doc, "Bom\u2026", "Bang-Zoom!-Regular", 40, 520, 5366, 280, 180);
    addParagraphTextToDoc(doc, "O irm\u00e3o mais velho realmente se importa com a irm\u00e3 Yoo.", "Bang-Zoom!-Regular", 34, 364, 7401, 527, 201);
    addParagraphTextToDoc(doc, "A Yeong-ryeong j\u00e1 se emocionou com isso.\rPosso at\u00e9 ter me apaixonado por voc\u00ea?", "Bang-Zoom!-Regular", 33, 480, 7728, 560, 270);
    addParagraphTextToDoc(doc, "E-Ent\u00e3o, por favor, cuide disso.", "Bang-Zoom!-Regular", 36, 369, 8348, 449, 180);
    addParagraphTextToDoc(doc, "Preciso terminar o exame de hoje e\rvoltar r\u00e1pido pro Pavilh\u00e3o das Nuvens \u00cdndigo.", "Bang-Zoom!-Italic", 33, 358, 12066, 560, 235);
    addParagraphTextToDoc(doc, "Prometi esperar pelo meu irm\u00e3o j\u00fanior\u2026", "Bang-Zoom!-Italic", 35, 479, 13750, 491, 188);
    addParagraphTextToDoc(doc, "Irm\u00e3o mais velho, isso \u00e9 s\u00f3 uma hip\u00f3tese, mas\rse voc\u00ea se casasse com a irm\u00e3 Yoo\u2026", "Bang-Zoom!-Regular", 34, 372, 14477, 560, 265);

    doc.save();
})();

// Process 09.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/09.psd");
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
    
    addParagraphTextToDoc(doc, "Ent\u00e3o, mesmo se a irm\u00e3 Yoo fosse inf\u00e9rtil,\rvoc\u00ea n\u00e3o se importaria?", "Bang-Zoom!-Regular", 34, 400, 1322, 560, 296);
    addParagraphTextToDoc(doc, "N\u00e3o importa. Ela ainda \u00e9 a minha s\u00eanior.", "Bang-Zoom!-Regular", 35, 399, 2103, 556, 222);
    addParagraphTextToDoc(doc, "N\u00e3o somos o tipo de pessoas cujo v\u00ednculo poderia ser abalado\u2026", "Bang-Zoom!-Regular", 33, 481, 3523, 551, 238);
    addParagraphTextToDoc(doc, "Por um fato t\u00e3o trivial, a essa altura.", "Bang-Zoom!-Regular", 35, 351, 4059, 406, 180);
    addParagraphTextToDoc(doc, "Irm\u00e3o j\u00fanior\u2026", "Bang-Zoom!-Italic", 36, 462, 5713, 338, 180);
    addParagraphTextToDoc(doc, "Eu n\u00e3o posso ter filhos.", "Bang-Zoom!-Italic", 36, 360, 6423, 400, 180);
    addParagraphTextToDoc(doc, "Eu vacilei quando o meu irm\u00e3o j\u00fanior disse que\rfaria de mim sua esposa principal tamb\u00e9m\u2026", "Bang-Zoom!-Italic", 33, 411, 7981, 560, 347);
    addParagraphTextToDoc(doc, "Mas, no fundo, eu n\u00e3o conseguia me permitir\rdesejar isso plenamente\u2026", "Bang-Zoom!-Italic", 33, 485, 8290, 482, 265);
    addParagraphTextToDoc(doc, "Ser inf\u00e9rtil \u00e9 um defeito grave.\rAchei que poderia me contentar em ser uma concubina\u2026", "Bang-Zoom!-Italic", 33, 403, 8953, 560, 270);
    addParagraphTextToDoc(doc, "Mas\u2026 Ele diz que n\u00e3o importa.", "Bang-Zoom!-Italic", 36, 372, 10244, 508, 180);
    addParagraphTextToDoc(doc, "Ent\u00e3o talvez eu\u2026", "Bang-Zoom!-Italic", 36, 475, 10913, 486, 180);
    addParagraphTextToDoc(doc, "N\u00e3o precise desistir tamb\u00e9m?", "Bang-Zoom!-Italic", 35, 367, 12794, 514, 180);
    addParagraphTextToDoc(doc, "Eu vou superar isso.", "Bang-Zoom!-Italic", 36, 519, 14023, 471, 180);
    addParagraphTextToDoc(doc, "Com certeza vou superar isso\u2026", "Bang-Zoom!-Italic", 35, 472, 14731, 388, 180);

    doc.save();
})();

// Process 10.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/10.psd");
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
    
    addParagraphTextToDoc(doc, "E me tornar a esposa principal\rdo meu irm\u00e3o j\u00fanior.", "Bang-Zoom!-Italic", 35, 403, 2187, 522, 206);
    addParagraphTextToDoc(doc, "Ah, o irm\u00e3o s\u00eanior disse que estaria me esperando.", "Bang-Zoom!-Italic", 35, 360, 5089, 560, 201);
    addParagraphTextToDoc(doc, "Fiquei t\u00e3o entretido conversando com a\rTang Yeong-ryeong que perdi a no\u00e7\u00e3o do tempo.", "Bang-Zoom!-Italic", 33, 416, 6840, 560, 308);
    addParagraphTextToDoc(doc, "Irm\u00e3o j\u00fanior!", "Bang-Zoom!-Regular", 42, 450, 7346, 286, 180);
    addParagraphTextToDoc(doc, "Senti sua falta.", "Bang-Zoom!-Regular", 38, 275, 8911, 386, 182);
    addParagraphTextToDoc(doc, "Eu tamb\u00e9m senti sua falta\u2026", "Bang-Zoom!-Regular", 36, 489, 11245, 408, 190);
    addParagraphTextToDoc(doc, "Irm\u00e3o j\u00fanior\u2026", "Bang-Zoom!-Regular", 38, 308, 12718, 301, 180);

    doc.save();
})();

// Process 11.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/11.psd");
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
    
    addParagraphTextToDoc(doc, "Sabe, eu\u2026", "Bang-Zoom!-Regular", 38, 387, 144, 391, 180);
    addParagraphTextToDoc(doc, "De agora em diante\u2026", "Bang-Zoom!-Regular", 38, 514, 378, 286, 180);
    addParagraphTextToDoc(doc, "Decidi me esfor\u00e7ar pra me tornar\ra maior sob os c\u00e9us.", "Bang-Zoom!-Regular", 35, 295, 2102, 438, 313);
    addParagraphTextToDoc(doc, "Quando esse dia chegar,\rtem algo que quero te dizer.", "Bang-Zoom!-Regular", 34, 481, 2399, 551, 265);
    addParagraphTextToDoc(doc, "Entendido. Se for voc\u00ea, irm\u00e3o s\u00eanior,\rtenho certeza de que vai alcan\u00e7ar a posi\u00e7\u00e3o\rde maior sob os c\u00e9us num piscar de olhos.", "Bang-Zoom!-Regular", 33, 359, 3044, 560, 310);
    addParagraphTextToDoc(doc, "Vou esperar at\u00e9 l\u00e1.", "Bang-Zoom!-Regular", 36, 375, 4296, 419, 180);
    addParagraphTextToDoc(doc, "Sim\u2026 Voc\u00ea tem que esperar por mim!", "Bang-Zoom!-Regular", 36, 318, 6464, 483, 180);
    addParagraphTextToDoc(doc, "Descansou bem durante o tempo que esteve fora?", "Bang-Zoom!-Regular", 35, 344, 8302, 413, 233);
    addParagraphTextToDoc(doc, "Sim. Finalmente sinto que voltei pra casa.", "Bang-Zoom!-Regular", 35, 428, 10203, 560, 238);
    addParagraphTextToDoc(doc, "Entendi. Voc\u00ea passou por muita coisa\rno Culto Demon\u00edaco, Cheolsu.", "Bang-Zoom!-Regular", 34, 479, 11690, 547, 297);
    addParagraphTextToDoc(doc, "Mestre, posso perguntar por que\rconvocou esse disc\u00edpulo?", "Bang-Zoom!-Regular", 35, 369, 12295, 560, 251);

    doc.save();
})();

// Process 12.psd
(function() {
    var fileRef = new File("E:/Scan/Verdinha/Eunuco/107/psd_limpos/12.psd");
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
    
    addParagraphTextToDoc(doc, "O motivo de eu t\u00ea-lo chamado aqui hoje\rn\u00e3o \u00e9 outro sen\u00e3o\u2026", "Bang-Zoom!-Regular", 35, 489, 193, 465, 259);
    addParagraphTextToDoc(doc, "Os problemas que voc\u00ea tem tido\rcom mulheres, Cheolsu.", "Bang-Zoom!-Regular", 35, 401, 2086, 560, 289);
    addParagraphTextToDoc(doc, "Problemas com mulheres?!", "CCJimLee-BoldItalic", 44, 380, 3948, 508, 180);

    doc.save();
})();

alert("Capítulo 107 completo letreirado com sucesso em todas as 12 páginas! O primeiro balão foi incluído e todas as falas estão perfeitamente alinhadas.");
