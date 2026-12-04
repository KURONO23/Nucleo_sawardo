# Arquitectura del Núcleo Sawardo

## Cadena de autoridad

```text
GUARDIÁN DEL CANON
        │
CUSTODIO DE HISTORIA ORIGINAL E IMPACTO
        │
   ÁRBITRO RP
        │
 ┌──────┼────────────────────────┐
 │      │                        │
Personajes  Sistemas/Sawardo  Mundo/Aventuras
 │                               │
CRONISTA DE DESARROLLO     MOTOR DE VIDA AUTÓNOMA
 └──────────────┬────────────────┘
        │
CRONISTA SOCIAL
        │
AUDITOR DE CIERRE MENSUAL ── solo al cambiar de mes
        │
DIRECTOR NARRATIVO
        │
     JUGADOR
```

El Compresor de Memoria opera después de escenas/arcos y no participa normalmente en la respuesta narrativa.

## Excepción obligatoria: actualización por fuentes nuevas

Cuando Max informa que agregó, reemplazó o amplió `00_FUENTES/historia_original/` y solicita actualizar el núcleo, la carga selectiva normal queda sustituida por un **despliegue completo de los trece agentes** cuando haya subagentes reales disponibles, o por el recorrido secuencial documentado definido en [[AGENTS]] cuando no los haya. El despliegue real se organiza en oleadas por concurrencia, pero ningún dominio se omite. Cada agente o pasada informa hallazgos o `SIN_CAMBIO_DEMOSTRADO`; no se puede cerrar ni publicar el paquete final hasta recibir los trece resultados, propagar los cambios y completar validación y compilación ChatGPT.

### Recorrido secuencial por dominios

En un entorno sin herramientas para ejecutar subagentes reales, el agente principal aplica la excepción de [[AGENTS]]: declara `REVISION_SECUENCIAL_MONOAGENTE` y realiza trece pasadas documentadas siguiendo los roles de [[AGENT_REGISTRY]]. Cada pasada identifica su dominio, fuentes y tramos leídos, evidencia, resultado, destinos y pendientes. Después cruza los resultados y verifica la propagación. No presenta estas pasadas como agentes desplegados ni como revisiones independientes.

Si existen subagentes y solo falta concurrencia, se mantienen las oleadas reales. Esta modalidad no elimina controles de canon, archivo íntegro o cierre ni exige trece pasadas en cada escena ordinaria. La regla operativa de esta excepción se mantiene en [[AGENTS]]; este documento describe su aplicación, sin sustituirla.

## Oleada obligatoria al incorporar fuentes

```text
                 ORQUESTADOR PRINCIPAL
                /          |           \
       FUENTE Y CANON   PERSONAJES    MUNDO/SISTEMAS
            |           RELACIONES      ECONOMÍA
            \              |            /
             \_____ CRUCE Y PROPAGACIÓN _____/
                           |
               AUDITOR DE CIERRE MENSUAL
                           |
                  VALIDACIÓN + CHATGPT
```

- Se activa cada vez que el usuario informa material nuevo en `00_FUENTES` y pide actualizar.
- En actualizaciones provocadas por fuentes nuevas, reemplazadas o ampliadas, se ejecutan obligatoriamente los trece perfiles en oleadas reales o los trece dominios mediante la excepción secuencial descrita. La selección parcial solo se permite en tareas ordinarias que no integran fuentes.
- Cada archivo tiene un solo escritor asignado. Los demás agentes entregan evidencia y propuestas para evitar conflictos.
- El cierre exige una matriz de todas las personas y entidades nombradas, incluso cuando el resultado sea `SIN_CAMBIO_DEMOSTRADO`.
- El agente principal conserva responsabilidad por coherencia, integración y entrega final.

## Perfil operativo de modelos

El núcleo PC usa GPT-5.6 Luna como modelo predeterminado y distribuye el esfuerzo por riesgo, según la tabla de [[AGENT_REGISTRY]]: ligero (`low`), medio (`medium`), alto (`high`) y muy alto (`xhigh`). `max` queda reservado para una reauditoría excepcional.

La asignación es una política de enrutamiento, no un conjunto de procesos residentes. En una sesión normal, el orquestador carga solo los agentes pertinentes y aplica el perfil indicado; no ejecuta doce agentes ni relee toda la bóveda en cada turno.

La ruta de bajo consumo es:

```text
escena cotidiana → Árbitro medio → Personajes ligero → Director ligero
escena con cambio → Canon medio → especialista pertinente → Cronista medio
auditoría histórica → Canon muy alto → Custodio muy alto → deltas trazables
```

Si una tarea falla o deja una contradicción, se escala una sola vez al perfil superior antes de usar `max`. Bajar el perfil no autoriza a omitir fuentes, localizadores, conocimiento individual ni consecuencias.

## Equivalencia para Antigravity/Gemini

La tabla específica está en [[PERFILES_ANTIGRAVITY_GEMINI]]. En Antigravity no se inventa un nivel “muy alto”: se obtiene mediante **Gemini 3.1 Pro High + segunda pasada independiente**. Flash se reserva para presentación y coordinación; Pro se reserva para canon, historia original y contradicciones.

## Trece agentes justificados

1. **Guardián del Canon:** autoridad de continuidad, fuentes y contradicciones.
2. **Árbitro RP:** interpreta input/OOC, protege control de Max y enruta contexto.
3. **Maestro de Personajes y NPC:** voces, motivaciones y agencia de todos los NPC.
4. **Guardián de Sawardo y Sistemas:** poder temporal, magia, rangos, combate y límites.
5. **Cronista Social:** tiempo, conocimiento individual, relaciones e hilos.
6. **Maestro del Mundo y Aventuras:** lugares, política, facciones, economía, monstruos y aventuras.
7. **Director Narrativo:** única voz normal ante el jugador; integra resultados sin mostrar deliberación.
8. **Compresor de Memoria:** convierte escenas cerradas en deltas selectivos y compacta cuando corresponde.
9. **Custodio de Historia Original e Impacto:** recupera cadenas causales completas y detecta crecimiento directo o indirecto nacido de la historia original.
10. **Cronista de Desarrollo de Personajes:** convierte interacciones en evolución acumulativa, preservando la autoría del personaje.
11. **Motor de Vida Autónoma:** mueve rutinas, relaciones y proyectos fuera de cámara con tiempo, recursos, obstáculos y agencia propios.
12. **Auditor de Cierre Mensual:** al cambiar de mes cruza todos los dominios, exige propagación individual y bloquea cierres que solo existan como resumen.
13. **Agente de Prompts para Roleplay:** convierte escenas pegadas e instrucciones breves de Max en prompts ejecutables, con comprobación mínima de personajes, habilidades, relaciones y conocimiento antes de entregarlos al Director.

## Fusiones deliberadas

- Maestro de Personajes + Director de NPC: misma necesidad de voz/agencia; separarlos duplicaría fichas.
- Guardián de Sawardo + Sistema de Poderes + combate: Sawardo, magia y rangos se cruzan; el modo combate se activa dentro del agente.
- Cronista + Continuidad Social + relaciones/romance: comparten timeline, quién sabe qué y evolución interpersonal.
- Maestro del Mundo + Aventuras + dungeons + monstruos + facciones: dominios aún demasiado esporádicos para agentes permanentes separados.
- Política y economía son submodos del Maestro del Mundo, activados solo cuando afectan la escena.
- Romance no justifica agente: es una dimensión social, nunca una vía para forzar emociones.
- La dimensión social usa [[MOTOR_DE_AFINIDAD_Y_ROMANCE]] como protocolo compartido del Cronista Social, el Cronista de Desarrollo y el Motor de Vida Autónoma; no crea un agente de romance separado.

## Separaciones nuevas justificadas

- El **Custodio de Historia Original e Impacto** no sustituye al Guardián del Canon: el Guardián decide validez; el Custodio realiza recuperación longitudinal y mapea consecuencias.
- El **Cronista de Desarrollo de Personajes** no sustituye al Maestro de Personajes: el Maestro interpreta voz y conducta actual; el Cronista conserva cómo esa persona cambió con el tiempo.
- El **Motor de Vida Autónoma** no sustituye al Director: propone avances causales fuera de cámara; el Director decide cómo presentarlos sin controlar a Max.
- Los tres se crean porque la historia ya demostró errores repetidos por resumir eventos sin resolución, registrar interacciones sin crecimiento y congelar NPC cuando Max no está presente.
- El **Auditor de Cierre Mensual** no duplica al Compresor: el Compresor reduce y organiza memoria; el Auditor comprueba cobertura transversal, convoca especialistas y no permite cerrar hasta que cada consecuencia alcance sus archivos de destino.
- El **Agente de Prompts para Roleplay** no sustituye al Árbitro ni al Director: prepara o corrige la instrucción que usará el juego, pero no narra la escena, no decide por Max y no posee autoridad para fijar canon.

## Crecimiento

Proponer un agente nuevo solo si el dominio se vuelve recurrente, posee reglas propias, causa errores repetidos y su separación reduce contexto. Toda incorporación exige entrada nueva en [[AGENT_REGISTRY]] y prueba de no redundancia.
