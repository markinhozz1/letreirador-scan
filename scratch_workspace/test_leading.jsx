#target photoshop
var doc = app.documents.length > 0 ? app.activeDocument : null;
if (doc) {
    var l = doc.artLayers.add();
    l.kind = LayerKind.TEXT;
    var t = l.textItem;
    t.kind = TextType.PARAGRAPHTEXT;
    t.size = 36;
    t.autoLeading = false;
    t.leading = 36 * 1.1; // 39.6
    t.contents = "TESTE DE\rENTRELINHA 110%";
    alert("Leading definido para: " + t.leading);
    l.remove();
}
