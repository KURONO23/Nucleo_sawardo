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
