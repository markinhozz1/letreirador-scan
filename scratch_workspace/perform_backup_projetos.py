import os
import shutil
import zipfile
import datetime

TARGET_DIR = r"E:\Projetos\Letreirador_Scan"
ZIP_PATH = r"E:\Projetos\Backup_Letreirador_20261117.zip"
SCRATCH_DIR = r"C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch"
TPL_DIR = r"E:\Scan\Tpl"

def ensure_dir(d):
    os.makedirs(d, exist_ok=True)

print("Iniciando organização e backup em E:\\Projetos...")
ensure_dir(TARGET_DIR)

# 1. Core modules
core_dir = os.path.join(TARGET_DIR, "core")
ensure_dir(core_dir)
core_files = [
    "manga_typography.py",
    "build_guerra_common.py",
    "manga_typesetter_pro.py",
    "guerra_presets.txt",
    "extract_guerra_tpl.py"
]
for fname in core_files:
    src = os.path.join(SCRATCH_DIR, fname)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(core_dir, fname))
        print(f"Copiado para core: {fname}")

# 2. JSX Scripts (Photoshop ExtendScript)
jsx_dir = os.path.join(TARGET_DIR, "scripts_jsx")
ensure_dir(jsx_dir)
jsx_sources = [
    (r"E:\Scan\Verdinha\Demonio celestial\102\letreirar_102.jsx", "letreirar_demonio_102.jsx"),
    (r"E:\Scan\Verdinha\guerra dos corpos\66\letreirar_66.jsx", "letreirar_guerra_66.jsx"),
    (r"E:\Scan\Verdinha\guerra dos corpos\67\letreirar_67.jsx", "letreirar_guerra_67.jsx"),
    (r"E:\Scan\Verdinha\Recluso supremo\101\letreirar_101.jsx", "letreirar_recluso_101.jsx"),
    (r"E:\Scan\Verdinha\Eunuco\106\letreirar_106.jsx", "letreirar_eunuco_106.jsx"),
    (r"E:\Scan\Verdinha\Eunuco\107\psd_limpos\letreirar_107.jsx", "letreirar_eunuco_107.jsx"),
    (r"E:\Scan\Verdinha\Eunuco\108\psd_limpos\letreirar_108.jsx", "letreirar_eunuco_108.jsx"),
]
for src, dst_name in jsx_sources:
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(jsx_dir, dst_name))
        print(f"Copiado para scripts_jsx: {dst_name}")

# 3. Obras e Geradores
obras_dir = os.path.join(TARGET_DIR, "obras")

# 3.1 Demonio Celestial
demonio_target = os.path.join(obras_dir, "demonio_celestial", "cap_102")
ensure_dir(demonio_target)
demonio_src = os.path.join(SCRATCH_DIR, "demonio_102")
if os.path.exists(demonio_src):
    for f in os.listdir(demonio_src):
        p = os.path.join(demonio_src, f)
        if os.path.isfile(p):
            shutil.copy2(p, os.path.join(demonio_target, f))
    txt_demonio = r"E:\Scan\Verdinha\Demonio celestial\102\psd_limpos\Cap 102 - Lockard.txt"
    if os.path.exists(txt_demonio):
        shutil.copy2(txt_demonio, os.path.join(demonio_target, "Cap 102 - Lockard.txt"))
    print("Copiado Demonio Celestial Cap 102")

# 3.2 Guerra dos Corpos
guerra_target_66 = os.path.join(obras_dir, "guerra_dos_corpos", "cap_66")
ensure_dir(guerra_target_66)
guerra_66_src = os.path.join(SCRATCH_DIR, "guerra_66")
if os.path.exists(guerra_66_src):
    for f in os.listdir(guerra_66_src):
        p = os.path.join(guerra_66_src, f)
        if os.path.isfile(p):
            shutil.copy2(p, os.path.join(guerra_target_66, f))
shutil.copy2(os.path.join(SCRATCH_DIR, "generate_guerra_66.py"), os.path.join(guerra_target_66, "generate_guerra_66.py"))
txt_66 = r"E:\Scan\Verdinha\guerra dos corpos\66\psd_limpos\Cap 66 - Lockard.txt"
if os.path.exists(txt_66):
    shutil.copy2(txt_66, os.path.join(guerra_target_66, "Cap 66 - Lockard.txt"))

guerra_target_67 = os.path.join(obras_dir, "guerra_dos_corpos", "cap_67")
ensure_dir(guerra_target_67)
guerra_67_src = os.path.join(SCRATCH_DIR, "guerra_67")
if os.path.exists(guerra_67_src):
    for f in os.listdir(guerra_67_src):
        p = os.path.join(guerra_67_src, f)
        if os.path.isfile(p):
            shutil.copy2(p, os.path.join(guerra_target_67, f))
shutil.copy2(os.path.join(SCRATCH_DIR, "generate_guerra_67.py"), os.path.join(guerra_target_67, "generate_guerra_67.py"))
txt_67 = r"E:\Scan\Verdinha\guerra dos corpos\67\psd_limpos\Cap 67 - Lockard.txt"
if os.path.exists(txt_67):
    shutil.copy2(txt_67, os.path.join(guerra_target_67, "Cap 67 - Lockard.txt"))
print("Copiado Guerra dos Corpos Cap 66 e 67")

# 3.3 Recluso Supremo
recluso_target = os.path.join(obras_dir, "recluso_supremo", "cap_101")
ensure_dir(recluso_target)
recluso_files = ["generate_recluso_101_jsx.py"]
for f in recluso_files:
    p = os.path.join(SCRATCH_DIR, f)
    if os.path.exists(p):
        shutil.copy2(p, os.path.join(recluso_target, f))
txt_recluso = r"E:\Scan\Verdinha\Recluso supremo\101\Cap 101 - Lockard.txt"
if os.path.exists(txt_recluso):
    shutil.copy2(txt_recluso, os.path.join(recluso_target, "Cap 101 - Lockard.txt"))
print("Copiado Recluso Supremo Cap 101")

# 3.4 O Eunuco
eunuco_target = os.path.join(obras_dir, "o_eunuco")
ensure_dir(eunuco_target)
eunuco_files = [
    "build_106_master.py",
    "build_107_perfect.py",
    "build_108_master.py",
    "plan_106.py",
    "plan_106.json"
]
for f in eunuco_files:
    p = os.path.join(SCRATCH_DIR, f)
    if os.path.exists(p):
        shutil.copy2(p, os.path.join(eunuco_target, f))
print("Copiado O Eunuco (Cap 106, 107, 108)")

# 4. Templates do Photoshop (.tpl e .atn)
tpl_target = os.path.join(TARGET_DIR, "templates_photoshop")
ensure_dir(tpl_target)
if os.path.exists(TPL_DIR):
    for f in os.listdir(TPL_DIR):
        p = os.path.join(TPL_DIR, f)
        if os.path.isfile(p):
            shutil.copy2(p, os.path.join(tpl_target, f))
    print(f"Copiados todos os templates de {TPL_DIR}")

# 5. Scratch Completo (Workspace mirror, sem __pycache__)
scratch_target = os.path.join(TARGET_DIR, "scratch_workspace")
if os.path.exists(scratch_target):
    shutil.rmtree(scratch_target)
shutil.copytree(SCRATCH_DIR, scratch_target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
print("Copiado Scratch Workspace completo")

# 6. README.md explicativo
readme_content = f"""# BACKUP DO PROJETO DE LETREIRAMENTO AUTOMATIZADO (SCAN)
Data do Backup: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
Local: E:\\Projetos\\Letreirador_Scan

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
   - Cópia integral de todos os arquivos de estilo `.tpl` e actions `.atn` oficiais de `E:\\Scan\\Tpl`.

5. `scratch_workspace/`:
   - Cópia fiel de todas as ferramentas, scripts auxiliares, testes e relatórios gerados durante o desenvolvimento.

---

## Configurações e Regras Ativas

- **Justificação / Entrelinha:** 110% (`leading = fontSize * 1.10`, `autoLeading = false`) nas falas normal, pensamento e grito.
- **Caixa de Texto:**
  - Falas normais e gritos preservam o caso original do `.txt`.
  - Falas de Pensamento (`CCOriginStory-Italic`) e Narração/Quadrado (`CCTallTales-Regular`) são configuradas com **TT (ALLCAPS)** ativo.
- **Alinhamento:** Centralizado horizontal e verticalmente no balão com quebra harmônica em formato diamante.
"""

with open(os.path.join(TARGET_DIR, "README.md"), "w", encoding="utf-8") as f:
    f.write(readme_content)

with open(os.path.join(TARGET_DIR, "README_BACKUP.txt"), "w", encoding="utf-8") as f:
    f.write(readme_content)

print("README criado com sucesso!")

# 7. Criar ZIP compactado para segurança extra
print(f"Criando arquivo compactado {ZIP_PATH}...")
with zipfile.ZipFile(ZIP_PATH, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(TARGET_DIR):
        for f in files:
            full_path = os.path.join(root, f)
            rel_path = os.path.relpath(full_path, os.path.dirname(TARGET_DIR))
            zipf.write(full_path, rel_path)

zip_size_mb = os.path.getsize(ZIP_PATH) / (1024 * 1024)
print(f"Arquivo compactado criado com sucesso: {ZIP_PATH} ({zip_size_mb:.2f} MB)")
print("Backup concluído com sucesso!")
