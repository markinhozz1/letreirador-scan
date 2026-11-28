# BACKUP DO PROJETO DE LETREIRAMENTO AUTOMATIZADO (SCAN)
Data do Backup: 17/11/2026 22:31:45
Local: E:\Projetos\Letreirador_Scan

---

## Estrutura de Pastas

1. `core/`:
   - `manga_typography.py`: Regras e perfis de tipografia e fontes por obra.
   - `build_guerra_common.py`: Algoritmo harmônico de quebra de linhas em diamante/oval (`wrap_balloon_text`) e codificador seguro UTF-16 para ExtendScript.
   - `manga_typesetter_pro.py`: Motor avançado de detecção e letreiramento.
   - `guerra_presets.txt`: Presets extraídos dos templates oficiais.

2. `scripts_jsx/`:
   - Scripts ExtendScript prontos para executar diretamente no Photoshop (**Arquivo > Scripts > Procurar...**):
     - `letreirar_demonio_102.jsx` (Capítulo 102 de Demônio Celestial)
     - `letreirar_guerra_66.jsx` (Capítulo 66 de Guerra dos Corpos)
     - `letreirar_guerra_67.jsx` (Capítulo 67 de Guerra dos Corpos)
     - `letreirar_recluso_101.jsx` (Capítulo 101 de Recluso Supremo)
     - `letreirar_eunuco_106.jsx` (Capítulo 106 de O Eunuco)
     - `letreirar_eunuco_107.jsx` (Capítulo 107 de O Eunuco)
     - `letreirar_eunuco_108.jsx` (Capítulo 108 de O Eunuco)

3. `obras/`:
   - Geradores Python e arquivos de mapeamento/detecção por obra:
     - `demonio_celestial/cap_102/`: Mapeamento OCR, detector EasyOCR e gerador master.
     - `guerra_dos_corpos/cap_66/`: Gerador e coordenadas do cap 66.
     - `guerra_dos_corpos/cap_67/`: Gerador e coordenadas do cap 67.
     - `recluso_supremo/cap_101/`: Gerador do cap 101.
     - `o_eunuco/`: Geradores dos caps 106, 107 e 108.

4. `templates_photoshop/`:
   - Cópia integral de todos os arquivos de estilo `.tpl` e actions `.atn` oficiais de `E:\Scan\Tpl`.

5. `scratch_workspace/`:
   - Cópia fiel de todas as ferramentas, scripts auxiliares, testes e relatórios gerados durante o desenvolvimento.

---

## Configurações e Regras Ativas

- **Justificação / Entrelinha:** 110% (`leading = fontSize * 1.10`, `autoLeading = false`) nas falas normal, pensamento e grito.
- **Caixa de Texto:**
  - Falas normais e gritos preservam o caso original do `.txt`.
  - Falas de Pensamento (`CCOriginStory-Italic`) e Narração/Quadrado (`CCTallTales-Regular`) são configuradas com **TT (ALLCAPS)** ativo.
- **Alinhamento:** Centralizado horizontal e verticalmente no balão com quebra harmônica em formato diamante.
