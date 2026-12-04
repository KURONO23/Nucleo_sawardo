from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINAL = ROOT / 'CHATGPT_FINAL_A1_28_VENTISCA'
CHATGPT = ROOT / 'CHATGPT'
ZIP_PATH = ROOT / f'{FINAL.name}.zip'

ERRORS: list[str] = []
CHECKS = 0


def check(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def read(rel: str) -> str:
    p = ROOT / rel
    check(p.exists(), f'Falta archivo obligatorio: {rel}')
    return p.read_text(encoding='utf-8') if p.exists() else ''


def main() -> None:
    # 1. Manifiesto de integridad de entrada (38 archivos originales + mensuales Año 1)
    int_path = ROOT / '09_REPORTES' / 'INTEGRIDAD_ENTRADA_28_VENTISCA.json'
    check(int_path.exists(), 'Falta 09_REPORTES/INTEGRIDAD_ENTRADA_28_VENTISCA.json')
    if int_path.exists():
        raw = json.loads(int_path.read_text(encoding='utf-8'))
        entries = raw.items() if isinstance(raw, dict) else ((item['archivo'], item) for item in raw)
        entries_list = list(entries)
        check(len(entries_list) == 38, f'Se esperaban 38 entradas en INTEGRIDAD_ENTRADA_28_VENTISCA.json, hay {len(entries_list)}')
        for rel, meta in entries_list:
            fp = ROOT / rel
            check(fp.exists(), f'Falta fuente declarada en manifiesto: {rel}')
            if fp.exists():
                check(fp.stat().st_size == meta['bytes'], f'Bytes distintos en {rel}: {fp.stat().st_size} != {meta["bytes"]}')
                check(sha256_file(fp) == meta['sha256'], f'SHA-256 distinto en {rel}')

    for req in [
        '00_FUENTES/AÑO_1/07_ESTIVAL/ESTIVAL_01_A_31_AÑO_1.md',
        '00_FUENTES/AÑO_1/08_DORAVIA/DORAVIA_01_A_31_AÑO_1.md',
        '00_FUENTES/AÑO_1/09_COSECHA/COSECHA_01_A_30_AÑO_1.md',
        '00_FUENTES/AÑO_1/10_AMBAR/AMBAR_01_A_31_AÑO_1.md',
        '00_FUENTES/AÑO_1/11_VENTISCA/VENTISCA_01_A_28_AÑO_1.md',
        '05_CONTINUIDAD/CIERRE_MENSUAL_ESTIVAL_A1.md',
        '05_CONTINUIDAD/CIERRE_MENSUAL_DORAVIA_A1.md',
        '05_CONTINUIDAD/CIERRE_MENSUAL_COSECHA_A1.md',
        '05_CONTINUIDAD/CIERRE_MENSUAL_AMBAR_A1.md',
        '05_CONTINUIDAD/CONCILIACION_28_VENTISCA_A1.md',
    ]:
        read(req)

    # 2. Ausencia de cortes antiguos activos y verificación de lanzadores .ps1
    present_files = [
        '00_LEER_PRIMERO_TAKE.md',
        'README.md',
        '01_CANON/CANON_Y_CORTAFUEGOS.md',
        '04_SISTEMAS/SISTEMA_THE_GAMER.md',
        '04_SISTEMAS/MACROS_CANONICOS_TAKE.md',
        '05_CONTINUIDAD/CURRENT_STATE_TAKE.md',
        '07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md',
    ]
    stale_patterns = [
        'Corte vigente — 9 de Estival',
        'Corte vigente — 26 de Solalto',
        'Corte vigente — 18 de Solalto',
        'Corte rector único:** 9 de Estival',
        'Corte rector único:** 26 de Solalto',
        '5.403 / 6.050',
        '114.219 C',
        'Alquimia Marcial VI (48.4',
        'Alquimia Marcial (`VI 48.4',
    ]
    for rel in present_files:
        txt = read(rel)
        check('28 de Ventisca' in txt, f'Falta referencia al corte 28 de Ventisca en {rel}')
        for pat in stale_patterns:
            check(pat not in txt, f'Corte antiguo o valor obsoleto ({pat}) encontrado en {rel}')

    for ps1 in ['CREAR_CHATGPT_FINAL.ps1', 'VALIDAR_CHATGPT_FINAL.ps1', 'VALIDAR_NUCLEO_TAKE_CHATGPT.ps1', 'VALIDAR_NUCLEO_TAKE.ps1']:
        ptxt = read(ps1)
        check('28 de Ventisca' in ptxt, f'Lanzador {ps1} no refleja el corte 28 de Ventisca')
        check('9 de Estival' not in ptxt, f'Lanzador {ps1} aún menciona 9 de Estival')

    # 3. Estado canónico numérico cerrado al 28 de Ventisca, Año 1 · 17:54
    state = read('05_CONTINUIDAD/CURRENT_STATE_TAKE.md')
    for tok in [
        '28 de Ventisca, Año 1 · 17:54',
        'Nivel 74',
        '15,939 / 26,700',
        '1,029 / 1,029',
        '931 / 931',
        '2,730 / 2,730',
        '196,443 C',
        '41',
        'INVENTORY IV',
        'Estilo del Dragón Celeste I',
        'Alquimia Marcial VI (58.6 %)',
        '94.2 %',
        '48.50 O',
        'Kaito',
        '62',
        'Akari',
        '74',
        'Sōgen',
        '91',
        'MJ-024',
        '52 O',
    ]:
        check(tok in state, f'Falta token "{tok}" en CURRENT_STATE_TAKE.md')

    leer = read('00_LEER_PRIMERO_TAKE.md')
    for tok in ['28 de Ventisca', '74', '15,939', '26,700', '196,443', '41', 'Alquimia Marcial VI (58.6 %)']:
        check(tok in leer, f'Falta token "{tok}" en 00_LEER_PRIMERO_TAKE.md')

    readme = read('README.md')
    for tok in ['28 de Ventisca', '74', 'CHATGPT_FINAL_A1_28_VENTISCA']:
        check(tok in readme, f'Falta token "{tok}" en README.md')

    take_doc = read('03_PERSONAJES/TAKE_GAMER.md')
    for tok in ['97', '89', '101', '105', '87', '1,029', '931', '2,730', 'Alquimia Marcial VI (58.6 %)']:
        check(tok in take_doc, f'Falta valor {tok} en 03_PERSONAJES/TAKE_GAMER.md')

    prof_doc = read('04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md')
    check('Alquimia Marcial (`VI 58.6 %`)' in prof_doc, 'Falta Alquimia Marcial VI 58.6 % en PROFESIONES')

    ana_doc = read('03_PERSONAJES/ANA.md')
    check('100/100' in ana_doc or '100 / 100' in ana_doc, 'Ana debe reflejar 100/100 alcanzado el 26 de Estival')
    check('26 de Estival' in ana_doc, 'Ana debe registrar la causa canónica del 26 de Estival')

    for char_file, num_tokens in [
        ('03_PERSONAJES/KAITO.md', ['32 años', '62', '801', '787', '1,450', '48.50 O']),
        ('03_PERSONAJES/AKARI_RYUSEN.md', ['74', '9,420 / 26,700', '1,240', '460', '1,288']),
        ('03_PERSONAJES/SOGEN_TAKAHASHI.md', ['91', '14,800 / 42,000', '1,890', '940', '3,640', '64', '96']),
        ('03_PERSONAJES/VESPERA_NOCTIS.md', ['54', '642', '1,180', '100', '49', '349', '24.2 %']),
        ('03_PERSONAJES/GARETH.md', ['49', '4,180 / 16,750', '692', '178']),
        ('03_PERSONAJES/MEGAN.md', ['48', '5,920 / 16,700', '584', '262']),
        ('03_PERSONAJES/RHYS.md', ['47', '4,640 / 16,650', '526', '358']),
        ('03_PERSONAJES/ANA.md', ['48', '6,840 / 16,700', '518', '446']),
        ('03_PERSONAJES/EDRIC_MARLOWE.md', ['40', '1,120 / 5,100', '499', '339', '13,558.9']),
    ]:
        ctxt = read(char_file)
        for tok in num_tokens:
            check(tok in ctxt, f'Falta "{tok}" en {char_file}')

    # 4. Cero >=, ≥ o PENDIENTE_DE_CONCILIACIÓN en todo el núcleo operativo vigente
    historical_keep = {
        'CONCILIACION_18_SOLALTO_A1.md',
        'CONCILIACION_22_FLORIS_A1.md',
        'CONCILIACION_25_BRUMA_A1.md',
        'CONCILIACION_28_LLUVIA_A1.md',
        'INFORME_CONSOLIDACION_11_BRUMA_A1.md',
        'AUDITORIA_SESION_ALBOR_A1.md',
    }
    op_paths = [
        ROOT / '00_LEER_PRIMERO_TAKE.md',
        ROOT / 'README.md',
        ROOT / '09_REPORTES' / 'INFORME_CONCILIACION_9_ESTIVAL_A_28_VENTISCA.md',
    ]
    for folder in ['01_CANON', '02_MUNDO', '03_PERSONAJES', '04_SISTEMAS', '07_ROLEPLAY']:
        op_paths.extend(sorted((ROOT / folder).glob('*.md')))
    for p in sorted((ROOT / '05_CONTINUIDAD').glob('*.md')):
        if p.name not in historical_keep:
            op_paths.append(p)

    for md_path in op_paths:
        if md_path.exists():
            txt = md_path.read_text(encoding='utf-8')
            txt_for_sym = txt.replace('No escribas `>=`, `≥`', 'No escribas comparadores prohibidos')
            check('≥' not in txt_for_sym and '>=' not in txt_for_sym, f'Símbolo prohibido (≥ o >=) en {md_path.relative_to(ROOT)}')
            if md_path.name != 'INFORME_CONCILIACION_9_ESTIVAL_A_28_VENTISCA.md':
                check('PENDIENTE_DE_CONCILIACIÓN' not in txt, f'Etiqueta PENDIENTE_DE_CONCILIACIÓN aún presente en {md_path.relative_to(ROOT)}')

    # 5. Barrido acumulativo de habilidades con cifra única y consistencia matemática de KI
    reg_hab = read('04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md')
    for tok in [
        'Observe',
        'X MAX',
        'Botín por Disolución',
        'III 82.9 %',
        'Meditación',
        'VII 26.4 %',
        'Estudiar',
        'VI 25.8 %',
        'Control de Riesgo',
        'III 65.0 %',
        'Manejo de Lanza',
        'V 25.0 %',
        'Danza de las Tres Distancias',
        'II 49.7 %',
        'Paladar Alquímico',
        'VIII 42.4 %',
        'Encantamiento',
        'V 13.2 %',
        'Minería',
        'II 20.0 %',
        'Gestión Empresarial',
        'III 42.0 %',
        'Alquimia Marcial',
        'VI 58.6 %',
        'Estilo del Dragón Celeste',
        'I 18.6 %',
    ]:
        check(tok in reg_hab, f'Falta "{tok}" en REGISTRO_HABILIDADES_ACTUAL_TAKE.md')

    rangos = read('04_SISTEMAS/ANEXO_RANGOS_HABILIDADES_TAKE_V7_3.md')
    for tok in [
        'Anexo portátil de efectos por rango I–X',
        'Maestro',
        'Paladar Alquímico',
        'My Home Designer',
        'EFECTO ESPECÍFICO NO CONSOLIDADO',
        'Doble Matriz',
    ]:
        check(tok in rangos, f'Falta "{tok}" en ANEXO_RANGOS_HABILIDADES_TAKE_V7_3.md')

    check(2 * 89 + 2 * 89 + 97 + 26 + 2251 == 2730, 'Fórmula KI máximo Take != 2730')
    check(196 * 1000 + 4 * 100 + 43 == 196443, 'Conversión capital oriental != 196443 C')

    # 6. Paquete ChatGPT, manifiesto SHA-256, paridad exacta 1:1 sin residuos y ZIP
    check(FINAL.exists(), f'Falta carpeta {FINAL.name}')
    manifest_path = FINAL / 'MANIFIESTO_SHA256.json'
    check(manifest_path.exists(), f'Falta {FINAL.name}/MANIFIESTO_SHA256.json')
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        check(len(manifest) >= 50, f'Pocos archivos en MANIFIESTO_SHA256.json: {len(manifest)}')
        for rel_key, expected_sha in manifest.items():
            f_final = FINAL / rel_key
            f_chat = CHATGPT / rel_key
            check(f_final.exists(), f'Falta en {FINAL.name}: {rel_key}')
            check(f_chat.exists(), f'Falta en CHATGPT: {rel_key}')
            if f_final.exists():
                actual_sha = sha256_file(f_final)
                check(actual_sha == expected_sha, f'SHA-256 inválido en {FINAL.name}/{rel_key}')
                if f_chat.exists():
                    check(f_final.read_bytes() == f_chat.read_bytes(), f'Sin paridad byte a byte entre {FINAL.name} y CHATGPT para {rel_key}')
                if f_final.suffix == '.md' and 'FUENTES' not in f_final.parts:
                    md_txt = f_final.read_text(encoding='utf-8')
                    check('≥' not in md_txt and '>=' not in md_txt, f'Símbolo prohibido en {FINAL.name}/{rel_key}')

        final_rel = {str(p.relative_to(FINAL)) for p in FINAL.rglob('*') if p.is_file()}
        chat_rel = {str(p.relative_to(CHATGPT)) for p in CHATGPT.rglob('*') if p.is_file()}
        extras = sorted(chat_rel - final_rel)
        check(not extras, f'Archivos obsoletos aún presentes en CHATGPT/: {extras}')

    for month_rel in [
        '07_ESTIVAL/ESTIVAL_01_A_31_AÑO_1.md',
        '08_DORAVIA/DORAVIA_01_A_31_AÑO_1.md',
        '09_COSECHA/COSECHA_01_A_30_AÑO_1.md',
        '10_AMBAR/AMBAR_01_A_31_AÑO_1.md',
        '11_VENTISCA/VENTISCA_01_A_28_AÑO_1.md',
    ]:
        check((FINAL / 'FUENTES' / 'AÑO_1' / month_rel).exists(), f'Falta {month_rel} en {FINAL.name}')

    leeme_final = FINAL / 'LEEME.md'
    if leeme_final.exists():
        ltxt = leeme_final.read_text(encoding='utf-8')
        for tok in [
            '28 de Ventisca, Año 1 · 17:54',
            '15,939 / 26,700',
            '1,029/1,029',
            '931/931',
            '2,730/2,730',
            '196,443 C',
            '41 sellos',
            'Estilo del Dragón Celeste I',
            'V7.3',
            'PROMPT_V7_3.md',
            'MJ-024',
            'Minería II 20.0 %',
            'Gestión Empresarial III 42.0 %',
        ]:
            check(tok in ltxt, f'Falta "{tok}" en {FINAL.name}/LEEME.md')

    prompt = read('07_ROLEPLAY/PROMPT_V7_3.md')
    for tok in [
        'PROMPT MAESTRO TRANSFERIBLE V7.3',
        '28 de Ventisca, Año 1 · 17:54',
        'Nivel 74',
        'Las seis Absolutas X',
        'Doble Matriz III (11.5 %)',
        'Misiles Arcanos',
        'Minería II (20.0 %)',
        'Gestión Empresarial III (42.0 %)',
        'Anexo portátil de efectos I–X',
        'EFECTO ESPECÍFICO NO CONSOLIDADO',
        'Maestro I–X',
        'presentar las cinco opciones',
    ]:
        check(tok in prompt, f'Falta "{tok}" en PROMPT_V7_3.md')
    prompt_final = FINAL / 'PROMPT_V7_3.md'
    prompt_chat = CHATGPT / 'PROMPT_V7_3.md'
    check(prompt_final.exists(), f'Falta {FINAL.name}/PROMPT_V7_3.md')
    check(prompt_chat.exists(), 'Falta CHATGPT/PROMPT_V7_3.md')
    if prompt_final.exists():
        check(prompt_final.read_text(encoding='utf-8') == prompt, f'El prompt del paquete no coincide con el prompt del núcleo')
    if prompt_chat.exists():
        check(prompt_chat.read_text(encoding='utf-8') == prompt, f'El prompt de CHATGPT no coincide con el prompt del núcleo')

    check(ZIP_PATH.exists(), f'Falta archivo ZIP: {ZIP_PATH.name}')
    if ZIP_PATH.exists():
        with zipfile.ZipFile(ZIP_PATH, 'r') as zf:
            bad = zf.testzip()
            check(bad is None, f'ZIP corrupto en entrada: {bad}')
            names = set(zf.namelist())
            check(f'{FINAL.name}/LEEME.md' in names, 'Falta LEEME.md dentro del ZIP')
            check(f'{FINAL.name}/MANIFIESTO_SHA256.json' in names, 'Falta MANIFIESTO_SHA256.json dentro del ZIP')

    # 7. Informe obligatorio de los 13 agentes/dominios
    inf = read('09_REPORTES/INFORME_CONCILIACION_9_ESTIVAL_A_28_VENTISCA.md')
    check('13 subagentes' in inf, 'Falta mención al despliegue real de 13 subagentes en el informe')
    domains = [
        (1, 'Guardián del Canon'),
        (2, 'Custodio de Historia Original e Impacto'),
        (3, 'Árbitro RP'),
        (4, 'Maestro de Personajes y NPC'),
        (5, 'Cronista de Desarrollo de Personajes'),
        (6, 'Guardián de Sawardo y Sistemas'),
        (7, 'Cronista Social'),
        (8, 'Maestro del Mundo y Aventuras'),
        (9, 'Motor de Vida Autónoma'),
        (10, 'Auditor de Cierre Mensual'),
        (11, 'Agente de Prompts para Roleplay'),
        (12, 'Director Narrativo'),
        (13, 'Compresor de Memoria'),
    ]
    for d_num, d_name in domains:
        check(f'| {d_num} | {d_name} |' in inf, f'Falta fila de dominio {d_num} ({d_name}) en el informe')

    print(f'Validaciones ejecutadas: {CHECKS} | Fallos: {len(ERRORS)}')
    for err in ERRORS:
        print(f'ERROR: {err}')
    raise SystemExit(1 if ERRORS else 0)


if __name__ == '__main__':
    main()
