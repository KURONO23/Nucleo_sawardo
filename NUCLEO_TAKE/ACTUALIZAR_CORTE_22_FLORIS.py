# -*- coding: utf-8 -*-
"""Script consolidado de actualización del Núcleo Take al corte 22 de Floris, Año 1 · 22:15."""

"""Paso 2: Actualización íntegra del núcleo principal NUCLEO_TAKE al corte 22 de Floris, Año 1, 22:15."""
from pathlib import Path
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"c:\Users\Max\Documents\Codex\Nucleo_sawardo\NUCLEO_TAKE")

def read(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig")

def write(p: Path, s: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.strip() + "\n", encoding="utf-8")

def prepend_history(relative: str, current: str) -> None:
    p = ROOT / relative
    old = read(p)
    marker = "\n## Registro anterior preservado — NO es el presente\n"
    if marker in old:
        # Conservamos íntegro todo el bloque anterior debajo del marcador
        write(p, current.strip() + "\n" + marker + "\n" + old.strip())
    else:
        write(p, current.strip() + "\n" + marker + "\n" + old.strip())

def append_section(relative: str, heading: str, body: str) -> None:
    p = ROOT / relative
    old = read(p)
    if heading in old:
        old = old.split(heading)[0].rstrip()
    write(p, old + "\n\n" + heading + "\n\n" + body.strip())

def main():
    # -------------------------------------------------------------------------
    # 1. CIERRE MENSUAL DE LLUVIA (05_CONTINUIDAD/CIERRE_MENSUAL_LLUVIA_A1.md)
    # -------------------------------------------------------------------------
    cierre_lluvia = """# Cierre Mensual Oficial — Mes 4: Lluvia (Días 1–30, Año 1)

**Continuidad:** `TAKE_GAMER_A1`  
**Corte de cierre mensual:** `30 de Lluvia, Año 1 · 22:05` (habitación de Take en Vălgrad; mes de 30 días completado).  
**Fuente mensual consolidada:** `00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` (integra `LLUVIA_01_A_27_AÑO_1.md`, `00_FUENTES/isekai the gamer, 27 de lluvia.md` `L1–17883` y `00_FUENTES/ISEKAI THE GAMER 29 de LLuvia año 1.md` `L1–8996`).

## 1. Síntesis del mes de Lluvia (días 1–30)

1. **Días 1–12 de Lluvia (Cernova → Vălgrad):** consolidación de oficios, contratos y viaje desde Cernova a Vălgrad dejando a Ana, Doru e Ilinca («Los Maestros de la Salchipapa») operando fuera de cámara en Cernova.
2. **Días 13–26 de Lluvia (Vălgrad y expedición):** torneo de póker y juegos en *Las Cuatro Llaves* (mano del 13 de Lluvia contra Soren, primera salida con Sabina), estudio de alquimia y encantamiento, expedición de cinco días a las canteras (`Lagarto de ceniza`, `Escarabajo pétreo`), contrato `E-228` (`Flor Argéntea`) y solicitud formal de ascenso a Rango D.
3. **Días 27–28 de Lluvia:** desarrollo del *Sour de Vălgrad* (prototipo 02 grado A) y papas fritas con Mihai; paseo junto al canal y primer beso correspondido con Rada (`56 → 61/100`); velada en *Las Cuatro Llaves* (`+425 C` netos) y dos besos con Sabina (`74 → 77/100`); contratos `E-231` y `E-232`; estreno del gacha *Tesoros del Destino* (11 tiradas totales: `Núcleo de Evolución Dorado` Legendario, `Cristal de Enfoque Azul`, `Pulsera de Circulación Arcana B`, `Píldora de Potencial` consumida en `AGI +1`); fijación de `VOL = 16` y conciliación de 45 habilidades.
4. **Día 29 de Lluvia (`F1 L329–6097`):** fijación de la escala monetaria (`1 C = S/ 0,08`, `1 P = 100 C = S/ 8,00`, `1 O = 1.000 C = S/ 80,00`); consulta de tasación del `Núcleo de Evolución Dorado` con Iosif (`50–80 O`) y Vera (`100+ O` certificado); práctica matinal de lanza y viento; **segunda cita completa con Sabina** (*La Copa de Cobre* con demostración de monedas y *flair* de botellas, baile lento en el salón de música del Mercado Viejo, cena en *La Mesa del Olmo* por `-390 C` y abrazo en la plaza de la fuente, subiendo **`Sabina 77 → 80/100`**).
5. **Día 30 de Lluvia (`F1 L6100–8996`):** inauguración del servicio independiente **«El Tasador de Vălgrad»** (primera clienta Mara, `+60 C`); venta parcial de consumibles del gacha a la boticaria Lidia (`+540 C`); confirmación de Rada de que el expediente `E → D` pasó a evaluación final; expedición y cobro de tres contratos gremiales (`E-234` ratas de musgo `+260 C`, `E-235` jabalí de crin negra `+380 C`, `E-236` escarabajos cristalinos `+420 C`; total `+1.060 C` + `+24 C` de drops); entrenamiento nocturno y cierre del mes a las `22:05`.

## 2. Balance certificado al cierre del 30 de Lluvia (`22:05`)

| Parámetro | Valor en panel (`30 Lluvia 22:05`) | Valor conciliado tras liquidar diarias (`2 Floris`) |
|---|---|---|
| **Nivel / Rango gremial** | Nivel 15 / Rango E (ascenso D en evaluación final) | **Nivel 16** / Rango E |
| **EXP** | `1.551` (+3 diarias pendientes de fórmula) | **`571 / 1.550 EXP`** (`1.551 + 420 diarias − 1.400 umbral NV.15`) |
| **HP / MP** | `204 / 251 HP` · `0 / 145 MP` (tras práctica nocturna) | `262 HP máx.` · `156 MP máx.` (con regla `+11/+11`) |
| **Atributos** | `FUE 16 · VIT 19 · AGI 19 · INT 24 · PER 23 · SUE 18 · VOL 16` | `FUE 17 · VIT 20 · AGI 21 · INT 25 · PER 24 · SUE 19 · VOL 17` (+1 libre) |
| **Dinero líquido** | **`5.426 C` (`5 oros, 4 platas, 26 cobres`)** | **`5.426 C` (`5 O, 4 P, 26 C`)** |
| **INVENTORY** | `II · 20/100 PI` (64 casillas) | `II · 20/100 PI` |
| **Afinidades** | **Sabina `80/100`** · **Rada `61/100`** · Ana `99` · Ilinca `80` · Doru `78` · Gwen `74` | Ídem |

## 3. Contabilidad monetaria de los días 29–30 de Lluvia

| Fecha | Concepto | Delta (C) | Saldo (C) |
|---|---|---:|---:|
| 28 Lluvia · 22:35 | Saldo al corte previo | — | 4.454 |
| 29 Lluvia · 12:25 | Almuerzo cerca del gremio | −22 | 4.432 |
| 29 Lluvia · 19:15 | Cena para dos con Sabina en *La Mesa del Olmo* (3P 90C) | −390 | 4.042 |
| 30 Lluvia · 07:35 | Desayuno completo con infusión (1P 20C) | −120 | 3.922 |
| 30 Lluvia · 11:30 | Primer servicio de tasación a Mara | +60 | 3.982 |
| 30 Lluvia · 12:10 | Venta parcial de consumibles a la boticaria Lidia | +540 | 4.522 |
| 30 Lluvia · 15:40–17:35 | Drops monetarios de ratas (+13 C) y escarabajos (+11 C) | +24 | 4.546 |
| 30 Lluvia · 18:40 | Cobro de contratos `E-234` (260), `E-235` (380) y `E-236` (420) | +1.060 | 5.606 |
| 30 Lluvia · 19:25 | Cena abundante tras expedición (1P 80C) | −180 | **5.426** |

## 4. Hilos abiertos que pasan a Floris

1. Evaluación final del ascenso a **Rango D** en el Gremio de Vălgrad.
2. Misión mensual de Floris (`Maestro del Bestiario E`: llevar las 9 especies regionales de rango E a grado S) y semanal `El cazador integral`.
3. Invitación formal pendiente a **Rada Mirescu** para ir a bailar al Mercado Viejo; tercera cita con **Sabina** (invitada por ella) y su meta de abrir un café.
4. Desarrollo comercial propio en Vălgrad y aprovechamiento culinario/artesanal de la caza de jabalí.
"""
    write(ROOT / "05_CONTINUIDAD/CIERRE_MENSUAL_LLUVIA_A1.md", cierre_lluvia)

    # -------------------------------------------------------------------------
    # 2. CONCILIACIÓN DEL CORTE 22 DE FLORIS (05_CONTINUIDAD/CONCILIACION_22_FLORIS_A1.md)
    # -------------------------------------------------------------------------
    conciliacion_22_floris = """# Conciliación vigente — 22 de Floris, Año 1, 22:15

**Continuidad:** `TAKE_GAMER_A1`  
**Corte rector único:** `22 de Floris, Año 1 · 22:15` — Habitación de Take en Vălgrad. **Take sigue DESPIERTO** tras completar el entrenamiento mágico nocturno y la meditación nocturna; aún no ha dormido ni ha comenzado el 23 de Floris.  
**Fuentes integradas:** `00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` y `00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md` (procedentes de `00_FUENTES/ISEKAI THE GAMER 29 de LLuvia año 1.md` `L1–21664` e `00_FUENTES/Isekai THE GAMER 29 de lluvia - 6 de Floris año1.md` `L1–19743`).

## 1. Estado mecánico y numérico conciliado al 22 de Floris, 22:15

| Registro | Valor vigente confirmado | Evidencia / Regla aplicada |
|---|---|---|
| **Fecha y hora** | **22 de Floris, Año 1 · 22:15** | Cap. 133 (`F2 L19598–19740`); Take despierto en su habitación |
| **Nivel y Rango Gremial** | **Nivel 25 · Rango D** | Ascenso oficial a Rango D entregado por Rada el 16 de Floris (`F2 L12201–12257`); ascenso a NV. 25 el 22 de Floris (`F2 L19399–19448`) |
| **EXP** | **`385 / 2.900 EXP`** (faltan `2.515 EXP` para NV. 26) | Tabla lineal oficial `+150 EXP/nivel` desde NV. 13 (`NV. 15 = 1.400 ... NV. 24 = 2.750, NV. 25 = 2.900`) |
| **HP / MP** | **`HP 350 / 361` · `MP 202 / 255`** | Fórmula base aprobada el 18 de Floris (`+11 HP y +11 MP` por nivel desde NV. 15 `251/145` → NV. 25 `361/255`) |
| **Atributos (NV. 25)** | **`FUE 26 · VIT 29 · AGI 32 · INT 39 · PER 38 · SUE 33 · VOL 27`** | `+1` general a los 7 atributos por nivel + `+1` específico por actividad + asignaciones de puntos libres (`+2 SUE` el 2 Floris, `+2 INT` el 6 Floris, `+3 SUE` el 18 Floris, `+2 AGI` el 20 Floris) |
| **Puntos libres** | **`1` punto libre sin asignar** | Obtenido al subir a Nivel 25 el 22 de Floris (`F2 L19441`) |
| **Dinero líquido** | **`5.334 cobres = 5 oros, 3 platas, 34 cobres`** (`≈ S/ 426,72`) | Escala: `1 C = S/ 0,08`, `1 P = 100 C = S/ 8,00`, `1 O = 1.000 C = S/ 80,00` (`F2 L19667–19673`) |
| **Pasivas de sistema** | `Gamer's Body MAX`, `Gamer's Mind MAX`, **`Gamer's Growth`** | `Gamer's Growth` (2 de Floris, `F1 L12621`): `EXP ×3` en actividades verificables y `Habilidades ×2` en práctica real; misiones y contratos mantienen recompensa fija sin remultiplicar |
| **INVENTORY** | **`III · ≥ 30/150 PI` (`80 casillas`, estasis activa)** | Evolucionó `II → III` el 3 de Floris (`F1 L13183`); 8 casillas ocupadas por los 4 módulos del Carrito Sanguchero y `Plancha Arcana I` |
| **Gacha y contenedores** | **`7 sellos gratuitos` · `5 paquetes de supervivencia cerrados` · `0 cofres cerrados`** | Pity tras 31 tiradas acumuladas: **Épico `3/10` · Legendario `4/30` · Mítico `21/100`** (`F2 L14780–14798`) |

## 2. Verificación de los 5 casos concretos del corte final

1. **Situación de las salchichas y autorización de venta:**
   - El 19 y 20 de Floris Take elaboró dos tandas de 20 salchichas de jabalí (Prototipos I y II = 40 unidades, usando `3,00 kg` de los `51,00 kg` de carne de jabalí del contrato `D-014` más `1,00 kg` de grasa comprada, sal, ajo, pimienta y tripas naturales). Degustó/ensayó 9 unidades (4 el día 19, 3 el día 20 y 2 el día 21 en la `Plancha Arcana I`).
   - Quedan en estasis de `INVENTORY III` **`31 salchichas experimentales de jabalí`** y **`48,00 kg` de carne de jabalí inspeccionada**.
   - **NO tienen autorización de venta al público todavía (`0` vendidas):** el inspector sanitario del mercado exigió completar la validación específica para embutidos de caza (trazabilidad del lote, conservación, control antiparasitario y protocolo de cocción uniforme). El 22 de Floris Take dejó listo el estudio económico preliminar: **costo estimado `18 C`**, **precio propuesto `30 C`**, **margen bruto `12 C`** por unidad (`F2 L19452–19509`). La carne de `Lagarto de ceniza` y `Lobo de niebla menor` quedó descartada como no apta para consumo humano.
2. **Pieles bajo custodia del curtidor:**
   - Las **2 pieles de jabalí de crin negra** obtenidas en `D-014` el 19 de Floris fueron limpiadas, descarnadas con los `Guantes de Desuello Reforzados B` y sumergidas en cubas de curtiente vegetal el 20 de Floris (`F2 L17100–17148`).
   - Al cierre del 22 de Floris (`F2 L19512–19570`), **siguen en tratamiento curtiente bajo custodia del taller del curtidor** (aún no son cuero terminado). Take dejó abocetados dos posibles artículos para fabricar cuando sequen: un **cinturón de herramientas** o un **brazal protector**.
3. **Contratos `D-015` y `D-016`:**
   - **`D-015 · El Paso de las Canteras`:** ejecutado, validado por Rada y cobrado el **21 de Floris** (`+6 platas [600 C]`, `+210 EXP`; permitió además subir al `Escarabajo pétreo` a Bestiario **S**).
   - **`D-016 · Vigilancia del Cauce Bajo`:** ejecutado (4 estaciones), validado por Rada y cobrado el **22 de Floris** (`+5 platas [500 C]`, `+185 EXP`; completó el objetivo `2/2` contratos D de la misión semanal).
4. **Avance semanal y misiones pendientes:**
   - **Diarias del 22 de Floris:** **3/3 completadas y cobradas** (`137 + 275 + 412 = +824 EXP`, 1 sello de gacha, 1 paquete de supervivencia y 1 cofre pequeño de oficio auto-abierto).
   - **Semanal `21–27 de Floris · El Maestro de los Oficios y la Caza`:** **Activa en `2/5` objetivos** (recompensa al completar los 5: `690 EXP + 3 sellos de gacha + 1 cofre raro`, **aún no cobrada**):
     1. *Maestría del Bestiario (1 nueva especie a S)*: **COMPLETADO** (`Escarabajo pétreo → S` el 21 de Floris).
     2. *Aventurero de rango D (2 contratos D nuevos validados)*: **COMPLETADO (`2/2`: `D-015` y `D-016`)**.
     3. *El Comerciante Innovador (validar salchichas y realizar jornada de ventas)*: **Pendiente**.
     4. *Del cuero al equipo (terminar curtido y fabricar 1 artículo con cuero propio)*: **Pendiente** (pieles en cubas).
     5. *Disciplina del Lancero Arcano (5 noches de entrenamiento mágico y meditación)*: **En progreso (`2/5` noches: 21 y 22 de Floris)**.
   - **Mensual de Floris (`Maestro del Bestiario E`):** su recompensa principal (`+775 EXP`, `+5 sellos`, `+1 cofre épico`, `+1 Píldora de Potencial`) **ya fue cobrada el 6 de Floris** (no volver a pagar), y el seguimiento de maestría regional va en **`5/9 especies en grado S`**:
     - **En S (`5/9`):** `Rata de musgo` (3 Floris), `Lagarto de ceniza` (13 Floris), `Escarabajo cristalino menor` (17 Floris), `Jabalí de crin negra` (20 Floris), `Escarabajo pétreo` (21 Floris).
     - **Pendientes de S (`4/9`):** `Serpiente de junco` (**B**), `Sapo de pedregal` (**B**), `Murciélago de veta` (**C**), `Lobo de niebla menor` (**C**).
5. **Qué sabe Rada de Take y estado de relaciones:**
   - **Rada Mirescu (`73/100`):** subió de `61` a `63` el 4 de Floris (invitación formal), a **`70/100`** el 6 de Floris en su primera cita de baile en el Mercado Viejo y paseo por el puente antiguo (donde compartió su sueño de escribir e ilustrar un libro sobre la historia y mapas de los barrios antiguos de Vălgrad y ofreció ir juntos a la biblioteca; **supera el umbral ≥70/100**), le entregó su ascenso a Rango D el 16 de Floris, subió a `71/100` el 19 de Floris (*«hoy estás muy bonita»*) y a **`73/100`** el 21 de Floris (pastelillos de miel y canela + *«Eres la chica más bonita del mundo»*). **Cortafuegos estricto:** Rada lo conoce **únicamente como «Take»**; **NO conoce el nombre «Jhonatan» ni la existencia de `THE GAMER`**.
   - **Sabina (`82/100`):** subió de `77` a **`80/100`** en su segunda cita del 29 de Lluvia (*La Copa de Cobre*, baile en el Mercado Viejo, cena en *La Mesa del Olmo*, acuerdo de que ella invita y elige la 3.ª cita, charla sobre Ana, Doru e Ilinca), a `81/100` el 15 de Floris (proyecto del carrito sanguchero; probó su hamburguesa el 16 de Floris) y a **`82/100`** el 20 de Floris (charla sobre salchichas y avances de sus ahorros/local familiar para su futura cafetería). **Cortafuegos estricto:** Sabina lo conoce como **«Jhonatan»** (y sabe que usa el alias «Take»), pero **desconoce por completo `THE GAMER`**.

## 3. Conciliación transparente de discrepancias menores de la transcripción

1. **Duplicado nominal de épicos en las tandas de gacha del 6 y 18 de Floris:** En la tanda de 10 sellos del 6 de Floris (`F1 L20935–21080`) salieron `Anillo de Flujo de Maná` y `Grimorio de Viento Avanzado`; en la tanda de 10 sellos del 18 de Floris (`F2 L14515–14798`) el narrador volvió a listar ambos nombres junto al legendario `Sello de Afinidad Elemental`, pero en el panel consolidado de inventario (`F2 L15010–15060` y `L19669`) contabilizó **1 unidad activa** de `Anillo de Flujo de Maná` (equipado en mano derecha) y **1 unidad** de `Grimorio de Viento Avanzado`. Se respeta el saldo operativo consolidado de **1 unidad activa de cada uno**, dejando constancia del evento duplicado por si el jugador decide auditar un segundo ejemplar.
2. **PI de `INVENTORY III`:** El 4 de Floris subió de `15/150` a `21/150 PI` (`F1 L14905`), pero el 5 de Floris el panel sumó `+9 PI` sobre `15` mostrando `24/150` (`F1 L17781`). La suma real al 5 de Floris era `30/150 PI`, más las operaciones válidas de los días 6–22 de Floris (`≥ 30/150 PI`, `80 casillas`).
3. **Desliz puntual de nombre en boca de Sabina (4 de Floris):** En `F1 L15693`, Sabina llamó «Take» a Jhonatan en una réplica; en `F2 L11970, L17536, L17570` se corrigió y ratificó que Sabina lo llama siempre **Jhonatan**.

## 4. Cinco opciones canónicas pendientes al reanudar (`22 de Floris, Año 1 · 22:15`)

1. **«¡Asignemos el punto libre y tiremos el gacha!»** — Invertir el punto de atributo, revisar garantías y decidir si usamos los siete sellos disponibles.
2. **«¡A por el sexto Bestiario S!»** — Organizar una expedición para subir serpiente de junco o sapo de pedregal, manteniendo F4 activo.
3. **«¡Terminemos la validación de las salchichas!»** — Cumplir los requisitos finales y realizar la jornada comercial que pide la misión semanal.
4. **«¡El cuero de jabalí y nuestro primer equipo propio!»** — Comprobar si las pieles ya completaron el curtido y fabricar el artículo semanal.
5. **«¡Plan maestro del 23 de Floris!»** — Meditación matutina, nuevas diarias, avance de la semanal, entrenamiento mágico y visita a Rada o Sabina.
"""
    write(ROOT / "05_CONTINUIDAD/CONCILIACION_22_FLORIS_A1.md", conciliacion_22_floris)

    # -------------------------------------------------------------------------
    # 3. CURRENT_STATE_TAKE.md, 00_LEER_PRIMERO_TAKE.md y README.md
    # -------------------------------------------------------------------------
    current_state = """# Current State — Take

## Corte rector único

**22 de Floris, Año 1, 22:15 — habitación de Take, Vălgrad. Take DESPIERTO.**

Continuidad `TAKE_GAMER_A1`: una sola secuencia cronológica por meses (Albor 1–31, Bruma 1–28, Verdalia 31, Lluvia 1–30 cerrado y Floris 1–22 en curso). Terminó el capítulo 133 tras validar el contrato `D-016`, revisar la validación sanitaria pendiente de las salchichas y el curtido de las 2 pieles de jabalí, ascender a **Nivel 25** y completar el entrenamiento mágico nocturno y la meditación nocturna (`2/5` noches de la semanal). Aún no ha dormido ni comenzado el 23 de Floris.

| Registro | Valor vigente |
|---|---|
| Nivel / rango gremial | **25 / D** (ascenso oficial a Rango D entregado por Rada el 16 de Floris) |
| EXP | **385 / 2.900** (faltan 2.515 EXP para NV. 26; curva lineal +150 EXP/nivel) |
| HP / MP | **350/361 · 202/255** (fórmula base +11 HP y +11 MP por nivel desde NV. 15) |
| FUE / VIT / AGI / INT / PER / SUE / VOL | **26 / 29 / 32 / 39 / 38 / 33 / 27** |
| Puntos libres | **1** (obtenido al subir a NV. 25 el 22 de Floris) |
| Dinero | **5.334 cobres = 5 oros, 3 platas, 34 cobres** (1 C = S/ 0,08; 1 P = 100 C; 1 O = 1.000 C) |
| INVENTORY | **III · ≥ 30/150 PI; 80 casillas** (estasis activa; 8 casillas ocupadas por el Carrito Sanguchero y Plancha Arcana I) |
| Observe / Alquimia / Tasación | **VI ≥ 18 % / V ≥ 75 % / V ≥ 48 %** |
| Encantamiento / Cocina / Procesamiento | **III 39 % / II ≥ 29 % / III 22 %** (más subtécnica **Paladar Alquímico II 32 %**) |
| Espiral / Shuriken / Canalización Mov. | **III ≥ 32 % / II ≥ 19 % / II ≥ 17 %** |
| Pasivas | **Gamer's Body MAX, Gamer's Mind MAX y Gamer's Growth** (EXP ×3 actividades, Habilidades ×2) |
| Gacha y contenedores | **7 sellos gratuitos · 5 paquetes de supervivencia cerrados · 0 cofres cerrados** (Pity: Épico 3/10, Legendario 4/30, Mítico 21/100) |

## Continuidad inmediata

- **Diarias del 22 de Floris:** 3/3 completadas y cobradas (`137 + 275 + 412 = +824 EXP`). Mañana al despertar se generan 3 nuevas diarias del 23 de Floris (5 % = 145 EXP, 10 % = 290 EXP, 15 % = 435 EXP sobre base 2.900).
- **Semanal `21–27 de Floris · El Maestro de los Oficios y la Caza`:** activa en **2/5 objetivos** (recompensa al completar los 5: `690 EXP + 3 sellos de gacha + 1 cofre raro`, **no cobrada**):
  1. *Maestría del Bestiario (1 nueva especie a S):* **COMPLETADO** (`Escarabajo pétreo → S` el 21 de Floris).
  2. *Aventurero de rango D (2 contratos D validados):* **COMPLETADO (`2/2`: `D-015` y `D-016` completados y cobrados)**.
  3. *El Comerciante Innovador (validar salchichas y realizar jornada de ventas):* **Pendiente**.
  4. *Del cuero al equipo (terminar curtido y fabricar 1 artículo con cuero propio):* **Pendiente**.
  5. *Disciplina del Lancero Arcano (5 noches de práctica mágica + meditación):* **En progreso (`2/5` noches: 21 y 22 de Floris)**.
- **Mensual `Maestro del Bestiario E`:** recompensa principal ya cobrada el 6 de Floris (no volver a pagar); seguimiento de maestría regional en **5/9 especies en grado S** (`Rata de musgo`, `Lagarto de ceniza`, `Escarabajo cristalino menor`, `Jabalí de crin negra`, `Escarabajo pétreo`). Faltan 4 especies para el 9/9 S: `Serpiente de junco` (B), `Sapo de pedregal` (B), `Murciélago de veta` (C) y `Lobo de niebla menor` (C).
- **Proyectos comerciales y artesanales en Vălgrad:**
  - **«La Sanguchería del Aventurero»** (`Carrito Sanguchero Modular` + `Plancha Arcana I` que consume 12 MP cada 15 min): permiso general del puesto aprobado e inaugurado el 16 de Floris.
  - **Salchichas de jabalí:** Take conserva en estasis **31 salchichas experimentales de jabalí** y **48,00 kg de carne de jabalí inspeccionada**. **Pendientes de autorización sanitaria específica para venta al público** (trazabilidad, conservación, control antiparasitario y cocción uniforme; 0 unidades vendidas; estudio preliminar: costo 18 C, precio 30 C, margen 12 C). Carne de lagarto de ceniza y lobo de niebla descartada como no comestible.
  - **Pieles de jabalí:** las **2 pieles de jabalí de crin negra** (de `D-014`) siguen **en cubas de tratamiento curtiente bajo custodia del taller del curtidor** (aún no son cuero terminado; diseños abocetados: cinturón de herramientas o brazal protector).
- **Equipo e inventario de alta rareza:** Equipa Lanza, `Pulsera de Circulación Arcana B` (+5 pp estabilidad fina) y **`Anillo de Flujo de Maná` (Épico)** en mano derecha (más `Guantes de Desuello Reforzados B` para peletería). Conserva intactos **2 Legendarios** (`Núcleo de Evolución Dorado ×1` y `Sello de Afinidad Elemental ×1`), los Épicos `Grimorio de Viento Avanzado ×1`, `Lente Prismafásica del Alquimista ×1` y `Concentración Mayor ×1`, el Raro `Condensador de Maná B ×1`, y **1 Poción HP pequeña de Calidad S** (más 2 A, 5 B, 2 C).
- **Relaciones y cortafuegos de identidad:**
  - **Sabina (`82/100`):** 2.ª cita completada el 29 de Lluvia (acuerdo de que ella invita y elige la 3.ª cita), visitas del 4, 15, 16 y 20 de Floris; ahorra y evalúa el local familiar para su cafetería. **Lo conoce como «Jhonatan»** (y alias «Take»), pero **desconoce `THE GAMER`**.
  - **Rada Mirescu (`73/100`, ficha individual obligatoria ≥70/100):** 1.ª cita de baile en el Mercado Viejo y puente antiguo el 6 de Floris (`70/100`, sueño de publicar un libro ilustrado de historia y mapas de los barrios antiguos de Vălgrad, invitación pendiente a la biblioteca), entrega del ascenso a Rango D el 16 de Floris, cumplidos y pastelillos del 19 y 21 de Floris (`73/100`). **Lo conoce únicamente como «Take»**; **NO conoce el nombre «Jhonatan» ni `THE GAMER`**.
  - **Ana (`99`), Ilinca (`80`), Doru (`78`):** fuera de cámara en Cernova; el requisito autoimpuesto por Take para visitarlos temporalmente (ascender a Rango D) ya se cumplió el 16 de Floris.

## Reanudación y cinco opciones pendientes

Consultar [[CONCILIACION_22_FLORIS_A1]], [[CIERRE_MENSUAL_LLUVIA_A1]], [[REGISTRO_HABILIDADES_ACTUAL_TAKE]] y las fichas actualizadas. Las cinco alternativas ofrecidas al cierre del 22 de Floris, 22:15 permanecen abiertas hasta elección del jugador:
1. **«¡Asignemos el punto libre y tiremos el gacha!»**
2. **«¡A por el sexto Bestiario S!»**
3. **«¡Terminemos la validación de las salchichas!»**
4. **«¡El cuero de jabalí y nuestro primer equipo propio!»**
5. **«¡Plan maestro del 23 de Floris!»**
"""
    prepend_history("05_CONTINUIDAD/CURRENT_STATE_TAKE.md", current_state)

    leer_primero = """# Núcleo Take — leer primero

**22 de Floris, Año 1, 22:15. Habitación de Take en Vălgrad; Take sigue despierto.**

El núcleo principal de esta carpeta conserva la historia de Take (`TAKE_GAMER_A1`); el Núcleo Sawardo de Max permanece separado y pausado en el Año 3. Abrir primero `05_CONTINUIDAD/CURRENT_STATE_TAKE.md` y `05_CONTINUIDAD/CONCILIACION_22_FLORIS_A1.md` (y para el cierre del mes anterior, `05_CONTINUIDAD/CIERRE_MENSUAL_LLUVIA_A1.md`).

- **Estado vigente:** Nivel **25**, Rango de Gremio **D**, **EXP 385 / 2.900**, **HP 350/361**, **MP 202/255**, **dinero 5.334 C (`5 oros, 3 platas, 34 cobres`)**, **atributos `FUE 26 / VIT 29 / AGI 32 / INT 39 / PER 38 / SUE 33 / VOL 27`**, **1 punto libre sin asignar**, **`INVENTORY III · ≥ 30/150 PI` (80 casillas)**, pasiva **`Gamer's Growth`** activa, **7 sellos gratuitos de gacha** y **5 paquetes de supervivencia cerrados**.
- **Casos clave del corte:**
  1. **Salchichas de jabalí:** 31 salchichas experimentales y 48,00 kg de carne de jabalí en estasis; **sin autorización de venta al público todavía** (falta validación sanitaria específica de embutidos de caza; costo estimado 18 C, precio propuesto 30 C, margen 12 C).
  2. **Pieles de jabalí:** **2 pieles en cubas de curtiente bajo custodia del taller del curtidor** (aún no son cuero terminado; diseños previstos: cinturón de herramientas o brazal protector).
  3. **Contratos `D-015` y `D-016`:** ambos **completados, validados por Rada y cobrados** (+600 C y +500 C).
  4. **Misiones:** Diarias del 22 de Floris (3/3 cobradas); Semanal `21–27 de Floris: El Maestro de los Oficios y la Caza` activa en **2/5 objetivos** (Bestiario S y 2 contratos D listos; noches mágicas 2/5; pendientes validación de salchichas y artículo de cuero propio); seguimiento de Bestiario S en **5/9 especies**.
  5. **Relaciones y cortafuegos:** **Sabina `82/100`** (lo conoce como **Jhonatan**, desconoce `THE GAMER`); **Rada Mirescu `73/100`** (superó el umbral ≥70/100 el 6 de Floris; **solo lo conoce como Take**, desconoce el nombre Jhonatan y `THE GAMER`).

Después consultar los registros temáticos: `04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md`, `04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md`, `04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md`, `04_SISTEMAS/MACROS_CANONICOS_TAKE.md`, `05_CONTINUIDAD/INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md`, `05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md` y las fichas de `03_PERSONAJES/`.

- **Fuentes por año y mes:** `00_FUENTES/AÑO_1/00_INDICE_AÑO_1.md` (Albor 1–31, Bruma 1–28, Verdalia 1–31, Lluvia 1–30 completo en `04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` y Floris 1–22 en `05_FLORIS/FLORIS_01_A_22_AÑO_1.md`).
- **Paquete actualizado de ChatGPT:** `CHATGPT_FINAL_A1_22_FLORIS/LEEME.md` y `CHATGPT_FINAL_A1_22_FLORIS.zip` (junto con el adaptador en `CHATGPT/`). El único paquete anterior conservado físicamente en esta carpeta es `CHATGPT_FINAL_A1_28_LLUVIA.zip`; las referencias a directorios 27/28 no son operativas.
- **Reanudación:** No iniciar el 23 de Floris ni resolver las cinco opciones del 22 de Floris, 22:15 sin elección del jugador. Conservar diálogo `**Nombre:**`, narración amplia, descripción visual, voz de Take, `THE GAMER` privado, `Dragon Mode` teatral estilo *Like a Dragon*, macros, QTE, apertura automática de cofres comunes/poco comunes/raros y renovación automática de misiones.
"""
    write(ROOT / "00_LEER_PRIMERO_TAKE.md", leer_primero)

    readme_root = """# Núcleo Take — rama paralela The Gamer

Núcleo jugable independiente para Jhonatan “Take”.

> **PROYECTO NARRATIVO ACTIVO:** Max eligió continuar Take porque empezar desde cero le resulta más divertido. Sawardo permanece pausado en su propio corte y no gobierna esta continuidad.

## Estado vigente

- Continuidad: `TAKE_GAMER_A1`, una sola secuencia cronológica organizada por meses (Albor 1–31, Bruma 1–28, Verdalia 1–31, Lluvia 1–30 cerrado y Floris 1–22).
- Fecha: **22 de Floris, Año 1, 22:15**.
- Lugar: habitación de Take, Vălgrad (Take despierto tras entrenamiento mágico y meditación nocturna).
- **Nivel 25 · Rango D**; **EXP 385/2.900**; **HP 350/361**; **MP 202/255**; **5.334 C (`5 O, 3 P, 34 C`)**; **1 punto libre**; **`INVENTORY III · ≥ 30/150 PI` (80 casillas)**; **`Gamer's Growth` activa**.
- Relaciones activas en Vălgrad: **Sabina 82/100** (conoce a Jhonatan) y **Rada Mirescu 73/100** (solo conoce a Take).
- Escena: cierre nocturno del 22 de Floris; 5 alternativas pendientes de elección; no iniciar el 23 de Floris sin el jugador.
- Cortafuegos: Take desconoce la presencia de Max; una convergencia futura no es obligatoria.

## Inicio rápido

1. [[00_LEER_PRIMERO_TAKE]].
2. [[CURRENT_STATE_TAKE]] y [[CONCILIACION_22_FLORIS_A1]].
3. [[CIERRE_MENSUAL_LLUVIA_A1]] y [[CRONOLOGIA_MAESTRA_TAKE_AÑO1]].
4. [[TAKE_GAMER]] y personajes presentes ([[RADA_MIRESCU]], [[SABINA]]).
5. [[SISTEMA_THE_GAMER]], [[REGISTRO_HABILIDADES_ACTUAL_TAKE]] y [[MACROS_CANONICOS_TAKE]].
6. [[REGLAS_ROLEPLAY_TAKE]].

## Estructura

```text
NUCLEO_TAKE/
  00_FUENTES/                  originales intactos y copias mensuales en AÑO_1/ (01_ALBOR a 05_FLORIS)
  01_CANON/                    autoridad, cortafuegos y filtro temporal
  02_MUNDO/                    Cernova, Vălgrad, calendario, cocina y bestiario
  03_PERSONAJES/               Take, PARTY, Rada (73), Sabina (82) y recurrentes
  04_SISTEMAS/                 The Gamer, árbol I–X, gacha, macros, juegos y profesiones
  05_CONTINUIDAD/              estado, cierre mensual de Lluvia, conciliación 22 Floris y ledgers
  07_ROLEPLAY/                 estilo, agencia, ritmo y alternativas
  09_REPORTES/                 informes de integración de los 13 agentes y manifiestos SHA-256
  CHATGPT/                     edición operativa actualizada al 22 de Floris, 22:15
  CHATGPT_FINAL_A1_22_FLORIS/  paquete final de carga para ChatGPT (+ .zip)
```

## Fuentes

Los originales de `00_FUENTES/` permanecen intactos. La lectura cronológica continua por meses está en `00_FUENTES/AÑO_1/00_INDICE_AÑO_1.md` (y replicada en `CHATGPT/FUENTES/AÑO_1/00_INDICE_AÑO_1.md`): Albor (1–31), Bruma (1–28), Verdalia (1–31), Lluvia (1–30) y Floris (1–22).

## Economía

100 cobres = 1 plata (`S/ 8,00`); 10 platas = 1 oro = 1.000 cobres (`S/ 80,00`); 1 cobre = `S/ 0,08` como referencia externa. Expresar precios cotidianos y comerciales usando cobres, platas y oros según su escala real.

## Paquetes externos

`CHATGPT_FINAL_A1_22_FLORIS/` y `CHATGPT_FINAL_A1_22_FLORIS.zip` constituyen el paquete de carga vigente. El único paquete anterior conservado físicamente en esta carpeta es `CHATGPT_FINAL_A1_28_LLUVIA.zip`; las referencias a directorios 27/28 no son operativas.

## Validación y regeneración reproducible

- `python ACTUALIZAR_CORTE_22_FLORIS.py` sincroniza el núcleo principal.
- `python GENERAR_CHATGPT_ACTUAL.py` reconstruye `CHATGPT/`, `CHATGPT_FINAL_A1_22_FLORIS/` y `CHATGPT_FINAL_A1_22_FLORIS.zip`.
- `python VALIDAR_CORTE_ACTUAL.py` verifica integridad, sincronización entre ediciones, aritmética, casos concretos del final, fuentes mensuales y ZIP.
- Informe completo de los 13 agentes: `09_REPORTES/INTEGRACION_29_LLUVIA_22_FLORIS_A1.md`.
"""
    write(ROOT / "README.md", readme_root)

    print("Paso 2A (Cierre Lluvia, Conciliación 22 Floris, Current State, Leer Primero, README) completado.")

if __name__ == "__main__":
    main()


# --- PARTE 2B ---
"""Paso 2B: Actualización de 01_CANON, 02_MUNDO, 04_SISTEMAS, 05_CONTINUIDAD y 07_ROLEPLAY al 22 de Floris, 22:15."""
from pathlib import Path
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"c:\Users\Max\Documents\Codex\Nucleo_sawardo\NUCLEO_TAKE")

def read(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig")

def write(p: Path, s: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.strip() + "\n", encoding="utf-8")

def prepend_history(relative: str, current: str) -> None:
    p = ROOT / relative
    old = read(p)
    marker = "\n## Registro anterior preservado — NO es el presente\n"
    write(p, current.strip() + "\n" + marker + "\n" + old.strip())

def append_section(relative: str, heading: str, body: str) -> None:
    p = ROOT / relative
    old = read(p)
    if heading in old:
        old = old.split(heading)[0].rstrip()
    write(p, old + "\n\n" + heading + "\n\n" + body.strip())

def main():
    # -------------------------------------------------------------------------
    # 1. 01_CANON
    # -------------------------------------------------------------------------
    append_section(
        "01_CANON/CANON_Y_CORTAFUEGOS.md",
        "## Extensión canónica — 29 de Lluvia al 22 de Floris, Año 1",
        """- **Secuencia mensual vigente:** Albor 1–31, Bruma 1–28, Verdalia 1–31, Lluvia 1–30 (cerrado el 30 de Lluvia, 22:05; ver `../05_CONTINUIDAD/CIERRE_MENSUAL_LLUVIA_A1.md`) y **Floris 1–22** (corte vigente: **22 de Floris, Año 1 · 22:15**, habitación de Take en Vălgrad, despierto).
- **Pasivas verificadas:** Además de `Gamer's Body MAX` y `Gamer's Mind MAX`, desde el **2 de Floris** está activa de forma permanente la pasiva exclusiva **`Gamer's Growth`** (`EXP ×3` en actividades reales de combate, exploración, recolección, oficios, investigación y Bestiario; `Habilidades ×2` en práctica real; las recompensas fijas o porcentuales de misiones y contratos no se remultiplican).
- **Curva de EXP y fórmula de HP/MP:** Umbral lineal de **`+150 EXP` por nivel** desde NV. 13 (`NV. 15 = 1.400 ... NV. 25 = 2.900`). Fórmula base aprobada el 18 de Floris: **`+11 HP máx.` y `+11 MP máx.` por nivel desde NV. 15** (`251/145` en NV. 15 → `361/255` en NV. 25).
- **Escala económica obligatoria:** `1 cobre = S/ 0,08`, `1 plata = 100 C = S/ 8,00`, `1 oro = 10 platas = 1.000 C = S/ 80,00`. Expresar precios cotidianos y comerciales usando cobres, platas y oros según su escala real.
- **Cortafuegos de identidad en Vălgrad:**
  - **Rada Mirescu (`73/100`)** conoce a Take **únicamente como «Take»** (aventurero de Rango D, cartógrafo/investigador y dueño del puesto de comida). **NO conoce el nombre «Jhonatan» ni `THE GAMER`**.
  - **Sabina (`82/100`)** lo conoce en confianza como **«Jhonatan»** (y sabe que usa el alias «Take»), pero **desconoce por completo `THE GAMER`**.""",
    )

    append_section(
        "01_CANON/FILTRO_TEMPORAL_Y_DERIVACION.md",
        "## Desarrollos paralelos confirmados en Vălgrad (`DESARROLLO_PARALELO_TAKE`)",
        """- **«La Sanguchería del Aventurero» (`Carrito Sanguchero Modular` + `Plancha Arcana I`):** desarrollada e inaugurada por Take el 16 de Floris en el Mercado Viejo de Vălgrad junto al herrero local (4 módulos desmontables que ocupan 8 casillas en `INVENTORY III`; `Plancha Arcana I` con 3 zonas térmicas regulables que consume `12 MP cada 15 min`).
- **Alquimia culinaria (`Paladar Alquímico I → II`):** desarrollada por Take entre el 7 y el 20 de Floris combinando `Cocina` y `Alquimia` con hierbas y flores locales certificadas (*Hamburguesa floral de jabalí con caléndula* otorga `+1 Vigor temporal · 30 min`).
- **Prototipos de salchichas de jabalí (19–22 de Floris):** 40 salchichas elaboradas con carne de jabalí de crin negra (`D-014`); quedan **31 salchichas** y **48,00 kg de carne** en estasis de `INVENTORY III`, **pendientes de autorización sanitaria específica para venta comercial**.""",
    )

    # -------------------------------------------------------------------------
    # 2. 02_MUNDO
    # -------------------------------------------------------------------------
    append_section(
        "02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md",
        "## Actualización del calendario jugado al 22 de Floris, Año 1",
        """Secuencia única confirmada:
- **Albor:** días 1–31 (31 días, cerrado).
- **Bruma:** días 1–28 (28 días, cerrado).
- **Verdalia:** días 1–31 (31 días, cerrado).
- **Lluvia:** días 1–30 (**30 días completos y cerrados** el `30 de Lluvia, Año 1 · 22:05`; ver `../05_CONTINUIDAD/CIERRE_MENSUAL_LLUVIA_A1.md`).
- **Floris:** días 1–22 jugados hasta el **`22 de Floris, Año 1 · 22:15`** (habitación de Take en Vălgrad, despierto; días 23–31 de Floris aún por jugar).""",
    )

    append_section(
        "02_MUNDO/MUNDO_COMPARTIDO_AÑO1.md",
        "## Geografía continental consultada por Take (7 de Floris, Año 1)",
        """El 7 de Floris (`00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md`), `THE GAMER` despliega para Take una síntesis orientativa de los **8 territorios/reinos conocidos** más allá de Moldavia (`CONOCIDO_POR_TAKE` a nivel general):
1. **Aldoria:** reino comercial de grandes rutas y ciudades amuralladas al oeste.
2. **Valdoria:** tierras altas de castillos, órdenes de caballería y minas profundas.
3. **Marevia:** costa mercante meridional de puertos libres y flotas comerciales.
4. **Solaria:** región meridional cálida de agricultura rica, viñedos y academias solares.
5. **Dravenn:** frontera montañosa escarpada de cazadores de bestias mayores y fortalezas.
6. **Elaris:** territorio de bosques antiguos, enclaves arcanos y tradición mágica.
7. **Tornhaven:** costa fría septentrional de astilleros, tormentas y rutas marítimas duras.
8. **Zhong-Kyo:** lejana región oriental de arquitectura escalonada, escuelas marciales y alquimia espiritual.

Cualquier viaje internacional futuro exige considerar a su PARTY en Cernova (**Ana, Doru e Ilinca**) y las distancias/costes reales.""",
    )

    append_section(
        "02_MUNDO/MOLDAVIA_Y_CERNOVA.md",
        "## Estado de Cernova y vínculo con Vălgrad al 22 de Floris",
        """- **Ana (99), Ilinca (80) y Doru (78)** continúan operando en Cernova («Los Maestros de la Salchipapa»).
- El 29 de Lluvia (durante su cena con Sabina en *La Mesa del Olmo*), Take reafirmó su compromiso de realizar una visita temporal a Cernova una vez que consolidara su ascenso a **Rango D** en Vălgrad, acordando avisar a Sabina antes de viajar.
- El **16 de Floris**, Take obtuvo oficialmente su **credencial de Rango D**, cumpliendo la condición para organizar dicha visita cuando cierre su ciclo semanal y comercial en Vălgrad.""",
    )

    append_section(
        "02_MUNDO/VALGRAD_Y_RUTAS_AÑO1.md",
        "## Expansión urbana, comercial y de rutas (29 de Lluvia – 22 de Floris, Año 1)",
        """### Nuevos lugares e instituciones verificados en Vălgrad
- **Mercado Viejo de Vălgrad:**
  - **Salón y terraza de música tradicional:** pista de baile en vivo donde Take bailó con Sabina (29 de Lluvia) y tuvo su primera cita de baile con Rada (6 de Floris).
  - **Restaurante familiar «La Mesa del Olmo»:** regentado por la **Señora Elena**; cena de la 2.ª cita de Jhonatan y Sabina (`3P 90C`).
  - **Taller del Herrero del Mercado Viejo:** forja donde Take co-diseñó y construyó los 4 módulos desmontables del `Carrito Sanguchero Modular` (`1P 60C` + `1O 4P` + `6P 80C`) y la carcasa de la `Plancha Arcana I`.
  - **Herbolaria del Mercado Viejo:** botánica que identificó la *Estrellita de ribera*, el *Botón de sol menor* y la *Campanilla azul de ribera*, y vendió el lote certificado de 8 hierbas para `Paladar Alquímico II`.
  - **Oficina de Inspección Sanitaria y Control del Mercado:** aprobó el **Registro de vendedor y Autorización de puesto** de *«La Sanguchería del Aventurero»* el 16 de Floris (`2P 10C`), y mantiene abierta la validación sanitaria específica para la venta de embutidos caseros de carne de caza (salchichas de jabalí).
  - **Carnicería / Procesamiento de carne y Panadería del Mercado Viejo:** inspección de los `51,00 kg` de carne de jabalí (`D-014`), provisión de grasa y tripas naturales, y compra de pastelillos de miel y canela para Rada (21 de Floris).
- **Taller de Curtido de Vălgrad:** curtiduría con cubas numeradas donde el maestro curtidor custodia las **2 pieles de jabalí de crin negra** de Take en tratamiento curtiente vegetal (desde el 20 de Floris; aún en proceso al 22 de Floris).
- **Distrito Comercial y Gremio:**
  - **Taller de Iosif** (tasador de artefactos) y **Casa de remates de Vera** (tasación preliminar del `Núcleo de Evolución Dorado` en `50–80 O` y `100+ O` en subasta certificada).
  - **Botica de Lidia:** compradora de consumibles (`+540 C` el 30 de Lluvia) e interesada en futuras pociones de Take.
  - **Taller Alquímico de Vălgrad:** alquiler de estaciones graduadas (`48 C` / `150 C`) donde Take elaboró su primera **Poción HP pequeña de Calidad S** el 6 de Floris.
  - **Patio de entrenamiento autorizado del Gremio:** recinto reservado (`12 C` por sesión) para práctica segura de lanza y magia.

### Rutas y zonas de contrato alrededor de Vălgrad (`E-234` a `E-251` y `D-014` a `D-016`)
1. **Senderos y claros del bosque oriental (`E-234`, `E-235`, `E-237`):** hábitat de `Rata de musgo` y `Jabalí de crin negra`.
2. **Almacén oriental (`E-241`):** foco periurbano de `Rata de musgo`.
3. **Cantera oriental, vetas exteriores y Paso de las Canteras (`E-236`, `E-238`, `E-239`, `E-240`, `E-248`, `E-249`, `E-250`, `E-251`, `D-015`):** hábitat de `Lagarto de ceniza`, `Escarabajo cristalino menor` y `Escarabajo pétreo`. En **`D-015`** (21 de Floris, `+600 C`, `+210 EXP`) Take inspeccionó 3 sectores y llevó al `Escarabajo pétreo` a grado **S**.
4. **Pedregales húmedos y juncales ribereños (`E-242`, `E-243`, `E-246`, `E-247`):** hábitat del `Sapo de pedregal` (**B**) y la `Serpiente de junco` (**B**).
5. **Galerías exteriores de la mina antigua y pinar del norte (`E-244`, `E-245`):** hábitat del `Murciélago de veta` (**C**) y del `Lobo de niebla menor` (**C**).
6. **Accesos boscosos de la Meseta Baja (`D-014`):** primer contrato de Rango D (19 de Floris, `+400 C`, `+150 EXP`), caza de 2 jabalíes de crin negra (`51,00 kg` de carne y `2 pieles`), y ascenso del jabalí a Bestiario **S** el 20 de Floris.
7. **Cauce Bajo del río (`D-016`):** vigilancia e informe técnico de 4 estaciones (puente con desnivel, ribera de juncos, sendero inundable y curva con erosión activa), completado, validado por Rada y cobrado el **22 de Floris** (`+500 C`, `+185 EXP`).""",
    )

    append_section(
        "02_MUNDO/GASTRONOMIA_E_INGREDIENTES_AÑO1.md",
        "## Desarrollos gastronómicos y comerciales (29 de Lluvia – 22 de Floris, Año 1)",
        """1. **Consolidación del «Sour de Vălgrad» en *La Copa de Cobre* (29 de Lluvia):**
   - Durante la segunda cita con Sabina, Take comprueba que Mihai ya incorporó el *Sour de Vălgrad* a la pizarra del local por `1 plata y 40 cobres` la copa con excelente aceptación.
2. **Alquimia culinaria y `Paladar Alquímico I → II` (7–9 de Floris):**
   - Desbloqueado el 8 de Floris (`I`) y evolucionado a `II` el 9 de Floris (`32 %` al 20 de Floris) mediante cata controlada con la herbolaria del Mercado Viejo:
     - **Caléndula comestible** en *Hamburguesa floral de jabalí*: otorga **`Ánimo del Cazador` (`+1 Vigor temporal · 30 min`)**.
     - **Salvia de roca:** `+1 Vigor temporal · 5 min`.
     - **Estrellita de ribera:** `+1 Percepción temporal · 5 min`.
     - **Campanilla azul de ribera:** `+1 Agilidad temporal · 3 min`.
     - **Mora de sol:** `+1 Vigor temporal · 3 min`.
     - **Violeta de ladera, Botón de sol menor, Melisa de ladera, Tomillo serrano:** uso culinario/aromático verificado sin buff de atributo.
3. **«La Sanguchería del Aventurero» (inaugurada el 16 de Floris):**
   - Opera con el **Carrito Sanguchero Modular** (4 módulos desmontables en 8 casillas de `INVENTORY III`) y la **`Plancha Arcana I`** (`12 MP cada 15 min`, 3 zonas térmicas y apagado de emergencia).
   - Jornada piloto del 16 de Floris: registro e inspección aprobados (`2P 10C`); vendió 3 hamburguesas clásicas (`65 C` c/u), 2 hotdogs (`45 C` c/u) y 3 porciones de papas doradas (`25 C` c/u) = **`3 platas 60 cobres`** brutos.
4. **Salchichas experimentales de jabalí y estado sanitario al 22 de Floris:**
   - De los `51,00 kg` de carne de jabalí de `D-014` (19 de Floris), Take usó `3,00 kg` de carne magra + `1,00 kg` de grasa comprada para elaborar **40 salchichas** (Prototipos I y II). Tras 9 unidades degustadas/ensayadas (4 el día 19, 3 el día 20 y 2 el día 21), conserva en estasis **`31 salchichas experimentales`** y **`48,00 kg` de carne de jabalí inspeccionada**.
   - **Estado legal:** **SIN AUTORIZACIÓN DE VENTA AL PÚBLICO TODAVÍA (`0` vendidas).** Requiere completar la validación sanitaria específica para embutidos de caza ante el inspector del mercado (trazabilidad, conservación, control antiparasitario y protocolo de cocción uniforme).
   - **Estudio económico preliminar (22 de Floris):** costo estimado **`18 C`**, precio propuesto **`30 C`**, margen bruto estimado **`12 C`** por unidad.
   - **Carnes descartadas:** La carne de `Lagarto de ceniza` y la de `Lobo de niebla menor` quedaron oficialmente descartadas para consumo y comercio humano por falta de seguridad sanitaria.""",
    )

    append_section(
        "02_MUNDO/FAUNA_MONSTRUOS_Y_RECURSOS_AÑO1.md",
        "## Bestiario Regional de Rango E de Vălgrad — Estado al 22 de Floris (`5/9 en S`)",
        """Entre el 30 de Lluvia y el 22 de Floris, Take aplicó el **Protocolo Naturalista del Bestiario** (observar primero con `F1/Observe VI/F5`, registrar patrones y recolectar con `F4` antes de abatir solo cuando sea necesario, combinando drops del Sistema con despiece `R1`). Las **9/9 especies** del catálogo regional E fueron observadas y superaron el grado C, y **5/9 alcanzaron el grado máximo `S`**:

| # | Especie | Grado al 22 de Floris | Hito y drops/aprovechamiento verificados |
|---|---|---|---|
| 1 | **Rata de musgo** | **S ✓** (3 de Floris) | 15 ejemplares estudiados/abatidos; drop raro del Sistema: `Núcleo de Musgo Condensado ×1`; pelajes C/B por `R1`. |
| 2 | **Lagarto de ceniza** | **S ✓** (13 de Floris) | Estudio de muda, `E-248` y `E-250`; escamas C/B y `Glándula de ceniza ×1`. Carne descartada como no comestible. |
| 3 | **Escarabajo cristalino menor** | **S ✓** (17 de Floris) | Contratos `E-236`, `E-240`, `E-249` y `E-251`; drop raro del Sistema: `Esquirla de Eco ×1`; placas cristalinas C/B y núcleos. |
| 4 | **Jabalí de crin negra** | **S ✓** (20 de Floris) | Caza en `E-235`, 7 de Floris y `D-014` (2 adultos → `51,00 kg` de carne + `2 pieles` hoy en cubas de curtido) + estudio no letal comparativo el 20 de Floris (`B+ → S`). |
| 5 | **Escarabajo pétreo** | **S ✓** (21 de Floris) | Contrato `E-239`, estudio semanal y contrato `D-015` en el Paso de las Canteras (`A → A+ → S`); caparazones pétreos y núcleos. |
| 6 | **Serpiente de junco** | **B** | Contratos `E-243` y `E-246`; muda de serpiente C; pendiente de subir a `S`. |
| 7 | **Sapo de pedregal** | **B** | Contratos `E-242` y `E-247`; estudio acústico y anfibio; pendiente de subir a `S`. |
| 8 | **Murciélago de veta** | **C** | Contrato `E-244` y expedición nocturna del 7 de Floris en galerías exteriores; pendiente de subir a `S`. |
| 9 | **Lobo de niebla menor** | **C** | Contrato `E-245` y rastreo del 8 de Floris en el pinar del norte; carne no comestible; pendiente de subir a `S`. |""",
    )

    # -------------------------------------------------------------------------
    # 3. 04_SISTEMAS (REGISTRO_HABILIDADES_ACTUAL_TAKE.md, ARBOL_HABILIDADES_I_X_TAKE.md, etc.)
    # -------------------------------------------------------------------------
    skills_22_floris = """# Registro actual de habilidades de Take
**Partida:** TAKE_GAMER_A1  
**Corte:** 22 de Floris, Año 1, 22:15. Take sigue despierto en su habitación de Vălgrad tras el entrenamiento mágico nocturno y la meditación nocturna.  
**Tipo:** registro operativo conciliado desde las fuentes mensuales hasta el 22 de Floris (`00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` y `00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md`).  
**Precedencia de lectura:** esta tabla de 45 habilidades y las etiquetas del árbol I–X están sincronizadas al corte del 22 de Floris, 22:15. Se conserva además el historial metodológico de la adenda 04 (`≥ 41 %`, `≥ 4 %` y `Sin barra histórica`) para trazabilidad completa.

## Pasivas de sistema activas (fuera de las 45 entrenables)

1. **`Gamer's Body — MAX`:** preserva integridad vital como barra de HP; heridas, fatiga y gasto de MP requieren recuperación real.
2. **`Gamer's Mind — MAX`:** serenidad analítica bajo presión sin suprimir emociones, ética ni agencia.
3. **`Gamer's Growth — ACTIVA (permanente desde el 2 de Floris)`:** multiplica **`EXP ×3`** en actividades verificables (combate, exploración, recolección, oficios, investigación y grados del Bestiario) y **`progreso porcentual de habilidades ×2`** en práctica real. Las recompensas fijas o porcentuales de misiones (diarias 5 % / 10 % / 15 %, semanales, mensuales) y contratos del gremio no se vuelven a multiplicar.

## Registro maestro — 45 habilidades al 22 de Floris, Año 1, 22:15

### Sistema (4)

| Habilidad | Rango | Porcentaje / PI | Fundamento |
|---|---:|---:|---|
| INVENTORY | III | **≥ 30/150 PI (80 casillas)** | evolucionó II→III el 3 de Floris |
| Observe | VI | **≥ 18 %** | evolucionó V→VI el 4 de Floris |
| Tasación | V | **≥ 48 %** | subió a 41 % el 6 de Floris + tasaciones |
| ESTUDIAR | Básico | **Sin barra histórica** | sistema |

### Recursos (10)

| Habilidad | Rango | Porcentaje / PI | Fundamento |
|---|---:|---:|---|
| Recolección | IV | **≥ 58 %** | práctica F4 constante con Gamer's Growth |
| Registro Botánico | I | **≥ 76 %** | identificación floral y F4 en Floris |
| Nodos de Recursos | I | **91 %** | último cuantificado |
| Cultivo Vinculado | I | **52 %** | último cuantificado en Cernova |
| Minería | I | **51 %** | último posterior cuantificado |
| Loot de Monstruos | II | **≥ 15 %** | evolucionó I→II el 3 de Floris + R1 |
| Desuello | II | **≥ 18 %** | evolucionó I→II el 2 de Floris + +6 pp el 19 Floris |
| Procesamiento | III | **22 %** | evolucionó II→III + subió a 22 % el 20 de Floris |
| Aprovechamiento Meticuloso | I | **≥ 92 %** | subió a 88 % el 2 de Floris + cadenas R1 |
| Curtido | I | **59 %** | 47 % base + 12 pp el 20 de Floris (37 % en panel local) |

### Oficios (9)

| Habilidad | Rango | Porcentaje / PI | Fundamento |
|---|---:|---:|---|
| Alquimia | V | **≥ 75 %** | subió a 69 % el 6 de Floris (1.ª poción S) + catas |
| Encantamiento | III | **39 %** | evolucionó II→III (Plancha Arcana I) y subió a 39 % el 20 Floris |
| Costura | I | **82 %** | último cuantificado |
| Hilado | I | **18 %** | recuperado |
| Sastrería | I | **20 %** | recuperado |
| Cocina | II | **≥ 29 %** | evolucionó I→II y subió a 29 % el 20 de Floris + ensayos |
| Artesanía Asistida | I | **≥ 65 %** | ensamble de carrito modular y bocetos de cuero |
| Sinergia de Oficios | I | **≥ 18 %** | base ≥ 4 % + sinergias Cocina/Alquimia/Herrería/Encantamiento |
| Enseñanza | I | **83 %** | crédito recuperado |

### Magia (10)

| Habilidad | Rango | Porcentaje / PI | Fundamento |
|---|---:|---:|---|
| Brisa Dirigida | I | **46 %** | subió a 46 % el 29 Lluvia y +8 pp el 18 Floris (54 % acumulado) |
| Imbuición Eólica | I | **≥ 23 %** | subió de 20 % a 23 % el 29 de Lluvia |
| Espiral de Maná | III | **≥ 32 %** | evolucionó II→III; 28 % al 20 Floris + noches 21 y 22 |
| Shuriken Arcano | II | **≥ 19 %** | evolucionó I→II; 15 % al 18 Floris + noches 20–22 |
| Refuerzo Corporal | I | **≥ 65 %** | 61 % base + combates de rango E y D |
| Canalización en Movimiento | II | **≥ 17 %** | evolucionó I→II; 13 % al 18 Floris + noches 20–22 |
| Meditación | III | **≥ 75 %** | ≥ 41 % al 28 Lluvia → ≥ 60 % al 5 Floris + rutina diaria al 22 Floris |
| Anillo Impulsor | II | **≥ 24 %** | 18 % base + desplazamientos tácticos en E y D |
| Salto Impulsado | I | **≥ 22 %** | subió a 20 % el 29 Lluvia + uso en campo |
| Patada Impulsada | I | **≥ 13 %** | subió a 11 % el 29 Lluvia + uso en campo |

### Combate (4)

| Habilidad | Rango | Porcentaje / PI | Fundamento |
|---|---:|---:|---|
| Manejo de Lanza | II | **≥ 68 %** | 49 % base + contratos E-234..E-251 y D-014..D-016 |
| Barrido de Retorno | I | **≥ 48 %** | 39 % base + control de grupos en contratos E y D |
| Integración de Habilidades | I | **≥ 42 %** | 25 % base + transiciones híbridas F2 y práctica nocturna |
| Lectura de Patrones | I | **≥ 64 %** | 33 % base + estudio naturalista de las 9 especies E (5 en S) |

### Juegos (8)

| Habilidad | Rango | Porcentaje / PI | Fundamento |
|---|---:|---:|---|
| Conteo de Cartas | III | **29 %** | subió de 9 % a 29 % el 4 de Floris |
| Memoria de Naipes | II | **92 %** | subió de 79 % a 92 % el 4 de Floris (a 8 pp de III) |
| Cálculo de Probabilidades | III | **28 %** | subió de 18 % a 28 % el 4 de Floris |
| Control de Riesgo | III | **43 %** | subió de 29 % a 43 % el 4 de Floris |
| Lectura de Mesa | II | **88 %** | actual |
| Lectura de Apuestas | II | **93 %** | actual |
| Póker a Ciegas | I | **12 %** | último |
| Dominio de Dados | II | **5 %** | recuperado |

## Subtécnicas derivadas y habilidades adicionales fuera de las 45 filas

- **`Paladar Alquímico II — 32 %` (subtécnica de sinergia `Cocina + Alquimia`, no ocupa ranura #46):** desbloqueada como `Paladar Alquímico I` el 8 de Floris (`F2 L7180–7210`), evolucionada a **`Paladar Alquímico II`** el 9 de Floris tras la cata de 8 hierbas certificadas (`F2 L8631–8651`), y subida a `23 % → 26 % → 32 %` entre el 19 y el 20 de Floris (`F2 L16847, L17679`). Permite identificar micro-propiedades gastronómicas y alquímicas por olfato/gusto seguro y formular comidas con buffs leves reales (*Hamburguesa floral de jabalí* con `+1 Vigor temporal · 30 min`).
- **`Peletería I — 21 %`** y **`Luz de Aprendiz I (Take) — 19 %`:** registros históricos preservados como anexos fuera de las 45 filas del árbol.
- **`Síntesis Asistida I — 28 % histórico`:** componente interno de las macros `F3` y `O5`.
- **Anclas históricas de la adenda 04 conservadas:** `Sinergia de Oficios I ≥ 4 %` y `Meditación III ≥ 41 %` fueron los mínimos del 28 de Lluvia sobre los que se sumaron las prácticas reales de los días 29 de Lluvia al 22 de Floris; `ESTUDIAR` se mantiene como `Básico · Sin barra histórica`.
"""
    write(ROOT / "04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md", skills_22_floris)

    # Sincronizar 04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md con las 45 filas vigentes
    treepath = ROOT / "04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md"
    tree = read(treepath)
    values = {}
    for line in skills_22_floris.splitlines():
        cells = [x.strip().replace("**", "") for x in line.strip("|").split("|")]
        if line.startswith("| ") and len(cells) == 4 and cells[1] in {"I", "II", "III", "IV", "V", "VI", "Básico"}:
            values[cells[0]] = cells[1] + " · " + cells[2]
    assert len(values) == 45, f"Se esperaban 45 habilidades y se leyeron {len(values)}"

    def replace_skill_row(m):
        name = m.group(1).strip()
        return "| " + name + " · **" + values[name] + "** |" if name in values else m.group(0)

    # En la sección de tablas 1..6 sincronizamos las 45 filas
    parts = tree.split("## 1. Sistema, conocimiento e INVENTORY")
    header_part = parts[0]
    tables_part = "## 1. Sistema, conocimiento e INVENTORY" + parts[1]
    tables_part = re.sub(r"^\| ([^|·]+) · [^|]+\|", replace_skill_row, tables_part, flags=re.M)

    header_part = header_part.replace("28 de Lluvia, Año 1, 22:35", "22 de Floris, Año 1, 22:15")
    header_part = header_part.replace("Estado: **II · 11/100 PI**, 64 casillas.", "Estado: **III · ≥ 30/150 PI (80 casillas)** (evolucionó de II · 11/100 PI el 3 de Floris).")
    tree_updated = header_part + tables_part
    if "## Sincronización al 22 de Floris, Año 1" in tree_updated:
        tree_updated = tree_updated.split("## Sincronización al 22 de Floris, Año 1")[0].rstrip()
    tree_updated += """

## Sincronización al 22 de Floris, Año 1, 22:15

- Las **45 filas** de las secciones 1 a 6 reflejan los rangos y porcentajes/PI vigentes al **22 de Floris, Año 1 · 22:15**, sincronizados con [[REGISTRO_HABILIDADES_ACTUAL_TAKE]].
- Evoluciones de rango consolidadas en este tramo: `INVENTORY II → III (80 casillas)`, `Observe V → VI`, `Loot de Monstruos I → II`, `Desuello I → II`, `Procesamiento II → III`, `Encantamiento II → III`, `Cocina I → II`, `Espiral de Maná II → III`, `Shuriken Arcano I → II`, `Canalización en Movimiento I → II`.
- Subtécnica derivada activa fuera de las 45 filas: **`Paladar Alquímico II · 32 %`** (`Cocina + Alquimia`). Pasiva exclusiva activa: **`Gamer's Growth`** (`EXP ×3` actividades, `Habilidades ×2`).
"""
    write(treepath, tree_updated)

    # Actualizar 04_SISTEMAS/SISTEMA_THE_GAMER.md, GACHA_Y_RECOMPENSAS_TAKE.md, MACROS_CANONICOS_TAKE.md, JUEGOS_DE_MESA_Y_MACROS.md, PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md
    s_gamer = read(ROOT / "04_SISTEMAS/SISTEMA_THE_GAMER.md")
    s_gamer = s_gamer.replace("Corte operativo: 28 de Lluvia, Año 1, 22:35", "Corte operativo: 22 de Floris, Año 1, 22:15 (conserva referencias históricas del 28 de Lluvia)")
    write(ROOT / "04_SISTEMAS/SISTEMA_THE_GAMER.md", s_gamer)
    append_section(
        "04_SISTEMAS/SISTEMA_THE_GAMER.md",
        "## Reglas consolidadas al 22 de Floris, Año 1, 22:15",
        """1. **Estado vigente:** Nivel **25**, Rango de Gremio **D**, **EXP `385 / 2.900`**, **HP `350 / 361`**, **MP `202 / 255`**, **Atributos `FUE 26 / VIT 29 / AGI 32 / INT 39 / PER 38 / SUE 33 / VOL 27`**, **1 punto libre sin asignar**, **dinero `5.334 C` (`5 O, 3 P, 34 C`)**, **`INVENTORY III · ≥ 30/150 PI` (80 casillas)**.
2. **Pasiva `Gamer's Growth` (2 de Floris):** multiplica `EXP ×3` en actividades reales (combates, exploración, recolección, oficios, investigación y grados del Bestiario) y `aprendizaje de habilidades ×2`. Las recompensas fijas o porcentuales de misiones y contratos gremiales no se multiplican de nuevo. El rango del gremio no bloquea el nivel de `THE GAMER`.
3. **Curva de EXP y fórmula de HP/MP:** requisito lineal de `+150 EXP` por nivel desde NV. 13 (`NV. 15 = 1.400 ... NV. 25 = 2.900`). Cada nivel desde NV. 15 suma **`+11 HP máx.` y `+11 MP máx.`** (`251/145` en NV. 15 → `361/255` en NV. 25), además de `+1` automático a los 7 atributos, `+1` al atributo rector de la subida y `+1` punto libre.
4. **Regla permanente de apertura de cofres (18 de Floris):** los cofres **Comunes, Poco Comunes y Raros** se abren automáticamente al recibirlos y su contenido se ingresa a `INVENTORY III`; los cofres **Épicos, Legendarios y Míticos** se guardan **cerrados** hasta orden expresa de Take. Los **Paquetes de supervivencia** no son cofres y se guardan cerrados.
5. **Renovación automática del Quest Log:** 3 misiones Diarias cada mañana al despertar (Fácil 5 %, Intermedia 10 % + cofre pequeño auto-abierto, Difícil 15 % + 1 sello de gacha + 1 paquete de supervivencia), 1 Semanal cada ciclo de 7 días (sin olvido) y 1 Mensual el día 1 de cada mes.
6. **`Dragon Mode` teatral estilo *Yakuza: Like a Dragon*:** transforma perceptivamente combates, mesas de apuestas y retos de taller en duelos JRPG con títulos nobiliarios cómicos (*«Su Majestad Croqueta I»*, *«Su Excelencia Pavel VI»*, *«Don Ebullicio XIII»*), desactivable en citas románticas para no estorbar.""",
    )

    append_section(
        "04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md",
        "## Historial de tiradas, pity y saldos al 22 de Floris, Año 1, 22:15",
        """- **Total histórico de tiradas:** **31 tiradas** (11 el 28 de Lluvia + 10 con sellos el 6 de Floris + 10 con sellos el 18 de Floris).
- **Sellos gratuitos disponibles al 22 de Floris, 22:15:** **`7 sellos de gacha`**.
- **Paquetes y cofres cerrados al 22 de Floris, 22:15:** **`5 paquetes de supervivencia cerrados`** y **`0 cofres cerrados`** (todos los cofres comunes/poco comunes/raros se abren automáticamente desde el 18 de Floris; el Cofre Épico mensual del 6 de Floris ya se abrió y entregó la `Lente Prismafásica del Alquimista`).
- **Contadores de garantía (Pity) vigentes al 22 de Floris, 22:15:**
  - **Épico:** **`3 / 10`** (faltan máx. 7 tiradas).
  - **Legendario:** **`4 / 30`** (faltan máx. 26 tiradas; se reinició en la tirada #6 del 18 de Floris al salir el `Sello de Afinidad Elemental`).
  - **Mítico:** **`21 / 100`** (faltan máx. 79 tiradas).
- **Objetos Legendarios en poder de Take (`2` intactos en estasis):**
  1. **`Núcleo de Evolución Dorado ×1`** (obtenido el 28 de Lluvia; tasado preliminarmente por Iosif en `50–80 O` y por Vera en `100+ O` certificado; sin vender ni usar).
  2. **`Sello de Afinidad Elemental ×1`** (obtenido en la tirada #6 del 18 de Floris; intacto y sin activar).
  - *(La `Píldora de Potencial` del 28 de Lluvia y la de la mensual del 6 de Floris ya fueron aplicadas en el historial de Agilidad al corte del 18 de Floris).*
- **Objetos Épicos en poder de Take (`4`):**
  1. **`Anillo de Flujo de Maná ×1`** (equipado en la mano derecha; estabiliza el flujo arcano fino en sinergia con la `Pulsera de Circulación Arcana B`).
  2. **`Grimorio de Viento Avanzado ×1`** (en estudio nocturno).
  3. **`Lente Prismafásica del Alquimista ×1`** (obtenida del Cofre Épico mensual el 6 de Floris).
  4. **`Concentración Mayor ×1`** (consumible épico obtenido el 6 de Floris).""",
    )

    append_section(
        "04_SISTEMAS/MACROS_CANONICOS_TAKE.md",
        "## Sincronización de rangos en macros al 22 de Floris, Año 1, 22:15",
        """Las macros `F1–F5`, `O1–O6`, `R1`, `T1` y `MESA VIVA` operan con los rangos evolucionados de Take al 22 de Floris:
- **`F1` / `F5` (Preparación / Análisis de enemigo):** invocan **`Observe VI` (`≥ 18 %`)**, `Lectura de Patrones I` (`≥ 64 %`) y el Bestiario regional (`5/9 en S`).
- **`F2` (Lancero Arcano):** encadena `Anillo Impulsor II` (`≥ 24 %`), `Manejo de Lanza II` (`≥ 68 %`), **`Espiral de Maná III` (`≥ 32 %`)**, **`Shuriken Arcano II` (`≥ 19 %`)** y **`Canalización en Movimiento II` (`≥ 17 %`)**, asistido por la `Pulsera de Circulación Arcana B` y el `Anillo de Flujo de Maná` (Épico).
- **`F3` / `O5` (Alquimista):** operan con **`Observe VI`**, **`Tasación V` (`≥ 48 %`)**, **`Alquimia V` (`≥ 75 %`)**, `Lente Prismafásica del Alquimista` y `Placa de decantación pétrea B`.
- **`F4` (Recolección activa en toda ruta):** opera con **`Observe VI`**, `Registro Botánico I` (`≥ 76 %`), **`Recolección IV` (`≥ 58 %`)** e **`INVENTORY III` (`80 casillas`)**.
- **`O2` (Peletería / Curtido):** opera con **`Desuello II` (`≥ 18 %`)**, `Curtido I` (`59 %`) y los `Guantes de Desuello Reforzados B`.
- **`O4` (Cocina y Sanguchería):** opera con **`Procesamiento III` (`22 %`)**, **`Cocina II` (`≥ 29 %`)**, la subtécnica **`Paladar Alquímico II` (`32 %`)**, el `Carrito Sanguchero Modular` y la **`Plancha Arcana I`** (`Encantamiento III · 39 %`).
- **`R1` (Farmeo integral):** opera con **`Loot de Monstruos II` (`≥ 15 %`)**, **`Desuello II` (`≥ 18 %`)**, **`Procesamiento III` (`22 %`)**, `Aprovechamiento Meticuloso I` (`≥ 92 %`) e **`INVENTORY III`**.
- **`MESA VIVA`:** opera con **`Conteo de Cartas III` (`29 %`)**, **`Memoria de Naipes II` (`92 %`)**, **`Cálculo de Probabilidades III` (`28 %`)** y **`Control de Riesgo III` (`43 %`)**.""",
    )

    append_section(
        "04_SISTEMAS/JUEGOS_DE_MESA_Y_MACROS.md",
        "## Sesión del 4 de Floris en *Las Cuatro Llaves* (Veintiuna Coronas contra Pavel)",
        """El **4 de Floris por la noche** (`00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md`), Take jugó dos tandas de *Veintiuna Coronas* ante el crupier veterano **Pavel** (*«Su Excelencia Pavel VI, Gran Conde de los Seis Mazos»* en `Dragon Mode`):
1. **Primera tanda (disciplinada con `MESA VIVA`):** 10 manos de apuesta mínima (`−5 C`) esperando zapato favorable y 1 apuesta fuerte con ventaja estadística (`+150 C`) → ganancia neta **`+145 C`**.
2. **Segunda tanda (revancha agresiva):** 3 manos de `100 C` perdidas contra 20 de la banca → pérdida **`−300 C`** (balance neto de la noche en mesa: **`−155 C`**).
3. **Progreso de habilidades de juego (con `Gamer's Growth ×2`):**
   - `Conteo de Cartas III`: `9 % → 25 % →` **`29 %`**
   - `Memoria de Naipes II`: `79 % → 86 % →` **`92 %`**
   - `Cálculo de Probabilidades III`: `18 % → 24 % →` **`28 %`**
   - `Control de Riesgo III`: `29 % → 35 % →` **`43 %`**""",
    )

    append_section(
        "04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md",
        "## Proyectos profesionales y cadenas productivas al 22 de Floris, Año 1",
        """1. **«El Tasador de Vălgrad» (inaugurado el 30 de Lluvia):**
   - Primer servicio formal en el tablón menor del gremio: clienta **Mara** (`+60 C` por diagnóstico de broche metálico). Requisitos de acreditación oficial consultados en ventanilla.
2. **Alquimia grado S y canal comercial con Lidia (30 de Lluvia – 6 de Floris):**
   - Venta de consumibles a la boticaria **Lidia** (`+540 C` el 30 de Lluvia), quien ofreció comprar futuros lotes propios verificados.
   - El **6 de Floris**, usando la `Placa de decantación pétrea B`, Take elaboró 9 pociones válidas y logró su **primera `Poción de recuperación pequeña de Calidad S`** (obra maestra sellada y conservada en `INVENTORY III`), subiendo `Alquimia V` a **`≥ 75 %`**.
3. **Herrería + Encantamiento → «La Sanguchería del Aventurero» (8–16 de Floris):**
   - Construcción con el herrero del Mercado Viejo del **`Carrito Sanguchero Modular — Prototipo I`** (4 módulos desmontables en 8 casillas de `INVENTORY III`, coste total `2O 2P 40C` = `2.240 C`) y creación de la **`Plancha Arcana I`** (`Encantamiento II → III · 39 %`, 3 zonas térmicas, apagado de emergencia, consumo `12 MP / 15 min`).
   - Inauguración legal el **16 de Floris** (permisos `2P 10C`, ventas brutas `3P 60C` por 8 unidades: 3 hamburguesas clásicas, 2 hotdogs y 3 papas doradas).
4. **Caza D-014 → Embutidos experimentales de jabalí (19–22 de Floris):**
   - De `51,00 kg` de carne de jabalí inspeccionada, Take usó `3,00 kg` + `1,00 kg` de grasa comprada para producir **40 salchichas** (Prototipos I y II). Tras 9 unidades ensayadas/degustadas, conserva en estasis **`31 salchichas experimentales`** y **`48,00 kg` de carne**.
   - **Bloqueo regulatorio vigente:** **sin autorización de venta al público todavía** (falta completar validación sanitaria específica para embutidos de caza ante el inspector del mercado). Estudio de costos del 22 de Floris: costo `18 C`, precio `30 C`, margen `12 C`.
5. **Caza D-014 → Curtido y futura peletería propia (19–22 de Floris):**
   - **2 pieles de jabalí de crin negra** limpiadas y descarnadas con `Guantes de Desuello Reforzados B` el 20 de Floris (`Curtido I → 59 %`). Al cierre del 22 de Floris **permanecen en las cubas de curtiente bajo custodia del taller del curtidor** (aún no son cuero terminado; bocetos listos: cinturón de herramientas o brazal protector).""",
    )

    # -------------------------------------------------------------------------
    # 4. 05_CONTINUIDAD (Ledgers, Inventario, Cronología, Discrepancias)
    # -------------------------------------------------------------------------
    ledger_stats = """# Estadísticas vigentes — 22 de Floris, Año 1, 22:15

**Corte rector único:** `22 de Floris, Año 1 · 22:15` — habitación de Take en Vălgrad, Take DESPIERTO.

| Parámetro | Valor confirmado |
|---|---|
| Nivel / Rango gremial | **Nivel 25 · Rango D** |
| EXP | **385 / 2.900** (faltan 2.515 EXP para NV. 26; curva lineal +150 EXP/nivel) |
| HP / MP | **350 / 361 HP** · **202 / 255 MP** (+11 HP y +11 MP por nivel desde NV. 15) |
| Atributos (NV. 25) | **FUE 26 · VIT 29 · AGI 32 · INT 39 · PER 38 · SUE 33 · VOL 27** |
| Puntos libres | **1** (obtenido al subir a NV. 25 el 22 de Floris) |
| Pasivas | `Gamer's Body MAX`, `Gamer's Mind MAX`, **`Gamer's Growth`** (EXP ×3 actividades, Habilidades ×2) |
| INVENTORY | **III · ≥ 30/150 PI (80 casillas)** |

## Historial de ascensos de nivel y atributos (28 de Lluvia → 22 de Floris)

| Fecha | Nivel | EXP al corte | FUE | VIT | AGI | INT | PER | SUE | VOL | Ptos. libres | Hito y asignación |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 28 Lluvia · 22:35 | 15 | 1.331/1.400 | 16 | 19 | 19 | 24 | 23 | 18 | 16 | 0 | Corte previo (`HP 251 / MP 145`) |
| 30 Lluvia · 22:05 *(conciliado)* | 16 | 571/1.550 | 17 | 20 | 21 | 25 | 24 | 19 | 17 | 1 | `+1` gral. + `+1 AGI`; cierre mensual de Lluvia (`HP 262 / MP 156`) |
| 2 Floris · 22:20 | 17 | 318/1.700 | 18 | 21 | 22 | 26 | 26 | **22** | 18 | 0 | `+1` gral. + `+1 PER`; desbloquea `Gamer's Growth`; asigna **+2 SUE** (`HP 273 / MP 167`) |
| 4 Floris · 23:50 | 18 | 263/1.850 | 19 | 22 | 23 | 27 | 28 | 23 | 19 | 1 | `+1` gral. + `+1 PER` tras E-242/E-243 (`HP 284 / MP 178`) |
| 6 Floris · 23:25 | 19 | 994/2.000 | 20 | 23 | 24 | **31** | 29 | 24 | 20 | 0 | `+1` gral. + `+1 INT` (1.ª poción S y mensual); asigna **+2 INT** (`HP 295 / MP 189`) |
| 11–18 Floris | 22 | 2.334/2.450 | 23 | 26 | 27 | 35 | 33 | **30** | 24 | 0 | Ascensos NV. 20, 21 y 22; asigna **+3 SUE** (`HP 328 / MP 222`) |
| 19 Floris · 22:00 | 23 | 1.796/2.600 | 24 | 27 | 28 | 36 | 35 | 31 | 25 | 1 | `+1` gral. + `+1 PER` en contrato D-014 (`HP 339 / MP 233`) |
| 20 Floris · 22:30 | 24 | 516/2.750 | 25 | 28 | **31** | 38 | 36 | 32 | 26 | 0 | `+1` gral. + `+1 INT` (Bestiario S jabalí); asigna **+2 AGI** (`HP 350 / MP 244`) |
| **22 Floris · 22:15** | **25** | **385/2.900** | **26** | **29** | **32** | **39** | **38** | **33** | **27** | **1** | `+1` gral. + `+1 PER` tras D-016 y diarias (`HP 350/361 · MP 202/255`) |

Tabla completa de las 45 habilidades: [[REGISTRO_HABILIDADES_ACTUAL_TAKE]].
"""
    prepend_history("05_CONTINUIDAD/LEDGER_ESTADISTICAS_TAKE_AÑO1.md", ledger_stats)

    ledger_econ = """# Economía vigente — 22 de Floris, Año 1, 22:15

**Saldo líquido confirmado:** **`5.334 C` (`5 oros, 3 platas y 34 cobres` ≈ `S/ 426,72`)**.  
**Escala oficial fijada por Max:** `1 cobre = S/ 0,08` · `1 plata = 100 C = S/ 8,00` · `1 oro = 10 platas = 1.000 C = S/ 80,00`.

## Libro Mayor de movimientos (28 de Lluvia, 22:35 → 22 de Floris, 22:15)

| Fecha | Concepto | Delta (C) | Saldo (C) | Equivalencia |
|---|---|---:|---:|---|
| **28 Lluvia · 22:35** | Saldo al corte anterior | — | **4.454** | 4 O, 4 P, 54 C |
| 29 Lluvia | Almuerzo (−22 C) y cena de 2.ª cita con Sabina en *La Mesa del Olmo* (−390 C) | −412 | 4.042 | 4 O, 0 P, 42 C |
| **30 Lluvia (Cierre de mes)** | Desayuno (−120), tasación a Mara (+60), venta a Lidia (+540), drops (+24), contratos E-234/235/236 (+1.060), cena (−180) | +1.384 | **5.426** | **5 O, 4 P, 26 C** |
| 1 Floris | Desayuno (−120), comida en ruta (−70), drops (+21), contratos E-237/238 (+730), cena (−210) | +351 | 5.777 | 5 O, 7 P, 77 C |
| 2 Floris | Desayuno (−100), comida (−40), drops (+33), contratos E-239/240 (+980), cena (−170) | +703 | 6.480 | 6 O, 4 P, 80 C |
| 3 Floris | Desayuno (−75), drops (+16), almuerzo (−65), contrato E-241 (+330), cena (−130) | +76 | 6.556 | 6 O, 5 P, 56 C |
| 4 Floris | Contratos E-242/243 (+400), cena y bebida (−155), *Veintiuna Coronas* (+145 y −300 = −155) | +90 | 6.646 | 6 O, 6 P, 46 C |
| 5 Floris | Desayuno (−80), contratos E-244/245 (+410), taller alquímico (−48), cena (−120) | +162 | 6.808 | 6 O, 8 P, 08 C |
| **6 Floris · 23:25** | Desayuno (−85), almuerzo (−75), taller alquímico (−150), baño/arreglo (−45), cita con Rada (−50 sidra y −40 pastelitos) | −445 | **6.363** | **6 O, 3 P, 63 C** |
| 7–17 Floris | Contratos E-246..E-251 (+1.840 C), construcción de Carrito Sanguchero y Plancha Arcana I (−2.240 C y materiales), cata herbolaria, permisos del puesto (−210 C), ventas piloto de la Sanguchería (+360 C) y manutención | −1.929 | 4.434 | 4 O, 4 P, 34 C |
| 18 Floris | Venta de excedentes menores (+130 C concil.) y práctica en patio/cena (−37 C sobre saldo 4.434 C) | −37 | 4.397 | 4 O, 3 P, 97 C |
| 19 Floris | Contrato **D-014** (+400 C) menos inspección de carne, grasa, tripas e insumos de salchichas (−200 C) | +200 | 4.597 | 4 O, 5 P, 97 C |
| 20 Floris | Gastos de molino de especias, insumos del Prototipo II de salchichas, taller de curtido y comidas | −211 | 4.386 | 4 O, 3 P, 86 C |
| 21 Floris | Pastelillos de miel y canela para Rada + desayuno (−42 C), cobro de **D-015** (+600 C), cena (−35 C) | +523 | 4.909 | 4 O, 9 P, 09 C |
| **22 Floris · 22:15** | Cobro de **D-016** (+500 C) menos desayuno, almuerzo y cena del día (−75 C) | +425 | **5.334** | **5 O, 3 P, 34 C** |

Ver [[CONCILIACION_22_FLORIS_A1]] y [[CIERRE_MENSUAL_LLUVIA_A1]].
"""
    prepend_history("05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md", ledger_econ)

    inventario_misiones = """# Inventario, misiones y proyectos — 22 de Floris, Año 1, 22:15

**Almacenamiento activo:** **`INVENTORY III · ≥ 30/150 PI`** (`80 casillas`, conservación en estasis de perecederos).

## 1. Equipo activo e inventario verificado al 22 de Floris, 22:15

| Categoría / Objeto | Cantidad / Estado confirmado |
|---|---|
| **Equipo en uso** | Lanza de Take · **`Pulsera de Circulación Arcana B`** (+5 pp estabilidad de canalización fina) · **`Anillo de Flujo de Maná` (Épico, mano derecha)** · `Guantes de Desuello Reforzados B` (Raro, para desuello/curtido) |
| **Objetos Legendarios (`2` intactos)** | **`Núcleo de Evolución Dorado ×1`** (tasado en 50–100+ O; sin vender ni usar) · **`Sello de Afinidad Elemental ×1`** (obtenido el 18 de Floris; intacto y sin activar) |
| **Objetos Épicos (`4`)** | **`Anillo de Flujo de Maná ×1`** (equipado) · **`Grimorio de Viento Avanzado ×1`** (en estudio) · **`Lente Prismafásica del Alquimista ×1`** (del cofre épico mensual del 6 de Floris) · **`Concentración Mayor ×1`** |
| **Artefactos, libros y catalizadores Raros** | **`Condensador de Maná B ×1`** (amortigua oscilaciones en circuitos; no genera MP) · `Placa Térmica Reutilizable C ×1` · `Placa de decantación pétrea B ×1` · `Manual de Técnicas Compuestas vol. I ×1` · `Fundamentos del Viento: Corrientes y Circulación ×1` · `Pergamino de control eólico ×1` · `Pergaminos de Concentración ×2` · `Cristales de Enfoque Azul ×3` (1 del 28 Lluvia + 2 del 18 Floris) · `Fragmentos de Núcleo Eólico ×3` · `Esquirla de Eco ×1` · `Núcleo de Musgo Condensado ×1` · `Glándula de ceniza ×1` · 4 reliquias históricas de Fletcher (`Anillo de Brillo Residual`, `Broche de Calor Tenue`, `Colgante de Brisa Ligera`, `Hebilla de Protección Rota`) |
| **Activos de «La Sanguchería del Aventurero» (`8 casillas`)** | `Módulo A1: Soporte metálico plegable` (1 casilla) · `Módulos B y C: Bastidor divisible en 2 secciones + 2 ruedas desmontables` (6 casillas) · `Módulo D: Plancha desmontable de hierro 40×25 cm con Plancha Arcana I integrada` (1 casilla; consume `12 MP cada 15 min`) |
| **Carne y salchichas de jabalí en estasis** | **`48,00 kg` de carne de jabalí de crin negra inspeccionada** · **`31 salchichas experimentales de jabalí`** (Prototipos I y II; **SIN autorización de venta comercial todavía**, 0 vendidas; costo estimado 18 C, precio propuesto 30 C, margen 12 C) |
| **Pieles en taller de curtido (fuera de INVENTORY)** | **`2 pieles de jabalí de crin negra`** limpiadas y descarnadas, **sumergidas en cubas de curtiente bajo custodia del taller del curtidor** desde el 20 de Floris (aún no son cuero terminado; diseños previstos: cinturón de herramientas o brazal protector) |
| **Alquimia, botánica y supervivencia** | **10 pociones HP pequeñas verificadas (`1 de Calidad S` obra maestra sellada, `2 A`, `5 B`, `2 C`)** · pociones de maná menores · hierbas y flores clasificadas (`Caléndula comestible`, `Salvia de roca`, `Estrellita de ribera`, `Campanilla azul de ribera`, `Mora de sol`, `Bálsamo de ribera`, `Tomillo serrano`, `Melisa de ladera`) · 9 raciones secas · 2 bolsitas de sal · 6 vendas limpias · 1 antiséptico · 3 ungüentos C · 1 capa impermeable C · 1 funda impermeable C · 1 cantimplora reforzada C · 3 filtros de tela · útiles de cartografía, costura y herrería |
| **Gacha y contenedores cerrados** | **`7 sellos gratuitos de gacha`** disponibles · **`5 paquetes de supervivencia cerrados`** · **`0 cofres cerrados`** (regla del 18 de Floris: comunes/poco comunes/raros se abren automáticamente; épicos/legendarios/míticos se guardan cerrados) · Pity: **Épico `3/10`, Legendario `4/30`, Mítico `21/100`** |

## 2. Estado de Misiones y Contratos al 22 de Floris, 22:15

- **Contratos del Gremio:**
  - Todos los contratos de Rango E (`E-231` a `E-251`) y los tres primeros contratos de **Rango D** (**`D-014`**, **`D-015 · El Paso de las Canteras`** [+600 C, +210 EXP el 21 de Floris] y **`D-016 · Vigilancia del Cauce Bajo`** [+500 C, +185 EXP el 22 de Floris]) están **100 % completados, validados por Rada y cobrados**.
- **Misiones Diarias (22 de Floris):** **3/3 completadas y cobradas** (`137 + 275 + 412 = +824 EXP`). Se renuevan al amanecer del 23 de Floris.
- **Misión Semanal vigente (`21–27 de Floris · El Maestro de los Oficios y la Caza`):** **Activa en `2/5` objetivos** (recompensa al completar los 5: `690 EXP + 3 sellos de gacha + 1 cofre raro`, **aún no cobrada**):
  1. *Maestría del Bestiario (1 nueva especie a S):* **COMPLETADO** (`Escarabajo pétreo → S` el 21 de Floris).
  2. *Aventurero de rango D (2 contratos nuevos validados):* **COMPLETADO (`2/2`: `D-015` y `D-016`)**.
  3. *El Comerciante Innovador (completar validación sanitaria de salchichas y realizar jornada de ventas):* **Pendiente**.
  4. *Del cuero al equipo (terminar curtido de las 2 pieles de jabalí y fabricar 1 artículo con cuero propio):* **Pendiente**.
  5. *Disciplina del Lancero Arcano (5 noches de entrenamiento mágico y meditación):* **En progreso (`2/5` noches: 21 y 22 de Floris)**.
- **Misión Mensual de Floris (`Maestro del Bestiario E`):** recompensa principal cobrada el 6 de Floris (no volver a pagar); seguimiento de maestría regional en **`5/9 especies en grado S`** (`Rata de musgo`, `Lagarto de ceniza`, `Escarabajo cristalino menor`, `Jabalí de crin negra`, `Escarabajo pétreo`). Faltan 4 especies para completar las 9/9 en S: `Serpiente de junco` (B), `Sapo de pedregal` (B), `Murciélago de veta` (C) y `Lobo de niebla menor` (C).
"""
    prepend_history("05_CONTINUIDAD/INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md", inventario_misiones)

    cronologia_22_floris = """# Cronología vigente — extensión 29 de Lluvia al 22 de Floris, Año 1

| Fecha / Tramo | Hito causal y consecuencia verificada |
|---|---|
| **29 Lluvia** | Escala monetaria oficial (`1 C = S/ 0,08`, `1 P = 100 C`, `1 O = 1.000 C`); tasación preliminar del Núcleo Dorado con Iosif y Vera; práctica matinal; **2.ª cita completa con Sabina** (*La Copa de Cobre*, baile en el Mercado Viejo, cena en *La Mesa del Olmo* `−390 C`, abrazo en la fuente; **`Sabina 77 → 80/100`**). |
| **30 Lluvia (Cierre de mes)** | Servicio «El Tasador de Vălgrad» (Mara `+60 C`); venta a boticaria Lidia (`+540 C`); ascenso D pasa a evaluación final; contratos `E-234`, `E-235` y `E-236` (`+1.060 C` + `24 C` drops); **cierre mensual de Lluvia** con **`5.426 C`** y ascenso conciliado a **NV. 16 (`571/1.550 EXP`)**. |
| **1–2 Floris** | Contratos `E-237` a `E-240`; evolución de **`Desuello I → II`**; desbloqueo permanente de **`Gamer's Growth`** (`EXP ×3` actividades, `Habilidades ×2`) y tabla lineal `+150 EXP/nivel`; ascenso a **NV. 17** y asignación de **`+2 SUE` (`20 → 22`)**. |
| **3 Floris** | Contrato `E-241`; evolución de **`Loot de Monstruos I → II`** e **`INVENTORY II → III (80 casillas)`**; **1.er Bestiario S (`Rata de musgo`)**; nota manuscrita de baile a Rada y respuesta de ella pidiendo invitación formal. |
| **4 Floris** | Evolución de **`Observe V → VI`**; invitación formal a Rada (`61 → 63/100`); contratos `E-242` y `E-243` (sapo y serpiente); ascenso a **NV. 18**; noche en *Las Cuatro Llaves* contra Pavel (`+145 C` y `−300 C`, neto `−155 C`; suben Conteo III 29 %, Memoria II 92 %, Probabilidades III 28 %, Riesgo III 43 %) y charla con Sabina. |
| **5–6 Floris** | Contratos `E-244` y `E-245` (9/9 especies E avistadas); elaboración de la **1.ª Poción HP pequeña de Calidad S** (`Alquimia V · 69 %`); cobro de mensual (`+775 EXP`, 5 sellos, cofre épico → **`Lente Prismafásica del Alquimista`**, Píldora de Potencial); ascenso a **NV. 19** (`+2 INT`); **1.ª cita de baile con Rada en el Mercado Viejo y paseo por el puente antiguo** (**`Rada 63 → 70/100`**, sueña con escribir/ilustrar un libro sobre la historia y mapas de los barrios antiguos de Vălgrad); 10 tiradas de gacha con sellos (`Anillo de Flujo de Maná`, `Grimorio de Viento Avanzado`). |
| **7–11 Floris** | Caza de jabalí y contratos `E-246` a `E-249`; desbloqueo de **`Paladar Alquímico I → II`** y *Hamburguesa floral de jabalí* (`+1 Vigor · 30 min`); co-diseño con el herrero de los 4 módulos del **`Carrito Sanguchero Modular`** (8 casillas en `INVENTORY III`, `2.240 C`) y creación de la **`Plancha Arcana I`** (`Encantamiento II → III`, `12 MP / 15 min`). |
| **12–17 Floris** | Evolución de **`Espiral de Maná II → III`**, **`Shuriken Arcano I → II`** y **`Canalización en Movimiento I → II`**; **2.º Bestiario S (`Lagarto de ceniza`, 13 Floris)** y **3.er Bestiario S (`Escarabajo cristalino menor`, 17 Floris)**; visita a Sabina el 15 de Floris (`80 → 81/100`); inauguración legal de **«La Sanguchería del Aventurero»** el 16 de Floris (`+360 C` brutos, visita de Sabina); **ascenso oficial a Rango D** entregado por Rada el 16 de Floris; ascensos hasta **NV. 22**. |
| **18 Floris** | Consolidación de la fórmula **`+11 HP / +11 MP` por nivel** y de la **regla de apertura automática de cofres comunes/poco comunes/raros**; asignación de **`+3 SUE`**; 10 tiradas de gacha con sellos (**`Sello de Afinidad Elemental` Legendario**). |
| **19 Floris** | Cumplido a Rada (`70 → 71/100`); primer contrato de Rango D **`D-014 · Rastros de la Meseta`** (`+400 C`, `+150 EXP`, 2 jabalíes → `51,00 kg` de carne + `2 pieles`); ascenso a **NV. 23**; cobro de semanal `14–20 Floris` (`Guantes de Desuello Reforzados B`); elaboración del Prototipo I de 20 salchichas de jabalí (`Cocina II · 20 %`, `Procesamiento III · 15 %`). |
| **20 Floris** | Elaboración del Prototipo II de 20 salchichas de jabalí (`Cocina II · 29 %`, `Procesamiento III · 22 %`, `Paladar Alquímico II · 32 %`); inspector exige validación sanitaria específica antes de vender embutidos de caza; limpieza, descarnado y colocación de las **2 pieles de jabalí en cubas de curtiente bajo custodia del curtidor** (`Curtido I +12 pp`); **4.º Bestiario S (`Jabalí de crin negra`)**; descarte sanitario de carne de lagarto y lobo; ascenso a **NV. 24** y asignación de **`+2 AGI`**; visita nocturna a Sabina (`81 → 82/100`). |
| **21 Floris** | Emisión de la semanal `21–27 de Floris · El Maestro de los Oficios y la Caza`; regalo de 3 pastelillos de miel y canela + cumplido a Rada (**`71 → 73/100`**); ejecución y cobro del contrato **`D-015 · El Paso de las Canteras`** (`+600 C`, `+210 EXP`) y **5.º Bestiario S (`Escarabajo pétreo`)**; ensayo de 2 salchichas en la `Plancha Arcana I` (quedan **31 salchichas** y **48,00 kg de carne**); noche `1/5` de disciplina mágica. |
| **22 Floris · 22:15 (Presente)** | Ejecución y cobro del contrato **`D-016 · Vigilancia del Cauce Bajo`** (`+500 C`, `+185 EXP`; completa `2/2` contratos D de la semanal); diarias `3/3` cobradas (`+824 EXP`); **ascenso a Nivel 25 (`385/2.900 EXP`, `1 punto libre`)**; estudio económico de las salchichas (costo `18 C`, precio `30 C`, margen `12 C`, venta aún pendiente de validación sanitaria); verificación de que las **2 pieles siguen en tratamiento en las cubas del curtidor**; noche `2/5` de entrenamiento mágico y meditación completada (`HP 350/361`, `MP 202/255`, **`5.334 C`**). |

Fuentes íntegras: `00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` y `00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md`.
"""
    prepend_history("05_CONTINUIDAD/CRONOLOGIA_MAESTRA_TAKE_AÑO1.md", cronologia_22_floris)

    contradicciones_22_floris = """# Conciliación de discrepancias — 29 de Lluvia al 22 de Floris, Año 1

- **Una sola continuidad cronológica por meses:** Albor 1–31 → Bruma 1–28 → Verdalia 1–31 → Lluvia 1–30 (cerrado el 30 de Lluvia, 22:05) → Floris 1–22 (corte vigente: **22 de Floris, Año 1 · 22:15**). Aunque el tercer archivo de exportación se llame `Isekai THE GAMER 29 de lluvia - 6 de Floris año1.md`, su contenido real empalma el **6 de Floris a las 23:25** y avanza hasta el **22 de Floris a las 22:15**.
- **Empalmes verificados sin doble cobro:**
  1. Empalme del `28 de Lluvia, 22:35` (`isekai the gamer, 27 de lluvia.md` `L17883` → `ISEKAI THE GAMER 29 de LLuvia año 1.md` `L1–327` verificación, `L329` inicio del 29 de Lluvia).
  2. Frontera mensual `30 de Lluvia, 22:05` → `1 de Floris, 06:30` dentro de `ISEKAI THE GAMER 29 de LLuvia año 1.md` (`L8996` / `L8997`).
  3. Empalme del `6 de Floris, 23:25` (`ISEKAI THE GAMER 29 de LLuvia año 1.md` `L21664` → `Isekai THE GAMER 29 de lluvia - 6 de Floris año1.md` `L1–263` verificación, `L265` paso al 7 de Floris).
- **Fórmula de HP/MP máximos consolidada:** En los primeros días de Floris los paneles mantuvieron temporalmente `251 HP / 145 MP` mientras se definía la fórmula; el 18 de Floris (`F2 L15127, L15163–15202`) quedó consolidada retroactivamente y hacia adelante la regla de **`+11 HP máx.` y `+11 MP máx.` por nivel desde NV. 15** (`NV. 25 = 361 HP / 255 MP`).
- **Duplicado nominal en tandas de gacha (6 y 18 de Floris):** Tanto la tirada múltiple del 6 de Floris como la del 18 de Floris nombraron `Anillo de Flujo de Maná` y `Grimorio de Viento Avanzado`; el inventario consolidado final del 18–22 de Floris contabiliza **1 ejemplar activo** de cada uno, lo que se adopta como saldo operativo dejando constancia documental del duplicado.
- **Estado real de las salchichas y pieles de jabalí al 22 de Floris:**
  - Las **31 salchichas experimentales** y los **48,00 kg de carne de jabalí** en estasis **NO tienen permiso de venta comercial todavía** (falta la validación sanitaria específica de embutidos de caza).
  - Las **2 pieles de jabalí** **NO son cuero terminado todavía** (siguen en tratamiento en las cubas bajo custodia del taller del curtidor).
- **Cortafuegos de identidad:** Rada Mirescu (`73/100`) solo conoce el nombre **Take**; Sabina (`82/100`) conoce el nombre **Jhonatan** (el desliz puntual de `F1 L15693` donde dijo «Take» quedó corregido en `F2`). Ninguna conoce `THE GAMER`.
"""
    prepend_history("05_CONTINUIDAD/RAMAS_Y_CONTRADICCIONES_TAKE_AÑO1.md", contradicciones_22_floris)

    # -------------------------------------------------------------------------
    # 5. 07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md
    # -------------------------------------------------------------------------
    append_section(
        "07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md",
        "## Correcciones autorales 29 de Lluvia – 22 de Floris, Año 1",
        """1. **Escala monetaria real con Platas y Oros (`F1 L739, L3827`):** `1 cobre = S/ 0,08`, `1 plata = 100 C = S/ 8,00`, `1 oro = 1.000 C = S/ 80,00`. No expresar todos los precios solo en cobres sueltos; usar platas para comidas completas, cenas en restaurantes, posadas e insumos de taller, y oros para tasaciones mayores, núcleos o estructuras. Mostrar siempre la equivalencia (`X oros, Y platas, Z cobres`).
2. **Progresión Isekai fluida (`Gamer's Growth`, `F1 L12579–12895`):** mantener activo el multiplicador permanente `EXP ×3` en actividades verificables y `Habilidades ×2` en práctica real, con umbral lineal de `+150 EXP` por nivel y `+11 HP / +11 MP` por nivel.
3. **`Dragon Mode` estilo *Yakuza: Like a Dragon* (`F1 L14751`):** presentar combates, jefes de mesa de casino y retos de taller con títulos nobiliarios cómicos y escenografía exagerada de JRPG, desactivándolo cuando Take esté en una cita romántica o conversación íntima.
4. **Protocolo naturalista del Bestiario (`F1 L14751`):** investigar primero con `Observe VI` (`F1/F5`) y recolectar con `F4` antes de abatir criaturas solo cuando sea necesario para el estudio o contrato. Mantener drops duales: caída probabilística del Sistema (monedas e ítems raros) + despiece físico `R1`.
5. **Regla de cofres y Quest Log (`F2 L14369, L17837`):** abrir automáticamente al recibirlos los cofres comunes, poco comunes y raros; guardar cerrados los cofres épicos, legendarios y míticos y los paquetes de supervivencia. Generar sin olvido las 3 misiones diarias cada mañana, la semanal cada ciclo de 7 días y la mensual el día 1 de cada mes.
6. **Moderación y género en muletillas (`F1 L14265, L17067`):** «papi» solo con hombres o con el Sistema; «mami» solo con mujeres de confianza, y ambos **con moderación**, sin saturar los diálogos. Respetar el cortafuegos de nombres: para **Rada** es **Take**; para **Sabina** es **Jhonatan**.""",
    )

    print("Paso 2B (01_CANON, 02_MUNDO, 04_SISTEMAS, 05_CONTINUIDAD, 07_ROLEPLAY) completado.")

if __name__ == "__main__":
    main()


# --- PARTE 2C ---
# -*- coding: utf-8 -*-
from pathlib import Path
import shutil

ROOT = Path(r"c:\Users\Max\Documents\Codex\Nucleo_sawardo\NUCLEO_TAKE")


def write_text(rel: str, content: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def append_once(rel: str, marker: str, block: str) -> None:
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    if marker in text:
        return
    path.write_text(text.rstrip() + "\n\n" + block.strip() + "\n", encoding="utf-8")


TAKE_GAMER_MD = """# Take / Jhonatan — Protagonista (`THE GAMER`)

## 1. Identidad estable

- **Nombre real:** Jhonatan (solo revelado en confianza personal alta: Ilinca, Ana, Doru y Sabina).
- **Alias público y aventurero:** Take (usado en el Gremio de Vălgrad, posadas, mercado, herrería, curtiduría y ante Rada Mirescu).
- **Edad aparente / física:** joven adulto, complexión atlética ganada por entrenamiento progresivo, manos curtidas por cocina, desuello y manejo de daga y escudo.
- **Origen:** Tierra (Perú; usa internamente conversión mental a soles `S/` con tasa fija `1 C = S/ 0,08`, `1 plata = S/ 8,00`, `1 oro = S/ 80,00`).
- **Naturaleza del poder:** portador exclusivo del sistema `THE GAMER` en la rama `TAKE_GAMER_A1` (invocado como héroe en el Reino de Moldavia, continente de Altea, Año 1).

## 1.1 Voz y comportamiento

Práctico, observador, calculador con costos y márgenes, pero cercano, bromista y detallista en el trato cotidiano. Combina mentalidad de jugador (optimización de EXP, farmeo seguro, macros, análisis con `Observe`, lectura metódica de grimorios) con oficios reales (cocina callejera, sanguchería/hamburguesería, carnicería de caza, embutidos experimentales y curtiduría). Cuida estrictamente su secreto de `THE GAMER` fuera de `PARTY`.

## 2. Estado vigente — 22 de Floris, Año 1 · 22:15

- **Ubicación:** Habitación de Take en la posada de Vălgrad, Moldavia (despierto tras práctica mágica y meditación nocturna `2/5`).
- **Nivel:** **25** (`EXP 385 / 2.900`, faltan `2.515 EXP` para NV 26; curva lineal `+150 EXP/nivel` desde NV 13).
- **Rango de Gremio:** **D** (ascenso acreditado y entregado por Rada Mirescu el `16 de Floris`).
- **HP / MP:** **HP `350 / 361`** · **MP `202 / 255`** (fórmula base desde NV 15: `+11 HP` y `+11 MP` por nivel).
- **Atributos:** **FUE `26` · VIT `29` · AGI `32` · INT `39` · PER `38` · SUE `33` · VOL `27`** · **Puntos libres sin asignar: `1`** (obtenido al subir a NV 25 el 22 de Floris).
- **Pasivas de sistema:** `Gamer's Body MAX` · `Gamer's Mind MAX` · **`Gamer's Growth`** (`EXP ×3` en actividades reales; aprendizaje de habilidades `×2`; no remultiplica recompensas fijas ni porcentuales de misiones/contratos).
- **Dinero líquido:** **`5.334 C` (`5 oros, 3 platas y 34 cobres` ≈ `S/ 426,72`)**.
- **Gacha y contenedores:** **`7` sellos gratuitos de gacha** · **`5` paquetes de supervivencia cerrados** · **`0` cofres cerrados** · Pity acumulado tras 31 tiradas: **Épico `3/10`, Legendario `4/30`, Mítico `21/100`**.
- **Habilidades registradas:** **45** (`Observe V`, `Inventario III`, `Disparo de Maná III`, `Bola de Fuego III`, `Chispa III`, `Curación Menor III`, `Cuerpo a Cuerpo III`, `Dominio de Daga III`, `Sigilo III`, `Desuello y Carnicería III`, `Lanzamiento de Daga III`, etc.).

## 3. Cronología canónica — Año 1

### Albor, Bruma y Verdalia (Días 1–90)
- Despertar en Cernova, trabajo en *La Vela de Abedul* con Ilinca, Doru y Ana; formación de `PARTY` y `Visión RPG Compartida I`.
- Desarrollo del menú callejero, sanguchería y fondos iniciales; viaje a Vălgrad y registro en el Gremio de Aventureros.

### Lluvia (Días 1–30; cierre mensual ejecutado)
- **1–27 de Lluvia:** Contratos `E-001` a `E-022`, ascenso a Nivel 15, compra de equipo en Vălgrad, vínculos con Sabina (`77/100`) y Rada (`56/100`), desbloqueo de `Gacha Dimensional` y `Dragon Mode`.
- **27–28 de Lluvia:** Cierre del 27 de Lluvia (NV 15, `675/1.400 EXP`, `6.077 C`) y jornada del 28 de Lluvia (`E-023` y `E-024`, NV 16 `720/1.550 EXP`, `6.823 C`, Rada sube a `61/100`, cita acordada con Sabina).
- **29 de Lluvia:** `E-025`, `E-026` y `E-027`; sube a NV 17; **2.ª cita completa con Sabina (`80/100`)** con trucos de monedas, baile y cena en *La Mesa del Olmo*.
- **30 de Lluvia:** `E-028`, `E-029` y `E-030` (30 contratos E acumulados); cobro de semanal `28 Lluvia – 4 Floris` (`+400 EXP`, `+3 sellos`, `+1 cofre poco común`); sube a NV 18 (`303/1.850 EXP`, `8.250 C`).

### Floris (Días 1–22; corte actual)
- **1–2 de Floris:** Activación de misión mensual de Bestiario E (`0/9 S`); contratos `E-031` a `E-035`; obtención permanente de **`Gamer's Growth`** (2 de Floris).
- **3–6 de Floris:** Contratos `E-036` a `E-040`; invitación a Rada (`63/100`); completado y cobro de la **Misión Mensual de Floris** el 6 de Floris (`+1.250 EXP`, `+5 sellos`, `+1 cofre raro`); **1.ª cita completa con Rada (`70/100`)** en la feria de baile del Mercado Viejo y el puente antiguo; sube a NV 20 (`980/2.150 EXP`, `10.175 C`).
- **7–16 de Floris:** Contratos `E-041` a `E-043`, `D-001` a `D-011`; compra e inauguración del **carrito sanguchero móvil** en la Plaza del Mercado Viejo (15–16 de Floris, Sabina sube a `81/100`); tiradas de gacha de 10 sellos (7 y 13 de Floris, obteniendo `Anillo de Brisa Menor B`, `Capa Corta de Guardabosques B`, `Guantes de Desuello Reforzados B`, `Manual de Posturas de Guardia B` y `Piedra de Afilar de Veta Fina C`); **ascenso oficial a Rango D** entregado por Rada el 16 de Floris; sube a NV 23.
- **17–20 de Floris:** Contratos `D-012` a `D-014`; corrección de fórmula HP/MP (`+11/+11` desde NV 15) y regla de cofres el 18 de Floris; aprovechamiento integral de 2 jabalíes de crin negra (`48 kg` de carne inspeccionada, 2 pieles en curtiduría, Prototipos I y II de 40 salchichas experimentales); Rada sube a `71/100` (19 de Floris) y Sabina a `82/100` (20 de Floris); sube a NV 24.
- **21–22 de Floris:** Apertura de la semanal `El Maestro de los Oficios y la Caza` (`2/5`); contrato `D-015` (21 de Floris, `Escarabajo pétreo` en rango S, `5/9` del bestiario E, Rada sube a **`73/100`** tras regalo de pastelillos y cumplido directo); contrato `D-016` (22 de Floris, `+500 C`, `+185 EXP`); subida a **Nivel 25** (`385/2.900 EXP`, `1` punto libre sin asignar, `5.334 C`).

## 4. Evolución causal

Take ha transitado de aventurero novato de Rango E centrado en supervivencia inmediata a aventurero de **Rango D (Nivel 25)** con una cadena productiva propia en Vălgrad: caza selectiva con `Desuello y Carnicería III`, conservación perfecta en `INVENTORY III`, procesamiento cárnico (hamburguesas listas y salchichas de jabalí en fase de validación sanitaria) y curtiduría artesanal en marcha. En combate combina emboscada con `Sigilo III`, apertura mágica (`Bola de Fuego III`, `Chispa III`, `Disparo de Maná III`) y remate preciso con `Daga de Acero Templado del Gremio (C)` y `Escudo Redondo de Roble Herrajeado (D)`.

## 5. Relaciones vivas

| Persona | Afinidad / Estado | Lo que sabe de Take | Límite / Hilo activo |
|---|---|---|---|
| **Sabina** | **`82/100`** · Interés romántico mutuo en crecimiento | Lo conoce como **Jhonatan** (y Take); sabe de su carrito sanguchero y pruebas de salchichas | Desconoce `THE GAMER`. Pendiente **3.ª cita** (ella invita y elige lugar) y proyecto de cafetería propia |
| **Rada Mirescu** | **`73/100`** · Interés afectivo/romántico naciente y confianza gremial | Solo lo conoce como **Take**; conoce su ascenso a Rango D y sus registros de bestiario | Desconoce el nombre **Jhonatan** y `THE GAMER`. Pendiente **salida a la biblioteca** por su libro de historia/mapas de Vălgrad |
| **Mihai** | **`52/100`** · Trato cordial de posada | Lo conoce como **Take**, huésped puntual y cocinero | Desconoce `THE GAMER` |
| **Ana** | **`99/100`** (Cernova) | Conoce a **Jhonatan/Take**, `PARTY` y `Visión RPG Compartida I` | Fuera de cámara en Cernova |
| **Ilinca Rusu** | **`80/100`** (Cernova) | Conoce a **Jhonatan/Take** y `PARTY` | Fuera de cámara en Cernova |
| **Doru** | **`78/100`** (Cernova) | Conoce a **Jhonatan/Take** y `PARTY` | Fuera de cámara en Cernova |

## 6. Ruta autónoma / Pendientes inmediatos del jugador (22 de Floris · 22:15)

Cinco opciones ofrecidas al cierre del turno (pendientes de elección):
1. Descansar y cerrar la noche del 22 de Floris para iniciar el día 23 temprano.
2. Asignar el **punto de atributo libre** ganado al subir a Nivel 25.
3. Revisar en detalle la receta y el protocolo sanitario para dejar lista la validación de las salchichas mañana.
4. Planificar qué artículo fabricar primero con el cuero de jabalí (cinturón de herramientas o brazal protector).
5. Salir un momento a la sala común de la posada para charlar o tomar algo ligero antes de dormir.

## 7. Fuentes

- `00_FUENTES/AÑO_1/01_ALBOR/` a `03_VERDALIA/`
- `00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md`
- `00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md`
"""

RADA_MD = """# Rada Mirescu

## 1. Identidad estable

- **Nombre completo:** Rada Mirescu.
- **Oficio y posición:** Recepcionista oficial del Gremio de Aventureros de Vălgrad (ventanilla de contratos E y D, verificación de pruebas, liquidación de recompensas, control de registro de bestiario y emisión de credenciales de rango).
- **Apariencia confirmada en escena:** Joven de cabello castaño recogido con mechones sueltos que enmarcan el rostro, ojos expresivos y atentos, postura ordenada tras el mostrador; fuera de turno viste ropa sencilla pero cuidada para pasear o bailar en el Mercado Viejo.
- **Rasgos personales revelados:** Apasionada por la historia local, la arquitectura y la cartografía antigua; sueña con **escribir e ilustrar un libro propio sobre la historia y los mapas de los barrios antiguos de Vălgrad**. Le gustan los dulces de miel y canela y la música de cuerda en las ferias vespertinas.

## 1.1 Voz y comportamiento

En ventanilla es profesional, precisa con los sellos, pesos y reglamentos del Gremio, pero con Take suaviza el protocolo con sonrisas cálidas, bromas discretas sobre su ritmo de caza y rubores visibles cuando él le hace cumplidos directos. Fuera del Gremio muestra curiosidad intelectual, entusiasmo al hablar de crónicas antiguas de Vălgrad y una cercanía afectiva genuina sin perder su compostura.

## 2. Estado vigente — 22 de Floris, Año 1 · 22:15

- **Afinidad confirmada con Take:** **`73/100`** (superó el umbral canónico de `70/100` el `6 de Floris` durante su primera cita; subió a `71/100` el `19 de Floris` y a `73/100` el `21 de Floris`).
- **Ubicación habitual:** Sede del Gremio de Aventureros de Vălgrad (horario diurno/vespertino).
- **Qué sabe de Take (Cortafuegos estricto):**
  - Lo conoce **únicamente como «Take»**.
  - **NO sabe que se llama Jhonatan.**
  - **NO conoce la existencia del sistema `THE GAMER`**, `INVENTORY`, gacha ni paneles.
  - Sabe que es un aventurero metódico que ascendió en tiempo récord de Rango E a **Rango D** (cuya placa le entregó personalmente el 16 de Floris), que elabora apuntes detallados de bestiario y que además trabaja en gastronomía y aprovechamiento artesanal.

## 3. Cronología canónica — Año 1

- **1–27 de Lluvia:** Atiende el registro de Take en Vălgrad y liquida sus contratos `E-001` a `E-022`; la afinidad progresa hasta `56/100` gracias a entregas limpias, respeto por el procedimiento y charlas breves en ventanilla.
- **28 de Lluvia:** Liquida `E-023` y `E-024`; afinidad sube a **`61/100`** al compartir comentarios más cercanos al cierre de la tarde.
- **29–30 de Lluvia:** Liquida `E-025` a `E-030`, certificando el hito de 30 contratos de Rango E completados al cierre del mes de Lluvia.
- **4 de Floris:** Durante la entrega de contratos, Take la invita formalmente a salir a la feria de baile del Mercado Viejo; acepta con ilusión y su afinidad sube a **`63/100`**.
- **6 de Floris (1.ª Cita completa — Umbral `70/100`):** Tras certificar la misión mensual de Bestiario E, sale con Take por la tarde-noche a la feria de baile del Mercado Viejo y pasean juntos por el puente antiguo sobre el río. Bailan, cenan ligero y **Rada le confiesa su sueño personal de escribir e ilustrar un libro sobre la historia y los mapas de los barrios antiguos de Vălgrad**, proponiéndole ir juntos a la biblioteca de la ciudad en una próxima salida. La afinidad sube a **`70/100`**.
- **7–16 de Floris:** Supervisa la transición de Take a encargos de mayor exigencia y el **16 de Floris** le entrega personalmente su **credencial oficial de Rango D**, felicitándolo con orgullo.
- **19 de Floris:** Al liquidar el contrato de caza de jabalíes (`D-014`), Take le dice con naturalidad *«hoy estás muy bonita»*; Rada se sonroja, agradece el gesto y la afinidad sube a **`71/100`**.
- **21 de Floris:** Al validar `D-015 · El Paso de las Canteras` y el registro S del `Escarabajo pétreo`, Take le obsequia **3 pastelillos de miel y canela** recién comprados y le dice mirándola a los ojos: *«Eres la chica más bonita del mundo»*. Rada queda profundamente conmovida, guarda los pastelillos con cuidado y la afinidad asciende a **`73/100`**.
- **22 de Floris:** Valida y liquida el contrato `D-016 · Vigilancia del Cauce Bajo` (`+500 C`, `+185 EXP`), manteniendo el trato cálido y cómplice de `73/100`.

## 4. Evolución causal

- **Antes (Lluvia):** Recepcionista amable que valoraba la puntualidad y limpieza de los informes de Take (`56/100` -> `61/100`).
- **Hechos desencadenantes (Floris):** Invitación directa (4 de Floris), primera cita de baile y paseo por el puente antiguo con confesión de su proyecto de libro (6 de Floris), entrega del ascenso a Rango D (16 de Floris), cumplidos sinceros y detalle de los pastelillos de miel y canela (19 y 21 de Floris).
- **Cambio:** El vínculo dejó de ser puramente gremial para convertirse en una relación de confianza personal e interés romántico naciente (`73/100`), con metas compartidas fuera del trabajo (visita a la biblioteca y recorridos históricos por Vălgrad).

## 5. Relaciones vivas

| Persona | Estado | Límite |
|---|---|---|
| **Take** | Afinidad **`73/100`** · Confianza personal e interés afectivo en crecimiento | Solo lo conoce como **Take** (no sabe de «Jhonatan» ni de `THE GAMER`) |
| **Tasador Iosif / Especialista Vera** | Compañeros de sede en el Gremio de Vălgrad | Coordinación profesional de tasaciones y registros de bestiario |

## 6. Ruta autónoma — SEMILLA / PENDIENTE

- **Meta de corto plazo (SEMILLA):** Organizar sus apuntes preliminares sobre las murallas y puentes del Mercado Viejo y concretar la **visita a la biblioteca con Take** en su próximo día libre.
- **Meta de mediano/largo plazo (SEMILLA):** Redactar e ilustrar el primer capítulo y los planos comentados de su libro sobre los barrios antiguos de Vălgrad.
- **Disparador de escena:** Nueva conversación en ventanilla al entregar el próximo contrato D o invitación de Take para fijar día y hora de la salida a la biblioteca.

## 7. Fuentes y correcciones

- `00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` (cierre de Lluvia en `61/100` y 30 contratos E).
- `00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md` (`4 de Floris` `63/100`; `6 de Floris` 1.ª cita y `70/100`; `16 de Floris` ascenso a Rango D; `19 de Floris` `71/100`; `21 de Floris` pastelillos de miel y canela y `73/100`; `22 de Floris` liquidación de `D-016`).
"""

SABINA_MD = """# Sabina

## 1. Identidad estable

- **Nombre:** Sabina.
- **Oficio y posición:** Camarera y asistente de sala en una casa de comidas / taberna de Vălgrad; ahorradora disciplinada con vocación de emprendedora gastronómica.
- **Apariencia confirmada en escena:** Joven de cabello oscuro y ojos vivos, sonrisa expresiva, andar ágil acostumbrado al servicio de salón; en sus citas viste blusa clara bordada y falda de vuelo cómoda para bailar.
- **Proyecto personal confirmado:** Sueña con **abrir su propia cafetería en Vălgrad**; cuenta con ahorros propios acumulados con esfuerzo y la posibilidad de emplear o acondicionar un local familiar para reducir el costo de arranque.

## 1.1 Voz y comportamiento

Cálida, directa, con sentido del humor despierto y aprecio por los detalles bien trabajados. Disfruta el ingenio de Jhonatan (sus juegos de manos con monedas y su pasión por la cocina), toma iniciativa en la relación (propuso que en la tercera cita ella invita y elige el lugar) y conversa de igual a igual sobre costos, recetas, clientela y planes de futuro.

## 2. Estado vigente — 22 de Floris, Año 1 · 22:15

- **Afinidad confirmada con Take:** **`82/100`** (subió de `77/100` a `80/100` el `29 de Lluvia`, a `81/100` el `15 de Floris` y a **`82/100`** el `20 de Floris`).
- **Ubicación habitual:** Vălgrad (su trabajo en la taberna/casa de comidas y visitas al puesto/carrito sanguchero de Jhonatan en el Mercado Viejo).
- **Qué sabe de Take (Cortafuegos estricto):**
  - **Lo conoce por su nombre real: «Jhonatan»** (y sabe que en el Gremio y el mercado también lo llaman «Take»).
  - Conoce la historia de su paso por Cernova y la existencia de **Ana, Doru e Ilinca** como su gente cercana en *La Vela de Abedul* (hablaron de ellos el 29 de Lluvia).
  - Conoce su trabajo de aventurero y su emprendimiento gastronómico (el carrito sanguchero, las hamburguesas y los prototipos de salchichas de jabalí).
  - **NO conoce la existencia del sistema `THE GAMER`**, `INVENTORY`, atributos ni paneles.

## 3. Cronología canónica — Año 1

- **Lluvia (Días 1–28):** Conoce a Jhonatan en Vălgrad, comparten charlas después del turno y una primera salida que eleva su afinidad a `77/100`; el 28 de Lluvia dejan acordada su segunda cita para la noche siguiente.
- **29 de Lluvia (2.ª Cita completa — `80/100`):** Se reúnen puntual al anochecer. Jhonatan la divierte con trucos de monedas y *flair* (`Prestidigitación I` / `Juego de Manos`), bailan juntos en la plaza con gran complicidad (`Baile Social II`) y cenan en ***La Mesa del Olmo***. Durante la velada conversan con calidez sobre la vida de Jhonatan en Cernova (Ana, Doru e Ilinca), comparten metas personales y **acuerdan una 3.ª cita bajo la condición expresa de Sabina de que esta vez ella invita y elige el lugar**. Su afinidad sube a **`80/100`**.
- **15 de Floris (`81/100`):** Visita a Jhonatan durante la puesta en marcha de su **carrito sanguchero móvil** en la Plaza del Mercado Viejo; celebra el avance de su negocio y la afinidad sube a **`81/100`**.
- **16 de Floris:** Pasa por el carrito, prueba una de las hamburguesas preparadas por Jhonatan y elogia el punto de la carne y el pan artesanal.
- **20 de Floris (`82/100`):** Conversa con Jhonatan sobre las pruebas de las **salchichas artesanales de jabalí** y le comparte novedades sobre sus propios ahorros y la evaluación del local familiar para su futura cafetería, mostrando cómo ambos proyectos gastronómicos avanzan en paralelo. La afinidad sube a **`82/100`**.

## 4. Evolución causal

- **Antes (al 28 de Lluvia):** Interés mutuo confirmado (`77/100`) con segunda cita recién pactada.
- **Hechos desencadenantes (29 de Lluvia – 20 de Floris):** Segunda cita memorable en *La Mesa del Olmo* con baile y confidencias sobre Cernova (`80/100`), apoyo directo en la inauguración del carrito sanguchero (`81/100`), degustación de hamburguesas y puesta en común de sus proyectos de salchichas y cafetería (`82/100`).
- **Cambio:** Relación afectiva sólida y recíproca donde Sabina ejerce agencia propia (fija las reglas de la 3.ª cita y avanza en su plan de cafetería) y actúa como confidente cercana de Jhonatan en Vălgrad.

## 5. Relaciones vivas

| Persona | Estado | Límite |
|---|---|---|
| **Jhonatan / Take** | Afinidad **`82/100`** · Vínculo romántico en crecimiento y complicidad emprendedora | Conoce el nombre **Jhonatan** y a su grupo de Cernova de oídas, pero **desconoce `THE GAMER`** |

## 6. Ruta autónoma — SEMILLA / PENDIENTE

- **Meta de corto plazo (SEMILLA):** Definir el lugar y la fecha de la **3.ª cita** (donde ella invita y sorprende a Jhonatan) y probar las salchichas de jabalí cuando queden validadas.
- **Meta de mediano/largo plazo (SEMILLA):** Reunir el capital restante y definir el acondicionamiento del local familiar para abrir su cafetería, con potencial sinergia de proveedores o recetas con Jhonatan.
- **Disparador de escena:** Encuentro libre tras completar la validación comercial de las salchichas o mensaje/visita de Sabina para anunciar el día de la 3.ª cita.

## 7. Fuentes y correcciones

- `00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` (`29 de Lluvia`: 2.ª cita completa en *La Mesa del Olmo*, `80/100`).
- `00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md` (`15 de Floris`: carrito sanguchero y `81/100`; `16 de Floris`: degustación de hamburguesa; `20 de Floris`: charla de salchichas y cafetería, `82/100`).
"""

MIHAI_MD = """# Mihai — Tabernero de Vălgrad

## 1. Identidad estable

- **Nombre:** Mihai.
- **Oficio:** Tabernero y encargado de la posada donde se aloja Take en Vălgrad.
- **Rasgos:** Anfitrión pragmático, atento al orden del comedor, al pago puntual del hospedaje y al movimiento de viajeros y comerciantes de la ciudad.

## 2. Estado vigente — 22 de Floris, Año 1 · 22:15

- **Afinidad confirmada con Take:** **`52/100`** (trato cordial, respetuoso y estable).
- **Qué sabe de Take:** Lo conoce como **Take**, aventurero cumplidor y cocinero limpio que paga puntualmente su habitación y desayunos/cenas. **Desconoce el nombre Jhonatan y `THE GAMER`.**

## 3. Cronología canónica — Año 1

- **Lluvia – 22 de Floris:** Mantiene el hospedaje diario de Take en Vălgrad, sirve comidas de retorno tras las patrullas del Gremio y conversa brevemente en la sala común cuando Take baja por las noches.

## 4. Ruta autónoma — SEMILLA

- Mantener la operación diaria de la posada y el flujo de clientes de la sala común (una de las 5 opciones abiertas al cierre del 22 de Floris permite bajar a charlar en su sala común antes de dormir).
"""

SECUNDARIOS_VALGRAD_MD = """# Personajes Secundarios de Vălgrad

Registro consolidado de personajes secundarios y recurrentes de Vălgrad al corte `22 de Floris, Año 1 · 22:15`. Ninguno de ellos conoce la existencia de `THE GAMER` ni el nombre real «Jhonatan» (todos tratan al protagonista como **Take**).

## 1. Gremio de Aventureros de Vălgrad

- **Rada Mirescu (`73/100`):** Recepcionista de ventanilla E/D. Tiene ficha individual canónica en `03_PERSONAJES/RADA_MIRESCU.md` (superó el umbral de 70/100 el 6 de Floris).
- **Tasador Iosif:** Tasador oficial de materiales y despojos del Gremio de Vălgrad. Verifica la calidad de colmillos, placas quitinosas, glándulas y núcleos menores entregados por Take en los contratos de caza.
- **Especialista Vera:** Encargada del archivo y validación del **Registro del Bestiario** del Gremio. Certificó el 6 de Floris el cumplimiento de la misión mensual de Bestiario E y supervisa las entradas detalladas que Take entrega tras usar `Observe` y estudio anatómico.

## 2. Artesanos, Inspectores y Proveedores del Mercado Viejo

- **Artesano curtidor del Mercado Viejo:** Maestro del taller de curtiduría donde Take procesó el 20 de Floris las **2 pieles de jabalí de crin negra** (cazadas en `D-014`). Supervisó el raspado con los `Guantes de Desuello Reforzados (B)` y mantiene **ambas pieles bajo su custodia en las cubas de curtiente** al cierre del 22 de Floris, listas para pasar a secado y confección de un cinturón de herramientas o brazal protector.
- **Inspector sanitario / del mercado:** Funcionario municipal encargado de verificar la salubridad y trazabilidad de alimentos vendidos en la Plaza del Mercado Viejo. Inspeccionó la carne de jabalí de crin negra (`48,00 kg` aptos) y estableció los requisitos técnicos (trazabilidad de lote, conservación, control antiparasitario y protocolo de cocción) que Take debe presentar para obtener la **autorización de venta al público de sus salchichas artesanales de jabalí** (pendiente al cierre del 22 de Floris).
- **Encargado de procesamiento de carne / carnicero colaborador:** Operario con el que Take coordinó el despiece limpio, picado y tripas naturales para elaborar los Prototipos I y II de salchichas de jabalí (19–21 de Floris).
- **Herrero del Mercado Viejo:** Artesano que vendió y ajustó piezas del equipo de combate de Take y con quien consulta mantenimientos de hojas y herrajes.
- **Herbolaria del mercado:** Proveedora de hierbas aromáticas, especias de embutido (pimienta, ajo seco, mejorana) e insumos básicos de ungüentos/pociones.
- **Señora Elena (panadera proveedora):** Panadera tradicional que abastece a Take de panes redondos de corteza suave y miga firme para el carrito sanguchero/hamburguesero (15–16 de Floris).
- **Lidia y Mara:** Comerciantes y vecinas de puesto en el entorno del Mercado Viejo que interactúan con Take durante las jornadas de abastecimiento y venta callejera.

## 3. Ocio y Vida Urbana

- **Mihai (`52/100`):** Tabernero y posadero de Vălgrad (ver `03_PERSONAJES/MIHAI_TABERNERO_VALGRAD.md`).
- **Crupier Pavel:** Crupier de mesa en la sala de juego local donde Take probó lectura de probabilidades y control de manos en Lluvia.
"""

INDEX_PERSONAJES_MD = """# Índice de Personajes (`03_PERSONAJES`) — Corte `22 de Floris, Año 1 · 22:15`

## 1. Protagonista

- [`TAKE_GAMER.md`](TAKE_GAMER.md) — **Jhonatan / Take** · Nivel 25 · Rango D · `EXP 385/2.900` · `5.334 C` · 45 habilidades.

## 2. Fichas individuales en Vălgrad (Regla de afinidad `>= 70/100` y vínculos recurrentes)

- [`SABINA.md`](SABINA.md) — **Sabina** · Afinidad **`82/100`** (2.ª cita en *La Mesa del Olmo* el 29 de Lluvia -> `80`; carrito el 15 de Floris -> `81`; charla de salchichas y cafetería el 20 de Floris -> `82`). Conoce el nombre **Jhonatan**; desconoce `THE GAMER`.
- [`RADA_MIRESCU.md`](RADA_MIRESCU.md) — **Rada Mirescu** · Afinidad **`73/100`** (superó el umbral `>= 70/100` en su 1.ª cita del 6 de Floris -> `70`; ascenso a Rango D el 16 de Floris; cumplido del 19 de Floris -> `71`; pastelillos y cumplido del 21 de Floris -> `73`). Solo lo conoce como **Take**; desconoce **Jhonatan** y `THE GAMER`.
- [`MIHAI_TABERNERO_VALGRAD.md`](MIHAI_TABERNERO_VALGRAD.md) — **Mihai** · Afinidad **`52/100`** · Posadero y tabernero de Vălgrad.
- [`PERSONAJES_SECUNDARIOS_VALGRAD.md`](PERSONAJES_SECUNDARIOS_VALGRAD.md) — Tasador Iosif, Especialista Vera, Artesano curtidor (custodia las 2 pieles de jabalí), Inspector sanitario (validación pendiente de salchichas), Encargado de carne, Herrero, Herbolaria, Señora Elena, Lidia, Mara y Crupier Pavel.

## 3. Grupo `PARTY` en Cernova (Fuera de cámara con vida autónoma activa)

- [`ANA.md`](ANA.md) — **Ana** · Afinidad histórica **`99/100`** · Aprendiz mágica y primera enlazada en `Visión RPG Compartida I`.
- [`ILINCA_RUSU.md`](ILINCA_RUSU.md) — **Ilinca Rusu** · Afinidad histórica **`80/100`** · Propietaria de *La Vela de Abedul*.
- [`DORU.md`](DORU.md) — **Doru** · Afinidad histórica **`78/100`** · Cocinero de *La Vela de Abedul*.

## 4. Plantilla canónica

- [`PLANTILLA_FICHA_CANONICA.md`](PLANTILLA_FICHA_CANONICA.md) — Estructura obligatoria para nuevas fichas individuales.
"""

RELACIONES_Y_VIDA_AUTONOMA_MD = """# Relaciones, Cortafuegos de Identidad y Vida Autónoma — Corte `22 de Floris, Año 1 · 22:15`

## 1. Matriz de Afinidades y Conocimiento (Cortafuegos de Identidad)

| Personaje | Ubicación | Afinidad vigente | Nombre que conoce | ¿Conoce `THE GAMER`? | Estado y último hito confirmado |
|---|---|---:|---|---|---|
| **Sabina** | Vălgrad | **`82/100`** | **Jhonatan** (y Take) | **NO** | 2.ª cita el 29 Lluvia (`80`), visita al carrito el 15 Floris (`81`), degustación el 16 Floris, charla sobre salchichas y su futura cafetería el 20 Floris (`82`). Pendiente 3.ª cita (ella invita y elige lugar). |
| **Rada Mirescu** | Vălgrad | **`73/100`** | Solo **Take** (NO Jhonatan) | **NO** | Invitación el 4 Floris (`63`), 1.ª cita de baile y paseo por el puente antiguo el 6 Floris (`70`, revela su sueño de escribir/ilustrar un libro sobre los barrios antiguos de Vălgrad), entrega ascenso Rango D el 16 Floris, cumplido el 19 Floris (`71`), 3 pastelillos de miel y canela + *«Eres la chica más bonita del mundo»* el 21 Floris (`73`), liquida `D-016` el 22 Floris. |
| **Mihai** | Vălgrad | **`52/100`** | Solo **Take** | **NO** | Hospedaje diario y servicio de posada en Vălgrad. |
| **Ana** | Cernova | **`99/100`** | **Jhonatan** / Take | **SÍ (`PARTY`)** | En Cernova; mencionada con cariño en la 2.ª cita con Sabina (29 Lluvia). |
| **Ilinca Rusu** | Cernova | **`80/100`** | **Jhonatan** / Take | **SÍ (`PARTY`)** | Administrando *La Vela de Abedul* en Cernova; mencionada el 29 Lluvia. |
| **Doru** | Cernova | **`78/100`** | **Jhonatan** / Take | **SÍ (`PARTY`)** | A cargo de la cocina de *La Vela de Abedul* en Cernova; mencionado el 29 Lluvia. |

## 2. Motor de Vida Autónoma — Semillas y Deltas Fuera de Cámara

Conforme a las reglas del Núcleo, los personajes recurrentes no se congelan cuando están fuera de cámara: avanzan según sus metas, recursos y bloqueos verificables sin resolver decisiones mayores a espaldas del jugador.

### 2.1 En Vălgrad
- **Sabina (`AUTÓNOMO_EN_CURSO`):** Continúa sus turnos de trabajo mientras consolida sus ahorros y evalúa las condiciones del local familiar para su futura cafetería (confirmado en diálogo del 20 de Floris). Prepara en paralelo su propuesta de lugar para la **3.ª cita**, donde ella pagará la invitación según lo pactado el 29 de Lluvia.
- **Rada Mirescu (`AUTÓNOMO_EN_CURSO`):** Entre jornadas de ventanilla en el Gremio, recopila notas sobre la historia de las murallas y los puentes del Mercado Viejo para el libro ilustrado que planea escribir, esperando coordinar con Take la visita prometida a la biblioteca de Vălgrad.
- **Artesano curtidor (`PROCESO_FÍSICO_EN_CURSO`):** Vigila la inmersión en taninos de las **2 pieles de jabalí de crin negra** dejadas por Take el 20 de Floris; el proceso químico/artesanal avanza hacia el punto de secado y engrase necesario para confeccionar la primera pieza de cuero (objetivo 4 de la misión semanal activa).
- **Inspector sanitario del mercado (`BLOQUEO_PROCEDIMENTAL_ACTIVO`):** Mantiene abierto el expediente de validación de embutidos de caza de Take; autorizará la venta comercial en cuanto Take presente la ficha final de trazabilidad, control antiparasitario y cocción de las 31 salchichas de jabalí (objetivo 3 de la misión semanal activa).

### 2.2 En Cernova (`PARTY` fuera de cámara)
- **Ilinca, Doru y Ana (`AUTÓNOMO_DERIVADO_PAUSADO_SIN_CONTACTO_REMOTO`):** Continúan la rutina de *La Vela de Abedul* (administración, cocina y práctica elemental de Luz/agua y Canalización de Ana). Sus contadores numéricos individuales permanecen en su último registro verificado hasta que exista una escena de reencuentro o comunicación postal/presencial en partida.
"""

REPORTE_INTEGRACION_MD = """# Reporte Oficial de Integración y Auditoría Multiagente — `29 de Lluvia` a `22 de Floris, Año 1 · 22:15`

## 1. Inventario de Fuentes Leídas, Empalmes y División Mensual

| Archivo original en `00_FUENTES/` | Líneas / Tamaño | Fechas cubiertas | Empalme verificado | Destino mensual en `00_FUENTES/AÑO_1/` |
|---|---:|---|---|---|
| `LLUVIA_01_A_27_AÑO_1.md` (base previa) | `86.788` líneas (copia actual) | `1` al `27 de Lluvia, Año 1` | Cierra en la noche del 27 de Lluvia (`NV 15`, `675/1.400 EXP`, `6.077 C`) | `04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` (Tramo 1) |
| `isekai the gamer, 27 de lluvia.md` | `17.883` líneas (`624.871 B`, copia actual) | `27 de Lluvia` (cierre) al `28 de Lluvia · 22:35` | Empalma en el cierre del 27 de Lluvia y narra íntegro el 28 de Lluvia (`E-231`, `E-232`, `NV 15`, `1.331 EXP`, `4.454 C`, Rada `61/100`, Sabina `77/100`) | `04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` (Tramo 2) |
| `ISEKAI THE GAMER 29 de LLuvia año 1.md` (Parte A: `L1–L8996`) | `8.996` líneas | `28 de Lluvia · 22:35` al `30 de Lluvia · 22:05` | `L1–L90` repite el panel final del 28 de Lluvia (`22:35`, opción `1` elegida por Max en `L93`); narra los días **29 y 30 de Lluvia** (`E-025` a `E-030`, 2.ª cita con Sabina `80/100`, semanal cobrada, `NV 18`, `303/1.850 EXP`, `8.250 C`) | `04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md` (Tramo 3 — Cierre de Lluvia) |
| `ISEKAI THE GAMER 29 de LLuvia año 1.md` (Parte B: `L8997–L21664`) | `12.668` líneas | `1 de Floris` al `6 de Floris · 23:25` | `L8997` inicia al despertar del **1 de Floris** (`E-031` a `E-040`, `Gamer's Growth` el 2 de Floris, misión mensual de Bestiario E cobrada el 6 de Floris, 1.ª cita con Rada `70/100`, `NV 20`, `980/2.150 EXP`, `10.175 C`) | `05_FLORIS/FLORIS_01_A_22_AÑO_1.md` (Tramo 1 — Apertura de Floris) |
| `Isekai THE GAMER 29 de lluvia - 6 de Floris año1.md` (`L1–L19743`) | `19.743` líneas (`780.237 B`, copia actual) | `6 de Floris · 23:25` al `22 de Floris · 22:15` | `L1–L81` repite el cierre nocturno del 6 de Floris (`23:25`, opción `1` elegida por Max en `L82`); narra sin huecos del **7 al 22 de Floris · 22:15** (`E-249` a `E-251`, `D-014` a `D-016`, carrito sanguchero, ascenso a Rango D, jabalíes/salchichas/pieles, Rada `73/100`, Sabina `82/100`, `NV 25`, `385/2.900 EXP`, `5.334 C`) | `05_FLORIS/FLORIS_01_A_22_AÑO_1.md` (Tramo 2 — Días 7 a 22 de Floris) |

- **Archivos mensuales generados y verificados:**
  - `00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md`: `113.689` líneas (`4.113.873` bytes) · SHA-256 `68c74a4ca62cc90183d41598619bdf0c0a5399772ccb0ccab5b53a4cd8155250`.
  - `00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md`: `32.433` líneas (`1.246.232` bytes) · SHA-256 `609128dfa2c8d2c8f869b3d3c3326e3770d208f5769549594c632da18f36bb0c`.

## 2. Despliegue de los 13 Dominios de Agentes del Núcleo Sawardo

Se desplegaron **5 subagentes especializados en paralelo (`research`)** que cubrieron exhaustivamente los **13 dominios obligatorios** sobre la totalidad de las transcripciones:

| # | Dominio de Agente | Subagente / ID | Tramos auditados | Resultado y hallazgos propagados |
|---:|---|---|---|---|
| 1 | **Guardián del Canon** | `6914ac94-13ac-4fef-b347-1f4cec83797d` | Cruce `27 Lluvia` -> `29 Lluvia` -> `6-22 Floris` | **CON_CAMBIOS_PROPAGADOS:** Verificó empalmes exactos (`28 Lluvia 22:35`, `30 Lluvia 22:05` -> `1 Floris`, y `6 Floris 23:25`), curva de EXP (`+150/nivel`), fórmula HP/MP (`+11/+11` desde NV 15) y cortafuegos Take/Max. |
| 2 | **Custodio de Historia Original e Impacto** | `6914ac94-13ac-4fef-b347-1f4cec83797d` | `ISEKAI THE GAMER 29 de LLuvia año 1.md` (`L1–L21664`) y `Isekai THE GAMER 29 de lluvia - 6 de Floris año1.md` (`L1–L19743`) | **CON_CAMBIOS_PROPAGADOS:** Inventarió línea por línea cada transición de día, corrigió el desfase de etiqueta que el archivo tenía entre los días 8–17 de Floris (restaurado por el jugador el 18 de Floris en `L12562`) y evitó cualquier doble conteo en los empalmes del 28 de Lluvia y 6 de Floris. |
| 3 | **Árbitro RP** | `be4eb511-eff5-4b36-8c97-aae7d0f9b532` | Días 29 Lluvia a 22 Floris | **CON_CAMBIOS_PROPAGADOS:** Confirmó las reglas pactadas en mesa: `Gamer's Growth` (`EXP ×3` en acciones reales, aprendizaje `×2`, sin remultiplicar misiones/contratos), regla de cofres del 18 de Floris (Común/Poco Común/Raro se abren al recibir; Épico/Legendario/Mítico cerrados), Quest Log diario (`5%/10%/15%`), semanal y mensual sin olvido. |
| 4 | **Maestro de Personajes y NPC** | `61c294e2-4c55-4792-9e91-c11b97dd194d` | Todas las apariciones sociales 29 Lluvia – 22 Floris | **CON_CAMBIOS_PROPAGADOS:** Actualizó fichas de `TAKE_GAMER.md`, `RADA_MIRESCU.md` (`73/100`, superó umbral `>=70` el 6 de Floris), `SABINA.md` (`82/100`), `MIHAI_TABERNERO_VALGRAD.md` (`52/100`) y `PERSONAJES_SECUNDARIOS_VALGRAD.md` (Tasador Iosif, Especialista Vera, Curtidor, Inspector sanitario, Encargado de carne, Señora Elena, Herrero, Herbolaria, Lidia, Mara). |
| 5 | **Cronista de Desarrollo de Personajes** | `61c294e2-4c55-4792-9e91-c11b97dd194d` | Evolución causal de Take, Rada y Sabina | **CON_CAMBIOS_PROPAGADOS:** Documentó la evolución de Take a aventurero Rango D y productor artesanal, la apertura emocional e intelectual de Rada (su libro sobre los barrios antiguos de Vălgrad) y la consolidación de Sabina (3.ª cita liderada por ella y su proyecto de cafetería). |
| 6 | **Guardián de Sawardo y Sistemas** | `be4eb511-eff5-4b36-8c97-aae7d0f9b532` | Paneles NV 16 -> NV 25, inventario, gacha, habilidades | **CON_CAMBIOS_PROPAGADOS:** Concilió las **45 habilidades** en `REGISTRO_HABILIDADES_ACTUAL_TAKE.md`, el equipo activo y de respaldo, el stock exacto en `INVENTORY III` (`31` salchichas, `48 kg` carne de jabalí, `18` raciones, etc.), las `31` tiradas históricas de gacha (`7` sellos actuales, pity `3/10`, `4/30`, `21/100`) y el Bestiario (`5/9` especies E en rango S). |
| 7 | **Cronista Social** | `61c294e2-4c55-4792-9e91-c11b97dd194d` | Citas del 29 Lluvia y 6 Floris, carrito 15–16 Floris, diálogos 19–22 Floris | **CON_CAMBIOS_PROPAGADOS:** Verificó el cortafuegos de identidad: Sabina conoce a **Jhonatan** (y a Ana/Doru/Ilinca de oídas), mientras que Rada y el resto de Vălgrad solo conocen a **Take**; nadie en Vălgrad conoce `THE GAMER`. |
| 8 | **Maestro del Mundo y Aventuras** | `6eda9148-224d-404f-a0b1-6d850d37e56e` | Contratos `E-025` a `E-043` y `D-001` a `D-016` | **CON_CAMBIOS_PROPAGADOS:** Registró las nuevas zonas operativas de Rango D en el entorno de Vălgrad (senderos de jabalí de crin negra, Paso de las Canteras, Cauce Bajo), el circuito comercial del Mercado Viejo, el taller de curtiduría y el protocolo de inspección sanitaria municipal. |
| 9 | **Motor de Vida Autónoma** | `6eda9148-224d-404f-a0b1-6d850d37e56e` | Intervalos fuera de cámara de Sabina, Rada, Curtidor, Inspector y Cernova | **CON_CAMBIOS_PROPAGADOS:** Registró semillas y procesos activos en `RELACIONES_Y_VIDA_AUTONOMA_TAKE.md` (curtido en cubas de las 2 pieles de jabalí, expediente sanitario de las salchichas, ahorros/local de Sabina, notas históricas de Rada y rutina de `PARTY` en Cernova). |
| 10 | **Auditor de Cierre Mensual** | `6eda9148-224d-404f-a0b1-6d850d37e56e` | Fin del mes 04 (Lluvia, día 30 · 22:05) | **CON_CAMBIOS_PROPAGADOS:** Ejecutó el cierre formal en `05_CONTINUIDAD/CIERRE_MENSUAL_LLUVIA_A1.md` (Nivel 18, `303/1.850 EXP`, `8.250 C`, 30 contratos E, Sabina `80/100`, Rada `61/100`). |
| 11 | **Agente de Prompts para Roleplay** | `9ff96362-f94d-47e3-addd-7775175f7c01` | Estilo narrativo, formato de diálogo, paneles y 5 opciones | **CON_CAMBIOS_PROPAGADOS:** Actualizó `07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md` y los módulos `00` y `08` de ChatGPT conservando el formato `**Nombre:**`, la aparición de afinidad al conversar, `Observe`, `Dragon Mode`, macros, QTE y las 5 opciones finales pendientes. |
| 12 | **Director Narrativo** | `9ff96362-f94d-47e3-addd-7775175f7c01` | Escena de corte del `22 de Floris · 22:15` e hilos abiertos | **CON_CAMBIOS_PROPAGADOS:** Fijó el punto exacto de reanudación en la habitación de Take (`22 de Floris · 22:15`, despierto tras meditación nocturna `2/5`) con las 5 opciones literales listas para elegir. |
| 13 | **Compresor de Memoria** | `9ff96362-f94d-47e3-addd-7775175f7c01` | Sincronización Núcleo <-> `CHATGPT_FINAL_A1_22_FLORIS` | **CON_CAMBIOS_PROPAGADOS:** Compactó y sincronizó los módulos `00` a `09`, `LEEME.md`, `PERSONAJES/` y `FUENTES/AÑO_1/` de la edición de ChatGPT garantizando paridad total con el núcleo principal. |

## 3. Discrepancias Detectadas en las Fuentes y Resolución Canónica

1. **Desfase temporal de encabezados entre el 8 y el 17 de Floris (`Isekai THE GAMER 29 de lluvia - 6 de Floris año1.md`):**
   - **Causa:** En la sesión del 8 de Floris el narrador etiquetó por error el encabezado como «7 de Floris», arrastrando `-1 día` en los rótulos hasta mediados de mes.
   - **Resolución:** El propio jugador detectó y corrigió el desfase el **18 de Floris** (`L12562`), restableciendo la numeración real hasta cerrar en el **`22 de Floris, Año 1 · 22:15`**. La cronología oficial anota la equivalencia y respeta la fecha conciliada por el jugador.
2. **Reajuste de HP y MP máximos el 18 de Floris (`L12562–L12650`):**
   - **Causa:** Los paneles intermedios entre NV 16 y NV 22 habían aplicado incrementos irregulares de HP/MP.
   - **Resolución:** El jugador ordenó fijar como base inamovible el Nivel 15 (`HP 251 / MP 145`) y sumar exactamente **`+11 HP` y `+11 MP` por cada nivel adicional**. En Nivel 25 el máximo canónico es **`HP 361` / `MP 255`** (estado actual: `350/361 HP` y `202/255 MP`).
3. **Empalmes duplicados en exportaciones (`28 de Lluvia · 22:35` y `6 de Floris · 23:25`):**
   - **Causa:** El inicio de `ISEKAI THE GAMER 29 de LLuvia año 1.md` (`L1–L90`) repite el cierre del 28 de Lluvia, y el inicio de `Isekai THE GAMER 29 de lluvia - 6 de Floris año1.md` (`L1–L81`) repite el cierre del 6 de Floris.
   - **Resolución:** Ambos arranques se identificaron como empalmes de continuación; ninguna recompensa, misión, cobro ni subida de nivel se contabilizó dos veces.
"""

SYNC_22_FLORIS_CERNOVA = """## Sincronización al 22 de Floris, Año 1

Permanece fuera de cámara en Cernova mientras Take opera en Vălgrad. El `29 de Lluvia`, durante su segunda cita con Sabina en *La Mesa del Olmo*, Jhonatan habló con afecto de su etapa en *La Vela de Abedul* junto a Ilinca, Doru y Ana. No se inventan escenas remotas ni cambios arbitrarios de estadísticas; sus metas autónomas en la posada siguen activas para conciliarse cuando exista contacto o retorno a Cernova."""
