# Sawardo para ChatGPT — edición optimizada

## Para jugar

1. Guarda la carpeta **OPTIMIZADO completa en Drive**, incluida BIBLIOTECA_OPCIONAL. Esa biblioteca debe estar disponible para consultas posteriores; no hace falta leerla entera al empezar.
2. Dale a ChatGPT el enlace real a esa carpeta mediante tu flujo habitual con Drive. **SUBIR_A_CHATGPT** conserva su nombre por compatibilidad: contiene los cinco documentos operativos, pero no requiere adjuntarlos al chat.
3. Envía: «Consulta esta carpeta de Drive. Lee primero 00_MOTOR_RP.md y 01_PRESENTE_Y_ULTIMA_ESCENA.md. Los demás archivos se consultan según la escena; usa el índice para buscar en BIBLIOTECA_OPCIONAL cuando falte detalle. No leas toda la carpeta de una vez. Reanudamos el 26 de Ventisca, Año 3, después de las 21:56. Mantén escenas extensas y a Max hablando. Preséntame cinco alternativas nuevas sin ejecutarlas».
4. ChatGPT debe buscar y abrir el módulo pertinente con su conexión disponible a Drive, sin pedirte adjuntos por defecto. Si no puede acceder, que identifique el archivo faltante y solicite su enlace o permiso. Las rutas locales del índice no se convierten automáticamente en enlaces de Drive.
5. Al terminar pide la transcripción literal disponible y los cambios de continuidad por separado. Guarda el tramo completo; no reemplaces chats con resúmenes.

La biblioteca conserva el Markdown derivado completo por documentos y temas, incluidos todos los personajes. Las fuentes mensuales completas permanecen en el núcleo de PC; el paquete incluye la última escena literal para reanudar. Esto no es una consolidación de fuentes ni una nueva auditoría del canon. Esta tarea prepara archivos locales: no confirma que estén subidos o accesibles en Drive.

## Resultado medido

- Arranque: 5 archivos, 288,976 bytes UTF-8.
- Monolito anterior de referencia: no disponible (monolito histórico eliminado).
- Reducción de carga inicial en bytes: no calculada.
- Biblioteca bajo demanda: 27 archivos; 342 documentos íntegros.
- Fuente reciente incluida: corte final del día 26 de Ventisca, 21:56.

Se mide tamaño de archivos, NO tokens, velocidad de respuesta ni consumo real de contexto. No se ha probado dentro de tu cuenta de ChatGPT. La reducción elimina carga inicial innecesaria; no garantiza resolver otros problemas de rendimiento o límites de tu plan.

## Qué cambió

Motor breve sin tareas de PowerShell/Git como requisitos de cada turno; reglas de extensión y participación preservadas. Retratos para escenas y fichas completas bajo demanda. Documentos con procedencia, índice y hashes. Sin duplicar meses enteros en el arranque. El presente refleja el reloj y el colaborador ya corregidos en el núcleo; conserva como pendiente la discrepancia entre el disco sobre la mesa y la bolsa cerrada. La exportación no modifica el núcleo original.

## Regeneración y límites

Ejecutar GENERAR_NUCLEO_CHATGPT.ps1 en el núcleo genera esta edición y una copia idéntica en la carpeta externa sawardo_CHATGPT/OPTIMIZADO. El compilador anterior sigue disponible solo con -ArchivoCompleto; NO es la versión recomendada para jugar.

Si cambia la fuente mensual o CURRENT_STATE, el generador se detiene: hay que revisar PRESENTE.md y actualizar corte_revisado.json después de comprobar el nuevo corte. Nunca se adapta el presente a ciegas. La biblioteca se regenera desde los documentos del núcleo. VALIDACION.json registra integridad y cobertura; no certifica hechos narrativos contradictorios ni rendimiento de ChatGPT.

Los archivos viejos se conservan fuera de OPTIMIZADO. En Drive puedes mantener tu archivo histórico separado, pero dirige la sesión a OPTIMIZADO para no mezclar versiones. No se ha publicado nada en GitHub ni se ha escrito en Drive.

Orientación consultada: [OpenAI — aportar contexto pertinente y organizar proyectos](https://learn.chatgpt.com/docs/use-chatgpt#bring-the-right-context-into-chatgpt). La selección y división de este paquete es una decisión de diseño propia, no una garantía de OpenAI.
