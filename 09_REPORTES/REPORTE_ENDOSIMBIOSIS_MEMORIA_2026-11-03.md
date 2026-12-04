# Reporte de organización y TEST de memoria — Endosimbiosis

**Fecha:** 2026-11-03  
**Proyecto:** Núcleo Sawardo  
**Método:** organización aditiva; sin borrar, mover ni modificar `organos/`.

**Ubicación vigente del informe:** `09_REPORTES/REPORTE_ENDOSIMBIOSIS_MEMORIA_2026-11-03.md`.

## Resultado principal

`nucleo/start.md` queda como única puerta de entrada de sesión. Las ocho notas de Endosimbiosis contienen memoria operativa breve y enlazan el canon existente sin copiarlo. El TEST de recuperación de memoria obtuvo **9/9**.

La reorganización no altera hechos narrativos ni sustituye `05_CONTINUIDAD/CURRENT_STATE.md`, fichas, registros o fuentes originales.

## Antes vs. después

| Indicador | Antes | Después | Resultado |
|---|---:|---:|---|
| Archivos esenciales presentes | 10/10 | 10/10 | Sin pérdida |
| Marcadores `(por llenar)` en `nucleo/` | 17 | 3 | 14 resueltos con datos comprobados o palabras de Max |
| Pendientes vivos | 2 | 4 | Se hicieron explícitos los pendientes reales |
| Pendientes asociados a una misión | 0/2 | 4/4 | Trazabilidad completa |
| Pruebas de recuperación | Sin batería común | 9/9 | Recuperación verificable |
| Puertas de arranque | Competían `CURRENT_STATE`, el índice modular y Endosimbiosis | `nucleo/start.md` dirige; los demás enlazan | Una sola puerta |
| Precedencia de memoria | Implícita | Fuente → estado narrativo → estado de sesión → índices | Explícita |
| Histórico de Endosimbiosis | Índice vacío | Enlaces a canon, continuidad, personajes y fuentes | Sin duplicar contenido |

Los tres marcadores restantes requieren decisiones personales de Max: la palabra reservada para acciones irreversibles, hasta dos reglas propias y lo que nunca puede faltar en el canario.

## Mapa resultante: una cosa, un lugar

| Tipo de memoria | Fuente de verdad |
|---|---|
| Arranque y memoria corta | `nucleo/` |
| Trabajo vivo y pendientes | `nucleo/state.md` |
| Persona y forma de colaboración | `nucleo/profile.md` |
| Herramientas y mapa de memoria | `nucleo/context.md` |
| Reglas de trabajo | `nucleo/agreement.md` y `AGENTS.md` |
| Prioridades | `nucleo/course.md` |
| Decisiones y fallos | `nucleo/decisions.md` |
| Presente narrativo | `05_CONTINUIDAD/CURRENT_STATE.md` |
| Canon y contradicciones | `01_CANON/` |
| Personajes | `03_PERSONAJES/` |
| Cronología, relaciones, conocimiento e hilos | `05_CONTINUIDAD/` |
| Fuentes primarias | `00_FUENTES/historia_original/`, solo lectura |
| Histórico cerrado | `boveda/INDEX.md`, mediante enlaces |

## TEST de memoria

| # | Pregunta comprobada | Resultado | Evidencia |
|---:|---|---|---|
| 1 | ¿Existe una sola ruta de arranque? | PASA | README, `00_LEER_PRIMERO.md`, portal e índice dirigen a `nucleo/start.md` |
| 2 | ¿Están las ocho notas de Endosimbiosis? | PASA | `start`, `canary`, `state`, `profile`, `context`, `agreement`, `course`, `decisions` |
| 3 | ¿Se recupera el presente narrativo? | PASA | `CURRENT_STATE.md`: 26 de Ventisca, Año 3 |
| 4 | ¿Está clara la precedencia? | PASA | `nucleo/context.md`, sección `REGLA DE PRECEDENCIA` |
| 5 | ¿Las fuentes originales están protegidas? | PASA | `context.md` las identifica como solo lectura |
| 6 | ¿Se recupera la regla de participación de Max? | PASA | `AGENTS.md`: Max habla e interactúa en cada bloque donde está presente |
| 7 | ¿Todo pendiente pertenece a una misión? | PASA | 4/4 líneas con `m:memoria-endosimbiosis` |
| 8 | ¿La deuda histórica permanece visible? | PASA | `state.md` registra los 59 archivos sin resolverlos silenciosamente |
| 9 | ¿El histórico evita una segunda copia del canon? | PASA | `boveda/INDEX.md` enlaza, no duplica |

## Archivos organizados

- `nucleo/profile.md`: datos comprobados de Max, Codex, Windows y la carpeta del proyecto.
- `nucleo/context.md`: herramientas, mapa de memoria y precedencia.
- `nucleo/course.md`: objetivo, tramo y criterios de éxito.
- `nucleo/state.md`: misión activa, pendientes con ID y deuda del canario.
- `nucleo/decisions.md`: decisión de Max y fallo histórico documentado.
- `boveda/INDEX.md`: enlaces al histórico real del vault.
- `README.md`, `00_LEER_PRIMERO.md`, `00_INICIO_OBSIDIAN.md` y `00_INDICE_MODULAR_PC.md`: convergen en `nucleo/start.md`.
- `FINANZAS/CONCILIACION_ADMINISTRATIVA_FINAL_SOLALTO_VENTISCA_AÑO3.md`: referencia obsoleta Ventisca 1–10 sustituida por el consolidado existente Ventisca 1–26.

## Alertas y límites

1. **Canario rojo previo, resuelto por decisión de Max:** los 59 archivos obsoletos se conservaron en `_BORRAR/2026-11-03-archivos-obsoletos-no-usados/`; `_BORRAR/` quedó ignorada por Git y el canario verificó que no hay borrados fuera de esa carpeta.
2. **Sin commit de cierre:** el repositorio ya contenía una actualización extensa sin confirmar. Este trabajo no mezcla ni atribuye esos cambios previos.
3. **Perfil incompleto por diseño:** no se inventaron preferencias personales, palabra reservada ni reglas propias.
4. **Modo Prosa:** el guardián detecta después; no bloquea acciones en tiempo real.

## Verificación ejecutada

- TEST de memoria: **9/9**.
- Búsqueda de reglas antiguas de arranque: sin coincidencias que obliguen a empezar directamente en `CURRENT_STATE` o `00_INDICE_MODULAR_PC`.
- Canario: rojo únicamente por la deuda histórica ya descrita; listas de mentira y diferidos en verde.
- Validador de Núcleo Sawardo: **VALIDACIÓN CORRECTA**, sin escrituras. El enlace obsoleto Ventisca 1–10 quedó corregido hacia el consolidado existente Ventisca 1–26.
- DAISY: verde; 0 commits nuevos y 0 commits sin atribución desde su ventana de control.

## Decisiones que necesita Max

1. Confirmar o corregir la descripción de `nucleo/profile.md`.
2. Definir, mediante entrevista de una pregunta por vez, la palabra reservada y las reglas personales restantes.
