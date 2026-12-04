from __future__ import annotations

import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHATGPT = ROOT / 'CHATGPT'
OLD_22 = ROOT / 'CHATGPT_FINAL_A1_22_FLORIS'
OLD_26 = ROOT / 'CHATGPT_FINAL_A1_26_SOLALTO'
OLD_9 = ROOT / 'CHATGPT_FINAL_A1_9_ESTIVAL'
FINAL = ROOT / 'CHATGPT_FINAL_A1_28_VENTISCA'
ZIP_PATH = ROOT / f'{FINAL.name}.zip'


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def prior(relative: str) -> str:
    for base in (OLD_9, OLD_26, OLD_22, CHATGPT):
        p = base / relative
        if p.exists():
            return p.read_text(encoding='utf-8')
    raise FileNotFoundError(relative)


def core(relative: str) -> str:
    return (ROOT / relative).read_text(encoding='utf-8')


def write_utf8(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.replace('\r\n', '\n'), encoding='utf-8', newline='\n')


def build_motor_legacy() -> str:
    base = prior('00_MOTOR_RP_TAKE_CHATGPT.md')
    idx_corte = base.find('## Corte vigente')
    idx_func = base.find('\n## Función')
    if idx_corte == -1 or idx_func == -1:
        raise ValueError('Estructura inesperada en 00_MOTOR_RP_TAKE_CHATGPT.md')

    new_head = """## Corte vigente — 28 de Ventisca, Año 1 · 17:54

*Santuario de las Nubes*, Montañas de Jade, Imperio de Zhong-Kyo; **Take está DESPIERTO** tras fundar el **`Estilo del Dragón Celeste I (18.6 %)`** junto a **Kaito (`32 años`, Nv. 62)**, **Akari Ryūsen (`30 años`, Nv. 74)** y el **Maestro Sōgen Takahashi (Nv. 91, Jade)**, justo cuando Sōgen formula el contrato **`MJ-024`** (`52 O`, *Draco de las Nubes maduro*) ante las **3 Beast Balls libres (`BB-004..006`)** y la escena cierra en `# ¿QUÉ HARÁ TAKE?` sin menú impreso. Leer `01` para presente completo, `03` para sistemas `V7.2` (KI, Alquimia Marcial, Beast Tamer y Gacha), `08` para el **barrido acumulativo de habilidades (Albor → Ventisca)** y `09` para el catálogo integral de macros y QTE.

- **Nivel / Rango:** **Nivel 74** · **Cinta de Oro** · **Fundador del Dragón Celeste** (`Rango A` histórico occidental) · **EXP: `15,939 / 26,700`** (faltan `10,761 EXP` para Nv. 75).
- **HP / MP / KI:** **HP `1,029 / 1,029`** · **MP `931 / 931`** · **KI `2,730 / 2,730`** (`cultivo permanente +2,251 KI`; cálculo verificado `2(89)+2(89)+97+26+2,251 = 2,730`).
- **Atributos (Nv. 74):** **FUE `97` · VIT `89` · AGI `89` (`+2` Botas = `91`) · INT `101` · PER `105` · SUE `87` · VOL `89`** · **Puntos libres: `4` disponibles** (`+2` Nv. 73, `+2` Nv. 74; `0` rectores).
- **Pasivas de sistema:** `Gamer's Body MAX`, `Gamer's Mind MAX`, **`Gamer's Growth`** (`×4` combate / `×3` hab.), **`Gamer's Party Growth I`** (`40 %` criat. / `25 %` misión) e **`INVENTORY IV`** (`104` casillas, `200 PI`, protege `6` legendarios, `6` épicos, `5` cofres épicos y `1` cofre raro — **BLOQUEADO** desde el naufragio del `27 de Cosecha`). *Brazal del Primer Horizonte (S)* **vendido de forma irrevocable** el `14 de Doravia` (`LEG-001`).
- **Capital líquido (Oriente) y Gacha:** **`196 O · 4 P · 43 C` (`196,443 C`)** en bolsa oriental (separado del fondo `HA-008`, `28 O` pend. de `MJ-021`, capital de Kaito, Vespera y patrimonio occidental de Edric) · **`41` sellos gacha** (`Pity 0/10 Épico · 0/30 Legendario · 21/100 Mítico`) · Silvestres: **`6 A · 9 S · 10 SS`**.
- **6 Habilidades Absolutas (`X [MAX]`):** **`Observe X` · `Tasación X` · `Maestro X` · `Circulación de KI X` (`18 KI/min`) · `Cultivo Interno X` · `Ki Sensing X` (`1 km`, `32` firmas)**.
- **Estilo propio y artes orientales:** `Estilo del Dragón Celeste I (18.6 %)` (`F2-DC1..3`), `Bukūjutsu VII (11.6 %)` (`151.2 km/h` con Kaio-ken III), `Kaio-ken de KI III (14.8 %)`, `Kamehameha de KI III (18.2 %)`, `Rasengan de KI II (74.6 %)`, `Refuerzo Marcial Interno IV (76.2 %)`, `Circulación en Movimiento I (58.4 %)`, `Circulación Celeste I (43.8 %)`, `Esfera de KI III (65.8 %)`, `Ráfaga de KI I (72.6 %)`, `Canalización Dual Aérea I (53.4 %)`, `Supresión del KI I (66.6 %)`, `Magia de Maldiciones I (37.8 %)`, `Kaio-ken de Maná I (6.9 %)`.
- **Habilidades occidentales, arcanas y oficios recuperados (Barrido Acumulativo):** Prohibido olvidarlas o retrocederlas: `Botín por Disolución III (82.9 %)`, `Meditación VII (26.4 %)`, `Estudiar VI (25.8 %)`, `Control de Riesgo III (65.0 %)`, `Manejo de Lanza V (25.0 %)`, `Danza de las Tres Distancias II (49.7 %)`, `Estocada del Cometa I (95.7 %)`, `Barrido de Retorno I (61.4 %)`, `Skywalk I (58.2 %)`, `Refuerzo Corporal III (53.5 %)`, `Anillo Impulsor III (49.9 %)`, `Salto Impulsado II (41.0 %)`, `Patada Impulsada I (47.8 %)`, `Canalización en Movimiento III (43.6 %)`, `Paso Silente I (51.7 %)`, `Descarga Arcana II (72.0 %)`, `Doble Matriz III (11.5 %)`, `Shuriken Arcano III (5.4 %)`, `Espiral de Maná III (68.9 %)`, `Brisa Dirigida I (97.9 %)`, `Imbuición Eólica I (72.2 %)`, `Alquimia VIII (48.2 %)`, `Alquimia Marcial VI (58.6 %)`, `Paladar Alquímico VIII (42.4 %)`, `Encantamiento V (13.2 %)`, `Cocina II (89.5 %)`, `Minería II (20.0 %)`, `Agricultura I (33.9 %)`, `Hilado II (10.0 %)`, `Sastrería II (50.6 %)`, `Costura III (58.4 %)`, `Peletería I (58.2 %)`, `My Home Designer V (0/10)`, `Gestión Empresarial III (42.0 %)`.
- **Estado en escena (Santuario de las Nubes):**
  - **Kaito (`32 años`, `100/100`, Nv. 62, Cinta de Oro, `Beast Tamer V 2/10`):** `239/14,700 EXP` · `HP 801/801 · MP 787/787 · KI 1,450/1,450` (`341` base + `1,109` cultivo) · `FUE 69 · VIT 66 · AGI 73 · INT 106 · PER 97 · SUE 71 · VOL 109` · `Cultivo Interno X MAX` · `Circulación IX (75.8 %)` · `Ki Sensing IV (14.6 %)` · `Bukūjutsu III (36.2 %)` · `Santuario 9/12` (*Kurogane, Hibari, Momo, Shiro, Genbu, Sōryū `B006`, Enkō, Raikō, Yukihime*) · **`3` Beast Balls libres (`BB-004..006`)** · catalizador **`ES-AIR-001` (`94.2 %` vs `97.0 %`)** · capital personal **`48.50 O`**.
  - **Akari Ryūsen (`30 años`, `100/100`, Nv. 74, Cinta de Oro):** `9,420/26,700 EXP` · `HP 1,240/1,240 · MP 460/460 · KI 1,288/1,288` · `Bukūjutsu III (94.8 %)`, `Espada Aérea II (11.6 %)`, `Corte Corriente Celeste I (66.8 %)`.
  - **Sōgen Takahashi (`64/100`, Respeto `96/100`, Santuario `+58`, Nv. 91, Jade):** `14,800/42,000 EXP · HP 1,890/1,890 · MP 940/940 · KI 3,640/3,640` · `Bukūjutsu II (8.2 %)`.
- **Vista del Mundo (`WORLD VIEW` — Take NO lo sabe aún):** Carta cerrada de **Ana** llegada a Hoshikawa (`28 Vent. · 16:24`) bajo custodia de **Vespera** (`31 años`, `100/100`, Fij. `49/100`, `Nv. 54`, `3,840/8,700`, `HP 642 · MP 1,180 · KI 349`, `Bukūjutsu II 3.6 %`, `Cultivo Interno II 24.2 %`, `Nimbus 2000 5/8 15 kg`, frente *Casa Kurogawa -57*); **5 Discípulos** (`Ren 12 [172/118/141], Hana 11 [148/186/144], Sota 11 [154/162/135], Yuna 12 [168/124/146], Daichi 10 [134/176/95]`); **PARTY occidental** (`Gareth 49 [692/178], Megan Price 48 [584/262], Rhys Bennett 47 [526/358], Ana 48 [518/446, 100/100]`) rinde examen B el `30 de Ventisca`; **Edric Marlowe (`100`, Nv. 40, `1,120/5,100 · 499/339`)** administra *Casa de Empeños 6/7* (`8` inmuebles `9,645.0 O`, patrimonio occidental consolidado **`13,558.9 O`**); **Rada (`100`)**, **Sabina (`100`)** y **Tessia (`100`)** esperan cartas en ruta. Cortafuego absoluto frente a Max en Altea intacto.

No hacer dormir a Take ni avanzar la hora: las **cinco alternativas de reanudación tras `MJ-024` a las `17:54` del `28 de Ventisca` están congeladas**.

## Contrato de esta edición `V7.2+` — actualizado al 28 de Ventisca, Año 1 · 17:54

Leer los **diez módulos numerados 00–09**. Usar `01` para el presente y proyectos, `02` para la voz y competencias de Take, `03` para sistemas `V7.2` (The Gamer, KI, Alquimia Marcial, Beast Tamer, Gacha y cadenas), `04` para mundo (Moldavia, Valgrad, Zhong-Kyo, calendario de 12 meses y economía), `05` para persistencia y cierres mensuales (`Floris`, `Solalto`, `Estival`, `Doravia`, `Cosecha`, `Ámbar`, `28 de Ventisca`), `06` para cronología, conciliaciones y estadísticas, `07` para todas las fichas de personajes y relaciones (`Oriente + Occidente`), `08` para habilidades consolidadas acumulativamente y árbol `I–X`, y `09` para el catálogo integral de macros y protocolos.

La historia jugada completa del Año 1 está archivada cronológicamente en `FUENTES/AÑO_1/00_INDICE_AÑO_1.md`: `01_ALBOR` (1–31), `02_BRUMA` (1–28), `03_VERDALIA` (1–31), `04_LLUVIA` (1–30), `05_FLORIS` (1–31), `06_SOLALTO` (1–30), `07_ESTIVAL` (1–31), `08_DORAVIA` (1–31), `09_COSECHA` (1–30), `10_AMBAR` (1–31) y `11_VENTISCA` (1–28, hasta las 17:54)."""

    motor = base[:idx_corte] + new_head + base[idx_func:]
    idx_rules = motor.find('# Reglas de Roleplay')
    if idx_rules != -1:
        motor = motor[:idx_rules].rstrip() + '\n\n'

    rp_rules = core('07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md').strip()
    return motor.strip() + '\n\n' + rp_rules + '\n'


def build_motor() -> str:
    """Construye el único motor transferible vigente, sin concatenar reglas duplicadas."""
    prompt = core('07_ROLEPLAY/PROMPT_V7_3.md').strip()
    return '<!-- Procedencia: 07_ROLEPLAY/PROMPT_V7_3.md -->\n' + prompt + '\n'


def build_mem_module() -> str:
    full_prev = prior('05_MEMORIA_CIERRE_Y_VALIDACION.md')
    mem_base = full_prev.split('## Actualización integrada')[0].strip()
    update_block = """## Actualización integrada al 28 de Ventisca, Año 1 · 17:54

GUARDAR no duerme a Take ni abre otro día. Entregar presente completo y deltas con identificador de evento para no repetir pagos ni recompensas. Incluir siempre: fecha/hora (`28 de Ventisca, Año 1 · 17:54`), ubicación (*Santuario de las Nubes, Montañas de Jade*), Nivel/Rango/EXP (`74 / Cinta de Oro / Fundador del Dragón Celeste / 15,939 / 26,700`), HP/MP/KI (`1,029/1,029`, `931/931`, `2,730/2,730`), atributos (`97/89/89(+2)/101/105/87/89`, `4` libres y `0` rectores), capital oriental (`196 O · 4 P · 43 C` = `196,443 C` separado de Occidente/HA-008/companeros), `INVENTORY IV BLOQUEADO` (`6` legendarios, `6` épicos, `5` cofres épicos, `1` raro) y *Brazal (S)* vendido, `41` sellos gacha, `6` Absolutas `X`, `Estilo del Dragón Celeste I (18.6 %)`, habilidades acumuladas sin regresiones (`08_ARBOL_HABILIDADES_I_X.md`), macros `F1..F3-P + F2-K + F2-DC + F2-M + M1 + G1`, Kaito (`32 años`, `Nv. 62`, `Santuario 9/12`, `BB-004..006`, `ES-AIR-001 94.2 %`, `48.50 O`), Akari (`Nv. 74`), Sōgen (`Nv. 91` Jade, `MJ-024`), Vespera (`Nv. 54`, `KI 349`), y doble lista de afinidades Oriente + Occidente sin filtrar `WORLD VIEW` hacia Take."""

    return (
        mem_base
        + '\n\n'
        + update_block
        + '\n\n'
        + core('05_CONTINUIDAD/CIERRE_MENSUAL_FLORIS_A1.md').strip()
        + '\n\n'
        + core('05_CONTINUIDAD/CIERRE_MENSUAL_SOLALTO_A1.md').strip()
        + '\n\n'
        + core('05_CONTINUIDAD/CIERRE_MENSUAL_ESTIVAL_A1.md').strip()
        + '\n\n'
        + core('05_CONTINUIDAD/CIERRE_MENSUAL_DORAVIA_A1.md').strip()
        + '\n\n'
        + core('05_CONTINUIDAD/CIERRE_MENSUAL_COSECHA_A1.md').strip()
        + '\n\n'
        + core('05_CONTINUIDAD/CIERRE_MENSUAL_AMBAR_A1.md').strip()
        + '\n\n'
        + core('05_CONTINUIDAD/CONCILIACION_28_VENTISCA_A1.md').strip()
        + '\n'
    )


def main() -> None:
    FINAL.mkdir(parents=True, exist_ok=True)
    CHATGPT.mkdir(parents=True, exist_ok=True)

    state = core('05_CONTINUIDAD/CURRENT_STATE_TAKE.md').strip()
    inv = core('05_CONTINUIDAD/INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md').strip()
    take = core('03_PERSONAJES/TAKE_GAMER.md').strip()
    sys_tg = core('04_SISTEMAS/SISTEMA_THE_GAMER.md').strip()
    sys_ki = core('04_SISTEMAS/SISTEMA_KI_Y_ARTES_ORIENTALES_TAKE.md').strip()
    sys_alq = core('04_SISTEMAS/ALQUIMIA_MARCIAL_Y_HERBARIUM_TAKE.md').strip()
    sys_bt = core('04_SISTEMAS/BEAST_TAMER_BEASTDEX_Y_ARTEFACTOS.md').strip()
    gacha = core('04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md').strip()
    prof = core('04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md').strip()
    reg_hab = core('04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md').strip()
    canon = core('01_CANON/CANON_Y_CORTAFUEGOS.md').strip()
    cal = core('02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md').strip()
    fauna = core('02_MUNDO/FAUNA_MONSTRUOS_Y_RECURSOS_AÑO1.md').strip()
    gastro = core('02_MUNDO/GASTRONOMIA_E_INGREDIENTES_AÑO1.md').strip()
    moldavia = core('02_MUNDO/MOLDAVIA_Y_CERNOVA.md').strip()
    valgrad = core('02_MUNDO/VALGRAD_Y_RUTAS_AÑO1.md').strip()
    zhong_kyo = core('02_MUNDO/ZHONG_KYO_Y_MONTAÑAS_DE_JADE_AÑO1.md').strip()
    mundo = core('02_MUNDO/MUNDO_COMPARTIDO_AÑO1.md').strip()
    econ = core('05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md').strip()
    cron = core('05_CONTINUIDAD/CRONOLOGIA_MAESTRA_TAKE_AÑO1.md').strip()
    cierre_floris = core('05_CONTINUIDAD/CIERRE_MENSUAL_FLORIS_A1.md').strip()
    cierre_solalto = core('05_CONTINUIDAD/CIERRE_MENSUAL_SOLALTO_A1.md').strip()
    conc_est_9 = core('05_CONTINUIDAD/CONCILIACION_9_ESTIVAL_A1.md').strip()
    cierre_est = core('05_CONTINUIDAD/CIERRE_MENSUAL_ESTIVAL_A1.md').strip()
    cierre_dor = core('05_CONTINUIDAD/CIERRE_MENSUAL_DORAVIA_A1.md').strip()
    cierre_cos = core('05_CONTINUIDAD/CIERRE_MENSUAL_COSECHA_A1.md').strip()
    cierre_amb = core('05_CONTINUIDAD/CIERRE_MENSUAL_AMBAR_A1.md').strip()
    conc_vent = core('05_CONTINUIDAD/CONCILIACION_28_VENTISCA_A1.md').strip()
    ramas = core('05_CONTINUIDAD/RAMAS_Y_CONTRADICCIONES_TAKE_AÑO1.md').strip()
    stats = core('05_CONTINUIDAD/LEDGER_ESTADISTICAS_TAKE_AÑO1.md').strip()
    rel = core('05_CONTINUIDAD/RELACIONES_Y_VIDA_AUTONOMA_TAKE.md').strip()
    arbol = core('04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md').strip()
    rangos = core('04_SISTEMAS/ANEXO_RANGOS_HABILIDADES_TAKE_V7_3.md').strip()
    macros = core('04_SISTEMAS/MACROS_CANONICOS_TAKE.md').strip()

    personajes_orden = [
        'KAITO.md',
        'AKARI_RYUSEN.md',
        'VESPERA_NOCTIS.md',
        'AYAME_SHIROGANE.md',
        'SOGEN_TAKAHASHI.md',
        'MIZUKI_AOZORA.md',
        'HAYATO_ISHIN.md',
        'RENJI_TAKAMURA.md',
        'REINA_SHIMIZU.md',
        'TAKESHI_SHIBATA.md',
        'SELENE_ESCUELA_TORTUGA.md',
        'ACADEMIA_CINCO_DISCIPULOS_Y_SACHIKO.md',
        'NOBLEZA_ORIENTAL_ZHONG_KYO.md',
        'PERSONAJES_SECUNDARIOS_ZHONG_KYO.md',
        'PERSONAJES_SECUNDARIOS_ESTIVAL_DORAVIA.md',
        'ANA.md',
        'GARETH.md',
        'MEGAN.md',
        'RHYS.md',
        'GARETH_RHYS_MEGAN.md',
        'EDRIC_MARLOWE.md',
        'RADA_MIRESCU.md',
        'SABINA.md',
        'TESSIA.md',
        'AMANE.md',
        'ILINCA_RUSU.md',
        'DORU.md',
        'GWEN_MORGAN.md',
        'PERSONAJES_SECUNDARIOS_CERNOVA.md',
        'PERSONAJES_SECUNDARIOS_VALGRAD.md',
        'SOREN_VALEK.md',
        'VASILE.md',
        'MIHAI_TABERNERO_VALGRAD.md',
        'MESA_SOREN_EDA_MIRELA_TIBOR.md',
    ]
    mod_07_parts = ['# Personajes y relaciones — Corte 28 de Ventisca, Año 1 · 17:54\n']
    for fname in personajes_orden:
        pfile = ROOT / '03_PERSONAJES' / fname
        if pfile.exists():
            mod_07_parts.append(f'<!-- Procedencia: 03_PERSONAJES/{fname} -->\n{pfile.read_text(encoding="utf-8").strip()}\n')
    mod_07_parts.append(f'<!-- Procedencia: 05_CONTINUIDAD/RELACIONES_Y_VIDA_AUTONOMA_TAKE.md -->\n{rel}\n')

    modules: dict[str, str] = {
        '00_MOTOR_RP_TAKE_CHATGPT.md': build_motor(),
        '01_PRESENTE_Y_CONTINUIDAD.md': (
            '<!-- Procedencia: 05_CONTINUIDAD/CURRENT_STATE_TAKE.md + INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md -->\n'
            + state
            + '\n\n---\n\n'
            + inv
            + '\n'
        ),
        '02_VOZ_PERSONALIDAD_Y_COMPETENCIAS.md': (
            '# Voz, personalidad y competencias de Take (V7.2+)\n\n'
            '<!-- Procedencia: 03_PERSONAJES/TAKE_GAMER.md -->\n'
            + take
            + '\n'
        ),
        '03_THE_GAMER_MECANICAS_E_INTERFAZ.md': (
            '# THE GAMER V7.2+ — mecánicas, KI, alquimia marcial, Beast Tamer, gacha y progresión (Corte 28 de Ventisca, Año 1)\n\n'
            '<!-- Procedencia: 04_SISTEMAS/SISTEMA_THE_GAMER.md -->\n'
            + sys_tg
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/SISTEMA_KI_Y_ARTES_ORIENTALES_TAKE.md -->\n'
            + sys_ki
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/ALQUIMIA_MARCIAL_Y_HERBARIUM_TAKE.md -->\n'
            + sys_alq
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/BEAST_TAMER_BEASTDEX_Y_ARTEFACTOS.md -->\n'
            + sys_bt
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md -->\n'
            + gacha
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md -->\n'
            + prof
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md -->\n'
            + reg_hab
            + '\n'
        ),
        '04_MUNDO_ECONOMIA_Y_CORTAFUEGOS.md': (
            '# Mundo, calendario, cortafuegos y economía (Corte 28 de Ventisca, Año 1)\n\n'
            '<!-- Procedencia: 01_CANON/CANON_Y_CORTAFUEGOS.md -->\n'
            + canon
            + '\n\n---\n\n<!-- Procedencia: 02_MUNDO/MOLDAVIA_Y_CERNOVA.md -->\n'
            + moldavia
            + '\n\n---\n\n<!-- Procedencia: 02_MUNDO/VALGRAD_Y_RUTAS_AÑO1.md -->\n'
            + valgrad
            + '\n\n---\n\n<!-- Procedencia: 02_MUNDO/ZHONG_KYO_Y_MONTAÑAS_DE_JADE_AÑO1.md -->\n'
            + zhong_kyo
            + '\n\n---\n\n<!-- Procedencia: 02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md -->\n'
            + cal
            + '\n\n---\n\n<!-- Procedencia: 02_MUNDO/FAUNA_MONSTRUOS_Y_RECURSOS_AÑO1.md -->\n'
            + fauna
            + '\n\n---\n\n<!-- Procedencia: 02_MUNDO/GASTRONOMIA_E_INGREDIENTES_AÑO1.md -->\n'
            + gastro
            + '\n\n---\n\n<!-- Procedencia: 02_MUNDO/MUNDO_COMPARTIDO_AÑO1.md -->\n'
            + mundo
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md -->\n'
            + econ
            + '\n'
        ),
        '05_MEMORIA_CIERRE_Y_VALIDACION.md': build_mem_module(),
        '06_HISTORIA_Y_CONCILIACION.md': (
            '# Historia, cronología, cierres mensuales y conciliaciones (Corte 28 de Ventisca, Año 1)\n\n'
            '<!-- Procedencia: 05_CONTINUIDAD/CRONOLOGIA_MAESTRA_TAKE_AÑO1.md -->\n'
            + cron
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CIERRE_MENSUAL_FLORIS_A1.md -->\n'
            + cierre_floris
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CIERRE_MENSUAL_SOLALTO_A1.md -->\n'
            + cierre_solalto
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CONCILIACION_9_ESTIVAL_A1.md -->\n'
            + conc_est_9
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CIERRE_MENSUAL_ESTIVAL_A1.md -->\n'
            + cierre_est
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CIERRE_MENSUAL_DORAVIA_A1.md -->\n'
            + cierre_dor
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CIERRE_MENSUAL_COSECHA_A1.md -->\n'
            + cierre_cos
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CIERRE_MENSUAL_AMBAR_A1.md -->\n'
            + cierre_amb
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/CONCILIACION_28_VENTISCA_A1.md -->\n'
            + conc_vent
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/RAMAS_Y_CONTRADICCIONES_TAKE_AÑO1.md -->\n'
            + ramas
            + '\n\n---\n\n<!-- Procedencia: 05_CONTINUIDAD/LEDGER_ESTADISTICAS_TAKE_AÑO1.md -->\n'
            + stats
            + '\n'
        ),
        '07_PERSONAJES_Y_RELACIONES.md': '\n---\n\n'.join(mod_07_parts),
        '08_ARBOL_HABILIDADES_I_X.md': (
            '# Árbol de Habilidades I–X y Barrido Acumulativo (Corte 28 de Ventisca, Año 1)\n\n'
            '<!-- Procedencia: 04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md -->\n'
            + reg_hab
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md -->\n'
            + arbol
            + '\n\n---\n\n<!-- Procedencia: 04_SISTEMAS/ANEXO_RANGOS_HABILIDADES_TAKE_V7_3.md -->\n'
            + rangos
            + '\n'
        ),
        '09_CONCILIACION_MACROS_ORIGINALES.md': (
            '<!-- Procedencia: 04_SISTEMAS/MACROS_CANONICOS_TAKE.md -->\n'
            + macros
            + '\n'
        ),
    }

    leeme = """# Take (`TAKE_GAMER_A1`) — Paquete Jugable ChatGPT `V7.3` al 28 de Ventisca, Año 1 · 17:54

**Reanudar en: `28 de Ventisca, Año 1 · 17:54` · *Santuario de las Nubes*, Montañas de Jade, Zhong-Kyo · Take DESPIERTO.**

## Enlace de Google Drive del Núcleo ChatGPT
> **Repositorio de Drive:** https://drive.google.com/drive/folders/1SOauECiA2czecP_I4USssEOArxzxFC93

## Contenido del paquete

Paquete íntegro actualizado del Año 1 (`01_ALBOR` hasta `10_AMBAR` cerrados + `11_VENTISCA` hasta el Día 28 · 17:54), con calendario oficial de 12 meses (`31 Estival` y `1 Doravia` conciliados), **barrido acumulativo integral con cifras únicas definitivas de todas las habilidades (Albor → 28 Ventisca)**, motor **`V7.2+`**, todas las fichas de Oriente y Occidente en `PERSONAJES/`, y los diez módulos `00–09`.

## Prompt Maestro Recomendado para Iniciar / Continuar en ChatGPT (`THE GAMER TAKE V7.2+`)

```text
Lee primero los diez módulos 00–09 y el índice FUENTES/AÑO_1/00_INDICE_AÑO_1.md. Confirma únicamente lo que abriste.

Aplica íntegramente el motor V7.2+ (regla antifrustración, estilo novela ligera anime con encabezados de hora/título, diálogos **Nombre:** texto, humor peruano calibrado con respeto L112008 a maestros/nobles, DRAGON MODE exclusivo de combate real, SYSTEM PATCH autónomo para NPCs y cortafuegos absolutos intactos).

ESTADO EXACTO CONGELADO (28 de Ventisca, Año 1 · 17:54 — Santuario de las Nubes, Montañas de Jade, Zhong-Kyo — Take DESPIERTO):
- Take (Jhonatan, 35 años, sin lentes): Nivel 74 · Cinta de Oro · Fundador del Dragón Celeste · EXP 15,939 / 26,700 · HP 1,029/1,029 · MP 931/931 · KI 2,730/2,730 (cultivo permanente +2,251 KI).
- Atributos: FUE 97 · VIT 89 · AGI 89 (+2 Botas = 91) · INT 101 · PER 105 · SUE 87 · VOL 89 · 4 puntos libres sin asignar · 0 rectores.
- Pasivas y restricciones: Gamer's Body MAX, Gamer's Mind MAX, Gamer's Growth (x4 combate / x3 hab.), Gamer's Party Growth I (40% criat. / 25% misión), INVENTORY IV BLOQUEADO desde el naufragio del 27 de Cosecha (protege 6 legendarios, 6 épicos, 5 cofres épicos y 1 raro), Brazal del Primer Horizonte (S) VENDIDO el 14 de Doravia.
- Economía Oriente y Gacha: 196 O · 4 P · 43 C (196,443 C) separados de Occidente, Kaito (48.50 O), Vespera (22.92 O) y adelanto HA-008 (239.2 O) · 41 sellos gacha (Pity 0/10 Épico · 0/30 Legendario · 21/100 Mítico) · Silvestres: 6 A · 9 S · 10 SS.
- 6 Habilidades Absolutas X [MAX]: Observe X, Tasación X, Maestro X, Circulación de KI X (18 KI/min), Cultivo Interno X, Ki Sensing X (1 km, 32 firmas).
- Estilo y marciales orientales: Estilo del Dragón Celeste I (18.6 %, F2-DC1..3), Bukūjutsu VII (11.6 %), Kaio-ken de KI III (14.8 %), Kamehameha de KI III (18.2 %), Rasengan de KI II (74.6 %), Refuerzo Marcial IV (76.2 %), Circulación en Movimiento I (58.4 %), Circulación Celeste I (43.8 %), Esfera de KI III (65.8 %), Ráfaga de KI I (72.6 %), Canalización Dual Aérea I (53.4 %), Supresión del KI I (66.6 %), Magia de Maldiciones I (37.8 %), Kaio-ken de Maná I (6.9 %).

CANDADOS ANTI-OLVIDO OBLIGATORIOS (NO OMITIR EN NINGUNA RESPUESTA):
1. INVENTARIO ACUMULADO DE HABILIDADES (08_ARBOL_HABILIDADES_I_X.md): Conservar TODAS las habilidades occidentales, arcano-eólicas, de lanza y oficios recuperadas por barrido acumulativo (Botín por Disolución III 82.9 %, Meditación VII 26.4 %, Estudiar VI 25.8 %, Control de Riesgo III 65.0 %, Manejo de Lanza V 25.0 %, Danza II 49.7 %, Estocada del Cometa I 95.7 %, Barrido de Retorno I 61.4 %, Skywalk I 58.2 %, Refuerzo Corporal III 53.5 %, Anillo Impulsor III 49.9 %, Salto Impulsado II 41.0 %, Canalización en Movimiento III 43.6 %, Paso Silente I 51.7 %, Descarga Arcana II 72.0 %, Doble Matriz III 11.5 %, Shuriken Arcano III 5.4 %, Brisa Dirigida I 97.9 %, Imbuición Eólica I 72.2 %, Alquimia VIII 48.2 %, Alquimia Marcial VI 58.6 %, Paladar Alquímico VIII 42.4 %, Encantamiento V 13.2 %, Cocina II 89.5 %, Minería II 20.0 %, MHD V 0/10, Gestión Empresarial III 42.0 %). Nunca reiniciar ni borrar avances antiguos por entrenar KI.
2. MACROS SIEMPRE ACTIVAS (09_CONCILIACION_MACROS_ORIGINALES.md): Mostrar cuadro compacto cuando correspondan F1 (Observe X), F2-A/B/C/D (Occidente conservadas), F2-K1..K13 (KI/Vuelo), F2-DC1..3 (Dragón Celeste), F2-M1..3 (Maldiciones), F3 / F3-P (Alquimia Marcial & Herbarium), F4, F5, M1 (Maestro X), G1 (Gestión III), T1, R1, E1, P1 y MHD V.
3. AFINIDADES ORIENTE + OCCIDENTE SIEMPRE VISIBLES: Mostrar delta de afinidad cuando haya interacción social significativa y mantener vivas las dos listas:
   - Oriente en escena / cercanos: Kaito 100 (32 años, Nv. 62, 239/14,700, 801/787/1,450, Cultivo X, Beast Tamer V 2/10, Santuario 9/12, BB-004..006 libres, ES-AIR-001 94.2 % vs 97.0 %, 48.50 O), Akari 100 (Nv. 74, 9,420/26,700, 1,240/460/1,288), Vespera 100 [Fij. 49/100] (Nv. 54, 642/1,180/349, custodia cerrada la carta de Ana llegada 28 Vent. 16:24), Ayame 97 (Nv. 67), Hayato 97 (Nv. 79), Renji 85, Reina 76, Takeshi 74 (Nv. 83), Sōgen 64 [Respeto 96, Rep. Santuario +58, Nv. 91 Jade, 1,890/940/3,640], Byakko 76, Sōryū 42, Raijū Kirin 36, Enkō 31, Yukihime 24, Raikō 21, Momo 12, Kaede 34, Kurogawa -57.
   - Occidente / WORLD VIEW (Take NO sabe lo de Altea/Max): Ana 100/100 (Nv. 48, 6,840/16,700, 518/446, broche ola azul, sin intimidad sexual ni llamarle papi/hermano), Rada 100, Sabina 100, Tessia 100, Edric 100 (Nv. 40, 1,120/5,100, 499/339, Casa Empeños 6/7, 13,558.9 O), Amane 89 (Nv. 69), Ilinca 86, Gareth 83 (Nv. 49, 4,180/16,750, 692/178), Doru 81, Gwen 81, Megan Price 78 (Nv. 48, 5,920/16,700, 584/262), Rhys Bennett 75 (Nv. 47, 4,640/16,650, 526/358), Vasile 64. (PARTY rinde examen Rango B el 30 de Ventisca).

La partida está congelada a las 17:54 del 28 de Ventisca justo en "# ¿QUÉ HARÁ TAKE?" después de que el Maestro Sōgen proponga el contrato MJ-024 (52 O, Draco de las Nubes maduro) ante las tres Beast Balls libres (BB-004..006). NO avances la hora ni decidas por mí. Presenta las cinco alternativas canónicas y espera mi elección:
1. BUENA — ¡ACEPTAR EL DESAFÍO CON RECONOCIMIENTO PREVIO!
2. NORMAL — ¡CONSOLIDAR EL ENTRENAMIENTO Y ESTABILIZAR A SŌRYŪ!
3. CAÓTICA — ¡¡¡PAPI, TENEMOS TRES BEAST BALLS Y UN DRACO AHÍ ARRIBA!!!
4. ESPECIAL — ¡¡¡SISTEMA: AUDITORÍA TOTAL Y AVISOS DE HOSHIKAWA!!!
5. AUTOMÁTICA — ¡¡¡PREPARACIÓN COMPLETA PARA RANGO JADE!!!
(O acción libre del jugador).
```

## Las 5 opciones pendientes al reanudar (`28 de Ventisca · 17:54`)

1. **1. BUENA — ¡ACEPTAR EL DESAFÍO CON RECONOCIMIENTO PREVIO!**
2. **2. NORMAL — ¡CONSOLIDAR EL ENTRENAMIENTO Y ESTABILIZAR A SŌRYŪ!**
3. **3. CAÓTICA — ¡¡¡PAPI, TENEMOS TRES BEAST BALLS Y UN DRACO AHÍ ARRIBA!!!**
4. **4. ESPECIAL — ¡¡¡SISTEMA: AUDITORÍA TOTAL Y AVISOS DE HOSHIKAWA!!!**
5. **5. AUTOMÁTICA — ¡¡¡PREPARACIÓN COMPLETA PARA RANGO JADE!!!**
"""

    # La versión anterior del generador conserva arriba un LEEME histórico para trazabilidad.
    # Este lanzador es el que se escribe en los paquetes actuales.
    leeme = """# Take (`TAKE_GAMER_A1`) — Paquete Jugable ChatGPT `V7.3` al 28 de Ventisca, Año 1 · 17:54

**Reanudar en:** `28 de Ventisca, Año 1 · 17:54` · *Santuario de las Nubes*, Montañas de Jade, Zhong-Kyo · Take DESPIERTO.

## Transferencia rápida al chat de juego

El prompt listo para copiar es [`PROMPT_V7_3.md`](./PROMPT_V7_3.md). Copia ese archivo completo en un chat nuevo y no cargues los diez módulos si solo quieres jugar. El prompt ya contiene el corte rector, la agencia del jugador, las reglas matemáticas, las habilidades consolidadas, el anexo portátil de efectos I–X y las cinco opciones pendientes.

## Estado que se transferirá

- Take: **Nivel 74**, **EXP `15,939 / 26,700`**, **HP `1,029/1,029`**, **MP `931/931`**, **KI `2,730/2,730`**.
- Atributos: `FUE 97 · VIT 89 · AGI 89 (+2 Botas = 91) · INT 101 · PER 105 · SUE 87 · VOL 89`; `4` puntos libres y `0` rectores.
- Capital oriental: `196,443 C`; `41 sellos` de Gacha; `INVENTORY IV` bloqueado; *Brazal del Primer Horizonte (S)* vendido irrevocablemente.
- **6 Absolutas X:** `Observe`, `Tasación`, `Maestro`, `Circulación de KI`, `Cultivo Interno` y `Ki Sensing`.
- `Estilo del Dragón Celeste I (18.6 %)`, `Alquimia Marcial VI (58.6 %)`, `Doble Matriz III (11.5 %)` con modalidad de **Misiles Arcanos**, `Minería II 20.0 %`, `Gestión Empresarial III 42.0 %` y habilidades occidentales acumuladas sin regresiones.

## Paquete completo

El paquete conserva los módulos `00–09`, fichas, fuentes, ledgers y manifiesto SHA-256 para auditoría o consultas puntuales. El módulo `08` incorpora el anexo portátil de efectos I–X. El sistema de mecánicas continúa siendo `THE GAMER V7.2`; el motor de transferencia y roleplay es `V7.3`.

Repositorio de Google Drive del Núcleo ChatGPT: https://drive.google.com/drive/folders/1SOauECiA2czecP_I4USssEOArxzxFC93

## Reanudación exacta

La partida está congelada después de la propuesta `MJ-024` (`52 O`) de Sōgen, con `BB-004..006` libres. Al cargar el prompt, presentar primero las cinco opciones de `PROMPT_V7_3.md` y esperar la elección sin avanzar el reloj.
"""

    for fname, content in modules.items():
        if '≥' in content or '>=' in content:
            raise ValueError(f'Símbolo prohibido (>= o ≥) detectado en módulo {fname}')
        write_utf8(FINAL / fname, content)
        write_utf8(CHATGPT / fname, content)

    prompt_text = core('07_ROLEPLAY/PROMPT_V7_3.md').strip() + '\n'
    if '≥' in prompt_text or '>=' in prompt_text:
        raise ValueError('Símbolo prohibido (>= o ≥) detectado en PROMPT_V7_3.md')
    write_utf8(FINAL / 'PROMPT_V7_3.md', prompt_text)
    write_utf8(CHATGPT / 'PROMPT_V7_3.md', prompt_text)

    if '≥' in leeme or '>=' in leeme:
        raise ValueError('Símbolo prohibido (>= o ≥) detectado en LEEME.md')
    write_utf8(FINAL / 'LEEME.md', leeme)
    write_utf8(CHATGPT / 'LEEME.md', leeme)

    # PERSONAJES/*.md
    for pfile in sorted((ROOT / '03_PERSONAJES').glob('*.md')):
        txt = pfile.read_text(encoding='utf-8')
        if '≥' in txt or '>=' in txt:
            raise ValueError(f'Símbolo prohibido (>= o ≥) detectado en 03_PERSONAJES/{pfile.name}')
        write_utf8(FINAL / 'PERSONAJES' / pfile.name, txt)
        write_utf8(CHATGPT / 'PERSONAJES' / pfile.name, txt)

    # FUENTES indices + archivos mensuales canónicos Año 1
    idx_root = core('00_FUENTES/00_INDICE_Y_REGLAS_DE_FUENTES.md')
    idx_y1 = core('00_FUENTES/AÑO_1/00_INDICE_AÑO_1.md')
    write_utf8(FINAL / 'FUENTES' / '00_INDICE_Y_REGLAS_DE_FUENTES.md', idx_root)
    write_utf8(CHATGPT / 'FUENTES' / '00_INDICE_Y_REGLAS_DE_FUENTES.md', idx_root)
    write_utf8(FINAL / 'FUENTES' / 'AÑO_1' / '00_INDICE_AÑO_1.md', idx_y1)
    write_utf8(CHATGPT / 'FUENTES' / 'AÑO_1' / '00_INDICE_AÑO_1.md', idx_y1)

    canonical_year1_files = [
        '01_ALBOR/ALBOR_01_A_31_AÑO_1.md',
        '02_BRUMA/BRUMA_01_A_28_AÑO_1.md',
        '03_VERDALIA/VERDALIA_01_A_31_AÑO_1.md',
        '04_LLUVIA/ANEXOS_HISTORICOS/00_LEEME_ADENDAS_28_LLUVIA.md',
        '04_LLUVIA/ANEXOS_HISTORICOS/01_ADENDA_ESTADO_Y_CONCILIACION_28_LLUVIA.md',
        '04_LLUVIA/ANEXOS_HISTORICOS/02_ADENDA_REGLAS_GACHA_QUESTS_28_LLUVIA.md',
        '04_LLUVIA/ANEXOS_HISTORICOS/03_ADENDA_45_HABILIDADES_Y_PENDIENTES_28_LLUVIA.md',
        '04_LLUVIA/ANEXOS_HISTORICOS/04_ADENDA_CONCILIACION_PORCENTAJES_45_HABILIDADES.md',
        '04_LLUVIA/ANEXOS_HISTORICOS/ANEXO_V2_CONCILIACION_LLUVIA_27.md',
        '04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md',
        '05_FLORIS/FLORIS_01_A_31_AÑO_1.md',
        '06_SOLALTO/SOLALTO_01_A_30_AÑO_1.md',
        '07_ESTIVAL/ESTIVAL_01_A_31_AÑO_1.md',
        '08_DORAVIA/DORAVIA_01_A_31_AÑO_1.md',
        '09_COSECHA/COSECHA_01_A_30_AÑO_1.md',
        '10_AMBAR/AMBAR_01_A_31_AÑO_1.md',
        '11_VENTISCA/VENTISCA_01_A_28_AÑO_1.md',
    ]
    for rel_src in canonical_year1_files:
        src = ROOT / '00_FUENTES' / 'AÑO_1' / rel_src
        if not src.exists():
            raise FileNotFoundError(src)
        for dest in (FINAL / 'FUENTES' / 'AÑO_1' / rel_src, CHATGPT / 'FUENTES' / 'AÑO_1' / rel_src):
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)

    # MANIFIESTO_SHA256.json
    manifest: dict[str, str] = {}
    for file_path in sorted(FINAL.rglob('*')):
        if file_path.is_file() and file_path.name != 'MANIFIESTO_SHA256.json':
            rel_key = str(file_path.relative_to(FINAL))
            manifest[rel_key] = sha256_file(file_path)

    manifest_json = json.dumps(manifest, indent=2, ensure_ascii=False) + '\n'
    write_utf8(FINAL / 'MANIFIESTO_SHA256.json', manifest_json)
    write_utf8(CHATGPT / 'MANIFIESTO_SHA256.json', manifest_json)

    # ZIP package
    with zipfile.ZipFile(ZIP_PATH, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(FINAL.rglob('*')):
            if file_path.is_file():
                zf.write(file_path, arcname=str(Path(FINAL.name) / file_path.relative_to(FINAL)))

    print(f'GENERADO OK: {FINAL.name} ({len(manifest)} archivos + MANIFIESTO_SHA256.json + {ZIP_PATH.name})')


if __name__ == '__main__':
    main()
