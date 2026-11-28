"""
Módulo de Configuração de Tipografia para Letreiramento
Suporta múltiplos mangás/manhwas com base nos TPLs do Photoshop do usuário:
- O Eunuco (Eunuco.tpl)
- Demônio Celestial (Demonio celestial.tpl)
"""

FONT_CONFIGS = {
    "eunuco": {
        "name": "O Eunuco",
        "tpl_path": r"E:\Scan\Tpl\Eunuco.tpl",
        "styles": {
            "normal": {
                "label": "1- Normal",
                "font": "Bang-Zoom!-Regular",
                "base_size": 35,
                "tracking": 0,
                "leading_ratio": 1.18
            },
            "pensamento": {
                "label": "2- Pensamento",
                "font": "Bang-Zoom!-Italic",
                "base_size": 33,
                "tracking": 0,
                "leading_ratio": 1.18
            },
            "grito": {
                "label": "3- Grito",
                "font": "CCJimLee-BoldItalic",
                "base_size": 42,
                "tracking": 0,
                "leading_ratio": 1.15
            },
            "grito_alto": {
                "label": "4- Grito Alto",
                "font": "CCShoutOut-Bold",
                "base_size": 48,
                "tracking": 0,
                "leading_ratio": 1.15
            },
            "fala_fora": {
                "label": "4.6 Fala Fora",
                "font": "Dominican",
                "base_size": 42,
                "tracking": -30,
                "leading_ratio": 1.15
            },
            "quadrado": {
                "label": "5 - Quadrado",
                "font": "CCTallTales-Regular",
                "base_size": 36,
                "tracking": 0,
                "leading_ratio": 1.18
            },
            "secundaria": {
                "label": "6 - Secundaria/Fora",
                "font": "HandofSeanPro-Regular",
                "base_size": 28,
                "tracking": 0,
                "leading_ratio": 1.18
            }
        }
    },
    "demonio_celestial": {
        "name": "Demônio Celestial",
        "tpl_path": r"E:\Scan\Tpl\Demonio celestial.tpl",
        "styles": {
            "normal": {
                "label": "1. Fala Normal",
                "font": "CCOriginStory-Regular",
                "base_size": 36,
                "tracking": 0,
                "leading_ratio": 1.18
            },
            "pensamento": {
                "label": "2. Pensamento",
                "font": "CCOriginStory-Italic",
                "base_size": 34,
                "tracking": 0,
                "leading_ratio": 1.18
            },
            "grito": {
                "label": "3. Grito",
                "font": "CCAdamKubert-Bold",
                "base_size": 42,
                "tracking": 0,
                "leading_ratio": 1.15
            },
            "grito_especial": {
                "label": "3.1 Grito Especial",
                "font": "harmless",
                "base_size": 34,
                "tracking": 0,
                "leading_ratio": 1.15
            },
            "sistema": {
                "label": "4 Sistema",
                "font": "GloucesterMT-ExtraCondensed",
                "base_size": 52,
                "tracking": 0,
                "leading_ratio": 1.15
            },
            "quadrado": {
                "label": "4. Quadrado",
                "font": "CCTallTales-Regular",
                "base_size": 34,
                "tracking": 0,
                "leading_ratio": 1.18
            },
            "fala_fora": {
                "label": "5. Fala Fora",
                "font": "CCPrinceOfDarkness-Regular",
                "base_size": 54,
                "tracking": 0,
                "leading_ratio": 1.15
            },
            "pequena": {
                "label": "6. Fala Pequena",
                "font": "HandofSeanPro-Regular",
                "base_size": 28,
                "tracking": 0,
                "leading_ratio": 1.18
            }
        }
    }
}

def detect_style(text, series="eunuco"):
    """
    Detecta o estilo de fonte baseado no conteúdo do texto ou tags explícitas.
    Suporta tags opcionais no início da fala, ex: [sistema], [grito], [quadrado], [pensamento], etc.
    """
    t_lower = text.lower().strip()
    
    # 1. Checagem de Tags Explícitas
    if t_lower.startswith("[sistema]") or t_lower.startswith("<sistema>"):
        clean_text = text.split("]", 1)[-1].strip()
        return ("sistema" if "sistema" in FONT_CONFIGS[series]["styles"] else "quadrado"), clean_text
        
    if t_lower.startswith("[grito alto]") or t_lower.startswith("[grito_alto]"):
        clean_text = text.split("]", 1)[-1].strip()
        return ("grito_alto" if "grito_alto" in FONT_CONFIGS[series]["styles"] else "grito"), clean_text
        
    if t_lower.startswith("[grito especial]") or t_lower.startswith("[grito_especial]"):
        clean_text = text.split("]", 1)[-1].strip()
        return ("grito_especial" if "grito_especial" in FONT_CONFIGS[series]["styles"] else "grito"), clean_text
        
    if t_lower.startswith("[grito]"):
        clean_text = text.split("]", 1)[-1].strip()
        return "grito", clean_text
        
    if t_lower.startswith("[pensamento]"):
        clean_text = text.split("]", 1)[-1].strip()
        return "pensamento", clean_text
        
    if t_lower.startswith("[quadrado]") or t_lower.startswith("[narração]"):
        clean_text = text.split("]", 1)[-1].strip()
        return "quadrado", clean_text
        
    if t_lower.startswith("[fala fora]") or t_lower.startswith("[fora]"):
        clean_text = text.split("]", 1)[-1].strip()
        return "fala_fora", clean_text
        
    if t_lower.startswith("[pequena]") or t_lower.startswith("[secundaria]"):
        clean_text = text.split("]", 1)[-1].strip()
        return ("pequena" if "pequena" in FONT_CONFIGS[series]["styles"] else "secundaria"), clean_text

    # 2. Detecção Automática Heurística
    # Mensagens de Sistema: [ ... ]
    if text.startswith("[") and text.endswith("]"):
        if "sistema" in FONT_CONFIGS[series]["styles"]:
            return "sistema", text
        return "quadrado", text
        
    # Notas / Textos com asterisco: *Nota: ... ou *Seita ...
    if text.startswith("*"):
        if "fala_fora" in FONT_CONFIGS[series]["styles"]:
            return "fala_fora", text
        return "quadrado", text
        
    # Gritos de grande impacto (CAIXA ALTA curta com !)
    words = text.split()
    is_caps = text.isupper() and len(words) <= 5 and any(c in text for c in ["!", "?"])
    if "UAAAA" in text.upper() or "KAAAH" in text.upper() or "GRAAH" in text.upper():
        if "grito_alto" in FONT_CONFIGS[series]["styles"]:
            return "grito_alto", text
        return "grito", text
        
    if is_caps:
        return "grito", text
        
    # Pensamento / Monólogo interior
    if text.startswith("(") and text.endswith(")"):
        return "pensamento", text
    if "…" in text or "..." in text:
        thought_keywords = ["achei", "sabia", "meus sentimentos", "será", "parecia", "talvez", "hic", "diário", "imoral", "pensando"]
        if any(w in t_lower for w in thought_keywords):
            return "pensamento", text

    # Padrão: Fala Normal
    return "normal", text

def get_font_and_size(style_key, series="eunuco", bw=400, bh=200):
    cfg = FONT_CONFIGS.get(series, FONT_CONFIGS["eunuco"])
    style = cfg["styles"].get(style_key, cfg["styles"]["normal"])
    
    font_name = style["font"]
    base_size = style["base_size"]
    
    # Ajuste harmônico com base no tamanho do balão
    if bw < 320:
        size = max(26, base_size - 3)
    elif bw > 500:
        size = min(base_size + 4, 52)
    else:
        size = base_size
        
    return font_name, size, style.get("tracking", 0)
