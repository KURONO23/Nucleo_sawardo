# ÍNDICE MODULAR DEL NÚCLEO SAWARDO — PC

> Entrada ligera para trabajar el núcleo sin cargar todo el vault. La fuente `00_FUENTES/historia_original/` es intocable y se consulta solo para verificar una escena concreta.
> Este índice se usa después de [[nucleo/start]]; selecciona módulos, pero no es una segunda puerta de arranque.

## Cierre mensual

- [[06_AGENTES/AUDITOR_CIERRE_MENSUAL|Auditor de Cierre Mensual]] — auditoría obligatoria al completar cada mes; coordina fuentes, vida autónoma, propagación, economía, relaciones, archivo íntegro de todos los chats y validación.
- [[05_CONTINUIDAD/PROTOCOLO_ARCHIVO_CHAT_MENSUAL|Protocolo de archivo íntegro de chats mensuales]] — conserva cada mes completo para relectura; ningún resumen sustituye las transcripciones.

## Estado rector

- [[05_CONTINUIDAD/CURRENT_STATE_26_VENTISCA_AÑO3|Estado actual — 26 de Ventisca, Año 3, 21:56, día 985]]
- [[00_FUENTES/historia_original/AÑO_3/00_ORDEN_CANONICO_DESDE_17_AÑO_3|Orden canónico mensual desde Doravia]]
- [[00_FUENTES/historia_original/AÑO_3/19_Ambar_01_a_30_Año_3|Ámbar consolidado — fuente transcriptiva hasta 10:22]]
- [[00_FUENTES/historia_original/AÑO_3/20_Ventisca_01_a_26_Año_3|Ventisca consolidado — transcripción íntegra de los días 1–26 hasta las 21:56; días 27–30 y cierre mensual abiertos]]
- [[00_FUENTES/historia_original/AÑO_3/17_Doravia_01_a_31_Año_3|Doravia consolidado — histórico, no operativo]]
- [[05_CONTINUIDAD/ARCO_LA_CORONA_DEL_GRAN_SABIO|Semilla de arco real — La Corona del Gran Sabio]]
- [[05_CONTINUIDAD/CURRENT_STATE|Resumen operativo vigente]]
- [[05_CONTINUIDAD/REGISTRO_DE_VIDA_AUTONOMA_Y_METAS_AÑO3|Vida autónoma del elenco]]
- [[05_CONTINUIDAD/RUTA_OPTIMA_DE_CRECIMIENTO_DEL_ELENCO_AÑO3|Ruta óptima de crecimiento del elenco]]
- [[05_CONTINUIDAD/PROTOCOLO_EVOLUCION_UNIVERSAL_ESTILO_ARIA_AÑO3|Protocolo universal de evolución — modelo Aria]]
- [[05_CONTINUIDAD/PROTOCOLO_EVOLUCION_UNIVERSAL_ESTILO_KAZUKI_AÑO3|Protocolo universal de evolución — modelo Kazuki]]
- [[05_CONTINUIDAD/PUNTO_DE_GIRO_TORRE_Y_NODOS|Punto de giro: depresión de Max y descubrimiento de la Red]]
- [[05_CONTINUIDAD/REGISTRO_PUNTOS_DE_INFLEXION|Registro de puntos de inflexión]]
- [[05_CONTINUIDAD/ENRIQUECIMIENTO_CAUSAL_DEL_ELENCO|Enriquecimiento causal del elenco]]
- [[05_CONTINUIDAD/ESTADO_RELACIONES_Y_ROMANCES_AÑO3|Relaciones y romances]]
- [[06_AGENTES/AGENT_REGISTRY|Registro de agentes y perfiles Luna]]
- [[06_AGENTES/PERFILES_ANTIGRAVITY_GEMINI|Perfiles equivalentes para Antigravity/Gemini]]

## Recetas de carga

### Escena cotidiana o continuación narrativa

1. Estado rector.
2. Ficha de Max si sus decisiones están en juego.
3. Fichas de los personajes presentes.
4. `PLOT_THREADS.md` solo si la escena toca un hilo activo.

### Misión o conflicto

1. Estado rector.
2. Ficha de cada participante.
3. `MISIONES_PROPUESTAS_POR_NPC_AÑO3.md` o el hilo específico.
4. Sistema relevante: rangos, G1, Quest Log, ruinas o seguridad.

### Teatro, cultura o reacción pública

1. Estado rector.
2. [[05_CONTINUIDAD/CULTURA_DE_ALDORIA_INDICE|Índice cultural]].
3. Una sola obra o festival concreto.
4. `RECEPCION_CULTURAL_DE_ALDORIA.md` si se necesita comparar reacciones.

### Economía

1. Estado rector.
2. `FINANZAS/FINANZAS_CANON_VIGENTE.md`.
3. `FINANZAS/REGISTRO_ECONOMICO_CIRCULO_MAX.md` para conocer cómo obtiene dinero cada personaje y separar salarios, misiones, dividendos y fondos institucionales.
4. `05_CONTINUIDAD/HISTORIAL_ECONOMICO_CONCILIADO.md` solo para asientos anteriores.

### Región, fauna, flora, minerales o dungeon

1. Región concreta en `02_MUNDO/`.
2. `FAUNA_Y_CRIATURAS.md` o `FLORA_Y_ALIMENTOS.md` según corresponda.
3. Sistema específico de `04_SISTEMAS/`.
4. Bestiario D&D/Pathfinder solo para las criaturas presentes; no cargar el catálogo completo.

## Capas que no se cargan por defecto

- `00_FUENTES/historia_original/`: solo lectura puntual.
- `07_ROLEPLAY/HISTORICO_DELTAS_*`: auditoría, no contexto diario.
- `08_NOVELA/`: escritura literaria, no continuidad operativa.
- `AMISTADES_DE_LA_TIERRA_DE_MAX/`: solo cuando aparezca una persona o conversación de la Tierra.
- Imágenes, PDF, DOCX y archivos de `tmp/`: no se adjuntan salvo tarea específica.

## Regla de salida

Al terminar una sesión, guardar solo un delta breve con hechos confirmados, decisiones del usuario, consecuencias, conocimiento distribuido y pendientes. No duplicar la historia completa en otro archivo.
