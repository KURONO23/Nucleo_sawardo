<!-- Procedencia: 04_SISTEMAS/MACROS_CANONICOS_TAKE.md -->
# Macros Canónicas y Protocolos `V7.2` — Núcleo Take

**Corte rector:** **28 de Ventisca, Año 1 · 17:54.**  
**Lugar:** Santuario de las Nubes (Montañas de Jade, Zhong-Kyo).

---

## 1. Bucle rector obligatorio de turno

$$\boxed{\text{VALIDAR ESTADO} \rightarrow \text{APLICAR COSTES} \rightarrow \text{CALCULAR EXP} \rightarrow \text{COMPROBAR LEVEL UP} \rightarrow \text{ACTUALIZAR HABILIDADES (\%)} \rightarrow \text{ACTUALIZAR AFINIDADES} \rightarrow \text{VERIFICAR INVENTARIO/PROYECTOS} \rightarrow \text{NARRAR}}$$

---

## 2. Catálogo completo de Macros (`V7.2` + Occidente Conservadas)

### A. Reconocimiento, Combate Occidental, KI, Dragón Celeste y Maldiciones
| Código | Nombre / Dominio | Alcance vigente al 28 de Ventisca |
|---|---|---|
| **`F1`** | Reconocimiento y Lectura | `Observe X`, Bestiario (`F–S`), ventanas de identificación y vulnerabilidades sin omnisciencia. |
| **`F2-A`** | Lanza Occidental | *Yari Viento de Jade B* (`ATQ +21`) / lanza, `Manejo de Lanza V`, `Danza de las Tres Distancias II`, `Estocada del Cometa`, *Cometa Resonante/Descendente*, `Barrido de Retorno`. |
| **`F2-B`** | Movilidad Física y Aérea | `Anillo Impulsor III`, `Salto Impulsado II`, `Paso Silente I`, `Skywalk I`, más integración **`F2-B5 Bukūjutsu VII`** (`Soberano del Cielo`, alt. `180 m`, hasta `42 m/s` con Kaio-ken III). |
| **`F2-C`** | Refuerzos y Cuerpo a Cuerpo | `Refuerzo Corporal III`, `Patada Impulsada I` (*Patada Dragón Celestial*) y **`Kaio-ken de Maná I`** (`×1.15`, `20 MP + 2/s`). |
| **`F2-D`** | Magia Arcana y Eólica | `Doble Matriz III` (`Misiles ×4 / ×8`), `Descarga Arcana II` (*Cañón Arcano*), `Shuriken Arcano III / Eólico`, `Espiral de Maná III`, `Brisa Dirigida`, `Imbuición/Deflexión/Misiles Eólicos`, `Corrientes Gemelas`, `Ancla de Espiral`, `Luz de Aprendiz`. |
| **`F2-K1`** | **`Ki Sensing X`** | **`K1-A`** radar `1 km` (`1 KI` / `0.03 KI/s`) · **`K1-B`** firmas conocidas · **`K1-C`** seguimiento `32` objetivos · **`K1-D`** fluctuaciones · **`K1-E`** supresión · **`K1-F`** trayectorias · **`K1-X`** percepción absoluta. |
| **`F2-K2..K12`** | Artes Marciales de KI | **`K2`** `Circulación de KI X` (`18 KI/min`) y **`K2-M`** `Circulación en Movimiento I (58.4 %)` · **`K3`** `Esfera de KI III` (`11 KI`) · **`K4`** `Bukūjutsu VII` · **`K5`** `Canalización Dual Aérea I` · **`K6`** `Refuerzo Marcial Interno IV` (`FUE +25 %`, `Res +20 %`) · **`K7`** `Kaio-ken de KI III` (`FUE/AGI ×1.75`, ofensiva `+45 %`) · **`K8`** `Kamehameha de KI III` (`48 KI`) · **`K9` (`A..G, X`)** `Cultivo Interno X` · **`K10`** `Supresión del KI I` (`-30 %`) · **`K11`** `Rasengan de KI II` (`28 KI`) · **`K12`** `Ráfaga de KI I`. |
| **`F2-K13`** | **`Circulación Celeste I`** (`43.8 %`) | Vuelo energéticamente optimizado con `Bukūjutsu VII` (levitación autosostenida en Santuario: `-1.32 KI/min` neto). |
| **`F2-DC`** | **`Estilo del Dragón Celeste I`** (`18.6 %`) | Disciplina híbrida KI + maná creada el 28 Vent.: **`F2-DC1`** *Dragón Ascendente* (`284`, `+9 KI`), **`F2-DC2`** *Colmillo Celeste* (`468`, `34 KI`), **`F2-DC3`** *Aliento del Dragón Celeste* (`662`, `55 KI`). |
| **`F2-M`** | **`Magia de Maldiciones I`** (`37.8 %`) | **`F2-M1`** *Matriz de Maldición* (`4 MP`), **`F2-M2`** *Lentitud Menor* (`-5 % AGI`, `8 s`, `12 MP`), **`F2-M3`** *Diagnóstico* (`5 MP`). |

### B. Alquimia, `Herbarium`, Maestría, Gestión, Oficios y Sistemas Auxiliares
| Código | Nombre / Dominio | Alcance vigente al 28 de Ventisca |
|---|---|---|
| **`F3`** | **Alquimia Marcial (`VI 58.6 %`) y Occidental (`VIII`)** | **`F3-K1`** restauración alquímica · **`F3-K6-A`** refinamiento selectivo · **`F3-K6-B`** adaptación interespecífica · **`F3-K6-C`** estabilización de catalizadores evolutivos (`ES-AIR-001`) · **`F3-K6-D`** separación de incompatibles · **`F3-K6-E`** optimización de alta pureza (`SS`). *Uso prohibido de gafas equipadas.* |
| **`F3-P`** | **`Paladar Alquímico VIII`** | **`F3-P1`** *Herbarium* (40 propiedades) · **`F3-P8-A`** liberación temporal · **`F3-P8-B`** picos de potencia · **`F3-P8-C`** pérdidas de absorción · **`F3-P8-D`** duración/aprovechamiento · **`F3-P8-E`** perfiles avanzados. |
| **`F4`** | Supervivencia, Recolección y Estasis | Botánica de campo, campamento, mantenimiento de muestras e inspección ambiental. |
| **`F5`** | Quest Log, Alertas, Afinidades y Seguimiento | Control de diarias/semanales/mensuales, afinidades Oriente+Occidente y alertas (`PER 105`). *(Nota histórica: en Doravia/Cosecha se usó puntualmente `F5` en tasación antes de consolidar `T1`)*. |
| **`M1` (`M1-A..X`)** | **`Maestro X`** | `24` submacros curriculares (`M1-A..X`): pedagogía QTE, academia de 5 discípulos, seguimiento evolutivo de Kaito y enseñanza de vuelo/técnicas (`Sōgen`). |
| **`G1` (`G1-A..K`)** | **`Gestión Empresarial III`** | Contratos, liquidez separada, presupuestos (`HA-008`), supervisión delegada (*Vespera*, *Edric*), logística y proyección comercial. |
| **`T1`** | **`Tasación X`** | Valoración comercial, pureza y materiales sin inventar precios de mercado. |
| **`R1`** | **`Botín por Disolución III`** (`82.9 %` acum.) | Inspección y aprovechamiento completo de botín sin duplicar drops. |
| **`E1`** | Encantamiento y Matrices | `Encantamiento V (13.2 % acum.)`, compatibilidad de equipamiento y matrices (`Nimbus 2000`). |
| **`P1 / P1-S`** | Coordinación de PARTY | `Enlace Táctico I (41 %)`, `PARTY Growth I (40 %/25 %)`, Kaito/`BEASTDEX` (`9/12`, `BB-004..006`) y seguimiento de PARTY occidental. |
| **`MESA VIVA` / MHD** | Diseño y Ritmo Social | **`My Home Designer V (0/10)`** (`MHD-V-A..G`: diseño de complejos, acústica, iluminación, saneamiento) + escenas sociales/juegos. |
| **`O1..O6`** | Oficios Productivos | Sastrería/Costura/Peletería (`O1/O2`), Herrería/Encantamiento (`O3`, nota: históricamente `O3-A` designó alquimia), Cocina (`O4`), Estudio (`O5`, `Estudiar VI`), Agricultura/Minería (`O6`). |
| **`L1`** | Protocolo de Level Up | `+1` los 7 atributos, `+1` rector, `+2` libres y cálculo de HP/MP/KI sin auto-recuperar reservas gastadas ni duplicar EXP. |
