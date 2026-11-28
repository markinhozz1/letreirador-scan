# Letreirador Scan - Automação de Letreiramento e Tipografia para Webtoons & Mangás

Sistema automatizado de detecção de balões, formatação tipográfica e letreiramento em lote para Manhwas, Webtoons e Mangás via **Adobe Photoshop ExtendScript (JSX)**.

---

## 🚀 Funcionalidades Principais

- **Mapeamento e Detecção Automatizada:** Localização de balões de fala, pensamentos e narrações com extração e alinhamento via OCR (EasyOCR / diff de camadas).
- **Quebra de Linha Harmônica em Diamante / Oval:** Algoritmo dinâmico (`wrap_balloon_text`) que distribui as palavras de acordo com a geometria natural dos balões de quadrinhos, evitando linhas órfãs e preposições penduradas.
- **Tipografia e Presets Oficiais:** Suporte a regras específicas por obra (*Demônio Celestial*, *Guerra dos Corpos*, *Recluso Supremo*, *O Eunuco*, etc.).
- **Regras Avançadas de Entrelinha e Justificação:**
  - Justificação centralizada (`Justification.CENTER`) horizontal e vertical com cálculo dinâmico de `top` e altura do texto.
  - Entrelinha (leading) configurada a 110% (`leading = fontSize * 1.10`) para balões de fala normal, pensamento e grito.
- **Diferenciação de Caixa (Case):**
  - Falas normais e gritos preservam as maiúsculas/minúsculas do script `.txt`.
  - Pensamentos e narrações/quadrados aplicam automaticamente **TT (ALLCAPS / Caixa Alta)** tanto no conteúdo quanto no motor de texto do Photoshop (`TextCase.ALLCAPS`).
- **Geração de Scripts ExtendScript (.jsx):** Processamento em lote diretamente no Photoshop com histórico unificado (`suspendHistory`), preservando a qualidade das camadas de texto.

---

## 📁 Estrutura do Repositório

```text
Letreirador_Scan/
├── core/
│   ├── manga_typography.py       # Configurações tipográficas e regras de fontes
│   ├── build_guerra_common.py    # Algoritmo harmônico em diamante e codificador UTF-16
│   ├── manga_typesetter_pro.py   # Motor avançado de processamento
│   ├── extract_guerra_tpl.py     # Parser de arquivos de estilo (.tpl)
│   └── guerra_presets.txt        # Presets extraídos das ferramentas oficiais
├── scripts_jsx/
│   ├── letreirar_demonio_102.jsx # Letreiramento completo do Cap 102 (137 falas)
│   ├── letreirar_guerra_66.jsx   # Letreiramento completo do Cap 66
│   ├── letreirar_guerra_67.jsx   # Letreiramento completo do Cap 67
│   ├── letreirar_recluso_101.jsx # Letreiramento completo do Cap 101
│   ├── letreirar_eunuco_106.jsx  # Letreiramento completo do Cap 106
│   ├── letreirar_eunuco_107.jsx  # Letreiramento completo do Cap 107
│   └── letreirar_eunuco_108.jsx  # Letreiramento completo do Cap 108
├── obras/
│   ├── demonio_celestial/        # Mapeamentos, scripts e detector do Cap 102
│   ├── guerra_dos_corpos/        # Geradores e coordenadas dos Caps 66 e 67
│   ├── recluso_supremo/          # Gerador e coordenadas do Cap 101
│   └── o_eunuco/                 # Geradores e calibração dos Caps 106, 107 e 108
├── templates_photoshop/          # Templates oficiais (.tpl) e ações (.atn) do Photoshop
└── scratch_workspace/            # Ferramentas auxiliares, testes de layout e relatórios de OCR
```

---

## 🛠️ Como Usar no Adobe Photoshop

1. Abra o **Adobe Photoshop**.
2. Acesse o menu: **Arquivo > Scripts > Procurar...** (*File > Scripts > Browse...*).
3. Selecione o script `.jsx` correspondente ao capítulo desejado na pasta `scripts_jsx/` (por exemplo, `letreirar_demonio_102.jsx`).
4. O script abrirá cada página PSD do capítulo em lote, criará as camadas de texto com a tipografia, alinhamento e entrelinha corretos, salvará e fechará automaticamente.

---

## 📋 Regras de Tipografia por Obra

### Demônio Celestial
- **Fala Normal:** `CCOriginStory-Regular` (Leading 110%, caso original do `.txt`)
- **Pensamento:** `CCOriginStory-Italic` (Leading 110%, **TT / ALLCAPS** ativo)
- **Grito:** `CCAdamKubert-Bold` (Leading 110%)
- **Quadrado / Narração:** `CCTallTales-Regular` (**TT / ALLCAPS** ativo)
- **Fala Pequena / Sussurro:** `HandofSeanPro-Regular`

### Guerra dos Corpos
- **Fala Normal:** `CCOriginStory-Regular` (Leading 110%)
- **Pensamento:** `CCOriginStory-Italic` (Leading 110%, **TT / ALLCAPS** ativo)
- **Grito:** `CCJimLee-BoldItalic` (Leading 110%)
- **Quadrado / Narração:** `CCTallTales-Regular` (**TT / ALLCAPS** ativo)

---

## 📄 Licença

Uso interno e desenvolvimento de ferramentas para scanlation.
