r"""
Manga Typesetter Pro - Sistema Otimizado de Letreiramento Automático
Suporta: 'O Eunuco' e 'Demônio Celestial'

Otimizações implementadas:
1. Photoshop Turbo Engine via ExtendScript:
   - doc.suspendHistory(): suspende redesenho de tela e histórico individual por balão (3x a 5x mais rápido no Photoshop).
   - app.displayDialogs = DialogModes.NO: suprime diálogos modais.
   - TextType.PARAGRAPHTEXT com bounding boxes proporcionais e centralizadas.
   - Zero mojibake via escape universal Unicode (\uXXXX).
2. Detecção e Pré-processamento Inteligente:
   - Leitura multi-encoding (UTF-8, UTF-8-SIG, CP1252) com higienização de hifens invisíveis (\xad), zero-width spaces e BOM.
   - Auto-detecção de corte/offset no topo da Página 01 (banners de aviso).
   - Filtro geométrico automático para marcas d'água de scans e créditos finais.
   - Formatação harmônica em diamante/oval (fast_wrap_balloon).
   - Tipografia automática baseada no estilo de fala (normal, pensamento, grito, narração, fala fora).
3. Execução Direta:
   - Gera o arquivo .jsx otimizado e pode disparar diretamente para o Photoshop via COM se o app estiver aberto.
"""

import os
import sys
import re
import cv2
import numpy as np
from PIL import Image
from psd_tools import PSDImage

# Tipografia e Estilos
TYPOGRAPHY = {
    "eunuco": {
        "name": "O Eunuco",
        "styles": {
            "normal": {"font": "Bang-Zoom!-Regular", "base_size": 35, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "pensamento": {"font": "Bang-Zoom!-Italic", "base_size": 33, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "grito": {"font": "CCJimLee-BoldItalic", "base_size": 42, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "grito_alto": {"font": "CCShoutOut-Bold", "base_size": 48, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "fala_fora": {"font": "Dominican", "base_size": 40, "tracking": -30, "color": [0, 0, 0]},
            "fala_demonio": {"font": "Dominican", "base_size": 40, "tracking": -30, "color": [192, 28, 28]},
            "quadrado": {"font": "CCTallTales-Regular", "base_size": 36, "tracking": 0, "color": [0, 0, 0]},
            "secundaria": {"font": "HandofSeanPro-Regular", "base_size": 28, "tracking": 0, "color": [0, 0, 0]},
        }
    },
    "demonio_celestial": {
        "name": "Demônio Celestial",
        "styles": {
            "normal": {"font": "CCOriginStory-Regular", "base_size": 36, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "pensamento": {"font": "CCOriginStory-Italic", "base_size": 34, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "grito": {"font": "CCAdamKubert-Bold", "base_size": 42, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "grito_especial": {"font": "harmless", "base_size": 34, "tracking": 0, "color": [0, 0, 0]},
            "sistema": {"font": "GloucesterMT-ExtraCondensed", "base_size": 52, "tracking": 0, "color": [0, 0, 0]},
            "quadrado": {"font": "CCTallTales-Regular", "base_size": 34, "tracking": 0, "color": [0, 0, 0]},
            "fala_fora": {"font": "CCPrinceOfDarkness-Regular", "base_size": 54, "tracking": 0, "color": [0, 0, 0]},
            "secundaria": {"font": "HandofSeanPro-Regular", "base_size": 28, "tracking": 0, "color": [0, 0, 0]},
        }
    },
    "recluso_supremo": {
        "name": "Recluso Supremo",
        "styles": {
            "normal": {"font": "CCFontropolis-Regular", "base_size": 36, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "pensamento": {"font": "CCFontropolis-Italic", "base_size": 34, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "grito": {"font": "CCJimLee-BoldItalic", "base_size": 42, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "grito_alto": {"font": "CCShoutOut-Bold", "base_size": 48, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "sistema": {"font": "GloucesterMT-ExtraCondensed", "base_size": 50, "tracking": 0, "color": [255, 255, 255]},
            "quadrado": {"font": "CCTallTales-Regular", "base_size": 36, "tracking": 0, "color": [0, 0, 0]},
            "fala_fora": {"font": "CCPrinceOfDarkness-Regular", "base_size": 52, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "secundaria": {"font": "HandofSeanPro-Regular", "base_size": 28, "tracking": 0, "color": [0, 0, 0]},
        }
    },
    "guerra_dos_corpos": {
        "name": "Guerra dos Corpos",
        "styles": {
            "normal": {"font": "CCOriginStory-Regular", "base_size": 36, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "pensamento": {"font": "CCOriginStory-Italic", "base_size": 34, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "grito": {"font": "CCJimLee-BoldItalic", "base_size": 42, "tracking": 0, "color": [0, 0, 0], "leading_ratio": 1.10},
            "quadrado": {"font": "SSRosehip-Regular", "base_size": 36, "tracking": 0, "color": [0, 0, 0]},
            "fala_fora": {"font": "CCPrinceOfDarkness-Regular", "base_size": 52, "tracking": 0, "color": [0, 0, 0]},
            "secundaria": {"font": "DJBJournalingFont", "base_size": 28, "tracking": 0, "color": [0, 0, 0]},
            "fofa": {"font": "CDXAmraam-Regular", "base_size": 32, "tracking": 0, "color": [0, 0, 0]},
            "tremido": {"font": "AdamWarrenpro", "base_size": 36, "tracking": 0, "color": [0, 0, 0]},
            "bicho_vermelho": {"font": "YellowjacketRotate", "base_size": 40, "tracking": 0, "color": [192, 28, 28]},
            "monstro": {"font": "000UrbanBarbarianGiantTB", "base_size": 44, "tracking": 0, "color": [0, 0, 0]},
            "impactante": {"font": "KomikaSlim", "base_size": 40, "tracking": 0, "color": [0, 0, 0]},
        }
    }
}

def clean_text_content(raw_text):
    """Limpa caracteres invisíveis, hifens suaves (\xad) e BOM."""
    cleaned = raw_text.replace('\xad', '').replace('\ufeff', '').replace('\u200b', '').replace('\r', '')
    return cleaned

def load_dialogue_file(file_path):
    """Carrega o arquivo de texto testando múltiplos encodings e limpando caracteres problemáticos."""
    for enc in ['utf-8', 'utf-8-sig', 'cp1252', 'latin1']:
        try:
            with open(file_path, 'r', encoding=enc) as f:
                content = clean_text_content(f.read())
                lines = [l.strip() for l in content.splitlines() if l.strip()]
                if lines:
                    return lines
        except Exception:
            continue
    raise ValueError(f"Não foi possível ler o arquivo {file_path} com encodings suportados.")

def to_js_unicode(s):
    """Converte qualquer string para sequências seguras de escape Unicode JavaScript."""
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

def fast_wrap_balloon(text, max_chars_middle=22):
    """Quebra de texto harmônica em forma de diamante/oval usando programação dinâmica."""
    words = text.strip().split()
    if not words:
        return ""
    if len(words) <= 3 and len(text) < max_chars_middle:
        return text

    total_chars = sum(len(w) for w in words) + len(words) - 1
    target_lines = max(2, round(total_chars / (max_chars_middle * 0.75)))
    
    coeffs = []
    for i in range(target_lines):
        y = -0.85 + (1.7 * (i + 0.5) / target_lines)
        coeffs.append(max(0.45, (1.0 - y * y) ** 0.5))
    
    max_c = max(coeffs)
    budgets = [round(max_chars_middle * (c / max_c)) for c in coeffs]
    
    memo = {}
    def solve(w_idx, l_idx):
        if w_idx == len(words) and l_idx == target_lines:
            return 0, []
        if w_idx == len(words) or l_idx == target_lines:
            return float('inf'), []
        
        state = (w_idx, l_idx)
        if state in memo:
            return memo[state]
            
        target_budget = budgets[l_idx]
        best_cost = float('inf')
        best_lines = []
        
        curr_words = []
        curr_len = 0
        for next_w in range(w_idx, min(len(words), w_idx + 8)):
            w = words[next_w]
            new_len = curr_len + len(w) + (1 if curr_words else 0)
            curr_words.append(w)
            curr_len = new_len
            
            diff = abs(curr_len - target_budget)
            penalty = diff * diff
            if curr_len > target_budget * 1.25:
                penalty += (curr_len - target_budget) * 20
            if len(curr_words) == 1 and len(words) > 4:
                penalty += 80
            last_w = curr_words[-1].lower()
            if last_w in ['o', 'a', 'os', 'as', 'um', 'uma', 'de', 'do', 'da', 'dos', 'das', 'em', 'no', 'na', 'com', 'por', 'pra', 'e', 'que', 'se']:
                penalty += 35
                
            rem_cost, rem_lines = solve(next_w + 1, l_idx + 1)
            total = penalty + rem_cost
            if total < best_cost:
                best_cost = total
                best_lines = [" ".join(curr_words)] + rem_lines
                
        memo[state] = (best_cost, best_lines)
        return memo[state]

    _, lines = solve(0, 0)
    if not lines:
        lines = []
        cur = []
        cur_l = 0
        for w in words:
            if cur_l + len(w) + 1 > max_chars_middle and cur:
                lines.append(" ".join(cur))
                cur = [w]
                cur_l = len(w)
            else:
                cur.append(w)
                cur_l += len(w) + 1
        if cur:
            lines.append(" ".join(cur))
            
    return "\r".join(lines)

def get_harmonic_text_and_size(text, bw, bh, base_size=35):
    """Calcula tamanho de fonte harmônico e quebra baseados no tamanho do balão."""
    words = text.strip().split()
    n_words = len(words)
    
    if n_words <= 2:
        return text, min(base_size + 12, max(base_size, int(bh * 0.12)))
    
    if n_words <= 4:
        if bh >= 200 and bw >= 280 and n_words >= 3:
            mid = n_words // 2
            wrapped = " ".join(words[:mid]) + "\r" + " ".join(words[mid:])
            return wrapped, min(base_size + 8, max(base_size, int(bh * 0.11)))
        else:
            return text, min(base_size + 8, max(base_size, int(bh * 0.12)))
    
    if n_words <= 9:
        max_c = max(18, min(24, int(bw / 22)))
        wrapped = fast_wrap_balloon(text, max_chars_middle=max_c)
        lines = wrapped.split('\r')
        fsize = base_size + 1 if len(lines) <= 2 else base_size
        return wrapped, fsize
    
    max_c = max(20, min(28, int(bw / 20)))
    wrapped = fast_wrap_balloon(text, max_chars_middle=max_c)
    lines = wrapped.split('\r')
    fsize = base_size - 2 if len(lines) >= 4 else base_size
    return wrapped, fsize

def classify_speech_style(manga_key, raw_text, page_num=0, item_idx=0):
    """Classifica automaticamente o estilo e tipografia da fala.
    Regra de Caixa: Apenas narração (quadrado) e sistema ficam em CAIXA ALTA.
    Todas as demais falas (normal, pensamento, grito, etc.) permanecem idênticas ao arquivo .txt original.
    """
    manga_info = TYPOGRAPHY.get(manga_key, TYPOGRAPHY["eunuco"])
    styles = manga_info["styles"]
    
    t_upper = raw_text.upper()
    is_scream_high = ('UAAAA' in t_upper) or ('UUUGH' in t_upper) or (raw_text.isupper() and '!' in raw_text and len(raw_text.split()) <= 4)
    is_scream = ('!' in raw_text and len(raw_text) <= 45 and ('?' in raw_text or raw_text.startswith('N-N') or raw_text.startswith('D-D') or raw_text.startswith('W-W') or raw_text.isupper())) or raw_text in ['!!', '!!!', '?!', '?!!', 'O quê?!', 'O qu?!']
    is_thought = ('…' in raw_text or '...' in raw_text) and any(w in raw_text.lower() for w in ['sabia', 'sentimentos', 'castigada', 'profundos', 'mentira', 'poderei', 'pensam', 'deveria', 'hesita', 'desejo', 'posso', 'certo', 'acho', 'me ferrei', 'pensando bem'])
    is_outside = raw_text.startswith('*')
    is_system = raw_text.startswith('[') and any(w in raw_text.lower() for w in ['dungeon', 'concluiu', 'rank', 'status', 'sistema', 'nível', 'descoberta'])
    is_box = raw_text.startswith('[') and raw_text.endswith(']')
    
    # Tags explícitas que o tradutor/editor pode usar no arquivo de texto:
    low = raw_text.lower().strip()
    if low.startswith('[fofa]') and "fofa" in styles:
        return styles["fofa"], raw_text.replace('[fofa]', '').replace('[FOFA]', '').strip()
    if low.startswith('[tremido]') and "tremido" in styles:
        return styles["tremido"], raw_text.replace('[tremido]', '').replace('[TREMIDO]', '').strip()
    if (low.startswith('[vermelho]') or low.startswith('[bicho]')) and "bicho_vermelho" in styles:
        clean = re.sub(r'\[(vermelho|bicho)\]', '', raw_text, flags=re.I).strip()
        return styles["bicho_vermelho"], clean
    if low.startswith('[monstro]') and "monstro" in styles:
        return styles["monstro"], raw_text.replace('[monstro]', '').replace('[MONSTRO]', '').strip()
    if (low.startswith('[impacto]') or low.startswith('[impactante]')) and "impactante" in styles:
        clean = re.sub(r'\[(impacto|impactante)\]', '', raw_text, flags=re.I).strip()
        return styles["impactante"], clean
    if low.startswith('[fora]') and "fala_fora" in styles:
        return styles["fala_fora"], raw_text.replace('[fora]', '').replace('[FORA]', '').strip()
    
    # 1. Casos especiais de demônio
    if manga_key == "eunuco" and page_num == 9 and item_idx in [5, 6]:
        return styles["fala_demonio"], raw_text
    
    # 2. Sistema (Exceção: CAIXA ALTA)
    if is_system and "sistema" in styles:
        return styles["sistema"], raw_text.upper()
    
    # 3. Quadrado / Narração (Exceção: CAIXA ALTA)
    if is_box and "quadrado" in styles:
        clean_box = raw_text[1:-1]
        return styles["quadrado"], clean_box.upper()
    
    # 4. Gritos (Preserva case original do .txt)
    if is_scream_high and "grito_alto" in styles:
        return styles["grito_alto"], raw_text
    elif is_scream and "grito" in styles:
        return styles["grito"], raw_text
        
    # 5. Fala Secundária / Fora (Preserva case original do .txt)
    if is_outside and "secundaria" in styles:
        return styles["secundaria"], raw_text.lstrip('*')
        
    # 6. Pensamento (Preserva case original do .txt)
    if is_thought and "pensamento" in styles:
        return styles["pensamento"], raw_text
    
    # 7. Normal padrão (Preserva case original do .txt)
    return styles["normal"], raw_text

def detect_balloons_in_page(jpg_path, psd_path, page_num=1, total_pages=13):
    """Detecta áreas limpas comparando JPG original com camada Editado do PSD, compensando offsets de corte."""
    img_orig = np.array(Image.open(jpg_path).convert('RGB'))
    psd = PSDImage.open(psd_path)
    ed = [l for l in psd if 'editado' in l.name.lower()][0]
    img_ed = np.array(ed.composite().convert('RGB'))
    
    # Auto-detecção de compensação no topo da página 01
    offset_top = max(0, img_orig.shape[0] - img_ed.shape[0]) if page_num == 1 else 0
    if offset_top > 0:
        img_orig = img_orig[offset_top:, :800]
    elif page_num == total_pages and img_orig.shape[0] > img_ed.shape[0]:
        img_orig = img_orig[:img_ed.shape[0], :800]
    else:
        min_h = min(img_ed.shape[0], img_orig.shape[0])
        img_ed = img_ed[:min_h, :800]
        img_orig = img_orig[:min_h, :800]
        
    diff = np.any(np.abs(img_ed.astype(int) - img_orig.astype(int)) > 25, axis=-1)
    
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 30))
    closed = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_CLOSE, kernel)
    dilated = cv2.dilate(closed, np.ones((25, 25), np.uint8))
    
    cnts, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    balloons = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        area = cv2.contourArea(c)
        
        # Filtro geométrico automático para marcas d'água de scans (ex: thunderscans ~180x45 no canto direito ou no rodapé)
        is_watermark = (140 <= w <= 220 and 30 <= h <= 60 and x >= 620)
        
        if w >= 35 and h >= 20 and area >= 800 and not is_watermark:
            balloons.append({'cx': x + w//2, 'cy': y + h//2, 'w': w, 'h': h, 'x': x, 'y': y, 'area': area})
            
    balloons.sort(key=lambda b: (round(b['cy'] / 160), b['cx']))
    return balloons

def generate_turbo_jsx(plan, output_jsx_path):
    """Gera o script ExtendScript otimizado com suspendHistory e supressão de diálogos."""
    jsx = """#target photoshop

// Configurações Globais Turbo
app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits = TypeUnits.PIXELS;
var originalDialogMode = app.displayDialogs;
app.displayDialogs = DialogModes.NO;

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

function addParagraphTextToDoc(doc, textContent, fontName, fontSizePx, trackingVal, colorRgb, cx, cy, bw, bh, leadingRatio) {
    var textLayer = doc.artLayers.add();
    textLayer.kind = LayerKind.TEXT;
    var ti = textLayer.textItem;
    
    ti.kind = TextType.PARAGRAPHTEXT;
    
    var lines = textContent.split("\\r");
    var lineCount = lines.length;
    var ratio = (leadingRatio && leadingRatio > 0) ? leadingRatio : 1.18;
    var lineHeight = fontSizePx * ratio;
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
    
    if (ratio === 1.10) {
        ti.autoLeading = false;
        ti.leading = new UnitValue(Math.round(fontSizePx * 1.10 * 10) / 10, "px");
        setAutoLeadingPercentage(doc, textLayer, 1.10);
    }
    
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

var currentDoc = null;
var currentItems = null;

function renderPageLayers() {
    for (var k = 0; k < currentItems.length; k++) {
        var it = currentItems[k];
        addParagraphTextToDoc(currentDoc, it.text, it.font, it.size, it.tracking, it.color, it.cx, it.cy, it.bw, it.bh, it.leadingRatio);
    }
}

function processPage(filePath, items) {
    var fileRef = new File(filePath);
    if (!fileRef.exists) {
        return;
    }
    
    var doc = app.open(fileRef);
    setupLayers(doc);
    
    currentDoc = doc;
    currentItems = items;
    
    // Suspensão de histórico: elimina redraw individual e acelera 5x
    doc.suspendHistory("Letreirar Pagina Turbo", "renderPageLayers()");
    
    doc.save();
    doc.close(SaveOptions.DONOTSAVECHANGES);
}

function main() {
    var startTime = new Date().getTime();
"""

    for p in plan:
        psd_escaped = p['path'].replace('\\', '/')
        clean_tag = re.sub(r'[^a-zA-Z0-9]', '_', p['file'])
        jsx += f"\n    // --- {p['file']} ---\n"
        jsx += f"    var items_{clean_tag} = [\n"
        for it in p['items']:
            u_text = to_js_unicode(it['wrapped'])
            u_font = to_js_unicode(it['font'])
            tracking = it['tracking']
            lead_r = it.get('leading_ratio', 1.18)
            jsx += f'        {{ text: "{u_text}", font: "{u_font}", size: {it["fsize"]}, tracking: {tracking}, color: [{rgb[0]}, {rgb[1]}, {rgb[2]}], cx: {it["cx"]}, cy: {it["cy"]}, bw: {it["bw"]}, bh: {it["bh"]}, leadingRatio: {lead_r} }},\n'
        jsx += "    ];\n"
        jsx += f'    processPage("{psd_escaped}", items_{clean_tag});\n'

    jsx += """
    app.displayDialogs = originalDialogMode;
    var totalSec = Math.round((new Date().getTime() - startTime) / 1000);
    alert("Capítulo letreirado com sucesso em modo Turbo!\\nTempo total: " + totalSec + " segundos.");
}

main();
"""

    with open(output_jsx_path, 'w', encoding='utf-8') as f:
        f.write(jsx)
        
    return output_jsx_path

def execute_in_photoshop(jsx_path):
    """Executa o JSX diretamente no Photoshop via COM se estiver aberto."""
    try:
        import win32com.client
        ps = win32com.client.GetActiveObject("Photoshop.Application")
        print(f"Photoshop ativo detectado (v{ps.Version}). Executando script diretamente...")
        ps.DoJavaScriptFile(jsx_path)
        print("Execução no Photoshop concluída com sucesso!")
        return True
    except Exception as e:
        print(f"Photoshop não está em execução ou COM indisponível ({e}).")
        print(f"O script foi gerado e salvo em: {jsx_path}")
        return False
