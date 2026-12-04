# THE GAMER V7.2+ — mecánicas, KI, alquimia marcial, Beast Tamer, gacha y progresión (Corte 28 de Ventisca, Año 1)

<!-- Procedencia: 04_SISTEMAS/SISTEMA_THE_GAMER.md -->
# Sistema `THE GAMER` — Mecánicas, Fórmulas y Progresión Vigente (`V7.2`)

**Corte rector vigente:** **28 de Ventisca, Año 1 · 17:54 — Santuario de las Nubes (Zhong-Kyo).**

---

## 1. Arquitectura de progresión y fórmulas vigentes

### 1.1 Curva de experiencia (`EXP`)
- **Tramo histórico (Nv. 15–51):** $\text{EXP}_{\text{req}}(N) = 1,400 + (N - 15) \times 150$ (último umbral `+150`: Nv. 51 = `6,700 EXP`).
- **Reforma desde Nivel 52 (`30 de Estival`, escalado `+900 EXP/nivel`):**
  - Take: Nv. 52 `7,600`, Nv. 57→58 normalizado en `11,400`, prosiguiendo exactamente **`+900` por nivel** hasta Nv. 72 (`24,900`), Nv. 73 (`25,800`) y **Nv. 74 (`26,700`)**.
  - Saldo actual de **Take (Nv. 74 · Cinta de Oro):** **`15,939 / 26,700 EXP`** (faltan `10,761 EXP` para Nv. 75). Los excedentes siempre se conservan.
  - **Kaito (Nv. 62):** También escala `+900` por nivel (`12,900` en 60 → `13,800` en 61 → `14,700` en 62). Saldo actual: **`239 / 14,700 EXP`**.

### 1.2 Regla de subida de nivel (`L1`)
Cada ascenso otorga:
1. **`+1` automático a los 7 atributos base** (`FUE`, `VIT`, `AGI`, `INT`, `PER`, `SUE`, `VOL`).
2. **`+1` adicional al atributo rector** determinado por la actividad dominante (Nv. 73: `INT`; Nv. 74: `VIT`).
3. **Puntos libres:** **`+2` puntos libres por nivel** en Take (`4` libres disponibles sin asignar entre Nv. 73 y Nv. 74) y en los 5 discípulos.
4. **Escalado por atributos en `V7.2`:** `VIT` aporta `+4 HP / +2 KI`, `INT` `+4 MP`, `VOL` `+2 KI`, `FUE` `+1 KI` según reglas orientales. Subir de nivel **no auto-recupera** reservas gastadas de HP, MP o KI.

### 1.3 Fórmula oficial de KI máximo de Take (`V7.2` L107565 & L130058–130062)
$$\text{KI}_{\text{máx}} = 2 \times \text{VOL} + 2 \times \text{VIT} + \text{FUE} + 26 + \text{cultivo\_permanente}$$

- Comprobación al **`28 de Ventisca · 17:36` (Nv. 74):** $2(89) + 2(89) + 97 + 26 + 2,251 = \mathbf{2,730\text{ KI}}$.
- **Prohibición:** No usar la constante antigua `21` ni extrapolar esta fórmula a Kaito (`1,450 KI`) o a los 5 discípulos.

### 1.4 Pasivas e interfaz de Sistema
- **`Gamer's Body MAX` y `Gamer's Mind MAX`:** Cuerpo y mente de jugador; el descanso seguro restaura reservas al 100 % y rechaza alteraciones ordinarias o maldiciones menores (no otorga invulnerabilidad universal ni elimina emociones o responsabilidad).
- **`Gamer's Growth` (`30 de Estival → V7.2`):** **`EXP de combate elegible ×4`** y **`Aprendizaje de habilidades elegible ×3`** (elevado desde `×3 / ×2`). Exclusivo de Take; jamás se duplica ni multiplica recompensas fijas de misión salvo regla expresa.
- **`Gamer's Party Growth I`:** **`40 %`** de la EXP base elegible de criaturas para compañeros vinculados dentro de `30 m` (verificado en `MJ-021`: Take `2,400 = 600×4`, Kaito `240 = 600×0.40`) y **`25 %`** de EXP contractual fija elegible.
- **`INVENTORY IV` (`104 casillas`, `200 PI`):** **BLOQUEADO** tras el naufragio del *Viento de Jade* (`27 de Cosecha`). Su contenido occidental permanece protegido e inaccesible sin destruirse ni reabrirse artificialmente.
- **`Enlace Táctico I` (`41 %`) y `Mensajería de PARTY I` (`32 %`):** Enlace mental consentido (`10 MP + 1 MP/min`) y mensajería urbana limitada; fuera de cobertura no otorgan seguimiento satelital de la PARTY occidental.

### 1.5 `SYSTEM PATCH` de NPC (`27 de Ventisca`)
- Desacopla la evolución de habilidades de los NPC respecto al nivel automático, aplicando tabla orientativa por rangos (`Nv. 1–10: I–II` hasta `Nv. 91–100: IX–X`). Entrenamientos y misiones fuera de cámara otorgan `%` independiente de EXP, desbloquean técnicas derivadas y alimentan el **`PARTY COMBINATION SYSTEM`** en Moldavia (`Gareth Nv. 49`, `Megan Nv. 48`, `Rhys Nv. 47`, `Ana Nv. 48`), además de discípulos, Kaito, Akari, Vespera y Sōgen.

---

## 2. Estado de Take al corte (`28 de Ventisca, Año 1 · 17:54`)

- **Nivel / Rangos:** **Nv. 74 · Cinta de Oro · Fundador del Dragón Celeste** (`Rango A` histórico occidental) · `EXP 15,939 / 26,700`.
- **Reservas:** **`HP 1,029 / 1,029 · MP 931 / 931 · KI 2,730 / 2,730`** (`+2,251` cultivo permanente).
- **Atributos vigentes:** **`FUE 97 · VIT 89 · AGI 89` (`+2` Botas = `91`) `· INT 101 · PER 105 · SUE 87 · VOL 89`** · **`4` puntos libres sin asignar** (Nv. 73 +2, Nv. 74 +2).
- **Seis Habilidades Absolutas (`Rango X MAX`):** `Observe X`, `Tasación X`, `Maestro X`, `Circulación de KI X`, `Cultivo Interno X`, `Ki Sensing X`.
- **Estilo original híbrido creado (`28 de Ventisca`):** **`Estilo del Dragón Celeste I (18.6 %)`** (formas `F2-DC1..DC3`; aún sin multiplicador general automático de daño).

---

<!-- Procedencia: 04_SISTEMAS/SISTEMA_KI_Y_ARTES_ORIENTALES_TAKE.md -->
# Sistema de KI, Vuelo (`Bukūjutsu`) y *Estilo del Dragón Celeste*

**Corte rector:** **28 de Ventisca, Año 1 · 17:54.**

---

## 1. Fórmula Oficial y Despertar del KI

- **Despertar:** `6 de Ámbar, Año 1` (junto al Maestro **Hayato Ishin**, misión *El Despertar del KI 5/5*, `382 KI` iniciales).
- **Fórmula vigente exclusiva de Take (`V7.2` + `12_CO1:L130058–130062`):**
  $$\text{KI}_{\text{máx}} = 2 \times \text{VOL} + 2 \times \text{VIT} + \text{FUE} + 26 + \text{cultivo\_permanente}$$
- **Valor al corte (`28 de Ventisca · 17:36`):** $2(89) + 2(89) + 97 + 26 + 2,251 = \mathbf{2,730\text{ KI}}$ *(nunca usar la constante antigua `21` ni aplicar esta fórmula a Kaito o a los discípulos)*.

---

## 2. Absolutas Energéticas y Técnicas Marciales (`F2-K`)

- **`Circulación de KI X MAX` (`F2-K2`):** Alcanzada el `31 de Ámbar`. Recuperación en meditación base **`18 KI/min`**; base energética para vuelo y combate prolongado.
- **`Cultivo Interno X MAX` (`F2-K9-A..G, X`):** Alcanzada por Take el `12 de Ventisca` (`+2,251` permanente) y por **Kaito** el `27 de Ventisca` (`+1,109` permanente).
- **`Ki Sensing X MAX` (`F2-K1-A..F, X`):** Alcanzada el `18 de Ventisca`. Radar `1,000 m`, hasta `32` firmas simultáneas (`1 KI` pulso / `0.03 KI/s` continuo).
- **`Bukūjutsu VII — Soberano del Cielo` (`11.6 %`, `F2-B5 / F2-K4`):** Activación `2 KI`, levitación `0.15 KI/s`, vuelo `0.25 KI/s`, maniobras `0.45 KI/s`, altura potencial `180 m` (`164 m` validados), crucero `20 m/s` (`72 km/h`), máx. ordinario `25.2 m/s` (`90.72 km/h`) y **`42 m/s` (`151.2 km/h`) con `Kaio-ken III`**. Con *Colgante Espíritu Celeste A* (`-8 %`): `1.84` act. / `0.138/s` lev. / `0.230/s` vuelo / `0.414/s` man.
- **`Circulación en Movimiento I` (`58.4 %`, `F2-K2-M`) y `Circulación Celeste I` (`43.8 %`, `F2-K13`):** Creadas el `27 de Ventisca`. En el Santuario de las Nubes (`+28 %` KI ambiental, experimento `KI-FLY-003`), la levitación combinada arroja un **gasto neto de `-1.32 KI/min` (autosostenida)**; vuelo lento `+6.00 KI/min` netos; crucero `+7.20 KI/min` netos.
- **`Kaio-ken de KI III` (`14.8 %`, `F2-K7`):** **`FUE/AGI ×1.75`**, ofensiva de KI **`+45 %`**, activación `26 KI`, mant. `6 KI/s`, duración `10 s`, cooldown `95 s` (no apilable arbitrariamente con *Kaio-ken de Maná I* ni *Refuerzo Marcial IV* sin prueba válida).
- **Técnicas ofensivas y tácticas:** `Refuerzo Marcial Interno IV` (`76.2 %`, `FUE +25 %`, `Res +20 %`, `9 KI + 0.85/s`), `Kamehameha de KI III` (`18.2 %`, `48 KI`), `Rasengan de KI II` (`74.6 %`, `28 KI`, `382` bruto / `624` crítico con Kaio-ken II), `Esfera de KI III` (`65.8 %`, `11 KI`, `218`), `Ráfaga de KI I` (`72.6 %`, `36 KI`), `Supresión del KI I` (`66.6 %`, `-30 %`), `Canalización Dual Aérea I` (`53.4 %`, `6 MP`).

---

## 3. *Estilo del Dragón Celeste I* (`18.6 %`, `F2-DC` — Fundado `28 de Ventisca · 11:24`)

Disciplina marcial original híbrida (KI + maná, terrestre/aérea/armada) diseñada con asesoría del **Maestro Sōgen Takahashi (`Nv. 91`)** (*Maestro del KI 9/10*). Aún **no posee multiplicadores generales automáticos de daño** (`L130064`):
1. **`F2-DC1` — *Dragón Ascendente*:** `284` potencia base, `+9 KI`, alcance `8 m`, tiempo `1.9 s`.
2. **`F2-DC2` — *Colmillo Celeste*:** `468` potencia base, `34 KI`, alcance `18 m`, tiempo `3.1 s`.
3. **`F2-DC3` — *Aliento del Dragón Celeste*:** `662` potencia base, `48 + 7 = 55 KI`, alcance `36 m`.

---

## 4. Magia de Maldiciones (`F2-M` — Desbloqueada con Vespera `17 de Ventisca`)

- **`Magia de Maldiciones I` (`37.8 %`):** Uso validado en cristal y pruebas seguras.
- **`F2-M1` Matriz de Maldición:** `4 MP` · **`F2-M2` Maldición de Lentitud Menor I:** `-5 % AGI`, `8 s`, `8 m`, `12 MP` · **`F2-M3` Diagnóstico de Maldición:** `5 MP`.

---

<!-- Procedencia: 04_SISTEMAS/ALQUIMIA_MARCIAL_Y_HERBARIUM_TAKE.md -->
# Alquimia Marcial (Nie Li), Escala de Píldoras y *Herbarium*

**Corte rector:** **28 de Ventisca, Año 1 · 17:54.**

---

## 1. Dos Ramas Alquímicas y *Paladar Alquímico*

- **`Alquimia` (occidental):** **`VIII 48.2 %`** consolidado acumulativamente (pociones occidentales, tónicos, esencias y síntesis en *La Vela de Abedul* / Valgrand).
- **`Alquimia Marcial` (inspiración Nie Li):** **`VI 58.6 %`** (`F3-K1`, `F3-K6-A..E`). Usa extracción selectiva de principios activos con hierbas comunes de alto rendimiento sin depender de ingredientes exóticos raros.
- **`Paladar Alquímico VIII`:** **`VIII 42.4 %`** consolidado acumulativo (`F3-P1`, `F3-P8-A..E`; `23.6 %` literal en `L121355` + `18.8 pp` de regresión verificada). Mapeó **40 propiedades exactas** sobre 10 especies orientales del *Herbarium* (ver tabla detallada en `02_MUNDO/GASTRONOMIA_E_INGREDIENTES_AÑO1.md`).

---

## 2. Escala de Pureza, Píldoras y Reservas (`28 de Ventisca`)

- **Escala oficial de pureza:** `F–D (35 %)`, `C (55 %)`, `B (72.4 %)`, `A (~90 %)`, `S (~97 %)`, **`SS (99.5 % o superior)`**, `SSS (100 % — aún no alcanzada; récord Take: **99.93 % SS**, desafío *Límite de la Perfección SSS 2/6*)`.
- **Píldoras Silvestres (cultivo y recuperación):**
  - **Calidad A:** `+35 %` rendimiento, `90 min`, ref. `30 C`.
  - **Calidad S:** `+55 %` rendimiento, `120 min`, ref. `56 C`.
  - **Calidad SS (`99.62 %` ref.):** `+80 %` rendimiento, `150 min`, ref. `82 C`.
  - **Primera SS independiente de Kaito (`18 Ventisca`):** **`99.53 %` SS** sin *Gamer Growth*.
- **Existencias exactas al `28 de Ventisca` (`L130031–130036`):**
  - **Silvestres:** **Take:** **`6 A · 9 S · 10 SS`** (las 4 A históricas antiguas ya fueron consumidas en lotes previos) · **Kaito:** **`8 A · 11 S · 7 SS`** · **Laboratorio:** **`2 SS`** (muestras de referencia).
  - **Tradicionales de Take:** Tradicional B (`2`), Celestial A (`1`), Celestial SS (`1` + `1` muestra), Concentración SS (`1`), Cuerpo del Dragón SS (`1`), Elixir A (`1`).

---

<!-- Procedencia: 04_SISTEMAS/BEAST_TAMER_BEASTDEX_Y_ARTEFACTOS.md -->
# *Beast Tamer*, `BEASTDEX`, *Beast Balls* y *Evolution Stones*

**Corte rector:** **28 de Ventisca, Año 1 · 17:54.**  
**Portador titular del sistema:** **Kaito (`Nv. 62`, Cinta de Oro, `Beast Tamer V · 2/10 hacia VI`)**, con colaboración técnica y alquímica de Take (*Cultivo Espiritual de Bestias* y catalizadores).

---

## 1. Habilidades de Domador y Reglas del Santuario

- **Progresión de Kaito (`28 de Ventisca`):** **`Beast Tamer V` (`2/10` hacia VI)**, `Cultivo Interno X MAX` (`1,450 KI`), `Cultivo Espiritual de Bestias I (38.4 %)` (nueva `27 Vent.`, exp. `BC-001`), `Gestión Evolutiva I (86.8 %)`, `Beast Link Artifact II (28.6 %)`, `Mando Celestial II (17.4 %)`.
- **Santuario:** **`9 / 12` plazas ocupadas** (`3` cupos disponibles), **despliegue simultáneo máximo: `4` criaturas**.
- **Reglas inviolables (`V7.2` Secc. 27–30):**
  1. Toda vinculación exige compatibilidad y consentimiento; ninguna *Beast Ball* garantiza captura forzosa.
  2. La evolución animal exige **5 condiciones reales** (compatibilidad elemental, vínculo, energía acumulada, madurez fisiológica y catalizador estabilizado), nunca la entrega simple de un ítem.
  3. Solo los artefactos y bestias de Kaito integran su Santuario; la nutria lunar (`Nv. 17`) pertenece a **Mizuki Aozora**.

---

## 2. Resumen del `BEASTDEX` y Artefactos (`28 de Ventisca · 17:54`)

- **Vinculadas en Santuario (`9/12`):** `B001 Kurogane` (`Nv. 48` épica), `B002 Hibari` (`Nv. 37`, `KI 79`), `B003 Momo` (`Nv. 26`), `B004 Shiro` (`Nv. 51`), `B005 Genbu` (`Nv. 42` épica), `B006 Sōryū` (`Nv. 39`, `KI 88`), `B007 Enkō` (`Nv. 63` épica, `BB-001`), `B008 Raikō` (`Nv. 58` rara, `KI 171`, `BB-002`), `B009 Yukihime` (`Nv. 61` rara sup., `KI 198`, `BB-003`). *(Detalle completo en `02_MUNDO/FAUNA_MONSTRUOS_Y_RECURSOS_AÑO1.md`).*
- ***Beast Ball System* (`9/10`, *Beast Ball Factory*):** **`BB-001`** (*Enkō*), **`BB-002`** (*Raikō*), **`BB-003`** (*Yukihime*), más **`3` Beast Balls básicas libres (`BB-004`, `BB-005`, `BB-006`)** fabricadas el `28 de Ventisca` (`3.6 O` propios de Kaito). Categorías superiores aún en diseño teórico.
- ***Evolution Stone System*:** Consumidas `Piedra de Jade Marcial S` (`16 Vent.`, Kurogane) y `Piedra de Fortaleza Mineral S` (`17 Vent.`, Genbu). Prototipo **`ES-AIR-001` (*Catalizador Celeste*)** construido el `28 de Ventisca` para **`B006 Sōryū`**, reservado sin consumir con **`94.2 %` de estabilidad** frente al objetivo mínimo del **`97.0 %`**.
- **Bestias Libres vinculadas por afinidad:** **Byakko (`Nv. 78`)** y **Raijū Kirin (`Nv. 86`)**.

---

<!-- Procedencia: 04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md -->
# Gacha, Sellos, Inventario Protegido y Recompensas — Año 1

**Corte rector:** **28 de Ventisca, Año 1 · 17:54.**

---

## 1. Estado de Sellos y Gacha al corte

- **Sellos de gacha disponibles de Take:** **`41` sellos intactos** (`40` al `19 de Ventisca` + `+1` del cierre semanal de estudio del `22 de Ventisca`, `L117654`, `L129894`).
- **Último gacha masivo registrado:** **`28 de Doravia` (`40` sellos consumidos):** `20` comunes, `12` raros, **`6` épicos** abiertos (*Guantes del Artífice*, *Capa del Caminante Nocturno*, *Botas de Paso Ligero* [`+6 AGI`], *Monóculo del Tasador Arcano*, *Anillo del Custodio Silente*, *Manto de la Segunda Aurora*) y **`2` legendarios** abiertos (*Llave del Umbral Dorado S* y *Sello del Arquitecto Estelar S*).
- **Pity de referencia vigente (`41` sellos sin consumir):** **`0/10` Épico · `0/30` Legendario · `21/100` Mítico** (reiniciados épico/legendario tras la tanda de Doravia y preservado el acumulado mítico hasta nueva tirada en Oriente).

---

## 2. Objetos Legendarios, Cofres Épicos y Estado de `INVENTORY IV`

### A. *Brazal del Primer Horizonte (Calidad S)* — **VENDIDO IRREVOCABLEMENTE**
- Vendido el **`14 de Doravia`** en la operación `HA-LEG-001` a **Casa Varel** por **`+7,000 O` brutos** (`-1,000 O` bono a Edric = **`+6,000 O` netos**) más **`4` inmuebles** (`5,300 O`). **No forma parte del inventario actual ni futuro.**

### B. `INVENTORY IV` (`104 casillas · 200 PI`) — **BLOQUEADO**
Tras el naufragio del *Viento de Jade* (`27 de Cosecha`), la interfaz de `INVENTORY IV` quedó **bloqueada e inaccesible** en Oriente (sin destruir lo que estaba dentro, pero prohibido abrirlo o extraer ítems por conveniencia narrativa):
- **6 Objetos Legendarios protegidos en Occidente (`V7.2` Secc. 17 & 49):**
  1. *Nexo de las Siete Sendas (S)* (sin vincular)
  2. *Núcleo de Evolución Dorado*
  3. *Sello de Afinidad Elemental*
  4. *Núcleo de Mareas Perennes*
  5. *Sello del Arquitecto Estelar (S)* (para Horizonte Arcano)
  6. *Llave del Umbral Dorado (S)* (para Horizonte Arcano)
- **Cofres e ítems épicos occidentales protegidos (`V7.2` Secc. 17):** **`5` cofres épicos cerrados**, **`1` cofre raro cerrado** y **`6` objetos épicos** protegidos (*Botas Paso Ligero `+6 AGI`*, *Capa Caminante Nocturno*, *Anillo Custodio Silente*, *Anillo Flujo de Maná*, *Lanza del Horizonte B+ / Chaleco B+ / Brazales A / Pulsera B* en estasis, más *Monóculo del Tasador Arcano* prestado a Edric, *Guantes del Artífice* y *Manto Segunda Aurora* para venta futura en Valgrand).

---

## 3. Reglas vigentes de Misiones y Recompensas (`V6.0 / V7.2+`)

1. **Misiones fijas y `Gamer's Growth`:** Las recompensas fijas en EXP de misiones diarias/semanales/mensuales/contratos **no** se multiplican por `×4`; el multiplicador `×4` aplica exclusivamente a EXP de combate elegible de Take (`40 %` de la base para compañeros vinculados a `30 m`, `25 %` contractual elegible).
2. **Prohibición de duplicidad (`Antifrustración`):** Ningún contrato o misión completada (`C-071`, `B-033`, `VB-048`, `B-067`, `A-03`, `HK-086`, `HK-115`, `HK-123`, `HK-126`) puede volver a cobrarse. **`MJ-021`** (`26 Ventisca`) tiene campo completado pero sus **`28 O`** contractuales y **`54.4 O`** de botín aún **no están cobrados** (la diaria de cacerías de ese día cerró en `4/5` sin `600 EXP`). **`MJ-024`** (`52 O`) está recién propuesto y sin aceptar.

---

<!-- Procedencia: 04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md -->
# Profesiones, Diseño, Empresa y Cadenas Productivas — Año 1

**Corte rector:** **28 de Ventisca, Año 1 · 17:54.**

---

## 1. Empresas y Líneas Productivas Activas

### A. *Horizonte Arcano Occidental* (Valgrand — dirigida por Edric Marlowe y Daven)
- **Actividades:** Tasaciones prioritarias (`Tasación VIII 49.6 %` de Edric), compraventa de piezas tasadas, restauración inmobiliaria (`8` inmuebles por `9,645 O`, `67 O/mes` rentas brutas de 6 alquilados; `Residencia del Olmo` reservada; *El Rincón de Sabina* sin renta), y **Casa de Empeños (`6/7`, inspección definitiva aprobada el 28 Ventisca, aún sin apertura ni venta de protegidos)**.
- **Sociedad gastronómica — *El Rincón de Sabina*:** Local `92 m²` (`70 % Sabina / 30 % Take`), `5` empleados, utilidad histórica `1,200 O`, expansión `7/10` evaluando 2.ª sucursal.
- **Cadena occidental de Cernova:** *Carrito Sanguchero Modular* + *Plancha Arcana I* (*Salchicha de Jabalí con Rocío Arcano I*, `SJ-ARC-02` con `+1 Vigor 20m / +1 PER 6m`); *Nodo Agrícola 003* y oficios textiles (`Sastrería Arcana I 48 %`, `Sastrería II 50.6 %`, `Costura III 58.4 %`, `Hilado II 10.0 %`, `Peletería I 58.2 %`).

### B. *Horizonte Arcano Oriental* y Complejo *Horizonte de Jade* (`T003`, Hoshikawa)
- **Propiedad física:** Terreno `T003` (`1,500 m²`, `84.46 O` coste, `255.46 O` inv. inicial, `348 O` valor). *Casa de Kaito* y *Residencia Noctis* se mantienen contablemente separadas del patrimonio propio de Take.
- **Contratos cerrados:** `SR-001` (*Residencia Shirogane*, `210 O`), `HA-002` (*Casa de los Discípulos*), `HA-003` (`38 O`), `HA-004` (`24 O`), `HA-005` (`65 O`), `HA-006` (`6 O` honorarios), `HA-007` (*Residencia Noctis*, `65 O`).
- **Obra principal abierta — `HA-008` (*Jardín Alquímico del Loto*, Casa Shirogane):** Contrato firmado el `23 de Ventisca` por **`368 O`** (`2,400 m²`). Adelanto del 65 % (**`239.2 O`**) custodiado en cuenta separada de obra (`L128798`, inicio al volver Take de las Montañas de Jade; saldo restante `128.8 O`).
- **Prospectos en estudio:** **`HA-009`** (*Residencia Ishida*) y **`HA-010`** (*Centro de Investigación Marina Aozora*, con Kaito y Mizuki).
- **Gestión delegada (`HA-ADM-001` / `HA-RH-001` / `HA-AGR-001` / `HA-ALQ-006` / `HA-INT-002`):** **Vespera Noctis** (`18 O/mes`, fondo operativo **`22.92 O`** al 27 Ventisca; siguiente evaluación el `15 de Noctalia`).

---

## 2. Alquimia, *My Home Designer*, *Nimbus 2000* y *Beast Balls*

1. **Alquimia Marcial (`VI 58.6 %`) y Píldoras Silvestres (`A / S / SS`):** Producción masiva de píldoras de cultivo con hierbas comunes de `Herbarium` (40 propiedades), manteniendo la búsqueda de calidad `SSS (100 %)` (`récord Take: 99.93 % SS`). Cultivo propio en *Horizonte de Jade* (`400 m²` + invernadero `80 m²`, cosecha `2/3`).
2. **`My Home Designer V (0/10)` (`MHD-V-A..G`):** Evoluciona exclusivamente superando **`10` desafíos únicos por rango** (nunca por EXP). Edric alcanza `MHD VI (4/10)`; Kaito `MHD II (8/10)`.
3. **Proyecto *Nimbus 2000* (`5/8` al 28 Ventisca):** Escoba experimental encantada por **Vespera Noctis** y **Daichi Mori**: elevación inicial validada (`0.28 m`, `26 s`, `8 MP + 0.6 MP/s`) y prueba de carga de **`15 kg`** superada el `28 de Ventisca` (vuelo con jinete pendiente).
4. ***Beast Ball Factory* (`Beast Ball System 9/10`):** Kaito validó el protocolo reproducible de fabricación básica en el Santuario de las Nubes (`3.6 O` propios por `3` esferas libres: `BB-004, BB-005, BB-006`).
5. ***Evolution Stones* (`ES-AIR-001`):** Prototipo aéreo experimental construido el `28 de Ventisca` con insumos de Eiji Nakamura; estabilidad medida de **`94.2 %`** frente al objetivo mínimo del **`97.0 %`**, reservado sin consumir para `B006 Sōryū`.

---

<!-- Procedencia: 04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md -->
# Registro Maestro de Habilidades — Barrido Acumulativo (Albor → 28 de Ventisca)

**Corte rector:** **28 de Ventisca, Año 1 · 17:54.**  
**Regla autoral aplicada (mandato de Max):** Cada habilidad conserva su rango y porcentaje máximo alcanzado en cualquier mes desde Albor; si una transcripción posterior omitió avances o mostró un rango/porcentaje regresivo, se restaura el techo previo y se le suma cada `+X %` / `+X pp` demostrado con posterioridad (ascendiendo de rango cada `100 %`, hasta `X MAX`). Cada entrada queda cerrada con **una cifra única definitiva**.

---

## 1. Pasivas e Interfaz de Sistema (Take)

| Habilidad | Base `9 Est.` | Último impreso en fuente | **Total Consolidado** | Trazabilidad / Regresiones corregidas |
|---|---:|---:|---:|---|
| `Gamer's Body` | `MAX` | `MAX` (`12_CO1:L129908`) | **`MAX`** | Sin cambios. |
| `Gamer's Mind` | `MAX` | `MAX` (`12_CO1:L129908`) | **`MAX`** | Sin cambios. |
| `Gamer's Growth` | `×3 / ×2` | `×4 combate / ×3 hab.` (`12_CO1:L129908`) | **`Activa (×4 / ×3)`** | Ascendió el `30 de Estival` (`26 de estival.md` L21532–21540). |
| `Gamer's Party Growth` | `I · 25 %` | `40 % criat. / 25 % misión` (`L109162`) | **`I (40 % / 25 %)`** | Validado `MJ-021` (`12_CO1:L126199`). |
| `INVENTORY` | `IV (104 cas.)` | `IV (104 cas., 200 PI, bloqueado)` | **`IV (Bloqueado)`** | Inaccesible tras naufragio (`27 de Cosecha`). |
| `Observe` | `VII 40 %` | `X MAX` (`L129906`) | **`X MAX`** | Evolucionó a `X` en Doravia (`11_E26:L55536`). |
| `Tasación` | `V 81 %` | `X MAX` (`L129906`) | **`X MAX`** | Alcanzó `X` el `6 Vent.` (`12_CO1:L81177`). |
| `Maestro` | `III 69 %` | `X MAX` (`L129906`) | **`X MAX`** | Alcanzó `X` el `11 Vent.` (`12_CO1:L92865`). |
| `Circulación de KI` | — | `X MAX` (`L129906`) | **`X MAX`** | Alcanzada el `31 de Ámbar` (`12_CO1:L72450+`). |
| `Cultivo Interno` | — | `X MAX` (`L129906`) | **`X MAX`** | Alcanzada el `12 de Ventisca`. |
| `Ki Sensing` | — | `X MAX` (`L129906`) | **`X MAX`** | Alcanzada el `18 de Ventisca`. |
| `Botín por Disolución` | `I 84 %` | `III 48.6 %` (`L126235`) | **`III 82.9 %`** | Llegó a `II 44.3 %` (`11_E26:L41099`), sumó deltas previos y `+138.6 pp` posteriores. |
| `Meditación` | `IV 89 %` | `V 45.5 %` (`L37322`) | **`VII 26.4 %`** | Llegó a `V 39.8 %` (`11_E26:L41099`), más `+38.4 pp` y `+148.2 pp` (`L37982–59012`). |
| `Estudiar` | `I 77 %` | `+45.6 pp` post-naufragio (`L37381`) | **`VI 25.8 %`** | Alcanzó `III 17.1 %` (`11_E26:L61964`), `+114.3 pp` y `+194.4 pp` después. |
| `Control de Riesgo` | *Omitida* | `III 61.0 %` (`11_E26:L25314`) | **`III 65.0 %`** | `III 63 %` (`05_FLO:L41304`) + `+2.0 pp` (`L43978`). |
| `Enlace Táctico` | `I 41 %` | `I 41.0 %` (`L107421`) | **`I 41.0 %`** | Conservada tras `11_E26:L18904`. |
| `Mensajería de PARTY` | `I 32 %` | `I 32.0 %` (`L107425`) | **`I 32.0 %`** | Conservada tras `11_E26:L18905`. |

---

## 2. Artes Marciales Orientales, Vuelo, Dragón Celeste y Maldiciones (Take)

| Habilidad | Último impreso (`28 Vent.`) | **Total Consolidado** | Trazabilidad |
|---|---:|---:|---|
| **`Estilo del Dragón Celeste`** | **`I 18.6 %`** (`L129365`) | **`I 18.6 %`** | Fundado el `28 de Ventisca` (`F2-DC1..3`). |
| `Bukūjutsu` | **`VII 11.6 %`** (`L128450`) | **`VII 11.6 %`** | V `63.5 %` → VI `85.6 % → 97.8 %` → VII (`27 Vent.`). |
| `Kaio-ken de KI` | **`III 14.8 %`** (`L128675`) | **`III 14.8 %`** | II `79.4 % → 92.6 %` → III `2.2 % → 14.8 %`. |
| `Kamehameha de KI` | **`III 18.2 %`** (`L126232`) | **`III 18.2 %`** | II `71.0 % → 95.6 %` → III `9.8 % → 18.2 %`. |
| `Rasengan de KI` | **`II 74.6 %`** (`L126233`) | **`II 74.6 %`** | II `35.6 %` (`19 Vent.`) → `74.6 %` (`26 Vent.`). |
| `Refuerzo Marcial Interno` | **`IV 76.2 %`** (`L126234`) | **`IV 76.2 %`** | IV `33.6 %` (`19 Vent.`) → `76.2 %` (`26 Vent.`). |
| `Esfera de KI` | **`III 65.8 %`** (`L120900`) | **`III 65.8 %`** | III `52.6 %` → `65.8 %`. |
| `Ráfaga de KI` | **`I 72.6 %`** (`L120904`) | **`I 72.6 %`** | I `58.2 %` → `72.6 %`. |
| `Canalización Dual Aérea` | **`I 53.4 %`** (`L120906`) | **`I 53.4 %`** | I `47.4 %` → `53.4 %`. |
| `Supresión del KI` | **`I 66.6 %`** (`L120908`) | **`I 66.6 %`** | Consolidado en V7.2. |
| `Circulación en Movimiento` (`F2-K2-M`) | **`I 58.4 %`** (`L128588`) | **`I 58.4 %`** | Desbloqueada `27 Vent.` (`8.4 % → 32.8 % → 58.4 %`). |
| `Circulación Celeste` (`F2-K13`) | **`I 43.8 %`** (`L128589`) | **`I 43.8 %`** | Técnica derivada (`27 Vent.`, `12.6 % → 43.8 %`). |
| `Magia de Maldiciones` | **`I 37.8 %`** (`L120910`) | **`I 37.8 %`** | I `18.6 %` (`19 Vent.`) → `37.8 %` (`24 Vent.`). |
| `Maldición de Lentitud Menor` | `I` (`L107809`) | **`I`** | Validada en cristal (`17 Vent.`). |
| `Kaio-ken de Maná` | `I 6.9 %` (`L107781`) | **`I 6.9 %`** | Conservada desde Occidente/V7.2. |

---

## 3. Lanza, Movilidad, Magia Arcana y Viento Occidentales (Barrido Albor→Ventisca)

| Habilidad | Base `9 Est.` | Último impreso | **Total Consolidado** | Trazabilidad consolidada |
|---|---:|---:|---:|---|
| `Manejo de Lanza` | `III 68 %` | `IV 40.0 %` (`L37250`) | **`V 25.0 %`** | `IV 17 %` + `+17.4` (`11_E26`) + `+90.6 pp` (`12_CO1`). |
| `Danza de las Tres Distancias` | `I 63 %` | `II 21.8 %` (`L37251`) | **`II 49.7 %`** | `II 17 %` + `+2.4 + 12.9 + 17.4 pp` acumulados. |
| `Estocada del Cometa` | `I 51 %` | `+9.6 pp` (`L37252`) | **`I 95.7 %`** | `I 51 %` + `+7.5` (`L6379–11991`) + `+27.6 + 9.6 pp`. |
| `Barrido de Retorno` | `I 42 %` | `+17.4 pp` (`L37254`) | **`I 61.4 %`** | `I 44 %` (`08_E09:L1048`) + `+17.4 pp` en `12_CO1`. |
| `Cometa Resonante` *(combo)* | Combo | `+1.8 pp` (`L7480`) | **`Activa (+1.8 pp)`** | Registro de combo integrado. |
| `Cometa Descendente` *(combo)* | — | `Registrada` (`L11613`) | **`Activa`** | Salto Impulsado + Estocada del Cometa (`26 MP`). |
| `Refuerzo Corporal` | `II 85 %` | `III 31.6 %` (`L37255`) | **`III 53.5 %`** | Subió a `III 0 %` (`08_E09`) + `+43.5 pp` (`11_E26`+`12_CO1`) y base previa. |
| `Anillo Impulsor` | `II 84 %` | `III 27.6 %` (`L37256`) | **`III 49.9 %`** | `III 19 %` + `+6.3 + 22.2 + 2.4 pp`. |
| `Salto Impulsado` | `I 75 %` | `II 7.0 %` (`L37257`) | **`II 41.0 %`** | `II 11 %` + `+17.7 + 8.7 + 3.6 pp`. |
| `Patada Impulsada` | `I 42 %` | `+1.8 pp` (`L37258`) | **`I 47.8 %`** | `I 46 %` (`08_E09:L1051`) + `+1.8 pp` (`12_CO1:L32472`). |
| `Canalización en Movimiento` | `II 68 %` | `+10.8 pp` (`L37261`) | **`III 43.6 %`** | `II 86.9 %` (`11_E26:L46231`) + `+21.9 + 34.8 pp`. |
| `Paso Silente` | `I 43 %` | `I 43.9 %` (`11_E26`) | **`I 51.7 %`** | `I 49 %` (`08_E09`) + `+0.9 + 1.8 pp`. |
| `Skywalk` | — | `I 58.2 %` (`L40456`) | **`I 58.2 %`** | Creada en `A-03` (`5 Cosecha`, `13.5 % → 58.2 %`). |
| `Descarga Arcana / Cañón Arcano` | `I 31 %` | `II 46.2 %` (`L37310`) | **`II 72.0 %`** | `II 49.8 %` (`11_E26`) + `+22.2 pp` en `12_CO1`. |
| `Doble Matriz` | `I 29 %` | `I 88.6 %` (`L37309`) | **`III 11.5 %`** | `II 8 %` (`10_E25`) + `+3.9 + 18.0 + 81.6 pp`. |
| `Shuriken Arcano` | `II 70 %` | `II 76 %` (`09_E14`) | **`III 5.4 %`** | `II 85 %` + `+0.6` (`11_E26`) + `+19.8 pp` (`12_CO1`). |
| `Shuriken Eólico` *(variante)* | `+13 pp` | `+0.9 pp` (`L6375`) | **`I 18.5 %`** | `13 + 4 + 0.6 + 0.9 pp`. |
| `Espiral de Maná` | `III 68 %` | `III 68.0 %` (`L37305`) | **`III 68.9 %`** | `III 68 %` + `+0.9 pp` (`11_E26:L99869`). |
| `Ancla de Espiral` | `I 27 %` | `+2.1 pp` (`L37306`) | **`I 30.6 %`** | `27 % + 1.5 + 2.1 pp` (`12_CO1`). |
| `Brisa Dirigida` | `I 73 %` | `I 85.0 %` (`L37313`) | **`I 97.9 %`** | `I 91 %` (`10_E25`) + `+3.9 + 3.0 pp`. |
| `Imbuición Eólica` | `I 62 %` | `I 20.0 %` (`L37314`) | **`I 72.2 %`** | Recuperado techo `I 72.2 %` (`11_E26:L37344`). |
| `Corrientes Gemelas` | `I 20 %` | `I 20.9 %` | **`I 25.1 %`** | `20 % + 0.9 + 1.8 + 2.4 pp`. |
| `Luz de Aprendiz` | `I 24 %` | `I 34.0 %` (`08_E09`) | **`I 34.0 %`** | Conservada desde `08_E09`. |
| `Deflexión Eólica` | — | `I 18.0 %` (`L37319`) | **`I 18.0 %`** | Desbloqueada en `12_CO1:L7909`. |
| `Misiles Eólicos` | — | `I 0.0 %` (`10_E25`) | **`I 0.0 %`** | Desbloqueada en `10_E25:L11638`. |

---

## 4. Oficios, Alquimia, Gestión y Diseño (Take)

| Habilidad | Base `9 Est.` | Último impreso | **Total Consolidado** | Trazabilidad |
|---|---:|---:|---:|---|
| `Alquimia` *(occidental)* | `VI 84 %` | `VII 2.0 %` (`L37378`) | **`VIII 48.2 %`** | `VII 3 %` (`08_E09`) + `+145.2 pp` en `12_CO1` (`L24427–63459`). |
| `Alquimia Marcial` | — | **`VI 58.6 %`** (`L121353`) | **`VI 58.6 %`** | Rama Nie Li desbloqueada en `12_CO1:L49335`. |
| `Paladar Alquímico` | `IV 33 %` | **`VIII 23.6 %`** (`L121355`) | **`VIII 42.4 %`** | `VIII 23.6 %` + `18.8 pp` de regresión verificada pre-`L37379`. |
| `Encantamiento` | `IV 42 %` | `IV 50.8 %` (`L37380`) | **`V 13.2 %`** | Evolucionó a `V 0.0 %` (`26 de estival.md:L62658`) + `+13.2 pp`. |
| `Cocina` | `II 46 %` | `II 67.0 %` (`L37406`) | **`II 89.5 %`** | `II 58 %` (`08_E09`) + `+3.0` (`11_E26`) + `+28.5 pp` (`12_CO1`). |
| `Minería` | `I 29 %` | `II 0.0 %` (`L37407`) | **`II 20.0 %`** | `II 0.0 %` (`L69813`) + `+20.0 pp` de `07_ES1`. |
| `Agricultura` | `I 24 %` | `I 24.0 %` (`L37408`) | **`I 33.9 %`** | `I 33 %` (`08_E09`) + `+0.9 pp` (`11_E26`). |
| `Hilado` | `I 94 %` | `I 94.0 %` (`L37394`) | **`II 10.0 %`** | Evolucionó a `II 10 %` en `08_E09:L20230`. |
| `Sastrería` | `II 44 %` | `II 47.6 %` (`L37392`) | **`II 50.6 %`** | `II 44 % + 3.0 + 3.6 pp`. |
| `Costura` | `III 50 %` | `III 54.8 %` (`L37393`) | **`III 58.4 %`** | `III 50 % + 3.6 + 4.8 pp`. |
| `Peletería` | `I 33 %` | `I 33.0 %` (`L37398`) | **`I 58.2 %`** | `I 33 % + 2.4 + 22.8 pp`. |
| `Sastrería Arcana / Doble Urdimbre / Puntadas` | `48 / 45 / 34 / 30 %` | Conservadas (`L37391..397`) | **`I 48 / 45 / 34 / 30 %`** | Sin cambios adicionales. |
| `My Home Designer` | — | **`V 0/10`** (`L129916`) | **`V (0/10)`** | Evoluciona por `10` desafíos únicos por rango. |
| `Gestión Empresarial` | — | `III 39.6 %` (`L120918`) | **`III 42.0 %`** | `III 42.0 %` consolidado el `26 Vent.` |

- **Secundarias consolidadas de `12_CO1` (partiendo de bases previas de `40 %` / rango I):** `Investigación I 87.1 %` (`+47.1 pp`), `Negociación I 59.8 %` (`+19.8 pp`), `Artesanía I 61.6 %` (`+21.6 pp`), `Recolección I 59.8 %` (`+19.8 pp`), `Cartografía I 44.2 %` (`+4.2 pp`), `Botánica I 44.8 %` (`+4.8 pp`), `Administración I 40.0 %`.

---

## 5. Resumen de Compañeros y `SYSTEM PATCH` (`28 de Ventisca`)

- **Kaito (`Nv. 62`):** **`Cultivo Interno X MAX`**, `Circulación IX (75.8 %)`, `Ki Sensing IV (14.6 %)`, `Bukūjutsu III (36.2 %)`, `Circulación en Movimiento I (28.6 %)`, `Cultivo Espiritual de Bestias I (38.4 %)`, `Gestión Evolutiva I (86.8 %)`, `Beast Link Artifact II (28.6 %)`, `Mando Celestial II (17.4 %)`, `Beast Tamer V (2/10 hacia VI)`, `MHD II (8/10)`, `Alquimia I (24.6 %)`, `Alquimia Marcial I (15.6 %)`, `Botánica I (97.4 %)`.
- **Akari Ryūsen (`Nv. 74`):** `Bukūjutsu III (94.8 %)`, `Espada Aérea II (11.6 %)`, `Corte Corriente Celeste I (66.8 %)`, `Circulación en Movimiento I (31.8 %)`, `Espada Oriental VIII`, `Circulación VII`, `Refuerzo Marcial VII`, `Respiración del Dragón VI`, `Paso Relámpago VI`, `Corte de KI VI`, `Percepción V`, `Combate Desarmado V`.
- **Sōgen Takahashi (`Nv. 91`, Jade):** `Bukūjutsu II (8.2 %)`, `Respiración de las Nubes IX`, `Desplazamiento Celeste IX`, `Circulación IX`, `Cultivo Interno VIII`, `Percepción Energética VIII`, `Circulación en Movimiento VIII`, `Maestro Marcial VIII`.
- **Vespera Noctis (`Nv. 54`):** `Encantamiento Oscuro V (64.8 %)`, `Investigación Arcana VIII (1.2 %)`, `Circulación III (6.2 %)`, `Cultivo Interno II (24.2 %)`, `Percepción del KI II (4.8 %)`, `Bukūjutsu II (3.6 %)`, `Magia de Maldiciones VIII (42.6 %)`, `Manipulación Maná Oscuro VII (68.4 %)`, `Rituales Arcanos VII (34.6 %)`.
- **PARTY Occidental (`SYSTEM PATCH 27–28 Ventisca`):**
  - **Gareth (`Nv. 49`):** `Escudo VI (72.4 %)`, `Espada V (48.6 %)`, `Guardia Pulsante V (92.4 %)`, `Refuerzo Defensivo VI (34.8 %)`, `Muro de Vanguardia IV (56.8 %)`, `Resistencia Física VI (62.8 %)`, `Provocación V (76.2 %)`, `Liderazgo Táctico V (56.4 %)`, `Protección V (87.2 %)`.
  - **Megan (`Nv. 48`):** `Arco VI (91.4 %)`, `Magia Eólica VI (48.2 %)`, `Salto Eólico V (76.8 %)`, `Disparo Tras Movimiento VI (38.4 %)`, `Wind Skywalk IV (60.8 %)`, `Precisión VI (62.4 %)`, `Disparo Múltiple V (74.6 %)`, `Reconocimiento V (58.2 %)`, `Canalización en Movimiento IV (82.6 %)`.
  - **Rhys (`Nv. 47`):** `Espada VI (68.4 %)`, `Magia de Luz VI (51.8 %)`, `Espada de Luz V (96.2 %)`, `Disparo Doble V (74.2 %)`, `Triple Proyectil Luminoso IV (96.6 %)`, `Canalización Maná V (62.8 %)`, `Combate Media Distancia V (56.4 %)`, `Canalización en Movimiento IV (78.6 %)`, `Doble Matriz III (42.8 %)`.
  - **Ana (`Nv. 48`):** `Curación VI (92.8 %)`, `Magia Acuática VI (72.8 %)`, `Bastón V (78.6 %)`, `Paso de Marea VI (4.6 %)`, `Barrena V (62.4 %)`, `Aqua Skywalk IV (52.4 %)`, `Barrera Acuática V (83.6 %)`, `Canalización en Movimiento V (46.8 %)`, `Diagnóstico Médico V (74.2 %)`, `Curación de Combate VI (38.6 %)`.
  - **Combinadas:** `Barrera de Corrientes Gemelas IV (11.6 %)`, `Fortaleza Restauradora II (67.4 %)`, `Lluvia Luminosa Eólica III (48.2 %)`, `Asalto de Vanguardia II (76.8 %)`, `Formación de los Cuatro Horizontes III (66.2 %)`.
