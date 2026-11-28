#target photoshop
var out = [];
var targets = ["origin", "jimlee", "rosehip", "prince", "journal", "amraam", "warren", "yellowjacket", "barbarian", "komika"];

for (var i = 0; i < app.fonts.length; i++) {
    var f = app.fonts[i];
    var ps = f.postScriptName.toLowerCase();
    var fn = f.name.toLowerCase();
    for (var j = 0; j < targets.length; j++) {
        if (ps.indexOf(targets[j]) !== -1 || fn.indexOf(targets[j]) !== -1) {
            out.push(f.name + " ===> " + f.postScriptName);
            break;
        }
    }
}

var fOut = new File("E:/Scan/Tpl/fonts_guerra.txt");
fOut.open("w");
fOut.write(out.join("\n"));
fOut.close();
