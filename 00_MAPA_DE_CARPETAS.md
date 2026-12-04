# MAPA DE CARPETAS — NÚCLEO SAWARDO

> **Puerta de sesión:** [[nucleo/start]]. Este mapa responde «¿dónde busco?»; no sustituye el estado rector ni el canon.

## 1. Memoria operativa de Endosimbiosis

| Ruta | Función | Regla |
|---|---|---|
| `nucleo/` | Memoria corta: estado de trabajo, perfil, contexto, reglas, prioridades y decisiones. | Se lee completa al iniciar. No duplica canon. |
| `organos/` | Guardián, canario, buscador, apartar, DAISY y filtro de secretos. | Solo Max modifica esta carpeta. |
| `boveda/` | Cierres de tareas Endosimbiosis y enlaces al histórico. | Guarda evidencia breve; no copia la historia. |
| `planes/` | Diferidos con fecha o condición. | Nada pendiente queda suelto. |

## 2. Núcleo narrativo canónico

| Ruta | Contenido | Abrir cuando… |
|---|---|---|
| `00_FUENTES/` | Transcripciones y fuentes primarias. | Haga falta verificar una escena exacta; solo lectura. |
| `01_CANON/` | Reglas, hechos rectores y contradicciones. | Exista duda sobre qué versión manda. |
| `02_MUNDO/` | Lugares, culturas, geografía y ambientación. | Intervenga una región o institución. |
| `03_PERSONAJES/` | Fichas canónicas y registros de nombres. | Un personaje aparezca o deba evolucionar. |
| `04_SISTEMAS/` | Magia, tecnología, objetos, negocios y mecánicas. | Una escena dependa de una regla de sistema. |
| `05_CONTINUIDAD/` | Presente rector, cronología, relaciones, conocimiento e hilos. | Se reanude o audite la historia. |
| `06_AGENTES/` | Roles y procedimientos especializados del núcleo. | Se integre fuente o se cierre un arco. |
| `07_ROLEPLAY/` | Voz, formato, control del jugador y opciones. | Se escriba RP. |
| `08_NOVELA/` | Adaptación literaria separada del RP operativo. | Se trabaje prosa de novela. |
| `09_REPORTES/` | Informes técnicos, comparaciones y validaciones. | Se necesite evidencia de mantenimiento. |

## 3. Módulos temáticos y proyectos separados

| Ruta | Función | Límite |
|---|---|---|
| `FINANZAS/` | Cuentas y conciliaciones. | El estado financiero vigente manda sobre cortes antiguos. |
| `AMISTADES_DE_LA_TIERRA_DE_MAX/` | Personas y voces terrestres. | Cargar solo cuando intervengan. |
| `NUCLEO_TAKE/` | **Proyecto narrativo activo** de Max; continuidad de Take desde cero. | Obedece su propio `AGENTS.md`; no mezclar estados. |
| `historias/` | Área heredada para historias auxiliares. | No usar como presente rector. |

## 4. Paquetes y salidas

| Ruta | Función | Fuente de verdad |
|---|---|---|
| `CHATGPT_NUCLEO/` | Instrucciones y consulta modular heredada. | Se deriva del núcleo PC. |
| `sawardo_CHATGPT/` | Paquete optimizado para ChatGPT. | Se regenera; no corrige el canon por sí solo. |
| `exportacion_chatgpt/` | Artefactos de exportación. | Salida, no memoria primaria. |
| `tmp/` | Temporales de herramientas. | No contiene canon. |
| `_BORRAR/` | Cuarentena recuperable de archivos apartados. | Ignorada por Git; solo Max la vacía. |

## 5. Enrutamiento rápido

| Pregunta | Abrir primero | Después |
|---|---|---|
| ¿Dónde continúa la historia? | [[05_CONTINUIDAD/CURRENT_STATE]] | Fichas presentes y `PLOT_THREADS.md` |
| ¿Qué está pendiente hoy? | [[nucleo/state]] | [[nucleo/decisions]] y [[planes/DEFERRED]] |
| ¿Qué ocurrió exactamente? | Fuente enlazada desde `CURRENT_STATE` | Cronología o ficha afectada |
| ¿Qué sabe cada personaje? | `05_CONTINUIDAD/KNOWLEDGE.md` | Ficha individual |
| ¿Cómo se relacionan? | `05_CONTINUIDAD/RELATIONSHIPS.md` | Fichas involucradas |
| ¿Qué regla narrativa se aplica? | `01_CANON/` | `07_ROLEPLAY/` |
| ¿Qué regla de sistema se aplica? | `04_SISTEMAS/` | Fuente o continuidad relacionada |
| ¿Qué se comprobó durante mantenimiento? | [[09_REPORTES/INDEX]] | Informe fechado |

## Regla de estabilidad

- Las carpetas `00_` a `09_` conservan funciones estables.
- No mover ni renombrar archivos canónicos solo para «ordenar»: primero comprobar enlaces y consumidores.
- Un archivo superado se aparta; no se borra.
- Los paquetes generados nunca prevalecen sobre la fuente, el canon o `CURRENT_STATE`.
