# Protocolo de integración de sesiones de Take

## Activación

Se aplica cuando Max entrega un archivo Markdown con nuevas escenas jugadas de `TAKE_GAMER_A1` y solicita actualizar el núcleo.

## Principio

La transcripción es evidencia de procedencia, no el único destino de la información. Una sesión no queda integrada hasta que cada cambio se propaga al archivo rector correspondiente.

## Flujo por cada entrega

1. Guardar la sesión completa como fuente nueva, sin sobrescribir sesiones anteriores.
2. Determinar fecha inicial, fecha final, hora, lugar y último punto realmente jugado.
3. Separar decisiones del jugador, escenas ocurridas, paneles aplicados, alternativas no elegidas, propuestas del asistente y correcciones posteriores.
4. Auditar tiempo, HP, MP, EXP, atributos, habilidades, inventario, dinero, misiones y condiciones.
5. Conciliar la economía directamente en la fuente según 100 cobres = 1 plata y 10 platas = 1 oro.
6. Actualizar el presente operativo y la cronología.
7. Propagar personajes, apariencia, conocimiento, relaciones y evolución causal. Si una afinidad confirmada alcanza 70/100, crear o actualizar la ficha individual del personaje y enlazarla en el índice; hacerlo antes si el vínculo crece en escenas propias y tiene un hilo futuro concreto, como Rada. No dejarlo solo en una ficha grupal.
8. Propagar lugares, cultura, gastronomía, criaturas, política y extensiones de Moldavia que hayan sido demostradas.
9. Propagar habilidades, reglas nuevas de `The Gamer`, límites y descubrimientos.
10. Propagar trabajos, negocios, proyectos, deudas, reputación y consecuencias económicas.
11. Registrar vida autónoma plausible de NPC recurrentes cuando haya transcurrido tiempo fuera de cámara.
12. Revisar filtro temporal y posibles ecos con la rama de Max sin forzar convergencia.
13. Actualizar los adaptadores `CHATGPT/` y el paquete ChatGPT vigente desde el núcleo principal.
14. Ejecutar validadores y documentar contradicciones o pendientes reales.

## Destinos mínimos

- `00_FUENTES/` y los directorios `FUENTES/` o `SESIONES/` de los adaptadores.
- `05_CONTINUIDAD/CURRENT_STATE_TAKE.md` y cronología acumulada.
- `03_PERSONAJES/` para Take y toda persona afectada.
- Ficha individual obligatoria para cada persona con afinidad confirmada de 70/100 o más, o con vínculo recurrente en crecimiento demostrado por escenas y un hilo futuro concreto; cifra y escena de origen verificables. Esto no convierte el vínculo en romance ni concede confianza en otros ámbitos.
- `02_MUNDO/` para lugares, cultura, alimentos, fauna y extensiones.
- `04_SISTEMAS/` para The Gamer, magia, oficios, proyectos y crecimiento.
- economía, inventario, misiones, relaciones, conocimiento e hilos.
- estado persistente y fuentes de ChatGPT.

Un hecho que solo permanezca en un resumen se considera `NO_PROPAGADO`.

## Cierre del primer mes

Cuando la historia alcance el último día de Albor, Año 1, realizar un cierre mensual completo:

- cronología causal del 1 al 31 de Albor;
- evolución de Take y balance de nivel, EXP, habilidades y atributos;
- libro mayor de ingresos, gastos, activos, deudas y proyectos;
- inventario físico y almacenado conciliado;
- misiones completadas, fallidas, activas y emergentes;
- fichas de todos los personajes recurrentes;
- relaciones, conocimiento individual, promesas y conflictos;
- evolución de Cernova y Moldavia;
- gastronomía, criaturas, oficios, magia y sistemas descubiertos;
- vida autónoma y metas de corto, mediano y largo plazo;
- desarrollos paralelos respecto de Max;
- hilos abiertos para Bruma;
- compactación mensual con fuentes y trazabilidad;
- regeneración y validación de los paquetes ChatGPT.

El paso a Bruma no se autoriza hasta cerrar contradicciones mecánicas o dejarlas marcadas expresamente como `PENDIENTE_DE_RECONCILIACIÓN` con condición de resolución.
