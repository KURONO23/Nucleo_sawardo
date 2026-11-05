"""Propaga escenas y correcciones del 27–28; conserva las fichas anteriores como historia."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ACTUALIZAR_CORTE_28_LLUVIA import ROOT, read, write, prepend_history

SOURCE = '`00_FUENTES/isekai the gamer, 27 de lluvia.md`'

def main():
    prepend_history('03_PERSONAJES/RADA_MIRESCU.md', '''# Rada Mirescu — ficha canónica

## Identidad, apariencia y voz

Empleada del gremio de Vălgrad; cabello castaño oscuro recogido, voz profesional precisa y humor seco. Conserva oficio y horario; el trato personal no modifica requisitos del gremio. Los rasgos y microinteracciones anteriores permanecen en el historial de esta ficha.

## ESTADO VIGENTE — 28 de Lluvia, 22:35

Afinidad **61/100**, último encuentro confirmado el 28. Hubo un beso correspondido y atracción demostrada; no existe relación formal ni exclusividad. Salida de baile pendiente de fecha; no reaparecer como si el paseo del 27 aún estuviera por ocurrir.

## CRONOLOGÍA y evolución causal

- 27, 16:40: se encuentran junto al canal y pasean. En la terraza de Mihai acepta probar Sour de Vălgrad, prefiere cítricos y menos dulzor. Invitación respetuosa y experiencia compartida: 56→58.
- Conversan sobre el hogar lejano de Take, Ana, Doru, Ilinca, La Vela de Abedul, cocina y salchipapas. Take habla sin revelar ciudad ni país por corrección expresa del jugador. Compartir y escuchar: 58→59.
- 27, 20:47–20:54: Take la acompaña a casa. Por elección del jugador la toma suavemente de la cintura, agradece la tarde y la besa; ella corresponde. 59→61. Rada pide naturalidad y trato profesional en el gremio; acepta volver a pasear, sin fecha cerrada.
- Interludio solicitado por el jugador: a Rada le gustó el beso y querría repetirlo; todavía no está enamorada ni ha decidido formalizar. Es conocimiento del narrador, no información disponible a Take.
- 28: recibe cuatro pastelillos de miel y canela, comparte un descanso y habla de cartografía, 37 correcciones, lectura, música tradicional y baile. Su abuela le enseñó a bailar; cuenta una competición y muestra su faceta competitiva. Ensayan brevemente y dejan un baile pendiente. Afinidad se conserva en61; regalo y consulta no dan puntos automáticos.

## RELACIONES VIVAS y límites

Take: curiosidad y atracción recíproca con un gesto concreto; la cifra no permite leer su mente. Su trabajo continúa independiente. No conoce automáticamente el vínculo de Take con Sabina ni su sistema privado. La broma sobre «locura» no es diagnóstico, atributo oculto ni regla sobre mujeres.

## RUTA AUTÓNOMA — SEMILLA / PENDIENTE

Corto: jornada y documentos/cartografía. Medio: decidir cuándo proponer o aceptar el baile. Largo: intereses de mapas y aprendizaje, sin carrera nueva inventada. Condición de salida: encuentro o comunicación jugada. El POV del27 es hecho fuente; una auditoría no fabrica otra noche o nuevos pensamientos.

## FUENTES Y CORRECCIONES

''' + SOURCE + ''', L3173–3823, L4877–5130, L5551–6095, L6550–6955 y L11469–13047. Las menciones de56 del historial corresponden al26 y están superadas. No borrar el beso bajo la fórmula «sin romance automático».
''')
    prepend_history('03_PERSONAJES/SABINA.md', '''# Sabina — ficha canónica

## Identidad y voz

Crupier de Las Cuatro Llaves: chaleco borgoña, camisa blanca, cabello castaño recogido. Segura, profesional y juguetona; conoce a Take como Jhonatan. Conserva su meta previa de ahorrar para un café en propiedad familiar.

## ESTADO VIGENTE — 28 de Lluvia, 22:35

Afinidad **77/100**. Interés romántico mutuo demostrado mediante dos besos; sin relación formal exclusiva. Segunda cita confirmada: **29 de Lluvia, 16:00, La Copa de Cobre**. Sabina decide restaurante y actividad posterior; esa sorpresa no se inventa como hecho ya ocurrido.

## CRONOLOGÍA y evolución causal

- Noche27: Take vuelve al casino, juega y conversa con ella. Sabina conserva límites profesionales y recuerda la segunda salida; Take no tiene que comprar su interés mediante ganancias.
- Al cerrar la mesa, conversan con más cercanía; afinidad74→75. Ella quiere conocerlo fuera de su desempeño como aventurero o jugador.
- Madrugada28, antes de01:17: Take la acompaña a casa. Primer beso correspondido y segundo iniciado por Sabina;75→77. Ella pide que la próxima salida no sea una exhibición de apuestas ni una negociación comercial. Take acepta.
-01:17: acuerdan la próxima cita. No adelantarla al28 ni considerar que ya cenaron el29.

## RELACIONES VIVAS

Take: atracción y confianza, con acuerdos cotidianos; no promesa de exclusividad. Trabajo: responsabilidad de crupier; no arregla cartas ni premios. No sabe por defecto lo sucedido con Rada ni ve THE GAMER.

## RUTA AUTÓNOMA — SEMILLA / PENDIENTE

Corto: trabajo y preparar el plan del29. Medio: conocer mejor a Jhonatan sin exigencias de demostración. Largo: ahorro para el café; no existe inversión confirmada. Revisar su evolución al encuentro, sin resolver compras ni negocios fuera de escena.

## FUENTES Y CORRECCIONES

''' + SOURCE + ''', L7020–9230, L9350–9428 y L9562–9831. El74 de la ficha anterior y el75 intermedio no reemplazan el77 final. «Sin relación formal» no significa que no hubo besos.
''')
    write(ROOT / '03_PERSONAJES/MIHAI_TABERNERO_VALGRAD.md', '''# Mihai — tabernero de Vălgrad

## Identidad estable y voz

Tabernero de la terraza junto al canal de Vălgrad, hombre de unos cuarenta años, presentado secando una copa detrás de una barra limpia con botellas. No hay descripción física completa: completar con observación futura, sin inventar rasgos retroactivos. Trato atento, curioso y práctico; contrasta el entusiasmo de Take con la necesidad de reproducibilidad. No confundir con Mihail Dragan, comerciante textil de Cernova.

## ESTADO VIGENTE — último encuentro27 Lluvia

Colaborador culinario del Sour de Vălgrad, prototipo02 gradoA. Conoce a Take y a Rada como clientes. Afinidad numérica no fijada. No hay sociedad, contrato, cesión de receta, regalías ni fama regional.

## CRONOLOGÍA y evolución causal

27,11:38: Take pregunta por cócteles; Mihai presenta mezclas locales. Take propone adaptar una bebida de su tierra con destilado de uva y elementos disponibles. Mihai permite inspeccionar y preparar muestras, aporta ingredientes, utensilios y experiencia. Primera pruebaB; segundaA. Muestras consumidas, sin gasto personal de Take ni bebidas almacenadas. Por la tarde sirve cócteles a Take y Rada y participa en una prueba de papas fritas. Pasa de anfitrión a colaborador con experiencia práctica compartida.

## RELACIONES VIVAS

Take aporta concepto y técnica de barra; Mihai aporta recursos y conocimiento local. No atribuir todo el trabajo a uno ni inventar propiedad exclusiva. Rada prueba las bebidas y conversa como cliente, no como socia. Mihai desconoce la interfaz privada.

## RUTA AUTÓNOMA — SEMILLA / PENDIENTE

Corto: atender el establecimiento. Medio: repetir y ajustar receta si acuerdan otra prueba. Largo: posible especialidad comercial, condicionada a costes, consistencia y demanda. Ningún resultado comercial se da por ejecutado.

## Fuentes

''' + SOURCE + ''', L1898–2783, L3548–3704, L4219–4350. Ficha creada por recurrencia, proyecto e hilo concreto, sin inventar afinidad70.
''')
    p=ROOT/'03_PERSONAJES/INDEX.md'
    s=read(p)
    s += '\n\n## Actualización28 Lluvia\n\n[[MIHAI_TABERNERO_VALGRAD]]: colaborador culinario recurrente. Rada61 y Sabina77; las cifras anteriores de esta nota son históricas. Fichas individuales preservan besos, acuerdos, fuente y conocimiento privado.\n'
    write(p,s)
    p=ROOT/'03_PERSONAJES/TAKE_GAMER.md'
    s=read(p)
    s=s.replace('> Estado rector:', '> Estado histórico al arranque de la sesión:')
    s=s.replace('## 2.1 Estado vigente —27', '## 2.1 Estado histórico —27').replace('## 2.1 Estado vigente — 27', '## 2.1 Estado histórico — 27')
    s=s.replace('No intenta seducir.', 'No actúa como seductor automático; puede expresar interés o besar cuando el jugador lo decide, como ocurrió con Rada y Sabina.')
    write(p,s)
    prepend_history('03_PERSONAJES/TAKE_GAMER.md', '''# Take — presente y evolución al28 Lluvia

## ESTADO VIGENTE

28 Lluvia22:35, habitación de Vălgrad, despierto. Nivel15/E, EXP1.331, HP251/251, MP145/145, dinero4.454C. FUE16 VIT19 AGI19 INT24 PER23 SUE18 VOL16; puntos0; INVENTORY II11/100PI. Ver [[CURRENT_STATE_TAKE]].

## Identidad y voz confirmadas

Jhonatan/Takemaru/Take,1,78m; no usa lentes. Experiencia en diseño de modas, casino/crucero, DJ, cocina, barra y restaurantes. **Nunca estudió en universidad ni ingeniería.** Puede observar un molino y describir indicios; no diagnosticar estructuras por formación inexistente. Usa «papi» o «brother» con amigos varones, no «compadre» como muletilla; «mami/chola/flaca» solo con amigas de confianza establecida; Rada y Sabina por su nombre. Voz expresiva y humor situacional, sin obligar a gritar cada frase. THE GAMER conversa con él por canal privado, sin desaparecer de las escenas ni hablar por terceros.

## Evolución y relaciones

27–28: proyecto Sour con Mihai, paseo y beso con Rada, casino y dos besos con Sabina, trabajo gremial, gacha y conciliación. No es un conquistador automático, pero tampoco se borran sus elecciones románticas. Sabina77, Rada61; no exclusividad pactada. No usar barras para resolver consentimiento o conocer intimidad. Conserva sus vínculos previos con Ana, Doru, Ilinca y el resto.

## Conocimiento y ruta autónoma

No sabe que Max está en el mundo. La indicación de no mencionar Lima/Perú se aplica a sus revelaciones en RP; su ficha de origen se conserva para el autor. La formación y el origen conocidos por narrador no se transfieren a NPC. Las anécdotas terrestres que cuenta son relatos suyos, no hechos verificados de personas reales ni permiso para conductas futuras. Cita29, baile sin fecha, rangoD en revisión y posibles tasaciones siguen pendientes; decisiones mayores del jugador.

## Fuentes

''' + SOURCE + ''', decisiones L3845, L12211, L13735, L16645, L17326 y cierre L17668–17883; escenas relacionales en fichas. Historia y rasgos anteriores se conservan debajo.
''')
    social='''# Relaciones y vida autónoma — corte28 Lluvia22:35

Rada61: beso correspondido27, salida de baile pendiente; trabajo independiente y conocimiento privado del POV separado. Sabina77: dos besos y cita29 a16:00 en La Copa de Cobre, sin exclusividad. Mihai: colaboración Sour y papas, afinidad sin cifra. Ver fichas individuales para escenas, límites y metas.

Ana, Doru e Ilinca fuera de cámara en Cernova por decisión del jugador (fuente L588). Sus objetivos personales y vida propia continúan: no sincronizar barras, objetos ni recompensas por acceso remoto sin escena válida. Al regresar recuperar lo ocurrido y derivar avances causalmente conforme a tiempo, recursos y metas, sin congelarlos ni regalarles victorias. No se jugó ese regreso.

Mostrar afinidad exclusivamente al interactuar con la persona. Los paneles generales del chat que listaron ausentes no establecen una nueva regla. Broma «hot/crazy»: no diagnóstico ni mecánica canónica. No transferir el POV de Rada a Take.

Fuente: sesión27–28; escenas y referencias en fichas. Cierre mensual NO_APLICA: Lluvia termina el30 y el corte está en28.
'''
    prepend_history('05_CONTINUIDAD/RELACIONES_Y_VIDA_AUTONOMA_TAKE.md',social)
    for rel in ['03_PERSONAJES/ANA.md','03_PERSONAJES/DORU.md','03_PERSONAJES/ILINCA_RUSU.md']:
        p=ROOT/rel
        write(p,read(p)+'\n\n## Sincronización al28 de Lluvia\n\nFuera de cámara en Cernova por decisión expresa del jugador en la nueva fuente L588. Sin cifras nuevas verificadas ni premios transferidos. Mantener metas, autonomía e historia; recuperar avances causales al regreso, sin inventar una escena de contacto remoto.\n')
    culinary='''## Desarrollo jugado27 de Lluvia — Vălgrad

**Sour de Vălgrad:** Take y Mihai adaptan una bebida de uva usando destilado local, cítricos, dulce y técnica de espuma disponible; no equivale automáticamente a pisco terrestre ni a una receta de alquimia. Prototipo01 B, prototipo02 A. Ingredientes/utensilios de Mihai y muestras consumidas;0C personales por pruebas,0EXP general, sin bebidas en INVENTORY. Dos rondas de dos cócteles a Take/Rada cuestan40C cada ronda. Falta reproducibilidad/coste y acuerdo comercial; no hay regalías o distribución regional.

**Papas fritas:** preparación con Mihai, plato pequeño10C, experiencia compartida con Rada. Las salchipapas se recuerdan en Cernova; no se cocinaron aquí por mencionarlas ni están masificadas en Moldavia. La ruta de Max en Tornhaven no otorga a Take conocimiento de Max ni propiedad ajena.

**Pastelillos28:** cuatro de miel/canela y envoltorio24C, entregados a Rada. No permanecen en inventario de Take. Fuente sesión nueva L1898–2783,L3548–3704,L4219–4350,L11469–13047.
'''
    p=ROOT/'02_MUNDO/GASTRONOMIA_E_INGREDIENTES_AÑO1.md'; write(p,read(p)+'\n\n'+culinary)
    p=ROOT/'04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md'; write(p,read(p)+'\n\n'+culinary)
    p=ROOT/'02_MUNDO/VALGRAD_Y_RUTAS_AÑO1.md'
    write(p,read(p)+'''\n\n## Lugares y trabajos27–28 Lluvia

Terraza de Mihai junto al canal: pruebas del Sour y papas fritas; no asignar nombre comercial no demostrado. La Copa de Cobre: punto acordado con Sabina para29,16:00. Molino Viejo E-231: inspección de tres puntos, registro de restos vegetales, oxidación, humedad y grietas; sin diagnóstico de ingeniería. Bosque oriental E-232:8tallos de menta y6hojas de rocío, recogidos legalmente y entregados. Una ardilla observada no es monstruo ni nueva entrada de botín. Posible casa de subastas todavía no visitada: valor y condiciones del Núcleo Dorado desconocidos.
''')
    p=ROOT/'07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md'
    write(p,read(p)+'''\n\n## Correcciones autorales27–28 Lluvia

THE GAMER conversa en privado con Take: respuestas, humor y análisis con información limitada. No todos lo oyen. Mantener diálogo **Nombre:** y apariencia de personas; macros se activan según tarea autorizada sin pedir códigos innecesarios. El QTE muestra ejecución y consecuencias, no premio por abrir menús. Take no estudió universidad ni ingeniería; sus competencias son moda, casino/crucero, DJ, cocina, barra y aprendizaje jugado. «Papi/brother» con varones; «mami/chola/flaca» solo amigas íntimas; posibles intereses por sus nombres. No revelar Lima/Perú en RP sin autorización. La ficha de origen del autor no se borra. No usar la broma «locura» como lectura mental o atributo femenino. Una relación no formal puede incluir besos y atracción ya jugados: conservarlos.
''')
    chronology='''# Cronología vigente — extensión27–28 LluviaA1

| Fecha / tramo | Hito y consecuencia |
|---|---|
|27 mañana|Rutina, estudio y almacenamiento;28EXP; solicitudE→D pendiente|
|27 mediodía|Mihai/Sour prototiposB→A, almuerzo30C|
|27 tarde|Rada, canal, dos rondas80C y papas10C; afinidad56→58→59|
|27 noche20:47–20:54|Beso correspondidoRada,61; segunda salida abierta|
|27 noche|Meditación,12EXP; diarias3/3; interludioRada privado|
|27 noche–28 madrugada|Casino425C netos; Sabina74→75→77, dos besos; cita29,16:00|
|28 mañana|Descanso jugado recuperaHP;15EXP casino conciliados, desayuno16C,dulces24C|
|28 mediodía|Rada, pastelillos, breve baile;61 sin nuevo aumento|
|28 tarde|E-231/E-232 trabajo y entrega,260C/65EXP;diarias orden/conocimiento28EXP|
|28 19:14|Once tiradas totales, una gratuita y diez pagadas1350C; inventario y pity registrados|
|28 noche|Cena26C, meditación/diaria12EXP; píldoraAGI+1 y puntoINT+1|
|28 22:24–22:35|Semanal150EXP pagada; mensual histórica no duplicada; VOL16 y porcentajes recuperados|

Fuente íntegra: `00_FUENTES/isekai the gamer, 27 de lluvia.md`. Final1331EXP/4454C/INVENTORY II11PI. Lluvia no ha concluido. Continúa la secuencia mensual anterior sin ramas alternativas.
'''
    prepend_history('05_CONTINUIDAD/CRONOLOGIA_MAESTRA_TAKE_AÑO1.md',chronology)
    prepend_history('05_CONTINUIDAD/RAMAS_Y_CONTRADICCIONES_TAKE_AÑO1.md', '''# Conciliación de discrepancias27–28 Lluvia

- Una continuidad por meses; el nombre histórico de este archivo no crea ramasA/B.
- Corte22:35 sustituye22:29 de adendas iniciales y27/06:45 del paquete viejo.
- 5610C al salir del casino menos desayuno16 y dulces24 =5570 antes de contratos; no es contradicción de saldo.
- Mensual4/6 reabrió por error un ciclo ya cobrado: cerrado, cofre abierto. Semanal6/6 y150EXP abonados. Nuevos ciclos sin ficha, no resultados retroactivos.
- MacroF3 yO1/O2/O4/O5 recuperadas; no seguir diciendo indefinidas.
- AGI18 histórica antes de píldora sustituye mínimo17 del arranque; ahora19. VOL16 por decisión autoral; INT24 punto usado.
- Rada y Sabina tienen besos demostrados; «sin romance automático» no los borra. Sin exclusividad pactada. POVRada no es conocimiento de Take.
- Porcentajes recuperados en registro actual; mínimos siguen como mínimos. Cocina tiene práctica real sin delta cuantificado. Dos habilidades históricas fuera de las45 se preservan, sin inflar su taxonomía ni eliminarlas.
- HTML, anuncios, enlaces y afirmaciones del chat de haber guardado no prueban escrituras. Archivos recibidos y hashes son la evidencia local.

Fuente sesión27–28 y cinco adendas preservadas. No ampliar a Max ni avanzar día29.
''')

if __name__=='__main__': main()
