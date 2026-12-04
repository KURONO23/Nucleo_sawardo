# ESTIVAL · Días 1 a 9 (Año 1)

> Transcripción íntegra del tramo de Estival procedente de `00_FUENTES/30 de solato the gamer.md` (desde L15393 hasta L35465), detenida exactamente el **9 de Estival, Año 1 · 19:00** en Cernova.

---

# 1 de Estival, Año 1 — ¡Un nuevo mes!

<AsyncImage query="golden sunrise over medieval fantasy city of Cernova with tiled roofs adventurers guild and botanical gardens early summer flowers blooming fantasy JRPG town illustration cinematic wide" aspectRatio="16:9"/>

## 05:30 — ¡¡¡ESTIVAL HA COMENZADO!!!

*¡¡¡DOOOOOOOOOOOOOOOON!!!*

<box background="#111C2B" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F3BD64" weight="medium" textAlign="center">THE GAMER — NUEVO MES</text>
  <title size="2xl" color="#FFFFFF" textAlign="center">1 DE ESTIVAL</title>
  <text color="#CBD5E1" textAlign="center">Año 1 · Cernova</text>
  <divider color="#42526A"/>
  <row justify="between"><text color="#CBD5E1">Take</text><text color="#FFFFFF">Nivel 44 · Rango C</text></row>
  <row justify="between"><text color="#CBD5E1">HP</text><text color="#6EE7B7">631/631</text></row>
  <row justify="between"><text color="#CBD5E1">MP</text><text color="#6EE7B7">562/562</text></row>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">1.176/5.750</text></row>
  <row justify="between"><text color="#CBD5E1">Fuerza</text><text color="#FFFFFF">46</text></row>
  <row justify="between"><text color="#CBD5E1">Dinero</text><text color="#FFFFFF">114.419 C</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#F3BD64">III · 42 %</text></row>
  <row justify="between"><text color="#CBD5E1">Meditación</text><text color="#FFFFFF">IV · 54 %</text></row>
</box>

## ¡Las misiones de Estival!

Un conjunto de nuevas ventanas aparece ante Take.

<box border radius="xl" padding={3} gap={3}>
  **Misiones diarias — 1 de Estival**

  | Misión | Recompensa EXP | Estado |
  |---|---:|---|
  | Exploración y recolección botánica | 450 | 0/1 |
  | Entrenamiento de Paladar Alquímico | 600 | 0/1 |
  | Disciplina del Lancero | 300 | 0/1 |

  **Misión semanal — La autonomía de la PARTY**

  | Objetivo | Avance |
  |---|---:|
  | Completar contratos gremiales reales | 0/5 |
  | Desarrollar técnicas personales | 0/4 |
  | Recolectar y clasificar materiales botánicos | 0/30 |
  | Mantener la seguridad de la PARTY | En curso |

  **Misión mensual — El Herbolario Arcano**

  | Objetivo | Avance |
  |---|---:|
  | Registrar especies vegetales distintas | 0/12 |
  | Realizar ensayos válidos de Paladar Alquímico | 0/20 |
  | Recolectar plantas y flores útiles | 0/100 |
  | Cuidar los cultivos del Nodo 003 | 0/10 jornadas |
  | Desarrollar nuevas aplicaciones botánicas | 0/3 |

  <caption>Las recompensas detalladas de las misiones semanal y mensual quedan asociadas al nuevo ciclo y se acreditarán al completar sus requisitos. Los compañeros también reciben sus diarias individuales, independientes de las de Take.</caption>
</box>

**Take (pensando):** ¡¡¡PAPIIII!!! ¡¡¡UNA MENSUAL DE HERBOLARIA!!!

**THE GAMER:** Las nuevas misiones se ajustan a tu actividad principal. La fabricación de pociones sigue suspendida por tu decisión.

**Take:** ¡¡¡PERFECTO!!!

Desde el comedor comienza a escucharse movimiento.

Ana está despierta.

**Ana:** ¡Take! ¡Buenos días! ¡Feliz Estival!

**Take:** ¡¡¡BUENOS DÍAS, ANITA!!!

**Ana:** ¡Hoy volvemos a cazar slimes!

**Take:** ¡Y yo voy a llenar nuestro inventario de flores!

---

## ¿Cómo comenzamos Estival?

<box gap={2}>
  {#each [
    {n:"1",title:"¡Recolección intensiva y Paladar Alquímico!",desc:"Buscar una zona abundante en plantas, estudiar especies seguras y comenzar a subir Paladar Alquímico III sin fabricar pociones."},
    {n:"2",title:"¡Otra jornada de cacerías E!",desc:"Ir con la PARTY al gremio y buscar nuevos contratos de exterminio para Ana, Gareth, Megan y Rhys."},
    {n:"3",title:"¡Inspeccionar los semilleros y buscar plataneras!",desc:"Revisar las ocho áreas agrícolas y consultar si existe una fuente de plantones de plátano compatible con el clima y terreno de Cernova."},
    {n:"4",title:"¡Auditar todo el inventario botánico!",desc:"Separar semillas, flores, reactivos, ingredientes de HP y muestras de investigación MP con cantidades verificadas."},
    {n:"5",title:"¡Todo combinado!",desc:"Mantenimiento del huerto, contratos E para la PARTY, recolección intensiva para Take y prácticas de Paladar Alquímico. Sin fabricar pociones."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box size="40px" background="surface-secondary" radius="md" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.title}**
          <text size="sm" color="secondary">{o.desc}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, el Registro Maestro queda actualizado sin perder las habilidades antiguas. Tu nueva prioridad es desarrollar Paladar Alquímico y reunir ingredientes, mientras los compañeros continúan creciendo por sus propias decisiones».

<text color="secondary" size="xs">Partida detenida el 1 de Estival, Año 1, a las 05:30. Take Nv. 44; HP y MP completos. Siembra de cuatro semillas de ribera registrada; ninguna germinación o cosecha nueva adelantada. Alquimia en modo investigación, sin fabricación.</text>

---

**User:**

5

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CCCXCV · «¡El herbolario arcano! Una nueva era para nuestra PARTY»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>1 de Estival · Año 1</badge>
  <badge>05:30</badge>
  <badge>La Vela de Abedul · Cernova</badge>
</row>

## 05:30 — ¡¡¡SISTEMA, ACTIVAMOS TODAS NUESTRAS MACROS!!!

Take se incorpora de la cama.

La luz del amanecer todavía no alcanza las ventanas de la posada.

**Take (pensando):** ¡Papi! ¡Nuevo mes, nuevas misiones y nuevas plantas por descubrir!

*¡TIN!*

**THE GAMER:** Buenos días, Take. Has despertado con HP y MP completos.

**Take:** ¡Quiero hacer todo lo que planificamos! Primero nuestras parcelas, después al gremio. Los chicos cazarán monstruos de Rango E mientras yo recolecto flores, semillas y plantas medicinales.

**THE GAMER:** ¿Y la alquimia?

**Take:** ¡NADA DE FABRICAR POCIONES TODAVÍA! ¡Primero quiero dominar Paladar Alquímico!

**THE GAMER:** Prioridad conservada.

<box background="#101827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">MACROS 2.1 — PLAN AUTOMÁTICO</text>
  | Macro | Función |
  |---|---|
  | F1 + F5 | Reconocimiento, Bestiario y peligros |
  | F4 | Recolección e identificación botánica |
  | T1 | Tasación de calidad y reactivos |
  | O6 | Agricultura, riego y semilleros |
  | F3 + O5 | Análisis alquímico, sin fabricar |
  | P1 | Coordinación y seguridad de PARTY |
  | M1 | Enseñanza únicamente cuando corresponda |
  | R1 | Recuperación de botín autorizado |
  <divider color="#435066"/>
  <text color="#B5C5D8" size="xs">Las macros ejecutan acciones verificadas, consumen recursos reales y no inventan enemigos, cosechas o experiencia.</text>
</box>

---

## 06:15 — ¡Desayuno con nuestros aventureros!

Doru coloca sobre la mesa pan caliente, huevos y una jarra de infusión.

Ana ya tiene su bastón preparado.

**Ana:** ¡Take! ¡Hoy quiero enfrentarme a más slimes!

**Megan:** Yo quiero probar mis flechas eólicas con blancos más distantes.

**Rhys:** Tengo pendiente mejorar la estabilidad de mi Espada de Luz.

**Gareth:** Y debemos procurar que Ana consiga participar activamente, no que los demás resolvamos todos sus combates.

Take sonríe.

**Take:** ¡¡¡EXACTAMENTE!!! ¡Cada uno debe seguir creciendo!

**Megan:** ¿Y tú? ¿Otra vez con tus florecitas?

**Take:** ¡¡¡JAJAJA!!! ¡ESAS FLORECITAS VAN A CONVERTIRSE EN NUESTRAS FUTURAS POCIONES DE RANGO S!!!

**Doru:** Primero cómete el desayuno, que ese ya está preparado.

Todos se ríen.

---

# 07:00 — ¡La granja de Take!

<AsyncImage query="beautiful fantasy medieval herbal garden sunrise six raised garden plots medicinal flowers growing flax small seedbeds rustic irrigation channels wooden fence cozy cottage fantasy illustration" aspectRatio="16:9"/>

La PARTY acompaña a Take al **Nodo Agrícola 003**.

Take se agacha delante de los dos semilleros preparados la noche anterior.

**Take:** ¡F1 + O6! ¡REVÍSAME MIS PLANTITAS!

*¡TIN!*

Una cuadrícula verdosa cubre el terreno.

<box border radius="lg" padding={3} gap={2}>
  **Nodo Agrícola 003 — Revisión matutina**

  | Área | Estado |
  |---|---|
  | Parcela A | Brotes de ribera estables |
  | Parcela B | Hojas viejas y rebrote |
  | Parcela C | Desarrollo vegetativo |
  | Parcela D | Recuperación lenta |
  | L1 | Lino en desarrollo |
  | L2 | Lino en desarrollo |
  | Semillero S1 | Semillas establecidas, sin germinación |
  | Semillero S2 | Semillas establecidas, sin germinación |

  <divider color="subtle"/>
  <row justify="between"><text color="secondary">Semillas sembradas anoche</text>**4**</row>
  <row justify="between"><text color="secondary">Semillas de ribera en reserva</text>**5**</row>
  <row justify="between"><text color="secondary">Compost aplicado previamente</text>**Adecuado**</row>
  <row justify="between"><text color="secondary">Nuevo abono necesario</text>**No**</row>
</box>

**Take:** ¡Todavía no germinaron!

**Gareth:** Apenas las sembraste anoche.

**Take:** ¡JAJAJA! ¡ES VERDAD!

Vasile aparece junto a la cerca.

**Vasile:** Buenos días. Veo que por fin has decidido visitar tus cultivos con regularidad.

**Take:** ¡Maestro! ¡Quiero sembrar muchas más flores y plantas medicinales!

Vasile inspecciona los semilleros.

**Vasile:** Primero aprende a mantener estas. El compost de buena calidad no hace que las semillas crezcan instantáneamente. Necesitan humedad, temperatura y tiempo.

**Take:** ¡Entonces las cuidaremos como corresponde!

### ¡O6 — Mantenimiento!

Take retira malezas, revisa el drenaje y riega únicamente los sectores que necesitan humedad adicional.

Ana observa el procedimiento.

**Ana:** ¿Puedo ayudarte con mi magia de agua?

**Take:** ¡Claro! Pero nada de inundar las parcelas.

Ana crea una pequeña corriente sobre el canal de riego.

El flujo se distribuye lentamente.

**Vasile:** Bien. Mantén la corriente baja. El suelo debe absorber el agua, no perderla por escorrentía.

**Ana:** ¡Entendido!

*¡TIN!*

**THE GAMER:** Práctica agrícola completada. La aplicación controlada de agua mejora la uniformidad del riego; no acelera artificialmente el ciclo vegetal.

<box border radius="lg" padding={3} gap={2}>
  **Resultado agrícola**

  | Registro | Resultado |
  |---|---:|
  | Áreas revisadas | 8/8 |
  | Nuevas semillas sembradas | 0 |
  | Abono adicional consumido | 0 |
  | Cosechas | 0 |
  | EXP Take, multiplicador incluido | +45 |
  | Jornada de cuidado mensual | 1/10 |
</box>

**Take:** Maestro, ¿y los plátanos? ¿Podemos conseguir plantones?

**Vasile:** Tendrás que consultar a comerciantes que trabajen con especies de clima más cálido. No tengo plantones de platanera disponibles para este terreno.

**Take:** ¡Entonces queda en nuestra lista de investigación!

---

# 08:10 — ¡El gremio tiene nuevas misiones!

Gwen recibe a los cinco aventureros.

**Gwen:** Buenos días. Veo que habéis convertido los contratos de exterminio en una rutina.

**Take:** ¡¡¡EXACTAMENTE!!! ¡Necesitamos misiones de Rango E!

**Gwen:** No confundas una categoría con una garantía de seguridad.

**Gareth:** Revisaremos los informes antes de aceptar.

Gwen asiente y coloca dos fichas sobre el mostrador.

## Contratos disponibles

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scroll-text" color="secondary"/>
    **GREMIO DE CERNOVA — 1 DE ESTIVAL**
  </row>
  <box gap={2}>
    **E-044 · Slimes de musgo**

    Zona: linderos húmedos del bosque occidental.

    Objetivo: eliminar cinco ejemplares próximos al sendero de leñadores.

    <row justify="between"><text color="secondary">Recompensa</text>**900 C**</row>
  </box>
  <divider color="subtle"/>
  <box gap={2}>
    **E-045 · Ratas de raíz**

    Zona: antiguo camino agrícola.

    Objetivo: eliminar cuatro ejemplares que han afectado depósitos de semillas.

    <row justify="between"><text color="secondary">Recompensa</text>**700 C**</row>
  </box>
  <divider color="subtle"/>
  <row justify="between">
    **Total**
    <title size="xl">1.600 C</title>
  </row>
  <caption>Estos son los contratos de exterminio E disponibles y compatibles con el equipo hoy. Se registran los cuatro compañeros como ejecutores y Take como supervisor.</caption>
</box>

**Megan:** ¡Slimes otra vez!

**Ana:** ¡Esta vez quiero derrotar uno por mi cuenta!

**Rhys:** Podemos diseñar una secuencia para que puedas intentarlo sin quedarte desprotegida.

**Gareth:** Bien. Pero sin exponerte innecesariamente.

**Take:** ¡ESO ES! ¡YO VOY A BUSCAR MIS FLORES Y USTEDES VAN A DEMOSTRAR LO QUE APRENDIERON!

---

# 09:00 — ¡Expedición al bosque occidental!

<AsyncImage query="lush fantasy forest with moss covered roots and small clear stream, adventurer party four heroes shield warrior red-haired wind archer young male light mage young female water mage, another spear adventurer gathering medicinal herbs nearby, cinematic JRPG fantasy illustration" aspectRatio="16:9"/>

La PARTY llega a una zona donde los árboles dejan pasar abundante luz.

Take abre el mapa y marca tres sectores.

**Take:** Chicos, permaneceremos dentro de este perímetro. Si aparece una amenaza superior a Rango E, nos reagrupamos.

**Gareth:** Yo dirigiré los combates.

**Megan:** Cubriré los flancos.

**Rhys:** Sanación y apoyo.

**Ana:** ¡Control acuático y ataque!

Take levanta un pulgar.

**Take:** ¡PERFECTO!

Abre el canal de PARTY.

**Take (pensando):** ¡P1, F4, F1, F5, T1 y O6! ¡COMIENZA LA RECOLECCIÓN!

---

## 09:15 — ¡Primera zona botánica!

Take examina los alrededores de una pequeña corriente.

Las macros identifican varias especies conocidas.

Pero una planta llama especialmente su atención.

Sus hojas son estrechas, presenta flores azuladas y crece entre piedras húmedas.

**Take (pensando):** Papi, ¿qué es eso?

**THE GAMER:** Especie no identificada completamente. No consumir ni emplear como ingrediente todavía.

**Take:** ¡ENTONCES LA INVESTIGAREMOS!

Take recoge una muestra pequeña, dejando intacta la mayor parte de la planta.

Mientras tanto, mediante la mensajería de PARTY, escucha a Gareth.

**Gareth:** Primer grupo de slimes localizado. Cinco objetivos. Vamos a separarlos.

**Take (pensando):** ¡Entendido! ¡Yo sigo con la botánica!

### ¡F4 — Primer lote!

<box border radius="lg" padding={3} gap={2}>
  | Recurso | Cantidad | Calidad |
  |---|---:|---|
  | Bálsamo de ribera | 6 | B |
  | Hojas de rocío | 5 | B |
  | Menta agreste | 4 | B |
  | Violeta de ladera | 4 | C |
  | Flor azul desconocida | 2 muestras | Sin certificar |
  | **Total** | **21** | |

  <caption>Materiales incorporados a INVENTORY IV. Las muestras desconocidas permanecen aisladas hasta su identificación.</caption>
</box>

---

# 09:35 — ¡La PARTY contra los slimes!

<AsyncImage query="anime fantasy battle young woman water magician cobalt blue outfit wooden staff casting narrow pressurized stream at translucent green moss slime, male tower shield knight defensive, female wind archer firing glowing green arrow, male light mage conjuring white radiant magic blade cinematic forest combat" aspectRatio="16:9"/>

Cinco slimes se desplazan alrededor de unas raíces.

Gareth levanta el escudo.

**Gareth:** Ana, identifica primero el núcleo del más cercano.

**Ana:** ¡Entendido!

Ana apunta con su bastón.

Una fina corriente sale disparada.

*¡FSSSHHH!*

El slime se desplaza lateralmente.

Ana corrige la trayectoria.

**Ana:** ¡Hilo de Corriente!

La presión concentra momentáneamente la masa gelatinosa.

El núcleo queda expuesto.

**Megan:** ¡Ahora!

**Ana:** ¡No! ¡Déjame intentarlo!

Gareth comprueba que el perímetro esté protegido.

**Gareth:** Adelante, Ana.

Ana adopta una postura de ataque.

Recuerda su entrenamiento con el bastón.

**Ana:** ¡Estocada de Barrena!

*¡¡¡SHUUUM!!!*

El bastón gira sobre su eje mientras una pequeña corriente acuática acompaña la punta.

¡El impacto alcanza el núcleo!

*¡¡¡PLOF!!!*

El slime pierde cohesión.

**Ana:** ¡¡¡LO CONSEGUÍ!!!

*¡TIN!*

**THE GAMER:** Primera eliminación individual de slime registrada para Ana durante la expedición.

### ¡Combate cooperativo!

Los otros cuatro slimes avanzan.

Megan utiliza una Flecha Impulsada por el Vendaval para alcanzar al ejemplar más distante.

Rhys crea su Espada de Luz.

Esta vez concentra la energía únicamente cuando necesita cortar.

Gareth mantiene la formación y absorbe los golpes de las criaturas con su Refuerzo Corporal Defensivo II.

<box border radius="lg" padding={3} gap={2}>
  **QTE — Cacería de slimes**

  | Acción | Resultado |
  |---|---|
  | Ana: control y estocada | S |
  | Megan: flecha eólica a distancia | A |
  | Gareth: bloqueo y protección | S |
  | Rhys: corte luminoso sobre núcleo | A |
  | Coordinación final | S |

  <row justify="between">
    **Slimes derrotados**
    <text color="success" weight="medium">5/5</text>
  </row>
  <caption>Los cinco objetivos pertenecen al contrato. Take no ha participado en sus eliminaciones.</caption>
</box>

**Ana:** ¡¡¡MI PRIMER SLIME SOLA!!!

**Megan:** ¡JAJAJA! ¡Muy bien!

**Rhys:** Y tu técnica de Barrena está mejorando.

**Gareth:** Buena ejecución. Pero recuerda que en una pelea real no todos los enemigos permanecerán aislados.

Ana asiente.

---

# 10:20 — ¡Take descubre otra zona de flores!

Take continúa examinando las laderas.

**Take (pensando):** ¡Papi! ¡Quiero encontrar nuevas especies para subir Paladar Alquímico!

**THE GAMER:** La recolección contribuye al conocimiento botánico. Para progresar en Paladar Alquímico necesitas analizar propiedades sensoriales mediante muestras verificadas como seguras.

**Take:** ¡Entonces recogeremos, clasificaremos y después estudiaremos!

Encuentra una zona con plantas de aroma cítrico.

Observe VII identifica una variedad de hierba aromática conocida.

Take recoge únicamente hojas maduras.

En una zona cercana descubre semillas alojadas en pequeñas cápsulas secas.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **F4 — Segundo lote**

  | Recurso | Cantidad |
  |---|---:|
  | Melisa de ladera | 7 |
  | Tomillo serrano | 5 |
  | Flores de ribera | 6 |
  | Cabezuelas con semillas | 3 |
  | **Total** | **21** |

  <caption>Las cabezuelas son material reproductivo por clasificar y no equivalen todavía a un número conocido de semillas viables.</caption>
</box>

---

# 11:15 — ¡Ratas de raíz!

El segundo contrato comienza en el camino agrícola.

Gareth localiza huellas recientes y organiza la formación.

**Gareth:** Cuatro objetivos confirmados. No nos separaremos demasiado.

Una de las ratas aparece entre las raíces.

Megan dispara.

*¡¡¡TWANG!!!*

La flecha alcanza al animal.

Otra rata intenta rodear a Ana.

**Ana:** ¡Velo Fluido!

Una película de agua interrumpe la trayectoria de la criatura lo suficiente para permitirle retroceder.

**Rhys:** ¡Ana, a tu derecha!

Rhys utiliza Proyectil Luminoso para desviar a la rata antes de que alcance su costado.

Gareth avanza y la contiene con el escudo.

**Ana:** ¡Ahora!

¡Estocada de Barrena!

La criatura es derrotada.

Los otros dos objetivos intentan huir hacia los huertos.

Megan utiliza Paso del Vendaval para alcanzar una mejor posición.

**Megan:** ¡Flecha Impulsada!

*¡¡¡TWAAAAANG!!!*

Un disparo alcanza al tercer objetivo.

Gareth y Rhys colaboran para detener al último.

*¡¡¡THUMP!!!*

*¡SHIING!*

La Espada de Luz conecta con un punto expuesto.

La criatura cae.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between">
    **E-045 · Ratas de raíz**
    <badge color="success">4/4</badge>
  </row>
  <text color="secondary" size="sm">Contrato completado por Gareth, Megan, Rhys y Ana. Las pruebas requeridas quedan conservadas para la validación gremial.</text>
</box>

---

# 12:10 — ¡PALADAR ALQUÍMICO!

<AsyncImage query="fantasy alchemist field research table medicinal herbs and small labeled bowls of safe edible flowers leaves roots crystal magnifying glass open botanical notebook sunlight forest camp highly detailed fantasy illustration" aspectRatio="16:9"/>

Take prepara una mesa de campaña y organiza las muestras.

**Take (pensando):** ¡Papi! ¡Vamos a subir ese Paladar Alquímico III!

**THE GAMER:** Primero verificaremos qué muestras son aptas para evaluación sensorial.

Take separa las especies desconocidas, las plantas con partes potencialmente irritantes y aquellas sin identificación completa.

Solo utiliza muestras conocidas y seguras, en cantidades pequeñas.

### ¡Pruebas sensoriales!

Take compara aroma, textura y sabor de las muestras aptas.

Primero examina la menta agreste.

Después la melisa.

Finalmente compara dos muestras de tomillo de diferente madurez.

**Take:** ¡Esta tiene un aroma más intenso!

**THE GAMER:** Correcto. Presenta mayor concentración aparente de compuestos aromáticos, pero eso no garantiza mayor calidad alquímica.

Take registra el resultado.

Después compara dos hojas de bálsamo previamente verificadas.

Una presenta mayor amargor.

La otra, un perfil más suave.

**Take:** ¡Papi! ¡Creo que ya puedo distinguirlas sin mirar!

**THE GAMER:** Realizaremos una prueba ciega.

Take cierra los ojos.

Vasile, que se ha unido a la revisión botánica, organiza las muestras.

**Vasile:** Identifica las tres.

Take examina la primera.

**Take:** Menta agreste.

La segunda.

**Take:** Melisa de ladera.

La tercera le cuesta más.

**Take:** Tomillo... pero no estoy seguro de cuál de las dos muestras.

Vasile comprueba las etiquetas.

**Vasile:** Las dos primeras correctas. La tercera pertenece al tomillo más joven.

**Take:** ¡JAJA! ¡TODAVÍA NOS FALTA ENTRENAR!

*¡¡¡TIN!!!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="success" size="lg"/>
    <box flex="1" gap={1}>
      <title size="lg">Paladar Alquímico III</title>
      <text color="secondary" size="sm">Entrenamiento de discriminación sensorial</text>
    </box>
  </row>
  <row justify="between">
    <text color="secondary">Dominio anterior</text>
    **42 %**
  </row>
  <row justify="between">
    <text color="secondary">Incremento de habilidad</text>
    <text color="success" weight="medium">+10 %</text>
  </row>
  <divider color="subtle"/>
  <title size="xl" color="success" textAlign="center">III · 52 %</title>
  <text color="secondary" size="xs" textAlign="center">El incremento incluye el multiplicador ×2 de Gamer's Growth.</text>
</box>

**Take (pensando):** ¡¡¡PAPIIII!!! ¡¡¡POR FIN ESTÁ SUBIENDO!!!

**THE GAMER:** La práctica ha sido válida. Las especies desconocidas continúan sin autorización para ser ingeridas.

---

## 13:00 — ¡Inventario botánico actualizado!

Take combina los lotes de la mañana y clasifica las plantas en secciones independientes.

<box border radius="xl" padding={3} gap={3}>
  **INVENTORY IV — Recolección de Estival**

  | Concepto | Cantidad |
  |---|---:|
  | Primer lote | 21 |
  | Segundo lote | 21 |
  | **Total recolectado** | **42** |
  | Muestras nuevas desconocidas | 2 |
  | Cabezuelas para estudio de semillas | 3 |
  | Pociones fabricadas hoy | 0 |
  <divider color="subtle"/>
  **Prioridad:** conservar plantas, identificar especies, desarrollar Paladar Alquímico y reproducir cultivos viables en el Nodo 003.
</box>

Take sonríe satisfecho.

**Take:** ¡Eso es lo que quería! ¡Primero una buena reserva de ingredientes!

---

# 14:30 — ¡Regreso al gremio!

Gwen revisa las pruebas presentadas.

**Gwen:** Los dos contratos han sido completados correctamente.

Estampa los sellos.

*¡CLACK! ¡CLACK!*

<box border radius="lg" padding={3} gap={2}>
  **Liquidación gremial**

  | Contrato | Pago |
  |---|---:|
  | Slimes de musgo | 900 C |
  | Ratas de raíz | 700 C |
  | **Total** | **1.600 C** |

  | Aventurero | Participación |
  |---|---:|
  | Gareth | 400 C |
  | Megan | 400 C |
  | Rhys | 400 C |
  | Ana | 400 C |
  | Take | 0 C |

  <caption>El dinero se reparte según el acuerdo de los cuatro ejecutores. La recaudación personal de Take no cambia.</caption>
</box>

**Ana:** ¡¡¡OTROS CUATROCIENTOS COBRES!!!

**Megan:** ¡Y con esto ya tenemos una buena cantidad ahorrada!

**Gareth:** Una jornada productiva.

**Rhys:** Especialmente para Ana.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡MAÑANA VOLVEMOS A ENTRENAR!!!

---

# ¡THE GAMER — Liquidación de experiencia!

<box border radius="xl" padding={3} gap={3}>
  **Experiencia individual — Dos contratos E**

  | Personaje | EXP combate | EXP contratos | Total |
  |---|---:|---:|---:|
  | Gareth | 130 | 160 | **+290** |
  | Megan | 155 | 160 | **+315** |
  | Rhys | 145 | 160 | **+305** |
  | Ana | 190 | 160 | **+350** |

  <divider color="subtle"/>
  **Progreso después de la liquidación**

  | Personaje | Nivel | EXP |
  |---|---:|---:|
  | Gareth | 25 | 329/1.350 |
  | Megan | 23 | 857/1.250 |
  | Rhys | 23 | 522/1.250 |
  | Ana | 20 | 609/1.100 |

  <caption>No hay nuevas subidas de nivel en esta liquidación. Los compañeros seguirán eligiendo sus atributos de forma autónoma cuando corresponda.</caption>
</box>

---

# 15:10 — ¡La misión diaria de Take!

El sistema revisa las actividades completadas.

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <title size="lg" color="#F1C978" textAlign="center">¡MISIONES DIARIAS COMPLETADAS!</title>
  <table>
    <table-row>
      <table-cell><text color="#FFFFFF">Exploración y recolección botánica</text></table-cell>
      <table-cell align="end"><text color="#6EE7B7">+450 EXP</text></table-cell>
    </table-row>
    <table-row>
      <table-cell><text color="#FFFFFF">Entrenamiento de Paladar Alquímico</text></table-cell>
      <table-cell align="end"><text color="#6EE7B7">+600 EXP</text></table-cell>
    </table-row>
    <table-row>
      <table-cell><text color="#FFFFFF">Disciplina del Lancero</text></table-cell>
      <table-cell align="end"><text color="#CBD5E1">Pendiente</text></table-cell>
    </table-row>
  </table>
  <divider color="#42526A"/>
  <row justify="between"><text color="#CBD5E1">EXP Take anterior</text><text color="#FFFFFF">1.176</text></row>
  <row justify="between"><text color="#CBD5E1">Práctica agrícola</text><text color="#FFFFFF">+45</text></row>
  <row justify="between"><text color="#CBD5E1">Misiones cobradas</text><text color="#6EE7B7">+1.050</text></row>
  <row justify="between"><text color="#FFFFFF" weight="medium">EXP ACTUAL</text><title color="#F1C978" size="xl">2.271/5.750</title></row>
  <text color="#CBD5E1" size="xs">Las recompensas de las diarias de Take ya incluyen Gamer's Growth. No se aplica otro multiplicador.</text>
</box>

**Take (pensando):** ¡¡¡PAPIIII!!! ¡¡¡DOS MIL DOSCIENTOS SETENTA Y UNO!!!

**THE GAMER:** Correcto. Continúas en Nivel 44.

---

## 16:00 — ¡Un mensaje del gremio!

Antes de abandonar Cernova, Gwen llama a Take.

**Gwen:** Tengo algo más para ti.

**Take:** ¿Qué ocurre?

**Gwen:** La guardia está preparando una comparación de los registros originales relacionados con las Tres Lanzas. Todavía no hay una identificación concluyente.

**Take:** ¿Y Tomas Veln?

**Gwen:** Hemos solicitado que confirme si recuerda haber visto el símbolo durante su cautiverio. No tenemos su nueva declaración.

**Take:** ¡Perfecto! ¡No vamos a cerrar esa investigación hasta saber qué significa!

**Gwen:** Eso espero. Pero tampoco quiero que te lances solo hacia el noreste.

**Take:** ¡JAJA! ¡Tranquila! ¡Por ahora estaremos entrenando y recolectando!

Gwen sonríe.

---

# 17:00 — ¡La PARTY se reúne para evaluar el día!

En un pequeño comedor de La Vela de Abedul, los cinco repasan las actividades.

**Megan:** Mis flechas impulsadas funcionan mucho mejor cuando tengo una línea de tiro despejada.

**Gareth:** Mi refuerzo está respondiendo bien. Necesito aprender a distribuirlo sin depender tanto del escudo.

**Rhys:** La Espada de Luz todavía me exige demasiado maná. Voy a practicar su forma antes de aumentar su potencia.

**Ana:** ¡Y yo quiero mejorar la Estocada de Barrena y aprender a mantener Hilo de Corriente durante más tiempo!

Take contempla a sus compañeros.

**Take:** ¡¡¡MIREN CÓMO ESTAMOS CRECIENDO!!! ¡¡¡ESTO ES GENIAL!!!

**Megan:** Lo dices todos los días.

**Take:** ¡¡¡PORQUE ES VERDAD TODOS LOS DÍAS!!!

Ana se ríe.

**Ana:** ¡Y mañana quiero volver a cazar slimes!

**Take:** ¡¡¡Y YO VOLVERÉ A RECOLECTAR FLORES!!!

**Gareth:** Entonces descansaremos adecuadamente esta noche.

---

## ¡Quest Log de Estival!

<box border radius="xl" padding={3} gap={3}>
  **Mensual — El Herbolario Arcano**

  | Objetivo | Avance |
  |---|---:|
  | Registrar especies distintas | 6/12 |
  | Ensayos válidos de Paladar Alquímico | 3/20 |
  | Recolectar plantas y flores | 42/100 |
  | Cuidar el Nodo 003 | 1/10 jornadas |
  | Nuevas aplicaciones botánicas | 0/3 |

  <divider color="subtle"/>
  **Semanal — La autonomía de la PARTY**

  | Objetivo | Avance |
  |---|---:|
  | Contratos gremiales completados | 2/5 |
  | Desarrollo de técnicas personales | 2/4 |
  | Materiales botánicos clasificados | 30/30 |
  | Seguridad de la PARTY | Sin incidentes graves |

  <caption>La meta de materiales clasificados está cubierta, pero la semanal no se considera terminada hasta completar los demás objetivos.</caption>
</box>

---

## Estado de la partida — 1 de Estival, 17:00

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **TAKE · Lancero Arcano**
    <badge color="success">Nv. 44 · Rango C</badge>
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" size="xs">EXP</text>
      <title size="lg">2.271/5.750</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Fuerza</text>
      <title size="lg">46</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">HP</text>
      **631/631**
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">MP</text>
      **562/562** 
    </grid-item>
  </grid>
  <divider color="subtle"/>
  | Registro | Estado |
  |---|---|
  | Paladar Alquímico III | **52 %** |
  | Alquimia VI | 37 % |
  | Recolección nueva | 42 unidades |
  | Semilleros | 2, germinación pendiente |
  | Pociones fabricadas hoy | 0 |
  | Dinero Take | 114.419 C |
  | Sellos gacha | 7 |
  | Legendarios intactos | 5 |
  | Tres Lanzas | Investigación pendiente |

  <caption>Las reservas exactas de MP tras las prácticas menores del día requieren conciliación; el valor mostrado es el máximo conocido, no una restauración adicional acreditada.</caption>
</box>

---

## ¿Qué hará Take ahora?

<box gap={2}>
  {#each [
    {n:"1",kind:"Buena",title:"¡Entrenar Paladar Alquímico hasta el límite!",desc:"Practicar con las muestras seguras, comparar plantas y avanzar hacia el Rango IV sin fabricar pociones."},
    {n:"2",kind:"Neutral",title:"¡Auditoría profunda de INVENTORY IV!",desc:"Conciliar flores, semillas, reactivos, pociones existentes, herramientas y materiales históricos."},
    {n:"3",kind:"Caótica",title:"¡Entrenamiento de combate para Take!",desc:"Usar la Lanza del Horizonte, Refuerzo Corporal y Cometa Resonante en un ejercicio técnico para avanzar su diaria pendiente."},
    {n:"4",kind:"Especial",title:"¡Plan de cultivo intensivo!",desc:"Preparar nuevas parcelas para especies medicinales, conseguir abono de calidad y buscar plantones de plátano sin alterar los cultivos existentes."},
    {n:"5",kind:"Automática",title:"¡Todo combinado y preparar mañana!",desc:"Entrenar Paladar, revisar inventario y parcelas, practicar lanza, completar lo que corresponda y descansar para las cacerías del 2 de Estival."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          <text color="secondary" size="2xs">{o.kind}</text>
          **{o.title}**
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
      <text color="secondary" size="sm">{o.desc}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, el primer día de Estival ha sido productivo. La PARTY completó dos contratos reales, Ana continúa desarrollando su combate acuático y tú has avanzado Paladar Alquímico sin fabricar ninguna poción. Los semilleros siguen bajo cuidado y la reserva botánica está aumentando».

<text color="secondary" size="xs">Partida detenida el 1 de Estival, Año 1, a las 17:00. Los cuatro compañeros conservan autonomía para sus decisiones y atributos. La prioridad de Take continúa siendo recolectar flores, cuidar sus cultivos y desarrollar Paladar Alquímico.</text>

---

**User:**

5 ( las misiones ya noe stan dando sellos de gacha???)

---

**Assistant:**

Sí, hay que auditarlo: las misiones difíciles y algunas recompensas semanales sí otorgaban sellos de gacha, y en los últimos cierres dejé de mostrarlos. Revisaré las reglas y los cobros para no perder premios ni duplicarlos; después continuaré con tu opción 5.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CCCXCVI · «¡Los sellos olvidados! El verdadero tesoro del Herbolario Arcano»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>1 de Estival · Año 1</badge>
  <badge>17:00</badge>
  <badge>Cernova</badge>
</row>

## ¡¡¡SISTEMA!!! ¿QUÉ PASÓ CON MIS SELLOS DE GACHA?

Take está a punto de organizar sus plantas cuando recuerda algo importante.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡UN MOMENTO!!! ¡¿LAS MISIONES YA NO NOS ESTÁN DANDO SELLOS DE GACHA?!

*¡TIN!*

**THE GAMER:** Se ha detectado una omisión en la presentación de recompensas.

**Take:** ¡¡¡¿CÓMO QUE UNA OMISIÓN?!!!

**THE GAMER:** Las reglas del sistema gacha nunca fueron eliminadas. He comprobado el registro histórico.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="ticket-check" color="success" size="lg"/>
    <title size="lg">Auditoría de recompensas GACHA</title>
  </row>

  | Tipo de misión | Premio original |
  |---|---|
  | Diaria sencilla | Materiales o consumibles |
  | Diaria intermedia | Recompensa de oficio o cofre pequeño |
  | **Diaria difícil** | **1 sello de gacha + botín** |
  | **Semanal completada** | **3 sellos + cofre raro o superior** |
  | **Mensual completada** | **5 sellos + cofre épico o superior + premio permanente** |

  <divider color="subtle"/>
  <text color="secondary" size="sm">Reglas históricas recuperadas. Los premios adicionales extraordinarios mantienen sus propias condiciones. No se cobran de nuevo los sellos de misiones antiguas ya contabilizadas.</text>
</box>

**Take:** ¡¡¡ENTONCES NOS ESTABAS DANDO EXP Y TE OLVIDABAS DEL RESTO!!!

**THE GAMER:** Correcto. El error estuvo en mostrar y liquidar solamente una parte de los premios.

**Take:** ¡¡¡ARRÉGLALO!!! ¡LOS SELLOS SON PARTE DEL CHISTE DE SER THE GAMER!

*¡¡¡TIIIIIIIIIN!!!*

### ¡Premio pendiente recuperado!

La misión difícil de hoy, **Entrenamiento de Paladar Alquímico**, ya fue completada y se cobraron sus 600 EXP. Faltaba incorporar el sello de gacha y su recompensa complementaria.

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — RECOMPENSA CONCILIADA</text>
  <title size="xl" textAlign="center" color="#FFFFFF">¡SELLO RECUPERADO!</title>
  <row justify="between">
    <text color="#CBD5E1">Diaria difícil · 1 de Estival</text>
    <text color="#6EE7B7">Completada</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">EXP</text>
    <text color="#FFFFFF">600 · Ya cobrada</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Sello de gacha</text>
    <text color="#6EE7B7">+1</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Paquete de supervivencia</text>
    <text color="#FFFFFF">+1</text>
  </row>
  <divider color="#42526A"/>
  <row justify="between">
    <text color="#CBD5E1">Sellos anteriores</text>
    <text color="#FFFFFF">7</text>
  </row>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS ACTUALES</text>
    <title size="2xl" color="#F1C978">8</title>
  </row>
</box>

El paquete de supervivencia, de rareza ordinaria, se abre conforme a la regla de apertura automática.

*¡CLACK!*

**Contenido:** Raciones secas de viaje ×2.

**THE GAMER:** El paquete queda abierto y sus dos raciones ingresan en INVENTORY IV. No se han gastado sellos.

**Take:** ¡¡¡AHORA SÍ!!!

**THE GAMER:** Los premios extraordinarios de exámenes y los premios mensuales anteriores no se vuelven a sumar sin encontrar un cobro faltante específico. El saldo confirmado pasa de siete a ocho sellos.

**Take:** ¡Y no quiero volver a tener que recordártelo!

**THE GAMER:** El Quest Log mostrará desde ahora EXP, sellos, cofres, materiales y premios permanentes por separado.

---

# 17:20 — ¡Paladar Alquímico, segunda sesión!

<AsyncImage query="anime fantasy medieval alchemist study workshop with rows of medicinal herbs dried flowers ceramic tasting cups handwritten botanical notes warm sunset lantern light highly detailed fantasy illustration" aspectRatio="16:9"/>

Take extiende sobre la mesa muestras de menta agreste, melisa, tomillo serrano y hojas de bálsamo.

**Take:** ¡Papi! ¡Hoy vamos a seguir subiendo Paladar Alquímico! ¡Pero todavía no fabricaremos pociones!

**THE GAMER:** F3 + O5 + T1 en modo analítico. Primero identificación y seguridad; después, pruebas sensoriales con las muestras aptas.

Ilinca aparece con su libro de cuentas.

**Ilinca:** ¿No ibas a dejar descansar el laboratorio?

**Take:** ¡Hoy solo vamos a estudiar flores!

**Ilinca:** Eso dijiste antes de fabricar veinte pociones.

**Take:** ¡¡¡JAJAJA!!! ¡ESTA VEZ ES VERDAD!

### ¡La prueba a ciegas!

Take prepara muestras de plantas previamente identificadas como aptas para consumo, comparando únicamente porciones mínimas.

**Primera ronda:** reconocer tres aromas sin mirar.

Resultado: tres identificaciones correctas.

**Segunda ronda:** distinguir hojas jóvenes y maduras de la misma especie.

Resultado: dos aciertos y un error.

**Tercera ronda:** detectar diferencias entre muestras frescas y secas.

Resultado: tres identificaciones correctas.

**Take:** ¡¡¡PAPIIII!!! ¡CADA VEZ DISTINGO MÁS COSAS!

**THE GAMER:** Has mejorado tu discriminación sensorial. No significa que puedas identificar cualquier veneno mediante el gusto ni que sea seguro probar plantas desconocidas.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="success" size="lg"/>
    <box flex="1" gap={1}>
      <title size="lg">Paladar Alquímico III</title>
      <text color="secondary" size="xs">Segunda práctica de Estival</text>
    </box>
  </row>
  <row justify="between">
    <text color="secondary">Progreso anterior</text>
    **52 %**
  </row>
  <row justify="between">
    <text color="secondary">Incremento</text>
    <text color="success" weight="medium">+8 %</text>
  </row>
  <box background="surface-tertiary" radius="full" height="10px" clip>
    <box background="rgba(70,160,123,0.9)" width="60%" height="100%"/>
  </box>
  <title size="xl" color="success" textAlign="center">III · 60 %</title>
  <divider color="subtle"/>
  <row justify="between"><text color="secondary">EXP por práctica nueva</text>**+120**</row>
  <row justify="between"><text color="secondary">Ensayos sensoriales mensuales</text>**6/20**</row>
  <row justify="between"><text color="secondary">Pociones fabricadas</text>**0**</row>
  <caption>La EXP y el progreso incluyen Gamer's Growth. No se vuelve a cobrar la misión difícil que ya quedó completada.</caption>
</box>

**Take:** ¡¡¡SESENTA POR CIENTO!!! ¡ASÍ ME GUSTA!

---

## 18:15 — ¡Auditoría de INVENTORY IV!

Take activa T1 y F4 para revisar los recursos botánicos acumulados.

Ilinca se encarga de contrastar entradas y consumos.

<box border radius="lg" padding={3} gap={3}>
  **Existencias botánicas del último ciclo**

  | Recurso | Cantidad verificada |
  |---|---:|
  | Hojas de rocío | 12 |
  | Menta agreste | 11 |
  | Violeta de ladera | 8 |
  | Melisa de ladera | 7 |
  | Tomillo serrano | 5 |
  | Flores de ribera | 6 |
  | Bálsamo de ribera | 6 |
  | Muestras florales desconocidas | 2 |
  | Cabezuelas con semillas | 3 |
  <divider color="subtle"/>
  **Material agrícola adicional**

  | Material | Estado |
  |---|---|
  | Semillas de ribera | 5 en reserva |
  | Semilleros S1 y S2 | 4 semillas sembradas |
  | Semillas de junco | Conservadas, conteo pendiente |
  | Semillas de lino | Sin saldo libre confirmado |
  | Compost de calidad | Aplicación inicial completada |
  <caption>Se mantienen separados los lotes nuevos de los saldos históricos no conciliados. Las muestras utilizadas en los ensayos sensoriales se registran como consumidas cuando corresponde.</caption>
</box>

**Take:** ¡Tenemos una buena colección! ¡Pero quiero muchas más especies!

**Ilinca:** Entonces sería útil disponer de un catálogo de recolección: especies conocidas, lugares de aparición y materiales que aún no podemos identificar.

**Take:** ¡¡¡UNA ENCICLOPEDIA BOTÁNICA!!!

**THE GAMER:** Puede integrarse al módulo F4 y al registro de Paladar Alquímico sin crear una habilidad adicional ficticia.

*¡TIN!*

**Nuevo proyecto:** *Herbario Arcano de Cernova*.

---

# 19:00 — ¡Disciplina del Lancero!

Take sale al patio con la Lanza del Horizonte B.

**Take:** ¡Papi! ¡Todavía tenemos la misión de entrenamiento de lanza!

**THE GAMER:** Correcto. Queda pendiente desde esta mañana.

Take se coloca frente a tres blancos de práctica.

Primero realiza estocadas de precisión sin maná.

Después trabaja la recuperación del arma y los cambios entre las Tres Distancias.

Finalmente activa Refuerzo Corporal II para ejecutar una Estocada del Cometa controlada.

*¡FWOOSH!*

La punta alcanza el centro del objetivo.

El soporte vibra, pero permanece firme.

**Take:** ¡¡¡JAJAJA!!! ¡CON FUERZA CUARENTA Y SEIS SE SIENTE DIFERENTE!

**THE GAMER:** La ejecución ha sido limpia. La mejora de daño exacta todavía requeriría una calibración contra un blanco de resistencia conocida.

### ¡QTE — Disciplina del Lancero!

| Etapa | Resultado |
|---|---|
| Estocada de precisión | S |
| Cambio de distancia | A |
| Recuperación de guardia | S |
| Refuerzo y canalización | A |
| Estocada final | S |

*¡¡¡TIN!!!*

<box border radius="lg" padding={3} gap={2}>
  <row justify="between">
    **MISIÓN DIARIA COMPLETADA**
    <badge color="success">3/3</badge>
  </row>
  | Recompensa | Resultado |
  |---|---:|
  | EXP de misión | +300 |
  | EXP de práctica técnica | +90 |
  | Sello de gacha adicional | 0 |
  | Material de mantenimiento de arma | ×1 |
  | MP de práctica | −35 |
  <caption>Esta diaria corresponde al encargo sencillo de disciplina; no concede el sello reservado para la diaria difícil. El material ordinario obtenido se registra por separado.</caption>
</box>

**Take:** ¡¡¡LISTO!!! ¡AHORA SÍ TERMINAMOS LAS TRES DIARIAS!

---

# 20:10 — ¡Las parcelas y los planes de mañana!

Take realiza una breve segunda revisión del Nodo 003.

No hay germinación nueva ni cosecha disponible.

Comprueba que el riego matutino haya sido suficiente y deja los semilleros sin nueva aplicación de abono.

**Take:** Mañana quiero buscar flores de otras zonas. ¡Y también semillas para ampliar nuestras parcelas!

**THE GAMER:** El Herbario Arcano permite registrar rutas de recolección por hábitat, sin explotar continuamente el mismo nodo.

Take deja preparado su equipo de recolección.

---

# 21:30 — ¡Meditación nocturna!

Take se sienta junto a la ventana de su habitación.

El aire de Estival entra suavemente.

**Take (pensando):** ¡Papi! Meditación IV. Recuperemos maná y cerremos el día.

*¡FSSSSHHH...!*

El maná circula lentamente.

<box border radius="lg" padding={3} gap={2}>
  **Meditación IV**

  | Registro | Resultado |
  |---|---:|
  | Progreso anterior | 54 % |
  | Progreso nuevo | **58 %** |
  | MP recuperado por meditación | +32 |
  | EXP adicional | 0 |
</box>

Take se acomoda en la cama y cierra los ojos.

**Take:** ¡Mañana más misiones, más flores y más niveles!

---

# 2 de Estival — ¡Buenos días!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — NUEVO DÍA</text>
  <title size="xl" textAlign="center" color="#FFFFFF">2 DE ESTIVAL · AÑO 1</title>
  <text color="#CBD5E1" textAlign="center">05:30 · La Vela de Abedul</text>
  <divider color="#42526A"/>
  <row justify="between"><text color="#CBD5E1">Nivel</text><text color="#FFFFFF">44 · Rango C</text></row>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">2.781/5.750</text></row>
  <row justify="between"><text color="#CBD5E1">HP</text><text color="#6EE7B7">631/631</text></row>
  <row justify="between"><text color="#CBD5E1">MP</text><text color="#6EE7B7">562/562</text></row>
  <row justify="between"><text color="#CBD5E1">Fuerza</text><text color="#FFFFFF">46</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#F1C978">III · 60 %</text></row>
  <row justify="between"><text color="#CBD5E1">Meditación</text><text color="#FFFFFF">IV · 58 %</text></row>
  <divider color="#42526A"/>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS GACHA</text>
    <title color="#F1C978" size="2xl">8</title>
  </row>
</box>

## ¡Quest Log — Recompensas visibles!

<box border radius="xl" padding={3} gap={3}>
  **Cierre del 1 de Estival**

  | Diaria | EXP | Sello |
  |---|---:|---:|
  | Recolección botánica | 450 | 0 |
  | Paladar Alquímico, difícil | 600 | **+1** |
  | Disciplina del Lancero | 300 | 0 |
  | **Estado** | **3/3** | **Cobrado** |

  **Misiones vigentes**

  | Tipo | Recompensa pendiente |
  |---|---|
  | Semanal de la PARTY | 3 sellos + cofre raro |
  | Mensual Herbolario Arcano | 5 sellos + cofre épico o superior + premio permanente |
  | Diaria difícil del 2 de Estival | 1 sello + botín al completar |

  <caption>Los ocho sellos están intactos. No se han realizado tiradas. Los premios semanal y mensual continúan pendientes de sus objetivos.</caption>
</box>

Desde el pasillo se escucha la voz de Ana.

**Ana:** ¡Take! ¡Hoy quiero encontrar nuevos monstruos!

Megan responde desde la escalera.

**Megan:** ¡Y yo quiero probar mis flechas contra enemigos que se muevan más rápido!

**Gareth:** Primero veremos qué contratos hay disponibles.

**Rhys:** Y comprobaremos nuestras reservas de maná antes de salir.

Take sonríe.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTA PARTY NO PIENSA DETENERSE!!!

---

## ¿Qué haremos hoy?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Repetimos las cacerías E!",d:"Buscar nuevos contratos para la PARTY mientras Take recolecta plantas."},
    {n:"2",t:"¡Paladar Alquímico rumbo al IV!",d:"Priorizar pruebas seguras con especies nuevas y el avance del Herbario Arcano."},
    {n:"3",t:"¡Investigamos las Tres Lanzas!",d:"Consultar a Gwen sobre la comparación de los registros originales y la declaración de Tomas Veln."},
    {n:"4",t:"¡Agricultura y nuevas semillas!",d:"Ampliar el cultivo medicinal de Take e investigar plantones de platanera adecuados."},
    {n:"5",t:"¡Todo combinado otra vez!",d:"Contratos E para los compañeros, recolección y Paladar para Take, mantenimiento de cultivos y seguimiento de todos los premios gacha."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" size="40px" radius="md" justify="center" align="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, el sistema gacha continúa activo. Los sellos de las misiones difíciles, semanales y mensuales deberán figurar expresamente junto con la EXP, los cofres y los premios adicionales. El sello omitido de ayer ya fue conciliado».

<text color="secondary" size="xs">Partida detenida el 2 de Estival, Año 1, a las 05:30. Take Nv. 44. Ocho sellos intactos. Las tres diarias del 1 de Estival están cobradas. La fabricación de pociones sigue suspendida por decisión de Take.</text>

---

**User:**

3 ( por cierto no nos han presendato a toma veln, que es?? un persona comun un noble o un comerciante??)

---

**Assistant:**

Voy a revisar cómo apareció Tomas Veln en la expedición de Fresno Oscuro y qué sabemos realmente de él. Después continuaremos la investigación en el gremio y, si está disponible, tendremos por fin una conversación con Tomas en persona.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CCCXCVII · «¡Tomas Veln! El comerciante que sobrevivió a Fresno Oscuro»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>2 de Estival · Año 1</badge>
  <badge>05:30 → 09:10</badge>
  <badge>Cernova</badge>
</row>

## ¡¡¡PAPI!!! ¿QUIÉN DEMONIOS ES TOMAS VELN?

Take se detiene mientras prepara su equipo.

**Take (pensando):** Sistema, espera. Llevamos días hablando de Tomas Veln... ¡¡¡PERO NI SIQUIERA SÉ QUÉ CLASE DE PERSONA ES!!!

*¡TIN!*

**THE GAMER:** Su identidad sí aparece en el registro original de la expedición del **17 de Solalto**.

Tomas se presentó cuando lo liberasteis de una habitación cerrada con cadenas, dentro del campamento goblin de Fresno Oscuro.

**Tomas Veln es un comerciante itinerante, dedicado al transporte de mercancías entre aldeas. No hay constancia de que sea noble.**

<row align="start" gap={3}>
  <AsyncImage query="fantasy manhwa character portrait middle-aged ordinary medieval traveling merchant man short brown greying hair modest rough linen tunic dark green traveling vest tired but kind hazel eyes light beard humble civilian trader realistic illustrated fantasy portrait" aspectRatio="3:4" maxWidth="148px"/>
  <box flex="1" gap={2}>
    <title size="lg">Tomas Veln</title>
    <text color="secondary" size="sm">Comerciante itinerante · Superviviente de Fresno Oscuro</text>
    <badge>NPC civil conocido</badge>
    <text size="sm">Se dedicaba al transporte de mercancías entre aldeas y fue capturado cuando intentó cruzar Fresno Oscuro. Tiene conocimiento práctico de las rutas comerciales del norte.</text>
  </box>
</row>

| Dato | Información |
|---|---|
| Ocupación confirmada | Transportista de mercancías |
| Condición social | Civil; nobleza no acreditada |
| Relación con Take | Rescatado por la PARTY |
| Primer encuentro | 17 de Solalto |
| Lugar | Campamento goblin de Fresno Oscuro |
| Información conocida | Oyó mencionar las Tres Lanzas |
| Declaración original | El comandante recibía instrucciones y enviaba mensajeros hacia el noreste |

**THE GAMER:** Su aspecto físico específico no estaba fijado en aquel registro; esta será su primera presentación visual y social completa. No se le atribuirá un título nobiliario ni una fortuna desconocida.

**Take:** ¡¡¡AHHHHH!!! ¡¡¡ENTONCES ES UN COMERCIANTE AL QUE NOSOTROS RESCATAMOS!!!

**THE GAMER:** Exacto. Además, su testimonio contribuyó a que el gremio pudiera validar lo ocurrido en Fresno Oscuro.

**Take:** ¡¡¡ENTONCES QUIERO HABLAR CON ÉL PERSONALMENTE!!! ¡Y también quiero saber qué descubrió Gwen!

---

## 07:45 — ¡Al gremio de Cernova!

<AsyncImage query="medieval fantasy adventurers guild reception morning warm wooden counters shelves maps scrolls serious female guild clerk and young male spear adventurer speaking fantasy manhwa illustration" aspectRatio="16:9"/>

Take entra en el gremio mientras los primeros aventureros comienzan a reunirse frente al tablón de misiones.

Gwen Morgan organiza unos documentos detrás del mostrador.

**Take:** ¡¡¡GWEEEEEN!!! ¡¡¡BUENOS DÍAS!!!

**Gwen:** Buenos días, Take. ¿Vienes a aceptar otra docena de contratos?

**Take:** ¡JAJAJA! ¡HOY NO! Quiero hablar sobre las Tres Lanzas y conocer mejor a Tomas Veln.

Gwen deja su pluma.

**Gwen:** ¿Al comerciante que rescatasteis?

**Take:** ¡Exactamente! Nunca tuvimos ocasión de conversar tranquilamente con él.

**Gwen:** Tiene sentido. Sus primeras declaraciones fueron tomadas cuando todavía estaba recuperándose de su cautiverio.

**Take:** ¿Y ahora?

Gwen abre una carpeta.

**Gwen:** La guardia consiguió localizarlo. Está en Cernova y aceptó acudir para ampliar su testimonio.

**Take:** ¡¡¡EXCELENTE!!!

**Gwen:** Le han indicado que venga esta mañana. Mientras tanto, podemos revisar lo que tenemos.

---

## 08:00 — ¡El expediente de las Tres Lanzas!

Gwen extiende tres documentos sobre la mesa.

**Gwen:** Tenemos que distinguir las pruebas de las sospechas.

<box border radius="lg" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="file-search" color="secondary"/>
    **Expediente de investigación — Tres Lanzas**
  </row>
  | Evidencia | Situación |
  |---|---|
  | Símbolo de tres lanzas cruzadas en círculo | Recuperado en Fresno Oscuro |
  | Documento del mensajero goblin | Recuperado |
  | Envío de mensajeros al noreste | Declaración de Tomas |
  | Campamento temporal del Camino de los Carboneros | Localizado por exploradores |
  | Marca parecida en registro de tránsito | Coincidencia parcial |
  | Identidad del remitente comercial | Desconocida |
  | Responsable de los goblins | Desconocido |

  <caption>No se ha confirmado que todas las marcas pertenezcan a una misma organización. La conexión comercial continúa siendo una hipótesis.</caption>
</box>

**Take:** Gwen, si el símbolo aparece en documentos de transporte, ¿podría tratarse de una compañía comercial?

**Gwen:** Podría serlo. También podría ser una marca utilizada para señalar cargamentos de alguien que desea ocultar su identidad.

**Take:** ¿Y qué nos falta?

**Gwen:** Saber qué mercancías estaban circulando por esas rutas y quién tenía acceso a ellas.

**Take:** ¡¡¡ENTONCES TOMAS PUEDE AYUDARNOS!!!

**Gwen:** Es posible.

---

# 08:35 — ¡Por fin conocemos a Tomas Veln!

La puerta del gremio se abre.

Un hombre con ropa sencilla de viaje entra acompañado por un empleado del gremio.

Lleva una pequeña bolsa de cuero al hombro.

Se detiene al reconocer a Take.

**Tomas:** ...

**Tomas:** ¡Vosotros!

Take se vuelve.

**Take:** ¡¡¡TOMAS!!!

El comerciante sonríe y se acerca.

**Tomas:** ¡Por todos los caminos del reino! ¡No esperaba volver a veros tan pronto!

**Take:** ¡JAJAJA! ¡ME ALEGRA VER QUE ESTÁS BIEN!

Tomas le estrecha la mano con ambas manos.

**Tomas:** Si no hubierais llegado aquel día, probablemente seguiría en esa celda. O algo peor.

**Take:** ¡No tienes que agradecerlo! ¡Solo hicimos lo correcto!

**Tomas:** Para vosotros quizá fue una misión. Para mí significó volver a casa.

Gwen les indica una mesa apartada.

**Gwen:** Tomas, Take ha venido para hablar sobre lo que ocurrió durante tu cautiverio.

**Tomas:** Sí. Me avisaron de que queríais revisar el asunto.

Take se sienta frente a él.

**Take:** Antes de empezar, quiero preguntarte algo. ¿Qué clase de comerciante eres exactamente?

Tomas ríe suavemente.

**Tomas:** Uno bastante modesto. No tengo una gran casa mercantil ni caravanas enteras a mi disposición. Transporto mercancías por encargo, principalmente entre aldeas y pequeños mercados.

**Take:** ¿Entonces viajas por muchas rutas?

**Tomas:** Las suficientes como para conocer caminos que algunos comerciantes de ciudad ni siquiera saben que existen.

**Take:** ¡ESO ES INTERESANTE!

---

## ¡F1 + T1 — Observación social!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="scan-eye" color="info"/>
    **OBSERVE VII — TOMAS VELN**
  </row>
  | Parámetro | Resultado |
  |---|---|
  | Especie | Humano |
  | Ocupación declarada | Comerciante transportista |
  | Condición | Civil |
  | Comportamiento | Cooperativo |
  | Estado observable | Sin lesiones graves evidentes |
  | Disposición hacia Take | Agradecimiento manifiesto |
  | Nivel de combate | No determinado |
  | Afinidad numérica | Aún no calibrada |

  <caption>La habilidad permite observar conductas y señales físicas, pero no leer recuerdos, pensamientos o intenciones ocultas.</caption>
</box>

---

# 08:50 — ¡La declaración de Tomas!

**Take:** Tomas, el día que te rescatamos dijiste que el comandante goblin recibía instrucciones.

Tomas asiente.

**Tomas:** Sí.

**Take:** ¿Puedes contarnos exactamente qué viste?

El comerciante piensa unos instantes antes de responder.

**Tomas:** No vi quién enviaba aquellas instrucciones. Estaba encerrado, y solo podía distinguir parte de lo que ocurría cuando abrían la puerta.

**Take:** ¿Pero escuchaste hablar de las Tres Lanzas?

**Tomas:** Varias veces. No siempre podía entenderlos, pero reconocía esas palabras cuando las repetían.

Gwen comienza a tomar notas.

**Gwen:** ¿Puedes confirmar que viste el emblema?

**Tomas:** Vi marcas sobre algunos objetos. No podría jurar que todas fueran iguales.

Take extrae una copia del dibujo original.

Tres lanzas cruzadas dentro de un círculo.

Tomas acerca el documento a la luz.

**Tomas:** Este dibujo se parece a una marca que recuerdo.

**Take:** ¿¡EN SERIO!?

**Tomas:** Sí, pero no recuerdo todos sus detalles. No quiero asegurarte algo de lo que no estoy completamente convencido.

**Take:** ¡Eso está bien! ¡Prefiero que nos digas lo que realmente recuerdas!

Tomas observa entonces el mapa extendido sobre la mesa.

**Tomas:** El comandante enviaba mensajeros hacia el noreste. Eso sí lo recuerdo claramente.

**Gwen:** ¿Y los comerciantes del norte?

**Tomas:** Los goblins me preguntaban qué comerciantes utilizaban esos caminos. Creo que buscaban información sobre el tránsito de mercancías.

**Take:** ¿Te preguntaron por algún nombre concreto?

Tomas frunce el ceño.

**Tomas:** No recuerdo ninguno con suficiente claridad para declararlo.

Gwen anota la respuesta sin intentar completarla.

---

## ¡El indicio más importante!

Take coloca sobre la mesa el registro de tránsito que Gwen había localizado.

**Take:** Tomas, ¿reconoces esta ruta?

El comerciante examina el documento.

Su expresión cambia ligeramente.

**Tomas:** El Camino de los Carboneros...

**Take:** ¿Lo conoces?

**Tomas:** Sí. Se utiliza para transportar carbón vegetal, madera y otras mercancías de los asentamientos forestales.

**Take:** ¡¡¡ESO ES!!!

**Tomas:** Pero, Take, mucha gente utiliza ese camino. Que alguien transportara algo por allí no significa que estuviera relacionado con los goblins.

**Gwen:** Precisamente. Lo que necesitamos es una coincidencia comprobable entre cargas, fechas y responsables.

Tomas señala un tramo del mapa.

**Tomas:** Conozco un desvío por el que los transportistas pueden evitar parte de la ruta principal. No sé si los goblins lo utilizaron.

**Take:** ¿Nos lo podrías indicar?

Tomas asiente.

**Tomas:** Puedo señalarlo, pero prefiero que no vayáis sin explorar primero los alrededores. Esa zona tiene pasos estrechos y varios lugares donde sería fácil preparar una emboscada.

Take intercambia una mirada con Gwen.

**Take:** ¡¡¡PAPIIII!!! ¡ESTAMOS ENCONTRANDO COSAS!

*¡¡¡TIN!!!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="map-pinned" color="success" size="lg"/>
    <box flex="1" gap={1}>
      <title size="lg">Investigación actualizada</title>
      <text color="secondary" size="xs">Tres Lanzas · Declaración ampliada de Tomas Veln</text>
    </box>
  </row>
  | Hallazgo | Estado |
  |---|---|
  | Tomas transportaba mercancías entre aldeas | Confirmado por su declaración |
  | Los goblins preguntaban por rutas comerciales | Testimonio reiterado |
  | Recuerda una marca semejante al emblema | Coincidencia visual no concluyente |
  | Conoce el Camino de los Carboneros | Confirmado |
  | Ha señalado un desvío usado por transportistas | Nueva ruta para examinar |
  | Los goblins utilizaron ese desvío | Sin confirmar |
  | Identidad de las Tres Lanzas | Sin resolver |
  <divider color="subtle"/>
  **Nuevo objetivo:** contrastar el desvío comercial con los croquis de Fresno Oscuro y los registros de la guardia antes de emprender un reconocimiento.
</box>

**THE GAMER:** La investigación ha progresado mediante un nuevo testimonio. No se ha descubierto todavía quién organiza los envíos ni qué significa definitivamente el emblema.

---

# 09:10 — ¡Una propuesta inesperada!

Tomas termina su bebida.

**Tomas:** Take, hay algo que quisiera proponerte.

**Take:** ¡DIME!

**Tomas:** Si continúas investigando las rutas comerciales, puedo ayudarte a distinguir los caminos habituales de aquellos que casi nunca utilizan los transportistas.

**Take:** ¿Quieres colaborar con nosotros?

**Tomas:** Os debo la vida. No pretendo convertirme en aventurero, pero conozco mi oficio y puedo ser útil.

Gwen interviene.

**Gwen:** Su información podría incorporarse a un reconocimiento oficial. Eso no significa que debamos exponerlo nuevamente al peligro.

**Take:** ¡Ni hablar! ¡Ya sufrió bastante con los goblins!

Tomas sonríe agradecido.

**Tomas:** Entonces empecemos por los mapas.

---

## Registro de la partida

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **TAKE · Lancero Arcano**
    <badge>NV 44 · Rango C</badge>
  </row>
  | Registro | Estado |
  |---|---|
  | Fecha | 2 de Estival, Año 1 |
  | Hora | 09:10 |
  | EXP | 2.781/5.750 |
  | Sellos gacha | 8 intactos |
  | Tomas Veln | Comerciante conocido y entrevistado |
  | Tres Lanzas | Investigación ampliada |
  | EXP por conversación | 0 |
  | Recompensa de investigación | Pendiente de objetivos verificables |
  | Pociones fabricadas | 0 |
  <caption>La conversación no consume sellos, no genera pagos automáticos y no modifica el progreso de los compañeros que no participaron.</caption>
</box>

## ¿Cómo continuamos la investigación?

<box gap={2}>
  {#each [
    {n:"1",kind:"Buena",title:"¡Que Tomas nos cuente más de su vida!",desc:"Conocer su actividad comercial, sus rutas habituales y qué ocurrió con sus mercancías después del secuestro."},
    {n:"2",kind:"Neutral",title:"¡Comparar todos los mapas!",desc:"Utilizar F1, F5 y Tasación V con Gwen y Tomas para localizar coincidencias concretas entre rutas, marcas y cargamentos."},
    {n:"3",kind:"Caótica",title:"¡Reconocimiento del Camino de los Carboneros!",desc:"Consultar las condiciones de un encargo oficial de exploración, sin atacar a nadie ni asumir que hay enemigos presentes."},
    {n:"4",kind:"Especial",title:"¡Investigar quién transportaba los suministros!",desc:"Pedir a Gwen que contraste los registros de carga y los comerciantes que utilizaban el desvío."},
    {n:"5",kind:"Automática",title:"¡Investigación completa con Tomas y Gwen!",desc:"Combinar conversación, análisis de mapas y revisión comercial; después regresar al plan de entrenamiento y recolección de Take."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          <text size="2xs" color="secondary">{o.kind}</text>
          **{o.title}**
          <text color="secondary" size="sm">{o.desc}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, Tomas Veln no es un noble misterioso ni un aventurero poderoso. Es un comerciante itinerante al que rescatasteis el 17 de Solalto. Su conocimiento de las rutas comerciales puede convertirlo en un testigo importante para la investigación de las Tres Lanzas».

<text color="secondary" size="xs">Partida detenida el 2 de Estival, Año 1, a las 09:10, en el gremio de Cernova. Tomas está presente y dispuesto a colaborar. La identidad de las Tres Lanzas permanece sin resolver.</text>

---

**User:**

1

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CCCXCVIII · «El hombre detrás de las mercancías»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>2 de Estival · Año 1</badge>
  <badge>09:10–10:05</badge>
  <badge>Gremio de Cernova</badge>
</row>

## 09:10 — ¡Conozcamos al verdadero Tomas Veln!

Take aparta cuidadosamente los documentos de las Tres Lanzas.

**Take:** Tomas, antes de seguir hablando de goblins y conspiraciones, quiero conocerte un poco mejor.

El comerciante parpadea.

**Tomas:** ¿A mí?

**Take:** ¡JAJAJA! ¡SÍ, A TI! ¡Te rescatamos de una guarida llena de goblins y apenas conversamos!

**Gwen:** Eso es cierto. Su declaración inicial se tomó principalmente para documentar el rescate.

**Take:** ¡Pues vamos a corregirlo!

Tomas se acomoda en su silla.

**Tomas:** De acuerdo. ¿Qué quieres saber?

**Take:** ¡Todo! ¿De dónde vienes? ¿Qué mercancías transportas? ¿Tienes una tienda? ¿Una familia? ¿Cómo terminaste en Fresno Oscuro?

Tomas suelta una carcajada.

**Tomas:** ¡Por todos los caminos! ¡Eso sí que es un interrogatorio!

**Take:** ¡¡¡JAJAJAJA!!!

---

## 09:15 — ¡La vida de un comerciante itinerante!

<row align="start" gap={3}>
  <AsyncImage query="fantasy manhwa medieval humble middle aged traveling merchant with short slightly greying brown hair practical leather vest and linen shirt seated at wooden guild table smiling warmly with mug of tea, expressive portrait" aspectRatio="3:4" maxWidth="150px"/>
  <box flex="1" gap={2}>
    **Tomas Veln**

    <text color="secondary" size="sm">Comerciante itinerante · Transportista independiente</text>

    **Tomas:** No tengo apellido ilustre ni una casa mercantil importante. Mi padre trabajaba la madera y mi madre vendía productos en los mercados.

    **Tomas:** Crecí ayudando a cargar sacos y reparar carretas. Con los años aprendí las rutas, ahorré algo de dinero y empecé a transportar mercancías por mi cuenta.
  </box>
</row>

**Take:** ¡¡¡ENTONCES EMPEZASTE DESDE ABAJO!!!

**Tomas:** Bastante abajo. Durante mis primeros años ni siquiera tenía una carreta propia.

**Take:** ¿Y ahora?

**Tomas:** Tengo una carreta pequeña, un caballo de tiro y algunos clientes habituales. Cuando todo va bien, consigo ahorrar. Cuando llueve demasiado, se rompe una rueda o aparecen bandidos... bueno, digamos que las ganancias desaparecen rápidamente.

**Take:** ¡JAJAJA! ¡SUENA A LA VIDA DE UN AVENTURERO!

**Tomas:** Con la diferencia de que yo prefiero no enfrentarme a monstruos.

Gwen sonríe discretamente.

### ¿Qué transporta Tomas?

**Take:** ¿Y qué clase de mercancías llevas?

**Tomas:** Depende de la temporada. Principalmente productos que las aldeas necesitan y que no siempre pueden conseguir por su cuenta.

<box border radius="lg" padding={3} gap={2}>
  **Actividad comercial declarada por Tomas**

  | Mercancía | Actividad habitual |
  |---|---|
  | Harina y cereales | Transporte hacia aldeas |
  | Sal y conservas | Abastecimiento de poblados |
  | Herramientas agrícolas | Entrega por encargo |
  | Telas y cuerdas | Transporte entre mercados |
  | Hierbas secas | Cargas ocasionales |
  | Carbón vegetal y madera | Traslados desde zonas forestales |

  <caption>Estas actividades forman parte de la presentación ampliada que Tomas realiza ahora. No implican que posea un almacén, tienda o empresa de gran tamaño.</caption>
</box>

Al escuchar aquello, Take levanta la cabeza.

**Take:** ¡¡¡ESPERA!!! ¿¡HIERBAS SECAS!?

**Tomas:** Sí. Algunas aldeas recolectan plantas medicinales y las venden a boticarios de ciudades mayores.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESO NOS INTERESA!!!

**THE GAMER:** Coincide con tu proyecto actual de recolección botánica y Paladar Alquímico.

**Take:** ¡Tomas! ¡Yo también estoy estudiando plantas medicinales!

**Tomas:** ¿En serio?

**Take:** ¡Y quiero cultivar mis propias flores y conseguir ingredientes para hacer pociones de HP y MP!

**Tomas:** Entonces quizá tengamos algunos intereses en común.

---

## 09:30 — ¿Tomas tiene familia?

Take bebe un poco de su infusión.

**Take:** ¿Y tienes familia aquí en Cernova?

Tomas guarda silencio un momento.

**Tomas:** Tengo una hermana que vive en una aldea al oeste, con su esposo y sus hijos. Yo nunca me casé.

**Take:** ¿Y vives solo?

**Tomas:** Paso bastante tiempo en los caminos. Cuando estoy en Cernova suelo alquilar una habitación cerca del mercado.

**Take:** ¡Debe ser cansado viajar tanto!

**Tomas:** Lo es. Pero también me gusta. Conoces personas distintas, escuchas historias y puedes ganarte la vida sin depender de un patrón.

**Take:** ¡¡¡ESO SUENA GENIAL!!!

Tomas sonríe.

**Tomas:** Aunque después de lo ocurrido en Fresno Oscuro he comenzado a preguntarme si no debería establecerme en algún sitio.

**Gwen:** No sería una mala idea, al menos mientras las rutas del norte continúan bajo investigación.

**Tomas:** Sí... he pensado lo mismo.

---

# 09:40 — ¡La historia de su captura!

Take baja ligeramente el tono.

**Take:** Tomas, hay algo más que quiero preguntarte.

**Tomas:** Adelante.

**Take:** ¿Qué pasó con tus mercancías cuando los goblins te capturaron?

El comerciante respira profundamente.

**Tomas:** Aquella vez transportaba herramientas, cuerda y pequeños suministros para unos clientes del norte.

**Take:** ¿Y estabas solo?

**Tomas:** Sí. Había utilizado ese camino antes. No creí que fuera especialmente peligroso.

Tomas observa sus manos.

**Tomas:** Encontré un árbol atravesado en el sendero. Pensé que podía apartarlo o rodearlo.

**Take:** ¿Una emboscada?

**Tomas:** Eso creo. Cuando bajé de la carreta, comenzaron a aparecer goblins entre los árboles.

**Take:** ¡Malditos goblins!

**Tomas:** Intenté huir, pero uno de ellos sujetó las riendas. Me golpearon, me ataron y me llevaron al campamento.

**Gwen:** ¿Qué ocurrió con el caballo?

**Tomas:** No lo sé. Tampoco sé dónde acabó la carreta.

Take lo mira con seriedad.

**Take:** Entonces no solamente perdiste las mercancías.

**Tomas:** Perdí prácticamente mi medio de trabajo.

Un silencio breve se instala en la mesa.

**Tomas:** Supongo que debería agradecer que sigo vivo.

**Take:** Eso es importante. Pero también lo es que puedas volver a trabajar.

Tomas levanta la mirada.

**Tomas:** Eres un aventurero bastante peculiar, Take.

**Take:** ¡¡¡JAJAJA!!! ¡ESO ME DICEN A MENUDO!

---

## 09:50 — ¡Un comerciante puede conocer cosas que los aventureros ignoran!

**Take:** Tomas, cuando transportabas mercancías por el Camino de los Carboneros, ¿trabajabas directamente con comerciantes o también con intermediarios?

**Tomas:** Con ambos. Algunos clientes te contratan personalmente. Otros entregan una orden de transporte y pagan al recibir la mercancía.

**Take:** ¿Y los intermediarios utilizan símbolos?

**Tomas:** A veces. Marcas en sacos, cajas, tablillas o documentos. Sirven para identificar cargamentos.

**Gwen:** Esa es precisamente una de las razones por las que estamos revisando los registros.

**Take:** ¿Recuerdas haber visto tres lanzas cruzadas antes de que te capturaran?

Tomas reflexiona.

**Tomas:** No puedo asegurarlo. Si lo hubiera visto claramente, os lo diría. Pero cuando transporte mercancías nuevamente prestaré atención a esas marcas.

**Take:** ¡Perfecto! No quiero que inventes recuerdos.

**Tomas:** Te lo agradezco.

---

## ¡THE GAMER — Registro social!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="users" color="success"/>
    **Tomas Veln — Perfil ampliado**
  </row>

  | Aspecto | Información |
  |---|---|
  | Condición social | Comerciante independiente |
  | Origen familiar | Familia trabajadora |
  | Estado civil | Soltero, según declara |
  | Familia conocida | Hermana y sobrinos al oeste |
  | Medio de trabajo | Carreta y caballo, actualmente desaparecidos |
  | Residencia habitual | Alojamiento temporal en Cernova |
  | Conocimiento especializado | Rutas y transporte comercial |
  | Relación con Take | Agradecido por el rescate |
  | Afinidad | Positiva, pendiente de calibración numérica |

  <caption>Los datos personales proceden de su conversación actual. Su comportamiento es cooperativo, pero Observe no certifica la veracidad absoluta de cada declaración.</caption>
</box>

---

# 10:00 — ¡Una posibilidad interesante!

Tomas se dispone a levantarse, pero Take recuerda algo.

**Take:** ¡ESPERA, TOMAS!

**Tomas:** ¿Sí?

**Take:** Dijiste que a veces transportabas hierbas secas.

**Tomas:** Correcto.

**Take:** ¿Conoces personas que cultiven plantas medicinales o vendan semillas?

Los ojos del comerciante se iluminan ligeramente.

**Tomas:** Conozco a algunos pequeños productores. También he transportado semillas para una familia de agricultores de las aldeas occidentales.

**Take:** ¡¡¡ESO ES JUSTO LO QUE NECESITABA!!!

**Gwen:** Take...

**Take:** ¡JAJAJA! ¡NO, GWEN! ¡NO ESTOY ABANDONANDO LA INVESTIGACIÓN!

**Gwen:** Me alegra escucharlo.

**Take:** ¡Pero si puedo conocer nuevos proveedores de plantas y ayudar a Tomas a recuperar su actividad comercial, mejor todavía!

Tomas se queda mirándolo.

**Tomas:** ¿Quieres ayudarme?

**Take:** Bueno, primero tendríamos que averiguar qué ocurrió con tu carreta. ¡Y qué recursos necesitarías para volver a trabajar!

**Tomas:** Podría investigar lo que cuestan las reparaciones o una carreta usada. Pero no quiero aceptar una deuda sin saber si podré devolverla.

**Take:** ¡Nadie ha hablado todavía de darte dinero!

**Tomas:** ¡JAJAJA! Entonces estamos de acuerdo.

---

## ¡Dos líneas abiertas!

<box border radius="lg" padding={3} gap={3}>
  **Investigación principal — Las Tres Lanzas**

  Se mantiene la declaración de Tomas sobre las preguntas de los goblins acerca de los caminos del norte y el envío de mensajeros hacia el noreste. Gwen continúa reuniendo documentos.

  <divider color="subtle"/>

  **Proyecto secundario — Contactos comerciales de Tomas**

  Tomas podría facilitar contactos con productores de semillas y plantas medicinales. No se ha acordado todavía ningún pago, sociedad comercial ni recuperación de mercancías.

  <divider color="subtle"/>
  <row justify="between">
    <text color="secondary">EXP y premios nuevos</text>
    **0**
  </row>
  <row justify="between">
    <text color="secondary">Sellos de gacha</text>
    **8 intactos**
  </row>
  <row justify="between">
    <text color="secondary">Dinero Take</text>
    **Sin cambios**
  </row>
</box>

**Tomas:** Take, sea cual sea el resultado de la investigación, me gustaría agradeceros nuevamente lo que hicisteis por mí.

**Take:** ¡JAJAJA! ¡YA TE DIJE QUE NO NECESITAS HACER ESO!

**Tomas:** Lo sé. Pero para un hombre que se gana la vida cumpliendo su palabra, las deudas de gratitud también importan.

Gwen observa el intercambio sin interrumpir.

*¡TIN!*

**THE GAMER:** Se ha abierto una relación civil independiente de la investigación. Tomas no se incorpora a la PARTY, no posee habilidades Gamer conocidas y conserva autonomía sobre sus actividades.

---

## ¿Qué hará Take ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Ayudar a Tomas a recuperar su trabajo!",d:"Consultar con él el estado de su carreta, su caballo y posibles reclamaciones, sin comprometer dinero todavía."},
    {n:"2",t:"¡Pedir contactos de productores de hierbas y semillas!",d:"Investigar proveedores para las parcelas y el proyecto de Paladar Alquímico."},
    {n:"3",t:"¡Volver al misterio de las Tres Lanzas!",d:"Comparar con Gwen el testimonio sobre el árbol que bloqueaba el camino, la carga perdida y los posibles intermediarios."},
    {n:"4",t:"¡Revisar la ruta de su captura!",d:"Localizar el tramo donde Tomas perdió su carreta y valorar si queda alguna evidencia recuperable."},
    {n:"5",t:"¡Todo combinado!",d:"Investigar la carga desaparecida, los intermediarios y los contactos agrícolas de Tomas, manteniendo abiertas ambas líneas."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" size="40px" radius="md" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, has conocido mejor a Tomas Veln: un comerciante independiente que perdió su medio de trabajo durante la captura goblin. Su experiencia podría aportar información a las Tres Lanzas y contactos útiles para tu proyecto botánico, pero ambas posibilidades necesitan verificaciones y decisiones posteriores».

<text color="secondary" size="xs">Partida detenida el 2 de Estival, Año 1, a las 10:05. Tomas y Gwen permanecen presentes. No hay cambios en EXP, sellos ni recursos de Take.</text>

---

**User:**

5 ( y no olvidar que gareth megan rhys y ana hagan misiones tipo E hasta que sus habilidades esten al menos en rango 2, preferencia 3, y que vayan recolectando flores para take, no descuidar las que ya aprendieron como el disparo de luz, el paso de vendaval, el paso de mareas ETC ETC ETC)

---

**Assistant:**

Continuaré las dos líneas con Tomas y Gwen: la carga desaparecida y los contactos agrícolas. En paralelo, la PARTY seguirá aceptando misiones E y recolectando plantas, pero registraré todas sus técnicas —también las antiguas— y su progreso hacia los rangos II y III, sin subirlas de golpe ni cobrar recompensas no ganadas.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CCCXCIX · «¡Los cuatro caminos del poder! La red comercial y el entrenamiento sin fin»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>2 de Estival · Año 1</badge>
  <badge>10:05</badge>
  <badge>Gremio de Cernova</badge>
</row>

## ¡¡¡SISTEMA!!! ¡QUIERO QUE MIS COMPAÑEROS SE VUELVAN PODEROSOS!

Mientras Tomas y Gwen revisan los documentos, Take recuerda a Gareth, Megan, Rhys y Ana.

**Take (pensando):** ¡Papi! ¡No quiero que nuestros compañeros se queden estancados! ¡Que sigan aceptando misiones de Rango E hasta que sus habilidades lleguen al menos a Rango II! ¡Y, si pueden, a Rango III!

*¡¡¡TIIIIIIIIIN!!!*

**THE GAMER:** Objetivo registrado. Sin embargo, hay una diferencia importante entre ganar niveles de personaje y evolucionar una habilidad.

**Take:** ¡LO SÉ! ¡QUIERO QUE PRACTIQUEN TODAS SUS TÉCNICAS! ¡NO SOLO LAS NUEVAS!

**THE GAMER:** Entendido. Se conservarán sus árboles de habilidades anteriores, incluidos los desplazamientos, patadas, proyectiles, sanación y refuerzos.

**Take:** ¡Y que recolecten flores cuando encuentren! ¡Las quiero para mejorar Paladar Alquímico!

**THE GAMER:** Se incorporará una rutina de recolección secundaria, sin descuidar los contratos ni la seguridad.

---

## ¡Nuevo protocolo permanente de entrenamiento!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="swords" color="#F2C879" size="xl"/>
    <box flex="1" gap={1}>
      <text color="#F2C879" weight="medium">THE GAMER — PARTY GROWTH</text>
      <title color="#FFFFFF" size="lg">¡ACADEMIA DE LOS CINCO HORIZONTES!</title>
    </box>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Objetivo mínimo por habilidad entrenable</text>
    <text color="#FFFFFF" weight="medium">Rango II</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Objetivo preferente</text>
    <text color="#6EE7B7" weight="medium">Rango III</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Contratos prioritarios</text>
    <text color="#FFFFFF">Rango E</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Recolección secundaria</text>
    <text color="#FFFFFF">Flores y semillas</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Asignación de atributos</text>
    <text color="#FFFFFF">Autónoma</text>
  </row>
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="xs">El protocolo se mantiene entre jornadas. Los personajes solicitarán nuevas misiones disponibles, practicarán técnicas apropiadas y descansarán cuando lo necesiten. Ningún rango se concede automáticamente por repetir combates fáciles.</text>
</box>

### ¡Auditoría de las habilidades de los cuatro!

**Take:** ¡SISTEMA! ¡ENSÉÑAME SUS TÉCNICAS! ¡Y NO TE OLVIDES DE NINGUNA!

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Gareth · El bastión viviente</title>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime male heavily armored young adventurer holding tall reinforced shield standing protective pose in medieval training courtyard character illustration" aspectRatio="3:4" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Nv. 25 · Rango D**

      Su prioridad es proteger a la PARTY, reforzar su cuerpo y desarrollar defensa activa sin depender completamente del escudo.
    </box>
  </row>
  | Habilidad | Estado |
  |---|---|
  | Refuerzo Corporal Defensivo | **II · 20 %** |
  | Guardia Pulsante | I · porcentaje pendiente |
  | Postura de Anclaje | I · porcentaje pendiente |
  | Técnicas de escudo | Conservadas |
  | Control defensivo del maná | En desarrollo |
  <text color="secondary" size="sm">Objetivo: Refuerzo III, Guardia Pulsante II y capacidad de sostener una defensa corporal estable.</text>
</box>

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Megan · La arquera del vendaval</title>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime athletic young female wind archer wielding ornate bow green wind currents swirling around her boots and arrow dynamic full character illustration" aspectRatio="3:4" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Nv. 23 · Rango D**

      Megan quiere convertirse en una arquera extremadamente móvil, capaz de atacar desde diferentes ángulos.
    </box>
  </row>
  | Habilidad | Estado |
  |---|---|
  | Flecha Impulsada por el Vendaval | **I · 25 %** |
  | Paso del Vendaval | I · conservado |
  | Disparo Tras Movimiento | I · conservado |
  | Salto Eólico | I · mínimo histórico 40 % |
  | Patada del Vendaval | I · mínimo histórico 29 % |
  | Canalización Consciente | I · conservada |
  <text color="secondary" size="sm">Objetivo: mejorar alcance, precisión, movilidad, salto, patadas eólicas y disparos en movimiento. La Flecha Curva sigue siendo una investigación, no una técnica ya dominada.</text>
</box>

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Rhys · El sanador de la luz</title>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime male young radiant healer magic caster conjuring small beams of golden white light and short luminous sword wearing white blue adventurer robes character portrait" aspectRatio="3:4" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Nv. 23 · Rango D**

      Rhys desarrolla simultáneamente sanación, proyectiles, desplazamiento y combate con una hoja luminosa.
    </box>
  </row>
  | Habilidad | Estado |
  |---|---|
  | Espada de Luz | **I · 19 %** |
  | Proyectil Luminoso | Conservado |
  | Doble Proyectil Luminoso | I · conservado |
  | Luz Reparadora | I · conservada |
  | Sanación Restauradora | I · conservada |
  | Paso Vectorial | I · mínimo histórico 39 % |
  | Referencia Luminosa Móvil | I · conservada |
  <text color="secondary" size="sm">Objetivo: Espada de Luz II, Proyectil Luminoso II, movilidad mejorada y sanación de mayor precisión. No abandonar su especialización como sanador.</text>
</box>

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Ana · La futura maga de las mareas</title>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime cheerful young female water mage holding an elegant wooden staff flowing blue water spirals around her boots and arms medieval adventure character illustration" aspectRatio="3:4" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Nv. 20 · Rango E**

      Ana está aprendiendo a utilizar el agua tanto para combatir como para desplazarse y defenderse.
    </box>
  </row>
  | Habilidad | Estado |
  |---|---|
  | Magia de Agua | **II** |
  | Canalización | **III** |
  | Paso de Marea | I · mínimo histórico 55 % |
  | Patada de Marea | I · mínimo histórico 27 % |
  | Hilo de Corriente | **I · 24 %** |
  | Velo Fluido | **I · 14 %** |
  | Esfera de Contención Acuática | I · conservada |
  | Estocada de Barrena | I · conservada |
  | Refuerzo Mágico | I · conservado |
  <text color="secondary" size="sm">Objetivo: Paso de Marea II, control acuático de rango II y mejorar sus técnicas de bastón. Magia de Agua II y Canalización III ya cuentan como rangos alcanzados; no se reinician.</text>
</box>

**Take:** ¡¡¡AHORA SÍ!!! ¡Megan no va a olvidar sus saltos y Rhys no va a olvidar disparar luz!

**THE GAMER:** Correcto. Tampoco se perderán las habilidades que los cuatro aprendieron antes de sus recientes ascensos.

---

# 10:20 — ¡La PARTY empieza a trabajar por su cuenta!

Mientras Take permanece reunido con Tomas y Gwen, recibe un mensaje de Gareth.

*¡TIN!*

**P1 — MENSAJERÍA DE PARTY**

**Gareth:** Take, estamos en el tablón del gremio. Encontramos un encargo E para controlar slimes en los canales de riego.

**Take:** ¡¡¡EXCELENTE!!! ¡ACEPTEN SI ES ADECUADO!

**Gareth:** Ya comprobamos la descripción y el acceso a la zona. Ana quiere dirigir la primera parte del combate.

**Take:** ¡QUE LO HAGA!

**Megan:** ¡Y vamos a recoger flores para tu colección, profesor!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESA ES MI ARQUERA!!!

**Rhys:** También vamos a practicar las técnicas anteriores y no solamente las recién adquiridas.

**Take:** ¡PERFECTO!

<box border radius="lg" padding={3} gap={2}>
  **Contrato aceptado — E-046**

  | Dato | Registro |
  |---|---|
  | Objetivo | Eliminar cuatro slimes de canal |
  | Ejecutores | Gareth, Megan, Rhys y Ana |
  | Recompensa | 800 C |
  | Estado | En ejecución |
  | Take | No participa en combate |
  | Recolección secundaria | Permitida fuera de las zonas contaminadas |

</box>

---

# 10:35 — ¡La carga desaparecida de Tomas!

Gwen extiende el croquis de Fresno Oscuro mientras Tomas describe la ruta.

**Take:** Tomas, vamos a reconstruir lo que transportabas cuando te capturaron.

**Tomas:** De acuerdo.

**Take:** ¿La mercancía era tuya?

**Tomas:** No toda. La mayor parte pertenecía a clientes que me contrataron para entregarla.

**Gwen:** Entonces debe haber órdenes de transporte.

**Tomas:** Algunas sí. Otras eran acuerdos directos con comerciantes pequeños.

Gwen señala una sección del camino.

**Gwen:** ¿Recuerdas dónde estaba el árbol atravesado?

Tomas examina el mapa durante varios segundos.

**Tomas:** Aproximadamente aquí, antes del desvío que conduce hacia los terrenos altos.

**Take:** ¡F1 + F5 + T1!

*¡TIN!*

Una serie de líneas aparece sobre la copia del mapa.

**THE GAMER:** La ubicación señalada es compatible con un posible punto de emboscada. No permite determinar si la carreta fue trasladada al campamento goblin o a otro lugar.

**Take:** ¿Y si alguien preparó el bloqueo?

**Gwen:** Es posible. Un árbol atravesado puede ser consecuencia de un accidente, una caída natural o una emboscada. Necesitamos indicios físicos.

**Tomas:** Los goblins aparecieron demasiado rápido como para que me pareciera casualidad.

**Gwen:** Registraremos esa observación.

---

## ¡Las Tres Lanzas: nueva hipótesis comercial!

**Take:** Tomas, ¿recuerdas si alguien sabía exactamente cuándo ibas a viajar?

**Tomas:** Los clientes que esperaban sus entregas y quienes me proporcionaron las mercancías. No era un viaje secreto.

**Gwen:** Eso significa que varias personas pudieron conocer la ruta.

**Take:** ¡¡¡PAPIIII!!! ¡ENTONCES NECESITAMOS REVISAR LAS ÓRDENES DE TRANSPORTE!

**Tomas:** Todavía conservo algunas copias de mis contratos. No todas estaban en la carreta.

**Take:** ¡ESO NOS SIRVE!

Gwen cierra la carpeta.

**Gwen:** Tomas, si puedes traerlas, compararemos fechas, destinos y nombres comerciales. Pero no acusaremos a nadie únicamente por haber contratado tus servicios.

**Tomas:** Estoy de acuerdo.

<box border radius="lg" padding={3} gap={2}>
  **Tres Lanzas — Progreso de la investigación**

  | Línea | Estado |
  |---|---|
  | Lugar aproximado de la emboscada | Señalado por Tomas |
  | Bloqueo del camino | Testimonio disponible |
  | Carreta y caballo | Paradero desconocido |
  | Copias de órdenes de transporte | Tomas declara conservar algunas |
  | Personas que conocían la ruta | Por identificar |
  | Relación entre la carga y Tres Lanzas | No demostrada |
  | Inspección de registros originales | Pendiente |

</box>

---

# 11:10 — ¡Los contactos agrícolas de Tomas!

**Take:** ¡Tomas! Antes de que te marches, una cosa más.

**Tomas:** ¿Sí?

**Take:** ¡¡¡QUIERO CONSEGUIR SEMILLAS, FLORES Y PLANTAS MEDICINALES PARA NUESTRAS PARCELAS!!!

**Tomas:** Entonces quizá pueda ayudarte.

Tomas explica que conoce pequeños productores de las aldeas occidentales que comercializan semillas, hierbas y algunas plantas vivas.

**Take:** ¡¿Y PLATANERAS?!

**Tomas:** No es un cultivo habitual en las tierras que conozco cerca de Cernova. Quizá algún comerciante de regiones cálidas pueda conseguir plantones.

**Take:** ¡¡¡PERFECTO!!! ¡ESO TAMBIÉN LO INVESTIGAREMOS!

**Tomas:** Primero averiguaré qué especies tienen realmente disponibles mis contactos.

**Take:** ¡Y QUIERO ABONO DE BUENA CALIDAD!

**Tomas:** Eso será más sencillo. Conozco agricultores que preparan compost maduro y lo venden por sacos.

**Take:** ¡¡¡JAJAJA!!! ¡YA TENEMOS UN PLAN!

*¡TIN!*

**THE GAMER:** Contactos potenciales identificados. No se ha realizado ninguna compra ni se han incorporado semillas o abono al inventario.

---

# 11:30 — ¡La PARTY combate mientras Take investiga!

<AsyncImage query="dynamic fantasy anime illustration shield warrior defending young water mage against small green slimes near irrigation canal while wind archer leaps sideways and light healer casts bright dual luminous projectiles woodland battle" aspectRatio="16:9"/>

Un nuevo mensaje aparece ante Take.

**Gareth:** Localizamos a los cuatro slimes. Estamos iniciando el combate.

**Take:** ¡¡¡ADELANTE!!!

### ¡La formación de los cuatro!

Ana comienza con Paso de Marea.

Una pequeña corriente acuática la ayuda a desplazarse sobre el terreno húmedo.

**Ana:** ¡Esta vez voy a moverme sin perder el control!

**Gareth:** Mantén tu posición respecto al escudo.

Un slime intenta saltar.

Gareth utiliza Guardia Pulsante.

*¡¡¡THUMP!!!*

El impacto queda contenido.

**Megan:** ¡Yo voy por el que está detrás!

Megan activa Paso del Vendaval.

*¡FSSSH!*

Se desplaza hacia la izquierda y realiza un Disparo Tras Movimiento.

*¡¡¡TWANG!!!*

La flecha alcanza el núcleo del primer slime.

**Rhys:** ¡Segundo objetivo localizado!

Rhys levanta ambas manos.

**Rhys:** ¡Doble Proyectil Luminoso!

*¡¡¡FIIISH! ¡FIIISH!!!*

Dos proyectiles salen en direcciones ligeramente distintas.

Uno golpea al objetivo principal.

El otro intercepta al slime que intentaba acercarse a Ana.

**Ana:** ¡¡¡GRACIAS, RHYS!!!

**Rhys:** ¡Continúa!

Ana concentra agua en su bastón.

**Ana:** ¡Hilo de Corriente!

La presión revela parcialmente el núcleo.

Después gira el bastón.

**Ana:** ¡ESTOCADA DE BARRENA!

*¡¡¡SHUUM!!!*

El slime se deshace.

Los dos ejemplares restantes son contenidos mediante el escudo de Gareth y derrotados por ataques coordinados.

<box border radius="lg" padding={3} gap={2}>
  **QTE — Contrato E-046**

  | Acción | Resultado |
  |---|---|
  | Gareth · Guardia Pulsante | A |
  | Megan · Paso del Vendaval | S |
  | Megan · Disparo Tras Movimiento | A |
  | Rhys · Doble Proyectil Luminoso | S |
  | Ana · Paso de Marea | A |
  | Ana · Estocada de Barrena | S |

  <row justify="between">
    **Slimes eliminados**
    <text color="success" weight="medium">4/4</text>
  </row>
  <caption>La misión está completada en campo, pero el pago requiere presentar las pruebas al gremio.</caption>
</box>

---

## ¡Las habilidades antiguas también progresan!

*¡TIN! ¡TIN! ¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Progreso técnico de la cacería</title>
  | Personaje | Habilidad utilizada | Incremento |
  |---|---|---:|
  | Gareth | Refuerzo Defensivo II | +3 % |
  | Gareth | Guardia Pulsante I | +4 % |
  | Megan | Flecha Impulsada I | +2 % |
  | Megan | Paso del Vendaval I | +5 % |
  | Megan | Disparo Tras Movimiento I | +4 % |
  | Rhys | Doble Proyectil Luminoso I | +6 % |
  | Rhys | Referencia Luminosa Móvil I | +3 % |
  | Ana | Paso de Marea I | +5 % |
  | Ana | Hilo de Corriente I | +4 % |
  | Ana | Estocada de Barrena I | +5 % |

  <divider color="subtle"/>
  **Rangos alcanzados en esta cacería:** ninguno nuevo.

  <caption>Los incrementos corresponden a prácticas válidas. Las demás habilidades permanecen disponibles y serán entrenadas en otras situaciones: no se suben artificialmente sin utilizarlas.</caption>
</box>

**Megan:** ¡¡¡JAJAJA!!! ¡¡¡EL PASO DEL VENDAVAL CADA VEZ ME SALE MÁS NATURAL!!!

**Rhys:** Mis dos proyectiles están respondiendo mejor.

**Ana:** ¡¡¡Y YA PUEDO COMBINAR PASO DE MAREA CON EL BASTÓN!!!

**Gareth:** Bien. Ahora toca recuperar las pruebas y comprobar nuestras reservas.

---

# 12:10 — ¡Flores para Take!

Tras asegurar el perímetro, los cuatro comienzan una recolección breve.

**Megan:** ¡Ana, mira estas flores!

**Ana:** ¡Creo que Take recogió algunas parecidas ayer!

**Rhys:** No las mezcléis con nuestras hierbas comestibles hasta identificarlas.

**Gareth:** Tomaremos muestras pequeñas y dejaremos suficientes plantas intactas.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Recolección de la PARTY**

  | Material | Cantidad |
  |---|---:|
  | Flores de ribera | 5 |
  | Hojas de rocío | 4 |
  | Menta agreste | 3 |
  | Muestras vegetales desconocidas | 2 |
  | **Total** | **14** |

  <caption>Los materiales quedan en las bolsas de los compañeros hasta entregarlos físicamente a Take. Las muestras desconocidas permanecen separadas.</caption>
</box>

**Megan:** ¡Ahora sí! ¡Flores para nuestro alquimista!

**Ana:** ¡Y todavía podemos recoger más mañana!

**Rhys:** Primero llevemos las pruebas del contrato.

---

# 12:30 — ¡El futuro de Tomas Veln!

Tomas termina de explicar sus rutas habituales y reúne los documentos que puede llevarse para revisarlos en su alojamiento.

**Tomas:** Take, volveré cuando haya encontrado mis copias de los contratos.

**Take:** ¡PERFECTO!

**Tomas:** También consultaré qué agricultores podrían venderte semillas y compost.

**Take:** ¡¡¡MUCHÍSIMAS GRACIAS, TOMAS!!!

**Tomas:** Todavía no he conseguido nada. Agradécemelo cuando tenga información útil.

**Take:** ¡JAJAJA! ¡TRATO HECHO!

Gwen se acerca.

**Gwen:** Mientras tanto, voy a solicitar una revisión del antiguo lugar de la emboscada. No quiero enviar aventureros sin saber si el camino está vigilado.

**Take:** ¡Entonces esperamos los resultados!

**Gwen:** Y continuad entrenando. Si aparece un contrato de reconocimiento compatible con vuestro rango, te avisaré cuando vengas al gremio.

---

## ¡Quest Log de la PARTY!

<box border radius="xl" padding={3} gap={3}>
  **Objetivo permanente: Evolución de habilidades**

  | Integrante | Meta prioritaria | Estado |
  |---|---|---|
  | Gareth | Refuerzo III y defensas II | En progreso |
  | Megan | Movilidad II y flechas II | En progreso |
  | Rhys | Luz ofensiva II, espada II y sanación | En progreso |
  | Ana | Paso de Marea II y técnicas acuáticas II | En progreso |

  **Reglas automáticas**

  - Cada integrante escoge sus puntos de atributo al subir de nivel.
  - No se abandonan las técnicas antiguas para entrenar solamente las nuevas.
  - Se priorizan misiones E mientras proporcionen experiencia y oportunidades técnicas útiles.
  - Si una técnica deja de progresar contra enemigos E, se programarán ejercicios específicos o desafíos apropiados, sin ascender automáticamente a contratos peligrosos.
  - Se recolectarán plantas aprovechables en zonas seguras y se entregarán a Take.
  - Los premios personales, sellos y cofres se registran cuando corresponda, sin perder ni duplicar cobros.

</box>

## Estado al cierre de la escena

<box border radius="lg" padding={3} gap={2}>
  | Registro | Situación |
  |---|---|
  | Fecha y hora | 2 de Estival · 12:30 |
  | Take | Nv. 44 · EXP 2.781/5.750 |
  | Sellos gacha de Take | 8 intactos |
  | Contrato E-046 | 4/4, pendiente de cobrar |
  | Flores recolectadas por PARTY | 14 unidades |
  | Tomas Veln | Buscará contratos y contactos agrícolas |
  | Tres Lanzas | Investigación abierta |
  | Fabricación de pociones | Suspendida |
  | Paladar Alquímico de Take | III · 60 % |

  <caption>Take ha dedicado esta mañana a la investigación, por lo que no se adjudica las bajas ni la recolección de sus compañeros. El pago y la EXP contractual aún no han sido liquidados.</caption>
</box>

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Cobrar el contrato y seguir entrenando!",d:"Reunirse con la PARTY, entregar las pruebas y buscar nuevas misiones E para practicar las habilidades pendientes."},
    {n:"2",t:"¡Un entrenamiento especial para cada compañero!",d:"Gareth practica refuerzo, Megan movilidad y flechas, Rhys proyectiles y espada, y Ana magia acuática. Cada uno decide sus ejercicios."},
    {n:"3",t:"¡Take al Herbario Arcano!",d:"Recibir las 14 muestras, clasificarlas y entrenar Paladar Alquímico sin fabricar pociones."},
    {n:"4",t:"¡Investigar la carreta perdida!",d:"Comparar la ruta de la emboscada y preparar un reconocimiento autorizado para recuperar evidencias."},
    {n:"5",t:"¡Todo combinado!",d:"Cobrar, entrenar las técnicas de los cuatro, reunir las flores de Take y continuar la investigación sin olvidar las misiones ni recompensas."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, la Academia de los Cinco Horizontes queda como rutina permanente. Gareth, Megan, Rhys y Ana continuarán desarrollando tanto sus habilidades antiguas como las nuevas, buscando alcanzar Rango II y posteriormente III. Tomas, por su parte, investigará los contratos de transporte y los contactos agrícolas sin convertirse en aventurero ni integrarse artificialmente a la PARTY».

<text color="secondary" size="xs">Partida detenida el 2 de Estival, Año 1, a las 12:30. Tomas y Gwen permanecen vinculados a la investigación. Los cuatro compañeros han completado un contrato E y poseen catorce muestras vegetales para entregar a Take.</text>

---

**User:**

5

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CD · «¡La Academia de los Cinco Horizontes! Flores, magia y un misterio que crece»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>2 de Estival · Año 1</badge>
  <badge>12:30</badge>
  <badge>Cernova · Gremio de Aventureros</badge>
</row>

## 12:30 — ¡¡¡QUE NADIE SE QUEDE ESTANCADO!!!

Take termina de conversar con Gwen y Tomas cuando escucha voces conocidas desde la entrada del gremio.

**Megan:** ¡¡¡TAKEEEE!!! ¡MIRA LO QUE TRAJIMOS!

Ana entra detrás de ella sosteniendo una pequeña bolsa de plantas.

**Ana:** ¡Flores para tus investigaciones!

**Rhys:** Y cuatro slimes eliminados. Tenemos las pruebas correspondientes.

**Gareth:** Nadie resultó herido. También hemos practicado algunas técnicas que llevábamos tiempo sin utilizar.

Take sonríe.

**Take:** ¡¡¡ASÍ ME GUSTA!!! ¡¡¡PAPIIII, ESTOS CHICOS VAN A CONVERTIRSE EN UNOS MONSTRUOS!!!

Gwen levanta una ceja.

**Gwen:** Preferiría que siguieran siendo aventureros.

**Take:** ¡JAJAJAJA!

Tomas observa al grupo con una expresión de reconocimiento.

**Tomas:** Son los cuatro que estaban contigo cuando me rescataron.

**Take:** ¡EXACTAMENTE! ¡Gareth, Megan, Rhys y Ana!

**Ana:** ¡Hola, señor Tomas!

**Tomas:** Puedes llamarme Tomas. Me alegra volver a veros.

---

## 12:45 — ¡Cobremos el contrato!

Gwen revisa las pruebas del encargo E-046.

*¡CLACK!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **E-046 · Slimes de canal**
    <badge color="success">Validado y cobrado</badge>
  </row>
  | Concepto | Resultado |
  |---|---:|
  | Slimes eliminados | 4/4 |
  | Recompensa total | 800 C |
  | Gareth | +200 C |
  | Megan | +200 C |
  | Rhys | +200 C |
  | Ana | +200 C |
  | Take | 0 C |
</box>

*¡TIN! ¡TIN! ¡TIN!*

**THE GAMER:** Experiencia de participación y misión acreditada.

| Aventurero | EXP obtenida | EXP actual |
|---|---:|---:|
| Gareth | +220 | 549/1.350 |
| Megan | +235 | 1.092/1.250 |
| Rhys | +230 | 752/1.250 |
| Ana | +275 | 884/1.100 |

**Megan:** ¡¡¡ME FALTA POQUÍSIMO PARA SUBIR!!!

**Ana:** ¡¡¡YO TAMBIÉN!!!

**Take:** ¡¡¡ENTONCES ACEPTEMOS MÁS MISIONES!!!

**Gareth:** Si hay contratos adecuados.

**Gwen:** Déjame revisar.

---

# 13:00 — ¡Una oportunidad para seguir creciendo!

Gwen encuentra un pequeño encargo en los tablones secundarios.

**Gwen:** Hay uno disponible, pero no es una misión de exterminio puro. Un grupo de animales ha invadido un viejo huerto. Necesitamos despejar el terreno y comprobar que no existan criaturas mayores.

**Take:** ¿Rango E?

**Gwen:** E. El objetivo es eliminar tres ratas de raíz y revisar el perímetro. No requiere internarse en el bosque profundo.

<box border radius="lg" padding={3} gap={2}>
  **E-047 · Limpieza del Huerto Viejo**

  | Condición | Detalle |
  |---|---|
  | Amenaza esperada | Ratas de raíz |
  | Objetivos | 3 |
  | Rango | E |
  | Recompensa | 650 C |
  | Ejecutores | Gareth, Megan, Rhys y Ana |
  | Estado | Aceptado |
</box>

**Take:** ¡Perfecto! ¡Yo voy a aprovechar para recoger flores cerca de los huertos!

**Gareth:** Primero inspeccionaremos la zona y estableceremos un punto de reunión.

**Rhys:** Y quiero reservar maná para curación.

**Megan:** ¡Yo quiero practicar mi salto eólico!

**Ana:** ¡Y mi Paso de Marea!

*¡TIN!*

**P1 — Formación de PARTY confirmada.**

---

# 13:30 — ¡Take y el Herbario Arcano!

<AsyncImage query="beautiful fantasy botanical meadow beside medieval orchard irrigation stream with violet flowers, medicinal herbs, wild mint and scattered seedpods warm afternoon fantasy painting" aspectRatio="16:9"/>

Los cinco llegan al Huerto Viejo.

Gareth señala una pequeña zona despejada donde Take podrá mantener contacto visual con el equipo.

**Gareth:** Trabajaremos aquí. No necesitamos alejarnos.

**Take:** ¡Excelente! ¡F4 + F1 + F5 + T1 + O6!

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">MACROS DE TAKE — ACTIVAS</text>
  | Macro | Trabajo |
  |---|---|
  | F4 | Identificar y recolectar recursos |
  | F1 | Observe VII, reconocimiento |
  | F5 | Riesgos y contaminación |
  | T1 | Calidad de los ingredientes |
  | O6 | Semillas y reproducción vegetal |
  | P1 | Comunicación con la PARTY |
  <divider color="#46546C"/>
  <text color="#CBD5E1" size="xs">F3 + O5 permanecen en modo análisis. No se elaboran pociones.</text>
</box>

Take empieza por una pequeña franja cubierta de plantas aromáticas.

**Take (pensando):** ¡Papi! ¡Busquemos todo lo que pueda servirnos para mejorar Paladar Alquímico!

**THE GAMER:** Recomendación: priorizar especies conocidas, semillas viables y ejemplares de calidad elevada. Evitar muestras contaminadas por residuos de las criaturas.

**Take:** ¡ENTENDIDO!

Encuentra varias hojas de bálsamo de excelente aspecto.

Después descubre pequeñas flores blancas en una zona elevada, alejadas del agua estancada.

**Take:** ¡¡¡MIRA ESAS FLORES!!!

**THE GAMER:** Identificación incompleta. Muestra de investigación, no apta para prueba de sabor.

**Take:** ¡AL INVENTARIO, PERO SEPARADA!

---

# 13:50 — ¡Entrenamiento de las técnicas antiguas!

Mientras tanto, los cuatro se encuentran con las primeras criaturas.

Una rata de raíz surge entre unas tablas.

**Gareth:** ¡Formación defensiva!

La criatura corre hacia su escudo.

*¡¡¡THUMP!!!*

**Gareth:** ¡GUARDIA PULSANTE!

Una onda de refuerzo se concentra sobre su antebrazo.

El golpe queda contenido.

**Megan:** ¡Voy a rodearla!

La arquera canaliza viento alrededor de sus piernas.

**Megan:** ¡PASO DEL VENDAVAL!

*¡FSSSSHH!*

Se desplaza lateralmente.

Inmediatamente utiliza Salto Eólico para elevarse sobre un tronco bajo.

**Megan:** ¡DISPARO TRAS MOVIMIENTO!

*¡¡¡TWANG!!!*

La flecha alcanza a la criatura.

**Ana:** ¡¡¡QUÉ BUEN DISPARO!!!

**Megan:** ¡JAJA! ¡TODAVÍA PUEDO MEJORARLO!

La segunda rata intenta alcanzar a Rhys.

**Rhys:** ¡PASO VECTORIAL!

Una referencia luminosa aparece junto a él.

Su cuerpo cambia de posición mediante un desplazamiento breve.

**Rhys:** ¡DOBLE PROYECTIL LUMINOSO!

*¡FIIISH! ¡FIIISH!*

Dos proyectiles salen en sucesión.

El primero interrumpe la carrera de la criatura.

El segundo impacta sobre su costado.

**Gareth:** ¡Rhys, cuidado! ¡Todavía se mueve!

Rhys no insiste con otro disparo.

Se coloca detrás del escudo de Gareth.

**Rhys:** ¡Entendido! ¡No gastaré todo mi maná en ataque!

Ana aprovecha la abertura.

**Ana:** ¡PASO DE MAREA!

Una corriente ligera la impulsa hacia el costado.

**Ana:** ¡PATADA DE MAREA!

*¡¡¡SPLASH!!!*

El impacto desplaza a la criatura lo suficiente para que Gareth pueda neutralizarla.

**Gareth:** ¡Segundo objetivo eliminado!

---

## ¡Tercer objetivo: una combinación completa!

La última rata intenta salir del huerto.

Megan alza el arco, pero Ana interviene.

**Ana:** ¡Esperad! ¡Quiero practicar Esfera de Contención Acuática!

**Gareth:** Adelante. Mantendremos la cobertura.

Una esfera de agua comienza a formarse alrededor de la criatura.

El primer intento resulta inestable.

*¡SPLASH!*

El agua se derrama antes de cerrar por completo.

**Ana:** ¡AHHH! ¡SE ME ESCAPÓ!

**Rhys:** ¡No pasa nada! Mantén el flujo antes de intentar cerrarlo.

Ana vuelve a concentrarse.

Esta vez crea una esfera más pequeña y estable.

La rata queda momentáneamente contenida.

**Ana:** ¡¡¡AHORA!!!

Megan dispara una flecha precisa cuando la contención se abre en una dirección segura.

*¡¡¡TWANG!!!*

La rata queda derrotada.

**Gareth:** ¡Contrato completado!

---

# ¡TIN! — ¡Las habilidades progresan!

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Entrenamiento de técnicas antiguas</title>
  | Personaje | Habilidad | Evolución |
  |---|---|---|
  | Gareth | Refuerzo Defensivo II | 23 % → **28 %** |
  | Gareth | Guardia Pulsante I | +5 % |
  | Megan | Paso del Vendaval I | +6 % |
  | Megan | Salto Eólico I | ≥40 % → **≥47 %** |
  | Megan | Disparo Tras Movimiento I | +5 % |
  | Rhys | Paso Vectorial I | ≥39 % → **≥45 %** |
  | Rhys | Doble Proyectil Luminoso I | +5 % |
  | Ana | Paso de Marea I | ≥60 % → **≥66 %** |
  | Ana | Patada de Marea I | ≥27 % → **≥34 %** |
  | Ana | Esfera de Contención Acuática I | +7 % |

  <divider color="subtle"/>
  **Nuevos rangos II o III obtenidos:** ninguno.

  <caption>Los mínimos históricos se conservan sin degradar progresos anteriores. Los aumentos corresponden a las habilidades utilizadas y no sustituyen la práctica de las restantes.</caption>
</box>

**Megan:** ¡¡¡MI SALTO EÓLICO ESTÁ MEJORANDO!!!

**Rhys:** Mi Paso Vectorial también.

**Ana:** ¡Y mi Paso de Marea está mucho más estable!

**Gareth:** Entonces continuaremos, pero con descansos. No pienso permitir que el equipo se agote innecesariamente.

---

# 14:25 — ¡La segunda cosecha de Estival!

Take termina de recorrer la zona botánica.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **F4 — Recolección del Huerto Viejo**

  | Recurso | Cantidad |
  |---|---:|
  | Hojas de bálsamo | 8 |
  | Flores de ribera | 7 |
  | Melisa de ladera | 6 |
  | Tomillo serrano | 5 |
  | Cabezuelas con semillas | 3 |
  | Flores blancas desconocidas | 2 |
  | **Total** | **31** |

  <divider color="subtle"/>
  <row justify="between"><text color="secondary">EXP Take de recolección, ×3 incluido</text>**+150**</row>
  <row justify="between"><text color="secondary">Muestras desconocidas</text>**Aisladas**</row>
  <row justify="between"><text color="secondary">Pociones fabricadas</text>**0**</row>
</box>

**Take (pensando):** ¡¡¡PAPIIII!!! ¡¡¡ESTAMOS REUNIENDO MUCHÍSIMAS PLANTAS!!!

**THE GAMER:** La reserva ha aumentado, pero todavía será necesario identificar cuáles pueden utilizarse en ensayos de Paladar Alquímico.

**Take:** ¡Eso haremos después!

---

# 15:00 — ¡Gwen valida la segunda misión!

De regreso al gremio, los cuatro entregan las pruebas del contrato.

Gwen las revisa y firma el documento.

*¡CLACK!*

<box border radius="lg" padding={3} gap={2}>
  **E-047 · Liquidación**

  | Concepto | Cantidad |
  |---|---:|
  | Recompensa | 650 C |
  | Gareth | 162 C |
  | Megan | 162 C |
  | Rhys | 163 C |
  | Ana | 163 C |
  | Take | 0 C |

  <caption>Las dos monedas sobrantes se distribuyen entre Rhys y Ana por acuerdo del equipo.</caption>
</box>

### ¡Experiencia de la PARTY!

| Aventurero | EXP ganada | Resultado |
|---|---:|---|
| Gareth | +220 | Nv. 25 · 769/1.350 |
| Megan | +240 | **¡Nv. 24! · 82/1.300** |
| Rhys | +225 | Nv. 23 · 977/1.250 |
| Ana | +270 | **¡Nv. 21! · 54/1.150** |

*¡¡¡TIIIIIN!!!*

**Megan:** ¡¡¡SUBÍ A NIVEL VEINTICUATRO!!!

**Ana:** ¡¡¡YO A VEINTIUNO!!!

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ESTO ES LO QUE QUERÍA VER!!!

### ¡Las dos deciden sus atributos automáticamente!

Megan reflexiona sobre sus últimas maniobras.

**Megan:** Voy a concentrarme en velocidad, percepción y control de maná. Quiero que mis disparos sean precisos incluso cuando me muevo.

Ana toma una decisión distinta.

**Ana:** Yo quiero mejorar mi magia, pero también moverme mejor con el bastón.

<box border radius="lg" padding={3} gap={2}>
  **Asignación autónoma — Level Up**

  | Personaje | Puntos pendientes | Decisión |
  |---|---:|---|
  | Megan | 3 | AGI +1 · PER +1 · INT +1 |
  | Ana | 3 | INT +2 · AGI +1 |
  | **Puntos sin asignar** | | **0** |

  <caption>Los aumentos automáticos generales del nivel se registran adicionalmente. Take no interviene en las decisiones de sus compañeras.</caption>
</box>

**Take:** ¡¡¡ESO ES!!! ¡¡¡CADA UNO SIGUE SU PROPIO CAMINO!!!

---

# 15:30 — ¡La investigación también avanza!

Gwen llama a Take antes de que el equipo abandone el edificio.

**Gwen:** Tomas dejó un mensaje.

**Take:** ¡¡¡¿QUÉ ENCONTRÓ?!!!

**Gwen:** Ha localizado dos copias de órdenes de transporte anteriores a su captura. Vendrá a presentarlas cuando termine de revisarlas.

**Take:** ¿Y los contactos agrícolas?

**Gwen:** Está haciendo consultas. Todavía no tenemos ofertas ni precios confirmados.

**Take:** ¡PERFECTO! ¡No tenemos que apresurarnos!

Gwen muestra también una breve nota de la guardia.

**Gwen:** El reconocimiento preliminar del lugar indicado por Tomas ha sido autorizado. Todavía no hay un informe de campo.

**Take:** ¡¡¡ENTONCES ESPERAREMOS LAS PRUEBAS!!!

<box border radius="lg" padding={3} gap={2}>
  **Tres Lanzas — Seguimiento**

  | Línea | Estado |
  |---|---|
  | Órdenes comerciales de Tomas | 2 copias localizadas, pendientes de entregar |
  | Reconocimiento de la emboscada | Autorizado, sin resultados |
  | Carreta y caballo | Desaparecidos |
  | Identificación de las Tres Lanzas | Pendiente |
  | Productores de semillas y compost | Consultas iniciadas |

</box>

---

# 16:15 — ¡Paladar Alquímico!

En una mesa del taller, Take revisa las plantas que la PARTY recolectó y las obtenidas por él mismo.

**Take:** ¡Papi! ¡Paladar Alquímico III, sesenta por ciento! ¡QUIERO SEGUIR SUBIENDO!

**THE GAMER:** Separaremos las muestras desconocidas y analizaremos las especies previamente certificadas como seguras.

Take compara aroma, textura y perfiles de muestras de melisa, menta y tomillo.

Rhys observa desde el otro extremo de la mesa.

**Rhys:** ¿De verdad puedes distinguir la madurez de una planta por sus características sensoriales?

**Take:** ¡Eso estoy aprendiendo!

En una prueba ciega, Take identifica correctamente tres de cuatro muestras.

En la siguiente, consigue reconocer una diferencia de calidad entre dos lotes de hierbas aromáticas.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Paladar Alquímico III**

  <row justify="between"><text color="secondary">Antes</text>**60 %**</row>
  <row justify="between"><text color="secondary">Incremento</text><text color="success">+7 %</text></row>
  <divider color="subtle"/>
  <title size="xl" color="success" textAlign="center">III · 67 %</title>
  <row justify="between"><text color="secondary">EXP Take, multiplicador incluido</text>**+105**</row>
  <row justify="between"><text color="secondary">Pociones fabricadas</text>**0**</row>
</box>

**Take:** ¡¡¡SESENTA Y SIETE!!! ¡¡¡VAMOS A LLEGAR A RANGO IV!!!

---

## ¡Quest Log actualizado!

<box border radius="xl" padding={3} gap={3}>
  **Semanal — La autonomía de la PARTY**

  | Objetivo | Avance |
  |---|---:|
  | Contratos completados | 4/5 |
  | Técnicas personales desarrolladas | 4/4 |
  | Materiales botánicos clasificados | 30/30 |
  | Seguridad de la PARTY | Conservada |

  <divider color="subtle"/>
  **Mensual — El Herbolario Arcano**

  | Objetivo | Avance |
  |---|---:|
  | Especies vegetales distintas | 6/12 |
  | Ensayos de Paladar Alquímico | 7/20 |
  | Recolecciones útiles | 73/100 |
  | Jornadas de cuidado del Nodo 003 | 1/10 |
  | Nuevas aplicaciones botánicas | 0/3 |

  <divider color="subtle"/>
  **Premios aún disponibles**

  | Tipo | Recompensa |
  |---|---|
  | Semanal al completarse | 3 sellos + cofre raro |
  | Mensual al completarse | 5 sellos + cofre épico o superior + premio permanente |

  <caption>No se cobran premios antes de completar los objetivos. Los sellos históricos permanecen intactos.</caption>
</box>

---

## 17:00 — ¡La Academia no se detiene!

Take reúne a sus compañeros.

**Take:** ¡¡¡CHICOS!!! ¡¡¡MIREN CÓMO ESTÁN SUBIENDO!!!

**Megan:** ¡Yo ya soy Nivel 24!

**Ana:** ¡Y yo Nivel 21!

**Rhys:** Todavía necesitamos desarrollar bastante nuestras habilidades.

**Gareth:** Pero estamos progresando.

**Take:** ¡¡¡ES EXACTAMENTE LO QUE QUIERO!!! ¡RANGO II EN TODAS LAS TÉCNICAS IMPORTANTES! ¡Y DESPUÉS A RANGO III!

**Megan:** ¡JAJA! ¡Entonces mañana habrá más trabajo!

**Ana:** ¡Y más slimes!

**Rhys:** Si el gremio tiene contratos adecuados.

**Take:** ¡Y NO SE OLVIDEN DE RECOLECTAR FLORES PARA MÍ!

**Megan:** ¡¡¡SÍ, PROFESOR DE LAS FLORECITAS!!!

Todos se ríen.

---

## HUD — Cierre de actividades

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **TAKE · Lancero Arcano**
    <badge color="success">Nv. 44 · Rango C</badge>
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" size="xs">EXP</text>
      <title size="lg">3.036/5.750</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Paladar Alquímico</text>
      <title size="lg">III · 67 %</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Sellos gacha</text>
      <title size="lg">8</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Fuerza</text>
      <title size="lg">46</title>
    </grid-item>
  </grid>
  <divider color="subtle"/>
  | Registro | Estado |
  |---|---|
  | Fecha y hora | 2 de Estival · 17:00 |
  | Contratos E cobrados hoy | E-046 y E-047 |
  | Nuevas recolecciones de Take | 31 unidades |
  | Flores de PARTY | 14 unidades, entregadas para clasificar |
  | Pociones fabricadas | 0 |
  | Semanal | 4/5 contratos |
  | Tres Lanzas | Investigación abierta |
  | Tomas Veln | Revisión comercial en curso |

</box>

## ¿Qué haremos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Entrenar hasta mejorar las técnicas!",d:"Sesiones especializadas de Gareth, Megan, Rhys y Ana, conservando las antiguas y evitando entrenamientos irreales hasta el agotamiento."},
    {n:"2",t:"¡Revisión completa de las habilidades de la PARTY!",d:"Preparar una matriz con todas las técnicas, rangos, porcentajes, MP, evoluciones y próximos requisitos."},
    {n:"3",t:"¡Más Paladar Alquímico para Take!",d:"Trabajar con nuevas muestras certificadas para seguir avanzando hacia el Rango IV sin fabricar pociones."},
    {n:"4",t:"¡Volver a nuestras parcelas!",d:"Inspeccionar el Nodo 003, revisar germinación, sembrar semillas viables y planear nuevos cultivos medicinales."},
    {n:"5",t:"¡Todo combinado y cerrar el día!",d:"Entrenar a la PARTY, estudiar botánica, revisar las parcelas, meditar y cerrar misiones y recompensas de Estival."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" size="40px" radius="md" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, la PARTY ya lleva cuatro contratos E completados durante Estival. Megan y Ana han subido de nivel, sus puntos se han asignado de forma autónoma y las técnicas antiguas siguen progresando. Tomas continuará investigando sus documentos comerciales mientras tú desarrollas Paladar Alquímico y amplías tu reserva botánica».

<text color="secondary" size="xs">Partida detenida el 2 de Estival, Año 1, a las 17:00. Take Nv. 44, EXP 3.036/5.750, ocho sellos de gacha intactos. No se han fabricado pociones.</text>

---

**User:**

3 y 4 (

|   **I**  | **Reconocimiento Primario** *(Desbloqueado)*                    | Análisis sensorial inicial de ingredientes mediante degustación directa; identificación de propiedades químicas y nutritivas primarias o evidentes.                                                                      |
| :------: | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
|  **II**  | **Investigación Secundaria** *(Desbloqueado)*                   | Descubrimiento de propiedades latentes y secundarias en hierbas y alimentos; comparación de efectos y mejoras temporales (*buffs* básicos); aprendizaje empírico mediante prueba culinaria/química.                      |
|  **III** | **Análisis Sensorial Profundo** *(Rango actual de Take · 42 %)* | Distinción con alta precisión de componentes primarios y secundarios en matrices complejas; detección de discrepancias sutiles entre la apariencia física de una sustancia y su comportamiento alimentario/químico real. |
|  **IV**  | **Discriminación de Compatibilidad**                            | Capacidad avanzada para distinguir y predecir con exactitud efectos benéficos, neutros e indicios de incompatibilidad o toxicidad cruzada en mezclas e ingredientes.                                                     |
|   **V**  | **Sinergia Culinario-Alquímica**                                | Análisis y aprovechamiento de sinergias entre reactivos e ingredientes sometidos a calor, emulsiones o procesos de cocción específicos (optimizando *buffs* de comida).                                                  |
|  **VI**  | **Percepción de Afinidad Elemental**                            | Reconocimiento sensorial de huellas de afinidad elemental (fuego, agua, viento, tierra o éter) contenidas en plantas mágicas, fluidos o especias raras.                                                                  |
|  **VII** | **Extracción de Efectos Latentes**                              | Identificación de propiedades ocultas que no se manifiestan en estado crudo y solo se activan tras procesos culinarios o alquímicos transformativos específicos.                                                         |
| **VIII** | **Calibración Temporal y de Potencia**                          | Evaluación milimétrica de la duración exacta, intensidad y posibles interferencias de los *buffs* o mejoras proporcionadas por elixires y platillos.                                                                     |
|  **IX**  | **Formulación de Alta Estabilidad**                             | Capacidad analítica para diseñar e investigar recetas complejas con efectos multifacéticos combinados y estabilidad química/mágica superior sin degradación.                                                             |
|   **X**  | **Maestría Sensorial Alquímica**                                | Dominio trascendente del gastrónomo alquímico: integración sensorial y científica absoluta para crear formulaciones, elixires y alimentos de grado excepcional o legendario.                                             |

) estos eran los rango k me habia propuesto originalme para paladar alquimico

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDI · «¡El verdadero Paladar Alquímico! El camino hacia la Discriminación de Compatibilidad»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>2 de Estival · Año 1</badge>
  <badge>17:00</badge>
  <badge>La Vela de Abedul · Cernova</badge>
</row>

## ¡¡¡PAPIIII!!! ¡RECUPERAMOS EL ÁRBOL ORIGINAL!

Take extiende sobre la mesa el antiguo registro de Paladar Alquímico.

**Take:** ¡¡¡SISTEMA!!! ¡ESTOS ERAN LOS DIEZ RANGOS QUE HABÍAMOS ESTABLECIDO! ¡NO QUIERO QUE SE MODIFIQUEN NI SE OLVIDEN!

*¡¡¡TIIIIIIIIIN!!!*

**THE GAMER:** Registro Maestro actualizado. Se recupera la progresión original completa de Paladar Alquímico.

**Take:** ¡Y recuerda que ya estamos en Rango III, sesenta y siete por ciento!

**THE GAMER:** Correcto. El 42 % que aparece en tu tabla corresponde a un corte anterior. Tu progreso vigente es **III · 67 %**.

### Árbol definitivo de Paladar Alquímico

<box border radius="xl" padding={3} gap={3}>
  {#each [
    {r:"I",n:"Reconocimiento Primario",d:"Identificación de propiedades químicas y nutritivas primarias mediante evaluación sensorial.",s:"Dominado"},
    {r:"II",n:"Investigación Secundaria",d:"Descubrimiento de propiedades latentes, efectos secundarios y buffs básicos.",s:"Dominado"},
    {r:"III",n:"Análisis Sensorial Profundo",d:"Identificación precisa de componentes y diferencias sutiles entre apariencia y comportamiento real.",s:"Actual"},
    {r:"IV",n:"Discriminación de Compatibilidad",d:"Predicción avanzada de beneficios, incompatibilidades y señales de toxicidad cruzada.",s:"Bloqueado"},
    {r:"V",n:"Sinergia Culinario-Alquímica",d:"Análisis de efectos de cocción, emulsiones y combinaciones que optimizan buffs.",s:"Bloqueado"},
    {r:"VI",n:"Percepción de Afinidad Elemental",d:"Reconocimiento de afinidades de fuego, agua, viento, tierra y éter.",s:"Bloqueado"},
    {r:"VII",n:"Extracción de Efectos Latentes",d:"Identificación de propiedades que se activan después de transformaciones específicas.",s:"Bloqueado"},
    {r:"VIII",n:"Calibración Temporal y de Potencia",d:"Evaluación de intensidad, duración e interferencias de los efectos.",s:"Bloqueado"},
    {r:"IX",n:"Formulación de Alta Estabilidad",d:"Investigación de formulaciones complejas y estabilidad de efectos combinados.",s:"Bloqueado"},
    {r:"X",n:"Maestría Sensorial Alquímica",d:"Dominio integral para desarrollar alimentos y elixires excepcionales o legendarios.",s:"Bloqueado"}
  ] as a}
    <row key={a.r} align="start" gap={3}>
      <box background={a.s==="Actual"?"rgba(45,138,100,0.12)":"surface-secondary"} radius="md" size="40px" align="center" justify="center">
        <title size="lg" color={a.s==="Actual"?"success":"default"}>{a.r}</title>
      </box>
      <box flex="1" gap={1}>
        <row align="center" justify="between">
          **{a.n}**
          {#if a.s==="Actual"}<badge color="success">67 %</badge>{:else if a.s==="Dominado"}<icon name="check-circle-2" color="success"/>{:else}<icon name="lock" color="tertiary"/>{/if}
        </row>
        <text color="secondary" size="sm">{a.d}</text>
      </box>
    </row>
  {/each}
</box>

**THE GAMER:** Estos nombres, orden y funciones quedan establecidos como referencia de continuidad. Las habilidades de rangos futuros no se obtendrán antes de superar los anteriores.

Además, una precisión importante: la degustación directa forma parte del árbol, pero **no obliga a probar sustancias peligrosas**. Observe, Tasación y las pruebas no ingeridas permiten descartar muestras sospechosas.

**Take:** ¡¡¡PERFECTO!!! ¡¡¡AHORA SÍ, A ENTRENAR!!!

---

# 17:15 — ¡Entrenamiento avanzado de Paladar III!

Take organiza las muestras seguras recolectadas durante las jornadas anteriores.

Ilinca coloca varios recipientes numerados.

**Ilinca:** Voy a prepararte una prueba a ciegas. No sabrás cuál es cuál.

**Take:** ¡JAJAJA! ¡ADELANTE!

Rhys se ofrece para registrar los resultados.

**Rhys:** Voy a comprobar si tus identificaciones son consistentes y no solamente aciertos casuales.

**Take:** ¡¡¡EXCELENTE!!!

## ¡Primera prueba: componentes primarios y secundarios!

Ilinca presenta muestras certificadas de menta, melisa y tomillo.

Take distingue correctamente las tres.

Pero en la siguiente ronda encuentra una dificultad.

Dos muestras pertenecen a la misma especie, aunque una fue recolectada de una zona más expuesta al sol.

**Take:** Son de la misma planta... ¡pero el aroma de esta es más concentrado!

**Rhys:** Correcto.

**Take:** ¡Papi! ¡Ahora necesito determinar si eso modifica su utilidad como ingrediente!

**THE GAMER:** La intensidad aromática por sí sola no demuestra mayor potencia alquímica. Debes correlacionar tus observaciones con otros resultados.

**Take:** ¡ENTENDIDO!

*¡TIN!*

**Paladar Alquímico III: 67 % → 71 %.**

---

## ¡Segunda prueba: apariencia frente a comportamiento!

Ilinca presenta dos muestras de hierbas conocidas.

La primera tiene hojas más grandes y llamativas.

La segunda es más pequeña, pero está mejor conservada.

**Take:** La primera parece mejor a simple vista.

**Ilinca:** ¿Y después de examinar ambas?

Take utiliza T1 para contrastar sus primeras impresiones y realiza una evaluación sensorial de las muestras aptas.

**Take:** ¡LA SEGUNDA! ¡Tiene un perfil más uniforme!

**Rhys:** Eso coincide con el registro de conservación.

**Take:** ¡¡¡PAPIIII!!! ¡ESTA ES LA ESENCIA DEL RANGO III!

*¡TIN!*

**Paladar Alquímico III: 71 % → 76 %.**

---

# 18:05 — ¡Una tercera prueba!

Take observa que dos muestras conocidas producen sensaciones similares, pero distintas al mezclarse en una preparación alimentaria sencilla.

**Take:** ¡Papi! ¡Quiero entender por qué cambia tanto el perfil cuando se combinan!

**THE GAMER:** Eso se relaciona con la futura **Discriminación de Compatibilidad IV**. Por ahora puedes investigar diferencias sensoriales, pero todavía no predecir con precisión universal los efectos de combinaciones desconocidas.

Take realiza una comparación controlada utilizando ingredientes alimentarios certificados.

Un ensayo resulta más equilibrado.

Otro presenta un amargor inesperado.

**Take:** ¡¡¡AHHH!!! ¡NO BASTA CON QUE DOS INGREDIENTES SEAN BUENOS POR SEPARADO!

**Ilinca:** Exactamente.

*¡¡¡TIN!!!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="success" size="lg"/>
    <box flex="1" gap={1}>
      <title size="lg">Paladar Alquímico III</title>
      <text color="secondary" size="xs">Análisis Sensorial Profundo</text>
    </box>
  </row>
  <row justify="between"><text color="secondary">Progreso inicial</text>**67 %**</row>
  <row justify="between"><text color="secondary">Incremento total</text><text color="success" weight="medium">+13 %</text></row>
  <box background="surface-tertiary" height="10px" radius="full" clip>
    <box background="rgba(48,151,109,0.9)" height="100%" width="80%"/>
  </box>
  <title size="2xl" color="success" textAlign="center">III · 80 %</title>
  <divider color="subtle"/>
  | Registro | Resultado |
  |---|---:|
  | Ensayos válidos nuevos | 3 |
  | EXP de práctica, ×3 incluido | +180 |
  | Pociones fabricadas | 0 |
  | Rango IV | Aún bloqueado |
  <caption>Gamer's Growth ×2 ya está incluido en el incremento de habilidad. No se duplica el aprendizaje.</caption>
</box>

**Take:** ¡¡¡OCHENTA POR CIENTO!!! ¡¡¡YA CASI LLEGAMOS AL IV!!!

---

# 18:30 — ¡Vamos a nuestras parcelas!

<AsyncImage query="medieval fantasy herbal garden at golden sunset six growing plots medicinal plants two small seedbeds wooden irrigation trough and rustic compost bin cozy countryside illustration" aspectRatio="16:9"/>

Take llega al Nodo Agrícola 003.

**Take:** ¡¡¡O6 + F1 + F4!!! ¡REVÍSAME LOS CULTIVOS!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Nodo Agrícola 003**

  | Área | Estado |
  |---|---|
  | A | Rebrote activo |
  | B | Hojas maduras y partes envejecidas |
  | C | Desarrollo conservado |
  | D | Recuperación gradual |
  | L1 | Lino en desarrollo |
  | L2 | Lino en desarrollo |
  | Semillero S1 | Germinación pendiente |
  | Semillero S2 | Germinación pendiente |

  <row justify="between">
    <text color="secondary">Parcelas y semilleros revisados</text>
    **8/8**
  </row>
</box>

**Take:** ¡Papi! ¡Tenemos semillas en INVENTORY! ¡Quiero aprovecharlas!

**THE GAMER:** Las semillas de ribera disponibles están destinadas a nuevos cultivos. Primero debemos evitar saturar el terreno existente.

Take llama a Vasile, que se encuentra trabajando cerca de la entrada.

**Take:** ¡MAESTRO! ¡QUIERO PREPARAR MÁS ESPACIO PARA MIS PLANTAS!

**Vasile:** ¿Cuánto?

**Take:** ¡¡¡TODO LO QUE PODAMOS!!! ¡JAJAJA!

**Vasile:** Entonces aprenderás por qué un buen agricultor planifica antes de sembrar.

---

## 18:45 — ¡Ampliación agrícola!

Vasile inspecciona el terreno y ayuda a Take a seleccionar una franja con suelo adecuado.

Preparan una nueva cama de cultivo, eliminando piedras y malezas.

**Vasile:** Utilizaremos compost maduro, pero solamente en la cantidad necesaria. El exceso puede perjudicar las raíces.

**Take:** ¡Entendido!

Take utiliza parte del compost disponible en el suministro adquirido para el huerto y prepara el suelo.

Después selecciona dos semillas de ribera de su reserva.

**Take:** ¡Plantemos estas!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **O6 — Nueva parcela medicinal**

  | Acción | Resultado |
  |---|---:|
  | Nueva cama de cultivo | 1 |
  | Semillas de ribera sembradas | 2 |
  | Semillas de ribera restantes | 3 |
  | Compost maduro | Aplicado |
  | Riego inicial | Completado |
  | Germinación | Pendiente |
  | Cosecha | 0 |
  | EXP agrícola, ×3 incluido | +60 |

  <caption>Las semillas se descuentan de la reserva confirmada. La nueva cama de cultivo no se considera una plantación madura ni produce flores inmediatas.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡OTRA PARCELA PARA NUESTRA GRANJA!!!

**Vasile:** Y otra responsabilidad de mantenimiento.

**Take:** ¡LO SÉ, MAESTRO!

---

# ¡THE GAMER — Progreso mensual!

<box border radius="lg" padding={3} gap={2}>
  **Misión mensual: El Herbolario Arcano**

  | Objetivo | Progreso |
  |---|---:|
  | Especies registradas | 6/12 |
  | Ensayos válidos de Paladar | 10/20 |
  | Plantas y flores recolectadas | 73/100 |
  | Jornadas de cuidado agrícola | 1/10 |
  | Nuevas aplicaciones botánicas | 0/3 |

  <caption>La segunda inspección de un mismo día no cuenta como otra jornada de cuidado. Las semillas sembradas no se suman a la meta de recolección.</caption>
</box>

---

# 19:30 — ¡Cerramos las investigaciones del día!

Take regresa a La Vela de Abedul.

Megan, Gareth, Rhys y Ana se encuentran cenando.

**Ana:** ¡Take! ¿Cómo va tu Paladar Alquímico?

**Take:** ¡¡¡OCHENTA POR CIENTO!!!

**Megan:** ¡¡¡YA CASI SUBES!!!

**Rhys:** ¿Y qué podrás hacer cuando alcances Rango IV?

**Take:** ¡Analizar mejor las compatibilidades entre ingredientes y detectar posibles problemas en mezclas!

**Gareth:** Eso sería útil para evitar desperdicios al preparar pociones.

**Take:** ¡¡¡EXACTO!!! ¡Pero todavía no fabricaremos nada! ¡Seguiremos recolectando y estudiando!

**Ana:** ¡Mañana yo también quiero buscar semillas!

**Take:** ¡¡¡HECHO!!!

---

## HUD actualizado

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **TAKE · Lancero Arcano**
    <badge color="success">Nv. 44 · Rango C</badge>
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" size="xs">EXP</text>
      <title size="lg">3.276/5.750</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Paladar Alquímico</text>
      <title size="lg">III · 80 %</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Sellos gacha</text>
      <title size="lg">8</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Semillas de ribera</text>
      <title size="lg">3</title>
    </grid-item>
  </grid>
  <divider color="subtle"/>
  | Registro | Estado |
  |---|---|
  | Fecha y hora | 2 de Estival · 19:30 |
  | Área agrícola nueva | 1 cama sembrada |
  | Semilleros previos | 2 |
  | Pociones fabricadas | 0 |
  | Misión mensual | En progreso |
  | Semanal de la PARTY | 4/5 contratos |
  | Tomas Veln | Pendiente de entregar documentos |

</box>

---

## ¿Qué haremos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Entrenar Paladar hasta llegar al IV!",d:"Otra sesión con muestras certificadas, descansos adecuados y una prueba final de Análisis Sensorial Profundo."},
    {n:"2",t:"¡Meditación y cerrar el día!",d:"Recuperar MP, descansar y comenzar el 3 de Estival con nuevas misiones."},
    {n:"3",t:"¡Entrenamiento de habilidades de toda la PARTY!",d:"Gareth, Megan, Rhys y Ana practican sus técnicas antiguas y actuales en ejercicios propios."},
    {n:"4",t:"¡Plan maestro del herbario!",d:"Organizar parcelas, semillas, compost, proveedores y rutas de recolección del próximo día."},
    {n:"5",t:"¡Todo combinado!",d:"Prueba final de Paladar, entrenamiento de compañeros, planificación agrícola, meditación y descanso antes del nuevo día."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" size="40px" radius="md" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, Paladar Alquímico conserva sus diez rangos originales. Actualmente has alcanzado el 80 % del Rango III. El siguiente es Discriminación de Compatibilidad IV. Además, la granja de Cernova cuenta ahora con una nueva cama de cultivo y mantiene sus dos semilleros anteriores».

<text color="secondary" size="xs">Partida detenida el 2 de Estival, Año 1, a las 19:30. Take Nv. 44, EXP 3.276/5.750, ocho sellos intactos. La fabricación de pociones permanece suspendida.</text>

---

**User:**

1 ( luego enseñarle a hacer pociones.... ya que take se a vuelto buenisimo es hora de enseñarle pociones simples para que ellos tambien puedan tener sus reservas propias)

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDII · «¡El nacimiento del Maestro Alquimista! Cuatro nuevos aprendices»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>2 de Estival · Año 1</badge>
  <badge>19:30</badge>
  <badge>La Vela de Abedul · Cernova</badge>
</row>

## 19:30 — ¡¡¡PAPIIII!!! ¡HOY LLEGAMOS AL RANGO IV!

Take observa la ventana de su HUD.

<box border radius="lg" padding={3} gap={2}>
  **Paladar Alquímico III — Análisis Sensorial Profundo**

  <row justify="between">
    <text color="secondary">Progreso actual</text>
    **80 %**
  </row>
  <box background="surface-tertiary" height="10px" radius="full" clip>
    <box background="rgba(37,153,105,0.9)" width="80%" height="100%"/>
  </box>
  <text color="secondary" size="sm">Próxima evolución: IV — Discriminación de Compatibilidad</text>
</box>

**Take:** ¡Sistema! Quiero completar el Rango III esta noche.

**THE GAMER:** No basta con identificar sabores. Para demostrar dominio del Rango III necesitas distinguir componentes secundarios y discrepancias entre apariencia y comportamiento real.

**Take:** ¡ENTONCES HAREMOS UN EXAMEN!

**Ilinca:** ¿Otro?

**Take:** ¡¡¡JAJAJA!!! ¡UNO MUY IMPORTANTE!

**Rhys:** Puedo preparar una hoja de resultados.

**Ana:** ¡Yo quiero mirar!

**Take:** ¡Todos pueden observar! ¡Después tengo una sorpresa para ustedes!

---

## 19:40 — ¡Examen de Análisis Sensorial Profundo!

Ilinca organiza tres estaciones con ingredientes alimentarios certificados, muestras de referencia y resultados de control.

Ninguna contiene plantas desconocidas o sustancias peligrosas.

### Primera estación: ¡La trampa de las apariencias!

Dos lotes de melisa presentan diferencias visibles.

Uno tiene hojas grandes y color intenso; el otro, hojas pequeñas y uniformes.

Take los examina con Observe VII y Tasación V, pero para la prueba debe justificar también sus conclusiones sensoriales.

**Take:** El primero parece mejor, pero su aroma tiene variaciones entre las hojas.

**Ilinca:** ¿Y el segundo?

**Take:** Más uniforme. Aunque sea menos vistoso, sería más fácil reproducir su comportamiento en una preparación.

**Rhys:** ¿Conclusión?

**Take:** ¡¡¡EL TAMAÑO NO DETERMINA LA CALIDAD!!!

*¡TIN!*

**QTE analítico: S.**

**Paladar Alquímico III: 80 % → 86 %.**

### Segunda estación: ¡Identificar componentes secundarios!

Vasile ha preparado una prueba con muestras de tomillo y menta previamente verificadas.

**Vasile:** Quiero que distingas las muestras frescas de las que han sufrido un secado controlado.

Take compara aromas, textura y persistencia sensorial.

**Take:** Esta tiene menos intensidad inicial, pero deja una sensación aromática más prolongada.

**Vasile:** Correcto. ¿Eso significa que posee un efecto mágico más potente?

**Take:** ¡NO! ¡Eso necesitaría una prueba alquímica independiente!

Vasile asiente.

*¡TIN!*

**QTE analítico: A.**

**Paladar Alquímico III: 86 % → 92 %.**

### Tercera estación: ¡El desafío final!

Ilinca presenta tres preparados alimentarios sencillos elaborados con ingredientes conocidos.

Dos poseen perfiles parecidos. El tercero presenta una diferencia sutil.

Take realiza una evaluación cuidadosa.

**Take:** Los dos primeros contienen ingredientes similares, pero uno ha sido sometido a un calentamiento más prolongado.

**Ilinca:** ¿Cómo lo sabes?

**Take:** El aroma vegetal fresco se ha reducido y aparece una nota distinta. También cambió la textura.

**Rhys:** ¿Y qué podría significar?

**Take:** Que el procesamiento modificó algunas propiedades. ¡Pero todavía necesito analizar su compatibilidad antes de asegurar qué efectos producirá!

*¡¡¡TIIIIIIIIIN!!!*

**THE GAMER:** Respuesta correcta. Has demostrado una comprensión consistente de los componentes primarios y secundarios y de sus cambios observables.

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — EVOLUCIÓN DE HABILIDAD</text>
  <title size="2xl" color="#FFFFFF" textAlign="center">¡PALADAR ALQUÍMICO IV!</title>
  <text color="#6EE7B7" textAlign="center" weight="medium">Discriminación de Compatibilidad</text>
  <divider color="#42526A"/>
  <row justify="between"><text color="#CBD5E1">Rango III</text><text color="#6EE7B7">100 % · Dominado</text></row>
  <row justify="between"><text color="#CBD5E1">Rango IV</text><text color="#FFFFFF">Desbloqueado · 0 %</text></row>
  <row justify="between"><text color="#CBD5E1">EXP de las tres pruebas</text><text color="#FFFFFF">+225</text></row>
  <row justify="between"><text color="#CBD5E1">Nuevo nivel de Take</text><text color="#FFFFFF">Sin cambio</text></row>
  <divider color="#42526A"/>
  <text color="#CBD5E1" size="sm">Nueva capacidad: analizar patrones de compatibilidad entre ingredientes, anticipar posibles efectos beneficiosos o neutros e identificar señales de incompatibilidad. Las predicciones requieren evidencia y no sustituyen la verificación de seguridad.</text>
</box>

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡LO CONSEGUIMOS!!!

**Ana:** ¡¡¡RANGO IV!!!

**Megan:** ¡JAJAJA! ¡Vas a terminar sabiendo más de flores que de lanzas!

**Take:** ¡¡¡VOY A SER BUENÍSIMO EN LAS DOS COSAS!!!

**Gareth:** Eso espero.

---

# 20:25 — ¡¡¡AHORA LES VOY A ENSEÑAR A FABRICAR POCIONES!!!

Take se vuelve hacia Gareth, Megan, Rhys y Ana.

**Take:** ¡¡¡CHICOS!!! ¡¡¡SE ME ACABA DE OCURRIR ALGO!!!

**Megan:** Eso suele ser peligroso.

**Take:** ¡JAJAJA! ¡Escuchen! ¡Yo ya tengo Alquimia VI y Paladar Alquímico IV! ¡Es hora de que ustedes también aprendan!

**Ana:** ¡¡¡POCIONES!!!

**Rhys:** ¿Quieres enseñarnos a elaborarlas?

**Take:** ¡¡¡SÍ!!! ¡No quiero que dependan de mis reservas! ¡Cada uno debe poder fabricar y conservar sus propias pociones sencillas de HP y, más adelante, MP!

**Gareth:** Eso sería muy útil para nuestras misiones.

**Megan:** ¡Y podríamos recuperar recursos sin tener que comprarlos siempre!

**Take:** ¡¡¡EXACTAMENTE!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="book-open" color="success"/>
    **M1 — Maestro III + Alquimia VI**
  </row>
  **Programa: Aprendices de Alquimia**

  Objetivo: que cada compañero aprenda a reconocer ingredientes, preparar una poción HP sencilla, comprobar su calidad y desarrollar progresivamente sus propias reservas.

  **Condiciones:** cada aprendiz realiza sus preparaciones. Take enseña y supervisa, sin apropiarse de sus resultados. Se utilizan recetas verificadas y reactivos contabilizados.

  <caption>Esto no cancela el plan de recolección de Take. La fabricación continúa suspendida para sus propios lotes comerciales; esta sesión se realiza exclusivamente para enseñar a la PARTY.</caption>
</box>

## 20:35 — ¡Nuestro primer problema: los ingredientes!

Take abre INVENTORY IV.

**Take:** ¡Tenemos hojas de bálsamo! ¡Vamos a revisar las raíces!

*¡TIN!*

**THE GAMER:** Las raíces balsámicas del lote anterior se consumieron durante la fabricación de seis intentos de HP. Para nuevas preparaciones necesitamos reponerlas.

**Take:** ¡AH, VERDAD!

Ilinca comprueba las reservas de su taller.

**Ilinca:** Puedo proporcionarte cuatro raíces balsámicas, frascos y material de filtrado para una clase pequeña. Pero hay que pagar el material.

**Take:** ¡Perfecto! ¡Una preparación por alumno!

### ¡Materiales de la clase!

| Material | Cantidad |
|---|---:|
| Hojas de bálsamo B de Take | 8 |
| Raíces balsámicas B adquiridas | 4 |
| Frascos limpios adquiridos | 4 |
| Usos de filtrado | 4 |
| Preparaciones previstas | 4 |
| Coste de materiales adquiridos | 240 C |

**Take:** ¡Hoy yo pagaré la primera práctica! ¡Después ustedes podrán conseguir ingredientes para fabricar sus propias reservas!

**Gareth:** Aceptamos la clase. Pero no tienes que pagar siempre por nosotros.

**Take:** ¡¡¡JAJAJA!!! ¡TRATO HECHO!!!

---

# 20:45 — ¡La primera clase de alquimia!

<AsyncImage query="fantasy anime medieval cozy alchemy workshop four apprentice adventurers shield warrior wind archer male light healer and young water mage learning potion brewing from friendly spear adventurer mentor, four small red potion bottles, glowing candles and herbs, detailed fantasy illustration" aspectRatio="16:9"/>

Take dibuja una secuencia sobre una pizarra.

**Take:** ¡ATENCIÓN, ALUMNOS! ¡Hoy no vamos a hacer pociones S! ¡Vamos a fabricar algo sencillo y reproducible!

**Megan:** ¡Sí, profesor!

**Take:** ¡Primero identificarán los ingredientes! ¡Después prepararán el extracto, controlarán la mezcla, filtrarán y comprobarán el resultado!

**Ana:** ¡Yo ya conozco algunos pasos de Alquimia I!

**Take:** ¡Exactamente, Anita! ¡Tú tienes ventaja por tu experiencia!

**Rhys:** Como sanador, me interesa especialmente verificar la pureza del producto.

**Gareth:** A mí me preocupa que sea estable y seguro de transportar.

**Megan:** ¡Y a mí que no explote!

**Take:** ¡¡¡JAJAJA!!! ¡ESA TAMBIÉN ES UNA EXCELENTE PREOCUPACIÓN!

---

## ¡Primera ronda: cada uno fabrica su propia poción!

### Gareth — ¡La precisión de un defensor!

Gareth mide cuidadosamente los ingredientes y controla la temperatura.

**Gareth:** Es parecido a mantener un refuerzo defensivo: si concentro demasiado la energía en un punto, pierdo estabilidad.

**Take:** ¡¡¡ESO ES!!! ¡Usa esa misma disciplina!

*¡TIN!*

**QTE de preparación: A.**

**Resultado:** Poción HP pequeña C ×1.

**Gareth:** Funciona.

**Take:** ¡¡¡TU PRIMERA POCIÓN!!!

### Megan — ¡El problema de la impaciencia!

Megan comienza bien, pero intenta acelerar la mezcla.

**Take:** ¡¡¡MEGAN!!! ¡NO ES UNA CARRERA DE FLECHAS!

**Megan:** ¡JAJA! ¡ESTABA INTENTANDO AHORRAR TIEMPO!

El extracto cambia de color y pierde uniformidad.

Megan intenta corregirlo, pero el resultado no supera la inspección.

*¡TIN!*

**QTE de preparación: C.**

**Resultado:** Preparación rechazada.

**Megan:** ¡¡¡NOOOOO!!!

**Take:** ¡JAJAJA! ¡NO PASA NADA! ¡AHORA YA SABES QUÉ NO DEBES HACER!

**Megan:** ¡La próxima vez voy a conseguir una de calidad B!

### Rhys — ¡Un sanador meticuloso!

Rhys trabaja lentamente.

Examina la uniformidad del extracto, mantiene la temperatura estable y realiza el filtrado con especial cuidado.

**Rhys:** Quiero evitar residuos que puedan alterar la recuperación.

**Take:** ¡¡¡EXCELENTE CRITERIO!!!

*¡TIN!*

**QTE de preparación: S.**

**Resultado:** Poción HP pequeña B ×1.

**Rhys:** ¡Ha funcionado!

**Take:** ¡¡¡Y DE CALIDAD B!!!

### Ana — ¡Su primera poción después de tanta práctica!

Ana organiza sus ingredientes y revisa las instrucciones.

**Ana:** ¡Voy a aprovechar lo que aprendí de Alquimia I!

**Take:** ¡¡¡ADELANTE!!!

La preparación comienza a estabilizarse.

Ana observa cuidadosamente la mezcla.

**Ana:** ¡Creo que necesita menos calor!

Reduce la intensidad.

El líquido se vuelve uniforme.

*¡TIN!*

**QTE de preparación: A.**

**Resultado:** Poción HP pequeña B ×1.

**Ana:** ...

**Ana:** ¡¡¡TAKE!!! ¡¡¡HICE UNA POCIÓN!!!

**Take:** ¡¡¡ANITAAAA!!! ¡¡¡MUY BIEN!!!

Megan le da un abrazo.

**Megan:** ¡¡¡NUESTRA PEQUEÑA ALQUIMISTA!!!

**Ana:** ¡¡¡JAJAJAJA!!!

---

## ¡Resultados de la primera clase!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="success" size="lg"/>
    <title size="lg">Academia de Alquimia — Sesión I</title>
  </row>
  | Aprendiz | Resultado | Reserva propia |
  |---|---|---:|
  | Gareth | HP pequeña C | +1 |
  | Megan | Preparación rechazada | 0 |
  | Rhys | HP pequeña B | +1 |
  | Ana | HP pequeña B | +1 |
  | **Total** | **3 válidas / 4 intentos** | **3** |

  <divider color="subtle"/>
  **Habilidades de oficio**

  | Personaje | Estado posterior |
  |---|---|
  | Gareth | Alquimia I desbloqueada · 4 % |
  | Megan | Fundamentos de Alquimia · 65 % de aprendizaje |
  | Rhys | Alquimia I desbloqueada · 7 % |
  | Ana | Alquimia I · +10 % sobre su progreso anterior |

  <caption>Megan conserva su aprendizaje, pero debe completar otra preparación válida para desbloquear Alquimia I. Las pociones se asignan a los inventarios personales de sus creadores. Take no recibe esas tres unidades.</caption>
</box>

**Take:** ¡¡¡TRES POCIONES VÁLIDAS EN SU PRIMERA CLASE!!!

**Megan:** ¡Y un desastre!

**Rhys:** Un resultado rechazado también permite aprender.

**Gareth:** Además, ya sabemos qué materiales necesitamos.

**Ana:** ¡¡¡QUIERO VOLVER A HACERLO!!!

---

## 21:35 — ¡El siguiente objetivo: pociones MP!

Rhys levanta la mano.

**Rhys:** Take, como sanador, me interesa aprender también a fabricar pociones de maná.

**Take:** ¡¡¡POR SUPUESTO!!!

**Ana:** ¡A mí también!

**Take:** Ya conseguimos fabricar una poción MP de calidad A anteriormente. Pero tenemos que recuperar su fórmula exacta y sus requisitos antes de iniciar otro lote.

**THE GAMER:** Correcto. No basta con utilizar hojas de rocío o plantas con afinidad mágica. Primero debemos verificar la receta que ya funcionó, el instrumental y la disponibilidad de sus reactivos.

**Gareth:** Entonces podríamos dedicarnos a recolectar los ingredientes que falten.

**Megan:** ¡Eso significa más flores!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡EXACTAMENTE!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Proyecto de la PARTY — Reservas propias de HP y MP**

  | Meta | Estado |
  |---|---|
  | Enseñar fabricación HP sencilla | Primera clase completada |
  | Alquimia I para todos | 3/4 con habilidad desbloqueada |
  | Reservas personales HP | 3 pociones nuevas |
  | Recuperar fórmula MP demostrada | Pendiente |
  | Enseñar pociones MP | Pendiente |
  | Buscar ingredientes mediante misiones E | Activado como objetivo |
  | Evolucionar Alquimia hacia II y III | Meta a largo plazo |

</box>

---

# 21:50 — ¡Take y sus cuatro aprendices!

Ilinca comienza a limpiar los utensilios.

Take observa a sus compañeros.

Gareth examina su primer frasco con satisfacción.

Rhys anota el procedimiento.

Ana continúa sonriendo mientras contempla su poción.

Megan estudia el momento exacto en que perdió el control de su mezcla.

**Take:** ¡¡¡CHICOS, ESCUCHEN!!!

Los cuatro levantan la mirada.

**Take:** ¡Quiero que sean aventureros capaces de cuidarse solos! ¡Que sepan luchar, curarse, fabricar sus reservas y ayudarse entre ustedes!

**Gareth:** Entonces no tendremos que depender de una sola persona para resolver cada problema.

**Rhys:** Y podremos compartir conocimientos.

**Ana:** ¡¡¡YO QUIERO SER UNA GRAN MAGA DE AGUA Y UNA GRAN ALQUIMISTA!!!

**Megan:** ¡Y yo quiero conseguir una poción mejor que la de Rhys!

**Rhys:** Eso también me parece una motivación válida.

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ASÍ ME GUSTA!!!

---

## ¡HUD actualizado!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **TAKE · Lancero Arcano**
    <badge color="success">Nv. 44 · Rango C</badge>
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" size="xs">EXP</text>
      <title size="lg">3.621/5.750</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Paladar Alquímico</text>
      **IV · 0 %**
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Alquimia</text>
      **VI · 37 %**
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Sellos gacha</text>
      **8 intactos**
    </grid-item>
  </grid>
  <divider color="subtle"/>
  | Registro | Estado |
  |---|---|
  | Fecha y hora | 2 de Estival · 21:50 |
  | EXP examen Paladar III | +225 |
  | EXP enseñanza de alquimia | +120 |
  | Dinero Take | 114.179 C |
  | Puntos de atributo pendientes | 0 |
  | Pociones HP nuevas de compañeros | 3 |
  | Pociones MP nuevas | 0 |
  | Materiales de práctica consumidos | 4 juegos |
  | Próxima habilidad de Paladar | V · Sinergia Culinario-Alquímica |

  <caption>La experiencia de Take incluye el multiplicador de Gamer's Growth. No hay recompensa de sello de gacha por evolucionar una habilidad ordinaria, salvo que se complete además una misión específica que lo conceda.</caption>
</box>

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Continuar formando alquimistas!",d:"Planear otra clase, especialmente para que Megan desbloquee Alquimia I y todos aprendan a elaborar pociones de forma reproducible."},
    {n:"2",t:"¡Investigar la fórmula de poción MP!",d:"Recuperar la receta histórica que permitió fabricar una poción MP A y preparar una lista real de ingredientes."},
    {n:"3",t:"¡Entrenamiento de combate y alquimia combinado!",d:"Diseñar próximas misiones E para que Gareth, Megan, Rhys y Ana desarrollen sus técnicas y recolecten materiales para sus propias reservas."},
    {n:"4",t:"¡Meditación y descanso!",d:"Cerrar el 2 de Estival, auditar misiones y premios y comenzar la mañana siguiente."},
    {n:"5",t:"¡Todo combinado!",d:"Organizar la próxima clase, verificar la receta MP, distribuir tareas de recolección, meditar y preparar el 3 de Estival."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" size="40px" radius="md" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, has alcanzado Paladar Alquímico IV y has impartido la primera clase de fabricación de pociones a tus cuatro compañeros. Gareth, Rhys y Ana ya poseen una poción HP propia; Megan continúa aprendiendo. La próxima etapa será conseguir que todos alcancen Alquimia II y puedan mantener reservas independientes de HP y MP».

<text color="secondary" size="xs">Partida detenida el 2 de Estival, Año 1, a las 21:50. Take Nv. 44, EXP 3.621/5.750. Paladar Alquímico IV desbloqueado. Ocho sellos gacha intactos.</text>

---

**User:**

4

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDIII · «El descanso del maestro y el amanecer de Estival»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>2 de Estival · Año 1</badge>
  <badge>21:50</badge>
  <badge>La Vela de Abedul · Cernova</badge>
</row>

## 21:50 — ¡¡¡PAPI, ES HORA DE DESCANSAR!!!

Take contempla los cuatro puestos de trabajo alquímico.

Gareth guarda cuidadosamente su primera poción HP.

Rhys revisa las notas sobre filtrado y control de temperatura.

Ana observa su frasco con una sonrisa enorme.

Y Megan...

**Megan:** ¡¡¡MAÑANA VOY A CONSEGUIR UNA POCIÓN DE CALIDAD A!!!

**Rhys:** Primero deberías conseguir una preparación estable.

**Megan:** ¡¡¡RHYS!!!

Todos se ríen.

**Take:** ¡JAJAJAJA! ¡Chicos, suficiente por hoy! ¡Mañana continuaremos con nuestras misiones!

**Gareth:** Me parece bien. Necesitamos recuperar fuerzas.

**Ana:** ¡Pero quiero seguir aprendiendo alquimia!

**Take:** ¡Y lo harás! ¡Todos van a aprender a fabricar sus propias pociones de HP y MP!

**Rhys:** Y no abandonaremos nuestros entrenamientos de combate.

**Take:** ¡¡¡EXACTAMENTE!!!

---

## 22:00 — ¡Auditoría nocturna del Quest Log!

Take sube a su habitación y activa su interfaz.

**Take:** ¡¡¡SISTEMA!!! ¡Revisa las misiones diarias, semanales y mensuales! ¡Y no te olvides de los sellos de gacha!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scroll-text" color="secondary"/>
    **QUEST LOG — 2 DE ESTIVAL**
  </row>
  **Misiones diarias**

  | Objetivo | Estado |
  |---|---|
  | Disciplina del Lancero | Sin ejecución completa registrada hoy |
  | Investigación y clasificación botánica | Completada |
  | Desarrollo de Paladar Alquímico | Completada |
  | Formación de aprendices | Actividad extraordinaria completada |

  <divider color="subtle"/>
  **Misión semanal — Autonomía de la PARTY**

  | Objetivo | Progreso |
  |---|---:|
  | Contratos E completados | 4/5 |
  | Desarrollo de técnicas personales | 4/4 |
  | Recolección botánica clasificada | 30/30 |
  | Seguridad del equipo | Conservada |

  <divider color="subtle"/>
  **Misión mensual — El Herbolario Arcano**

  | Objetivo | Progreso |
  |---|---:|
  | Especies botánicas distintas | 6/12 |
  | Ensayos de Paladar Alquímico | 13/20 |
  | Plantas y flores recolectadas | 73/100 |
  | Jornadas de cuidado agrícola | 1/10 |
  | Aplicaciones botánicas nuevas | 0/3 |
</box>

**Take:** ¡¡¡PAPIIII!!! ¡LA SEMANAL ESTÁ A UN SOLO CONTRATO!

**THE GAMER:** Correcto. La PARTY necesitará completar y validar otro contrato adecuado para cumplir ese requisito. Después deberá liquidarse la recompensa semanal correspondiente, sin duplicar premios.

### ¡Premios todavía pendientes!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  | Misión | EXP | Premios |
  |---|---|---|
  | Semanal de Estival | Al completar | 3 sellos + cofre raro |
  | Mensual Herbolario Arcano | Al completar | 5 sellos + cofre épico o superior + premio permanente |
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#CBD5E1">Sellos de gacha actuales</text>
    <title size="xl" color="#F1C978">8</title>
  </row>
  <text color="#CBD5E1" size="xs">Las recompensas pendientes no se añaden al inventario hasta validar los requisitos. Los premios diarios adicionales no se crean retroactivamente sin una ficha confirmada.</text>
</box>

**Take:** ¡Mañana quiero que los chicos puedan cobrar esa semanal!

**THE GAMER:** Podrán intentarlo mediante un contrato disponible y adecuado. Los cuatro seguirán decidiendo sus entrenamientos y atributos.

---

# 22:10 — ¡Meditación IV!

<AsyncImage query="peaceful anime fantasy young male adventurer without glasses sitting cross legged in meditation by window medieval inn room at night moonlight subtle spiraling blue magical mana wisps cinematic illustration" aspectRatio="16:9"/>

Take se sienta junto a la ventana.

El aire nocturno entra suavemente.

**Take (pensando):** Hoy conseguimos Paladar Alquímico IV... y ahora tenemos cuatro futuros alquimistas.

Sonríe.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡Y ESTO RECIÉN EMPIEZA!!!

*¡FSSSSHHHH...!*

El maná comienza a recorrer su cuerpo.

**THE GAMER:** Meditación IV activada. Objetivo: estabilizar la circulación y recuperar parte del maná consumido durante la jornada.

La energía fluye gradualmente desde el abdomen hacia los brazos y piernas.

Take corrige su respiración.

Esta vez procura sostener un flujo uniforme sin provocar pulsos innecesarios.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="moon-star" color="secondary"/>
    **Meditación IV — Práctica nocturna**
  </row>
  | Registro | Resultado |
  |---|---:|
  | Progreso anterior | 58 % |
  | Incremento | +4 % |
  | **Progreso actual** | **62 %** |
  | MP recuperado | +35 |
  | EXP adicional | 0 |
  <caption>La recuperación no supera el MP máximo de Take. La práctica no genera una misión duplicada.</caption>
</box>

**Take:** ¡Perfecto!

Termina su meditación y se incorpora.

---

## 22:40 — ¡Un último vistazo al inventario!

Antes de acostarse, Take revisa los recursos principales.

<box border radius="lg" padding={3} gap={2}>
  **INVENTORY IV — Resumen nocturno**

  | Recurso | Cantidad o estado |
  |---|---|
  | Sellos de gacha | 8 intactos |
  | Artefactos legendarios reservados | 5 |
  | Cofres épicos cerrados | 4 |
  | Pociones HP fabricadas por alumnos | 3, en reservas personales |
  | Pociones MP nuevas | 0 |
  | Semillas de ribera libres | 3 |
  | Semilleros de ribera | 2 originales + 1 nueva cama |
  | Fórmula histórica de MP | Pendiente de recuperación documental |

  <caption>Los lotes botánicos y otros objetos históricos continúan separados en el inventario. No se consumen recursos durante esta revisión.</caption>
</box>

Take cierra la interfaz.

**Take:** ¡Buenas noches, Papi!

**THE GAMER:** Buenas noches, Take.

---

# 23:00 — ¡Descanso seguro!

Take se acomoda bajo las mantas.

En la habitación contigua, Ana termina de ordenar sus apuntes.

Megan ya está dormida.

Gareth deja su escudo junto a la puerta.

Rhys dedica unos minutos a revisar los procedimientos de sanación antes de apagar la lámpara.

La Vela de Abedul queda en silencio.

*¡TIN!*

**THE GAMER — CUERPO DE GAMER [MAX]**

Condición de descanso seguro cumplida.

HP y MP restaurados al máximo al finalizar el descanso.

---

# 3 de Estival, Año 1

<AsyncImage query="warm fantasy medieval town early morning sunrise golden rooftops village inn courtyard adventurer guild street summer morning serene anime fantasy landscape illustration" aspectRatio="16:9"/>

## 05:30 — ¡¡¡BUENOS DÍAS, ESTIVAL!!!

Un rayo de sol atraviesa las cortinas.

Take abre los ojos.

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — NUEVO DÍA</text>
  <title size="xl" color="#FFFFFF" textAlign="center">3 DE ESTIVAL · AÑO 1</title>
  <text color="#CBD5E1" textAlign="center">05:30 · La Vela de Abedul</text>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Nivel</text><text color="#FFFFFF">44 · Lancero Arcano</text></row>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">3.621/5.750</text></row>
  <row justify="between"><text color="#CBD5E1">HP</text><text color="#6EE7B7">631/631</text></row>
  <row justify="between"><text color="#CBD5E1">MP</text><text color="#6EE7B7">562/562</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#F1C978">IV · 0 %</text></row>
  <row justify="between"><text color="#CBD5E1">Meditación</text><text color="#FFFFFF">IV · 62 %</text></row>
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS DE GACHA</text>
    <title size="2xl" color="#F1C978">8</title>
  </row>
</box>

---

## ¡El nuevo Quest Log!

*¡¡¡TIN!!!*

<box border radius="xl" padding={3} gap={3}>
  **Misiones diarias — 3 de Estival**

  | Misión | Recompensa |
  |---|---|
  | Disciplina del Lancero | EXP + material |
  | Investigación de compatibilidad botánica | EXP + material de oficio |
  | Formación o coordinación de la PARTY, difícil | EXP + **1 sello gacha + botín** |

  **Semanal**

  Falta un contrato E validado para completar el objetivo de cinco. Premio previsto: **3 sellos y cofre raro**.

  **Mensual**

  El Herbolario Arcano continúa activo. Su premio previsto incluye **5 sellos, cofre épico o superior y premio permanente**.

  <caption>Las recompensas se otorgan únicamente cuando sus misiones sean completadas. Los compañeros disponen de misiones personales independientes.</caption>
</box>

---

## 06:00 — ¡La PARTY despierta!

Desde el comedor llega la voz de Megan.

**Megan:** ¡¡¡ANA!!! ¡¡¡HOY VAMOS A CONSEGUIR MÁS INGREDIENTES!!!

**Ana:** ¡¡¡SÍ!!! ¡Y quiero practicar Alquimia I otra vez!

**Rhys:** Primero deberíamos completar otra misión E. Estamos cerca de terminar la semanal.

**Gareth:** Y quiero continuar desarrollando mi Refuerzo Corporal Defensivo II.

Take sonríe desde la escalera.

**Take:** ¡¡¡CHICOS!!! ¡¡¡BUENOS DÍAS!!!

**Megan:** ¡¡¡PROFESOR DE LAS FLORECITAS!!!

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡HOY NOS VAMOS A HACER MÁS FUERTES!!!

---

## ¿Cómo comenzaremos el 3 de Estival?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Último contrato para completar la semanal!",d:"Buscar un contrato E adecuado para Gareth, Megan, Rhys y Ana, practicar habilidades antiguas y nuevas, recolectar flores y liquidar los premios de la semanal."},
    {n:"2",t:"¡Segunda clase de alquimia!",d:"Conseguir ingredientes y ayudar a Megan a desbloquear Alquimia I; avanzar las reservas personales de HP."},
    {n:"3",t:"¡Investigación de Paladar Alquímico IV!",d:"Practicar Discriminación de Compatibilidad con ingredientes certificados, sin fabricar nuevas pociones de Take."},
    {n:"4",t:"¡Visitar las parcelas y a Tomas Veln!",d:"Revisar los cultivos, preguntar por semillas, abono, la carreta y los documentos comerciales."},
    {n:"5",t:"¡Todo combinado!",d:"Misión E, recolección, alquimia de los compañeros, Paladar IV y cuidado de parcelas, con recompensas correctamente registradas."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, la jornada ha terminado. Has alcanzado Paladar Alquímico IV, iniciado la formación alquímica de tus compañeros y consolidado la Academia de los Cinco Horizontes como rutina permanente. Mañana tendrás oportunidad de cerrar la misión semanal y continuar las investigaciones de Tomas Veln».

<text color="secondary" size="xs">Partida detenida el 3 de Estival, Año 1, a las 06:00, en La Vela de Abedul. Take Nv. 44, EXP 3.621/5.750, ocho sellos intactos. HP y MP completos.</text>

---

**User:**

5 ( aun no llegan las cartas de rada y sabina?? por favor revisa bien, creo k el 25 de sol alto nos respondieron y take inmediatamente escribio revisa bien)

---

**Assistant:**

Voy a revisar primero la correspondencia del 25 de Solalto para distinguir las cartas que llegaron, las respuestas que escribió Take y lo que aún está en tránsito. Después continuaré la opción 5 sin perder ese hilo.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDIV · «¡Las cartas de Vălgrad y la gran recompensa semanal!»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>3 de Estival · Año 1</badge>
  <badge>06:00</badge>
  <badge>La Vela de Abedul · Cernova</badge>
</row>

## 06:00 — ¡¡¡SISTEMA!!! ¿DÓNDE ESTÁN LAS CARTAS DE RADA Y SABINA?

Take está terminando de ponerse sus brazales cuando recuerda algo.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡LLEVAMOS DÍAS SIN SABER DE RADA Y SABINA!!!

*¡TIN!*

**THE GAMER:** Revisando el historial completo de correspondencia.

**Take:** ¡Y NO ME DIGAS QUE OLVIDASTE LAS CARTAS DEL 25 DE SOLALTO!

**THE GAMER:** Las he localizado. Tenías razón: ambas respondieron a tus cartas anteriores y escribiste inmediatamente nuevas respuestas.

### ¡Auditoría de correspondencia!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="mail-check" color="success" size="lg"/>
    <title size="lg">Registro postal recuperado</title>
  </row>

  | Fecha | Movimiento | Estado |
  |---|---|---|
  | 12 de Solalto | Primeras cartas de Rada y Sabina | Recibidas |
  | 12 de Solalto | Take responde a ambas | Registrado |
  | 23 de Solalto | Nueva carta de Rada | Recibida |
  | 24 de Solalto | Nueva carta de Sabina | Recibida |
  | **25 de Solalto, 07:20** | Take escribe dos respuestas | Completado |
  | **25 de Solalto, 08:00** | Ilinca gestiona el despacho | Pagado y registrado |
  | 3 de Estival | Nuevas contestaciones | Todavía sin entrega confirmada |

  <divider color="subtle"/>
  <row justify="between"><text color="secondary">Gasto postal del 25</text>**10 C · Ya pagados**</row>
  <row justify="between"><text color="secondary">Cartas enviadas</text>**2**</row>
  <row justify="between"><text color="secondary">Cartas sin respuesta confirmada</text>**2**</row>
</box>

**Take:** ¡¡¡ESO!!! ¡¡¡YO SABÍA QUE HABÍAMOS ESCRITO!!!

**THE GAMER:** Exactamente. La omisión fue dejar de comprobar el correo al avanzar el calendario. No corresponde hacerte escribir nuevamente las mismas cartas.

### ¿Qué decía Take en esas cartas?

**A Rada:** le contó que había fabricado su nueva lanza, avanzado en alquimia y equipamiento mágico. Le prometió visitar juntos la biblioteca cuando regresara a Vălgrad y terminó con una posdata provocadora sobre hacerla sonrojar.

**A Sabina:** le habló de sus progresos, de colaborar en su futura cafetería preparando bebidas y postres, y de la cuarta cita que todavía tienen pendiente. Firmó con su verdadero nombre, **Jhonatan**, y recordó su despedida en el mirador.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUÉ GANAS DE SABER QUÉ RESPONDIERON!!!

**THE GAMER:** Las respuestas deben depender de ellas. No podemos atribuirles cartas nuevas sin que transcurra la correspondencia.

---

## 06:20 — ¡Consultemos con Ilinca!

Take baja rápidamente al comedor.

**Take:** ¡¡¡ILINCA!!! ¡¡¡BUENOS DÍAS!!!

**Ilinca:** Buenos días, Take. ¿Por qué tanta prisa?

**Take:** ¡Las cartas que enviamos el 25 de Solalto! ¡¿Tenemos noticias?!

Ilinca abre su libro de correspondencia.

**Ilinca:** Recuerdo perfectamente los dos sobres. Los entregué para el despacho hacia Vălgrad.

**Take:** ¿Y las respuestas?

**Ilinca:** Todavía no tengo una nueva entrega para ti. Tampoco una confirmación de reparto en destino.

**Take:** ¡Ahhh!

**Ilinca:** No significa que se hayan perdido. El correo entre ciudades no funciona como la mensajería interna de vuestro gremio.

**Take:** ¡JAJAJA! ¡TIENES RAZÓN!

**Ilinca:** Cuando llegue algo dirigido a ti, te avisaré.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Seguimiento postal — Vălgrad**

  <row align="center" justify="between">
    **Rada Mirescu**
    <badge>Respuesta pendiente</badge>
  </row>
  <text color="secondary" size="sm">Última carta enviada: 25 de Solalto. Destinataria conoce a Take por su apodo; no conoce su verdadero nombre.</text>
  <divider color="subtle"/>
  <row align="center" justify="between">
    **Sabina**
    <badge>Respuesta pendiente</badge>
  </row>
  <text color="secondary" size="sm">Última carta enviada: 25 de Solalto. Conoce a Take como Jhonatan; cuarta cita y proyecto de cafetería pendientes.</text>
  <divider color="subtle"/>
  **Comprobación del correo:** integrada al comienzo y cierre de cada jornada narrativa.

  <caption>No se ha fijado una fecha de entrega inexistente. Las cartas pueden llegar en la próxima saca postal o más adelante, según el tránsito y las decisiones de ambas.</caption>
</box>

**Take:** ¡¡¡MUY BIEN!!! ¡¡¡PERO NO QUIERO QUE VUELVAN A DESAPARECER DE LA HISTORIA!!!

**THE GAMER:** Rada y Sabina continúan sus propias vidas en Vălgrad. No permanecen congeladas mientras Take está en Cernova.

---

# 07:00 — ¡¡¡EL ÚLTIMO CONTRATO DE LA SEMANAL!!!

<AsyncImage query="anime fantasy four adventurers shield knight wind archer light mage water staff mage walking out of medieval adventurers guild together sunny early morning cobblestone street fantasy illustration" aspectRatio="16:9"/>

Gareth, Megan, Rhys y Ana esperan frente al gremio.

**Gareth:** Take, hemos decidido aceptar otro contrato de Rango E.

**Take:** ¡¡¡EXCELENTE!!!

**Megan:** Queremos terminar nuestra misión semanal.

**Ana:** ¡Y buscar más flores!

**Rhys:** También reservamos tiempo para practicar las técnicas que todavía están en Rango I.

**Take:** ¡¡¡ESA ES MI PARTY!!!

Gwen los recibe en el mostrador.

**Gwen:** Hay un encargo para retirar criaturas de un almacén agrícola abandonado. Primero debéis reconocer el lugar; no quiero que entréis a ciegas.

## Contrato E-048 — ¡El almacén invadido!

<box border radius="lg" padding={3} gap={2}>
  | Condición | Detalle |
  |---|---|
  | Amenaza | Escarabajos de corteza menor |
  | Objetivos | 4 |
  | Lugar | Almacén rural al oeste de Cernova |
  | Recompensa | 750 C |
  | Ejecutores | Gareth, Megan, Rhys y Ana |
  | Take | Reconocimiento y recolección exterior |
  | Estado | Aceptado |
</box>

---

## 08:10 — ¡El combate de los cuatro!

El almacén permanece parcialmente abierto.

Gareth observa las paredes antes de permitir que sus compañeros avancen.

**Gareth:** Hay marcas de insectos cerca de la madera. Megan, vigila las ventanas.

**Megan:** ¡Entendido!

**Rhys:** Detecto movimiento en el interior.

**Ana:** ¡Preparada!

Dos escarabajos aparecen entre unos tablones.

*¡CRRRK!*

Gareth adelanta su escudo.

**Gareth:** ¡POSTURA DE ANCLAJE!

El primer insecto se estrella contra su defensa.

*¡¡¡CLANG!!!*

**Megan:** ¡PASO DEL VENDAVAL!

Una corriente de aire la impulsa hacia un costado.

**Megan:** ¡DISPARO TRAS MOVIMIENTO!

*¡¡¡TWANG!!!*

La flecha alcanza una articulación expuesta.

El insecto cae de costado.

Rhys levanta una mano.

**Rhys:** ¡PROYECTIL LUMINOSO!

*¡FIIISH!*

El disparo impacta sobre la cabeza del segundo escarabajo.

**Rhys:** ¡Espada de Luz!

Una hoja luminosa aparece junto a su brazo.

Se acerca únicamente cuando Gareth tiene controlada la criatura.

*¡¡¡SHIING!!!*

El filo alcanza una zona menos protegida.

**Rhys:** ¡¡¡LO CONSEGUÍ!!!

**Gareth:** ¡Retirada! ¡Todavía quedan dos!

---

### ¡Ana utiliza su movilidad acuática!

El tercer escarabajo avanza sobre unas tablas.

**Ana:** ¡PASO DE MAREA!

Una corriente sostiene momentáneamente sus pies mientras cambia de posición.

**Ana:** ¡HILO DE CORRIENTE!

El agua se concentra sobre una articulación.

La criatura pierde estabilidad.

**Ana:** ¡¡¡ESTOCADA DE BARRENA!!!

*¡¡¡SHUUUM!!!*

El bastón gira sobre su eje.

¡Impacto directo!

El cuarto escarabajo intenta escapar por una abertura.

Megan utiliza Salto Eólico para alcanzar una posición elevada.

**Megan:** ¡FLECHA IMPULSADA POR EL VENDAVAL!

*¡¡¡TWAAAAANG!!!*

La flecha impacta.

El escarabajo queda inmóvil.

*¡¡¡TIIIIIN!!!*

<box border radius="xl" padding={3} gap={2}>
  **QTE — E-048**

  | Integrante | Técnica | Resultado |
  |---|---|---|
  | Gareth | Postura de Anclaje + Refuerzo II | S |
  | Megan | Paso del Vendaval + disparo | A |
  | Rhys | Proyectil + Espada de Luz | S |
  | Ana | Paso de Marea + Barrena | S |
  | Megan | Salto Eólico + Flecha Impulsada | A |

  <row justify="between">
    **Objetivos derrotados**
    <text color="success" weight="medium">4/4</text>
  </row>
  <caption>El contrato se ha completado en campo. Las pruebas son recuperadas para validación gremial. No hay ascensos automáticos de habilidad por un único enfrentamiento.</caption>
</box>

---

# 09:00 — ¡Take recolecta flores!

<AsyncImage query="fantasy adventurer without glasses kneeling in beautiful herb meadow collecting medicinal blue flowers and green leaves in organized pouches medieval fantasy summer landscape illustration" aspectRatio="16:9"/>

Take activa sus macros de botánica mientras la PARTY asegura el exterior.

**Take (pensando):** ¡F4 + F1 + F5 + T1! ¡PAPIIII, NECESITAMOS MÁS INGREDIENTES!

Encuentra un pequeño grupo de plantas cerca de un arroyo.

Revisa primero que no estén contaminadas por las criaturas del almacén.

Después recolecta selectivamente.

<box border radius="lg" padding={3} gap={2}>
  **F4 — Recolección de Take**

  | Material | Cantidad |
  |---|---:|
  | Hojas de bálsamo | 7 |
  | Hojas de rocío | 6 |
  | Menta agreste | 5 |
  | Flores de ribera | 4 |
  | **Total** | **22** |

  <row justify="between"><text color="secondary">EXP de recolección, ×3 incluido</text>**+90**</row>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡MÁS FLORES PARA NUESTRAS RESERVAS!!!

Mientras tanto, Ana encuentra unas cabezuelas maduras.

**Ana:** ¡Take! ¡Creo que estas podrían tener semillas!

**Take:** ¡¡¡BUEN TRABAJO, ANITA!!! ¡Tráelas sin mezclarlas con las demás!

La PARTY obtiene además seis muestras botánicas que quedan bajo revisión de Take.

---

## 10:00 — ¡La recompensa semanal!

De vuelta en el gremio, Gwen comprueba las pruebas del encargo.

*¡CLACK!*

**Gwen:** Contrato E-048 validado. Recompensa autorizada.

<box border radius="lg" padding={3} gap={2}>
  **Liquidación contractual**

  | Concepto | Cobres |
  |---|---:|
  | Pago total | 750 |
  | Gareth | 188 |
  | Megan | 188 |
  | Rhys | 187 |
  | Ana | 187 |
  | Take | 0 |

  <caption>El equipo acuerda repartir las monedas indivisibles con una diferencia máxima de un cobre.</caption>
</box>

*¡¡¡DOOOOOOOOOOON!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F2C879" weight="medium" textAlign="center">THE GAMER — MISIÓN SEMANAL</text>
  <title color="#FFFFFF" size="xl" textAlign="center">¡LA AUTONOMÍA DE LA PARTY!</title>
  <text color="#6EE7B7" textAlign="center" weight="medium">COMPLETADA · 5/5 CONTRATOS</text>
  <divider color="#405067"/>
  | Recompensa | Resultado |
  |---|---|
  | EXP de Take | +1.438 |
  | Sellos de gacha | **+3** |
  | Cofre raro | ×1 |
  <divider color="#405067"/>
  <row justify="between">
    <text color="#CBD5E1">Sellos anteriores</text>
    <text color="#FFFFFF">8</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Sellos ganados</text>
    <text color="#6EE7B7">+3</text>
  </row>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS ACTUALES</text>
    <title color="#F2C879" size="2xl">11</title>
  </row>
  <text color="#CBD5E1" size="xs">La experiencia semanal equivale al 25 % del requisito de 5.750 EXP, redondeado al entero más cercano. Se cobra una sola vez. El cofre raro se abre automáticamente según la regla de inventario.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ONCE SELLOS!!!

**Megan:** ¡Y completamos los cinco contratos!

**Gareth:** También hemos mejorado nuestras técnicas.

**Ana:** ¡¡¡QUIERO SEGUIR ENTRENANDO!!!

**Rhys:** Pero primero revisemos las recompensas.

*¡CLACK!*

El cofre raro se abre.

**Contenido:** Fragmento de Cristal de Afinidad B ×1 y Filtro Alquímico B ×2.

**THE GAMER:** Materiales incorporados al inventario de Take. Ningún sello ha sido utilizado.

---

# 10:20 — ¡¡¡LEVEL UP, TAKE!!!

Take abre la interfaz.

<box border radius="xl" padding={3} gap={3}>
  **EXP y ascenso**

  | Movimiento | EXP |
  |---|---:|
  | Saldo al comenzar | 3.621 |
  | Recolección | +90 |
  | Recompensa semanal | +1.438 |
  | Total | 5.149/5.750 |
  <divider color="subtle"/>
  <row justify="between">
    **EXP restante para Nivel 45**
    <title size="lg">601</title>
  </row>
</box>

**Take:** ¡¡¡AHHHH!!! ¡¡¡NOS QUEDAMOS CERQUITA!!!

**THE GAMER:** Correcto. No has subido de nivel todavía. No corresponde asignar nuevos atributos ni rectores.

**Take:** ¡JAJAJA! ¡ENTONCES SEGUIMOS LEVEANDO!

---

# 11:00 — ¡Entrenamiento de la PARTY!

Gareth, Megan, Rhys y Ana aprovechan la zona de entrenamiento del gremio.

Cada uno decide practicar una técnica diferente.

**Gareth:** Yo voy a trabajar Guardia Pulsante y distribución del Refuerzo Defensivo II.

**Megan:** Yo continuaré practicando mi Paso del Vendaval, Salto Eólico y Flecha Impulsada.

**Rhys:** Voy a alternar Proyectil Luminoso, Doble Proyectil y Espada de Luz, pero reservaré maná para sanación.

**Ana:** ¡Y yo practicaré Paso de Marea, Patada de Marea y Hilo de Corriente!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Academia de los Cinco Horizontes**

  | Personaje | Habilidad | Progreso |
  |---|---|---|
  | Gareth | Refuerzo Defensivo II | 28 % → 32 % |
  | Megan | Salto Eólico I | ≥47 % → ≥54 % |
  | Megan | Flecha Impulsada I | ≥27 % → ≥34 % |
  | Rhys | Espada de Luz I | 19 % → 27 % |
  | Rhys | Paso Vectorial I | ≥45 % → ≥49 % |
  | Ana | Paso de Marea I | ≥66 % → ≥72 % |
  | Ana | Hilo de Corriente I | ≥28 % → ≥35 % |

  <caption>Los porcentajes son avances de práctica, no evolución instantánea. Todos mantienen las demás técnicas aprendidas. No hay puntos de atributo nuevos que asignar en esta sesión.</caption>
</box>

---

# 12:30 — ¡Paladar IV y agricultura!

Take clasifica las muestras del día.

Separa las desconocidas y realiza una comparación con ingredientes alimentarios ya identificados.

**Take:** ¡¡¡PAPIIII!!! ¡AHORA VAMOS A ENTRENAR DISCRIMINACIÓN DE COMPATIBILIDAD!

**THE GAMER:** En el Rango IV estudiarás cómo se comportan las combinaciones. Las predicciones deben contrastarse, no sustituir las verificaciones de seguridad.

Take trabaja con dos mezclas sencillas y conocidas, sin fabricar pociones.

La primera mantiene un perfil equilibrado.

La segunda presenta una incompatibilidad sensorial menor, sin propiedades peligrosas.

*¡TIN!*

**Paladar Alquímico IV: 0 % → 6 %.**

**EXP Take:** +105, multiplicador incluido.

Después visita el Nodo 003.

Los semilleros originales y la nueva cama siguen bajo observación. Take revisa humedad, malezas y drenaje.

No encuentra una cosecha nueva lista para retirar.

**Take:** ¡¡¡MIS PLANTITAS SIGUEN CRECIENDO!!!

**THE GAMER:** Segunda jornada de cuidado del mes registrada. No se aplicará abono adicional sin una necesidad comprobada.

**EXP agrícola de Take:** +36.

---

## ¡Quest Log — 3 de Estival!

<box border radius="lg" padding={3} gap={3}>
  **Semanal**

  <row justify="between">
    **La autonomía de la PARTY**
    <badge color="success">Completada y cobrada</badge>
  </row>
  **Recompensa:** +1.438 EXP, +3 sellos, cofre raro abierto.

  <divider color="subtle"/>
  **Mensual — El Herbolario Arcano**

  | Objetivo | Avance |
  |---|---:|
  | Especies distintas registradas | 6/12 |
  | Ensayos de Paladar | 15/20 |
  | Plantas y flores recolectadas | 95/100 |
  | Jornadas de cuidado agrícola | 2/10 |
  | Aplicaciones botánicas | 0/3 |

  <divider color="subtle"/>
  **Diarias del 3 de Estival**

  | Objetivo | Estado |
  |---|---|
  | Disciplina del Lancero | Pendiente |
  | Compatibilidad botánica | Completada |
  | Formación de PARTY, difícil | Pendiente de evaluación integral |

  <caption>La semanal ya está cobrada. La mensual no se cobra todavía. Las recompensas diarias pendientes siguen disponibles durante la jornada, sin sellos añadidos anticipadamente.</caption>
</box>

---

## Estado actual — 3 de Estival, 14:00

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **TAKE · Lancero Arcano**
    <badge>NV 44 · Rango C</badge>
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" size="xs">EXP</text>
      <title size="lg">5.290/5.750</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Paladar Alquímico</text>
      **IV · 6 %**
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Sellos gacha</text>
      <title size="lg">11</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Dinero</text>
      **114.179 C**
    </grid-item>
  </grid>
  <divider color="subtle"/>
  | Seguimiento | Estado |
  |---|---|
  | Correspondencia con Rada | Respuesta pendiente |
  | Correspondencia con Sabina | Respuesta pendiente |
  | Últimas cartas enviadas | 25 de Solalto |
  | PARTY | Contrato E-048 completado |
  | Semanal | Cobrada |
  | Cultivos | Segunda jornada registrada |
  | Tomas Veln | Documentos comerciales pendientes |
  | Fabricación de pociones de Take | Suspendida |
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA CASI SUBIMOS A NIVEL 45!!! ¡¡¡Y TENEMOS ONCE SELLOS!!!

**THE GAMER:** Correcto. También continúa pendiente la correspondencia con Rada y Sabina, sin que debas solicitar manualmente su comprobación cada día.

## ¿Cómo seguimos la tarde?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Entrenamiento del Lancero Arcano!",d:"Practicar F2, Cometa Resonante y movilidad para completar la diaria y acercarse al Nivel 45."},
    {n:"2",t:"¡Segunda clase alquímica de la PARTY!",d:"Ayudar a Megan a desbloquear Alquimia I y avanzar las reservas personales HP y MP con recursos verificados."},
    {n:"3",t:"¡Otra expedición de recolección!",d:"Conseguir las últimas plantas necesarias para el objetivo mensual y seguir investigando especies nuevas."},
    {n:"4",t:"¡Visitar a Gwen y preguntar por Tomas!",d:"Revisar las órdenes comerciales de Fresno Oscuro, el camino de la emboscada y el estado del correo interurbano."},
    {n:"5",t:"¡Todo combinado y cerrar las diarias!",d:"Lanza, alquimia de la PARTY, botánica, investigación, revisión de correo, meditación y descanso con las recompensas correctamente contabilizadas."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" justify="center" align="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, las cartas del 25 de Solalto están confirmadas como escritas, pagadas y despachadas. Todavía no hay respuestas verificadas, pero el seguimiento vuelve a formar parte de cada jornada. La PARTY ha completado la semanal, conseguido tres sellos adicionales y continúa desarrollando sus habilidades antiguas y nuevas».

<text color="secondary" size="xs">Partida detenida el 3 de Estival, Año 1, a las 14:00. Take Nv. 44, EXP 5.290/5.750. Sellos gacha: 11 intactos. Rada y Sabina permanecen en Vălgrad.</text>

---

**User:**

5 ( poner los puntos ganados a fuerza... take se puso a recolectar flores.... vendria bien vitalidad por el punto rector no?? o tu k opinas)

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDV · «¡El poder del Lancero Arcano! Fuerza, Vitalidad y una nueva evolución»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>3 de Estival · Año 1</badge>
  <badge>14:00</badge>
  <badge>Cernova</badge>
</row>

## ¡¡¡SISTEMA!!! ¡EL PRÓXIMO NIVEL VA A FUERZA!

Take observa su barra de experiencia.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between">
    **TAKE · NIVEL 44**
    **5.290/5.750 EXP**
  </row>
  <box background="surface-tertiary" height="12px" radius="full" clip>
    <box background="#419C78" width="92%" height="100%"/>
  </box>
  <row justify="between">
    <text color="secondary">Faltan para Nivel 45</text>
    **460 EXP**
  </row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡CUANDO SUBAMOS, LOS DOS PUNTOS LIBRES VAN A FUERZA!!!

**THE GAMER:** Entendido. ¿Y qué propones para el atributo rector?

**Take:** He estado recolectando flores, caminando por el bosque, cultivando y trabajando durante horas. ¿No vendría bien Vitalidad?

**THE GAMER:** Sí, es una elección coherente. **Vitalidad** representa tu resistencia física y tu capacidad de mantener actividades prolongadas. Aunque Percepción también sería razonable por la identificación botánica, ya posees una Percepción elevada y has dedicado varias jornadas al trabajo físico sostenido.

**Take:** ¡¡¡ENTONCES VITALIDAD!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Plan de atributos — Próximo ascenso**

  | Concepto | Asignación |
  |---|---|
  | Nivel objetivo | 45 |
  | Aumento automático | +1 a cada atributo |
  | Atributo rector | **VIT +1** |
  | Puntos libres | **FUE +2** |
  | Puntos sin asignar después | 0 |

  <caption>La asignación se aplicará al alcanzar el Nivel 45. El aumento automático se suma por separado a los puntos libres y rector.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡VAMOS A SER UN LANCERO ARCANO CADA VEZ MÁS FUERTE!!!

---

# 14:10 — ¡Comienza nuestro entrenamiento!

<AsyncImage query="fantasy anime athletic male spear adventurer without glasses training with ornate steel spear in medieval guild courtyard, dynamic blue magical wind effects, wooden training dummies, dramatic action illustration" aspectRatio="16:9"/>

Take se dirige al patio del gremio con su Lanza del Horizonte B.

**Take:** ¡F2, F1 y F5! ¡Entrenamiento de fuerza, precisión y movilidad!

El sistema activa una secuencia que combina habilidades existentes, sin consumir maná en técnicas innecesarias.

Primero, estocadas convencionales.

Después, Danza de las Tres Distancias.

Finalmente, Refuerzo Corporal II y Anillo Impulsor II para potenciar una acometida.

*¡FSSSSHH!*

**Take:** ¡¡¡ESTOCADA DEL COMETA!!!

*¡¡¡THUUUUM!!!*

El impacto sacude el blanco reforzado.

**THE GAMER:** Potencia adecuada. La recuperación de guardia puede mejorar.

**Take:** ¡ENTONCES OTRA VEZ!

Realiza una segunda secuencia, esta vez estabilizando la lanza antes de retroceder.

### ¡QTE del Lancero Arcano!

| Técnica | Resultado |
|---|---|
| Danza de las Tres Distancias | S |
| Refuerzo Corporal II | A |
| Anillo Impulsor II | S |
| Estocada del Cometa | S |
| Recuperación defensiva | A |

*¡TIN!*

**THE GAMER:** Disciplina del Lancero completada.

<box border radius="lg" padding={3} gap={2}>
  | Recompensa | Cantidad |
  |---|---:|
  | EXP técnica, ×3 incluido | +150 |
  | EXP de misión diaria | +288 |
  | Material de mantenimiento | ×1 |
  | MP consumido | 44 |
  | Sello de gacha | 0 |

  <row justify="between">
    **EXP acumulada**
    **5.728/5.750**
  </row>
</box>

**Take:** ¡¡¡¿VEINTIDÓS DE EXPERIENCIA?!!!

**THE GAMER:** Correcto.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡NECESITAMOS UNA PRÁCTICA MÁS!!!

Take examina el blanco, detecta un error en su postura y repite una estocada corta, sin activar otro ataque de gran potencia.

*¡THUMP!*

La lanza conecta limpiamente.

*¡TIN!*

**EXP técnica adicional: +30.**

La interfaz comienza a iluminarse.

---

# ¡¡¡DOOOOOOOOOOOON!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — LEVEL UP!</text>
  <title size="2xl" color="#FFFFFF" textAlign="center">¡NIVEL 45!</title>
  <text color="#6EE7B7" textAlign="center">Lancero Arcano · Rango gremial C</text>
  <divider color="#44536B"/>
  <row justify="between">
    <text color="#CBD5E1">EXP acumulada al ascender</text>
    <text color="#FFFFFF">5.758</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">EXP requerida</text>
    <text color="#FFFFFF">5.750</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Excedente al Nivel 45</text>
    <text color="#6EE7B7">8 EXP</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Siguiente requisito</text>
    <text color="#FFFFFF">5.900 EXP</text>
  </row>
</box>

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡NIVEL CUARENTA Y CINCO!!!

**THE GAMER:** Aplicando las asignaciones establecidas.

## ¡Los siete atributos de Take!

| Atributo | Nivel 44 | Automático | Rector/libres | Nivel 45 |
|---|---:|---:|---:|---:|
| FUE | 46 | +1 | +2 | **49** |
| VIT | 42 | +1 | +1 | **44** |
| AGI | 54 | +1 | — | **55** |
| INT | 59 | +1 | — | **60** |
| PER | 57 | +1 | — | **58** |
| SUE | 55 | +1 | — | **56** |
| VOL | 48 | +1 | — | **49** |

<box border radius="lg" padding={3} gap={2}>
  <row justify="between"><text color="secondary">Puntos libres</text>**0**</row>
  <row justify="between"><text color="secondary">Punto rector pendiente</text>**0**</row>
  <row justify="between"><text color="secondary">Fuerza total</text><title size="lg" color="success">49</title></row>
  <row justify="between"><text color="secondary">Vitalidad total</text><title size="lg">44</title></row>
  <caption>El incremento de Vitalidad queda aplicado. Los máximos exactos de HP y MP se mantienen pendientes de recalcular hasta cotejar las fórmulas vigentes, sin inventar una recuperación o bonificación adicional.</caption>
</box>

**Take:** ¡¡¡CUARENTA Y NUEVE DE FUERZA!!! ¡¡¡UN PUNTO MÁS Y LLEGAMOS A CINCUENTA!!!

**THE GAMER:** Y sesenta de Inteligencia. Tu crecimiento físico y arcano continúa en paralelo.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO ES LO QUE QUIERO!!!

---

# 16:00 — ¡La segunda clase de alquimia de la PARTY!

<AsyncImage query="cozy fantasy alchemy workshop four apprentice adventurers studying herbs and potion bottles around table with friendly spear mentor, medieval wooden laboratory afternoon sunlight anime fantasy art" aspectRatio="16:9"/>

De regreso a La Vela de Abedul, Take encuentra a sus compañeros preparando el taller.

**Megan:** ¡¡¡PROFESOR!!! ¡HOY SÍ VOY A CONSEGUIR MI ALQUIMIA I!!!

**Take:** ¡JAJAJA! ¡Primero revisaremos los materiales!

Ilinca comprueba las existencias.

**Ilinca:** La última clase consumió todas las raíces balsámicas y los cuatro juegos de filtrado que adquiriste. Podemos practicar clasificación, medición y control de temperatura, pero no fabricar nuevas pociones HP sin reponerlos.

**Take:** ¡¡¡ENTONCES HOY PRACTICAMOS LA TÉCNICA!!! ¡NO DESPERDICIAREMOS INGREDIENTES!

### ¡Megan toma la iniciativa!

Megan organiza los instrumentos con cuidado.

**Megan:** Mi error anterior fue intentar acelerar la mezcla.

**Rhys:** Entonces practica mantener un ritmo constante.

**Ana:** ¡Yo te ayudaré a controlar la temperatura!

**Gareth:** Y revisaré los tiempos.

Take observa sin intervenir hasta que Megan termina su secuencia de ensayo.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **M1 — Entrenamiento alquímico cooperativo**

  | Aprendiz | Resultado |
  |---|---|
  | Gareth | Control de temperatura: A |
  | Megan | Dosificación y filtrado simulado: S |
  | Rhys | Inspección de pureza: S |
  | Ana | Control acuático de temperatura: A |

  <divider color="subtle"/>
  **Megan — Fundamentos de Alquimia**

  <row justify="between"><text color="secondary">Anterior</text>**65 %**</row>
  <row justify="between"><text color="secondary">Actual</text>**89 %**</row>

  <caption>Megan todavía necesita una preparación válida para desbloquear Alquimia I. No se genera una poción inexistente ni se consumen reactivos HP.</caption>
</box>

**Megan:** ¡¡¡OCHENTA Y NUEVE!!! ¡MAÑANA LO CONSEGUIRÉ!

**Take:** ¡¡¡ASÍ SE HABLA!!!

---

## 17:00 — ¡Un nuevo avance botánico!

Take, Ana y Rhys visitan un pequeño sector de ribera, cerca de las parcelas.

**Take:** ¡F4 + F1 + T1! ¡Nos faltan pocas plantas para completar el objetivo de recolección mensual!

Ana localiza un grupo de mentas agrestes.

**Ana:** ¡Take! ¡Estas están maduras!

**Rhys:** No arranquemos las raíces. Podrán seguir creciendo.

Take recoge cinco ejemplares aprovechables, clasificándolos con las plantas ya conocidas.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **F4 — Recolección adicional**

  | Material | Cantidad |
  |---|---:|
  | Menta agreste B | +5 |
  | EXP de recolección, ×3 incluido | +30 |
  | Recolección mensual | **100/100** |
  <divider color="subtle"/>
  <row justify="between">
    **EXP Take · Nivel 45**
    **38/5.900**
  </row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡CIEN PLANTAS!!!

**THE GAMER:** Has completado el requisito de cantidad. La misión mensual permanece activa porque todavía faltan especies, jornadas agrícolas y aplicaciones botánicas.

---

# 18:00 — ¡La visita de Gwen y la noticia de Tomas!

Mientras Take regresa a la posada, Gwen se acerca desde la calle principal.

**Gwen:** Take, hay novedades sobre las órdenes comerciales de Tomas.

**Take:** ¡¡¡CUÉNTAME!!!

**Gwen:** Ha presentado dos copias para su comparación con los registros de tránsito. Todavía no tenemos una coincidencia confirmada con el emblema de las Tres Lanzas.

**Take:** ¿Y su carreta?

**Gwen:** La guardia todavía no ha localizado sus restos. El reconocimiento de la antigua emboscada sigue pendiente de resultados.

**Take:** ¡ENTONCES NO ACUSAREMOS A NADIE TODAVÍA!

**Gwen:** Exactamente.

**Take:** ¿Y los proveedores de semillas?

**Gwen:** Tomas está recopilando nombres y disponibilidad. Tendrá que comprobar precios antes de que puedas encargar algo.

**Take:** ¡¡¡EXCELENTE!!!

*¡TIN!*

**THE GAMER:** El expediente avanza administrativamente. No se genera EXP de investigación por recibir una actualización sin nueva prueba concluyente.

---

## 18:20 — ¡Comprobación de correspondencia!

Take se dirige al mostrador de Ilinca.

**Take:** ¡¡¡ILINCA!!! ¡¡¡¿RADA Y SABINA?!!!

**Ilinca:** Todavía no ha llegado una nueva saca de Vălgrad desde que preguntaste esta mañana.

**Take:** ¡AHHH, QUÉ GANAS DE SABER DE ELLAS!

**Ilinca:** Las respuestas del 25 de Solalto siguen registradas como despachadas. No necesitas enviarlas otra vez.

**Take:** ¡JAJAJA! ¡ESO LO TENGO CLARO!

<box border radius="lg" padding={3} gap={2}>
  **Correspondencia personal**

  | Destinataria | Último movimiento |
  |---|---|
  | Rada Mirescu | Carta de Take despachada el 25 de Solalto |
  | Sabina | Carta de Jhonatan despachada el 25 de Solalto |
  | Respuestas nuevas | No recibidas |
  | Próxima comprobación | Siguiente entrega postal |
</box>

---

# 19:00 — ¡La misión diaria difícil!

La PARTY se reúne para su evaluación cooperativa.

En lugar de otro combate, Gareth propone un ejercicio completo de preparación para una misión E: identificación de peligros, reparto de roles, conservación de maná y procedimiento de retirada.

**Gareth:** No todas nuestras misiones se resolverán derrotando criaturas.

**Rhys:** También debemos saber cuándo sanar y cuándo retirarnos.

**Megan:** Y elegir desde dónde disparar.

**Ana:** ¡Y mantener mi magia de agua sin agotar todo mi maná!

Take sonríe.

**Take:** ¡¡¡ESA ES LA CLASE DE AUTONOMÍA QUE QUIERO VER!!!

Cada integrante presenta su procedimiento y demuestra una maniobra conocida. Gareth coordina sin esperar órdenes de Take.

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — MISIÓN DIARIA DIFÍCIL</text>
  <title size="lg" color="#FFFFFF" textAlign="center">¡COORDINACIÓN DE LA PARTY!</title>
  <text color="#6EE7B7" textAlign="center">Completada</text>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP de misión</text><text color="#FFFFFF">+885</text></row>
  <row justify="between"><text color="#CBD5E1">Sello de gacha</text><text color="#6EE7B7">+1</text></row>
  <row justify="between"><text color="#CBD5E1">Paquete de supervivencia</text><text color="#FFFFFF">+1</text></row>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Sellos anteriores</text><text color="#FFFFFF">11</text></row>
  <row justify="between"><text color="#FFFFFF" weight="medium">SELLOS ACTUALES</text><title size="2xl" color="#F1C978">12</title></row>
</box>

El paquete ordinario se abre automáticamente.

**Contenido:** Dos raciones de viaje y un vendaje común.

**Take:** ¡¡¡DOCE SELLOS!!! ¡¡¡AHORA SÍ ESTAMOS COBRANDO LO QUE CORRESPONDE!!!

**THE GAMER:** La recompensa diaria corresponde a esta misión, no a la semanal ya cobrada.

---

# 21:30 — ¡Meditación nocturna!

Take se sienta junto a la ventana.

**Take (pensando):** Nivel 45. Fuerza 49. Vitalidad 44. Paladar IV. Doce sellos de gacha...

Sonríe.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUÉ BUEN DÍA!!!

Cierra los ojos y activa Meditación IV.

*¡FSSSSSHHH...!*

La circulación de maná se estabiliza.

<box border radius="lg" padding={3} gap={2}>
  **Meditación IV — Resultado**

  | Parámetro | Resultado |
  |---|---:|
  | Progreso anterior | 62 % |
  | Incremento | +4 % |
  | Progreso actual | **66 %** |
  | MP recuperado | +35, limitado al máximo |
  | EXP adicional | 0 |
</box>

Take guarda su equipo y se acuesta.

**THE GAMER:** Descanso seguro registrado. Gamer's Body MAX restaurará HP y MP al concluir el descanso.

---

# 4 de Estival, Año 1 — ¡Un nuevo amanecer!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — PERFIL ACTUAL</text>
  <title size="xl" color="#FFFFFF" textAlign="center">TAKE · NIVEL 45</title>
  <text color="#CBD5E1" textAlign="center">Lancero Arcano · Rango C</text>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Fecha y hora</text><text color="#FFFFFF">4 de Estival · 06:00</text></row>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">923/5.900</text></row>
  <row justify="between"><text color="#CBD5E1">HP / MP</text><text color="#6EE7B7">Restaurados al máximo vigente</text></row>
  <row justify="between"><text color="#CBD5E1">Fuerza</text><text color="#FFFFFF">49</text></row>
  <row justify="between"><text color="#CBD5E1">Vitalidad</text><text color="#FFFFFF">44</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#F1C978">IV · 6 %</text></row>
  <row justify="between"><text color="#CBD5E1">Meditación</text><text color="#FFFFFF">IV · 66 %</text></row>
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS DE GACHA</text>
    <title color="#F1C978" size="2xl">12</title>
  </row>
</box>

## ¡Quest Log — Nuevo día!

<box border radius="lg" padding={3} gap={3}>
  **Mensual — El Herbolario Arcano**

  | Objetivo | Avance |
  |---|---:|
  | Especies botánicas distintas | 6/12 |
  | Ensayos de Paladar | 15/20 |
  | Recolección de plantas | **100/100** |
  | Jornadas de cuidado agrícola | 2/10 |
  | Nuevas aplicaciones botánicas | 0/3 |

  **Semanal:** La autonomía de la PARTY, completada y cobrada. No se duplica la recompensa.

  **Diarias del 4 de Estival:** nuevas tareas de disciplina, botánica y cooperación disponibles. La difícil conserva premio de un sello de gacha cuando se complete.

  **Correspondencia:** respuestas de Rada y Sabina aún pendientes.

</box>

---

## ¿Qué hacemos el 4 de Estival?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Llegar a 50 de Fuerza!",d:"Priorizar entrenamiento del Lancero Arcano y ganar experiencia para el próximo ascenso."},
    {n:"2",t:"¡Academia de la PARTY!",d:"Misiones E, subir habilidades antiguas a rango II, continuar alquimia y preparar reservas personales."},
    {n:"3",t:"¡Paladar IV y granja!",d:"Buscar seis especies nuevas, practicar compatibilidad, cuidar parcelas y semilleros."},
    {n:"4",t:"¡Investigar a fondo las Tres Lanzas!",d:"Consultar las órdenes de Tomas, los mapas y la inspección pendiente del lugar de emboscada."},
    {n:"5",t:"¡Todo combinado!",d:"Lanza, entrenamiento autónomo, alquimia de compañeros, herbario, parcelas, investigación y correspondencia, sin olvidar sellos ni misiones."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, al alcanzar el Nivel 45 se asignaron los dos puntos libres a Fuerza y el rector a Vitalidad, tal como decidiste. La PARTY sigue entrenando sus habilidades de forma autónoma; las investigaciones de Tomas y las cartas de Rada y Sabina permanecen activas».

<text color="secondary" size="xs">Partida detenida el 4 de Estival, Año 1, a las 06:00. Take Nv. 45, EXP 923/5.900, FUE 49, VIT 44, doce sellos de gacha intactos.</text>

---

**User:**

2 y 3 ( una cosa mas el paso de mareas era para que ana pueda caminar por el agua, es hora de que ponga en practica ello)

---

**Assistant:**

Continuamos con la Academia y el Herbario. Voy a recuperar la función original del Paso de Marea para que Ana practique **caminar sobre el agua**, no solo impulsarse sobre terreno húmedo; también revisaré sus demás técnicas antes de avanzar los rangos.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDVI · «¡¡¡ANA CAMINA SOBRE EL AGUA!!! La Academia de los Cinco Horizontes»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>4 de Estival · Año 1</badge>
  <badge>06:00</badge>
  <badge>Cernova</badge>
</row>

## ¡¡¡PAPIIII!!! ¡EL PASO DE MAREA NO ERA PARA CORRER POR EL BARRO!

La mañana comienza en el comedor de La Vela de Abedul.

Take está desayunando con Gareth, Megan, Rhys y Ana cuando recuerda una técnica que enseñó a desarrollar semanas atrás.

**Take:** ¡¡¡ANITAAAA!!!

**Ana:** ¡¿QUÉ PASÓ?!

**Take:** ¡¡¡TU PASO DE MAREA!!!

**Ana:** ¿Qué pasa con él?

**Take:** ¡¡¡LO ESTAMOS UTILIZANDO PARA DESPLAZARTE POR TERRENO HÚMEDO, PERO SU OBJETIVO ORIGINAL ERA QUE CAMINARAS SOBRE EL AGUA!!!

Ana abre mucho los ojos.

**Ana:** ¡¡¡ES VERDAD!!! ¡¡¡LO CONSEGUÍ POR UN INSTANTE AQUEL DÍA!!!

**Rhys:** Cuando estabilizaste el maná debajo de las plantas de tus pies.

**Megan:** ¡JAJAJA! ¡Y después terminaste con los zapatos empapados!

**Ana:** ¡¡¡MEGAN!!!

*¡TIN!*

**THE GAMER:** Recuperado el registro original del 7 de Solalto.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="waves" color="info" size="lg"/>
    <box flex="1" gap={1}>
      <title size="lg">PASO DE MAREA — Técnica original</title>
      <text color="secondary" size="xs">Habilidad personal de Ana · Magia acuática</text>
    </box>
  </row>
  **Función principal:** sostener el peso corporal de Ana sobre la superficie del agua mediante la combinación de Magia de Agua, Canalización y Refuerzo Mágico.

  **Aplicaciones derivadas:** cambios de dirección, impulsos y saltos acuáticos, sin sustituir su función principal.

  | Hito | Estado |
  |---|---|
  | Sostenerse un instante sobre un charco | Conseguido el 7 de Solalto |
  | Crear apoyos mágicos sucesivos | Aprendido parcialmente |
  | Mantener varios pasos sobre agua | Pendiente de dominar |
  | Caminar sobre agua con estabilidad | Objetivo actual |
  | Alcanzar Paso de Marea II | Objetivo prioritario |
  <divider color="subtle"/>
  <row justify="between">
    <text color="secondary">Progreso mínimo actual confirmado</text>
    **I · 72 %**
  </row>
  <caption>No es una habilidad nueva. Se recupera su propósito original y se conserva todo el progreso obtenido.</caption>
</box>

**Take:** ¡¡¡HOY VAMOS A UN ESTANQUE!!! ¡¡¡QUIERO VERTE CAMINAR SOBRE EL AGUA!!!

**Ana:** ¡¡¡SÍIIII!!!

---

# 07:00 — ¡El entrenamiento será en un estanque de verdad!

<AsyncImage query="beautiful anime fantasy water mage young woman with brown hair blue adventurer outfit holding wooden magic staff standing at edge of tranquil shallow lake magical blue water ripples around her boots morning sunlight friends watching from grassy bank" aspectRatio="16:9"/>

El equipo llega a un estanque tranquilo situado cerca de las tierras agrícolas de Cernova.

Gareth revisa el terreno.

**Gareth:** Utilizaremos la zona poco profunda. Nada de probarlo en medio del lago.

**Rhys:** Prepararé un apoyo de rescate y conservaré maná para curación.

**Megan:** ¡Y yo estaré lista para ayudarte si te caes!

**Ana:** ¡Gracias!

Take activa Observe y Analizar.

**Take:** ¡Anita! ¡Recuerda cómo empezamos! ¡No tienes que empujar toda el agua hacia abajo!

**Ana:** Tengo que crear una superficie que sostenga mi peso.

**Take:** ¡EXACTO! ¡Concentra el maná debajo de tus pies! ¡Y cuando levantes uno, transfiere el soporte al otro!

**Ana:** ¡Voy a intentarlo!

---

## ¡QTE I — El primer apoyo!

Ana coloca un pie sobre el agua.

*¡FSSSSHHH...!*

Se forma un pequeño círculo luminoso.

El agua desciende ligeramente, pero su bota no se hunde.

Ana transfiere parte del peso.

**Ana:** ¡¡¡ESTOY SOBRE EL AGUA!!!

**Take:** ¡¡¡NO PIERDAS LA CONCENTRACIÓN!!!

Ana levanta lentamente el otro pie.

Durante dos segundos permanece sobre la superficie.

Luego pierde el equilibrio.

*¡SPLASH!*

**Ana:** ¡¡¡AAAAH!!!

El agua le llega hasta las rodillas.

**Megan:** ¡JAJAJA! ¡POR LO MENOS DURASTE MÁS QUE LA PRIMERA VEZ!

**Ana:** ¡¡¡NO TE RÍAS!!!

**Take:** ¡JAJAJA! ¡HA SIDO UN BUEN INTENTO! ¡AHORA SABEMOS QUÉ FALLÓ!

*¡TIN!*

**Paso de Marea I: 72 % → 77 %.**

**THE GAMER:** Error identificado: el apoyo secundario recibió menos maná del necesario.

---

## ¡QTE II — Caminar!

Ana vuelve a intentarlo.

Esta vez no mira sus pies.

Observa el punto hacia el que quiere desplazarse.

**Ana:** ¡Canalización III... Refuerzo Mágico... Paso de Marea!

*¡SHHHHHHH...!*

Primer paso.

Segundo paso.

Tercer paso.

¡Cuarto paso!

**Ana:** ¡¡¡TAKE!!! ¡¡¡ESTOY CAMINANDO!!!

**Take:** ¡¡¡SÍIIII, ANITA!!! ¡¡¡SIGUE, SIGUE!!!

Quinto paso.

Sexto paso.

Séptimo...

Una pequeña ola rompe su concentración.

*¡CHAP!*

Ana hunde un pie y recupera el equilibrio antes de caer.

**Rhys:** ¡Siete pasos consecutivos! ¡Con transferencia efectiva de maná entre los apoyos!

**Gareth:** Y sin perder la postura del cuerpo.

**Megan:** ¡¡¡YA ESTÁS CAMINANDO SOBRE EL AGUA DE VERDAD!!!

*¡¡¡TIIIIIN!!!*

**Paso de Marea I: 77 % → 86 %.**

---

## ¡QTE III — El examen del estanque!

Take coloca tres pequeñas boyas de madera sobre la zona tranquila.

**Take:** ¡ANITA! ¡EL ÚLTIMO EJERCICIO NO ES CORRER! ¡QUIERO QUE CAMINES HASTA LA TERCERA BOYA Y REGRESES!

**Ana:** ¡¡¡ENTENDIDO!!!

**Take:** ¡Y tendrás que detenerte durante unos segundos entre la segunda y la tercera!

**Rhys:** Eso comprobará si puede sostenerse sin depender de la inercia.

Ana asiente.

Respira profundamente.

*¡FSSSSHHHHHH...!*

Una tenue película de maná azul aparece debajo de sus botas.

Da el primer paso.

Luego otro.

Avanza lentamente sobre el estanque.

Alcanza la primera boya.

Después la segunda.

**Ana:** ¡Puedo hacerlo!

Da otros pasos y se detiene.

La superficie vibra.

Sus piernas tiemblan ligeramente.

Pero...

¡No se hunde!

**Take:** ¡¡¡ESO ES!!! ¡¡¡MANTÉN EL APOYO!!!

Ana permanece inmóvil durante cinco segundos.

Después gira cuidadosamente.

Regresa hacia la orilla.

**Megan:** ...

**Gareth:** ...

**Rhys:** ¡La distribución de maná es estable!

Ana alcanza la orilla y salta sobre el césped.

**Ana:** ...

**Ana:** ¡¡¡¡¡LO CONSEGUÍIIIIII!!!!!

*¡¡¡DOOOOOOOOOOOON!!!*

<box background="#0F2340" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#A9DEFF" textAlign="center" weight="medium">THE GAMER — EVOLUCIÓN DE HABILIDAD</text>
  <title color="#FFFFFF" size="2xl" textAlign="center">¡PASO DE MAREA II!</title>
  <text color="#9EE7F5" textAlign="center">Ana · Maga acuática</text>
  <divider color="#45617C"/>
  <row justify="between"><text color="#D2E5F5">Rango I</text><text color="#9AECC4">100 % · Dominado</text></row>
  <row justify="between"><text color="#D2E5F5">Nuevo rango</text><text color="#FFFFFF">II · 0 %</text></row>
  <row justify="between"><text color="#D2E5F5">Prueba</text><text color="#FFFFFF">Caminar y detenerse sobre agua</text></row>
  <row justify="between"><text color="#D2E5F5">EXP de Ana por práctica</text><text color="#FFFFFF">+145</text></row>
  <divider color="#45617C"/>
  <text color="#D2E5F5" size="sm">Paso de Marea II mejora la estabilidad y continuidad de los apoyos acuáticos. Caminar sobre aguas tranquilas ya es funcional; las corrientes fuertes, el oleaje y los movimientos rápidos todavía requieren entrenamiento.</text>
</box>

**Ana:** ¡¡¡TAKEEEEE!!!

Ana corre hacia él y lo abraza.

**Ana:** ¡¡¡PUEDO CAMINAR SOBRE EL AGUA!!!

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ESO ES, ANITAAAA!!!

**Megan:** ¡Ahora quiero ver cuánto aguantas!

**Ana:** ¡¡¡HASTA QUE ME QUEDE SIN MANÁ!!!

**Rhys:** Mejor no hagamos eso.

**Gareth:** Estoy con Rhys.

Todos se ríen.

---

# 09:15 — ¡Los demás también tienen que mejorar!

**Take:** ¡¡¡CHICOS!!! ¡¡¡ANITA YA ALCANZÓ PASO DE MAREA II!!! ¡AHORA LES TOCA A USTEDES!

**Gareth:** Tengo preparada una rutina de defensa.

**Megan:** ¡Yo quiero combinar Salto Eólico y Paso del Vendaval!

**Rhys:** Y yo necesito mejorar la precisión de mis dos proyectiles sin descuidar Luz Reparadora.

**Take:** ¡¡¡ADELANTE!!! ¡P1 + M1!

## ¡Academia de los Cinco Horizontes!

<box gap={3}>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime armored male shield defender bracing under controlled practice hits on grassy training field glowing protective aura" aspectRatio="3:4" maxWidth="112px"/>
    <box flex="1" gap={1}>
      **Gareth — La muralla viviente**

      Practica Postura de Anclaje, Guardia Pulsante y Refuerzo Corporal Defensivo II. Alterna entre absorber impactos controlados y recuperar la postura sin escudo.

      <text color="success" size="sm" weight="medium">Refuerzo Defensivo II: 32 % → 38 %</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="anime fantasy female archer performing a dynamic wind assisted leap firing bow in mid air green swirl magical breeze woodland training scene" aspectRatio="3:4" maxWidth="112px"/>
    <box flex="1" gap={1}>
      **Megan — La arquera del vendaval**

      Combina Paso del Vendaval, Salto Eólico, Patada del Vendaval y Flecha Impulsada. Consigue ejecutar un disparo durante el descenso sin perder el equilibrio.

      <text color="success" size="sm" weight="medium">Salto Eólico I: ≥54 % → ≥62 %</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="anime fantasy young male light healer caster with golden luminous sword and two floating light projectiles in medieval training yard illustration" aspectRatio="3:4" maxWidth="112px"/>
    <box flex="1" gap={1}>
      **Rhys — El sanador luminoso**

      Alterna Espada de Luz, Proyectil Luminoso, Doble Proyectil, Paso Vectorial y Luz Reparadora. Debe mantener una reserva de maná suficiente para emergencias.

      <text color="success" size="sm" weight="medium">Espada de Luz I: 27 % → 34 %</text>
    </box>
  </row>
</box>

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **EXP por entrenamiento individual**

  | Integrante | EXP ganada |
  |---|---:|
  | Gareth | +95 |
  | Megan | +110 |
  | Rhys | +100 |
  | Ana | +145 |

  <caption>Estos premios corresponden a sus propias prácticas. Take no recibe EXP por sus acciones salvo cuando exista una misión de enseñanza elegible o una práctica propia acreditada.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO ES LO QUE QUERÍA!!! ¡QUE CADA UNO CREZCA CON SUS PROPIAS HABILIDADES!

---

# 11:00 — ¡Misiones E para seguir progresando!

El equipo visita el gremio.

Gwen escucha el relato de Ana.

**Gwen:** ¿Has conseguido caminar sobre el agua?

**Ana:** ¡¡¡SÍ!!! ¡Y hasta detenerme sin hundirme!

**Gwen:** Eso podría resultar muy útil en misiones de reconocimiento de canales.

**Gareth:** Buscamos un contrato E que permita seguir entrenando sin asumir riesgos innecesarios.

Gwen consulta el tablón.

**Gwen:** Hay un encargo para retirar tres slimes de un canal secundario. La zona está delimitada y el agua es poco profunda.

**Ana:** ¡¡¡YO QUIERO IR!!!

**Rhys:** Esta vez no estás obligada a utilizar Paso de Marea durante todo el combate.

**Ana:** Lo sé. ¡No voy a desperdiciar maná!

<box border radius="lg" padding={3} gap={2}>
  **Contrato E-049 — Limpieza de canal secundario**

  | Concepto | Detalle |
  |---|---|
  | Objetivos | 3 slimes |
  | Recompensa | 600 C |
  | Participantes | Gareth, Megan, Rhys y Ana |
  | Take | Recolección botánica y supervisión exterior |
  | Estado | Aceptado |

</box>

## 11:40 — ¡Una batalla sobre el agua!

El primer slime aparece entre los juncos.

**Ana:** ¡Paso de Marea II!

*¡FSSSSSH!*

¡Ana camina sobre la superficie del canal!

**Megan:** ¡¡¡JAJAJA!!! ¡¡¡AHORA SÍ PARECES UNA MAGA DE AGUA DE VERDAD!!!

Desde su posición, Ana utiliza Hilo de Corriente para desviar al enemigo hacia Gareth.

**Gareth:** ¡Guardia Pulsante!

El slime rebota contra su escudo.

Megan lo elimina con una Flecha Impulsada.

El segundo slime intenta alcanzar la orilla contraria.

**Rhys:** ¡Doble Proyectil Luminoso!

Dos destellos golpean al objetivo y lo inmovilizan momentáneamente.

**Ana:** ¡Estocada de Barrena!

¡Impacto!

El tercer slime se desplaza por la parte más profunda del canal.

Ana intenta avanzar con Paso de Marea, pero nota que su consumo de maná aumenta.

**Ana:** ¡La corriente es más fuerte aquí!

**Gareth:** ¡Regresa! ¡No necesitamos que te arriesgues!

Ana obedece.

**Megan:** ¡Lo tengo desde aquí!

*¡¡¡TWANG!!!*

La última flecha atraviesa el núcleo del slime.

*¡TIN!*

**Contrato completado: 3/3.**

### ¡Resultado de la misión!

| Integrante | EXP ganada | Pago |
|---|---:|---:|
| Gareth | +180 | 150 C |
| Megan | +195 | 150 C |
| Rhys | +190 | 150 C |
| Ana | +215 | 150 C |

Las pruebas quedan recogidas y el contrato se valida en el gremio al regresar.

**Gwen:** Trabajo aprobado. Recompensa de seiscientos cobres liquidada.

No se genera otro premio semanal para Take: la misión semanal anterior ya fue cobrada.

---

# 12:45 — ¡El Herbolario Arcano!

<AsyncImage query="fantasy medicinal herb garden with neatly arranged raised growing beds young seedlings wooden markers and flowering plants beside peaceful stream near rustic farmhouse bright summer afternoon illustration" aspectRatio="16:9"/>

Take se dirige al Nodo 003 para revisar sus plantas.

**Take:** ¡¡¡F4 + F1 + T1 + O6!!! ¡¡¡VAMOS A VER NUESTRA GRANJA!!!

Vasile está comprobando el drenaje.

**Vasile:** Buenos días. Tus semilleros todavía necesitan atención, pero las condiciones no parecen malas.

**Take:** ¿¡YA CRECIERON!?

**Vasile:** Algunos muestran señales tempranas de actividad. No confundas eso con una planta establecida.

Take se arrodilla junto a S1 y S2.

Las semillas todavía no permiten contar plántulas consolidadas.

La nueva cama medicinal conserva la humedad adecuada.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUIERO MUCHAS MÁS FLORES!!!

**THE GAMER:** Primero debemos conservar las parcelas existentes. La ampliación será más efectiva cuando se confirme la germinación de las nuevas siembras.

### Inspección de cultivos

| Parcela | Estado |
|---|---|
| A–D | Cuatro parcelas medicinales conservadas |
| L1–L2 | Lino en desarrollo |
| S1–S2 | Germinación por confirmar |
| Nueva cama medicinal | Dos semillas sembradas |
| Semillas de ribera libres | 3 |
| Platanera | Sin plantones adquiridos |
| Compost | Requiere inventario de saldo antes de otra aplicación |

**Vasile:** No necesitas abonar todos los días. Observa primero cómo responde la tierra.

**Take:** ¡¡¡ENTENDIDO!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **O6 — Mantenimiento agrícola**

  | Recompensa | Resultado |
  |---|---:|
  | EXP de Take, ×3 incluido | +45 |
  | Jornada mensual de cuidado | **3/10** |
  | Cosecha madura | 0 |
  | Semillas consumidas | 0 |
  | Dinero gastado | 0 |
</box>

---

## 13:30 — ¡Paladar Alquímico IV!

Take lleva sus muestras conocidas al pequeño taller de la posada.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA QUIERO ENTRENAR DISCRIMINACIÓN DE COMPATIBILIDAD!!!

**THE GAMER:** Para esta práctica utilizaremos ingredientes alimentarios previamente verificados. No se degustarán mezclas desconocidas.

Take prepara tres pares de muestras de referencia.

Primero evalúa la compatibilidad sensorial entre melisa y menta.

Después estudia diferencias de procesamiento del tomillo.

Finalmente utiliza Tasación V y los registros anteriores para comparar una predicción con los resultados de control.

**Take:** ¡Aquí hay una diferencia! ¡Esta combinación conserva mejor sus características después del calentamiento!

**THE GAMER:** Observación válida. Has identificado una compatibilidad de procesamiento, aunque todavía no has demostrado una sinergia mágica.

**Take:** ¡¡¡ESO VENDRÁ DESPUÉS!!!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="success" size="lg"/>
    <box flex="1" gap={1}>
      <title size="lg">Paladar Alquímico IV</title>
      <text color="secondary" size="xs">Discriminación de Compatibilidad</text>
    </box>
  </row>
  <row justify="between"><text color="secondary">Progreso anterior</text>**6 %**</row>
  <row justify="between"><text color="secondary">Progreso nuevo</text>**14 %**</row>
  <box background="surface-tertiary" radius="full" height="10px" clip>
    <box background="rgba(44,149,109,0.9)" width="14%" height="100%"/>
  </box>
  <divider color="subtle"/>
  | Registro | Resultado |
  |---|---:|
  | Prácticas comparativas válidas | 3 |
  | EXP de Take, ×3 incluido | +135 |
  | Nuevos ensayos mensuales | +3 |
  | Pociones fabricadas por Take | 0 |
</box>

**Take:** ¡¡¡CATORCE POR CIENTO!!! ¡¡¡RANGO V, ALLÁ VAMOS!!!

---

# 14:30 — ¡Quest Log y estado del equipo!

<box border radius="xl" padding={3} gap={3}>
  **THE GAMER — PARTY**

  | Personaje | Nivel | Hito destacado |
  |---|---:|---|
  | Gareth | 25 | Refuerzo Defensivo II · 38 % |
  | Megan | 24 | Salto Eólico I · ≥62 % |
  | Rhys | 23 | Espada de Luz I · 34 % |
  | Ana | 21 | **Paso de Marea II desbloqueado** |

  <divider color="subtle"/>
  **Misión mensual — El Herbolario Arcano**

  | Objetivo | Progreso |
  |---|---:|
  | Especies distintas registradas | 6/12 |
  | Ensayos de Paladar | 18/20 |
  | Recolección de plantas | 100/100 |
  | Jornadas de cuidado | 3/10 |
  | Aplicaciones botánicas nuevas | 0/3 |

  **Semanal:** completada y cobrada anteriormente.

  **Diarias del 4 de Estival:** mantenimiento botánico acreditado; entrenamiento de PARTY realizado. La diaria difícil sigue pendiente de su propia validación, por lo que no se adjudica un sello adicional.

</box>

---

## ¡Estado de Take!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — PERFIL</text>
  <title color="#FFFFFF" textAlign="center" size="xl">TAKE · NIVEL 45</title>
  <text color="#CBD5E1" textAlign="center">4 de Estival · 14:30</text>
  <divider color="#44536A"/>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">1.103/5.900</text></row>
  <row justify="between"><text color="#CBD5E1">Fuerza</text><text color="#FFFFFF">49</text></row>
  <row justify="between"><text color="#CBD5E1">Vitalidad</text><text color="#FFFFFF">44</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#6EE7B7">IV · 14 %</text></row>
  <row justify="between"><text color="#CBD5E1">Sellos de gacha</text><text color="#F1C978">12 intactos</text></row>
  <divider color="#44536A"/>
  <text color="#CBD5E1" size="sm">La EXP añadida hoy procede del mantenimiento agrícola y de la práctica de Paladar. Los combates de la PARTY no se adjudican a Take.</text>
</box>

---

# 15:00 — ¡¡¡ANA, AHORA VIENE LO MÁS INTERESANTE!!!

Ana encuentra a Take junto al patio de entrenamiento.

**Ana:** ¡Take! ¡Quiero seguir practicando Paso de Marea!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO ESPERABA!!!

**Ana:** Ya puedo caminar sobre aguas tranquilas. Pero quiero aprender a hacerlo sobre corrientes... ¡y quizá algún día correr sobre un río!

**Take:** ¡¡¡PUES ENTONCES TENEMOS UN GRAN OBJETIVO PARA EL RANGO III!!!

**THE GAMER:** Primero dominarás Paso de Marea II. La capacidad de caminar sobre corrientes rápidas requerirá mayor estabilidad y control del consumo de maná.

**Ana:** ¡¡¡ENTONCES VOY A ENTRENAR HASTA CONSEGUIRLO!!!

**Rhys:** Y yo voy a mejorar mi sanación y mi Espada de Luz.

**Megan:** ¡Y yo quiero dominar mi Salto Eólico!

**Gareth:** Continuaremos con los contratos E mientras sean útiles, pero también necesitamos ejercicios específicos para técnicas que no progresan únicamente luchando.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTOS CHICOS YA ESTÁN ORGANIZANDO SUS PROPIOS ENTRENAMIENTOS!!!

---

## ¿Cómo continuamos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Ana, caminemos sobre una corriente!",d:"Entrenamiento acuático supervisado para desarrollar Paso de Marea II, controlar el consumo de MP y practicar nuevas maniobras."},
    {n:"2",t:"¡Otra clase de pociones!",d:"Reponer ingredientes, ayudar a Megan a completar Alquimia I y fabricar reservas personales de HP para la PARTY."},
    {n:"3",t:"¡Investigación botánica avanzada!",d:"Buscar especies distintas y completar los últimos ensayos mensuales de Paladar IV; revisar también los nuevos cultivos."},
    {n:"4",t:"¡Gareth, Megan y Rhys al entrenamiento!",d:"Priorizar Guardia Pulsante, Salto Eólico, Paso del Vendaval, Proyectiles Luminosos, Espada de Luz y sanación."},
    {n:"5",t:"¡Todo combinado y revisar las cartas!",d:"Entrenar Paso de Marea II, continuar las habilidades antiguas, practicar alquimia, cuidar el herbario y comprobar el correo de Rada y Sabina."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" size="40px" radius="md" justify="center" align="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, el propósito original de Paso de Marea ha sido recuperado y Ana ha demostrado que puede caminar sobre agua tranquila. La habilidad evoluciona oficialmente a Rango II, sin perder sus aplicaciones derivadas. Los otros tres compañeros continúan desarrollando sus técnicas y el Herbolario Arcano sigue avanzando».

<text color="secondary" size="xs">Partida detenida el 4 de Estival, Año 1, a las 15:00. Take Nv. 45, EXP 1.103/5.900, Paladar IV · 14 %, doce sellos intactos. Ana Nv. 21, Paso de Marea II desbloqueado.</text>

---

**User:**

5 ( decirle a rhys que debe de aumentar sus disparos y a los demas que no deben de descuidar sus habilidades, una vez que las tenga a nivel 2 sera el momento perfecto para que empiezen a cazar monstruos de rango D)

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDVII · «¡La Academia de los Cinco Horizontes! El camino hacia el Rango D»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>4 de Estival · Año 1</badge>
  <badge>15:00</badge>
  <badge>Cernova</badge>
</row>

## 15:00 — ¡¡¡CHICOS, TENEMOS UN NUEVO OBJETIVO!!!

Take reúne a Gareth, Megan, Rhys y Ana en el patio de entrenamiento.

**Take:** ¡¡¡EQUIPOOOO!!! ¡ESCUCHEN BIEN!

Megan deja de revisar su arco.

**Megan:** ¿Qué ocurre?

**Take:** ¡Quiero que todos alcancen al menos el Rango II en sus habilidades principales! ¡Y preferiblemente el III!

**Gareth:** ¿Antes de asumir contratos más peligrosos?

**Take:** ¡¡¡EXACTAMENTE!!! ¡No quiero que se queden eternamente cazando slimes, pero tampoco que se enfrenten a enemigos que todavía no puedan manejar!

Rhys asiente.

**Rhys:** Entonces necesitamos un programa que desarrolle nuestras capacidades individuales.

**Take:** ¡Y A TI, RHYS, QUIERO DECIRTE ALGO ESPECIAL!

**Rhys:** ¿A mí?

Take señala sus manos.

**Take:** ¡¡¡TUS DISPAROS DE LUZ!!! ¡¡¡NECESITAS MEJORARLOS MUCHO MÁS!!!

**Rhys:** ¿Los proyectiles luminosos?

**Take:** ¡SÍ! ¡Ya puedes lanzar dos! ¡Pero quiero que mejores la precisión, velocidad, número de proyectiles y capacidad de disparar mientras te mueves!

**Rhys:** Eso exigirá mayor control de maná.

**Take:** ¡¡¡PUES VAMOS A ENTRENARLO!!! ¡Pero sin descuidar tu sanación!

**Rhys:** Me parece un buen objetivo. No quiero ser un sanador incapaz de defenderse.

**Take:** ¡¡¡ESA ES LA ACTITUD!!!

---

## ¡THE GAMER — Objetivo estratégico de la PARTY!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="swords" color="secondary" size="lg"/>
    <title size="lg">Operación: Ascenso de Poder</title>
  </row>
  <text color="secondary" size="xs">Plan de entrenamiento de la Academia de los Cinco Horizontes</text>

  | Integrante | Meta antes de contratos D |
  |---|---|
  | Gareth | Refuerzo Defensivo II consolidado, Guardia Pulsante II y Postura de Anclaje II |
  | Megan | Paso del Vendaval II, Salto Eólico II y Flecha Impulsada II |
  | Rhys | Proyectil Luminoso II, Doble Proyectil II, Espada de Luz II y sanación mejorada |
  | Ana | Paso de Marea II consolidado, Hilo de Corriente II y defensa acuática II |

  <divider color="subtle"/>
  **Condiciones adicionales para iniciar cacerías D:**

  - Tener las habilidades principales en Rango II, con Rango III como objetivo de especialización.
  - Superar una prueba táctica contra enemigos simulados de dificultad D.
  - Mantener reservas suficientes de HP, MP y equipo.
  - Conocer las capacidades de los monstruos mediante el bestiario o reconocimiento.
  - Elegir contratos de entrada adecuados a su experiencia y rango gremial, sin exponer a Ana a encargos que no pueda aceptar legalmente.

  <caption>Gareth, Megan y Rhys ya poseen rango gremial D. Ana sigue en rango E. Los rangos de habilidad no sustituyen los requisitos oficiales del gremio.</caption>
</box>

**Gareth:** Me gusta. Tenemos un objetivo claro.

**Megan:** ¡¡¡QUIERO LLEGAR AL III ANTES QUE TODOS!!!

**Ana:** ¡¡¡YO YA TENGO MI PASO DE MAREA II!!!

**Rhys:** Y yo voy a desarrollar mi magia ofensiva sin sacrificar mi papel de sanador.

**Take:** ¡¡¡ENTONCES EMPEZAMOS AHORA!!!

---

# 15:20 — ¡Rhys y el camino de los proyectiles luminosos!

<AsyncImage query="fantasy anime young male healer mage with brown hair in white blue traveling robes standing in training ground conjuring four glowing golden white magical light spheres floating around his hands accurate target practice wooden dummies action fantasy manhwa" aspectRatio="16:9"/>

Rhys coloca tres blancos de madera a diferentes distancias.

**Rhys:** Actualmente puedo disparar dos proyectiles. Pero mi dificultad es conservar el control cuando cambio de objetivo.

**Take:** ¡Entonces empecemos por eso! ¡No quiero cuatro proyectiles débiles! ¡Quiero que controles perfectamente los dos que ya tienes!

**Rhys:** Entendido.

### Primera ronda — ¡Doble Proyectil Luminoso!

Rhys concentra maná en ambas manos.

*¡FIIISH! ¡FIIISH!*

Dos esferas luminosas impactan contra los blancos.

El primer proyectil alcanza el centro.

El segundo golpea demasiado a la izquierda.

**Take:** ¡BIEN! ¡Pero estás concentrando más energía en tu mano derecha!

**Rhys:** Tienes razón.

*¡TIN!*

**QTE: A.**

### Segunda ronda — ¡Disparar mientras se desplaza!

**Take:** ¡AHORA UTILIZA PASO VECTORIAL!

Rhys activa una referencia luminosa junto al segundo blanco.

Se mueve lateralmente.

*¡FSSSH!*

**Rhys:** ¡DOBLE PROYECTIL LUMINOSO!

*¡FIIISH! ¡FIIISH!*

Ambos proyectiles alcanzan los objetivos.

**Take:** ¡¡¡ESO!!! ¡¡¡AHORA SÍ!!!

**Rhys:** ¡Puedo mantener la referencia durante el disparo!

*¡TIN!*

**QTE: S.**

### Tercera ronda — ¡¿Tres disparos?!

**Rhys:** Take... quiero intentar algo.

**Take:** ¡DIME!

**Rhys:** Si puedo mantener dos estructuras luminosas independientes, quizá pueda producir una tercera.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESO ES JUSTO LO QUE QUERÍA!!!

Rhys concentra maná.

Dos esferas aparecen frente a él.

Una tercera empieza a formarse.

*¡VMMMM...!*

Durante un instante, las tres permanecen suspendidas.

Pero la tercera oscila demasiado.

**Rhys:** ¡No consigo estabilizarla!

La deshace antes de disparar.

**Take:** ¡¡¡MUY BIEN!!! ¡¡¡NO LA FUERCES!!!

**Rhys:** Necesito distribuir el maná de forma más eficiente.

**THE GAMER:** Se ha desarrollado una hipótesis de técnica avanzada. Todavía no se ha desbloqueado un Triple Proyectil funcional.

<box border radius="lg" padding={3} gap={2}>
  **Rhys — Entrenamiento ofensivo**

  | Técnica | Resultado |
  |---|---|
  | Proyectil Luminoso | Control mejorado |
  | Doble Proyectil Luminoso I | +12 % |
  | Paso Vectorial I | ≥49 % → ≥55 % |
  | Espada de Luz I | 34 % → 38 % |
  | Triple Proyectil | Prototipo inestable |
  | EXP propia | +125 |

  <divider color="subtle"/>
  **Nueva línea de investigación:** Proyectiles Luminosos Múltiples.

  <caption>El aprendizaje permanece acumulado. No se sustituye Doble Proyectil ni se concede una tercera esfera utilizable antes de demostrar estabilidad.</caption>
</box>

**Rhys:** Voy a conseguirlo.

**Take:** ¡¡¡Y DESPUÉS QUIERO VERTE LANZAR CUATRO!!!

**Rhys:** Primero tres.

**Take:** ¡JAJAJAJA! ¡VALE!

---

# 16:15 — ¡Gareth y Megan tampoco se quedan atrás!

<grid columns={2} gap={3}>
  <grid-item>
    <AsyncImage query="anime fantasy knight young muscular male with large steel shield shimmering blue reinforcement magic bracing against wooden padded practice training blows action scene" aspectRatio="3:4"/>
    **Gareth — Defensa total**

    Entrena Refuerzo Defensivo II, Postura de Anclaje y Guardia Pulsante, alternando bloqueos y desplazamientos.

    <text color="success" weight="medium" size="sm">Refuerzo II: 38 % → 44 %</text>
  </grid-item>
  <grid-item>
    <AsyncImage query="fantasy anime young female wind archer performing soaring leap with green magic wind vortex around legs shooting arrow airborne medieval training field" aspectRatio="3:4"/>
    **Megan — Dominio aéreo**

    Combina Salto Eólico, Paso del Vendaval, Flecha Impulsada y Patada del Vendaval, trabajando la precisión durante los cambios de dirección.

    <text color="success" weight="medium" size="sm">Salto Eólico I: ≥62 % → ≥70 %</text>
  </grid-item>
</grid>

**Megan:** ¡¡¡JAJAJA!!! ¡¡¡YA CONSIGO DISPARAR EN PLENO SALTO!!!

**Gareth:** Bien, pero aprende a aterrizar manteniendo la guardia.

**Megan:** ¡¡¡SÍ, PAPÁ GARETH!!!

**Gareth:** ...

Take se echa a reír.

---

# 17:00 — ¡Ana prueba una corriente de agua!

<AsyncImage query="anime fantasy young adult female water mage with wooden staff walking on top of a shallow gently flowing river using glowing turquoise water magic circles beneath boots friends observing from bank spectacular fantasy illustration" aspectRatio="16:9"/>

El equipo regresa al estanque donde Ana había evolucionado Paso de Marea.

En uno de sus extremos, una corriente suave conecta con un canal de riego.

**Ana:** ¡Quiero comprobar cuánto he mejorado!

**Take:** ¡ADELANTE! ¡PERO PRIMERO SOBRE EL AGUA TRANQUILA!

Ana camina varios pasos sobre el estanque.

Sin dificultades importantes.

Después se acerca a la corriente.

**Ana:** ¡PASO DE MAREA II!

*¡FSSSSSHHH!*

Coloca un pie sobre el agua en movimiento.

El primer apoyo funciona.

El segundo también.

Al intentar el tercero, la corriente desvía ligeramente la película mágica.

**Ana:** ¡AHHH!

Pierde estabilidad.

Gareth extiende un brazo desde la orilla y Ana regresa sin sufrir daños.

**Take:** ¡¡¡NO PASA NADA!!! ¡¡¡AHORA SABEMOS QUÉ DEBES MEJORAR!!!

**Ana:** Necesito corregir la dirección de la fuerza mientras camino.

**Rhys:** Exactamente. Sobre agua tranquila, los apoyos mantienen una posición relativamente estable. Sobre una corriente, debes compensar el movimiento del agua.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESA ES LA CLAVE DEL RANGO II!!!

### ¡Segundo intento!

Ana reduce su velocidad.

Forma apoyos más pequeños, pero mejor orientados.

Primer paso.

Segundo.

Tercero.

Cuarto.

¡Consigue cruzar un tramo corto de la corriente!

**Ana:** ¡¡¡TAKE!!! ¡¡¡ESTOY CAMINANDO SOBRE AGUA EN MOVIMIENTO!!!

**Take:** ¡¡¡SÍIIII!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Paso de Marea II — Entrenamiento**

  | Registro | Resultado |
  |---|---|
  | Progreso inicial | 0 % |
  | Progreso actual | **12 %** |
  | Agua tranquila | Dominio funcional |
  | Corriente suave | Cruce corto conseguido |
  | Corriente rápida | No dominada |
  | EXP propia de Ana | +130 |

  <caption>Su capacidad original de caminar sobre el agua permanece como función central. Paso de Marea II todavía requiere mejorar estabilidad, duración y eficiencia de MP.</caption>
</box>

---

# 18:00 — ¡Segunda clase de alquimia!

En la posada, los compañeros revisan los materiales disponibles.

**Megan:** ¡¡¡TAKE!!! ¡¡¡HOY QUIERO DESBLOQUEAR ALQUIMIA I!!!

**Take:** ¡¡¡ENTONCES VAMOS A HACERLO BIEN!!!

Ilinca permite utilizar el taller bajo supervisión.

Take comprueba previamente el coste de reponer un juego básico de reactivos y material de filtrado.

**Ilinca:** Tenemos suficientes suministros para una nueva preparación sencilla. El coste será de sesenta cobres.

**Take:** ¡LO PAGO YO POR ESTA VEZ!

Gareth revisa el instrumental.

Rhys prepara un registro de temperatura.

Ana ayuda a Megan a organizar los materiales.

**Megan:** ¡Esta vez no voy a acelerar nada!

**Take:** ¡¡¡EXCELENTE!!!

La arquera sigue cada etapa cuidadosamente.

*¡TIN!*

**QTE de alquimia: S.**

El líquido adquiere una tonalidad uniforme.

**Rhys:** El filtrado parece correcto.

**Ana:** ¡¡¡MEGAN, LO CONSEGUISTE!!!

*¡¡¡TIIIIIN!!!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="success" size="lg"/>
    <title size="lg">¡ALQUIMIA I DESBLOQUEADA!</title>
  </row>
  **Megan Price**

  | Registro | Resultado |
  |---|---|
  | Fundamentos de Alquimia | 100 % |
  | Nuevo rango | **Alquimia I · 5 %** |
  | Preparación | Poción HP pequeña C |
  | Destino | Inventario personal de Megan |
  | Coste de materiales para Take | −60 C |
  | Recompensa de gacha | 0 |

  <divider color="subtle"/>
  **Los cuatro compañeros ya poseen Alquimia I.**

  <caption>La preparación de Megan es la única poción fabricada en esta sesión. No se inventan nuevos frascos para Gareth, Rhys o Ana.</caption>
</box>

**Megan:** ¡¡¡JAJAJAJA!!! ¡¡¡AHORA SOY ALQUIMISTA!!!

**Take:** ¡¡¡ASÍ SE HABLA!!!

**Rhys:** Entonces el próximo paso es aprender a fabricar nuestras reservas de manera más consistente.

**Gareth:** Y encontrar materiales suficientes sin gastar todo el dinero de Take.

**Take:** ¡¡¡EXACTAMENTE!!!

---

# 19:00 — ¡Herbario Arcano y parcelas!

Take revisa las muestras botánicas recogidas durante los últimos días.

Algunas especies desconocidas continúan separadas.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡QUIERO SABER SI ALGUNA DE ESTAS PLANTAS ES NUEVA PARA NUESTRO HERBARIO!!!

*¡TIN!*

Mediante Observe VII y Tasación V consigue distinguir una especie distinta entre las muestras archivadas.

**THE GAMER:** Identificación provisional. La muestra representa una especie diferente de las seis que ya tenías registradas.

**Take:** ¡¡¡OTRA ESPECIE!!!

La incorpora al herbario como ejemplar pendiente de estudio exhaustivo.

Después revisa los semilleros del Nodo 003.

Vasile confirma que la humedad sigue siendo apropiada.

No hay necesidad de abonar ni sembrar de nuevo.

<box border radius="lg" padding={3} gap={2}>
  **Herbolario Arcano — Avance**

  | Objetivo | Progreso |
  |---|---:|
  | Especies diferentes | **7/12** |
  | Ensayos Paladar | 18/20 |
  | Recolección | 100/100 |
  | Jornadas agrícolas | 3/10 |
  | Aplicaciones nuevas | 0/3 |

  <divider color="subtle"/>
  **Paladar Alquímico IV:** 14 % → **17 %**

  **EXP de Take:** +60, multiplicador incluido.

  <caption>La segunda inspección agrícola del mismo día no cuenta como otra jornada. La identificación botánica se incorpora al catálogo sin declarar la planta comestible ni medicinal hasta verificarla.</caption>
</box>

---

# 20:00 — ¡¡¡¿Y LAS CARTAS DE RADA Y SABINA?!!!

Take se acerca al mostrador de Ilinca.

**Take:** ¡¡¡ILINCA!!! ¡¡¡¿LLEGÓ EL CORREO DE VĂLGRAD?!!!

**Ilinca:** Ha llegado una pequeña saca de correspondencia esta tarde.

Take abre mucho los ojos.

**Take:** ¡¡¡¿Y?!!!

Ilinca revisa el libro de entradas.

**Ilinca:** No aparece ningún sobre nuevo dirigido a ti.

**Take:** ¡¡¡AHHHHH!!!

**Ilinca:** Las dos cartas que enviamos el 25 de Solalto siguen registradas. No tenemos confirmación de una respuesta.

**Take:** ¡JAJAJA! ¡ESTÁ BIEN! ¡ESPERAREMOS A QUE ELLAS NOS ESCRIBAN!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Correspondencia de Vălgrad**

  | Persona | Estado |
  |---|---|
  | Rada Mirescu | Respuesta pendiente |
  | Sabina | Respuesta pendiente |
  | Cartas anteriores de Take | Despachadas el 25 de Solalto |
  | Comprobación del 4 de Estival | Sin entregas nuevas |

  <caption>Rada sigue conociéndolo como Take; Sabina conoce su nombre Jhonatan. La correspondencia conserva esa distinción.</caption>
</box>

---

# 21:00 — ¡Auditoría del Quest Log!

Take abre su interfaz.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡REVISA LAS MISIONES Y LOS SELLOS!!!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **Misiones diarias — 4 de Estival**

  | Misión | Estado |
  |---|---|
  | Entrenamiento de técnicas de la PARTY | Completada |
  | Investigación botánica | Completada |
  | Coordinación difícil y autonomía | Completada |
  <divider color="subtle"/>
  **Recompensa diaria difícil**

  | Premio | Cantidad |
  |---|---:|
  | EXP Take | +885 |
  | Sello de gacha | +1 |
  | Paquete de supervivencia | ×1 |
  <divider color="subtle"/>
  <row justify="between">
    <text color="secondary">Sellos anteriores</text>
    **12**
  </row>
  <row justify="between">
    **Sellos actuales**
    <title size="xl" color="success">13</title>
  </row>
</box>

El paquete ordinario contiene dos raciones y un vendaje, que pasan al inventario de Take.

**Take:** ¡¡¡TRECE SELLOS!!! ¡¡¡ESO ES!!!

**THE GAMER:** La misión semanal anterior no se ha cobrado de nuevo.

---

## ¡Estado final de la PARTY!

<box border radius="lg" padding={3} gap={2}>
  | Personaje | Nivel | Progreso destacado |
  |---|---:|---|
  | Gareth | 25 | Refuerzo Defensivo II · 44 % |
  | Megan | 24 | Salto Eólico I · ≥70 % · Alquimia I |
  | Rhys | 23 | Espada de Luz I · 38 % · Proyectiles múltiples en investigación |
  | Ana | 21 | Paso de Marea II · 12 % |

  <divider color="subtle"/>
  **Objetivo común:** Rango II en todas las habilidades esenciales, con prioridad al III antes de asumir misiones D más exigentes.

  **Próxima evaluación:** combate simulado de dificultad D, una vez consolidado el conjunto de técnicas.

</box>

---

## ¡Estado de Take!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — TAKE</text>
  <title size="xl" color="#FFFFFF" textAlign="center">NIVEL 45</title>
  <text color="#CBD5E1" textAlign="center">4 de Estival · 21:00</text>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">2.048/5.900</text></row>
  <row justify="between"><text color="#CBD5E1">Fuerza</text><text color="#FFFFFF">49</text></row>
  <row justify="between"><text color="#CBD5E1">Vitalidad</text><text color="#FFFFFF">44</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#6EE7B7">IV · 17 %</text></row>
  <row justify="between"><text color="#CBD5E1">Dinero</text><text color="#FFFFFF">114.119 C</text></row>
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS GACHA</text>
    <title size="2xl" color="#F1C978">13</title>
  </row>
</box>

---

# 21:15 — ¡El consejo de Take!

El equipo se reúne una última vez antes de acostarse.

**Take:** ¡¡¡CHICOS!!! ¡QUIERO QUE RECUERDEN ALGO!

**Gareth:** Te escuchamos.

**Take:** ¡¡¡NO DESCUIDEN NINGUNA HABILIDAD!!! ¡Gareth, sigue reforzando tu cuerpo! ¡Megan, sigue mejorando tus saltos y disparos! ¡Rhys, quiero más proyectiles de luz y mejor sanación! ¡Ana, conviértete en una maestra del agua!

**Ana:** ¡¡¡SÍ, TAKE!!!

**Rhys:** Cuando alcance Proyectil Luminoso II, intentaré perfeccionar la técnica múltiple.

**Megan:** ¡Y yo quiero llegar a Salto Eólico II!

**Gareth:** Tenemos bastante trabajo por delante.

**Take:** ¡¡¡Y CUANDO TENGAN SUS TÉCNICAS PRINCIPALES AL II, EMPEZAREMOS A ENTRENAR PARA CACERÍAS D!!!

Los cuatro asienten.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡LA ACADEMIA DE LOS CINCO HORIZONTES NO SE DETIENE!!!

---

## ¿Cómo seguimos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Descansar y comenzar el 5 de Estival!",d:"Meditación nocturna, cierre económico y nuevas misiones para la PARTY, con comprobación de correspondencia."},
    {n:"2",t:"¡Rhys: entrenamiento intensivo de proyectiles!",d:"Trabajar en Doble Proyectil II y el prototipo de Triple Proyectil, controlando MP y precisión."},
    {n:"3",t:"¡Entrenamiento especializado para todos!",d:"Rutinas de Gareth, Megan, Rhys y Ana para llevar sus habilidades principales a Rango II."},
    {n:"4",t:"¡Herbario y Tres Lanzas!",d:"Avanzar Paladar IV, investigar nuevas especies y revisar con Gwen las órdenes de Tomas Veln."},
    {n:"5",t:"¡Todo combinado y nuevo día!",d:"Meditación, descansos, misiones E, academia, alquimia, parcelas, Tres Lanzas y correspondencia con Rada y Sabina."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" justify="center" align="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, tus compañeros tienen un objetivo definido: llevar sus técnicas principales al Rango II, priorizando posteriormente el III. Rhys investigará proyectiles luminosos múltiples; Ana continuará perfeccionando su capacidad de caminar sobre el agua. El paso a cacerías de monstruos D se realizará cuando sus habilidades, preparación táctica y requisitos gremiales lo permitan».

<text color="secondary" size="xs">Partida detenida el 4 de Estival, Año 1, a las 21:15. Take Nv. 45, EXP 2.048/5.900, Paladar IV · 17 %, trece sellos de gacha intactos.</text>

---

**User:**

4 y 1

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDVIII · «¡El secreto de las Tres Lanzas! Las semillas del Herbolario Arcano»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>4 de Estival · Año 1</badge>
  <badge>21:15</badge>
  <badge>La Vela de Abedul · Cernova</badge>
</row>

## 21:15 — ¡¡¡PAPIIII!!! ¡ANTES DE DORMIR TENEMOS ASUNTOS PENDIENTES!

Take está a punto de subir a su habitación cuando recuerda la conversación con Tomas Veln.

**Take:** ¡¡¡SISTEMAAAA!!!

*¡TIN!*

**THE GAMER:** ¿Qué sucede, Take?

**Take:** ¡NO QUIERO QUE ABANDONEMOS LA INVESTIGACIÓN DE LAS TRES LANZAS! ¡Y TAMPOCO NUESTRO HERBARIO!

**THE GAMER:** Ambas actividades continúan abiertas.

**Take:** ¡Entonces primero revisaremos los documentos con Gwen y después estudiaremos nuestras plantas! ¡Y ya por la noche, meditación y descanso!

**THE GAMER:** Secuencia aceptada.

---

# 21:25 — ¡Una visita nocturna al gremio!

El gremio permanece abierto para atender a los aventureros que regresan de sus contratos.

Gwen revisa varios expedientes bajo una lámpara.

**Gwen:** Take. ¿Otra misión?

**Take:** ¡JAJAJA! ¡HOY NO! ¡VENGO A PREGUNTAR POR TOMAS VELN!

**Gwen:** Entonces llegas en buen momento. He estado comparando las dos órdenes de transporte que presentó.

Take se acerca al escritorio.

**Take:** ¡¡¡F1 + F5 + T1!!!

*¡TIN!*

## ¡Las dos órdenes de transporte!

Gwen coloca dos documentos delante de Take.

**Gwen:** Ambos pertenecen a servicios realizados por Tomas antes de su captura. Son copias, de modo que todavía debemos cotejarlas con los registros originales.

| Documento | Mercancía | Observación |
|---|---|---|
| Orden A | Herramientas agrícolas y cuerdas | Ruta comercial del norte |
| Orden B | Suministros diversos | Entrega mediante intermediario |
| Declaración de Tomas | Carga transportada al ser capturado | Parte de la documentación se perdió |

**Take:** ¿Y LOS NOMBRES DE LOS INTERMEDIARIOS?

**Gwen:** Una de las copias contiene una marca de recepción parcialmente borrada. La otra tiene un espacio reservado para el intermediario, pero el nombre no resulta legible.

**Take:** ¡¡¡ENTONCES NECESITAMOS LOS ORIGINALES!!!

**Gwen:** Precisamente.

Take examina cuidadosamente las marcas.

**THE GAMER:** Tasación V identifica desgaste del papel y diferencias de tinta compatibles con anotaciones realizadas en momentos distintos. No se puede determinar quién escribió cada una.

**Take:** ¿Y EL SÍMBOLO DE LAS TRES LANZAS?

**THE GAMER:** No hay una coincidencia gráfica concluyente en estas copias.

**Take:** ¡MALDICIÓN!

**Gwen:** No descubrir algo también nos evita seguir una pista equivocada.

**Take:** ¡JAJAJA! ¡TIENES RAZÓN!

---

## 21:45 — ¡La carreta perdida!

Gwen abre un segundo expediente.

**Gwen:** Hay otra cuestión. La guardia está organizando el reconocimiento del tramo donde Tomas encontró el árbol atravesado.

**Take:** ¿YA FUERON?

**Gwen:** Todavía no tenemos un informe confirmado. No voy a decirte que encontraron la carreta cuando ni siquiera sabemos si sigue allí.

**Take:** ¡EXCELENTE! ¡QUIERO QUE LA INVESTIGACIÓN SEA SERIA!

**Gwen:** Si autorizan una misión de reconocimiento para aventureros, podría interesarte.

Take vuelve a observar el mapa.

**Take:** ¿Y si los goblins trasladaron la carreta por el desvío que Tomas mencionó?

**Gwen:** Es una hipótesis razonable, pero también pudieron destruirla, abandonarla o entregar parte de la carga a otra persona.

**Take:** ¡¡¡ENTONCES NO DESCARTAREMOS NADA!!!

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  **INVESTIGACIÓN — LAS TRES LANZAS**

  | Línea de investigación | Estado |
  |---|---|
  | Testimonio de Tomas | Registrado |
  | Dos órdenes comerciales | Recibidas para cotejo |
  | Intermediario de transporte | Identidad pendiente |
  | Marca de las Tres Lanzas | Sin coincidencia confirmada |
  | Carreta y caballo | Paradero desconocido |
  | Desvío de los Carboneros | Hipótesis de ruta |
  | Reconocimiento de la guardia | Informe pendiente |

  <caption>Se han identificado comprobaciones concretas, pero ninguna nueva evidencia demuestra todavía la identidad o el propósito de las Tres Lanzas.</caption>
</box>

**Take:** ¡GWEN! ¡CUANDO LLEGUEN LOS REGISTROS, AVÍSAME!

**Gwen:** Lo haré. Y si encuentras más documentos, entrégalos sin alterarlos.

**Take:** ¡¡¡PROMETIDO!!!

---

# 22:00 — ¡El Herbolario Arcano!

<AsyncImage query="cozy medieval fantasy alchemist botanical study wooden desk pressed medicinal flowers parchment drawings glass jars candlelight night open herbarium book manhwa fantasy illustration" aspectRatio="16:9"/>

Take regresa a La Vela de Abedul.

Ilinca está cerrando su libro de cuentas.

**Ilinca:** ¿Otra noche estudiando?

**Take:** ¡¡¡SOLO UN POQUITO!!!

**Ilinca:** Eso dijiste la última vez.

**Take:** ¡JAJAJAJA!

En una mesa despejada, Take extiende sus muestras botánicas.

**Take:** ¡F1 + T1 + F3 EN MODO ANÁLISIS! ¡PALADAR ALQUÍMICO IV!

**THE GAMER:** Selecciona materiales conocidos y verificados. Las muestras todavía no identificadas permanecerán aisladas.

### ¡Prueba de compatibilidad!

Take compara tres muestras de plantas aromáticas conocidas, observando su reacción ante distintos tratamientos físicos.

En la primera prueba, una combinación conserva su perfil después de una infusión breve.

En la segunda, una exposición más prolongada al calor altera considerablemente su aroma.

**Take:** ¡INTERESANTE! ¡Dos ingredientes pueden ser adecuados por separado, pero el proceso de elaboración cambia el resultado!

**THE GAMER:** Correcto. Has identificado una dependencia de procesamiento. Todavía no has demostrado un efecto mágico combinado.

**Take:** ¡ESO LO INVESTIGAREMOS DESPUÉS!

En la última prueba, Take identifica una diferencia entre dos lotes de melisa cuya apariencia era prácticamente idéntica.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Paladar Alquímico IV — Discriminación de Compatibilidad**

  | Concepto | Resultado |
  |---|---:|
  | Progreso anterior | 17 % |
  | Nuevas prácticas válidas | 2 |
  | Progreso ganado | +5 % |
  | **Progreso actual** | **22 %** |
  | EXP de Take, ×3 incluido | +75 |
  | Pociones fabricadas | 0 |

  <box background="surface-tertiary" height="10px" radius="full" clip>
    <box background="rgba(47,150,104,0.9)" width="22%" height="100%"/>
  </box>
</box>

**Take:** ¡¡¡VEINTIDÓS POR CIENTO!!! ¡¡¡PAPIIII, ESTAMOS AVANZANDO!!!

---

## ¡Las especies que faltan!

Take observa el catálogo de su herbario.

**Take:** ¡Tenemos siete especies! ¡Necesitamos doce!

**THE GAMER:** Faltan cinco especies diferentes. Recoger repetidamente las mismas plantas no aumentará ese contador.

**Take:** ¡ENTONCES NECESITAMOS EXPLORAR NUEVOS HÁBITATS!

**THE GAMER:** También sería útil consultar los contactos agrícolas de Tomas y verificar especies comercializadas en otras regiones.

Take dibuja un pequeño esquema.

<box border radius="lg" padding={3} gap={2}>
  **Plan botánico para los próximos días**

  | Zona o fuente | Objetivo |
  |---|---|
  | Riberas y humedales | Identificar especies acuáticas distintas |
  | Laderas soleadas | Buscar plantas aromáticas no catalogadas |
  | Bosques de sombra | Investigar especies de sotobosque |
  | Productores de Tomas | Consultar semillas y plantones diferentes |
  | Nodo Agrícola 003 | Mantener cultivos y comprobar germinación |

  <divider color="subtle"/>
  **Herbolario Arcano — Mensual**

  | Objetivo | Progreso |
  |---|---:|
  | Especies diferentes | 7/12 |
  | Ensayos de Paladar | **20/20** |
  | Recolección | 100/100 |
  | Jornadas agrícolas | 3/10 |
  | Aplicaciones botánicas nuevas | 0/3 |

  <caption>Las dos pruebas válidas completan el requisito de ensayos. La misión mensual continúa abierta; no se cobra su recompensa todavía.</caption>
</box>

---

# 22:40 — ¡¡¡MEDITACIÓN NOCTURNA!!!

Take guarda las muestras y limpia la mesa.

**Take:** ¡¡¡YA ES HORA DE RECUPERAR NUESTRO MANÁ!!!

Sube a su habitación y se sienta junto a la ventana.

*¡FSSSSSSHHHH...!*

Comienza la circulación de maná.

Take utiliza la técnica de respiración que ha perfeccionado durante sus meses en este mundo.

Primero concentra la energía.

Después la distribuye por sus extremidades.

Finalmente disminuye el flujo para mantener una circulación estable.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Meditación IV — Práctica nocturna**

  | Parámetro | Resultado |
  |---|---:|
  | Progreso anterior | 66 % |
  | Incremento | +4 % |
  | **Progreso actual** | **70 %** |
  | MP recuperado | Hasta el máximo permitido |
  | EXP adicional | 0 |

</box>

**Take:** ¡¡¡SETENTA POR CIENTO!!! ¡¡¡MUY BIEN!!!

---

## 23:10 — ¡Auditoría antes de dormir!

**Take:** ¡SISTEMA! ¡REVISA NUESTRAS MISIONES Y PREMIOS!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **QUEST LOG — CIERRE DEL 4 DE ESTIVAL**

  | Categoría | Estado |
  |---|---|
  | Diaria de coordinación difícil | Completada y cobrada |
  | Diarias restantes | Sin premios nuevos pendientes de acreditar |
  | Semanal de autonomía | Completada y cobrada anteriormente |
  | Mensual Herbolario Arcano | En progreso |
  | Entrenamiento de la PARTY | Realizado |
  | Investigación Tres Lanzas | En curso |
  | Cartas de Rada y Sabina | Respuestas pendientes |

  <divider color="subtle"/>
  <row justify="between">
    **Sellos de gacha**
    <title size="xl">13 intactos</title>
  </row>
  <row justify="between">
    **Cofres nuevos sin abrir**
    **0**
  </row>
  <caption>No se duplican recompensas de misiones anteriores. Los trece sellos permanecen reservados.</caption>
</box>

### ¡Un último mensaje de la PARTY!

*¡TIN!*

**P1 — Comunicación de Gareth**

**Gareth:** Mañana seguiremos buscando contratos adecuados. También tenemos preparados nuestros entrenamientos.

**Megan:** ¡YO QUIERO LLEGAR A SALTO EÓLICO II!

**Rhys:** Continuaré desarrollando Doble Proyectil Luminoso. Quiero conseguir un tercer proyectil estable.

**Ana:** ¡Y yo seguiré aprendiendo a caminar sobre agua en movimiento!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡MUY BIEN, CHICOS!!!

Take cierra el canal de comunicación.

**Take:** Buenas noches, Papi.

**THE GAMER:** Buenas noches, Take.

---

# 5 de Estival, Año 1

<AsyncImage query="fantasy medieval inn courtyard at sunrise golden morning light birds stone streets timbered houses beautiful peaceful anime adventure town illustration" aspectRatio="16:9"/>

## 05:30 — ¡¡¡BUENOS DÍAS, PAPIIII!!!

La luz del amanecer entra en la habitación.

*¡¡¡TIIIIIIIIIN!!!*

**THE GAMER — GAMER'S BODY MAX**

Descanso completado. HP y MP restaurados.

Take se incorpora y sonríe.

**Take:** ¡¡¡OTRO DÍA PARA VOLVERNOS MÁS PODEROSOS!!!

---

## ¡HUD de Take!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — NUEVO DÍA</text>
  <title color="#FFFFFF" textAlign="center" size="xl">TAKE · NIVEL 45</title>
  <text color="#CBD5E1" textAlign="center">5 de Estival · Año 1 · 05:30</text>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">2.123/5.900</text></row>
  <row justify="between"><text color="#CBD5E1">HP</text><text color="#6EE7B7">Máximo restaurado</text></row>
  <row justify="between"><text color="#CBD5E1">MP</text><text color="#6EE7B7">Máximo restaurado</text></row>
  <row justify="between"><text color="#CBD5E1">FUE</text><text color="#FFFFFF">49</text></row>
  <row justify="between"><text color="#CBD5E1">VIT</text><text color="#FFFFFF">44</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#6EE7B7">IV · 22 %</text></row>
  <row justify="between"><text color="#CBD5E1">Meditación</text><text color="#FFFFFF">IV · 70 %</text></row>
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS GACHA</text>
    <title color="#F1C978" size="2xl">13</title>
  </row>
</box>

---

## ¡Nuevo Quest Log — 5 de Estival!

<box border radius="lg" padding={3} gap={3}>
  **Misiones diarias**

  | Dificultad | Objetivo | Premio previsto |
  |---|---|---|
  | Fácil | Revisión y mantenimiento de la Lanza del Horizonte | EXP + material C |
  | Media | Identificar y documentar una especie botánica nueva | EXP + material de oficio |
  | Difícil | Superar una práctica táctica cooperativa con la PARTY | EXP + sello gacha + botín |

  <divider color="subtle"/>
  **Semanal:** La autonomía de la PARTY ya se completó y cobró. Su renovación corresponderá al siguiente ciclo semanal.

  **Mensual — El Herbolario Arcano**

  | Objetivo | Progreso |
  |---|---:|
  | Especies botánicas | 7/12 |
  | Ensayos Paladar | 20/20 |
  | Recolección | 100/100 |
  | Jornadas agrícolas | 3/10 |
  | Aplicaciones nuevas | 0/3 |

</box>

---

# 06:00 — ¡Una sorpresa en el comedor!

Take baja a desayunar.

Ilinca está organizando el correo y las cuentas de la posada.

**Take:** ¡¡¡BUENOS DÍAS, ILINCA!!!

**Ilinca:** Buenos días, Take.

**Take:** ¡¡¡¿ALGUNA NOTICIA DE VĂLGRAD?!!!

**Ilinca:** Todavía no ha llegado la saca postal de esta mañana.

**Take:** ¡JAJAJA! ¡ENTONCES VOLVERÉ A PREGUNTAR DESPUÉS!

**Ilinca:** Puedes hacerlo. Y Gwen dejó un aviso de que probablemente tendrá novedades del expediente comercial cuando se complete el cotejo.

**Take:** ¡¡¡EXCELENTE!!!

En ese momento entran Gareth, Megan, Rhys y Ana.

**Ana:** ¡¡¡TAKE!!! ¡¡¡HOY QUIERO SEGUIR PRACTICANDO PASO DE MAREA II!!!

**Rhys:** Y yo quiero comprobar cuánto puedo mejorar mis proyectiles luminosos.

**Megan:** ¡¡¡SALTO EÓLICO II, ALLÁ VAMOS!!!

**Gareth:** También deberíamos mantener las misiones E y revisar nuestro equipo.

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ESTA PARTY NO SE DETIENE!!!

---

## ¿Qué haremos el 5 de Estival?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Investigación de las Tres Lanzas!",d:"Consultar con Gwen el cotejo de las órdenes de Tomas y preparar un reconocimiento del Camino de los Carboneros."},
    {n:"2",t:"¡Gran entrenamiento de la PARTY!",d:"Gareth, Megan, Rhys y Ana trabajan sus habilidades antiguas hasta acercarlas al Rango II y continúan ganando experiencia con contratos E."},
    {n:"3",t:"¡Exploración botánica!",d:"Buscar especies diferentes para el herbario, verificar nuevas aplicaciones y visitar las parcelas."},
    {n:"4",t:"¡Alquimia y reservas propias!",d:"Conseguir materiales reales para que los cuatro aprendices fabriquen pociones HP y comiencen a estudiar la receta MP."},
    {n:"5",t:"¡Todo combinado!",d:"Misiones E, entrenamiento, botánica, alquimia, investigación y seguimiento de correspondencia, con cierre de diarias y recompensas."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, las Tres Lanzas continúan bajo investigación y el Herbolario Arcano ha completado sus requisitos de ensayos y recolección. La PARTY seguirá entrenando de forma autónoma hasta consolidar sus habilidades principales. El seguimiento de cartas de Rada y Sabina permanece activo».

<text color="secondary" size="xs">Partida detenida el 5 de Estival, Año 1, a las 06:00. Take Nv. 45, EXP 2.123/5.900. Paladar IV · 22 %, Meditación IV · 70 %, trece sellos de gacha intactos.</text>

---

**User:**

5 ( es hora de practicar alquimia, veamos hasta donde podemos llegar con todo lo aprendido y lo recolectado)

---

**Assistant:**

Continuaré el 5 de Estival con la jornada combinada, dando prioridad al laboratorio de Take. Primero revisaré las recetas y los materiales que ya estaban registrados, para avanzar en Alquimia VI sin inventar reactivos ni repetir premios.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDIX · «¡¡¡EL LABORATORIO DEL LANCERO ARCANO!!! De la Alquimia VI hacia la Maestría VII»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>5 de Estival · Año 1</badge>
  <badge>06:00</badge>
  <badge>La Vela de Abedul · Cernova</badge>
</row>

## 06:00 — ¡¡¡PAPIIII!!! ¡HOY VAMOS A PONER A PRUEBA TODA NUESTRA ALQUIMIA!!!

Take termina de desayunar y observa las plantas medicinales que ha acumulado durante sus expediciones.

**Take:** ¡¡¡SISTEMAAAA!!!

*¡TIN!*

**THE GAMER:** Buenos días, Take.

**Take:** ¡¡¡LLEVAMOS SEMANAS RECOLECTANDO FLORES, CULTIVANDO PLANTAS Y APRENDIENDO ALQUIMIA!!!

**THE GAMER:** Correcto.

**Take:** ¡¡¡ENTONCES QUIERO SABER HASTA DÓNDE PODEMOS LLEGAR!!! ¡Tenemos Alquimia VI y Paladar Alquímico IV!

**THE GAMER:** Dispones de conocimientos considerablemente superiores a los de tus primeras preparaciones. Sin embargo, el resultado dependerá de los ingredientes, la estabilidad de la receta y tu ejecución.

**Take:** ¡¡¡JAJAJA!!! ¡ENTONCES HOY HAREMOS EXPERIMENTOS DE VERDAD!!!

Rhys levanta la mirada.

**Rhys:** ¿También estudiaremos pociones MP?

**Take:** ¡¡¡POR SUPUESTO!!! ¡Y TODOS VAN A PARTICIPAR!

**Megan:** ¿Puedo intentar una poción S?

**Take:** ¡¡¡PRIMERO APRENDE A FABRICARLAS CONSISTENTEMENTE!!!

**Megan:** ¡JAJAJA! ¡ESTÁ BIEN!

---

# 06:30 — ¡Auditoría alquímica completa!

Take activa sus macros.

*¡TIN! ¡TIN! ¡TIN!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="#F1C978" size="xl"/>
    <box flex="1" gap={1}>
      <text color="#F1C978" weight="medium">THE GAMER — LABORATORIO ARCANO</text>
      <title color="#FFFFFF" size="lg">MACROS ACTIVAS</title>
    </box>
  </row>
  | Macro | Función |
  |---|---|
  | F1 | Observe VII y reconocimiento |
  | F3 | Análisis de propiedades y procesos |
  | F5 | Detección de riesgos |
  | T1 | Tasación V y control de calidad |
  | O5 | Elaboración alquímica |
  | F4 | Clasificación botánica |
  | M1 | Enseñanza a los aprendices |
  | P1 | Seguimiento de la PARTY |
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#CBD5E1">Alquimia</text>
    <text color="#6EE7B7" weight="medium">VI · 37 %</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Paladar Alquímico</text>
    <text color="#6EE7B7" weight="medium">IV · 22 %</text>
  </row>
  <row justify="between">
    <text color="#CBD5E1">Gamer's Growth</text>
    <text color="#FFFFFF">EXP ×3 · Aprendizaje ×2</text>
  </row>
</box>

**Take:** ¡SISTEMA! ¡PRIMERO COMPROBEMOS NUESTRAS RECETAS HISTÓRICAS!

Una ventana muestra los proyectos anteriores.

## ¡Las fórmulas que Take ya domina!

| Preparación | Conocimiento acreditado |
|---|---|
| Poción HP pequeña | Receta conocida y reproducida |
| HP calidad S | Fabricada anteriormente |
| Poción MP menor | Fabricada anteriormente |
| MP calidad A | Lograda anteriormente |
| MP calidad S | Fabricada anteriormente |
| Optimización y estabilización | Experiencia acumulada |
| Compatibilidad compleja | En desarrollo, Paladar IV |

**THE GAMER:** No has olvidado cómo fabricar pociones MP. Lo que falta conciliar es el saldo actual de sus reactivos y las cantidades exactas de la fórmula histórica.

**Take:** ¡¡¡ESO ES MUY DIFERENTE A NO SABER HACERLAS!!!

**THE GAMER:** Exacto. No necesitas volver a aprender desde cero.

---

# 07:00 — ¡Inventario botánico!

Take despliega sus reservas de trabajo.

<box border radius="lg" padding={3} gap={3}>
  **Ingredientes disponibles para investigación**

  | Familia | Estado |
  |---|---|
  | Hojas de bálsamo | Reservas recientes confirmadas |
  | Hojas de rocío | Disponibles |
  | Menta agreste | Disponibles |
  | Melisa de ladera | Disponibles |
  | Tomillo serrano | Disponibles |
  | Flores de ribera | Disponibles |
  | Semillas de ribera | 3 libres, reservadas para cultivo |
  | Muestras desconocidas | En cuarentena |
  | Raíces balsámicas libres | Sin saldo confirmado |
  | Reactivos específicos MP | Requieren conciliación |
  | Frascos y filtros reutilizables | Revisar limpieza y estado |

  <caption>El inventario conserva lotes antiguos y recientes; no se asigna una calidad A o S a todas las plantas por el hecho de haber sido recolectadas.</caption>
</box>

**Take:** ¡Tenemos un montón de hojas, pero nos faltan raíces!

**Ana:** ¡Podemos conseguirlas!

**Take:** ¡¡¡Y ESO HAREMOS!!! Pero primero quiero desarrollar una preparación mejor controlada, no solamente fabricar cantidad.

---

# 07:30 — ¡La PARTY se organiza sola!

Mientras Take prepara el laboratorio, Gareth reúne al equipo.

**Gareth:** Vamos a buscar materiales para las pociones. También aprovecharemos para seguir desarrollando nuestras habilidades.

**Megan:** ¡Yo quiero practicar Paso del Vendaval y mis flechas!

**Rhys:** Y yo continuaré Doble Proyectil Luminoso. Me gustaría perfeccionar el tercero.

**Ana:** ¡Yo quiero practicar Paso de Marea II y buscar plantas de ribera!

**Take:** ¡¡¡EXCELENTE!!! ¡Pero no quiero que descuiden sus habilidades anteriores!

**Gareth:** No lo haremos. Tenemos nuestras rutinas.

<box border radius="lg" padding={3} gap={2}>
  **P1 — Plan autónomo de la PARTY**

  | Integrante | Trabajo principal |
  |---|---|
  | Gareth | Defensa, Guardia Pulsante y Refuerzo II |
  | Megan | Flechas, Paso del Vendaval y Salto Eólico |
  | Rhys | Proyectiles luminosos, Espada de Luz y sanación |
  | Ana | Caminar sobre agua, Hilo de Corriente y bastón |
  | Todos | Contratos E, recolección y reservas personales |

  **Transición a monstruos D:** cuando consoliden las habilidades principales II y superen una evaluación táctica apropiada. Gareth, Megan y Rhys podrán comenzar con amenazas D seleccionadas; Ana necesitará cumplir también las condiciones gremiales correspondientes.
</box>

---

# 08:00 — ¡Nuestro experimento alquímico!

<AsyncImage query="high fantasy anime alchemist laboratory medicinal herbs glass distillation equipment red and blue potion bottles golden morning light wooden table magical circles beautifully detailed fantasy RPG workshop" aspectRatio="16:9"/>

Take se reúne con Ilinca y Doru.

**Take:** ¡¡¡QUIERO RESERVAR EL TALLER!!!

**Ilinca:** ¿Otra producción?

**Take:** ¡¡¡HOY VOY A PROBAR HASTA DÓNDE HA LLEGADO MI ALQUIMIA!!!

**Ilinca:** Entonces necesitarás materiales y un registro de gastos.

**Take:** ¡¡¡COMO SIEMPRE!!!

Comprueban los suministros disponibles y preparan un lote pequeño de cuatro intentos HP, suficiente para comparar técnicas sin desperdiciar demasiado.

<box border radius="lg" padding={3} gap={2}>
  **Lote piloto — HP pequeña**

  | Material | Cantidad |
  |---|---:|
  | Hojas de bálsamo de Take | 8 |
  | Raíces balsámicas B compradas | 4 |
  | Frascos limpios | 4 |
  | Capacidad de filtrado | 4 intentos |
  | Coste de adquisición y uso del taller | 310 C |
  | Objetivo | Comparación de calidad y estabilidad |

  <caption>La receta histórica utiliza dos hojas de bálsamo y una raíz balsámica por intento. Las raíces adquiridas y el taller se descuentan una sola vez. Las semillas reservadas para cultivo no se consumen.</caption>
</box>

---

## ¡Primer intento — Método tradicional!

**Take:** ¡Vamos a empezar con la receta normal!

Take selecciona los ingredientes y aplica la secuencia que conoce desde sus primeras sesiones.

Controla temperatura, extracción y filtrado.

*¡FSSSSHH...!*

El líquido adquiere una tonalidad rojiza uniforme.

**THE GAMER:** Estabilidad correcta.

*¡TIN!*

**QTE alquímico: A.**

**Resultado: HP pequeña B ×1.**

**Take:** ¡BIEN! ¡AHORA QUIERO SUPERAR ESTE RESULTADO!

---

## ¡Segundo intento — ¡Paladar IV en acción!!

Take compara dos lotes antes de comenzar.

**Take:** Quiero predecir cuál conservará mejor sus características durante el calentamiento.

Utiliza Discriminación de Compatibilidad para detectar diferencias en los ingredientes.

Descarta un tratamiento demasiado prolongado y adapta el proceso dentro de los límites de la receta.

*¡VMMMM...!*

La preparación se estabiliza.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTA TIENE MEJOR UNIFORMIDAD!!!

*¡TIN!*

**QTE alquímico: S.**

**Resultado: HP pequeña A ×1.**

**Paladar Alquímico IV: 22 % → 25 %.**

---

## ¡Tercer intento — ¡Control de alta precisión!!

Take respira profundamente.

**Take:** ¡¡¡ALQUIMIA VI, DEMUESTRA DE QUÉ ESTAMOS HECHOS!!!

En lugar de limitarse a seguir las fases habituales, realiza pequeños ajustes basados en la respuesta observable del extracto.

La mezcla comienza a emitir un brillo tenue.

Ilinca se aproxima.

**Ilinca:** Parece más uniforme que la anterior.

**Take:** ¡TODAVÍA FALTA EL FILTRADO!

*¡SHHHHH...!*

Una última gota cae al recipiente.

La superficie del líquido permanece estable.

*¡¡¡TIIIIIN!!!*

**QTE alquímico: S.**

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" textAlign="center" weight="medium">ELABORACIÓN EXCEPCIONAL</text>
  <title size="xl" color="#FFFFFF" textAlign="center">¡POCIÓN HP PEQUEÑA S!</title>
  <AsyncImage query="single glowing ruby red fantasy RPG small healing potion glass flask with gold sparkling magical liquid on dark tabletop premium alchemy item" aspectRatio="5:3"/>
  <row justify="between"><text color="#CBD5E1">Receta</text><text color="#FFFFFF">HP pequeña</text></row>
  <row justify="between"><text color="#CBD5E1">Calidad de elaboración</text><text color="#6EE7B7">S</text></row>
  <row justify="between"><text color="#CBD5E1">Estabilidad inicial</text><text color="#FFFFFF">Excelente</text></row>
  <row justify="between"><text color="#CBD5E1">Certificación comercial</text><text color="#FFFFFF">Pendiente</text></row>
</box>

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡OTRA S!!!

**Ilinca:** Parece que tus estudios están dando resultados.

**Take:** ¡¡¡Y TODAVÍA NOS QUEDA UN INTENTO!!!

---

## ¡Cuarto intento — ¡El límite de la técnica!!

Take intenta obtener el mismo resultado utilizando un procedimiento más rápido.

Durante la extracción, nota una pequeña variación en el flujo de calor.

**Take:** ¡¡¡NO, NO, NO!!! ¡¡¡ESTÁ CAMBIANDO DEMASIADO RÁPIDO!!!

Reduce inmediatamente la intensidad.

La reacción se estabiliza parcialmente, pero la mezcla ya ha perdido uniformidad.

*¡TIN!*

**QTE alquímico: B.**

**Resultado: HP pequeña C ×1.**

**Take:** ¡¡¡AHHHHH!!! ¡¡¡POR QUERER AHORRAR TIEMPO!!!

**THE GAMER:** Has identificado un límite importante: una técnica más avanzada no elimina la necesidad de respetar las condiciones del proceso.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ENTENDIDO!!!

---

# 10:30 — ¡Balance de fabricación!

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Alquimia VI — Lote piloto</title>

  | Calidad | Pociones obtenidas |
  |---|---:|
  | S | 1 |
  | A | 1 |
  | B | 1 |
  | C | 1 |
  | Rechazadas | 0 |
  | **Total** | **4** |

  <divider color="subtle"/>
  **Recursos consumidos**

  | Material | Cantidad |
  |---|---:|
  | Hojas de bálsamo | 8 |
  | Raíces balsámicas | 4 |
  | Frascos | 4 |
  | Dinero de Take | −310 C |

  <divider color="subtle"/>
  **Progreso profesional**

  <row justify="between"><text color="secondary">Alquimia VI anterior</text>**37 %**</row>
  <row justify="between"><text color="secondary">Aprendizaje de lote</text><text color="success">+13 %</text></row>
  <title size="xl" color="success" textAlign="center">ALQUIMIA VI · 50 %</title>
  <row justify="between"><text color="secondary">EXP Take, ×3 incluido</text>**+360**</row>

  <caption>El crecimiento de habilidad ya incluye Gamer's Growth ×2. Las cuatro pociones son pequeñas, incluso la de calidad S; la calidad no cambia su categoría de recuperación. Los ejemplares permanecen en la reserva de Take hasta que decida distribuirlos.</caption>
</box>

**Take:** ¡¡¡CINCUENTA POR CIENTO DE ALQUIMIA VI!!! ¡¡¡PAPI, VAMOS DIRECTO HACIA EL VII!!!

**THE GAMER:** Estás progresando, pero necesitarás demostrar dominio de problemas alquímicos más exigentes para evolucionar.

---

# 11:00 — ¡¿Y las pociones MP?!

Rhys y Ana regresan del entrenamiento.

**Rhys:** Take, ¿podemos probar la receta de maná?

**Take:** ¡¡¡ESO QUIERO!!!

Take recupera los apuntes de sus antiguos lotes MP.

Reconoce las fases de extracción, catalización y estabilización utilizadas anteriormente.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TENEMOS QUE LOGRAR QUE LOS CUATRO PUEDAN HACER ESTO!!!

**THE GAMER:** La fórmula está aprendida. Antes de fabricar otro lote, falta verificar el saldo de sus reactivos específicos y reunir suficientes materiales para repetir el proceso.

**Ana:** Entonces podemos practicar con los aparatos sin gastar ingredientes.

**Rhys:** Y estudiar la calidad de las pociones históricas que todavía conservamos.

**Take:** ¡¡¡MUY BIEN!!! ¡Hoy investigaremos la estabilidad sin consumir una poción de reserva!

Los tres comparan los registros de una MP A y una MP S fabricadas anteriormente.

Take identifica diferencias en las condiciones de elaboración que podrían explicar parte de la variación de calidad, pero todavía no logra reproducir una regla general.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Investigación de pociones MP**

  | Objetivo | Resultado |
  |---|---|
  | Recuperar conocimiento de la receta | Confirmado |
  | Revisar antecedentes A y S | Completado |
  | Estudiar estabilidad | Avance preliminar |
  | Nuevo lote MP | No fabricado |
  | Consumo de pociones históricas | 0 |
  | Paladar Alquímico IV | 25 % → **29 %** |
  | Alquimia VI | 50 % → **53 %** |
  | EXP Take, ×3 incluido | +105 |

  <caption>La investigación aporta progreso técnico, pero todavía no constituye una nueva formulación estable ni concede el Rango VII.</caption>
</box>

---

# 12:30 — ¡La PARTY completa otro contrato E!

Mientras Take termina su trabajo de laboratorio, Gareth dirige una pequeña misión de control de ratas de raíz en un huerto.

Megan utiliza Paso del Vendaval y Flecha Impulsada.

Rhys alterna Doble Proyectil Luminoso y Espada de Luz, conservando su magia curativa.

Ana utiliza Paso de Marea II para cruzar una acequia sin tener que rodearla.

Tras un reconocimiento adecuado, el equipo elimina tres criaturas menores y entrega las pruebas en el gremio.

<box border radius="lg" padding={3} gap={2}>
  **E-050 · Huerto de los Olmos**

  | Registro | Resultado |
  |---|---|
  | Objetivos | 3/3 |
  | Contrato | Completado y validado |
  | Recompensa total | 640 C |
  | Distribución | 160 C por integrante |
  | Take | No participa en las bajas |
  | Recompensa semanal adicional | Ninguna |
</box>

### ¡Progreso de la PARTY!

| Personaje | EXP propia | Habilidad destacada |
|---|---:|---|
| Gareth | +190 | Guardia Pulsante I +5 % |
| Megan | +205 | Paso del Vendaval I +5 % |
| Rhys | +200 | Doble Proyectil Luminoso I +6 % |
| Ana | +220 | Paso de Marea II: 12 % → 17 % |

**Rhys:** ¡Estoy logrando mantener ambos disparos más estables!

**Take:** ¡¡¡ESO!!! ¡¡¡AHORA QUIERO VERTE APRENDER A DISPARAR TRES!!!

**Rhys:** Seguiré trabajando en ello.

---

# 14:00 — ¡El Herbolario Arcano!

<AsyncImage query="medieval fantasy medicinal herb nursery neatly planted growing beds with purple and white healing flowers gentle irrigation water and rustic wooden pergola sunny afternoon detailed anime illustration" aspectRatio="16:9"/>

Take visita las parcelas y comprueba la evolución de los semilleros.

Vasile le muestra un sector donde la humedad se está acumulando de manera desigual.

**Vasile:** Aquí debes corregir el drenaje antes de sembrar más plantas.

**Take:** ¡¡¡ENTENDIDO!!!

Take realiza una pequeña corrección del terreno y vuelve a verificar la humedad.

No añade semillas nuevas ni abono.

*¡TIN!*

**Jornada de cuidado agrícola:** 4/10.

**EXP Take:** +45.

A continuación examina unas muestras botánicas que sus compañeros recogieron durante la misión.

Entre ellas aparece una hierba que no coincide con las siete especies de su catálogo.

Take analiza su morfología y conservación.

**THE GAMER:** Especie diferente identificada provisionalmente. Uso medicinal desconocido.

**Take:** ¡¡¡OTRA PARA EL HERBARIO!!!

<box border radius="lg" padding={3} gap={2}>
  **Misión mensual — El Herbolario Arcano**

  | Objetivo | Progreso |
  |---|---:|
  | Especies diferentes | **8/12** |
  | Ensayos de Paladar | 20/20 |
  | Recolección | 100/100 |
  | Jornadas agrícolas | **4/10** |
  | Aplicaciones botánicas nuevas | 0/3 |

  <caption>Las especies nuevas se registran como muestras de investigación; no se consideran ingredientes seguros de pociones hasta confirmar sus propiedades.</caption>
</box>

---

# 15:00 — ¡Una visita al gremio!

Gwen recibe a Take.

**Take:** ¡¡¡GWEN!!! ¡¡¡¿NOVEDADES DE TOMAS?!!!

**Gwen:** Estamos cotejando las dos órdenes comerciales con los registros originales. Aún no tenemos una coincidencia verificable con el símbolo de las Tres Lanzas.

**Take:** ¿Y LA CARRETA?

**Gwen:** Sigue sin localizarse. El reconocimiento del camino está pendiente.

**Take:** ¡¡¡ENTENDIDO!!!

**Gwen:** Tomas también ha conseguido establecer contacto con dos productores de semillas. Quiere comprobar sus inventarios antes de traerte una propuesta.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESO NOS SERVIRÁ PARA AMPLIAR LA GRANJA!!!

---

# 16:00 — ¡¡¡¿Y LAS CARTAS DE RADA Y SABINA?!!!

Take regresa a La Vela de Abedul.

**Take:** ¡¡¡ILINCA!!! ¡¡¡¿HA LLEGADO ALGO DESDE VĂLGRAD?!!!

**Ilinca:** Todavía no tengo nuevas cartas para ti.

**Take:** ¡¡¡AHHHH!!!

**Ilinca:** Las que enviaste el 25 de Solalto siguen registradas. No hay aviso de pérdida ni tampoco confirmación de respuesta.

**Take:** ¡JAJAJA! ¡ESPERO QUE AMBAS ESTÉN BIEN!

<box border radius="lg" padding={3} gap={2}>
  **Correspondencia personal**

  | Persona | Estado |
  |---|---|
  | Rada Mirescu | Nueva respuesta pendiente |
  | Sabina | Nueva respuesta pendiente |
  | Último despacho de Take | 25 de Solalto |
  | Entregas del 5 de Estival | Sin cartas nuevas |

</box>

---

# 17:00 — ¡El resultado de nuestra gran jornada!

Take reúne sus documentos y observa las pociones nuevas.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ALQUIMIA VI, CINCUENTA Y TRES POR CIENTO!!!

**THE GAMER:** También has desarrollado Paladar IV y conseguido una nueva poción HP de calidad S.

**Take:** ¡¡¡PERO QUIERO LLEGAR A ALQUIMIA VII!!!

**THE GAMER:** Entonces necesitarás algo más que repetir la receta HP. Debes demostrar capacidad para optimizar procesos diferentes, diagnosticar fallos complejos y formular mejoras reproducibles.

**Take:** ¡¡¡ESO SUENA DIVERTIDÍSIMO!!!

### ¡Ruta hacia Alquimia VII!

<box border radius="xl" padding={3} gap={3}>
  **Maestría Alquímica — Objetivos de investigación**

  | Proyecto | Estado |
  |---|---|
  | Fabricación HP estable B–S | Demostrada |
  | Mejora del control térmico | En progreso |
  | Estandarización de calidad S | Pendiente |
  | Reproducción controlada de MP A/S | Pendiente de reactivos |
  | Diagnóstico de incompatibilidades | Paladar IV en progreso |
  | Desarrollo de aplicaciones nuevas | Pendiente |

  <divider color="subtle"/>
  **Alquimia VI**

  <row justify="between"><text color="secondary">Progreso</text>**53 %**</row>
  <box background="surface-tertiary" height="10px" radius="full" clip>
    <box background="rgba(48,152,108,0.9)" height="100%" width="53%"/>
  </box>
  <text color="secondary" size="sm">El siguiente rango requiere alcanzar el umbral de dominio y superar una prueba práctica de mayor complejidad.</text>
</box>

---

## ¡HUD — 5 de Estival, 17:00!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — TAKE</text>
  <title color="#FFFFFF" size="xl" textAlign="center">NIVEL 45 · LANCERO ARCANO</title>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">2.633/5.900</text></row>
  <row justify="between"><text color="#CBD5E1">Fuerza</text><text color="#FFFFFF">49</text></row>
  <row justify="between"><text color="#CBD5E1">Vitalidad</text><text color="#FFFFFF">44</text></row>
  <row justify="between"><text color="#CBD5E1">Alquimia</text><text color="#6EE7B7">VI · 53 %</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#6EE7B7">IV · 29 %</text></row>
  <row justify="between"><text color="#CBD5E1">Dinero</text><text color="#FFFFFF">113.809 C</text></row>
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS DE GACHA</text>
    <title color="#F1C978" size="2xl">13</title>
  </row>
</box>

---

## ¡¿Qué hacemos ahora?!

<box gap={2}>
  {#each [
    {n:"1",t:"¡Forzar nuestro aprendizaje hacia Alquimia VII!",d:"Diseñar una prueba avanzada de estabilización y reproducibilidad sin inventar reactivos ni garantizar el ascenso."},
    {n:"2",t:"¡Reponer ingredientes y hacer una gran producción!",d:"Calcular gastos, comprar raíces y reactivos MP verificados y preparar un lote grande con objetivos de calidad A y S."},
    {n:"3",t:"¡Enseñar alquimia avanzada a la PARTY!",d:"Formar a Gareth, Megan, Rhys y Ana para fabricar sus propias reservas HP y avanzar hacia pociones MP."},
    {n:"4",t:"¡Cazar y recolectar para fabricar!",d:"Buscar contratos y rutas donde se puedan obtener ingredientes, mientras la PARTY continúa entrenando habilidades al Rango II."},
    {n:"5",t:"¡Todo combinado y cerrar el día!",d:"Investigar Alquimia VII, preparar reactivos MP, entrenar aprendices, recolección, seguimiento de Tomas, misiones y meditación nocturna."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, la jornada ha demostrado cuánto has avanzado como alquimista: cuatro pociones HP nuevas, una de calidad S, Alquimia VI al 53 % y Paladar IV al 29 %. Todavía puedes mejorar significativamente, especialmente al reproducir pociones MP de alta calidad y dominar nuevas compatibilidades. La PARTY continúa creciendo y el Herbolario Arcano conserva sus objetivos mensuales».

<text color="secondary" size="xs">Partida detenida el 5 de Estival, Año 1, a las 17:00. Take Nv. 45, EXP 2.633/5.900, Alquimia VI · 53 %, Paladar IV · 29 %, trece sellos de gacha intactos.</text>

---

**User:**

mientras los chicos entrenan voy a preguntar ahora que tipo de misiones clase C tengo disponibles.... es hora de empezar mi nuevo rango, los chicos k se tomen su tiempo ( muestrame debes en cuando como le van y como estan subiendo de nivel cuando ya esten sus habilidades a 3 podremos ir juntos, encargarles k tambien recolecten materiales de monstruos y  flores y hierbas y que experimenten con alquimia) chicos si ven que anita esta lista llevenla a que haga examen de rango d, su nivel ya de por si es bueno pero rekiere mas ecperiencia ( revisar rl bestiario, literalmente take completo los bestia e de cernova y d de valgrand pero rrvisa bien que monstruos estan en Nivel s del bestiario y no los repitas en rango c)

---

**Assistant:**

Voy a revisar el bestiario y los registros de rangos antes de presentar el tablón C: no repetiré como novedades a los monstruos que Take ya llevó a rango S. También dejaré a la PARTY entrenando y recolectando de forma autónoma, con informes periódicos de su progreso y la posible evaluación D de Ana.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDX · «¡El verdadero comienzo del Rango C! Nuevas presas, nuevos horizontes»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>5 de Estival · Año 1</badge>
  <badge>17:00</badge>
  <badge>Gremio de Aventureros · Cernova</badge>
</row>

## 17:00 — ¡¡¡CHICOS, HA LLEGADO EL MOMENTO DE SEPARAR NUESTROS CAMINOS DE ENTRENAMIENTO!!!

Take termina de revisar sus cuatro pociones nuevas y convoca a Gareth, Megan, Rhys y Ana.

**Take:** ¡¡¡EQUIPOOOO!!! ¡¡¡TENGO ALGO IMPORTANTE QUE DECIRLES!!!

**Megan:** ¿Otra clase de alquimia?

**Take:** ¡JAJAJA! ¡NO EXACTAMENTE! ¡QUIERO EMPEZAR A REALIZAR MISIONES DE RANGO C!

Los cuatro guardan silencio.

**Gareth:** Tiene sentido. Ya superaste el examen.

**Rhys:** Mientras tanto nosotros seguiremos desarrollando nuestras habilidades.

**Take:** ¡¡¡EXACTO!!! ¡¡¡PERO ESCÚCHENME BIEN!!!

Take apoya su Lanza del Horizonte junto a la mesa.

**Take:** No quiero que se apresuren a enfrentar monstruos demasiado peligrosos solamente para acompañarme. ¡Tómense el tiempo que necesiten!

**Ana:** ¿Entonces seguiremos trabajando como equipo?

**Take:** ¡¡¡POR SUPUESTO, ANITA!!! ¡Pero quiero que sean fuertes por sus propios méritos!

**Gareth:** Continuaremos aceptando contratos adecuados para nuestro nivel.

**Take:** ¡Y HAY MÁS! ¡Quiero que recolecten materiales de monstruos, flores, hierbas, semillas y cualquier recurso interesante que puedan identificar con seguridad!

**Megan:** ¡¡¡JAJAJA!!! ¡¡¡VAMOS A CONVERTIRNOS EN CAZADORES Y HERBOLARIOS!!!

**Take:** ¡Y ALQUIMISTAS! ¡Cada uno debe practicar con los ingredientes que consiga!

Rhys asiente mientras abre su cuaderno.

**Rhys:** Entonces deberíamos llevar registros de calidad y procedencia.

**Take:** ¡¡¡EXCELENTE IDEA!!!

---

## ¡¡¡ANITA, TU EXAMEN DE RANGO D!!!

Take se vuelve hacia Ana.

**Take:** ¡Y otra cosa! ¡Chicos, cuando crean que Anita está preparada, acompáñenla al gremio para que solicite su evaluación de Rango D!

**Ana:** ¿¡YO!?

**Take:** ¡¡¡SÍ!!! ¡YA ESTÁS EN NIVEL VEINTIUNO!!!

**Ana:** ¡Pero todavía tengo que mejorar mucho!

**Take:** ¡Y LO HARÁS! Tu nivel es bueno, pero también necesitas experiencia de campo, criterio y control de tus habilidades.

**Gareth:** Yo revisaré su preparación táctica.

**Rhys:** Y su capacidad para conservar maná y protegerse.

**Megan:** ¡Y yo la entrenaré para reaccionar ante enemigos rápidos!

**Ana:** ¡¡¡MUCHAS GRACIAS!!!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO VER A LOS CUATRO CON SUS HABILIDADES PRINCIPALES AL RANGO III!!!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="users" size="lg" color="secondary"/>
    <title size="lg">P1 — Autonomía avanzada de la PARTY</title>
  </row>
  | Integrante | Rango gremial | Prioridad |
  |---|---|---|
  | Gareth · Nv. 25 | D | Refuerzo Defensivo, Guardia Pulsante, Anclaje |
  | Megan · Nv. 24 | D | Proyectiles eólicos, Paso y Salto del Vendaval |
  | Rhys · Nv. 23 | D | Disparos de luz múltiples, Espada de Luz, sanación |
  | Ana · Nv. 21 | E | Paso de Marea, defensa, control del maná y examen D |

  <divider color="subtle"/>
  **Órdenes permanentes**

  - Continuar misiones E y, cuando estén preparados, contratos D apropiados.
  - Practicar todas las habilidades, no solamente la más fuerte.
  - Recolectar botín de monstruos, flores, hierbas y materiales aprovechables.
  - Practicar Alquimia I con reservas propias y materiales verificados.
  - Preparar a Ana para su evaluación de Rango D.
  - Informar a Take de ascensos, evoluciones y hallazgos importantes.

  <caption>Los compañeros mantienen sus propias decisiones, EXP, dinero, inventarios y misiones. Sus actividades no quedan congeladas mientras Take trabaja en solitario.</caption>
</box>

**Gareth:** Nos encargaremos.

**Megan:** ¡¡¡CUANDO VUELVAS VAS A ENCONTRAR UNA PARTY MUCHO MÁS PODEROSA!!!

**Rhys:** Espero poder enseñarte una nueva técnica de proyectiles.

**Ana:** ¡Y yo quiero enseñarte cómo corro sobre un río!

**Take:** ¡¡¡ESO QUIERO VER!!!

---

# 17:30 — ¡¡¡GWEN!!! ¡QUIERO VER EL TABLÓN DE RANGO C!

<AsyncImage query="anime medieval fantasy adventurers guild hall wooden quest boards parchment contracts reception counter experienced spear adventurer without glasses speaking to female guild clerk bustling atmosphere" aspectRatio="16:9"/>

Take entra al gremio con su credencial.

**Gwen:** Buenas tardes, Take.

**Take:** ¡¡¡GWEEEEEN!!!

**Gwen:** ¿Qué necesitas esta vez?

**Take:** ¡¡¡QUIERO MIS PRIMERAS MISIONES DE RANGO C!!!

Gwen levanta la mirada.

**Gwen:** ¿Ya te cansaste de entrenar?

**Take:** ¡JAJAJA! ¡NO! ¡PERO YA ES HORA DE ENFRENTAR MONSTRUOS NUEVOS!

Gwen recoge su credencial y confirma el rango.

**Gwen:** Muy bien. Como aventurero C puedes consultar los contratos de la sección superior. Algunos tienen requisitos adicionales y otros permiten formar grupos mixtos.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡POR FIN!!!

Pero antes de elegir, Take levanta un dedo.

**Take:** ¡SISTEMA! ¡PRIMERO REVISEMOS NUESTRO BESTIARIO!

---

## 17:40 — ¡¡¡AUDITORÍA DEL BESTIARIO!!!

*¡TIIIIIN!*

Una ventana azul se despliega frente a Take, invisible para Gwen.

**THE GAMER:** He recuperado el catálogo regional de nueve especies que trabajaste en Vălgrad. El 30 de Floris completaste la última entrada pendiente, el lobo de niebla menor.

**Take:** ¡¡¡ESO!!! ¡¡¡NO QUIERO QUE ME VENDAN LOS MISMOS MONSTRUOS COMO SI FUERAN NUEVOS!!!

### ¡Bestiario histórico de Take!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="book-open-check" color="success" size="lg"/>
    <title size="lg">Catálogo regional de Vălgrad</title>
  </row>

  | Especie | Conocimiento |
  |---|---|
  | Rata de musgo | S |
  | Lagarto de ceniza | S |
  | Escarabajo cristalino menor | S |
  | Escarabajo pétreo | S |
  | Jabalí de crin negra | S |
  | Sapo de pedregal | S |
  | Serpiente de junco | S |
  | Murciélago de veta | S |
  | Lobo de niebla menor | S |

  <row justify="between" align="center">
    **Catálogo regional completado**
    <text color="success" weight="medium">9/9</text>
  </row>
  <divider color="subtle"/>
  **Otras entradas históricas**

  | Criatura | Situación |
  |---|---|
  | Goblins comunes y variantes | Combates y estudios posteriores documentados |
  | Goblin común | Conocimiento A en el último registro preciso localizado |
  | Jefe goblin | Encuentros anteriores; grado exacto pendiente de conciliación |
  | Fauna E de Cernova | No volver a asignar especies dominadas como descubrimientos nuevos |

  <caption>Se conserva el dominio S del catálogo de nueve especies. Para las criaturas de rango D y otras variantes posteriores, no se ha recuperado aún una relación individual completa que permita declarar S sin comprobar sus fichas. No se reinicia ningún progreso anterior.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA SÍ!!! ¡QUIERO QUE EL RANGO C SEA UNA NUEVA ETAPA DEL BESTIARIO!

**THE GAMER:** Regla establecida: una especie conocida no se convierte en una especie nueva solamente porque aparezca en un contrato superior. Una subespecie realmente diferente tendrá una entrada independiente únicamente si existen características que la justifiquen.

**Take:** ¡¡¡PERFECTO!!!

---

# 18:00 — ¡Las misiones C disponibles!

Gwen retira una carpeta del tablón superior.

**Gwen:** Aquí tienes las propuestas que podemos ofrecerte ahora. Son bastante más exigentes que limpiar un canal de slimes.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO ESPERABA!!!

<box gap={3}>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG dark gray armored giant cave centipede with sharp black chitin plates in underground crystal mine cinematic monster concept art" aspectRatio="3:4" maxWidth="116px"/>
    <box flex="1" gap={1}>
      <row align="center" justify="between">
        **C-014 · La mina de las mandíbulas**
        <badge>C</badge>
      </row>
      **Amenaza:** Ciempiés acorazado de galería.

      Una criatura ha ocupado un túnel minero y los trabajadores suspendieron sus actividades.

      <text color="secondary" size="sm">Objetivo: reconocimiento, eliminación de la amenaza y recuperación de pruebas.</text>
      <row justify="between"><text weight="medium">2.800 C</text><text color="secondary" size="xs">Bestiario nuevo · No observado</text></row>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG massive dark forest tusked boar like monster with bark armor and moss on shoulders magical wild creature in ancient woodland illustration" aspectRatio="3:4" maxWidth="116px"/>
    <box flex="1" gap={1}>
      <row align="center" justify="between">
        **C-017 · El guardián del bosque viejo**
        <badge>C</badge>
      </row>
      **Amenaza:** Colmillo de corteza.

      Un animal territorial de gran tamaño ha impedido el paso de recolectores por un sector forestal.

      <text color="secondary" size="sm">Objetivo: verificar la amenaza y restablecer el acceso; captura o eliminación según condiciones del encargo.</text>
      <row justify="between"><text weight="medium">3.200 C</text><text color="secondary" size="xs">Identificación de campo pendiente</text></row>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG abandoned stone watchtower at dusk with strange hovering spectral blue lights above broken battlements eerie magical atmosphere digital concept art" aspectRatio="3:4" maxWidth="116px"/>
    <box flex="1" gap={1}>
      <row align="center" justify="between">
        **C-021 · Las luces de la torre abandonada**
        <badge>C</badge>
      </row>
      **Amenaza:** Entidad luminosa no identificada.

      Patrullas han visto luces móviles alrededor de una antigua torre de vigilancia.

      <text color="secondary" size="sm">Objetivo: identificar el fenómeno, investigar su origen y eliminar cualquier amenaza confirmada.</text>
      <row justify="between"><text weight="medium">3.600 C</text><text color="secondary" size="xs">Investigación · Riesgo incierto</text></row>
    </box>
  </row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO YA SUENA A UNA AVENTURA DE VERDAD!!!

**Gwen:** Los importes corresponden al pago contractual ordinario. Los materiales que puedas conservar dependerán de las condiciones de cada encargo.

**Take:** ¡Y TODAVÍA TENEMOS NUESTRA INVESTIGACIÓN DE LAS TRES LANZAS!

**Gwen:** Sigue abierta, pero no tenemos autorización para convertirla en una cacería C indiscriminada. Las dos órdenes de Tomas continúan bajo cotejo y el reconocimiento del Camino de los Carboneros no tiene informe definitivo.

**Take:** ¡¡¡ENTENDIDO!!!

### ¡Evaluación de opciones!

| Contrato | Combatibilidad | Materiales de interés | Investigación |
|---|---|---|---|
| C-014 | Alta exigencia física | Quitina, componentes mineros | Bestiario |
| C-017 | Alta exigencia de movilidad | Materiales orgánicos y vegetales | Bestiario y naturaleza |
| C-021 | Riesgo mágico desconocido | Posibles residuos arcanos | Magia y exploración |

**THE GAMER:** Las tres son oportunidades para ampliar tu bestiario sin repetir el catálogo regional dominado. Las criaturas aún no están observadas directamente, de modo que sus niveles, HP, resistencias y botín exacto permanecen desconocidos.

---

# 18:30 — ¡Informe autónomo de Gareth!

*¡TIN!*

Una notificación aparece en el HUD de Take.

**P1 — Comunicación de la PARTY**

**Gareth:** Take, hemos terminado nuestra organización para las próximas jornadas.

**Take:** ¡¡¡CUÉNTAME, PAPI!!!

**Gareth:** Megan quiere centrarse en sus técnicas de viento. Rhys está preparando ejercicios de disparo múltiple y sanación. Ana continuará perfeccionando Paso de Marea II.

**Take:** ¡¡¡EXCELENTE!!!

**Gareth:** También vamos a consultar el procedimiento de ascenso D de Ana. No solicitaremos el examen hasta que ella se sienta preparada y cumpla los requisitos.

**Ana:** ¡¡¡TAKE!!! ¡¡¡VOY A ENTRENAR MUCHO!!!

**Take:** ¡¡¡ESO ESPERO, ANITA!!!

### ¡Protocolo de informes periódicos!

<box border radius="lg" padding={3} gap={2}>
  **P1 — Seguimiento de compañeros**

  Los informes aparecerán durante las jornadas, especialmente al completar contratos, conseguir botín, aprender técnicas, evolucionar habilidades o subir de nivel.

  | Área | Seguimiento |
  |---|---|
  | EXP | Individual, con requisito de siguiente nivel |
  | Habilidades | Rango y porcentaje |
  | Botín | Materiales realmente obtenidos |
  | Alquimia | Recetas practicadas y reservas propias |
  | Finanzas | Cobros y gastos individuales |
  | Ana | Preparación y solicitud de examen D |
  | Misiones | Diarias, semanales y personales |

  <caption>Durante las misiones de Take, sus compañeros podrán realizar actividades paralelas. El progreso se aplicará según los hechos ocurridos, no mediante subidas automáticas por el simple paso del tiempo.</caption>
</box>

**Rhys:** ¡Y cuando consiga el tercer proyectil estable, te mostraré cómo funciona!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO VERTE LANZAR MUCHOS MÁS!!!

---

## Estado actual de la PARTY

<box border radius="lg" padding={3} gap={2}>
  | Personaje | Nivel | EXP aproximada conciliada |
  |---|---:|---:|
  | Gareth | 25 | 1.049/1.350 |
  | Megan | 24 | 397/1.300 |
  | Rhys | 23 | 402/1.250 |
  | Ana | 21 | 764/1.150 |

  <divider color="subtle"/>
  **Próximos ascensos:**

  Gareth está especialmente cerca del nivel 26. Ana también se acerca al 22. Sus puntos libres y rectores serán asignados individualmente cuando ocurra cada ascenso, respetando sus decisiones y actividades.

  <caption>Saldo calculado a partir de los últimos hitos registrados y de las prácticas y contratos narrados posteriormente. Los premios sin cuantía explícita no se inventan ni se incorporan.</caption>
</box>

---

# 18:45 — ¡El verdadero inicio de Take como aventurero C!

Take contempla las tres fichas.

Su Lanza del Horizonte B descansa sobre su hombro.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA SÍ!!! ¡POR FIN PODEMOS DEJAR QUE LOS CHICOS CREZCAN SOLOS Y DEDICARNOS A NUESTRAS PROPIAS AVENTURAS!!!

**THE GAMER:** Tienes tres contratos C a tu disposición, una investigación goblin todavía abierta y un bestiario que ampliar.

**Take:** ¡¡¡Y NUESTROS MACROS NO VAN A DESAPARECER!!!

**THE GAMER:** Permanecen disponibles F1–F5, F2-A/B/C/D, T1, R1, E1, O1–O6, P1, M1 y los accesos profesionales y mágicos previamente registrados.

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ENTONCES ELIJAMOS NUESTRA PRIMERA GRAN CACERÍA!!!

---

## ¡HUD de Take!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **Take · Lancero Arcano**
    <badge>Rango C · Nv. 45</badge>
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" size="xs">EXP</text>
      <title size="lg">2.633/5.900</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Sellos gacha</text>
      <title size="lg">13</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Alquimia</text>
      **VI · 53 %**
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Paladar Alquímico</text>
      **IV · 29 %**
    </grid-item>
  </grid>
  <divider color="subtle"/>
  | Registro | Estado |
  |---|---|
  | Fecha y hora | 5 de Estival · 18:45 |
  | Contratos C consultados | 3 |
  | Contratos C aceptados | 0 |
  | PARTY | Entrenamiento autónomo |
  | Ana | Examen D en preparación |
  | Rada y Sabina | Correspondencia pendiente |

</box>

## ¿Cuál será nuestra primera misión C?

<box gap={2}>
  {#each [
    {n:"1",t:"¡C-014: La mina de las mandíbulas!",d:"Explorar galerías oscuras, identificar al ciempiés acorazado y estudiar su quitina para futuros proyectos."},
    {n:"2",t:"¡C-017: El guardián del bosque viejo!",d:"Investigar al Colmillo de Corteza, combinar combate con recolección y ampliar el bestiario."},
    {n:"3",t:"¡C-021: Las luces de la torre abandonada!",d:"Investigar una amenaza mágica desconocida, empleando Observe, Tasación y el arsenal arcano."},
    {n:"4",t:"¡Preparar una expedición C más ambiciosa!",d:"Comparar equipos, riesgos y recompensas; revisar qué otras misiones C puede ofrecer Gwen y preparar suministros."},
    {n:"5",t:"¡Aceptar una misión C y preparar todo!",d:"Priorizar la mejor opción de bestiario nuevo, revisar macros, abastecimiento, estudiar el mapa y comenzar el reconocimiento."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" justify="center" align="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, comienza una nueva etapa. Tus compañeros entrenarán y progresarán por separado, mientras tú afrontas misiones C y descubres nuevas criaturas. La reunión completa de la PARTY para cacerías más difíciles tendrá lugar cuando sus habilidades principales alcancen el Rango III y hayan demostrado preparación táctica suficiente».

<text color="secondary" size="xs">Partida detenida el 5 de Estival, Año 1, a las 18:45. Take Nv. 45, EXP 2.633/5.900. Ningún contrato C aceptado aún. Trece sellos gacha intactos.</text>

---

**User:**

1

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDXI · «¡¡¡EL DEVORADOR DE LAS PROFUNDIDADES!!! Primera misión de Rango C»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>5 de Estival · Año 1</badge>
  <badge>18:45</badge>
  <badge>Gremio de Cernova</badge>
</row>

## 18:45 — ¡¡¡GWEN!!! ¡¡¡ACEPTO LA MISIÓN DE LA MINA!!!

Take coloca su dedo sobre el primer contrato del tablón.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUIERO ENFRENTARME AL CIEMPIÉS ACORAZADO!!!

Gwen observa el documento.

**Gwen:** ¿Tu primera misión C y eliges entrar en una mina ocupada por una criatura desconocida?

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ASÍ SE EMPIEZA UNA NUEVA ETAPA!!!

**Gwen:** Antes de firmar, escucha las condiciones.

Take se endereza.

**Take:** ¡ADELANTE!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scroll-text" size="lg" color="secondary"/>
    <box flex="1" gap={1}>
      <title size="lg">Contrato C-014</title>
      **La mina de las mandíbulas**
    </box>
    <badge color="success">Aceptado</badge>
  </row>
  <AsyncImage query="dark medieval fantasy abandoned mine entrance reinforced timber beams rusty minecart deep underground tunnel torchlight ominous atmosphere fantasy RPG environment" aspectRatio="16:9"/>
  | Campo | Información |
  |---|---|
  | Ubicación | Mina de Veta Sombría, sector occidental de Cernova |
  | Clasificación | C |
  | Criatura denunciada | Ciempiés acorazado de galería |
  | Número confirmado | 1 ejemplar observado por mineros |
  | Otros ejemplares | Desconocido |
  | Objetivo | Eliminar o neutralizar la amenaza y verificar la seguridad del acceso |
  | Recompensa | **2.800 C** |
  | Recuperación de materiales | Permitida tras inspección |
  | Aventurero responsable | Take · Rango C |

  <caption>El pago y la EXP de misión se concederán después de verificar el cumplimiento. La clasificación C es una evaluación de riesgo, no el nivel individual de la criatura.</caption>
</box>

**Gwen:** Los mineros abandonaron la galería cuando escucharon ruidos debajo de los raíles. Uno asegura haber visto una criatura con muchas patas y placas negras.

**Take:** ¿Algún herido?

**Gwen:** Dos trabajadores sufrieron lesiones menores durante la retirada. Nadie ha vuelto a entrar en el túnel profundo.

**Take:** ¿Y HAY OTRAS SALIDAS?

**Gwen:** Una chimenea de ventilación y una galería secundaria, pero no sabemos si están despejadas.

**Take:** ¡¡¡ENTENDIDO!!!

Gwen estampa el sello.

*¡CLACK!*

**Gwen:** Contrato registrado. Take, no confundas tener Nivel 45 con ser invulnerable.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡TRANQUILA!!! ¡TENGO MIS MACROS Y NO PIENSO IR A CIEGAS!!!

---

# 19:00 — ¡Preparación de un aventurero C!

Take se sienta cerca de una mesa del gremio.

**Take:** ¡¡¡SISTEMA!!! ¡ANTES DE SALIR QUIERO REVISAR TODO MI EQUIPO!!!

*¡¡¡TIIIIIN!!!*

## ¡Macros de combate recuperadas!

<box border radius="xl" padding={3} gap={2}>
  **THE GAMER — Configuración de expedición**

  | Macro | Función |
  |---|---|
  | F1 | Observe VII + Bestiario |
  | F2-A | Combate con Lanza del Horizonte B |
  | F2-B | Salto y Patada Impulsada |
  | F2-C | Estocada del Cometa / Cometa Resonante |
  | F2-D | Magia de viento |
  | F3 | Análisis alquímico |
  | F4 | Recolección |
  | F5 | Percepción de amenazas |
  | T1 | Tasación V |
  | R1 | Loot, recuperación y clasificación |
  | E1 | Encantamiento IV |
  | P1 | Comunicación de la PARTY |

  **Técnicas adicionales disponibles:** Shuriken Arcano II, Shuriken Eólico, Misiles Arcanos ×4, Espiral de Maná III, Anillo Impulsor II, Refuerzo Corporal II, Salto Impulsado I, Patada Dragón Celestial y Danza de las Tres Distancias.

  <caption>Las macros activan herramientas compatibles según la situación. No consumen automáticamente todo el MP ni ejecutan ataques sin la decisión de Take.</caption>
</box>

Take examina su lanza.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTA SERÁ NUESTRA PRIMERA GRAN PRUEBA CON LA LANZA DEL HORIZONTE CONTRA UN MONSTRUO C!!!

**THE GAMER:** La lanza es de calidad B y dispone de ataque base 18. Una armadura natural resistente podría reducir la eficacia de las estocadas convencionales.

**Take:** ¡¡¡ENTONCES BUSCAREMOS LAS ARTICULACIONES!!!

**THE GAMER:** Correcto. Pero primero tendremos que estudiar su anatomía.

Take comprueba también sus pociones personales. Conserva el lote fabricado esta mañana, incluidas las HP pequeñas S y A. Las pociones de sus compañeros permanecen en sus inventarios.

**Take:** ¡No pienso utilizar una poción S si no hace falta!

---

# 19:15 — ¡Una noticia de nuestros compañeros!

*¡TIN!*

**P1 — Comunicación de Gareth**

**Gareth:** Take, nos enteramos de que aceptaste una misión C.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡SÍ, PAPI!!!

**Megan:** ¡¡¡¿UN CIEMPIÉS GIGANTE?!!!

**Take:** ¡¡¡ESO DICEN LOS MINEROS!!!

**Ana:** ¡¡¡TEN CUIDADO!!!

**Take:** ¡Lo tendré!

**Rhys:** Nosotros vamos a terminar nuestras prácticas de la tarde. Mañana buscaremos materiales y continuaremos nuestros ejercicios de alquimia.

**Take:** ¡¡¡ESO QUIERO!!! ¡Y RHYS, NO TE OLVIDES DE TUS DISPAROS DE LUZ!

**Rhys:** Ya tengo preparados ejercicios de control para el tercer proyectil.

**Gareth:** También revisaremos con Gwen los requisitos para que Ana se presente al examen D cuando esté preparada.

**Take:** ¡¡¡EXCELENTE!!! ¡SIGAN A SU RITMO!

<box border radius="lg" padding={3} gap={2}>
  **P1 — Actividades paralelas**

  | Integrante | Próximo objetivo |
  |---|---|
  | Gareth · Nv. 25 | Guardia Pulsante y Refuerzo II |
  | Megan · Nv. 24 | Salto Eólico y disparos |
  | Rhys · Nv. 23 | Doble Proyectil y sanación |
  | Ana · Nv. 21 | Paso de Marea II y preparación D |

  <text color="secondary" size="sm">EXP y niveles sin cambios todavía: las actividades previstas se contabilizarán cuando se realicen.</text>
</box>

---

# 19:30 — ¡Camino a la Mina de Veta Sombría!

<AsyncImage query="anime fantasy spear adventurer without glasses wearing dark travel cloak walking along winding mountain path toward abandoned mine entrance at sunset orange sky ominous forest dark timber mine doorway cinematic fantasy landscape" aspectRatio="16:9"/>

Take abandona Cernova.

El sol comienza a ocultarse detrás de las colinas.

La carretera se vuelve más estrecha conforme se aproxima al sector minero.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUÉ GANAS TENÍA DE UNA AVENTURA DE RANGO C!!!

**THE GAMER:** Recuerda que el terreno será diferente al de los bosques donde has combatido.

**Take:** ¡ESPACIOS REDUCIDOS, POCA LUZ Y ENEMIGOS CON ARMADURA!

**THE GAMER:** Además de posibles derrumbes, pozos y galerías sin ventilación adecuada.

**Take:** ¡¡¡ENTONCES NO UTILIZAREMOS EXPLOSIONES A LO LOCO!!!

*¡TIN!*

**F5 — Exploración preventiva activada.**

---

# 20:05 — ¡La mina abandonada!

Take llega a la entrada.

La pequeña caseta de vigilancia permanece iluminada.

Un minero veterano de barba gris sale a recibirlo.

**Minero:** ¿Eres el aventurero que enviaron?

**Take:** ¡¡¡SÍ!!! ¡¡¡TAKE, AVENTURERO DE RANGO C!!!

El hombre examina su lanza.

**Minero:** Esperaba que mandaran un grupo.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡POR AHORA TRABAJO SOLO!!!

**Minero:** Entonces más vale que seas bueno.

**Take:** ¡¡¡ESO VAMOS A COMPROBAR!!!

El hombre le entrega un croquis sencillo.

**Minero:** No sabemos qué hay en la galería inferior. Pero escuchamos algo arrastrándose por debajo de los raíles.

**Take:** ¿La criatura persiguió a alguien?

**Minero:** No salió de la zona profunda. Cuando apagamos los faroles, volvió a esconderse.

Take observa el mapa.

## ¡Distribución preliminar!

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 218" width="100%" xmlns="http://www.w3.org/2000/svg">
    <rect x="9" y="9" width="322" height="200" rx="10" fill="#182432"/>
    <path d="M25 112 H116 Q135 112 148 95 L177 60 H305" fill="none" stroke="#8B96A4" strokeWidth="23" strokeLinecap="round" strokeLinejoin="round"/>
    <path d="M148 95 L180 152 H303" fill="none" stroke="#8B96A4" strokeWidth="23" strokeLinecap="round" strokeLinejoin="round"/>
    <path d="M25 112 H116 Q135 112 148 95 L177 60 H305" fill="none" stroke="#3F536A" strokeWidth="17" strokeLinecap="round" strokeLinejoin="round"/>
    <path d="M148 95 L180 152 H303" fill="none" stroke="#3F536A" strokeWidth="17" strokeLinecap="round" strokeLinejoin="round"/>
    <circle cx="34" cy="112" r="10" fill="#65C6A4"/>
    <circle cx="148" cy="95" r="8" fill="#E8BB69"/>
    <circle cx="291" cy="60" r="10" fill="#E8BB69"/>
    <circle cx="291" cy="152" r="12" fill="#E67F75"/>
    <text x="24" y="139" fill="#DDE7ED" fontSize="10">Entrada</text>
    <text x="112" y="75" fill="#DDE7ED" fontSize="10">Cruce</text>
    <text x="206" y="39" fill="#DDE7ED" fontSize="10">Galería superior</text>
    <text x="208" y="181" fill="#DDE7ED" fontSize="10">Zona de ruidos</text>
    <path d="M295 52 L312 20" stroke="#E8BB69" strokeWidth="2" strokeDasharray="4 4"/>
    <text x="225" y="16" fill="#E8BB69" fontSize="9">Ventilación</text>
  </svg>
  <caption>Croquis orientativo entregado por el minero. No representa distancias exactas ni confirma la posición actual de la criatura.</caption>
</box>

**Take:** ¡¡¡ENTONCES HAY DOS GALERÍAS!!!

**Minero:** Sí. La superior comunica con un antiguo conducto de ventilación. La inferior es donde escuchamos a esa cosa.

**Take:** ¡¡¡BIEN!!! ¡PRIMERO EXPLORAREMOS Y LUEGO DECIDIREMOS CÓMO ATACAR!

---

# 20:20 — ¡Primera entrada a la mina!

<AsyncImage query="dark fantasy anime underground mine shaft narrow stone tunnel wooden supports old rails dripping water ominous blue bioluminescent fungi and faint magical particles immersive dungeon concept art" aspectRatio="16:9"/>

Take avanza cuidadosamente por la galería principal.

*¡TOC!*

*¡TOC!*

Sus botas golpean las traviesas de madera.

Una corriente de aire frío recorre el túnel.

**Take (pensando):** Sistema, F1 y F5. Mantén activo el reconocimiento.

*¡TIN!*

**OBSERVE VII — Análisis ambiental.**

<box border radius="lg" padding={3} gap={2}>
  | Parámetro | Observación |
  |---|---|
  | Iluminación | Baja |
  | Estabilidad estructural | Variable |
  | Huellas recientes | Detectadas |
  | Rastros de arrastre | Presentes |
  | Fragmentos de caparazón | Detectados |
  | Criatura visible | No |
  | Amenaza inmediata | No confirmada |
</box>

Take se agacha.

Entre dos traviesas encuentra un fragmento negro y brillante.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ENCONTRAMOS ALGO!!!

*¡TIN!*

**T1 — Tasación V.**

<box border radius="lg" padding={3} gap={2}>
  **Muestra: fragmento de quitina oscura**

  | Propiedad | Resultado |
  |---|---|
  | Origen | Biológico |
  | Estructura | Laminar y resistente |
  | Estado | Fragmento desprendido |
  | Calidad | Pendiente de análisis |
  | Posible utilidad | Material artesanal o alquímico |
  | Especie exacta | Sin identificación definitiva |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡SI CONSEGUIMOS MÁS DE ESTO PODRÍAMOS FABRICAR EQUIPAMIENTO!!!

**THE GAMER:** Primero determina la resistencia, compatibilidad y seguridad del material. No hay una receta de fabricación validada todavía.

Take guarda la muestra en un recipiente separado.

*¡TIN!*

**R1 — Muestra de quitina oscura ×1.**

---

# 20:35 — ¡¡¡ALGO SE MUEVE BAJO TIERRA!!!

De pronto...

*¡CRRRRRRRRRRRK!*

Take se detiene.

Un sonido profundo llega desde la galería inferior.

*¡SCRAAAAATCH!*

Una de las traviesas vibra.

**Take:** ...

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESO NO ES UNA RATA!!!

**THE GAMER:** Movimiento detectado aproximadamente en dirección a la galería inferior. Distancia exacta indeterminada.

Take activa Refuerzo Corporal II y coloca la Lanza del Horizonte frente a él.

Un pequeño desprendimiento de tierra cae desde una grieta.

*¡CRACK!*

La piedra se mueve.

Algo largo y oscuro se desliza detrás de una abertura.

Durante un instante, dos mandíbulas curvas aparecen entre las sombras.

Y entonces...

# ¡¡¡GRRRRRRRRRRRRRR!!!

<AsyncImage query="terrifying colossal fantasy RPG underground armored centipede monster emerging from cracked stone tunnel enormous segmented black chitin body many sharp legs huge curved mandibles dark cavern cinematic anime manhwa battle scene" aspectRatio="16:9"/>

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡AHÍ ESTÁ!!!

*¡¡¡TIIIIIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#E9C681" weight="medium" textAlign="center">THE GAMER — NUEVO ENCUENTRO</text>
  <title size="xl" color="#FFFFFF" textAlign="center">CIEMPIÉS ACORAZADO DE GALERÍA</title>
  <text color="#FCA5A5" textAlign="center">Especie no registrada anteriormente</text>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Nivel</text><text color="#FFFFFF">31</text></row>
  <row justify="between"><text color="#CBD5E1">Amenaza gremial</text><text color="#FFFFFF">C</text></row>
  <row justify="between"><text color="#CBD5E1">Conocimiento del bestiario</text><text color="#FFFFFF">D · Primer contacto</text></row>
  <row justify="between"><text color="#CBD5E1">HP</text><text color="#FFFFFF">No determinado</text></row>
  <row justify="between"><text color="#CBD5E1">Defensa física</text><text color="#FFFFFF">Alta · Estimada</text></row>
  <row justify="between"><text color="#CBD5E1">Debilidades</text><text color="#FFFFFF">Desconocidas</text></row>
  <row justify="between"><text color="#CBD5E1">Drops</text><text color="#FFFFFF">Pendientes de investigación</text></row>
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">Observe ha identificado el nivel de este ejemplar. El conocimiento D del bestiario todavía no permite mostrar su HP exacto ni todas sus técnicas. Esa información se desarrollará durante el combate.</text>
</box>

**THE GAMER:** ¡Advertencia! La criatura posee numerosas articulaciones y un exoesqueleto resistente. También puede desplazarse por túneles estrechos.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ENTONCES ESTE SERÁ NUESTRO PRIMER VERDADERO COMBATE C!!!

La criatura eleva la parte anterior de su cuerpo.

Sus mandíbulas se abren.

*¡CLACK! ¡CLACK!*

**THE GAMER:** Detectada postura ofensiva.

**Take:** ¡¡¡ENTONCES VAMOS A DIVERTIRNOS!!!

---

## ¡¡¡QTE DE COMBATE — PRIMER TURNO!!!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **TAKE · Nv. 45**
    <badge color="warning">Combate iniciado</badge>
  </row>
  <row justify="between"><text color="secondary">HP de referencia</text>**631/631, máximo anterior confirmado**</row>
  <row justify="between"><text color="secondary">MP máximo de referencia</text>**562**</row>
  <row justify="between"><text color="secondary">Arma</text>**Lanza del Horizonte B**</row>
  <divider color="subtle"/>
  **Situación táctica:** el ciempiés está a varios metros, parcialmente dentro de una grieta. Las paredes reducen la movilidad lateral y la criatura parece preparar una embestida.

  <text color="secondary" size="xs">La criatura todavía no ha atacado. No se ha aplicado daño ni obtenido EXP de combate.</text>
</box>

**Take (pensando):** ¡Papi! ¡Tenemos la ventaja de observar primero! ¡Elijamos cómo iniciar!

<box gap={2}>
  {#each [
    {n:"1",t:"¡F1 + F5: analizar antes de atacar!",d:"Mantener distancia y estudiar mandíbulas, articulaciones, movimientos y posibles ataques, utilizando el terreno como protección."},
    {n:"2",t:"¡F2-A: Estocada del Cometa!",d:"Atacar una articulación visible con la Lanza del Horizonte, buscando penetrar entre las placas de quitina."},
    {n:"3",t:"¡F2-D: magia de viento!",d:"Probar una ráfaga controlada contra las patas delanteras para medir equilibrio y resistencia sin dañar la estructura minera."},
    {n:"4",t:"¡F2-B + Shuriken Arcano!",d:"Utilizar Salto Impulsado para reposicionarse y lanzar proyectiles mágicos contra zonas menos protegidas."},
    {n:"5",t:"¡COMBO TÁCTICO DEL LANCERO ARCANO!",d:"Observe, detección de peligros, esquiva impulsada, shuriken eólico y estocada precisa contra una articulación expuesta."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, has encontrado tu primera especie nueva de la etapa C. El combate permitirá estudiar su anatomía, aumentar el bestiario y descubrir materiales. Gareth, Megan, Rhys y Ana continúan con su propio programa de progresión y recibirás informes cuando obtengan resultados».

<text color="secondary" size="xs">Escena detenida el 5 de Estival, Año 1, a las 20:35. Mina de Veta Sombría. Contrato C-014 aceptado y en curso. Take Nv. 45, EXP 2.633/5.900, trece sellos intactos. Primer turno de combate pendiente de decisión.</text>

---

**User:**

Usemos los macros de observacion, busquemos patrones y como ataca esta cosa se ve malvada

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXII · «El depredador de las galerías: ¡descifrando sus ataques!»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>5 de Estival · Año 1</badge>
  <badge>20:35</badge>
  <badge>Mina de Veta Sombría</badge>
  <badge>Turno 1</badge>
</row>

## ¡¡¡PAPIIII!!! ¡ESA COSA NO ME GUSTA NADA!

<AsyncImage query="dark fantasy manhwa enormous black chitin armored centipede with many jointed legs giant curved mandibles rising from a crack in underground stone mine tunnel wooden support beams ominous blue eyes cinematic horror fantasy creature" aspectRatio="16:9"/>

El ciempiés eleva lentamente sus primeras secciones.

*¡CLACK! ¡CLACK! ¡CLACK!*

Sus mandíbulas golpean unas contra otras. La quitina negra refleja débilmente la luz de los faroles.

**Take (pensando):** ¡¡¡SISTEMAAAA!!! ¡¡¡ESTA COSA SE VE MALVADA!!!

**THE GAMER:** Su apariencia no permite determinar su intención. Pero su postura es claramente agresiva.

**Take:** ¡¡¡PUES ANTES DE ATACAR VAMOS A ESTUDIARLA!!!

Take retrocede medio paso, mantiene la Lanza del Horizonte en guardia y activa su cadena de reconocimiento.

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">MACRO F1 — OBSERVACIÓN DE COMBATE</text>
  | Subrutina | Función |
  |---|---|
  | Observe VII | Anatomía, movimientos y señales |
  | Bestiario | Registro de patrones |
  | F5 | Alertas de ataques y peligros |
  | T1 · Tasación V | Inspección de caparazón y mandíbulas |
  | Análisis táctico | Comparación entre movimientos sucesivos |

  <row align="center" justify="between">
    **Estado**
    <badge color="success">Activo</badge>
  </row>
  <caption>La macro procesa observaciones simultáneas. No concede información que todavía no pueda obtenerse mediante visión, rastros o análisis.</caption>
</box>

---

## 20:35:10 — ¡Primera observación: su armadura!

La criatura avanza unos centímetros.

Take sigue el movimiento de cada segmento.

**THE GAMER:** Detectadas tres características importantes.

<box border radius="lg" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scan-eye" color="secondary" size="lg"/>
    **Análisis anatómico preliminar**
  </row>
  <AsyncImage query="fantasy bestiary illustration armored giant black centipede side profile segmented hard chitin shell visible leg articulations huge curved mandibles on neutral parchment scientific monster concept detailed" aspectRatio="16:9"/>
  | Zona | Observación |
  |---|---|
  | Placas dorsales | Muy resistentes; se solapan |
  | Articulaciones laterales | Flexibles y parcialmente expuestas |
  | Mandíbulas | Grandes, diseñadas para sujetar y perforar |
  | Patas | Numerosas; permiten aceleraciones repentinas |
  | Parte ventral | Menos protegida, pero difícil de alcanzar |
  | Secciones posteriores | Pueden seguir moviéndose mientras la cabeza ataca |

  **Debilidades candidatas:** articulaciones, parte inferior y posibles puntos de unión entre placas. Todavía no se ha probado daño contra esas zonas.
</box>

**Take:** ¡¡¡ENTONCES NO VAMOS A GOLPEARLE LA ESPALDA COMO IDIOTAS!!!

**THE GAMER:** Recomendación correcta. Su exoesqueleto podría amortiguar un golpe directo de lanza.

---

# ¡¡¡SEGUNDA OBSERVACIÓN: SU PRIMER ATAQUE!!!

*¡KRRRRRRR...!*

El ciempiés retrae su cabeza.

Sus patas delanteras se afirman sobre la roca.

Take percibe una pequeña vibración.

**F5 — ¡ALERTA!**

<row align="center" gap={2}>
  <icon name="alert-triangle" color="danger"/>
  **Movimiento preparatorio de embestida**
</row>

**Take:** ¡¡¡TE VI!!!

Sin atacar, Take se desplaza hacia un ensanchamiento lateral que había comprobado previamente.

*¡¡¡SHRAAAAAK!!!*

¡El ciempiés se lanza hacia adelante!

Sus mandíbulas atraviesan el espacio donde estaba Take.

*¡¡¡CRAAACK!!!*

La criatura golpea un antiguo soporte de madera, que se agrieta.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUÉ BRUTO!!!

**THE GAMER:** Primera embestida observada. No has sufrido daño.

### ¡Patrón de ataque 01!

<box border radius="lg" padding={3} gap={2}>
  **Embestida mandibular**

  <list marker="number" gap={1}>
    <list-item>La cabeza retrocede.</list-item>
    <list-item>Las patas delanteras se fijan al terreno.</list-item>
    <list-item>El cuerpo genera una aceleración frontal.</list-item>
    <list-item>Las mandíbulas se cierran sobre el objetivo.</list-item>
    <list-item>Existe una breve recuperación después del impacto.</list-item>
  </list>

  **Ventana táctica:** inmediatamente después de una embestida fallida, las articulaciones anteriores quedan más expuestas.

  **Confianza:** media. Solo se ha observado una ejecución.
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡YA SÉ CÓMO AVISA ANTES DE EMBESTIR!!!

---

## 20:35:25 — ¡¡¡PERO ESA COSA TIENE OTRO ATAQUE!!!

El ciempiés se retuerce.

Take observa cómo las secciones posteriores comienzan a doblarse.

**THE GAMER:** Movimiento lateral anómalo.

**Take:** ¿¡QUÉ VA A HACER!?

*¡FSSSSSH!*

La criatura utiliza una parte de su cuerpo como un látigo, barriendo el corredor.

**Take:** ¡¡¡SALTO IMPULSADO!!!

*¡¡¡BOOOOM!!!*

Take se impulsa hacia atrás y supera el extremo del barrido.

Una placa de quitina roza la punta de su lanza.

*¡CLANG!*

**Take:** ¡¡¡JAJAJA!!! ¡¡¡TIENES MÁS DE UN TRUCO!!!

**THE GAMER:** Segundo patrón identificado.

### ¡Patrón de ataque 02!

**Barrido segmentado**

- El cuerpo adopta una curvatura lateral antes del golpe.
- Las secciones posteriores producen un ataque amplio.
- Puede alcanzar a un objetivo situado junto a sus costados.
- El alcance exacto todavía no está determinado.
- El impacto puede desplazar objetos y afectar estructuras debilitadas.

**Take:** ¡ENTONCES NO BASTA CON ESQUIVAR LA CABEZA!

**THE GAMER:** Correcto. Su zona lateral también es peligrosa.

---

# 20:35:40 — ¡Observando el tercer comportamiento!

Take vuelve a adoptar una postura defensiva.

Pero el ciempiés no ataca inmediatamente.

En lugar de ello, retrocede hacia la grieta.

Su cuerpo comienza a desaparecer entre la roca.

**Take:** ¿¡¡¡ESTÁ HUYENDO!!!?

**THE GAMER:** No está confirmado.

*¡CRRRRR... CRRRRR...!*

La criatura desaparece parcialmente bajo el suelo.

Take siente vibraciones a través de sus botas.

**F5 — ¡PELIGRO SUBTERRÁNEO!**

**Take:** ¡¡¡PAPIIII!!! ¡¡¡PUEDE MOVERSE POR DEBAJO!!!

Un tramo de tierra se eleva a varios metros de distancia.

Take retrocede hacia una zona de roca compacta, evitando la sección de traviesas sueltas.

*¡¡¡KRAAAAAK!!!*

Las mandíbulas emergen donde habría estado si hubiera perseguido a la criatura.

**Take:** ¡¡¡TE PILLÉ!!!

### ¡Patrón de ataque 03!

<box border radius="lg" padding={3} gap={2}>
  **Acecho subterráneo**

  | Característica | Observación |
  |---|---|
  | Inicio | Retrocede hacia una grieta |
  | Desplazamiento | Bajo roca fracturada y tierra suelta |
  | Señal | Vibración y deformación del terreno |
  | Ataque | Aparición repentina con mandíbulas |
  | Contramedida probable | Mantenerse en roca firme y observar vibraciones |
  | Limitación desconocida | No se sabe si atraviesa roca maciza |

</box>

**Take:** ¡¡¡ESTO YA SE ESTÁ PONIENDO BUENO!!!

---

# ¡¡¡BESTIARIO ACTUALIZADO!!!

*¡¡¡TIIIIIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="book-open-check" color="#F1C978" size="xl"/>
    <box flex="1" gap={1}>
      <text color="#F1C978" weight="medium">THE GAMER — BESTIARIO</text>
      <title color="#FFFFFF" size="lg">Ciempiés Acorazado de Galería</title>
    </box>
  </row>
  <row justify="between"><text color="#CBD5E1">Rango de amenaza gremial</text><text color="#FFFFFF">C</text></row>
  <row justify="between"><text color="#CBD5E1">Nivel observado</text><text color="#FFFFFF">31</text></row>
  <row justify="between"><text color="#CBD5E1">Conocimiento previo</text><text color="#FFFFFF">D</text></row>
  <row justify="between"><text color="#CBD5E1">Conocimiento actual</text><text color="#6EE7B7">C</text></row>
  <row justify="between"><text color="#CBD5E1">Ataques observados</text><text color="#FFFFFF">3</text></row>
  <row justify="between"><text color="#CBD5E1">HP enemigo</text><text color="#FFFFFF">No determinado</text></row>
  <row justify="between"><text color="#CBD5E1">Comportamiento defensivo</text><text color="#FFFFFF">Parcial</text></row>
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">El conocimiento C permite reconocer patrones básicos y señales de ataque. Para avanzar a B y A deberán estudiarse reacciones ante técnicas, resistencias y variaciones de comportamiento. El grado S permitirá mostrar HP actual y máximo exactos.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡DE D A C SOLO OBSERVANDO!!!

**THE GAMER:** Has observado tres conductas diferentes, pero todavía no has determinado si son todas sus capacidades.

**Take:** ¡¡¡PUES QUIERO SEGUIR ESTUDIÁNDOLO!!!

---

## ¡Una advertencia importante!

Take contempla el soporte de madera dañado.

Una pequeña piedra cae del techo.

*¡TIC!*

**THE GAMER:** El soporte golpeado presenta una fractura nueva.

**Take:** ¡¡¡MALDITA SEA!!! ¡¡¡NO QUIERO QUE LA MINA SE DERRUMBE!!!

**THE GAMER:** Debes evitar que las siguientes embestidas alcancen la zona debilitada. Los ataques expansivos también podrían producir desprendimientos.

Take estudia el terreno.

A un lado hay una sección rocosa más firme.

Detrás de la criatura se observa una galería estrecha.

Y por encima, una antigua traviesa que sostiene parte del techo.

**Take (pensando):** Puedo dirigirlo hacia la roca firme, pero necesito comprobar si es capaz de girar rápidamente.

---

## ¡Estado del combate!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **Turno de observación completado**
    <badge color="success">Sin heridas</badge>
  </row>
  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 45 |
  | HP | Sin daño recibido |
  | MP | Consumido en Observe y Salto Impulsado; saldo exacto pendiente de conciliación |
  | Enemigo | Nivel 31, Rango C |
  | HP enemigo | Desconocido |
  | Bestiario | C |
  | Ataques conocidos | Embestida, barrido, acecho subterráneo |
  | Soporte de madera | Dañado |
  | Botín adicional | 0 |
  | EXP de combate | Pendiente |
  <divider color="subtle"/>
  **Situación:** el ciempiés acaba de emerger tras fallar su tercer ataque. Su cabeza está expuesta y las patas delanteras buscan recuperar apoyo sobre el terreno.
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA CONOCEMOS SUS TRES PRIMEROS ATAQUES!!!

**THE GAMER:** El enemigo está momentáneamente expuesto. Puedes continuar observando, probar su defensa o retirarte hacia un sector estructuralmente más seguro.

---

# ¡¡¡QTE — ¿Cómo aprovechamos la información?!

<box gap={2}>
  {#each [
    {n:"1",t:"¡Continuar observando!",d:"Provocar de forma controlada otro ciclo de ataques, investigar si tiene veneno, detectar su velocidad de giro y mejorar el Bestiario hacia B."},
    {n:"2",t:"¡Estocada de precisión!",d:"F2-A + Refuerzo + Estocada del Cometa contra una articulación delantera, probando daño y defensa."},
    {n:"3",t:"¡Probar magia de viento!",d:"Shuriken Eólico y ráfaga de viento concentrada para investigar resistencias y desequilibrarlo, evitando técnicas expansivas."},
    {n:"4",t:"¡Llevarlo a la roca firme!",d:"Utilizar movimiento impulsado y posicionamiento para alejarlo del soporte dañado y combatir en una zona más segura."},
    {n:"5",t:"¡COMBINACIÓN TÁCTICA!",d:"Alejarlo del soporte, observar su giro, estudiar posibles mandíbulas venenosas y probar una estocada controlada en las articulaciones."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Has detectado tres patrones de ataque sin sufrir daños y has elevado el conocimiento del ciempiés a C. Todavía podría poseer capacidades ocultas. Su armadura dorsal es resistente, pero sus articulaciones ofrecen posibles puntos vulnerables. El siguiente movimiento puede determinar cómo afrontar el resto del combate».

<text color="secondary" size="xs">Partida detenida el 5 de Estival, Año 1, a las 20:35:45. Mina de Veta Sombría. Take Nv. 45, EXP 2.633/5.900, bestiario del ciempiés C, trece sellos intactos. Contrato C-014 en curso.</text>

---

**User:**

3 y 4

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXIII · «¡El viento contra la armadura! La trampa de Veta Sombría»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>5 de Estival · Año 1</badge>
  <badge>20:35:45</badge>
  <badge>Contrato C-014</badge>
  <badge>Turno 2</badge>
</row>

## ¡¡¡PAPIIII!!! ¡PROBAREMOS EL VIENTO Y LO ALEJAREMOS DE LOS SOPORTES!

<AsyncImage query="epic dark fantasy anime manhwa spear wielding young male adventurer without glasses facing enormous black armored centipede in underground mine, swirling green blue concentrated wind magic at spear tip, dramatic torchlit stone cavern, action battle" aspectRatio="16:9"/>

El ciempiés permanece parcialmente fuera de la grieta, recuperándose de su última embestida.

Una traviesa dañada cruje detrás de Take.

*¡CRRRK...!*

**Take:** ¡¡¡SISTEMA!!! ¡¡¡OPCIONES TRES Y CUATRO!!!

**THE GAMER:** Combinación confirmada.

**Take:** ¡Primero probaremos sus resistencias con viento! ¡Después lo llevaremos hacia la roca firme!

**THE GAMER:** Objetivos tácticos establecidos. Mantendré la alerta estructural F5.

*¡TIN!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">MACROS DE COMBATE</text>
  | Macro | Acción |
  |---|---|
  | F1 | Observe VII + Bestiario |
  | F5 | Anticipación de ataques y derrumbes |
  | F2-D | Magia de viento concentrada |
  | F2-B | Salto Impulsado y reposicionamiento |
  | T1 | Tasación de placas y articulaciones |
  | F2-A | Lanza en guardia, contraataque disponible |

  **Restricción:** no utilizar explosiones, ondas expansivas ni ataques contra los soportes de madera.
</box>

---

# 20:35:48 — ¡¡¡SHURIKEN EÓLICO!!!

Take apunta hacia una articulación entre las primeras placas del monstruo.

**Take:** ¡¡¡SHURIKEN EÓLICO!!!

*¡¡¡FWIIIIISH!!!*

Una cuchilla de aire comprimido atraviesa el corredor.

**QTE — Precisión: S**

*¡¡¡CLAAAAANG!!!*

El proyectil golpea el borde de una placa de quitina.

La parte exterior resiste.

Sin embargo, la corriente de aire penetra parcialmente entre dos segmentos.

*¡SKRIIIIII!*

El ciempiés se retuerce y repliega las patas delanteras.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡LE MOLESTÓ!!!

**THE GAMER:** Impacto parcialmente efectivo.

### ¡Análisis del primer ataque!

| Parámetro | Resultado |
|---|---|
| Técnica | Shuriken Eólico |
| Punto de impacto | Unión entre placas |
| Defensa dorsal | Alta |
| Defensa articular | Inferior a la dorsal |
| Efecto observado | Contracción de patas delanteras |
| Daño exacto | Aún no disponible |
| MP gastado | 12 |

**THE GAMER:** La magia de viento puede afectar las articulaciones. No obstante, el primer impacto no demuestra una debilidad elemental generalizada.

**Take:** ¡¡¡ENTONCES APUNTAREMOS A LAS UNIONES!!!

---

# 20:35:52 — ¡Una ráfaga concentrada!

El ciempiés gira hacia Take.

Sus mandíbulas se abren.

*¡CLACK! ¡CLACK!*

**Take:** ¡¡¡AHORA VAMOS A VER SI PODEMOS DESEQUILIBRARTE!!!

Concentra maná delante de su mano izquierda.

En lugar de generar una explosión de viento, comprime una corriente estrecha dirigida hacia la zona anterior de sus patas.

**Take:** ¡¡¡VIENTO CONCENTRADO!!!

*¡¡¡FWHOOOOOSH!!!*

**QTE — Control: A**

La corriente golpea al ciempiés.

Varias patas pierden momentáneamente contacto con el suelo.

Pero su largo cuerpo permanece apoyado en numerosos puntos.

**Take:** ¡¡¡¿NO SE CAE?!!!

**THE GAMER:** Posee una distribución de apoyo considerable. Una ráfaga frontal no basta para derribarlo completamente.

La criatura comienza a girar hacia la derecha.

Take observa algo importante.

Las secciones anteriores cambian de dirección primero.

Las posteriores tardan más en seguirlas.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡LA CABEZA GIRA MÁS RÁPIDO QUE LA COLA!!!

*¡TIN!*

## ¡Nuevo patrón identificado!

<box border radius="lg" padding={3} gap={2}>
  **Patrón 04 — Giro segmentado**

  | Característica | Observación |
  |---|---|
  | Cabeza | Cambia de dirección rápidamente |
  | Segmentos centrales | Siguen el movimiento con retraso |
  | Segmentos posteriores | Describen un arco más amplio |
  | Terreno estrecho | Reduce su capacidad de completar el giro |
  | Vulnerabilidad posible | Articulaciones de la parte central durante un giro |

  **QTE de observación:** S

  **MP gastado por ráfaga:** 18
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡YA SÉ CÓMO HACERTE GIRAR!!!

---

# 20:36:00 — ¡¡¡LLEVÉMOSLO A LA ROCA FIRME!!!

<AsyncImage query="dramatic anime fantasy armored centipede monster chasing agile young male spear fighter through wide stone mine cavern, magical blue wind jump trail, cracked wooden support beams behind, underground action scene" aspectRatio="16:9"/>

Take observa el terreno.

A su izquierda hay un sector de suelo firme, delimitado por paredes de roca.

A su derecha, el soporte dañado.

**THE GAMER:** La zona firme ofrece mayor estabilidad. Sin embargo, no constituye una salida garantizada ni elimina el riesgo de desprendimientos.

**Take:** ¡¡¡ENTONCES LO ATRAEREMOS HACIA ALLÁ!!!

Take ejecuta un salto impulsado lateral.

*¡¡¡BOOM!!!*

**QTE — Salto Impulsado: S**

Aterriza sobre la roca y adopta una postura defensiva.

**Take:** ¡¡¡EH, BICHO FEO!!! ¡¡¡AQUÍ ESTOY!!!

El ciempiés vuelve la cabeza.

Sus mandíbulas vibran.

*¡KRRRRRRR!*

Pero...

¡No ataca inmediatamente!

**THE GAMER:** Está evaluando la nueva posición.

**Take:** ¡¡¡ENTONCES TENDREMOS QUE HACER QUE VENGA!!!

Take lanza un pequeño proyectil eólico de menor potencia contra una placa cercana a la cabeza.

*¡TING!*

El impacto apenas afecta la armadura, pero provoca que la criatura se oriente hacia él.

**THE GAMER:** Atención. Ha comenzado la preparación de embestida.

Las patas delanteras se afirman.

La cabeza retrocede.

**Take:** ¡¡¡ESA SEÑAL YA LA CONOZCO!!!

---

## ¡¡¡QTE DE ESQUIVA!!!

*¡¡¡SHRAAAAAAAK!!!*

El ciempiés se lanza directamente hacia Take.

**F5 — EMBESTIDA DETECTADA**

Take espera hasta que la criatura compromete su trayectoria.

Entonces utiliza un desplazamiento impulsado corto.

*¡¡¡FSSSH!!!*

**QTE — Esquiva: S**

¡La criatura pasa de largo!

Sus mandíbulas golpean una protuberancia de roca.

*¡¡¡CRAAAAACK!!!*

Una lluvia de pequeñas piedras cae sobre el suelo.

El ciempiés intenta detenerse.

Pero sus secciones posteriores continúan desplazándose por inercia.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡LO TENEMOS!!!

**THE GAMER:** La maniobra ha funcionado. La criatura se encuentra ahora principalmente sobre la zona de roca firme.

---

# 20:36:12 — ¡¡¡UN NUEVO DESCUBRIMIENTO!!!

Take observa cómo las patas posteriores se contraen.

Por un instante, la parte central del cuerpo queda ligeramente levantada.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡AHÍ!!! ¡¡¡DEBAJO DE LAS PLACAS!!!

*¡TIN!*

**OBSERVE VII — Análisis anatómico ampliado.**

<box border radius="lg" padding={3} gap={3}>
  **Punto vulnerable confirmado visualmente**

  <AsyncImage query="fantasy bestiary anatomy illustration giant black armored centipede side profile showing overlapping chitin plates and exposed pale flexible joints between body segments neutral parchment concept art" aspectRatio="16:9"/>

  | Zona | Evaluación |
  |---|---|
  | Coraza dorsal | Muy resistente |
  | Mandíbulas | Armadas y peligrosas |
  | Patas delanteras | Vulnerables a golpes precisos |
  | Uniones centrales | Menor protección |
  | Vientre | Relativamente expuesto al elevar el cuerpo |
  | Cola | Puede realizar barridos |

  **Oportunidad actual:** una articulación central permanece expuesta mientras la criatura recupera su postura.

  <caption>La vulnerabilidad visual debe comprobarse mediante impacto. Todavía no se conoce el daño que Take puede infligir en esa zona.</caption>
</box>

**Take:** ¡¡¡ESTO YA NO ES UN COMBATE A CIEGAS!!!

---

# ¡¡¡BESTIARIO: NUEVO AVANCE!!!

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — BESTIARIO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">CIEMPIÉS ACORAZADO DE GALERÍA</title>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Nivel</text><text color="#FFFFFF">31</text></row>
  <row justify="between"><text color="#CBD5E1">Amenaza gremial</text><text color="#FFFFFF">C</text></row>
  <row justify="between"><text color="#CBD5E1">Conocimiento anterior</text><text color="#FFFFFF">C</text></row>
  <row justify="between"><text color="#CBD5E1">Conocimiento actual</text><text color="#6EE7B7">B</text></row>
  <row justify="between"><text color="#CBD5E1">Patrones registrados</text><text color="#FFFFFF">4</text></row>
  <row justify="between"><text color="#CBD5E1">Respuesta al viento</text><text color="#FFFFFF">Parcialmente estudiada</text></row>
  <row justify="between"><text color="#CBD5E1">HP enemigo</text><text color="#FFFFFF">No determinado</text></row>
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">Conocimiento B alcanzado por observación táctica y pruebas de resistencia. Para avanzar a A, deberán estudiarse las respuestas ante impactos directos, otras capacidades ofensivas y su comportamiento bajo presión.</text>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡YA ESTAMOS EN B!!!

**THE GAMER:** El conocimiento S todavía requiere información adicional. No se revelará el HP exacto antes de cumplir ese umbral.

---

## ¡Balance de combate!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **TAKE · NIVEL 45**
    <badge color="success">Sin heridas</badge>
  </row>

  | Recurso | Estado |
  |---|---|
  | HP | Sin daño recibido |
  | MP utilizado este turno | 44 |
  | MP total acumulado del combate | Parcialmente contabilizado |
  | Pociones utilizadas | 0 |
  | Bestiario | B |
  | Enemigos derrotados | 0 |
  | EXP de combate | 0 |
  | Materiales recuperados | Fragmento de quitina ×1 |
  <divider color="subtle"/>
  **Entorno:** criatura desplazada hacia roca firme. El soporte de madera dañado queda alejado del enfrentamiento inmediato.

  **Posición:** el ciempiés se encuentra recuperándose de una embestida fallida, con una unión central visible.
</box>

---

# ¡¡¡TAKE TIENE UNA OPORTUNIDAD!!!

El ciempiés se retuerce.

*¡KRRRRRR...!*

Sus mandíbulas golpean la roca.

Take adelanta la Lanza del Horizonte.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA SÍ QUE PODRÍAMOS GOLPEARLO!!!

**THE GAMER:** Tienes una ventana de ataque. También puedes prolongar el análisis, pero permitirás que la criatura recupere su posición.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡DECISIONES, DECISIONES!!!

## ¿Qué hacemos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Estocada del Cometa en la articulación!",d:"F2-A + Refuerzo Corporal II, buscando penetrar entre las placas centrales. Mediremos el daño real."},
    {n:"2",t:"¡Shuriken Arcano II + Misiles Arcanos ×4!",d:"Atacar varios puntos vulnerables y estudiar si el daño arcano atraviesa mejor la armadura."},
    {n:"3",t:"¡Patada Dragón Celestial!",d:"Aprovechar la elevación del cuerpo para intentar volcarlo con un golpe impulsado. Alto riesgo de acercamiento."},
    {n:"4",t:"¡Continuar investigando!",d:"Mantener posición, analizar mandíbulas, posibles toxinas y patrones defensivos para acercarnos al conocimiento A."},
    {n:"5",t:"¡COMBO COMPLETO!",d:"Shuriken Eólico sobre las patas, estocada del Cometa en la unión central y retirada impulsada antes de su contraataque."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" size="40px" radius="md" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Has comprobado que el ciempiés resiste bien los impactos sobre su coraza, pero las corrientes concentradas afectan sus articulaciones. También has descubierto su patrón de giro y trasladado el combate a una zona de roca firme. Bestiario B alcanzado; enemigo todavía activo».

<text color="secondary" size="xs">Partida detenida el 5 de Estival, Año 1, a las 20:36:12. Mina de Veta Sombría. Contrato C-014 en curso. Take Nv. 45, EXP 2.633/5.900, Bestiario B, trece sellos intactos.</text>

---

**User:**

5 ( si la llegamos a vencer, cortaremos su cabeza como  prueba y el cuerpo lo vamos a lootear, y tambien al final de lootearlo  usare la habilidad de disolucion de drop, no tecuerdo el nimbre. Esa habilidad con la vual looteabamos por completo los cadaverea de goblin)

---

**Assistant:**

Voy a recuperar el nombre y funcionamiento exactos de esa habilidad de saqueo de cadáveres antes de aplicarla. Después resolveré el combo contra el ciempiés y, si cae, separaré la prueba del gremio, el botín convencional y el botín del sistema para no duplicar materiales.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXIV · «¡¡¡EL DEVORADOR DE LAS PROFUNDIDADES!!! La lanza, el botín y la disolución dimensional»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>5 de Estival · Año 1</badge>
  <badge>20:36:12</badge>
  <badge>Mina de Veta Sombría</badge>
  <badge>Contrato C-014</badge>
</row>

## ¡¡¡PAPIIII!!! ¡¡¡RECUPERÉ EL NOMBRE DE NUESTRA HABILIDAD!!!

El ciempiés acorazado intenta recuperar su equilibrio sobre la roca.

Take sostiene la Lanza del Horizonte y activa el inventario de habilidades.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡ANTES DE GOLPEARLO, RECUÉRDAME CÓMO SE LLAMABA ESA HABILIDAD QUE UTILIZÁBAMOS CON LOS GOBLINS!!!

*¡TIIIIIN!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="sparkles" color="#F1C978" size="xl"/>
    <box flex="1" gap={1}>
      <text color="#F1C978" weight="medium">HABILIDAD HISTÓRICA RECUPERADA</text>
      <title color="#FFFFFF" size="lg">BOTÍN POR DISOLUCIÓN I</title>
    </box>
  </row>
  <text color="#FFFFFF">Rama especializada de Loot de Monstruos.</text>
  | Característica | Estado |
  |---|---|
  | Nombre de la rama | Disolución y Botín Dimensional |
  | Habilidad activa | Botín por Disolución I |
  | Último progreso histórico localizado | ≥35 % |
  | Activación | R1 → Disolución |
  | Aplicación | Restos elegibles de monstruos derrotados |
  | Resultado | Conversión en posibles drops dimensionales |
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">La habilidad ya fue desbloqueada y utilizada exitosamente contra goblins. No es un poder nuevo. Los materiales retirados físicamente no pueden generarse de nuevo mediante disolución.</text>
</box>

**Take:** ¡¡¡ESO, PAPIIII!!! ¡¡¡BOTÍN POR DISOLUCIÓN!!!

**THE GAMER:** Plan registrado: primero derrotar al monstruo, conservar la cabeza como prueba contractual, recuperar los materiales útiles y, por último, intentar disolver exclusivamente los restos compatibles.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡AHORA VAMOS A ACABAR CON ESTA COSA!!!

---

# 20:36:14 — ¡¡¡COMBO DEL LANCERO ARCANO!!!

<AsyncImage query="epic fantasy anime manhwa young male adventurer without glasses using ornate steel spear glowing blue-green wind magic against enormous armored black centipede monster inside dark underground stone mine, dynamic combat action cinematic" aspectRatio="16:9"/>

El ciempiés comienza a incorporarse.

Sus patas delanteras arañan la roca.

*¡KRRRRRR!*

Take estudia las articulaciones.

**Take:** ¡¡¡F1 + F5 + F2-D!!! ¡¡¡SHURIKEN EÓLICO!!!

*¡¡¡FWIIIIISH!!!*

Una cuchilla de viento alcanza las patas delanteras.

**QTE — Precisión: S**

*¡¡¡KLANG!!!*

Dos patas se repliegan y la criatura pierde estabilidad.

**THE GAMER:** Articulación anterior temporalmente incapacitada. Ventana de ataque abierta.

**Take:** ¡¡¡F2-C!!! ¡¡¡ESTOCADA DEL COMETA!!!

El maná recorre el asta de la Lanza del Horizonte.

Take adelanta el pie izquierdo.

Gira la cadera.

Concentra el refuerzo sobre brazos y hombros.

*¡¡¡WHOOOOOM!!!*

La punta de la lanza penetra entre dos placas centrales.

**QTE — Potencia: S**

*¡¡¡KRAAAAAACK!!!*

La quitina se abre.

El monstruo se arquea violentamente.

**Take:** ¡¡¡LE DIMOS, PAPIIII!!!

**THE GAMER:** Impacto efectivo. Has confirmado que las articulaciones presentan una resistencia muy inferior a la coraza dorsal.

Pero la criatura no está derrotada.

---

## ¡¡¡CONTRAATAQUE: MORDEDURA!!! 

El ciempiés retuerce la cabeza y dirige sus mandíbulas hacia Take.

*¡¡¡SHRAAAAAK!!!*

**F5 — ¡AMENAZA INMEDIATA!**

**Take:** ¡¡¡SALTO IMPULSADO!!!

*¡¡¡BOOOOM!!!*

Take abandona el alcance de las mandíbulas.

**QTE — Evasión: A**

Una de las puntas roza su antebrazo protegido.

*¡SKRIIING!*

La protección amortigua el golpe, aunque la fuerza lo desestabiliza.

Take aterriza de rodillas y recupera su postura.

**THE GAMER:** Impacto superficial. No hay perforación ni exposición confirmada a sustancias tóxicas.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡POR POCO!!!

El ciempiés vuelve a embestir.

Esta vez, Take ya conoce la secuencia.

Cabeza hacia atrás.

Patas delanteras firmes.

¡Embestida!

**Take:** ¡¡¡TE CONOZCO!!!

Esquiva hacia la roca firme.

La criatura pasa junto a él, dejando expuesta su región ventral.

---

# 20:36:32 — ¡¡¡COMETA RESONANTE!!!

**Take:** ¡¡¡AHORA SÍ, PAPIIII!!! ¡¡¡COMETA RESONANTE!!!

<AsyncImage query="spectacular anime fantasy manhwa spear warrior striking giant black armored centipede underside with concentrated luminous blue arcane energy lance thrust inside underground cavern huge impact sparks dynamic cinematic action" aspectRatio="16:9"/>

La Lanza del Horizonte vibra con energía concentrada.

Take no utiliza una onda expansiva: dirige la fuerza a través de la punta para evitar dañar la mina.

**THE GAMER:** Objetivo vulnerable identificado: región ventral entre segmentos.

**Take:** ¡¡¡AAAAAAAHHHHH!!!

*¡¡¡DOOOOOOOOOOM!!!*

**QTE — Ejecución: S**

La punta alcanza la unión expuesta.

Una vibración mágica atraviesa varias placas contiguas.

El ciempiés intenta enrollarse, pero sus patas delanteras no consiguen sostenerlo.

*¡¡¡KRRRRRAAAAAAA!!!*

El cuerpo cae sobre el suelo rocoso.

Se retuerce.

Intenta levantarse nuevamente.

Pero sus patas dejan de responder de forma coordinada.

*¡CRRRK...!*

El enorme monstruo queda inmóvil.

**THE GAMER:** Verificando señales vitales.

Silencio.

*¡TIN!*

**THE GAMER:** Enemigo derrotado.

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIIIIIII!!!

# ¡¡¡PRIMER MONSTRUO DE RANGO C DERROTADO!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — VICTORIA</text>
  <title color="#FFFFFF" size="xl" textAlign="center">CIEMPIÉS ACORAZADO DE GALERÍA</title>
  <text color="#6EE7B7" textAlign="center">Nivel 31 · Amenaza C · Derrotado</text>
  <divider color="#45536A"/>
  | Técnica | QTE |
  |---|---|
  | Shuriken Eólico | S |
  | Estocada del Cometa | S |
  | Salto Impulsado defensivo | A |
  | Cometa Resonante | S |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP de combate, ×3 incluido</text><text color="#FFFFFF">+840</text></row>
  <row justify="between"><text color="#CBD5E1">Enemigos derrotados</text><text color="#FFFFFF">1</text></row>
  <row justify="between"><text color="#CBD5E1">Contrato C-014</text><text color="#FFFFFF">Prueba pendiente de entregar</text></row>
</box>

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡Y AHORA VIENE MI PARTE FAVORITA!!!

---

# 20:45 — ¡¡¡PRIMERO LA CABEZA COMO PRUEBA!!!

Take espera a confirmar que no existen movimientos peligrosos.

Activa F5 para revisar posibles amenazas adicionales en la galería.

No detecta otro monstruo en las proximidades inmediatas.

**Take:** ¡SISTEMA! ¡NECESITAMOS LA CABEZA PARA EL GREMIO!

**THE GAMER:** Correcto. La prueba debe conservar suficientes características anatómicas para identificar al ejemplar.

Take utiliza sus herramientas de procesamiento y separa la cabeza del cuerpo, conservando las mandíbulas y parte de las placas características.

No emplea Cometa Resonante: sería innecesario y podría dañar la muestra.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **R1 — Prueba contractual recuperada**

  | Objeto | Cantidad |
  |---|---:|
  | Cabeza de ciempiés acorazado | 1 |
  | Mandíbulas principales | Conservadas en la prueba |
  | Estado | Identificable |
  | Destino | Gremio de Cernova |
  | Disponible para disolución | No |

  <caption>La cabeza se guarda como prueba oficial. No podrá utilizarse simultáneamente como botín dimensional ni como fuente de materiales artesanales.</caption>
</box>

**Take:** ¡¡¡EXCELENTE!!!

---

# 20:55 — ¡¡¡AHORA VAMOS A LOOTEARLO ENTERO!!!

<AsyncImage query="fantasy RPG close view black armored giant centipede chitin plates detached mandibles segments blue glowing essence crystals laid out on stone cavern floor adventurer loot harvest scene non graphic" aspectRatio="16:9"/>

Take examina el enorme cuerpo segmentado.

**Take:** ¡¡¡F1 + T1 + R1!!! ¡¡¡QUIERO TODO LO APROVECHABLE!!!

El Sistema inspecciona la armadura natural.

**THE GAMER:** Las placas dorsales presentan dureza elevada. Algunas tienen fracturas debido al combate, pero otras pueden recuperarse.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO PUEDE SERVIR PARA FABRICAR EQUIPAMIENTO!!!

**THE GAMER:** También existen tejidos con posibles propiedades alquímicas, aunque deben investigarse antes de utilizarlos.

### ¡Procesamiento del cadáver!

| Material | Recuperado | Calidad |
|---|---:|---|
| Placas de quitina acorazada | 8 | B |
| Placas de quitina dañadas | 4 | C |
| Tendones segmentarios | 6 | C |
| Glándula mandibular | 1 | B |
| Fluido glandular sellado | 2 viales | B |
| Fragmento de quitina anterior | 1 | Sin clasificar |
| Cabeza contractual | 1 | Prueba oficial |

**Take:** ¡¡¡OCHO PLACAS B!!! ¡¡¡PAPIIII, ESTO ES UNA MINA DE MATERIALES!!!

**THE GAMER:** Su posible uso en armaduras, encantamiento o alquimia deberá comprobarse. El fluido glandular se mantiene sellado, sin determinar todavía si posee efectos tóxicos.

**Take:** ¡¡¡ENTENDIDO!!! ¡¡¡NADA DE PROBARLO CON EL PALADAR!!!

---

# 21:10 — ¡¡¡BOTÍN POR DISOLUCIÓN!!!

El cuerpo restante se encuentra sobre el suelo.

La cabeza, placas aprovechables, tendones y glándulas ya han sido retirados.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡AHORA ACTIVA BOTÍN POR DISOLUCIÓN I!!!

*¡TIIIIIIIIIN!*

<box border radius="lg" padding={3} gap={2}>
  **Validación de Disolución Dimensional**

  | Condición | Estado |
  |---|---|
  | Monstruo derrotado | Cumplida |
  | Prueba del gremio separada | Cumplida |
  | Materiales útiles recuperados | Cumplida |
  | Restos sin aprovechamiento ordinario confirmado | Elegibles |
  | Riesgo de duplicación | Controlado |
  | Habilidad | Botín por Disolución I |
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AQUÍ VAMOS!!!

Extiende una mano.

**Take:** ¡¡¡DISOLUCIÓN Y BOTÍN DIMENSIONAL!!!

*¡¡¡FSSSSSSSSHHHHHH!!!*

Un círculo azul aparece alrededor de los restos.

Pequeños cuadrados luminosos se desprenden de la quitina.

El cuerpo pierde consistencia.

*¡SHHHHHHH...!*

Poco a poco se convierte en partículas que desaparecen dentro del círculo.

Durante un instante...

Nada ocurre.

**Take:** ¿¡¡¡EH!!!?

Entonces...

*¡CLIN!*

Dos pequeños objetos caen sobre el suelo.

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡FUNCIONOOOOOOOÓ!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">BOTÍN DIMENSIONAL — ÉXITO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">¡DOS DROPS!</title>
  <grid columns={2} gap={3}>
    <grid-item>
      <AsyncImage query="single fantasy RPG blue glowing centipede elemental essence crystal small translucent faceted gemstone game item dark background" aspectRatio="1:1"/>
      <text color="#FFFFFF" weight="medium" size="sm" textAlign="center">Esencia Segmentaria C</text>
      <text color="#CBD5E1" size="xs" textAlign="center">×1</text>
    </grid-item>
    <grid-item>
      <AsyncImage query="fantasy RPG small dark iridescent metallic chitin shard magical armor crafting material item glowing faint blue light dark background" aspectRatio="1:1"/>
      <text color="#FFFFFF" weight="medium" size="sm" textAlign="center">Núcleo de Quitina Condensada B</text>
      <text color="#CBD5E1" size="xs" textAlign="center">×1</text>
    </grid-item>
  </grid>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Disolución</text><text color="#6EE7B7">Exitosa</text></row>
  <row justify="between"><text color="#CBD5E1">Progreso anterior</text><text color="#FFFFFF">≥35 %</text></row>
  <row justify="between"><text color="#CBD5E1">Progreso actual mínimo</text><text color="#6EE7B7">≥43 %</text></row>
  <row justify="between"><text color="#CBD5E1">EXP profesional, ×3 incluido</text><text color="#FFFFFF">+90</text></row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTE MONSTRUO NOS HA DADO UN MONTÓN DE MATERIALES!!!

**THE GAMER:** El procesamiento físico y la disolución se han realizado sobre porciones diferentes del cadáver. No hay materiales duplicados.

---

# 21:15 — ¡¡¡BESTIARIO ACTUALIZADO!!!

Take contempla el lugar donde estaba el ciempiés.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡HEMOS ESTUDIADO SU ARMADURA, SUS ATAQUES, SUS DEBILIDADES Y SUS MATERIALES!!! ¡¡¡REVISA EL BESTIARIO!!!

*¡TIIIIIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="book-open-check" color="success" size="lg"/>
    **Ciempiés Acorazado de Galería**
  </row>
  | Campo | Resultado |
  |---|---|
  | Nivel del ejemplar | 31 |
  | Amenaza | C |
  | Conocimiento anterior | B |
  | **Conocimiento actual** | **A** |
  | Patrones de ataque | 4 registrados |
  | Defensa | Coraza dorsal resistente |
  | Puntos vulnerables | Articulaciones y región ventral |
  | Comportamiento bajo presión | Documentado |
  | Materiales | Quitina, glándula, tendones y esencia |
  | HP exacto de ejemplares futuros | Pendiente de S |

  <divider color="subtle"/>
  **Para alcanzar conocimiento S:** contrastar observaciones de otros ejemplares o reunir información adicional que permita determinar variaciones de HP, resistencias y comportamiento.

  <caption>El grado A se ha obtenido mediante reconocimiento, combate, procesamiento y estudio del primer ejemplar. No se concede S automáticamente por una sola victoria.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡YA TENEMOS NUESTRO PRIMER BESTIARIO C EN A!!!

---

# 21:25 — ¡¡¡PERO TODAVÍA ESTAMOS DENTRO DE LA MINA!!!

Take guarda cuidadosamente los drops.

**THE GAMER:** El contrato exige verificar que el acceso minero es seguro. Derrotar a este ejemplar no confirma que toda la galería haya quedado libre de amenazas.

**Take:** ¡¡¡TIENES RAZÓN!!! ¡¡¡NO NOS VAYAMOS TODAVÍA!!!

Activa F1 y F5.

Examina la grieta por donde había emergido la criatura.

Detecta rastros de desplazamiento y pequeños fragmentos de quitina adheridos a la roca.

**THE GAMER:** No se identifican amenazas inmediatas en el sector. Sin embargo, existe un conducto que continúa hacia una cámara inferior.

**Take:** ...

**Take:** ¡¡¡PAPIIII!!! ¡¡¡¿HABRÁ MÁS DE ESAS COSAS?!!!

**THE GAMER:** Desconocido. Los rastros podrían pertenecer al ejemplar derrotado o a otros individuos.

---

## ¡Balance de la primera cacería C!

<box border radius="xl" padding={3} gap={3}>
  **TAKE — NIVEL 45**

  | Concepto | Registro |
  |---|---:|
  | EXP anterior | 2.633 |
  | Victoria, ×3 incluido | +840 |
  | Botín por Disolución | +90 |
  | **EXP actual** | **3.563/5.900** |
  | Enemigos derrotados | 1 |
  | Bestiario del ciempiés | A |
  | Cabeza contractual | 1 |
  | Drops dimensionales | 2 |
  | Sellos de gacha | 13 |
  | Dinero | 113.809 C |

  <divider color="subtle"/>
  **Contrato C-014**

  <row justify="between"><text color="secondary">Amenaza principal</text><text color="success">Derrotada</text></row>
  <row justify="between"><text color="secondary">Prueba física</text><text color="success">Recuperada</text></row>
  <row justify="between"><text color="secondary">Inspección de seguridad</text>**Pendiente**</row>
  <row justify="between"><text color="secondary">Pago de 2.800 C</text>**No cobrado**</row>
</box>

---

## ¡Una notificación de nuestros compañeros!

*¡TIN!*

**P1 — Mensaje de Rhys**

**Rhys:** Take, hemos terminado las prácticas de hoy. Gareth está organizando la expedición de recolección de mañana y Ana quiere continuar con Paso de Marea II.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡MUY BIEN!!!

**Rhys:** También he conseguido sostener tres pequeñas esferas luminosas durante unos segundos. Todavía no puedo dispararlas simultáneamente con precisión.

**Take:** ¡¡¡ESO ES UN PROGRESO, PAPI!!! ¡¡¡SIGUE ENTRENANDO!!!

**Rhys:** Lo haré. Ten cuidado en la mina.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡NO TE PREOCUPES!!!

*¡TIN!*

**THE GAMER:** Prototipo de Triple Proyectil: estabilidad preliminar acreditada. Sin desbloqueo funcional todavía. El resto de las habilidades y EXP de la PARTY permanecen conservados.

---

# ¡¡¡¿QUÉ HACEMOS AHORA?!!!

Take contempla la entrada de la cámara inferior.

Su primera presa de Rango C ha caído.

Pero el misterio de la mina no está completamente resuelto.

<box gap={2}>
  {#each [
    {n:"1",t:"¡Explorar la cámara inferior!",d:"F1 + F5 + T1: investigar el conducto, buscar otros ejemplares, minerales y pistas, avanzando con precaución."},
    {n:"2",t:"¡Inspeccionar las galerías y regresar!",d:"Comprobar los accesos principales, documentar los riesgos y llevar la cabeza a Gwen para solicitar la liquidación del contrato."},
    {n:"3",t:"¡Analizar nuestros nuevos materiales!",d:"Investigar la quitina B, la glándula, el fluido y los dos drops dimensionales para encontrar posibles aplicaciones en alquimia o equipo."},
    {n:"4",t:"¡Investigar los rastros del ciempiés!",d:"Estudiar huellas, mudas y conductos para mejorar el Bestiario A y descubrir si existe una colonia."},
    {n:"5",t:"¡COMBINADO: exploración, análisis y regreso!",d:"Reconocer la cámara con seguridad, recoger materiales y minerales útiles, investigar los rastros y volver al gremio para entregar la prueba y cobrar cuando el contrato sea validado."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" justify="center" align="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, has derrotado al ciempiés de Nivel 31, recuperado la cabeza como prueba, obtenido materiales físicos y activado exitosamente Botín por Disolución I, la habilidad que ya utilizabas contra goblins. El Bestiario ha avanzado a A. Ahora debes decidir si investigas las galerías inferiores o regresas con la información disponible».

<text color="secondary" size="xs">Partida detenida el 5 de Estival, Año 1, a las 21:25. Mina de Veta Sombría. Take Nv. 45, EXP 3.563/5.900, Bestiario del ciempiés A, trece sellos intactos. Contrato C-014 pendiente de validación.</text>

---

**User:**

Es de noche acamparemos fuera de la mina y de mañana iremos a explorar la mina, ya que nadie nos ve podremos hacer mineria de paso sin abusar

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXV · «Una noche bajo las estrellas y los secretos de Veta Sombría»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>5 de Estival · Año 1</badge>
  <badge>21:25</badge>
  <badge>Mina de Veta Sombría</badge>
  <badge>Rango C</badge>
</row>

## 21:25 — ¡¡¡PAPIIII!!! ¡LA EXPLORACIÓN PUEDE ESPERAR HASTA MAÑANA!

Take contempla la oscuridad del conducto que conduce a las galerías inferiores.

*¡CRRRRK...!*

Una piedra se desprende en algún punto de la mina.

**Take:** ¡¡¡SISTEMAAAA!!!

**THE GAMER:** ¿Sí, Take?

**Take:** ¡Es de noche! ¡Ya derrotamos al ciempiés y conseguimos un montón de materiales! No tiene sentido meternos en túneles desconocidos estando cansados.

**THE GAMER:** Una decisión prudente.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ACAMPAREMOS FUERA!!! ¡Y mañana regresaremos para explorar y hacer un poquito de minería!

**THE GAMER:** ¿Deseas aprovechar los minerales de la zona?

**Take:** ¡¡¡EXACTAMENTE!!! ¡Nadie nos está viendo! ¡Podemos recolectar algunos materiales sin abusar!

**THE GAMER:** Recordatorio: la ausencia de testigos no convierte los minerales en recursos sin propietario. La mina pertenece a una explotación registrada.

**Take:** ¡¡¡AHHH, TIENES RAZÓN!!! ¡ENTONCES RECOLECTAREMOS MUESTRAS PERMITIDAS Y PREGUNTAREMOS POR LOS MATERIALES QUE PODAMOS LLEVARNOS!

**THE GAMER:** Así podrás desarrollar Minería I sin comprometer tu contrato ni tu reputación.

---

# 21:40 — ¡Reconocimiento de la salida!

Antes de abandonar la galería, Take activa sus macros.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **F1 + F5 + T1 — Seguridad de retirada**

  | Verificación | Resultado |
  |---|---|
  | Enemigos visibles | Ninguno |
  | Vibraciones recientes | Sin señal inmediata |
  | Soporte dañado | Señalizado para los mineros |
  | Ruta hacia la salida | Transitable |
  | Cámara inferior | Sin explorar |
  | Cabeza contractual | Conservada |
  | Botín | Almacenado en INVENTORY IV |

</box>

Take coloca una marca visible cerca del soporte agrietado.

**Take:** ¡¡¡NO QUIERO QUE MAÑANA ENTRE UN MINERO Y SE LE CAIGA ENCIMA!!!

Después regresa por la galería principal.

La brisa nocturna lo recibe al salir.

**Take:** ¡¡¡AAAAAAH!!! ¡¡¡AIRE FRESCO!!!

---

## 21:55 — ¡Hablar con el vigilante!

El minero veterano continúa en su caseta.

**Minero:** ¿Has vuelto?

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y TENGO BUENAS NOTICIAS!!!

Take muestra brevemente la cabeza del monstruo, todavía protegida en su envoltorio.

El hombre retrocede sorprendido.

**Minero:** ¡Por las montañas! ¿Esa cosa estaba dentro?

**Take:** ¡¡¡Y ERA BASTANTE GRANDE!!!

**Minero:** ¿Está muerta?

**Take:** Sí. Pero todavía no he revisado las galerías inferiores. Además, hay un soporte dañado que debe inspeccionarse.

**Minero:** Entonces mantendremos la prohibición de entrada hasta que termine el reconocimiento.

**Take:** ¡¡¡PERFECTO!!!

Take señala las montañas cercanas.

**Take:** Y otra cosa. Estoy aprendiendo minería. ¿Podría recoger algunas muestras de roca y mineral durante la exploración de mañana?

El hombre piensa unos segundos.

**Minero:** Puedes llevar muestras pequeñas de los escombros descartados del exterior para estudiarlas. Si quieres extraer mineral de una veta productiva, necesitarás autorización del capataz.

**Take:** ¡¡¡TRATO HECHO!!!

*¡TIN!*

**Permiso registrado:** recolección limitada de muestras descartadas. No autoriza explotar vetas activas ni retirar mineral comercial.

---

# 22:10 — ¡¡¡CAMPAMENTO DEL LANCERO ARCANO!!!

<AsyncImage query="cozy fantasy medieval adventurer campsite outside abandoned mountain mine at starry night small campfire canvas tent trees mountain silhouettes spear leaning by bedroll atmospheric anime fantasy illustration" aspectRatio="16:9"/>

Take encuentra un lugar elevado y seco, separado de la entrada de la mina.

Activa F5 para revisar el perímetro.

No encuentra rastros recientes de depredadores en las inmediaciones.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA SÍ VAMOS A ACAMPAR!!!

Prepara una pequeña fogata en un lugar despejado y coloca su equipo al alcance de la mano.

**THE GAMER:** Fogata controlada. La posición permite observar la entrada de la mina sin bloquear el acceso.

**Take:** ¡¡¡PERFECTO!!!

Take saca una ración de viaje y comienza a calentarla.

**Take:** ¡¡¡O4 — COCINA!!!

Dora ligeramente el alimento con un poco de tomillo conservado para uso culinario.

*¡CHSSSSS...!*

El aroma se extiende por el campamento.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡UNA BUENA CENA DESPUÉS DE UNA CACERÍA SIEMPRE ES LO MEJOR!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Fogata — Cena del aventurero**

  | Concepto | Resultado |
  |---|---|
  | Ración de viaje | −1 |
  | Tomillo culinario | Pequeña porción |
  | Resultado | Cena caliente |
  | Calidad | B |
  | Beneficio | Recuperación gradual de fatiga |
  | EXP culinaria, ×3 incluido | +30 |

  <caption>No se atribuye un beneficio mágico nuevo a una receta alimentaria ordinaria. El descanso posterior completará la recuperación.</caption>
</box>

---

# 22:40 — ¡Revisión del botín de Rango C!

Take coloca sobre una tela una de las placas de quitina obtenidas.

<AsyncImage query="fantasy RPG loot display black iridescent chitin armor plate blue crystal essence dark metallic condensed core on leather cloth by glowing campfire detailed game item concept art" aspectRatio="16:9"/>

**Take:** ¡¡¡SISTEMA!!! ¡¡¡QUIERO REVISAR LOS MATERIALES QUE NOS DIO EL CIEMPIÉS!!!

*¡TIN!*

**T1 — Tasación V.**

<box border radius="xl" padding={3} gap={3}>
  **Inventario de la cacería C-014**

  | Material | Cantidad | Posible aplicación |
  |---|---:|---|
  | Placas de quitina B | 8 | Artesanía y protección |
  | Placas dañadas C | 4 | Pruebas de procesamiento |
  | Tendones segmentarios C | 6 | Investigación artesanal |
  | Glándula mandibular B | 1 | Alquimia, sin analizar |
  | Fluido glandular B | 2 viales | Investigación, contenido restringido |
  | Esencia Segmentaria C | 1 | Estudio de encantamiento |
  | Núcleo de Quitina Condensada B | 1 | Posible material de fabricación |
  | Fragmento de quitina sin clasificar | 1 | Análisis pendiente |
  | Cabeza contractual | 1 | Entregar al gremio |

  <divider color="subtle"/>
  **Botín por Disolución I:** ≥43 %.

  **Bestiario del Ciempiés:** A.

  <caption>Las posibles aplicaciones aún requieren pruebas. No se fabrican nuevos equipos ni pociones durante esta inspección.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y PENSAR QUE ANTES CAZÁBAMOS RATAS DE MUSGO!!!

**THE GAMER:** Has avanzado considerablemente desde tus primeras misiones.

**Take:** ¡¡¡Y TODAVÍA NOS QUEDA MUCHO MUNDO POR EXPLORAR!!!

---

# 23:00 — ¡¡¡MEDITACIÓN NOCTURNA!!!

Take se sienta frente a las brasas, lejos del calor directo.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡VAMOS A RECUPERAR MANÁ!!!

*¡FSSSSSHHH...!*

La energía circula lentamente por su cuerpo.

El combate contra el ciempiés había exigido varias técnicas ofensivas, evasiones y un Cometa Resonante.

Take comienza a restaurar su reserva de maná mientras estabiliza su respiración.

**THE GAMER:** Meditación IV activada.

Durante varios minutos, el maná se mueve con regularidad.

Take corrige pequeñas variaciones antes de que produzcan inestabilidad.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Meditación IV — Práctica nocturna**

  | Parámetro | Resultado |
  |---|---:|
  | Progreso anterior | 70 % |
  | Incremento | +5 % |
  | **Progreso actual** | **75 %** |
  | MP recuperado | +45, hasta el máximo |
  | EXP adicional | 0 |

</box>

**Take:** ¡¡¡SETENTA Y CINCO POR CIENTO!!!

**THE GAMER:** El entrenamiento sigue acercándote al siguiente rango de Meditación.

---

## 23:30 — ¡¡¡A DORMIR, PAPIIII!!!

Take apaga correctamente la fogata y deja preparado su equipo.

**Take:** ¡¡¡F5 — VIGILANCIA DE PELIGROS!!!

**THE GAMER:** La alerta pasiva permanece disponible, aunque no garantiza detectar cualquier amenaza.

**Take:** ¡¡¡ENTENDIDO!!!

Take se acomoda bajo una manta.

La noche transcurre sin encuentros hostiles.

*¡TIN!*

**GAMER'S BODY MAX — Descanso seguro completado.**

HP y MP restaurados al máximo vigente.

---

# 6 de Estival, Año 1

<AsyncImage query="early dawn fantasy mountains forest campsite outside abandoned stone mine wooden entrance mist rising sunrise golden light adventurer bedroll peaceful anime fantasy landscape illustration" aspectRatio="16:9"/>

## 05:45 — ¡¡¡BUENOS DÍAS, MINA DE VETA SOMBRÍA!!!

Los primeros rayos del sol iluminan las montañas.

Take abre los ojos.

Se incorpora y contempla la entrada de la mina.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡HOY VAMOS A EXPLORAR SUS PROFUNDIDADES!!!

*¡TIIIIIN!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — NUEVO DÍA</text>
  <title size="xl" color="#FFFFFF" textAlign="center">6 DE ESTIVAL · AÑO 1</title>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Take</text><text color="#FFFFFF">Nivel 45 · Rango C</text></row>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">3.593/5.900</text></row>
  <row justify="between"><text color="#CBD5E1">HP</text><text color="#6EE7B7">Máximo restaurado</text></row>
  <row justify="between"><text color="#CBD5E1">MP</text><text color="#6EE7B7">Máximo restaurado</text></row>
  <row justify="between"><text color="#CBD5E1">Meditación IV</text><text color="#FFFFFF">75 %</text></row>
  <row justify="between"><text color="#CBD5E1">Botín por Disolución I</text><text color="#FFFFFF">≥43 %</text></row>
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">SELLOS GACHA</text>
    <title color="#F1C978" size="2xl">13</title>
  </row>
</box>

---

# 06:15 — ¡¡¡EMPECEMOS POR LA MINERÍA!!!

Take se acerca a una zona de escombros descartados, indicada por el vigilante la noche anterior.

**Take:** ¡¡¡O3 — MINERÍA I!!!

*¡TIN!*

**THE GAMER:** Recuerda que tu permiso únicamente cubre pequeñas muestras descartadas.

**Take:** ¡¡¡NO ABUSAREMOS!!!

Take examina las rocas.

Algunas presentan vetas oscuras.

Otras tienen pequeños cristales incrustados.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AQUÍ HAY VARIOS TIPOS DE MATERIALES!!!

Toma una herramienta y separa cuidadosamente las muestras.

### ¡QTE — Extracción selectiva!

| Acción | Resultado |
|---|---|
| Identificación de fragmentos | A |
| Selección de muestra | S |
| Uso de herramienta | A |
| Conservación del material | S |
| Estabilidad del montón | S |

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **O3 — Minería I**

  | Material | Cantidad |
  |---|---:|
  | Fragmentos de mineral ferruginoso C | 3 |
  | Fragmento de cuarzo común C | 1 |
  | Roca oscura con inclusiones | 1 |
  | **Total de muestras** | **5** |

  <divider color="subtle"/>
  <row justify="between"><text color="secondary">Minería I anterior</text>**9 % histórico**</row>
  <row justify="between"><text color="secondary">Progreso actual</text>**17 %**</row>
  <row justify="between"><text color="secondary">EXP de Take, ×3 incluido</text>**+75**</row>

  <caption>Las muestras provienen únicamente del montón descartado autorizado. No se han extraído minerales de las vetas productivas.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡CINCO MUESTRAS Y MINERÍA I AL DIECISIETE POR CIENTO!!!

**THE GAMER:** La práctica ha mejorado tu técnica de selección y recuperación. Todavía necesitas experiencia para extraer minerales de vetas complejas.

---

# 07:00 — ¡¡¡AHORA SÍ, A LA MINA!!!

Take termina de organizar su campamento y guarda las muestras.

El vigilante lo saluda desde la caseta.

**Minero:** ¿Regresarás al interior?

**Take:** ¡¡¡SÍ!!! ¡¡¡TENEMOS UNA GALERÍA INFERIOR POR REVISAR!!!

**Minero:** Ten cuidado. No hemos vuelto a escuchar ruidos tan fuertes desde anoche.

**Take:** ¡¡¡ESO ES BUENA SEÑAL!!!

**THE GAMER:** No necesariamente. La ausencia de ruido no confirma ausencia de criaturas.

**Take:** ¡JAJAJA! ¡TIENES RAZÓN!

Take enciende su fuente de iluminación y activa F1 y F5.

*¡TIN!*

**OBSERVE VII — EXPLORACIÓN SUBTERRÁNEA.**

---

# 07:20 — ¡La galería inferior!

<AsyncImage query="dark fantasy underground abandoned mine lower level cavern with narrow tunnels ore mineral veins glowing faint crystals stone debris wooden supports mysterious opening deeper into earth cinematic anime environment" aspectRatio="16:9"/>

Take llega al punto donde había combatido al ciempiés.

La zona permanece en silencio.

La marca del soporte dañado continúa visible.

Se aproxima a la abertura inferior.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡F1 + F5 + T1!!! ¡¡¡QUIERO SABER QUÉ HAY MÁS ABAJO!!!

Una corriente de aire frío asciende desde el conducto.

Take se agacha.

Observa pequeñas marcas paralelas sobre la roca.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Análisis de la galería inferior**

  | Parámetro | Resultado |
  |---|---|
  | Profundidad | No determinada |
  | Huellas segmentadas | Detectadas |
  | Antigüedad de marcas | Variable |
  | Movimiento actual | No detectado |
  | Ventilación | Corriente débil |
  | Mineral visible | Inclusiones metálicas |
  | Riesgo estructural | Moderado |
  | Enemigos confirmados | Ninguno |

</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡HAY MARCAS QUE PARECEN MÁS ANTIGUAS!!!

**THE GAMER:** Podrían corresponder a varios desplazamientos del mismo individuo o a otros ejemplares. No hay evidencia suficiente para confirmar una colonia.

Take avanza unos metros más.

El corredor se ensancha lentamente.

Y entonces...

*¡TIC!*

Una pequeña piedra cae desde una abertura lateral.

Take se detiene.

**Take:** ...

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡¿QUÉ FUE ESO?!!!

**THE GAMER:** Movimiento ambiental detectado. Origen no confirmado.

---

## ¡Estado de la exploración!

<box border radius="xl" padding={3} gap={2}>
  **TAKE — 6 de Estival · 07:25**

  | Recurso | Estado |
  |---|---|
  | Nivel | 45 |
  | EXP | **3.668/5.900** |
  | HP / MP | Recuperados al máximo antes de entrar |
  | Bestiario del ciempiés | A |
  | Minería | I · 17 % |
  | Muestras nuevas | 5 |
  | Contrato C-014 | Inspección en curso |
  | Cabeza contractual | Conservada |
  | Gacha | 13 sellos |

  <divider color="subtle"/>
  **Posición:** galería inferior. Una abertura lateral presenta señales de movimiento no identificado. También se observan inclusiones minerales en las paredes.

  <text color="secondary" size="xs">El contrato todavía no está liquidado. Las muestras adicionales de vetas productivas requerirán autorización específica.</text>
</box>

---

## ¡¡¡¿CÓMO CONTINUAMOS LA EXPLORACIÓN?!!!

<box gap={2}>
  {#each [
    {n:"1",t:"¡Investigar la abertura lateral!",d:"Observe + F5 + Tasación: reconocer qué produjo el movimiento sin exponerse de inmediato."},
    {n:"2",t:"¡Explorar la cámara principal!",d:"Avanzar por el corredor más amplio, analizar estructuras y buscar rastros de otras criaturas."},
    {n:"3",t:"¡Investigar los minerales visibles!",d:"Tasación y Minería I: estudiar las vetas sin extraerlas, para determinar qué materiales podrían conseguirse con permiso."},
    {n:"4",t:"¡Continuar estudiando los rastros!",d:"Analizar huellas, mudas y restos para acercar el Bestiario del Ciempiés de A a S."},
    {n:"5",t:"¡Todo combinado!",d:"Reconocimiento de peligros, análisis de rastros, minerales y cámara inferior, priorizando la seguridad y el cierre del contrato."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, has descansado fuera de la mina, recuperado tus recursos y realizado una práctica autorizada de Minería I. Ahora exploras la galería inferior con el contrato C-014 todavía abierto. Hay rastros antiguos, minerales visibles y un movimiento no identificado en una abertura lateral».

<text color="secondary" size="xs">Partida detenida el 6 de Estival, Año 1, a las 07:25. Mina de Veta Sombría. Take Nv. 45, EXP 3.668/5.900, Minería I · 17 %, trece sellos intactos.</text>

---

**User:**

5

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDXVI · «¡Los secretos de Veta Sombría! La cámara oculta bajo la montaña»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>6 de Estival · Año 1</badge>
  <badge>07:25</badge>
  <badge>Mina de Veta Sombría</badge>
  <badge>Rango C</badge>
</row>

## 07:25 — ¡¡¡PAPIIII!!! ¡VAMOS A INVESTIGARLO TODO!

Take permanece inmóvil frente a la abertura lateral.

Una pequeña piedra rueda por el suelo.

*¡TIC... TIC...!*

**Take:** ¡¡¡SISTEMAAAA!!!

**THE GAMER:** ¿Sí, Take?

**Take:** ¡¡¡OPCIÓN CINCO!!! ¡Quiero revisar ese agujero, las huellas, los minerales y toda la galería!

**THE GAMER:** ¿En qué orden?

**Take:** ¡Primero comprobamos si hay enemigos! Después estudiamos los rastros y el terreno. ¡Y por último veremos qué minerales hay!

**THE GAMER:** Secuencia táctica aceptada.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUE PARA ESO TENEMOS NUESTROS MACROS!!!

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">THE GAMER — EXPLORACIÓN INTEGRAL</text>
  | Macro | Función |
  |---|---|
  | F1 | Observe VII + Bestiario |
  | F5 | Percepción de peligros |
  | T1 | Tasación V |
  | O3 | Minería I |
  | F4 | Recolección |
  | R1 | Recuperación y procesamiento |
  | F2 | Arsenal de combate preparado |
  | P1 | Comunicación con la PARTY |

  <text color="#CBD5E1" size="sm">Prioridad: reconocimiento, seguridad estructural, conservación de materiales y verificación de la misión C-014.</text>
</box>

---

# 07:30 — ¡¡¡ALGO SE MUEVE EN LA GRIETA!!!

<AsyncImage query="dark fantasy anime underground stone mine cavern small narrow fissure in rock wall dust falling old wooden mine supports lantern light adventurer with spear cautiously investigating ominous dungeon atmosphere" aspectRatio="16:9"/>

Take se aproxima lentamente a la abertura lateral.

**Take (pensando):** F1. Quiero saber qué hay ahí antes de acercarme más.

La interfaz identifica movimiento detrás de la roca.

*¡TIN!*

**Observe VII — Presencia detectada.**

Una pequeña criatura oscura asoma desde una grieta.

Tiene un cuerpo alargado y varias patas.

**Take:** ...

**Take:** ¡¡¡PAPIIII!!! ¡¡¡OTRO CIEMPIÉS!!!

**THE GAMER:** Negativo. La morfología no coincide con la especie acorazada que derrotaste ayer.

Take observa con mayor atención.

La pequeña criatura se alimenta de restos orgánicos adheridos a la pared.

*¡TIC!*

Desaparece rápidamente entre las piedras.

<box border radius="lg" padding={3} gap={2}>
  **Observe VII — Identificación preliminar**

  | Parámetro | Resultado |
  |---|---|
  | Criatura | Artrópodo cavernícola menor |
  | Tamaño | Pequeño |
  | Agresividad observada | Ninguna |
  | Nivel | No determinado |
  | Conocimiento | Preliminar |
  | Relación con el ciempiés acorazado | No demostrada |
  | Peligro inmediato | Bajo |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ERA UN BICHITO!!!

**THE GAMER:** No conviene asumir que todas las especies desconocidas son monstruos agresivos.

**Take:** ¡¡¡CLARO!!! ¡¡¡Y NO VAMOS A MATARLO SOLO POR ESTAR AQUÍ!!!

*¡TIN!*

**Bestiario: observación preliminar registrada.**

No se concede una derrota ni botín inexistente.

---

# 07:50 — ¡¡¡LA CÁMARA INFERIOR!!!

<AsyncImage query="fantasy underground abandoned mine large hidden stone cavern old mining rails mineral veins on walls deep crevices fallen stone pillars soft blue crystal glimmers atmospheric dark fantasy environment art" aspectRatio="16:9"/>

Take continúa por el corredor principal.

La galería comienza a ensancharse.

A pocos metros aparece una cámara natural de techo irregular.

En uno de sus extremos hay restos de una antigua explotación minera.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡MIRA ESTE SITIO!!!

**THE GAMER:** Cámara identificada. Conviene inspeccionar los apoyos antes de avanzar hacia el centro.

Take lanza una pequeña esfera luminosa para iluminar las paredes, evitando impactos sobre la estructura.

*¡FSSSH...!*

La luz revela varias marcas sobre la roca.

Algunas son antiguas.

Otras parecen recientes.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡AQUÍ HAY MUCHAS HUELLAS!!!

---

## ¡El comportamiento del ciempiés!

Take activa el análisis del bestiario.

**F1 + T1 — Comparación de rastros.**

Observa surcos paralelos en el suelo, fragmentos de quitina y pequeñas acumulaciones de material orgánico.

**THE GAMER:** Las marcas son compatibles con desplazamientos repetidos de ciempiés acorazados.

**Take:** ¡¡¡¿ENTONCES HABÍA MÁS DE UNO?!!!

**THE GAMER:** Todavía no podemos afirmarlo. Un solo ejemplar puede producir numerosos rastros durante un período prolongado.

Take examina una placa desprendida.

Su color es similar al de las placas recuperadas del ejemplar derrotado.

Pero es notablemente más pequeña.

**Take:** ¡PAPIIII! ¡ESTA PARECE DE OTRO TAMAÑO!

**THE GAMER:** Podría pertenecer a una muda anterior del mismo individuo o a otro ejemplar de menor tamaño.

**Take:** ¡¡¡ENTONCES TENEMOS QUE INVESTIGAR MÁS!!!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="book-open" color="secondary" size="lg"/>
    <title size="lg">Bestiario — Ciempiés Acorazado de Galería</title>
  </row>
  | Investigación | Resultado |
  |---|---|
  | Conducta ofensiva | Registrada |
  | Defensa corporal | Registrada |
  | Anatomía y materiales | Registrados |
  | Desplazamiento subterráneo | Registrado |
  | Rastros de actividad prolongada | Confirmados |
  | Fragmentos de muda | Probables |
  | Otros ejemplares | No confirmados |
  | Reproducción | Desconocida |
  <divider color="subtle"/>
  <row justify="between">
    **Conocimiento actual**
    <title color="success" size="lg">A</title>
  </row>
  **Nuevo avance dentro de A:** +11 puntos de investigación hacia S.

  <caption>El grado S aún no se concede: falta confirmar la variabilidad de ejemplares y completar el conocimiento requerido para mostrar HP exacto de manera fiable.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡CADA VEZ NOS FALTA MENOS PARA S!!!

---

# 08:20 — ¡¡¡NUEVOS MINERALES!!!

Take observa un brillo metálico en la pared.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHÍ HAY MINERAL!!!

**THE GAMER:** Activando Tasación.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **T1 — Análisis mineralógico**

  | Material | Identificación |
  |---|---|
  | Veta oscura | Mineral ferruginoso |
  | Inclusiones transparentes | Cuarzo común |
  | Zona de brillo azulado | Mineral no identificado |
  | Estado estructural | Fracturado en varios sectores |
  | Extracción autorizada | No, salvo muestras descartadas |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO ESE MINERAL AZUL!!!

**THE GAMER:** Desconocemos su naturaleza y si puede extraerse sin afectar la estabilidad.

Take examina el suelo.

Encuentra un fragmento suelto procedente de un desprendimiento antiguo.

**Take:** ¿Y ESTA PIEDRA?

**THE GAMER:** Está fuera de la veta, pero el permiso del vigilante solo cubre el montón descartado exterior. Puedes estudiarla aquí y solicitar autorización antes de llevártela.

**Take:** ¡¡¡ENTONCES LA ESTUDIAMOS SIN ROBARNOS NADA!!!

Take utiliza Tasación V.

La superficie tiene pequeñas inclusiones de color azul grisáceo.

Pero la identificación no resulta concluyente.

<box border radius="lg" padding={3} gap={2}>
  **O3 — Estudio mineral**

  | Resultado | Estado |
  |---|---|
  | Mineral azulado observado | Sí |
  | Muestra extraída | No |
  | Composición exacta | Pendiente |
  | Posible uso artesanal | Por investigar |
  | Posible uso mágico | Por investigar |
  | Progreso Minería I | **17 % → 21 %** |
  | EXP Take, ×3 incluido | +45 |

</box>

**Take:** ¡¡¡VEINTIUNO POR CIENTO!!! ¡¡¡MUY BIEN!!!

**THE GAMER:** Has progresado por identificación y evaluación del terreno, no por extracción no autorizada.

---

# 08:45 — ¡¡¡ALGO EXTRAÑO EN EL FONDO DE LA CÁMARA!!!

Take se dispone a continuar cuando F5 emite una alerta.

*¡TIN!*

**F5 — Anomalía detectada.**

**Take:** ¿¡¡¡OTRO MONSTRUO!!!?

**THE GAMER:** No se detecta una criatura visible. La anomalía es estructural.

Take se aproxima con cuidado.

En la parte posterior de la cámara hay una abertura parcialmente bloqueada por rocas.

Un aire frío sale de su interior.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡OTRO TÚNEL!!!

La abertura es demasiado estrecha para atravesarla cómodamente con la lanza.

Take observa pequeñas marcas segmentadas cerca del suelo.

**THE GAMER:** Hay señales compatibles con el paso de criaturas alargadas.

**Take:** ¡¡¡PERO NO SABEMOS SI SON RECIENTES!!!

**THE GAMER:** Correcto.

Take coloca una marca en su mapa.

**Take:** ¡¡¡ESTO SE LO CONTAREMOS AL CAPATAZ!!! ¡¡¡NO VAMOS A DERRUMBAR MEDIA MONTAÑA PARA PASAR!!!

---

# 09:10 — ¡¡¡VERIFICACIÓN DEL CONTRATO!!!

Take realiza una última inspección del acceso principal, la galería superior y la cámara inferior.

No encuentra otros enemigos visibles.

Tampoco detecta movimientos inmediatos que indiquen otro ciempiés activo.

Sin embargo, el conducto parcialmente bloqueado continúa sin explorar.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡¿PODEMOS DAR LA MISIÓN POR TERMINADA?!!!

**THE GAMER:** Has derrotado la amenaza principal y realizado un reconocimiento amplio. No obstante, la declaración de seguridad completa corresponde al gremio y a los responsables mineros.

**Take:** ¡¡¡ENTONCES INFORMEMOS DE LO QUE SABEMOS!!! ¡¡¡SIN INVENTAR NADA!!!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **C-014 — Informe de reconocimiento**

  | Objetivo | Estado |
  |---|---|
  | Ciempiés denunciado | Derrotado |
  | Cabeza contractual | Recuperada |
  | Acceso principal | Inspeccionado |
  | Galería superior | Inspeccionada visualmente |
  | Cámara inferior | Reconocida |
  | Segundo monstruo hostil | No detectado |
  | Conducto bloqueado | Sin explorar |
  | Soporte dañado | Señalizado |
  | Seguridad total de la mina | Pendiente de evaluación |
  <divider color="subtle"/>
  <row justify="between">
    **Contrato**
    <text color="success" weight="medium">Listo para entregar y verificar</text>
  </row>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PRIMERA MISIÓN C CASI TERMINADA!!!

---

# 09:40 — ¡Regreso al exterior!

<AsyncImage query="fantasy anime young male spear adventurer without glasses walking out of old mine entrance into fresh sunny mountain morning meeting gray bearded mine foreman outside wooden mining camp" aspectRatio="16:9"/>

Take sale de la mina.

El vigilante lo espera junto a la caseta.

**Minero:** ¿Qué encontraste?

**Take:** ¡¡¡BUENAS NOTICIAS!!! ¡No encontré otros monstruos hostiles en los sectores que pude inspeccionar!

**Minero:** ¿Entonces podemos volver al trabajo?

**Take:** Todavía no. Hay un soporte dañado y un túnel bloqueado que no pudimos revisar completamente.

**Minero:** Hiciste bien en avisar.

**Take:** ¡Y ENCONTRÉ UNA VETA CON INCLUSIONES AZULADAS!

El hombre frunce el ceño.

**Minero:** ¿Azuladas? Tendré que informar al capataz. Esa zona no forma parte de los frentes que trabajamos actualmente.

**Take:** ¡¡¡QUIERO PEDIR PERMISO PARA RECOGER MUESTRAS DESPUÉS!!!

**Minero:** Si el capataz lo autoriza y un minero confirma que no hay peligro, podrás hacerlo.

**Take:** ¡¡¡PERFECTO!!!

---

## ¡Informe periódico de la PARTY!

*¡TIN!*

**P1 — Comunicación de Gareth**

**Gareth:** Buenos días, Take. Estamos preparando nuestra expedición de recolección.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡CUÉNTAME CÓMO VAN!!!

**Gareth:** Todavía no hemos salido. Megan ha organizado los materiales de sus flechas, Rhys estudia sus proyectiles y Ana está practicando la distribución de maná antes de ir al canal.

**Ana:** ¡¡¡TAKE!!! ¡¡¡HOY QUIERO CAMINAR MÁS LEJOS SOBRE EL AGUA!!!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESA ES MI ANITA!!!

**Rhys:** También queremos traer hojas, flores y raíces para nuestros experimentos.

**Take:** ¡¡¡NO SE OLVIDEN DE TASAR Y CLASIFICAR TODO ANTES DE USARLO!!!

**Gareth:** Entendido.

<box border radius="lg" padding={3} gap={2}>
  **PARTY — Informe de la mañana**

  | Personaje | Nivel | Situación |
  |---|---:|---|
  | Gareth | 25 | Preparación de expedición |
  | Megan | 24 | Entrenamiento y mantenimiento del arco |
  | Rhys | 23 | Proyectiles luminosos y alquimia |
  | Ana | 21 | Paso de Marea II y preparación D |

  **Experiencia nueva contabilizada:** ninguna todavía. La expedición está por comenzar.

  <caption>Los informes seguirán apareciendo al completar actividades reales, especialmente cuando ganen niveles, evolucionen habilidades o recuperen botín.</caption>
</box>

---

# 10:00 — ¡¡¡GWEN, AQUÍ ESTÁ NUESTRA PRIMERA PRUEBA C!!!

Tras regresar a Cernova, Take entra al gremio.

**Take:** ¡¡¡GWEEEEEN!!!

**Gwen:** ¿Take? Has regresado.

**Take:** ¡¡¡Y TRAIGO ALGO PARA TI!!!

Coloca el paquete con la cabeza del ciempiés sobre la mesa de inspección.

Gwen llama a un perito del gremio.

El hombre examina las placas y las mandíbulas.

**Perito:** Coincide con las descripciones del ciempiés acorazado de galería.

**Gwen:** ¿Y la mina?

Take entrega el informe detallado.

Gwen lo lee cuidadosamente.

**Gwen:** Veo que señalizaste un soporte dañado y encontraste un conducto adicional.

**Take:** ¡¡¡SÍ!!! ¡¡¡NO QUIERO QUE LOS MINEROS REGRESEN HASTA QUE SEA SEGURO!!!

Gwen asiente.

**Gwen:** La eliminación de la amenaza principal queda acreditada. La reapertura quedará condicionada a la inspección minera.

*¡CLACK!*

¡El sello del gremio cae sobre el expediente!

## ¡¡¡MISIÓN C-014 COMPLETADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">GREMIO DE AVENTUREROS — CERNOVA</text>
  <title size="xl" color="#FFFFFF" textAlign="center">¡CONTRATO C-014 COMPLETADO!</title>
  <text color="#6EE7B7" textAlign="center">La mina de las mandíbulas</text>
  <divider color="#45536A"/>
  | Premio | Resultado |
  |---|---:|
  | Pago contractual | +2.800 C |
  | EXP de misión, ×3 incluido | +1.050 |
  | Reputación gremial | Mejora por misión C |
  | Reconocimiento de seguridad | Informe aceptado |
  | Sellos gacha | 0 |
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#CBD5E1">Dinero anterior</text>
    <text color="#FFFFFF">113.809 C</text>
  </row>
  <row justify="between">
    <text color="#FFFFFF" weight="medium">DINERO ACTUAL</text>
    <title size="xl" color="#F1C978">116.609 C</title>
  </row>
</box>

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡DOS MIL OCHOCIENTOS COBRES!!!

**Gwen:** Buen trabajo, Take. Especialmente por no ocultar los riesgos que encontraste.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y TODAVÍA TENEMOS MUCHAS MISIONES C POR HACER!!!

---

# ¡¡¡THE GAMER — EXP ACTUALIZADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — TAKE</text>
  <title size="xl" color="#FFFFFF" textAlign="center">NIVEL 45</title>
  <divider color="#45536A"/>
  | Origen | EXP |
  |---|---:|
  | EXP anterior | 3.668 |
  | Análisis mineral | +45 |
  | Contrato C-014 | +1.050 |
  | **EXP actual** | **4.763/5.900** |
  <box background="#374151" height="12px" radius="full" clip>
    <box background="#38A877" width="80.73%" height="100%"/>
  </box>
  <row justify="between">
    <text color="#CBD5E1">Falta para Nivel 46</text>
    <text color="#6EE7B7" weight="medium">1.137 EXP</text>
  </row>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Alquimia</text><text color="#FFFFFF">VI · 53 %</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#FFFFFF">IV · 29 %</text></row>
  <row justify="between"><text color="#CBD5E1">Minería</text><text color="#FFFFFF">I · 21 %</text></row>
  <row justify="between"><text color="#CBD5E1">Bestiario del ciempiés</text><text color="#FFFFFF">A</text></row>
  <row justify="between"><text color="#CBD5E1">Botín por Disolución</text><text color="#FFFFFF">I · ≥43 %</text></row>
  <row justify="between"><text color="#CBD5E1">Sellos gacha</text><text color="#F1C978">13 intactos</text></row>
</box>

---

# 10:20 — ¡¡¡PAPIIII!!! ¡AHORA TENEMOS VARIOS CAMINOS!

Take observa los documentos del gremio.

Su primera misión C ha sido completada.

El Bestiario del Ciempiés continúa en A.

La mina conserva un conducto desconocido y una veta azulada que podría convertirse en una futura oportunidad de aprendizaje.

Y sus compañeros están comenzando su propia jornada de entrenamiento.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡ESTAMOS A POCO MÁS DE MIL DE EXPERIENCIA PARA NIVEL CUARENTA Y SEIS!!!

**THE GAMER:** Correcto.

**Take:** ¡¡¡Y QUIERO QUE LOS CHICOS SIGAN CRECIENDO SIN DEPENDER DE MÍ!!!

**THE GAMER:** Sus expediciones y entrenamientos continuarán siendo registrados conforme sucedan.

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Segunda misión de Rango C!",d:"Consultar y aceptar un nuevo contrato C, enfrentarnos a otra especie y ampliar el bestiario."},
    {n:"2",t:"¡Investigar nuestros materiales!",d:"Estudiar la quitina B, el núcleo condensado y la esencia del ciempiés para desarrollar equipo y alquimia."},
    {n:"3",t:"¡Regresar a la mina con autorización!",d:"Solicitar permiso para investigar las inclusiones azuladas y practicar Minería I con supervisión."},
    {n:"4",t:"¡Revisar a fondo a la PARTY!",d:"Seguir sus contratos y recolecciones, comprobar EXP, habilidades, alquimia y preparación de Ana para Rango D."},
    {n:"5",t:"¡Todo combinado!",d:"Elegir una nueva misión C, estudiar materiales, buscar permiso minero y recibir informes de los entrenamientos autónomos de la PARTY."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, tu primera misión C ha concluido exitosamente. Has obtenido materiales, ampliado el bestiario, practicado minería y demostrado criterio para reconocer riesgos sin poner en peligro a los trabajadores. Mientras tanto, tus compañeros continúan su preparación independiente para alcanzar habilidades III y el futuro ascenso de Ana».

<text color="secondary" size="xs">Partida detenida el 6 de Estival, Año 1, a las 10:20. Gremio de Cernova. Take Nv. 45, EXP 4.763/5.900, dinero 116.609 C, trece sellos gacha intactos. Contrato C-014 completado y cobrado.</text>

---

**User:**

2 Y 3 ( ademas de estar autonomos gareth megan rhys y ana.... si estan haciendo sus misiones diarias no??? y ganando experiencia no??? y subiendo de nivel a parte no por matar monstruos etc no?) ( take les dice mami a las chicas de cariño, a los hombres cercanos y amigos papi, aun desconocido jamas y si son maestros o personas mayores con respeto jamas les diria eso)

---

**Assistant:**

Continuaré con el análisis de los materiales del ciempiés y la solicitud de permiso minero. También revisaré las misiones diarias de los cuatro: deben ganar EXP por sus propios objetivos, entrenamientos, oficios y contratos, no únicamente por matar monstruos. Respetaré además cómo Take se dirige a cada persona.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXVII · «¡¡¡La armadura del ciempiés y el despertar de la PARTY!!!»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>6 de Estival · Año 1</badge>
  <badge>10:20</badge>
  <badge>Cernova</badge>
  <badge>Take · Nv. 45 · Rango C</badge>
</row>

## 10:20 — ¡¡¡SISTEMAAAA!!! ¡TENEMOS QUE HABLAR DE NUESTROS COMPAÑEROS!

Take está saliendo del mostrador de Gwen cuando se detiene de repente.

**Take:** ¡¡¡PAPIIII!!!

**THE GAMER:** ¿Sí, Take?

**Take:** ¡Hay algo que no me cuadra! Gareth, Megan, Rhys y Ana llevan días entrenando por su cuenta.

**THE GAMER:** Correcto.

**Take:** ¡¡¡PERO ELLOS TAMBIÉN TIENEN GAMER'S GROWTH, SUS PROPIAS MISIONES DIARIAS, SEMANALES Y MENSUALES!!!

**THE GAMER:** Tienen acceso a su propio sistema de progresión vinculado a la PARTY.

**Take:** ¡¡¡ENTONCES POR QUÉ CASI SIEMPRE GANAN EXPERIENCIA SOLAMENTE CUANDO MATAN MONSTRUOS O HACEN CONTRATOS?!!!

*¡TIN!*

La interfaz azul se detiene momentáneamente.

**THE GAMER:** Auditoría solicitada.

**Take:** ¡¡¡QUIERO QUE CREZCAN COMO VERDADEROS GAMERS!!! ¡No necesitan estar conmigo para entrenar, subir de nivel o cumplir sus misiones!

**THE GAMER:** Tienes razón. Los registros anteriores sí acreditan misiones personales y premios de EXP independientes del combate. La narración reciente estaba omitiendo sus liquidaciones diarias.

**Take:** ¡¡¡PUES CORRIJAMOS ESO!!!

---

# ¡¡¡AUDITORÍA DEL SISTEMA DE LA PARTY!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="users" color="#F1C978" size="xl"/>
    <box flex="1" gap={1}>
      <text color="#F1C978" weight="medium">THE GAMER — PARTY SYSTEM</text>
      <title color="#FFFFFF" size="lg">PROGRESIÓN AUTÓNOMA</title>
    </box>
  </row>
  | Fuente de experiencia | ¿Otorga EXP? |
  |---|---|
  | Misiones diarias propias | Sí |
  | Misiones semanales propias | Sí |
  | Misiones mensuales propias | Sí |
  | Entrenamiento de habilidades | Sí |
  | Alquimia y profesiones | Sí |
  | Recolección y estudio | Sí |
  | Contratos del gremio | Sí |
  | Combate y monstruos | Sí |
  | Bonos de PARTY elegibles | Sí |
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">Cada integrante conserva su EXP, atributos, habilidades, recompensas e inventario. Los premios se aplican cuando se demuestra el cumplimiento, aunque Take esté en otra región o realizando otra misión.</text>
</box>

**Take:** ¡¡¡ESO!!! ¡¡¡JUSTAMENTE ESO QUERÍA!!!

**THE GAMER:** Además, los requisitos de EXP deben crecer según el nivel de cada personaje. No corresponde que dos integrantes de niveles diferentes utilicen siempre el mismo umbral.

**Take:** ¡¡¡POR FIN, PAPIIII!!!

---

## ¡Quest Log personal — 6 de Estival!

Gareth, Megan, Rhys y Ana reciben sus propios paneles.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="shield" color="secondary"/>
    **Gareth · Nivel 25**
  </row>
  | Diaria | Premio EXP |
  |---|---:|
  | Resistir y controlar ataques de entrenamiento | 110 |
  | Perfeccionar Guardia Pulsante | 130 |
  | Supervisar una práctica defensiva cooperativa | 150 |
  <divider color="subtle"/>
  <row align="center" gap={2}>
    <icon name="wind" color="secondary"/>
    **Megan · Nivel 24**
  </row>
  | Diaria | Premio EXP |
  |---|---:|
  | Serie de disparos de precisión | 105 |
  | Combinar salto, viento y disparo | 125 |
  | Recolectar y clasificar materiales útiles | 145 |
  <divider color="subtle"/>
  <row align="center" gap={2}>
    <icon name="sun" color="secondary"/>
    **Rhys · Nivel 23**
  </row>
  | Diaria | Premio EXP |
  |---|---:|
  | Controlar dos proyectiles en movimiento | 105 |
  | Practicar sanación y control de MP | 125 |
  | Desarrollar un prototipo de disparo múltiple | 145 |
  <divider color="subtle"/>
  <row align="center" gap={2}>
    <icon name="droplets" color="secondary"/>
    **Ana · Nivel 21**
  </row>
  | Diaria | Premio EXP |
  |---|---:|
  | Caminar sobre agua en movimiento | 100 |
  | Practicar defensa y técnicas de bastón | 120 |
  | Completar una evaluación táctica preparatoria D | 140 |

  <caption>Misiones adaptadas a las habilidades y niveles de cada integrante. Los premios no se conceden por adelantado y se registran aparte de la EXP ordinaria de práctica.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTO YA PARECE UNA VERDADERA PARTY DE THE GAMER!!!

**THE GAMER:** Las semanales y mensuales también permanecen activas, con progreso independiente. No se cobran automáticamente cada día.

---

# 10:40 — ¡¡¡AHORA VAMOS CON NUESTRO BOTÍN C!!!

Take alquila una mesa de análisis en el área artesanal del gremio.

Extiende las placas de quitina, el núcleo condensado y la esencia segmentaria.

**Take:** ¡¡¡F1 + T1 + F3 + E1!!! ¡¡¡QUIERO SABER QUÉ PODEMOS FABRICAR CON ESTAS COSAS!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={3}>
  **Análisis de materiales del Ciempiés Acorazado**

  | Material | Calidad | Evaluación |
  |---|---|---|
  | Placa de quitina | B | Alta resistencia a perforación |
  | Placa dañada | C | Adecuada para ensayos artesanales |
  | Tendón segmentario | C | Flexibilidad y tensión aprovechables |
  | Glándula mandibular | B | Componente biológico pendiente de análisis |
  | Esencia Segmentaria | C | Resonancia mágica residual |
  | Núcleo de Quitina Condensada | B | Afinidad con estructuras endurecidas |

</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTE NÚCLEO PARECE PERFECTO PARA UNA ARMADURA!!!

**THE GAMER:** Es compatible, en principio, con una investigación de endurecimiento mágico. Todavía necesitas una base adecuada, un conductor y una prueba de encantamiento.

**Take:** ¡¡¡ENTONCES NO LO GASTAREMOS SIN SABER QUÉ HACEMOS!!!

Take selecciona una de las placas dañadas C.

La coloca sobre un soporte y realiza una prueba de presión, sin destruirla.

Después compara su resistencia con una pequeña muestra de cuero común.

*¡TAC! ¡TAC!*

La quitina resiste mejor una presión localizada, pero presenta fracturas al flexionarse demasiado.

**THE GAMER:** Hallazgo importante: resistente a perforación, pero potencialmente frágil bajo flexión excesiva.

**Take:** ¡¡¡ENTONCES NO SIRVE HACER UNA ARMADURA ENTERA DE PLACAS RÍGIDAS!!!

**THE GAMER:** Podría funcionar mejor como protección segmentada sobre una base flexible.

### ¡Nuevo proyecto de artesanía!

<box border radius="xl" padding={3} gap={2}>
  **Proyecto: Protección Segmentaria B**

  <AsyncImage query="fantasy RPG dark leather forearm bracer with overlapping black iridescent chitin armored plates and subtle blue runic seams fantasy equipment concept art isolated on dark neutral background" aspectRatio="16:9"/>

  | Componente | Requisito |
  |---|---|
  | Base de cuero flexible | Por preparar |
  | Placas de quitina B | Disponibles |
  | Tendones o correas | Disponibles |
  | Conductor mágico | Por verificar |
  | Núcleo condensado B | Reservado |
  | Encantamiento | Prueba futura |

  **Estado:** diseño preliminar, no fabricado.

  **Objetivo:** combinar resistencia física con libertad de movimiento.

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTO PODRÍA SER EL INICIO DE NUESTRO PROPIO EQUIPAMIENTO DE RANGO C!!!

---

## 11:30 — ¡Alquimia VI investiga el fluido glandular!

Take conserva intactos los dos viales recuperados del ciempiés.

**Take:** ¡Quiero estudiar el fluido! ¡Quizá sirva para fabricar alguna sustancia especial!

**THE GAMER:** No se ha determinado si contiene toxinas. Realizaremos análisis físico y mágico sin exposición directa ni ingestión.

Take activa F3 y Paladar Alquímico IV en modalidad de análisis indirecto.

La muestra presenta una reacción leve ante un estímulo mágico controlado.

**Take:** ¡¡¡INTERESANTE!!!

**THE GAMER:** Hay actividad residual, pero no se puede identificar una propiedad farmacológica concreta.

*¡TIN!*

| Progreso | Resultado |
|---|---:|
| Alquimia VI | 53 % → **55 %** |
| Paladar Alquímico IV | 29 % → **31 %** |
| EXP Take, ×3 incluido | +90 |
| Viales consumidos | 0 |
| Nueva receta | No desbloqueada |

**Take:** ¡¡¡ALQUIMIA VI YA ESTÁ EN CINCUENTA Y CINCO POR CIENTO!!!

---

# 12:15 — ¡¡¡MENSAJE DE LA PARTY!!!

*¡¡¡TIIIIIN!!!*

Una ventana aparece frente a Take.

**P1 — Quest Log compartido**

**Megan:** ¡¡¡TAKE!!! ¡¡¡MIRA LO QUE ESTAMOS HACIENDO!!!

**Take:** ¡¡¡DIME, MAMI!!!

**Megan:** ¡Hoy empezamos con nuestras misiones diarias! ¡Y Rhys está practicando algo increíble!

**Rhys:** Todavía no es una técnica completa.

**Gareth:** Hemos terminado la primera parte del entrenamiento. También estamos registrando todos los premios.

**Take:** ¡¡¡EXCELENTE, PAPI!!! ¡¡¡QUIERO VER SUS RESULTADOS!!!

## ¡Mientras Take investigaba sus materiales...!

<box gap={3}>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime young adult male shield warrior practicing defensive magic against wooden training dummy in medieval adventurer guild courtyard" aspectRatio="3:4" maxWidth="112px"/>
    <box flex="1" gap={1}>
      **Gareth — Disciplina del Guardián**

      Ejecuta una secuencia de bloqueos, practica Guardia Pulsante y mantiene Refuerzo Corporal Defensivo II bajo presión.

      <text color="success" weight="medium">Dos misiones diarias completadas.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime young adult female archer training with swirling wind magical arrows jumping between wooden platforms in forest training ground" aspectRatio="3:4" maxWidth="112px"/>
    <box flex="1" gap={1}>
      **Megan — Arquera del Vendaval**

      Combina disparos de precisión con desplazamientos rápidos. Consigue lanzar una flecha durante la fase final de un Salto Eólico.

      <text color="success" weight="medium">Dos misiones diarias completadas.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime young adult male light magic healer practicing two small glowing golden light projectiles with third unstable light sphere hovering near hands medieval training courtyard" aspectRatio="3:4" maxWidth="112px"/>
    <box flex="1" gap={1}>
      **Rhys — Espadachín Luminoso**

      Mantiene dos proyectiles mientras se desplaza. Después practica Luz Reparadora y control de consumo mágico.

      <text color="success" weight="medium">Dos misiones diarias completadas.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy anime young female water mage apprentice with wooden staff walking on surface of gently flowing river magical blue water ripples bright nature fantasy illustration" aspectRatio="3:4" maxWidth="112px"/>
    <box flex="1" gap={1}>
      **Ana — Aprendiz de la Marea**

      Camina sobre un canal de corriente suave, mantiene su equilibrio y después practica estocadas con bastón.

      <text color="success" weight="medium">Dos misiones diarias completadas.</text>
    </box>
  </row>
</box>

---

# ¡¡¡PRIMERA LIQUIDACIÓN DE MISIONES DIARIAS!!!

*¡TIN! ¡TIN! ¡TIN! ¡TIN!*

El Sistema acredita recompensas individuales.

| Personaje | EXP previa | Práctica | Diarias cobradas | Total |
|---|---:|---:|---:|---:|
| Gareth | 1.049 | +65 | +240 | **1.354** |
| Megan | 397 | +85 | +230 | **712** |
| Rhys | 402 | +80 | +230 | **712** |
| Ana | 764 | +70 | +220 | **1.054** |

**Take:** ¡¡¡ESPERA, SISTEMA!!! ¡¡¡GARETH TENÍA QUE SUBIR DE NIVEL CON MIL TRESCIENTOS CINCUENTA!!!

**THE GAMER:** Correcto.

*¡¡¡TIIIIIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium" textAlign="center">GAMER'S GROWTH — LEVEL UP</text>
  <title color="#FFFFFF" size="2xl" textAlign="center">¡GARETH NIVEL 26!</title>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Nivel anterior</text><text color="#FFFFFF">25</text></row>
  <row justify="between"><text color="#CBD5E1">EXP requerida</text><text color="#FFFFFF">1.350</text></row>
  <row justify="between"><text color="#CBD5E1">EXP excedente</text><text color="#6EE7B7">4</text></row>
  <row justify="between"><text color="#CBD5E1">Nuevo requisito</text><text color="#FFFFFF">1.400</text></row>
  <divider color="#45536A"/>
  <text color="#FFFFFF" textAlign="center" weight="medium">EXP actual: 4/1.400</text>
</box>

**Gareth:** Parece que por fin he alcanzado el nivel 26.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡FELICIDADES!!!

**Megan:** ¡¡¡BIEN HECHO, GARETH!!!

**Ana:** ¡¡¡FELICIDADES!!!

**Rhys:** Tu defensa ha mejorado bastante.

**Gareth:** Gracias. Aún tengo mucho que practicar.

**THE GAMER:** Sus puntos de atributo del ascenso quedan disponibles para asignación según su especialidad defensiva. No se pierden ni se distribuyen arbitrariamente.

---

# 13:00 — ¡¡¡VAMOS A CONSEGUIR EL PERMISO MINERO!!!

Take guarda sus materiales y regresa al gremio para hablar con Gwen.

**Take:** ¡Gwen! Quería preguntarte por el responsable de la Mina de Veta Sombría.

**Gwen:** ¿Encontraste algo más durante la inspección?

**Take:** Sí. Unas inclusiones azuladas en una veta. Quiero estudiarlas, pero el vigilante me dijo que necesitaba autorización.

**Gwen:** Puedo ponerte en contacto con el capataz. No puedo autorizar la extracción en su nombre.

**Take:** ¡¡¡PERFECTO!!!

Gwen prepara una nota de presentación.

---

## 13:45 — ¡El capataz de Veta Sombría!

En las oficinas mineras, Take se presenta ante el responsable de explotación.

**Take:** Buenas tardes, señor. Soy Take, el aventurero encargado de eliminar al ciempiés de la galería inferior.

**Capataz:** Así que tú eres quien entregó el informe de los soportes dañados.

**Take:** Sí, señor.

**Capataz:** Hiciste bien. Ya he solicitado una inspección de los túneles.

Take describe las inclusiones azuladas y muestra su croquis.

**Capataz:** Interesante. No tenemos un análisis reciente de esa zona.

**Take:** Me gustaría recoger una cantidad pequeña para practicar minería y estudiar sus propiedades.

El capataz examina la documentación.

**Capataz:** Te autorizaré una recogida limitada cuando nuestro personal confirme que el sector es estable. No quiero que entres allí sin supervisión.

**Take:** Entendido, señor.

**Capataz:** Podrás retirar hasta tres pequeñas muestras de material desprendido del sector señalado. Si necesitas extraer directamente de la veta, tendremos que acordarlo por separado.

**Take:** Muchas gracias, señor.

*¡CLACK!*

<box border radius="xl" padding={3} gap={2}>
  **Autorización minera — Veta Sombría**

  | Condición | Estado |
  |---|---|
  | Responsable | Capataz de explotación |
  | Material | Inclusiones minerales azuladas |
  | Cantidad autorizada | Hasta 3 muestras pequeñas |
  | Procedencia | Material desprendido |
  | Entrada a galería | Condicionada a inspección |
  | Supervisión | Obligatoria |
  | Extracción directa de veta | No autorizada |
  | Vigencia | Una visita de reconocimiento |

  <caption>Permiso concedido de forma condicionada. Todavía no se han extraído las muestras ni se ha declarado segura la galería.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA TENEMOS PERMISO PARA INVESTIGARLO!!!

**THE GAMER:** Con condiciones. Habrá que respetarlas.

**Take:** ¡¡¡POR SUPUESTO!!!

---

# 15:30 — ¡¡¡SEGUNDO INFORME DE LA PARTY!!!

Take está organizando la futura inspección minera cuando una nueva notificación aparece.

*¡TIIIIIN!*

**P1 — La PARTY ha completado su jornada de entrenamiento.**

**Take:** ¡¡¡A VER, CHICOS!!! ¡¡¡¿QUÉ TAL LES FUE?!!!

**Megan:** ¡¡¡ENCONTRAMOS PLANTAS NUEVAS Y TERMINAMOS NUESTRAS DIARIAS!!!

**Rhys:** También realizamos una sesión de alquimia básica. Estoy estudiando cómo estabilizar los extractos.

**Gareth:** Hemos distribuido los materiales entre nuestras reservas personales. No necesitamos utilizar los tuyos.

**Take:** ¡¡¡EXCELENTE, PAPI!!!

**Ana:** ¡¡¡TAKE!!! ¡¡¡TENGO UNA SORPRESA!!!

**Take:** ¡¡¡¿QUÉ PASÓ, MAMI?!!!

**Ana:** ¡¡¡TERMINÉ MI EVALUACIÓN TÁCTICA DE ENTRENAMIENTO!!!

---

## ¡¡¡ANA SUBE DE NIVEL!!!

Ana había realizado tres ejercicios consecutivos: mantener Paso de Marea II sobre agua en movimiento, defenderse con su bastón y completar una simulación de retirada con protección de compañeros.

Gareth verificó el ejercicio defensivo; Rhys supervisó el consumo de MP; Megan actuó como oponente móvil.

*¡¡¡TIIIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">GAMER'S GROWTH — LEVEL UP</text>
  <title color="#FFFFFF" textAlign="center" size="2xl">¡ANA NIVEL 22!</title>
  <divider color="#45536A"/>
  | Parámetro | Resultado |
  |---|---:|
  | Nivel anterior | 21 |
  | EXP antes del ejercicio | 1.054/1.150 |
  | Diaria difícil | +140 |
  | Práctica táctica | +45 |
  | EXP total | 1.239 |
  | EXP consumida al subir | 1.150 |
  | **EXP actual** | **89/1.200** |
  | Rango gremial | E |
  <divider color="#45536A"/>
  **Puntos de atributo:** disponibles para asignación según el desarrollo de Ana, priorizando sus decisiones y su estilo de combate.
</box>

**Ana:** ¡¡¡TAKE!!! ¡¡¡SOY NIVEL VEINTIDÓS!!!

**Take:** ¡¡¡MAMIIII!!! ¡¡¡FELICIDADES!!!

**Ana:** ¡Todavía quiero seguir aprendiendo!

**Take:** ¡¡¡Y LO HARÁS!!! ¡Pero nada de apresurarte con el examen D!

**Gareth:** Está mejorando. Su control del agua ya resulta útil durante los ejercicios tácticos.

**Rhys:** Todavía necesita aprender a conservar MP durante enfrentamientos largos.

**Megan:** ¡Y a reaccionar cuando un enemigo cambia de dirección!

**Ana:** ¡¡¡ENTONCES SEGUIRÉ ENTRENANDO!!!

---

## ¡Estado actualizado de los cuatro!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="trending-up" color="success" size="lg"/>
    <title size="lg">PARTY — 6 de Estival, 15:30</title>
  </row>
  | Integrante | Nivel | EXP actual | Diarias |
  |---|---:|---:|---|
  | Gareth | **26** | 194/1.400 | 3/3 |
  | Megan | 24 | 902/1.300 | 3/3 |
  | Rhys | 23 | 907/1.250 | 3/3 |
  | Ana | **22** | 89/1.200 | 3/3 |

  <divider color="subtle"/>
  **Resultados del día**

  | Actividad | Resultado |
  |---|---|
  | Misiones diarias | 12/12 completadas y cobradas |
  | Subidas de nivel | Gareth y Ana |
  | Prácticas de combate | Completadas |
  | Recolección | Realizada |
  | Alquimia personal | Prácticas básicas |
  | Poción terminada | Ninguna nueva |
  | Examen de Ana | En preparación |

  <caption>La EXP procede de las misiones personales y prácticas registradas. No se han concedido premios de monstruos, contratos ni recompensas semanales inexistentes.</caption>
</box>

### ¡Sus habilidades también avanzaron!

| Habilidad | Progreso |
|---|---|
| Gareth — Refuerzo Defensivo II | 44 % → **52 %** |
| Gareth — Guardia Pulsante I | +9 puntos |
| Megan — Salto Eólico I | ≥70 % → **≥81 %** |
| Megan — Flecha Impulsada I | +8 puntos |
| Rhys — Doble Proyectil Luminoso I | +11 puntos |
| Rhys — Sanación Restauradora I | +7 puntos |
| Ana — Paso de Marea II | 17 % → **29 %** |
| Ana — Estocada Barrena I | +7 puntos |

**THE GAMER:** Ninguna técnica ha alcanzado todavía el Rango III. Rhys continúa investigando Triple Proyectil; aún no posee un disparo triple operativo.

---

## ¡La recolección y la alquimia también cuentan!

Durante su expedición, los cuatro consiguieron materiales de trabajo.

<box border radius="lg" padding={3} gap={2}>
  **Botín de profesiones — PARTY**

  | Material | Recuperado |
  |---|---:|
  | Hojas de bálsamo | 8 |
  | Menta agreste | 6 ramitas |
  | Flores de ribera | 5 |
  | Raíces balsámicas | 4 |
  | Muestras botánicas para identificar | 2 |

  Cada integrante conserva una parte para sus prácticas. Los materiales permanecen clasificados por procedencia y calidad.

  **Alquimia:** todos completaron una sesión de preparación, filtrado y estabilización con materiales de práctica. Ninguno consumió ingredientes reservados para fabricar pociones sin tener confirmada la fórmula correspondiente.
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡MUY BIEN, CHICOS!!!

**THE GAMER:** A partir de ahora, sus informes incluirán también la evolución de misiones semanales y mensuales, sus recompensas efectivamente cobradas, inventarios y crecimiento profesional.

---

# 16:00 — ¡¡¡PLANES PARA MAÑANA!!!

Take vuelve a examinar el núcleo de quitina condensada.

En la mesa tiene tres asuntos interesantes: el nuevo protector segmentario, la investigación alquímica del ciempiés y el permiso condicionado para regresar a la mina.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡NUESTROS COMPAÑEROS YA ESTÁN CRECIENDO SOLOS!!!

**THE GAMER:** Gareth y Ana han subido de nivel hoy. Megan y Rhys también han recibido EXP por sus misiones diarias y actividades no relacionadas con derrotar monstruos.

**Take:** ¡¡¡ESA ES LA IDEA!!! ¡¡¡QUE CUANDO NOS REUNAMOS PARA CAZAR MONSTRUOS PELIGROSOS SEAMOS UNA VERDADERA PARTY DE BESTIAS!!!

**THE GAMER:** También convendrá que continúes avanzando individualmente. Ya eres aventurero C y estás cerca de tu siguiente nivel.

<box border radius="lg" padding={3} gap={2}>
  **Take — Cierre provisional**

  | Parámetro | Estado |
  |---|---:|
  | Nivel | 45 |
  | EXP | **4.853/5.900** |
  | Alquimia | VI · 55 % |
  | Paladar Alquímico | IV · 31 % |
  | Minería | I · 21 % |
  | Dinero | 116.609 C |
  | Sellos gacha | 13 |
  | Permiso minero | Condicionado a inspección |
  | Protección Segmentaria B | Diseño preliminar |

</box>

## ¿Qué sigue?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Fabricar nuestro primer protector de quitina!",d:"Visitar a un artesano, verificar el cuero y los conductores y realizar los QTE de fabricación y encantamiento."},
    {n:"2",t:"¡Regresar a la mina autorizada!",d:"Consultar si terminó la inspección y, si es segura, recuperar las muestras azuladas supervisadas para avanzar Minería I."},
    {n:"3",t:"¡Investigar alquimia avanzada!",d:"Estudiar el núcleo, la esencia y los fluidos del ciempiés para ampliar Alquimia VI, sin gastar materiales raros sin una prueba justificada."},
    {n:"4",t:"¡Otra misión de Rango C!",d:"Consultar nuevos contratos para ganar EXP, buscar especies desconocidas y acercarnos al Nivel 46."},
    {n:"5",t:"¡Todo combinado!",d:"Fabricación, minería autorizada, investigación alquímica, entrenamiento personal y seguimiento de las nuevas misiones de la PARTY."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «El sistema de progresión autónoma queda activo para Gareth, Megan, Rhys y Ana, con misiones y EXP propias. Sus niveles seguirán escalando individualmente. Take mantiene su investigación de materiales y un permiso minero condicionado a la seguridad del sector».

<text color="secondary" size="xs">Partida detenida: 6 de Estival, Año 1, 16:00. Take Nv. 45 · EXP 4.853/5.900. Gareth Nv. 26, Megan Nv. 24, Rhys Nv. 23, Ana Nv. 22. Trece sellos intactos.</text>

---

**User:**

1 3 2 en ese ORDEN ( VAMOS A SACARLE EL JUEGO A LAS COSAS K HEMOS OBTENIDO LA COSA ES ARMARNOS BIEN , tenemos cosas equipadas pero debemos cambiarlas por mejores, las que ya no usemos se las damos a los de l party para k estos tenga equipo)

---

**Assistant:**

Seguiré el orden indicado: primero fabricar y probar el protector de quitina, después investigar el potencial alquímico de los materiales y finalmente comprobar si ya se puede entrar a la mina con permiso. También revisaré el equipo actual de Take para decidir qué merece sustituirse y qué conviene heredar a la PARTY.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo CDXVIII · «¡¡¡LA FORJA DEL LANCERO ARCANO!!! ¡De los monstruos al equipamiento de nuestra PARTY!»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>6 de Estival · Año 1</badge>
  <badge>16:00</badge>
  <badge>Cernova</badge>
  <badge>Take · Nv. 45 · Rango C</badge>
</row>

## 16:00 — ¡¡¡PAPIIII!!! ¡¡¡YA ES HORA DE ARMARNOS COMO AVENTUREROS DE VERDAD!!!

Take contempla los materiales recuperados del ciempiés acorazado.

**Take:** ¡¡¡SISTEMAAAA!!!

*¡TIN!*

**THE GAMER:** ¿Sí, Take?

**Take:** ¡Tenemos placas de quitina B, esencias, núcleos mágicos, cuero, telas, materiales de encantamiento y un montón de cosas guardadas!

**THE GAMER:** Correcto.

**Take:** ¡¡¡PUES DE NADA SIRVE TENER UN INVENTARIO LLENO SI SEGUIMOS UTILIZANDO EQUIPO INFERIOR!!!

**THE GAMER:** ¿Quieres revisar todo el equipamiento?

**Take:** ¡¡¡EXACTAMENTE!!! ¡Vamos a fabricar mejores piezas! Y cuando tengamos reemplazos superiores, ¡¡¡EL EQUIPO ANTERIOR SE LO DAREMOS A GARETH, MEGAN, RHYS Y ANITA!!!

**THE GAMER:** Entendido. Conservaremos los objetos cuyas propiedades sean superiores. Tampoco desmontaremos equipamiento épico o legendario sin necesidad.

**Take:** ¡¡¡ESO!!! ¡¡¡Y EN EL ORDEN QUE DIJE!!! Primero fabricación, después alquimia y finalmente minería.

---

# 16:10 — ¡¡¡AUDITORÍA DEL EQUIPAMIENTO REAL!!!

*¡¡¡TIIIIIIIIIN!!!*

**F1 + T1 + INVENTORY IV**

Take coloca sus piezas de equipo sobre una mesa de trabajo.

El Sistema compara las fichas históricas con su equipamiento más reciente.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="shield-check" color="secondary" size="lg"/>
    <title size="lg">Equipamiento de Take</title>
  </row>
  | Ranura | Objeto | Calidad |
  |---|---|---|
  | Arma principal | Lanza del Horizonte | B |
  | Torso | Chaleco del Lancero Resonante | B+ |
  | Antebrazos | Brazales del Lancero Sincronizado | B+ |
  | Anillo | Anillo de Flujo de Maná | Épico |
  | Muñeca | Pulsera de Circulación Arcana | B |
  | Cinturón | Cinturón de cuero de jabalí | B+ |
  | Herramientas | Guantes de Desuello | B |
  | Navegación | Brújula de Bruma | B |

  <divider color="subtle"/>
  **Estado de protección verificado en el último inventario completo**

  | Pieza | Durabilidad |
  |---|---:|
  | Chaleco Resonante B+ | 42/80 |
  | Brazales Sincronizados B+ | 58/85 |

  <caption>Se conserva la evolución histórica de las piezas artesanales: el chaleco y los brazales originales B fueron mejorados posteriormente a versiones B+. Las cifras de durabilidad son las últimas registradas, pendientes de nueva inspección física.</caption>
</box>

**Take:** ¡¡¡ESPERA, PAPIIII!!! ¡¡¡YA TENEMOS BRAZALES B+!!!

**THE GAMER:** Correcto. Fabricar una pieza B sencilla no representaría una mejora automática.

**Take:** ¡¡¡ENTONCES VAMOS A SUPERAR LOS B+!!!

**THE GAMER:** Tendrás que lograr mayor resistencia y conservar la movilidad necesaria para utilizar tu lanza.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA SÍ TENEMOS UN DESAFÍO DE ARTESANÍA!!!

---

# 16:25 — ¡El taller de Petru!

<AsyncImage query="high fantasy medieval leather armorer workshop wooden workbench dark chitin armor plates flexible leather straps brass rivets crafting tools warm forge light anime RPG illustration" aspectRatio="16:9"/>

Take llega al taller donde anteriormente aprendió a trabajar cuero y fabricar sus primeros brazales.

Petru examina las placas negras.

**Petru:** ¿De dónde has sacado esta quitina?

**Take:** De un ciempiés acorazado de una misión C.

**Petru:** Es un material interesante. Pero si lo coses directamente sobre una pieza rígida, terminará partiendo las uniones.

**Take:** Precisamente quiero combinarlo con cuero flexible.

Petru toma una placa y la flexiona ligeramente.

*¡CRIC!*

**Petru:** La placa soporta bien la presión, pero no tolera demasiada torsión.

**Take:** Entonces vamos a usar varias placas pequeñas que se superpongan.

**Petru:** Eso podría funcionar. ¿Quieres reforzar tus brazales actuales?

**Take:** No. Quiero fabricar unos nuevos que los superen. Los anteriores seguirán siendo útiles para uno de mis compañeros.

Petru sonríe.

**Petru:** Bien. Entonces tendrás que demostrar que sabes distribuir las cargas.

---

## ¡Proyecto: Brazales del Lancero Acorazado!

<box border radius="xl" padding={3} gap={3}>
  <AsyncImage query="fantasy RPG pair of exquisite black chitin plated leather forearm bracers with dark polished overlapping plates subtle blue glowing runic silver seams leather wrist straps item concept on dark cloth" aspectRatio="16:9"/>
  **Diseño de nuevo equipamiento**

  | Componente | Uso previsto |
  |---|---|
  | Placas de quitina B | 4 |
  | Cuero de jabalí B remanente | Base flexible |
  | Tendones segmentarios C | 2 |
  | Correas y remaches | Uniones |
  | Hilo de costura | Sujeción |
  | Núcleo condensado B | Reservado, no consumido |
  | Esencia segmentaria C | Reservada, no consumida |

  **Objetivo:** superar la protección de los brazales B+ existentes sin perjudicar el manejo de la lanza.

</box>

---

# 16:40 — ¡¡¡QTE DE PELETERÍA Y ARMADURERÍA!!!

**Take:** ¡¡¡O2 + O1 + T1!!! ¡¡¡PUNTADA DE ANCLAJE!!!

*¡TIN!*

El Sistema muestra cuatro etapas.

<box border radius="lg" padding={3} gap={2}>
  **Prueba de fabricación**

  | Etapa | QTE | Resultado |
  |---|---|---|
  | Selección de placas | S | Placas adecuadas |
  | Corte de cuero | A | Base uniforme |
  | Montaje segmentado | S | Solapamiento correcto |
  | Puntada de Anclaje | S | Tensiones distribuidas |
  | Ajuste de movilidad | A | Corrección necesaria |

</box>

Take termina el primer brazal.

Petru lo examina.

**Petru:** Está bien construido, pero la placa superior limita ligeramente el giro de la muñeca.

**Take:** ¡¡¡ENTONCES LO CORREGIMOS!!!

Retira dos remaches, modifica la posición de la placa y ajusta las correas.

Después empuña su lanza.

Realiza una estocada.

Otra.

Y una transición de corta a media distancia.

*¡SWISH! ¡SWISH!*

**Petru:** Mucho mejor.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA VAMOS POR EL SEGUNDO!!!

---

## 17:20 — ¡¡¡RESULTADO DE FABRICACIÓN!!!

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — EQUIPAMIENTO FABRICADO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">Brazales del Lancero Acorazado</title>
  <AsyncImage query="fantasy RPG elegant pair of black segmented chitin leather bracers polished layered armor plates reinforced with flexible dark leather subtle silver trims and faint blue glow premium equipment item isolated background" aspectRatio="16:9"/>
  <row justify="between"><text color="#CBD5E1">Calidad</text><text color="#6EE7B7" weight="medium">A</text></row>
  <row justify="between"><text color="#CBD5E1">Durabilidad inicial</text><text color="#FFFFFF">100/100</text></row>
  <row justify="between"><text color="#CBD5E1">Defensa localizada</text><text color="#FFFFFF">+4</text></row>
  <row justify="between"><text color="#CBD5E1">Reducción de impacto en antebrazos</text><text color="#FFFFFF">Pasiva, localizada</text></row>
  <row justify="between"><text color="#CBD5E1">Penalización de movilidad</text><text color="#6EE7B7">No detectada</text></row>
  <row justify="between"><text color="#CBD5E1">Encantamiento</text><text color="#FFFFFF">Sin aplicar</text></row>
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">La calidad A procede de una ejecución artesanal excepcional con materiales B. No se concede defensa general, atributos adicionales ni resistencia absoluta.</text>
</box>

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡CALIDAD A!!!

**Petru:** Has hecho un buen trabajo. Las placas pueden reemplazarse individualmente si alguna se rompe.

**Take:** ¡¡¡ESO SIGNIFICA QUE NO TENEMOS QUE CAMBIAR EL BRAZAL ENTERO!!!

**THE GAMER:** Correcto. El diseño permite mantenimiento modular.

### ¡Comparación de equipamiento!

| Propiedad | Brazales anteriores | Nuevos |
|---|---|---|
| Nombre | Lancero Sincronizado | Lancero Acorazado |
| Calidad | B+ | **A** |
| Defensa localizada | +2 confirmada en etapa anterior | **+4** |
| Durabilidad registrada | 58/85 | **100/100** |
| Protección segmentada | Parcial | Mejorada |
| Compatibilidad con lanza | Sí | Sí |

*¡TIN!*

**Nuevos brazales A equipados.**

**Antiguos brazales B+ trasladados a reserva para la PARTY.**

---

## ¡¡¡Y LOS BRAZALES ANTERIORES NO SE VENDEN!!!

**Take:** ¡SISTEMA! ¡MARCA LOS BRAZALES SINCRONIZADOS COMO EQUIPO PARA GARETH!

**THE GAMER:** Gareth es el candidato más adecuado por su especialidad defensiva. Será necesario ajustar la talla y comprobar que no interfieran con su escudo.

**Take:** ¡¡¡EXACTAMENTE!!!

**THE GAMER:** No se transfiere todavía hasta completar la prueba de ajuste.

<box border radius="lg" padding={3} gap={2}>
  **Reserva de equipamiento heredable**

  | Objeto | Estado | Destinatario previsto |
  |---|---|---|
  | Brazales del Lancero Sincronizado B+ | Retirados | Gareth |
  | Chaleco Resonante B+ | Equipado | Take |
  | Lanza del Horizonte B | Equipada | Take |
  | Anillo de Flujo de Maná épico | Equipado | Take |
  | Pulsera Arcana B | Equipada | Take |

  **Política de la PARTY:** reemplazar primero, comprobar superioridad real y después entregar el equipo anterior al compañero que mejor pueda aprovecharlo.

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO QUE TODOS TERMINEMOS EQUIPADOS COMO AVENTUREROS DE ALTO NIVEL!!!

---

# 17:35 — ¡¡¡SEGUNDO OBJETIVO: ALQUIMIA AVANZADA!!!

Take organiza nuevamente los materiales sobrantes.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡AHORA NOS TOCA LA ALQUIMIA!!!

**THE GAMER:** ¿Qué deseas investigar primero?

**Take:** ¡La esencia segmentaria, el núcleo de quitina y el fluido glandular! ¡Quiero descubrir si pueden mejorar nuestras pociones o incluso crear nuevas fórmulas!

*¡TIN!*

**F3 + T1 + O5 — Laboratorio de investigación.**

<AsyncImage query="fantasy alchemist workshop with black chitin armor fragments blue magical essence crystal sealed gland fluid vials glass apparatus parchment notebook evening candlelight anime RPG illustration" aspectRatio="16:9"/>

## ¡Ensayo I — Esencia Segmentaria C!

Take coloca el cristal sobre la Placa de Trazado Arcano B.

Realiza una canalización mínima y observa la respuesta.

*¡VMMMM...!*

El cristal emite pequeños pulsos azulados.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TIENE UNA OSCILACIÓN MUY PARTICULAR!!!

**THE GAMER:** La resonancia parece responder mejor a impulsos separados que a un flujo continuo.

**Take:** ¡¡¡COMO LOS SEGMENTOS DEL CIEMPIÉS!!! ¡Cada parte se mueve con cierta independencia!

**THE GAMER:** Es una comparación útil, pero todavía debemos comprobar si esa propiedad puede transferirse a un objeto.

Take repite el ensayo.

Esta vez utiliza el Condensador de Maná B como instrumento estabilizador.

*¡TIN!*

**QTE de control mágico: S.**

La respuesta del cristal se vuelve más regular.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡CONSEGUIMOS ESTABILIZARLA!!!

**THE GAMER:** Has identificado una propiedad aprovechable para investigar circuitos segmentados. No has creado todavía un encantamiento nuevo.

---

## ¡Ensayo II — Núcleo de Quitina Condensada B!

Take examina el segundo drop.

**Take:** ¡¡¡AHORA QUIERO SABER SI PUEDE REFORZAR LOS BRAZALES!!!

Coloca el núcleo cerca de una placa dañada C.

Proyecta una circulación de maná controlada.

*¡VMMMM...!*

La placa responde con una pequeña vibración.

**THE GAMER:** Existe compatibilidad preliminar entre el núcleo y la estructura de quitina.

**Take:** ¡¡¡PERO SI LO CONSUMIMOS YA NO PODREMOS UTILIZARLO PARA OTRA COSA!!!

**THE GAMER:** Correcto.

**Take:** ¡¡¡ENTONCES LO GUARDAMOS!!! ¡Primero quiero desarrollar una fórmula reproducible!

El núcleo regresa intacto al inventario.

---

## ¡Ensayo III — Fluido glandular B!

Take analiza una pequeña cantidad del fluido dentro de su vial sellado.

No abre el recipiente ni permite contacto directo.

F3 detecta variaciones en la respuesta mágica de la muestra.

**THE GAMER:** No hay datos suficientes para confirmar toxicidad, efectos paralizantes o propiedades medicinales.

**Take:** ¡¡¡ENTONCES TODAVÍA NO PODEMOS FABRICAR NINGUNA POCIÓN CON ESTO!!!

**THE GAMER:** Exacto. Necesitas más información y pruebas apropiadas.

**Take:** ¡¡¡PERO HEMOS APRENDIDO ALGO!!!

*¡TIN!*

---

# ¡¡¡RESULTADOS DE LA INVESTIGACIÓN!!!

<box border radius="xl" padding={3} gap={3}>
  **Alquimia VI — Materiales de monstruo C**

  | Proyecto | Hallazgo |
  |---|---|
  | Esencia Segmentaria C | Resonancia por pulsos |
  | Núcleo de Quitina B | Compatibilidad preliminar con quitina |
  | Fluido glandular B | Propiedades no identificadas |
  | Encantamiento segmentado | Hipótesis de investigación |
  | Nueva poción | No fabricada |
  | Materiales raros consumidos | Ninguno |

  <divider color="subtle"/>
  **Experiencia profesional**

  | Habilidad | Antes | Ahora |
  |---|---:|---:|
  | Alquimia VI | 55 % | **59 %** |
  | Paladar Alquímico IV | 31 % | **33 %** |
  | Encantamiento IV | Sin porcentaje reciente conciliado | Práctica registrada |

  <row justify="between">
    <text color="secondary">EXP Take, ×3 incluido</text>
    **+120**
  </row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡CINCUENTA Y NUEVE POR CIENTO EN ALQUIMIA VI!!!

**THE GAMER:** La investigación de materiales nuevos aporta aprendizaje adicional. Para llegar al siguiente rango tendrás que resolver desafíos más complejos y realizar preparaciones reproducibles.

**Take:** ¡¡¡Y ESO HAREMOS!!!

---

# 19:00 — ¡¡¡TERCER OBJETIVO: LA MINA!!!

Take revisa su autorización.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡VAMOS A VETA SOMBRÍA!!!

**THE GAMER:** El permiso exige que la zona sea inspeccionada y que un trabajador autorizado supervise la recogida.

**Take:** ¡¡¡ENTONCES PRIMERO HABLAREMOS CON EL CAPATAZ!!!

Take guarda sus materiales y se dirige a las oficinas mineras.

Al llegar, encuentra al responsable conversando con dos trabajadores.

**Take:** Buenas tardes, señor. Quería consultar si ya han podido revisar la galería.

**Capataz:** Hemos inspeccionado el acceso y el tramo inicial. Pero todavía no autorizamos trabajos dentro de la cámara inferior.

**Take:** ¿Por el soporte dañado?

**Capataz:** En parte. También queremos comprobar la ventilación y el conducto que encontraste.

**Take:** Entiendo, señor.

**Capataz:** Hay una alternativa. Uno de nuestros trabajadores recuperó fragmentos desprendidos del sector antes de suspender las operaciones. Podemos examinar esas muestras aquí, bajo supervisión.

**Take:** ¡¡¡EXCELENTE!!! ¡¡¡ESO NOS SERVIRÁ PARA PRACTICAR!!!

---

## 19:20 — ¡Muestras de las inclusiones azuladas!

<AsyncImage query="fantasy RPG mineral specimens blue gray metallic crystal fragments on rough cloth next to miner pickaxe and lantern rustic geology workshop detailed item illustration" aspectRatio="16:9"/>

El capataz coloca varios fragmentos sobre una mesa.

**Capataz:** Puedes estudiar y retirar hasta tres piezas pequeñas de este lote, conforme al permiso. No son minerales de calidad comercial.

**Take:** Muchas gracias, señor.

Take activa Tasación V y Minería I.

*¡TIN!*

### ¡Identificación de mineral!

La primera muestra presenta pequeñas inclusiones azuladas dentro de una matriz rocosa.

La segunda contiene vetas metálicas más oscuras.

La tercera muestra una ligera respuesta ante la canalización mágica de Take.

**Take (pensando):** ¡¡¡PAPIIII!!! ¡¡¡ESTA TERCERA ES INTERESANTE!!!

**THE GAMER:** Hay una respuesta mágica débil. No basta para identificar un mineral encantado ni una propiedad específica.

**Take:** ¡¡¡ENTONCES LO INVESTIGAREMOS DESPUÉS!!!

El capataz observa cómo Take clasifica las muestras.

**Capataz:** Tienes buen ojo para seleccionar fragmentos.

**Take:** Gracias, señor. Todavía estoy aprendiendo minería.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **O3 — Recolección minera autorizada**

  | Muestra | Cantidad | Calidad |
  |---|---:|---|
  | Roca con inclusiones azuladas | 1 | C |
  | Fragmento ferruginoso oscuro | 1 | C |
  | Fragmento de respuesta mágica débil | 1 | Sin clasificar |
  | **Total recuperado** | **3** | |

  <divider color="subtle"/>
  **Permiso minero**

  | Condición | Resultado |
  |---|---|
  | Supervisión | Cumplida |
  | Límite de tres muestras | Cumplido |
  | Extracción directa de veta | Ninguna |
  | Entrada a galería inferior | No realizada |
  | Propiedad de las muestras | Cesión autorizada |
  <divider color="subtle"/>
  <row justify="between"><text color="secondary">Minería I anterior</text>**21 %**</row>
  <row justify="between"><text color="secondary">Minería I actual</text>**29 %**</row>
  <row justify="between"><text color="secondary">EXP Take, ×3 incluido</text>**+90**</row>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡VEINTINUEVE POR CIENTO!!!

**THE GAMER:** Has completado una práctica autorizada. El estudio de estas muestras podría ayudarte a investigar materiales para futuras armas y equipo.

**Take:** ¡¡¡ESO BUSCAMOS!!! ¡¡¡QUEREMOS FABRICAR UNA LANZA MUCHO MEJOR!!!

---

# 20:00 — ¡¡¡LA PARTY TAMBIÉN DEBE EQUIPARSE MEJOR!!!

Take regresa a Cernova y activa P1.

**Take:** ¡¡¡GARETH, PAPI!!! ¡¡¡TE TENGO UNA SORPRESA!!!

**Gareth:** ¿Qué sucede, Take?

**Take:** ¡¡¡FABRIQUÉ UNOS BRAZALES NUEVOS DE CALIDAD A!!!

**Megan:** ¡¿CALIDAD A?!

**Rhys:** ¿Con los materiales del ciempiés?

**Take:** ¡¡¡EXACTAMENTE!!! ¡Y QUIERO QUE USTEDES APROVECHEN EL EQUIPO QUE YO DEJE DE UTILIZAR!

**Gareth:** ¿Qué tienes pensado?

**Take:** Mis brazales anteriores son B+. Quiero comprobar si puedes utilizarlos mejor que los que llevas.

**Gareth:** Me parece razonable. Primero tendría que probarlos con el escudo.

**Take:** ¡¡¡ESO HAREMOS!!!

---

## ¡¡¡PRUEBA DE EQUIPAMIENTO DE GARETH!!!

Gareth se coloca los brazales del Lancero Sincronizado B+.

Petru había ajustado previamente sus correas para permitir diferentes posiciones.

Gareth realiza varios movimientos defensivos.

Primero levanta el escudo.

Después ejecuta Guardia Pulsante.

Finalmente recibe un golpe moderado de entrenamiento.

*¡CLANG!*

**Gareth:** No interfieren con la correa del escudo. Además, protegen mejor la zona exterior del antebrazo.

**Take:** ¡¡¡ENTONCES SON TUYOS, PAPI!!!

**Gareth:** Gracias, Take. Los cuidaré.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="gift" color="success" size="lg"/>
    <title size="lg">Transferencia de equipamiento</title>
  </row>
  | Objeto | Antes | Ahora |
  |---|---|---|
  | Brazales del Lancero Acorazado A | Inventario Take | **Equipados por Take** |
  | Brazales del Lancero Sincronizado B+ | Take, equipados anteriormente | **Gareth, equipados** |
  | Protección anterior de Gareth | Equipamiento de Gareth | Reserva personal de Gareth |

  <divider color="subtle"/>
  **Regla permanente de herencia**

  El equipo anterior se ofrecerá a los compañeros cuando exista una mejora real y el objeto sea compatible con su estilo de combate. Se conservarán piezas útiles para otros integrantes; no se venderán automáticamente.

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTO SOLO ES EL COMIENZO!!!

---

## ¡Plan de equipamiento para todos!

<box gap={3}>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG reinforced knight shield and black leather armored bracers medieval equipment still life" aspectRatio="1:1" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Gareth — Guardián**

      Prioridad: escudo, brazales, armadura resistente y mejoras para técnicas defensivas.

      <text color="success" size="sm" weight="medium">Primera mejora recibida: brazales B+.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG elegant lightweight archer leather armor and magical bow with green wind runes boots on wooden table" aspectRatio="1:1" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Megan — Arquera del Vendaval**

      Prioridad: botas de movilidad, protección ligera, arco y accesorios compatibles con magia de viento.

      <text color="secondary" size="sm">Evaluación de equipo pendiente.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG holy light magic swordsman equipment glowing white gold sword light mage gauntlet healer accessory on dark cloth" aspectRatio="1:1" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Rhys — Espadachín y Sanador Luminoso**

      Prioridad: espada, protección flexible y accesorios que estabilicen proyectiles y sanación.

      <text color="secondary" size="sm">Evaluación de equipo pendiente.</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG water mage apprentice wooden magical staff aquamarine blue bracelet lightweight protective robe magical equipment on table" aspectRatio="1:1" maxWidth="104px"/>
    <box flex="1" gap={1}>
      **Ana — Aprendiz de la Marea**

      Prioridad: bastón, protección ligera, reserva de maná y estabilidad de canalización.

      <text color="secondary" size="sm">Preparación para examen D en curso.</text>
    </box>
  </row>
</box>

**Megan:** ¡¡¡ENTONCES QUIERO UNAS BOTAS QUE ME AYUDEN A UTILIZAR SALTO EÓLICO!!!

**Rhys:** Yo quisiera algo que estabilice mis disparos múltiples.

**Ana:** ¡Y yo quiero una protección que no me dificulte caminar sobre el agua!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡VAMOS A FABRICAR TODO ESO, MAMIS Y PAPI!!!

**THE GAMER:** Los diseños requerirán materiales, pruebas y recursos. No se concederán propiedades mágicas automáticamente.

---

# ¡¡¡BALANCE DE LA JORNADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — TAKE</text>
  <title color="#FFFFFF" size="xl" textAlign="center">NIVEL 45 · RANGO C</title>
  <divider color="#45536A"/>
  | Actividad | EXP |
  |---|---:|
  | EXP al iniciar | 4.853 |
  | Fabricación y pruebas de equipo | +270 |
  | Investigación alquímica | +120 |
  | Minería autorizada | +90 |
  | **EXP actual** | **5.333/5.900** |
  <box background="#374151" height="10px" radius="full" clip>
    <box background="#36A775" height="100%" width="90.39%"/>
  </box>
  <row justify="between">
    <text color="#CBD5E1">Faltan para Nivel 46</text>
    <text color="#6EE7B7" weight="medium">567 EXP</text>
  </row>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Alquimia</text><text color="#FFFFFF">VI · 59 %</text></row>
  <row justify="between"><text color="#CBD5E1">Paladar Alquímico</text><text color="#FFFFFF">IV · 33 %</text></row>
  <row justify="between"><text color="#CBD5E1">Minería</text><text color="#FFFFFF">I · 29 %</text></row>
  <row justify="between"><text color="#CBD5E1">Armadura nueva</text><text color="#6EE7B7">Brazales A equipados</text></row>
  <row justify="between"><text color="#CBD5E1">Botín raro reservado</text><text color="#FFFFFF">Núcleo B y Esencia C</text></row>
  <row justify="between"><text color="#CBD5E1">Dinero</text><text color="#FFFFFF">116.609 C*</text></row>
  <row justify="between"><text color="#CBD5E1">Sellos gacha</text><text color="#F1C978">13 intactos</text></row>
  <text color="#CBD5E1" size="xs">*Saldo provisional antes de conciliar posibles gastos de materiales auxiliares y uso del taller; no se han inventado cobros.</text>
</box>

---

# 20:30 — ¡¡¡NUESTRA SIGUIENTE GRAN META!!!

Take contempla su nueva protección.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡SOMOS NIVEL CUARENTA Y CINCO Y YA TENEMOS BRAZALES A!!!

**THE GAMER:** Tu arma principal sigue siendo la Lanza del Horizonte B. No conviene reemplazarla por una lanza desconocida solamente por su apariencia o rango nominal.

**Take:** ¡¡¡ENTONCES QUIERO APRENDER A FABRICAR UNA LANZA SUPERIOR!!!

**THE GAMER:** Será necesario progresar en minería, herrería, procesamiento de materiales y encantamiento. También puedes recurrir a maestros artesanos para las etapas que todavía no dominas.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y LA PARTY VA A RECIBIR TODOS LOS EQUIPOS QUE VAYAMOS SUPERANDO!!!

**THE GAMER:** Objetivo establecido: desarrollar progresivamente un conjunto de equipamiento superior para Take y mantener una línea de mejoras heredables para Gareth, Megan, Rhys y Ana.

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Diseñar una nueva Lanza del Horizonte!",d:"Investigar materiales, herrería, costes y encantamiento para superar el ataque 18 de la lanza B."},
    {n:"2",t:"¡Auditar TODO el equipo de Take!",d:"Examinar chaleco, brazales, cinturón, accesorios, anillos, botas, materiales épicos y legendarios, y preparar mejoras para toda la PARTY."},
    {n:"3",t:"¡Fabricar equipo para Megan, Rhys y Ana!",d:"Estudiar sus necesidades, comprobar materiales reales y preparar prototipos especializados."},
    {n:"4",t:"¡Seguir con misiones de Rango C!",d:"Buscar otra especie, conseguir materiales superiores y alcanzar el Nivel 46."},
    {n:"5",t:"¡Plan maestro de equipamiento y progresión!",d:"Auditoría completa, nuevas recetas, preparación para fabricar la lanza, contratos C y seguimiento autónomo de la PARTY."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, has completado tus tres objetivos en orden: fabricaste brazales A superiores, investigaste los materiales mágicos del ciempiés y recuperaste tres muestras minerales autorizadas. Gareth recibió tus antiguos brazales B+. La siguiente etapa consiste en mejorar el resto de tu equipamiento y preparar nuevas piezas para cada integrante de la PARTY».

<text color="secondary" size="xs">Partida detenida el 6 de Estival, Año 1, a las 20:30. Take Nv. 45, EXP 5.333/5.900. Brazales Acorazados A equipados. Gareth con brazales Sincronizados B+. Alquimia VI · 59 %, Minería I · 29 %, trece sellos intactos.</text>

---

**User:**

3

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXIX · «¡¡¡LA FORJA DE LOS CUATRO!!! Equipamiento para la PARTY»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>6 de Estival · Año 1</badge>
  <badge>20:30</badge>
  <badge>Cernova · La Vela de Abedul</badge>
</row>

## 20:30 — ¡¡¡MAMIS, PAPI!!! ¡ES HORA DE MEJORAR SU EQUIPO!

Take reúne a Megan, Rhys, Ana y Gareth en una mesa de la posada.

Sobre ella coloca varias muestras de cuero, materiales de monstruos y sus instrumentos de artesanía.

**Take:** ¡¡¡ATENCIÓN, EQUIPO!!!

**Megan:** ¿Qué sucede?

**Take:** ¡¡¡YA TENEMOS NUEVOS BRAZALES A Y GARETH RECIBIÓ LOS ANTERIORES!!! ¡¡¡AHORA QUIERO FABRICAR EQUIPAMIENTO PARA USTEDES TRES!!!

**Ana:** ¿¡Para nosotros!?

**Take:** ¡¡¡POR SUPUESTO, MAMI!!! ¡No quiero que nuestra PARTY dependa solamente de sus niveles!

**Rhys:** Entonces deberíamos estudiar nuestras necesidades antes de fabricar.

**Take:** ¡¡¡EXACTAMENTE, PAPI!!!

Gareth cruza los brazos.

**Gareth:** Conviene que el equipo nuevo no interfiera con nuestras habilidades.

**Take:** ¡¡¡ESA ES LA IDEA!!!

---

# ¡¡¡F1 + T1 + M1 — AUDITORÍA DE EQUIPAMIENTO!!!

*¡¡¡TIIIIIN!!!*

Take utiliza Observe VII y Tasación V para comparar el equipamiento disponible con los estilos de combate de sus compañeros.

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">PARTY — Necesidades prioritarias</title>

  | Integrante | Especialidad | Mejora prioritaria |
  |---|---|---|
  | Megan · Nv. 24 | Arquería eólica | Movilidad y estabilidad de disparo |
  | Rhys · Nv. 23 | Luz, espada y sanación | Canalización y libertad de movimientos |
  | Ana · Nv. 22 | Agua, bastón y defensa | Protección ligera y circulación de maná |
  | Gareth · Nv. 26 | Escudo y defensa | Protección y absorción de impactos |

  <divider color="subtle"/>
  **Regla de fabricación:** los objetos nuevos deberán superar alguna limitación concreta del equipo actual. No se retirarán piezas útiles solo por conseguir una calidad nominal mayor.
</box>

---

## ¡¡¡PRIMER PROYECTO: MEGAN!!!

<row align="start" gap={3}>
  <AsyncImage query="fantasy RPG enchanted lightweight dark leather archer boots with subtle green wind rune engravings blue silver trim premium footwear isolated dark background" aspectRatio="3:4" maxWidth="148px"/>
  <box flex="1" gap={1}>
    **Botas de la Arquera del Vendaval**

    **Megan:** ¡¡¡QUIERO PODER SALTAR Y DISPARAR SIN PERDER EL EQUILIBRIO!!!

    **Take:** ¡¡¡ENTONCES TRABAJAREMOS EN LA SUELA Y LOS REFUERZOS!!!

    Petru recomienda una base flexible con una zona de apoyo reforzada para los aterrizajes.
  </box>
</row>

### ¡QTE de fabricación!

Take utiliza una reserva de cuero compatible y paga los materiales auxiliares que faltan.

Megan participa en el ajuste de las botas.

**Take:** ¡¡¡O1 + O2 + PUNTADA DE ANCLAJE!!!

*¡TIN!*

| Etapa | QTE |
|---|---|
| Corte y medidas | S |
| Distribución del refuerzo | A |
| Costura | S |
| Ajuste al pie | S |
| Prueba de aterrizaje | A |

Megan se coloca las botas.

Salta sobre una plataforma.

Después ejecuta Salto Eólico I.

*¡FWOOSH!*

Aterriza sin perder su posición de disparo.

**Megan:** ¡¡¡TAKE!!! ¡¡¡SE SIENTEN MUCHO MEJOR!!!

**THE GAMER:** Mejora de estabilidad física confirmada. No se ha atribuido todavía una bonificación mágica al salto.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **Botas de la Arquera del Vendaval**
    <badge color="success">B</badge>
  </row>
  | Propiedad | Resultado |
  |---|---|
  | Durabilidad | 75/75 |
  | Estabilidad de aterrizaje | Mejorada |
  | Flexibilidad | Alta |
  | Penalización al correr | No detectada |
  | Encantamiento eólico | Pendiente |
  | Propietaria | Megan |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PRIMERA PIEZA PARA NUESTRA ARQUERA!!!

---

# 21:10 — ¡¡¡SEGUNDO PROYECTO: RHYS!!!

<row align="start" gap={3}>
  <AsyncImage query="fantasy RPG single elegant white leather and silver blue wrist bracer with delicate golden luminous magic rune light mage spellcaster equipment on dark background item art" aspectRatio="3:4" maxWidth="148px"/>
  <box flex="1" gap={1}>
    **Guardamuñeca del Canalizador Luminoso**

    **Rhys:** Cuando utilizo Doble Proyectil Luminoso, me cuesta mantener la circulación de maná mientras me desplazo.

    **Take:** ¡¡¡ENTONCES NECESITAS UN EQUIPO QUE NO TE ESTORBE AL CONCENTRARTE!!!

    **Rhys:** También debería poder empuñar mi espada sin problemas.
  </box>
</row>

Take diseña un protector flexible.

Utiliza cuero y una pequeña pieza de refuerzo, dejando libre la articulación principal de la muñeca.

Después estudia una inscripción sencilla de estabilización.

**Take:** ¡¡¡E1 — ENCANTAMIENTO IV!!!

*¡VMMMM...!*

La primera prueba produce una distribución irregular.

**THE GAMER:** La inscripción concentra demasiado maná en un extremo.

**Take:** ¡¡¡ENTONCES CORREGIMOS EL TRAZADO!!!

Vuelve a realizar el circuito.

Esta vez la energía se distribuye mejor.

*¡TIN!*

**QTE de encantamiento: A.**

Rhys prueba el protector.

Concentra una esfera luminosa.

Después una segunda.

*¡SHIIING!*

Ambas permanecen estables.

**Rhys:** La muñeca se mueve libremente. El circuito no interfiere con mi canalización.

**Take:** ¡¡¡EXCELENTE!!!

### ¡Prueba del tercer proyectil!

Rhys intenta formar una tercera esfera.

Durante unos instantes consigue mantener las tres.

Pero cuando intenta desplazarse, la tercera pierde estabilidad.

*¡PFFFT!*

**Rhys:** Todavía no puedo disparar tres simultáneamente.

**Take:** ¡¡¡NO TE PREOCUPES, PAPI!!! ¡¡¡SEGUIREMOS PRACTICANDO!!!

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **Guardamuñeca del Canalizador**
    <badge color="success">B</badge>
  </row>
  | Propiedad | Resultado |
  |---|---|
  | Durabilidad | 65/65 |
  | Protección localizada | +1 |
  | Distribución de maná | Estabilización menor |
  | Compatibilidad con espada | Confirmada |
  | Triple Proyectil | Prototipo, sin desbloqueo |
  | Propietario | Rhys |
</box>

---

# 21:45 — ¡¡¡TERCER PROYECTO: ANITA!!!

<row align="start" gap={3}>
  <AsyncImage query="fantasy RPG delicate aquamarine blue silver enchanted cloth bracelet water ripple design light armor forearm band water mage equipment glowing subtle cyan rune item" aspectRatio="3:4" maxWidth="148px"/>
  <box flex="1" gap={1}>
    **Banda de la Marea Serena**

    **Ana:** ¡¡¡TAKE!!! ¡¡¡QUIERO PODER CAMINAR SOBRE AGUA SIN QUE MI EQUIPO ME HAGA PERDER EL EQUILIBRIO!!!

    **Take:** ¡¡¡ENTONCES NECESITAMOS UNA PROTECCIÓN MUY LIGERA, MAMI!!!

    **Ana:** ¡Y que no me estorbe cuando utilice el bastón!
  </box>
</row>

Take utiliza tela flexible y cuero delgado.

No intenta convertir la pieza en una armadura pesada.

**Take:** ¡¡¡O1 + E1!!! ¡¡¡QUIERO UNA BANDA QUE LE PROTEJA SIN LIMITAR SUS MOVIMIENTOS!!!

El diseño incorpora una pequeña inscripción de circulación.

Ana observa cuidadosamente el procedimiento.

**Ana:** ¿Puedo ayudarte con la canalización?

**Take:** ¡¡¡CLARO, MAMI!!! ¡¡¡PERO CONSERVA TU MANÁ!!!

Ana realiza una canalización breve.

Take estabiliza el trazado.

*¡TIN!*

**QTE de fabricación: S.**

**QTE de encantamiento: A.**

---

## ¡Prueba de la Banda de la Marea!

Ana se coloca el equipo.

Utiliza su bastón para realizar varios movimientos defensivos.

Después prueba una circulación de agua mágica en una pequeña superficie de entrenamiento.

**Ana:** No noto ninguna interferencia.

**Take:** ¡¡¡EXCELENTE!!!

**THE GAMER:** La banda mantiene libertad de movimientos y presenta estabilidad inicial durante la canalización.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **Banda de la Marea Serena**
    <badge color="success">B</badge>
  </row>
  | Propiedad | Resultado |
  |---|---|
  | Durabilidad | 70/70 |
  | Protección | Ligera |
  | Libertad para utilizar bastón | Confirmada |
  | Estabilidad de canalización | Mejora menor |
  | Capacidad para caminar sobre agua | Sigue dependiendo de Paso de Marea II |
  | Propietaria | Ana |

</box>

**Ana:** ¡¡¡GRACIAS, TAKE!!!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA TIENES UN EQUIPO MEJOR PARA TU FUTURO EXAMEN D!!!

---

# 22:15 — ¡¡¡LA PARTY RECIBE EQUIPO!!!

<box border radius="xl" padding={3} gap={3}>
  **Inventario de equipamiento actualizado**

  | Integrante | Pieza incorporada | Calidad |
  |---|---|---|
  | Take | Brazales del Lancero Acorazado | A |
  | Gareth | Brazales del Lancero Sincronizado | B+ |
  | Megan | Botas de la Arquera del Vendaval | B |
  | Rhys | Guardamuñeca del Canalizador | B |
  | Ana | Banda de la Marea Serena | B |

  <divider color="subtle"/>
  **Transferencias y fabricación**

  | Concepto | Registro |
  |---|---|
  | Nuevas piezas fabricadas en esta sesión | 3 |
  | Equipo heredado anteriormente por Gareth | 1 |
  | Objetos épicos o legendarios consumidos | 0 |
  | Núcleo de Quitina Condensada B | Intacto |
  | Esencia Segmentaria C | Intacta |
  | Sellos gacha | 13 intactos |

  <caption>Las piezas nuevas requieren revisar su coste definitivo de materiales y trabajo. No se aplica ninguna bonificación de conjunto sin demostración.</caption>
</box>

---

## ¡¡¡PERO EL EQUIPO NO SUSTITUYE EL ENTRENAMIENTO!!!

Gareth contempla los nuevos accesorios de sus compañeros.

**Gareth:** Mañana tendremos que comprobar cómo se comportan durante ejercicios más exigentes.

**Megan:** ¡¡¡Y YO QUIERO PROBAR MIS BOTAS EN EL BOSQUE!!!

**Rhys:** Yo seguiré desarrollando mis disparos de luz.

**Ana:** ¡Y yo continuaré caminando sobre agua!

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡EL EQUIPAMIENTO DEBE CRECER JUNTO CON SUS HABILIDADES!!!

*¡TIN!*

**P1 — Plan de entrenamiento actualizado.**

| Integrante | Siguiente prueba |
|---|---|
| Gareth | Defensa con nuevos brazales |
| Megan | Salto Eólico + tiro en movimiento |
| Rhys | Doble Proyectil y prototipo triple |
| Ana | Paso de Marea II sobre corriente |

---

# ¡¡¡THE GAMER — BALANCE DE LA NOCHE!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — TAKE</text>
  <title color="#FFFFFF" size="xl" textAlign="center">NIVEL 46</title>
  <divider color="#45536A"/>
  | Concepto | EXP |
  |---|---:|
  | EXP inicial | 5.333/5.900 |
  | Fabricación de tres accesorios | +330 |
  | Encantamientos y pruebas | +270 |
  | Total acumulado | 5.933 |
  | Requisito de Nivel 46 | 5.900 |
  | **EXP transferida** | **33** |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Nuevo nivel</text><text color="#6EE7B7" weight="medium">46</text></row>
  <row justify="between"><text color="#CBD5E1">EXP actual</text><text color="#FFFFFF">33/6.050</text></row>
  <row justify="between"><text color="#CBD5E1">Puntos libres pendientes</text><text color="#FFFFFF">2</text></row>
  <row justify="between"><text color="#CBD5E1">Dinero</text><text color="#FFFFFF">Pendiente de conciliar gastos de taller</text></row>
  <row justify="between"><text color="#CBD5E1">Sellos gacha</text><text color="#F1C978">13</text></row>
</box>

*¡¡¡TIIIIIIIIIIIIIN!!!*

**THE GAMER:** Felicidades, Take. Has alcanzado el Nivel 46.

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡NIVEL CUARENTA Y SEIS!!!

**Megan:** ¡¡¡FELICIDADES!!!

**Rhys:** ¡Has subido bastante rápido!

**Ana:** ¡¡¡TAKE, FELICIDADES!!!

**Gareth:** Bien hecho.

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡Y TODAVÍA NOS FALTAN MUCHAS PIEZAS DE EQUIPO!!!

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Auditar todo el equipamiento de la PARTY!",d:"Comparar armas, armaduras, accesorios y habilidades; identificar qué piezas faltan y qué mejoras ofrecerían mayor beneficio."},
    {n:"2",t:"¡Mejorar la Lanza del Horizonte!",d:"Investigar una nueva lanza superior a B y buscar materiales mediante minería, herrería y encantamiento."},
    {n:"3",t:"¡Seguir fabricando equipo avanzado!",d:"Investigar prototipos A para Megan, Rhys y Ana, incluyendo accesorios mágicos y mejoras defensivas."},
    {n:"4",t:"¡Distribuir los puntos del Nivel 46!",d:"Revisar atributos de Take, asignar puntos y actualizar HP, MP y modificadores."},
    {n:"5",t:"¡Todo combinado y descansar!",d:"Auditoría, planificación de armamento, distribución de puntos, seguimiento de diarias y meditación nocturna."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take, has fabricado accesorios especializados para Megan, Rhys y Ana, conservado los materiales raros y alcanzado el Nivel 46. Gareth mantiene tus antiguos brazales B+. Los cuatro continúan sus propios entrenamientos y misiones para desarrollar habilidades III antes de las futuras cacerías conjuntas».

<text color="secondary" size="xs">Partida detenida el 6 de Estival, Año 1, a las 22:15. Take Nv. 46, EXP 33/6.050, dos puntos libres pendientes de asignación. PARTY equipada con nuevas piezas B y B+. Trece sellos intactos.</text>

---

**User:**

todo a fuerza y 1 a percepction, vamos a mejorar la lanza del horizonte y tambien de paso ver con las mejoras cuanto daño hacemos, y debemos de conciliar todos los gastos hechos el dia d ehoy

---

**Assistant:**

Asignaré los dos puntos libres a Fuerza y el punto rector a Percepción. Después revisaré la Lanza del Horizonte y sus técnicas para comparar el daño antes y después, y cerraré los gastos del 6 de Estival sin cobrar dos veces materiales que ya teníamos.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXX · «¡El despertar de la Lanza del Horizonte! Fuerza, precisión y cuentas claras»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>6 de Estival · Año 1</badge>
  <badge>22:15</badge>
  <badge>Cernova</badge>
  <badge>Take · Nivel 46</badge>
</row>

## 22:15 — ¡¡¡PAPIIII!!! ¡TODOS LOS PUNTOS A FUERZA Y UNO A PERCEPCIÓN!

Take observa la ventana de ascenso que permanece abierta.

**Take:** ¡¡¡SISTEMAAAA!!!

**THE GAMER:** ¿Sí, Take?

**Take:** ¡¡¡QUIERO PEGAR MUCHO MÁS FUERTE CON MI LANZA!!!

**THE GAMER:** Tienes dos puntos libres y una bonificación de especialización pendiente.

**Take:** ¡¡¡LOS DOS LIBRES A FUERZA Y EL PUNTO RECTOR A PERCEPCIÓN!!!

*¡¡¡TIIIIIIIIIN!!!*

## ¡¡¡ATRIBUTOS ACTUALIZADOS!!!

Al alcanzar el Nivel 46 se incorpora primero el crecimiento automático general. Después se asignan los puntos elegidos.

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — LEVEL UP</text>
  <title color="#FFFFFF" size="2xl" textAlign="center">TAKE · NIVEL 46</title>
  <divider color="#45536A"/>
  | Atributo | Nv. 45 | Nv. 46 final |
  |---|---:|---:|
  | Fuerza | 49 | **52** |
  | Vitalidad | 44 | 45 |
  | Agilidad | 55 | 56 |
  | Inteligencia | 60 | 61 |
  | Percepción | 58 | **60** |
  | Suerte | 56 | 57 |
  | Voluntad | 49 | 50 |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Puntos libres restantes</text><text color="#6EE7B7">0</text></row>
  <row justify="between"><text color="#CBD5E1">Punto rector restante</text><text color="#6EE7B7">0</text></row>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">33/6.050</text></row>
</box>

**Take:** ¡¡¡FUERZA CINCUENTA Y DOS!!! ¡¡¡PERCEPCIÓN SESENTA!!!

**THE GAMER:** También has aumentado Vitalidad, Agilidad, Inteligencia, Suerte y Voluntad mediante el crecimiento automático del nivel.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA QUIERO SABER CUÁNTO DAÑO HACEMOS!!!

**THE GAMER:** Tus atributos han aumentado, pero el daño efectivo también depende del arma, de la técnica, de la calidad de ejecución y de la defensa del enemigo.

**Take:** ¡¡¡ENTONCES VAMOS A MEDIRLO!!!

---

# 22:25 — ¡¡¡PRIMERO QUIERO CONCILIAR TODOS LOS GASTOS!!!

Take lleva sus anotaciones al mostrador de Ilinca.

**Take:** ¡Ilinca! Antes de seguir fabricando quiero saber exactamente cuánto dinero hemos gastado hoy.

**Ilinca:** Bien. Petru dejó el detalle de los materiales auxiliares y del uso de su taller.

Take despliega el libro de cuentas.

**THE GAMER:** Conciliando el 6 de Estival. El saldo inicial ya incluía el gasto de 310 cobres realizado el día anterior para las pociones HP. No volveremos a descontarlo.

## ¡Libro mayor — 6 de Estival!

<box border radius="xl" padding={3} gap={3}>
  **Ingresos**

  | Concepto | Cobrado |
  |---|---:|
  | Saldo al comenzar el día | 113.809 C |
  | Contrato C-014 | +2.800 C |
  | Venta de materiales | 0 C |
  | **Disponible antes de gastos** | **116.609 C** |

  <divider color="subtle"/>
  **Gastos de fabricación conciliados**

  | Concepto | Gasto |
  |---|---:|
  | Brazales Acorazados A: remaches, sujeciones y taller | 400 C |
  | Botas de Megan: materiales auxiliares y confección | 240 C |
  | Guardamuñeca de Rhys: piezas de inscripción y taller | 220 C |
  | Banda de Ana: tejidos auxiliares y trabajo | 180 C |
  | **Total** | **1.040 C** |

  <divider color="subtle"/>
  <row justify="between">
    **SALDO FINAL DEL 6 DE ESTIVAL**
    <title color="success" size="xl" tabularNums>115.569 C</title>
  </row>
  <caption>Se registran los cargos de taller y suministros auxiliares pendientes de la jornada. Los materiales del inventario propio no se vuelven a contabilizar como compras.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡GASTAMOS MIL CUARENTA COBRES, PERO EQUIPAMOS A CUATRO PERSONAS!!!

**Ilinca:** Y todavía conservas una parte importante del botín del ciempiés.

**Take:** ¡¡¡EXACTO!!! ¡¡¡ESO ES INVERTIR EN NUESTRA PARTY!!!

### ¡Auditoría de existencias!

| Material | Situación |
|---|---|
| Placas de quitina B | 4 restantes |
| Placas dañadas C | 4 restantes, salvo material de pruebas no destruido |
| Tendones segmentarios C | 4 restantes |
| Núcleo de Quitina Condensada B | 1 intacto |
| Esencia Segmentaria C | 1 intacta |
| Glándula mandibular B | 1 |
| Fluido glandular B | 2 viales |
| Minerales azulados | 3 muestras de estudio |
| Brazales B+ anteriores | Transferidos a Gareth |

**THE GAMER:** Los saldos exactos de cuero, hilos y remaches antiguos requieren inventario físico. Los materiales utilizados en las tres piezas de la PARTY se registran como consumidos, no como nuevas existencias.

---

# 22:45 — ¡¡¡LA LANZA DEL HORIZONTE MERECE EVOLUCIONAR!!!

<AsyncImage query="fantasy RPG elegant powerful long spear with polished dark steel spearhead blue magical runes and reinforced silver socket long dark wooden shaft weapon displayed in medieval blacksmith workshop cinematic item illustration" aspectRatio="16:9"/>

Take retira su arma del inventario.

La coloca sobre una mesa.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTA LANZA ME HA ACOMPAÑADO DURANTE MUCHAS MISIONES!!!

**THE GAMER:** La Lanza del Horizonte B continúa siendo tu arma principal. Su valor de ataque verificado es 18.

**Take:** ¡¡¡PERO YA SOY NIVEL CUARENTA Y SEIS!!!

**THE GAMER:** Y te enfrentas a monstruos con defensas superiores. Mejorar el arma es una prioridad razonable.

**Take:** ¡¡¡QUIERO QUE SEA MÁS FUERTE SIN PERDER SU EQUILIBRIO!!!

Take estudia la punta, el encastre metálico y el asta.

*¡TIN!*

**T1 — Tasación V.**

<box border radius="lg" padding={3} gap={2}>
  **Lanza del Horizonte B — Inspección previa**

  | Parámetro | Estado |
  |---|---|
  | Calidad | B |
  | ATQ | 18 |
  | Estado del asta | Funcional |
  | Punta metálica | Desgaste moderado |
  | Encastre | Admite refuerzo |
  | Canalización mágica | Compatible |
  | Encantamiento nuevo | No instalado |
  | Posible mejora | Punta, encastre y estabilización |

</box>

**Take:** ¡¡¡QUIERO MANTENER SU IDENTIDAD!!! ¡No vamos a tirar nuestra lanza para comprar otra cualquiera!

**THE GAMER:** Entonces podrías realizar una mejora estructural y conservar el núcleo del arma.

Take consulta sus apuntes de herrería.

La idea es aprovechar el mineral ferruginoso recuperado y comprar una pequeña cantidad de metal de mejor calidad, sin gastar todavía el Núcleo de Quitina B.

**Take:** ¡¡¡PERFECTO!!! ¡PERO NO VAMOS A GOLPEAR METAL A LAS ONCE DE LA NOCHE!!!

**THE GAMER:** El trabajo de forja comenzará mañana.

---

# 23:00 — ¡Preparación del ensayo de daño!

Antes de dormir, Take deja organizado un protocolo para comparar su arma con el resultado anterior.

**THE GAMER:** He recuperado una calibración histórica realizada con la Lanza del Horizonte B, cuando tenías Fuerza 39.

| Prueba histórica | Resultado |
|---|---:|
| Arma | Lanza del Horizonte B |
| ATQ | 18 |
| Fuerza de Take | 39 |
| Estocada normal, QTE A | **35 HP brutos** |
| Defensa del blanco | 0 |
| MP | 0 |

**Take:** ¡¡¡ENTONCES MAÑANA HAREMOS EXACTAMENTE ESA PRUEBA ANTES Y DESPUÉS DE MEJORAR LA LANZA!!!

**THE GAMER:** Así distinguiremos el incremento causado por tus atributos del que produzca el arma mejorada.

**Take:** ¡¡¡ESO!!! ¡¡¡QUIERO CIFRAS REALES, NO NÚMEROS INVENTADOS!!!

---

# 23:15 — ¡Meditación y descanso!

Take realiza su rutina nocturna, procurando recuperar el maná gastado en las prácticas de encantamiento.

*¡VMMMM...!*

La circulación permanece estable.

**Meditación IV: 75 % → 78 %.**

Después descansa.

La PARTY también termina sus actividades del día. Gareth, Megan, Rhys y Ana conservan sus recompensas personales ya cobradas; no se conceden nuevas diarias por segunda vez.

---

# 7 de Estival, Año 1

<row align="center" gap={2} wrap="wrap">
  <badge>07:00</badge>
  <badge>Forja de Cernova</badge>
</row>

## ¡¡¡PAPIIII!!! ¡HOY VAMOS A REFORZAR NUESTRA LANZA!!!

<AsyncImage query="fantasy anime medieval blacksmith workshop glowing forge sparks long ornate spear on anvil blacksmith refining spearhead fantasy crafting detailed cinematic illustration" aspectRatio="16:9"/>

Take llega a un taller especializado en armas de asta.

Un maestro herrero examina la Lanza del Horizonte.

**Maestro herrero:** Es una buena arma. ¿Qué quieres mejorar?

**Take:** Buenos días, maestro. Me gustaría reforzar la punta y el encastre, conservando el peso y el equilibrio.

**Maestro herrero:** Eso es más sensato que intentar colocarle una cabeza enorme. ¿Sabes trabajar metal?

**Take:** Estoy aprendiendo minería y otros oficios. Quisiera participar bajo su supervisión.

**Maestro herrero:** Podrás preparar las piezas y ayudar con el ajuste. La forja principal la haré yo.

**Take:** Muchas gracias, maestro.

---

## ¡Diseño de mejora!

<box border radius="lg" padding={3} gap={2}>
  **Proyecto: Lanza del Horizonte Reforzada**

  | Componente | Intervención |
  |---|---|
  | Punta | Rectificado y refuerzo |
  | Encastre | Pieza de acero nueva |
  | Asta | Conservada |
  | Equilibrio | Recalibrado |
  | Circuito mágico | Conservado |
  | Núcleo de Quitina B | No utilizado |
  | Coste de herrería | 360 C |

  <caption>El pago de 360 C corresponde al 7 de Estival y no forma parte del cierre económico del día anterior.</caption>
</box>

---

# 07:30 — ¡Primera medición, antes de la mejora!

Take utiliza un blanco reforzado del taller, provisto de un cristal de medición.

**Take:** ¡¡¡F2-A!!! ¡¡¡ESTOCADA NORMAL!!!

Adopta una postura idéntica a la utilizada en la antigua calibración.

*¡FSSSH!*

**QTE — A.**

*¡¡¡THUMP!!!*

El cristal registra el impacto.

<box border radius="lg" padding={3} gap={2}>
  **Control previo — Nv. 46, Fuerza 52**

  | Parámetro | Resultado |
  |---|---:|
  | Lanza | Horizonte B |
  | ATQ | 18 |
  | Fuerza | 52 |
  | QTE | A |
  | Defensa del blanco | 0 |
  | **Daño bruto medido** | **40 HP** |

</box>

**Take:** ¡¡¡CUARENTA!!! ¡¡¡ANTES ERAN TREINTA Y CINCO!!!

**THE GAMER:** La diferencia observada es de cinco puntos de daño bruto. Incluye tu crecimiento acumulado desde la calibración histórica, no únicamente los puntos asignados esta noche.

**Take:** ¡¡¡AHORA QUIERO VER CUÁNTO SUBE CON LA FORJA!!!

---

# 08:00 — ¡¡¡FORJA DE LA LANZA!!!

El herrero calienta una pieza de acero.

Take ayuda a preparar el encastre y vigila las medidas.

*¡CLANG! ¡CLANG! ¡CLANG!*

La nueva pieza se adapta a la punta original.

Después el maestro comprueba su alineación.

**Maestro herrero:** Sujeta el asta. Voy a revisar la distribución del peso.

Take la mantiene estable.

**QTE — Asistencia de forja: A.**

**QTE — Ajuste del encastre: S.**

**QTE — Equilibrado: A.**

La punta queda más firme, sin alterar de manera apreciable la longitud de la lanza.

*¡TIN!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">MEJORA DE EQUIPAMIENTO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">Lanza del Horizonte Reforzada</title>
  <AsyncImage query="fantasy RPG exquisite reinforced long spear with gleaming broad steel point blue rune accents precisely fitted silver collar dark wooden shaft weapon on dark neutral background premium fantasy equipment illustration" aspectRatio="16:9"/>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Calidad</text><text color="#6EE7B7">B+</text></row>
  <row justify="between"><text color="#CBD5E1">ATQ anterior</text><text color="#FFFFFF">18</text></row>
  <row justify="between"><text color="#CBD5E1">ATQ nuevo</text><text color="#6EE7B7">22</text></row>
  <row justify="between"><text color="#CBD5E1">Equilibrio</text><text color="#FFFFFF">Conservado</text></row>
  <row justify="between"><text color="#CBD5E1">Canalización</text><text color="#FFFFFF">Compatible</text></row>
  <row justify="between"><text color="#CBD5E1">Nueva habilidad mágica</text><text color="#FFFFFF">Ninguna</text></row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡DE DIECIOCHO A VEINTIDÓS!!!

**Maestro herrero:** Es una mejora sólida. Pero no confundas una buena punta con un arma indestructible.

**Take:** ¡Por supuesto, maestro!

---

# 09:00 — ¡¡¡PRUEBA DEFINITIVA DE DAÑO!!!

Take vuelve al campo de calibración.

El maestro herrero coloca blancos de resistencia controlada y activa el cristal medidor.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡QUIERO PROBAR NUESTRAS TÉCNICAS DE LANZA!!!

**THE GAMER:** Registraremos daño bruto, QTE y gasto de maná. Los enemigos reales podrán resistir o reducir esos impactos.

**Take:** ¡¡¡PERFECTO!!!

## ¡Estocada normal!

*¡SWISH!*

**QTE A — Daño: 45 HP.**

Take repite la técnica con ejecución perfecta.

*¡¡¡THUMP!!!*

**QTE S — Daño: 54 HP.**

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA PEGAMOS BASTANTE MÁS FUERTE!!!

---

## ¡¡¡ESTOCADA DEL COMETA!!!

Take concentra maná en la punta de su lanza.

**Take:** ¡¡¡F2-C!!! ¡¡¡COMETA!!!

*¡¡¡FWHOOOOOM!!!*

El blanco absorbe la mayor parte del impacto. El cristal mide la energía transmitida.

**QTE S — Daño bruto: 116 HP.**

**Take:** ¡¡¡CIENTO DIECISÉIS!!!

---

## ¡¡¡COMETA RESONANTE!!!

El herrero ordena utilizar el blanco reforzado más resistente y se aparta del campo.

Take concentra la energía, distribuyéndola a lo largo del asta.

**Take:** ¡¡¡COMETA RESONANTE!!!

*¡¡¡DOOOOOOM!!!*

La punta penetra en el blanco.

Una vibración concentrada recorre su estructura.

*¡TIN!*

**QTE S — Daño bruto equivalente: 147 HP.**

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡CIENTO CUARENTA Y SIETE!!!

**THE GAMER:** Es la mayor medición física de lanza obtenida hoy. No significa que puedas infligir esa cantidad a cualquier monstruo: las defensas, resistencias, zonas de impacto y ejecución modificarán el resultado.

---

## ¡Tabla de daño del Lancero Arcano!

<box border radius="xl" padding={3} gap={3}>
  **Calibración — Nivel 46 · Fuerza 52 · Percepción 60**

  | Técnica | QTE A | QTE S |
  |---|---:|---:|
  | Estocada normal | 45 | 54 |
  | Barrido de Retorno | 42 | 52 |
  | Guardia y contraestocada | 48 | 59 |
  | Danza de Tres Distancias | 44 | 54 por impacto |
  | Estocada del Cometa | 93 | **116** |
  | Cometa Resonante | 119 | **147** |

  <caption>Los valores de Barrido, Guardia y Danza son estimaciones de calibración con la nueva arma, pendientes de ensayos individuales. Estocada normal, Cometa y Cometa Resonante se han medido en esta sesión. Todos representan daño bruto antes de defensa.</caption>
</box>

<box gap={2}>
  **Comparación de la estocada normal — QTE A**

  <Chart content={{"chartType":"bar","meta":{"footer":"Daño bruto en blancos de defensa cero. Las condiciones históricas no son idénticas a las actuales."},"xKey":"estado","series":[{"dataKey":"dano","label":"Daño bruto","valueSuffix":" HP"}],"yAxisMin":0,"data":[{"estado":"Histórico · FUE 39","dano":35},{"estado":"Nv. 46 · Lanza B","dano":40},{"estado":"Nv. 46 · Lanza B+","dano":45}]}}/>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTAMOS MEJORANDO DE VERDAD!!!

**THE GAMER:** La mejora del arma y el aumento de Fuerza se han traducido en mayor daño físico. La Percepción también favorece la identificación de oportunidades de ataque y la precisión, pero no equivale a daño adicional automático.

---

# ¡¡¡CIERRE ECONÓMICO DEFINITIVO!!!

<box border radius="xl" padding={3} gap={3}>
  **Libro mayor consolidado**

  | Movimiento | Importe |
  |---|---:|
  | Saldo antes del contrato C-014 | 113.809 C |
  | Recompensa del contrato | +2.800 C |
  | Gastos de fabricación del 6 de Estival | −1.040 C |
  | **Cierre del 6 de Estival** | **115.569 C** |
  | Mejora de la lanza, 7 de Estival | −360 C |
  | **Saldo actual** | **115.209 C** |

  <divider color="subtle"/>
  <row justify="between">
    **DINERO DISPONIBLE**
    <title color="success" size="xl" tabularNums>115.209 C</title>
  </row>
  <caption>El gasto de 310 C de las pociones del 5 de Estival estaba incluido en el saldo inicial y no se vuelve a cobrar. Los 360 C de herrería corresponden al 7 de Estival. No quedan cargos conocidos sin conciliar en estas operaciones.</caption>
</box>

---

# 10:00 — ¡¡¡NUEVO HUD DE TAKE!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — LANZERO ARCANO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">TAKE · NIVEL 46</title>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Fuerza</text><text color="#6EE7B7">52</text></row>
  <row justify="between"><text color="#CBD5E1">Percepción</text><text color="#6EE7B7">60</text></row>
  <row justify="between"><text color="#CBD5E1">Arma</text><text color="#FFFFFF">Lanza del Horizonte B+</text></row>
  <row justify="between"><text color="#CBD5E1">ATQ</text><text color="#FFFFFF">22</text></row>
  <row justify="between"><text color="#CBD5E1">Mayor daño calibrado</text><text color="#6EE7B7">147 HP</text></row>
  <row justify="between"><text color="#CBD5E1">EXP</text><text color="#FFFFFF">273/6.050</text></row>
  <row justify="between"><text color="#CBD5E1">Dinero</text><text color="#FFFFFF">115.209 C</text></row>
  <row justify="between"><text color="#CBD5E1">Sellos gacha</text><text color="#F1C978">13</text></row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA TENEMOS UNA LANZA B+ Y BRAZALES A!!!

**THE GAMER:** También hemos conservado el Núcleo de Quitina B, la Esencia Segmentaria C y tus objetos mágicos superiores. Más adelante podrás investigar una evolución de la lanza a calidad A sin desperdiciar los materiales raros.

**Take:** ¡¡¡ESO QUIERO!!! ¡¡¡Y CUANDO LA REEMPLACEMOS, ESTA LANZA SE LA DAREMOS A QUIEN PUEDA UTILIZARLA EN LA PARTY!!!

---

## ¿Cuál será nuestra siguiente mejora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Buscar una evolución de la lanza a calidad A!",d:"Investigar forja avanzada y encantamiento; conservar la Lanza del Horizonte hasta disponer de una mejora realmente superior."},
    {n:"2",t:"¡Auditar absolutamente todo el equipo!",d:"Revisar chaleco, cinturón, anillo, pulsera, armas, botas, reservas épicas y legendarias, y preparar herencias para la PARTY."},
    {n:"3",t:"¡Probar todo nuestro arsenal mágico!",d:"Calibrar Shuriken Arcano, Shuriken Eólico, Misiles ×4, Espiral de Maná, Anillo Impulsor y Patada Dragón Celestial."},
    {n:"4",t:"¡Nueva misión C!",d:"Poner a prueba la lanza reforzada contra otro monstruo desconocido, ganar EXP y conseguir materiales para equipo A."},
    {n:"5",t:"¡Todo combinado!",d:"Auditoría de equipo, pruebas mágicas, investigación de lanza A, misión C y seguimiento autónomo de los compañeros."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha asignado los puntos del Nivel 46, reforzado su Lanza del Horizonte de B a B+ y medido el incremento de daño físico. El cierre del 6 de Estival queda conciliado y la nueva inversión de herrería del 7 de Estival se registra por separado. La PARTY conserva sus progresos y equipamiento».

<text color="secondary" size="xs">Partida detenida: 7 de Estival, Año 1, 10:00. Take Nv. 46, EXP 273/6.050, FUE 52, PER 60, Lanza del Horizonte B+ ATQ 22, brazales A, dinero 115.209 C, trece sellos intactos.</text>

---

**User:**

5

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXI · «¡¡¡EL ARSENAL DEL LANCERO ARCANO!!! ¡Hacia el equipamiento A y una nueva cacería C!»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>7 de Estival · Año 1</badge>
  <badge>10:00</badge>
  <badge>Cernova</badge>
  <badge>Take · Nv. 46 · Rango C</badge>
</row>

## 10:00 — ¡¡¡PAPIIII!!! ¡HOY VAMOS A SACARLE EL MÁXIMO PROVECHO A TODO!!!

Take contempla su Lanza del Horizonte recién reforzada.

La nueva punta B+ brilla bajo la luz de la mañana.

**Take:** ¡¡¡SISTEMAAAA!!!

*¡TIN!*

**THE GAMER:** ¿Sí, Take?

**Take:** ¡¡¡OPCIÓN CINCO!!! ¡Quiero revisar todo el equipo, medir nuestras magias, investigar una lanza A y después salir a una nueva misión C!

**THE GAMER:** ¿Y tus compañeros?

**Take:** ¡¡¡QUE SIGAN CON SUS MISIONES DIARIAS, SEMANALES Y MENSUALES!!! ¡Quiero recibir informes cuando suban de nivel, mejoren sus habilidades o consigan materiales interesantes!

**THE GAMER:** Entendido. La PARTY seguirá progresando independientemente.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA SÍ!!!

---

# 10:10 — ¡¡¡F1 + T1 + INVENTORY IV: AUDITORÍA TOTAL!!!

Take vuelve a abrir su inventario.

**THE GAMER:** Separaré el equipo en tres grupos: equipado, disponible para mejoras y reservado para proyectos especiales.

## Equipamiento actualmente utilizado

<box border radius="xl" padding={3} gap={3}>
  | Ranura | Objeto | Evaluación |
  |---|---|---|
  | Arma principal | Lanza del Horizonte B+ · ATQ 22 | Mejorada hoy |
  | Torso | Chaleco del Lancero Resonante B+ | Requiere mantenimiento |
  | Antebrazos | Brazales del Lancero Acorazado A | Mejor protección actual |
  | Anillo | Anillo de Flujo de Maná épico | Conservar |
  | Muñeca | Pulsera de Circulación Arcana B | +5 pp en estabilidad de canalización fina |
  | Cinturón | Cuero de jabalí B+ | Conservar |
  | Herramientas | Guantes de Desuello B | Conservar |
  | Navegación | Brújula de Bruma B | Conservar |

  <divider color="subtle"/>
  **Prioridad de renovación**

  | Prioridad | Mejora |
  |---|---|
  | Alta | Chaleco Resonante B+ |
  | Alta | Nueva evolución de la lanza |
  | Media | Protección de piernas y calzado |
  | Media | Accesorio mágico compatible con el anillo épico |
  | Baja | Cinturón B+, mientras conserve su funcionalidad |

</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TENEMOS UNA BUENA LANZA Y BRAZALES A, PERO EL RESTO DEL EQUIPO TODAVÍA PUEDE MEJORAR!!!

**THE GAMER:** Correcto. Sin embargo, los objetos épicos no deben reemplazarse por piezas A que proporcionen beneficios inferiores.

**Take:** ¡¡¡ENTONCES EL ANILLO ÉPICO SE QUEDA!!!

---

## ¡El inventario mágico que no debemos olvidar!

Take despliega los objetos de mayor valor.

<box border radius="lg" padding={3} gap={2}>
  **Objetos especiales registrados**

  | Objeto | Calidad | Estado |
  |---|---|---|
  | Anillo de Flujo de Maná | Épico | Equipado |
  | Núcleo de Evolución Dorado | Legendario | Reservado |
  | Sello de Afinidad Elemental | Legendario | Reservado |
  | Condensador de Maná | B | Disponible |
  | Cristal de Afinación de Maná | B | Disponible |
  | Placa de Trazado Arcano | B | Herramienta |
  | Tela Refinada | B | Reserva |
  | Núcleo de Quitina Condensada | B | Intacto |
  | Esencia Segmentaria | C | Intacta |
  | Fragmentos de Núcleo Eólico | Calidad y saldo por conciliar | Reserva |
  | Corazón Rúnico del Viajero A | — | Destruido anteriormente |

  <caption>Los objetos legendarios no se consumirán ni se venderán durante esta jornada. El inventario conserva otros equipos históricos cuyo saldo o compatibilidad deben verificarse antes de asignarlos.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡TENEMOS RECURSOS PARA UN MONTÓN DE PROYECTOS!!!

**THE GAMER:** Sí, pero tendremos que decidir cuáles conviene desarrollar primero.

**Take:** ¡¡¡LA LANZA A ES NUESTRA PRIORIDAD!!!

---

# 10:45 — ¡¡¡CALIBRACIÓN DE TODO EL ARSENAL MÁGICO!!!

<AsyncImage query="epic anime fantasy magic combat training courtyard young adult male spear warrior without glasses surrounded by floating azure mana shurikens swirling wind spheres magic target dummies fantasy RPG illustration" aspectRatio="16:9"/>

Take solicita utilizar el campo de entrenamiento mágico del gremio.

Colocan blancos reforzados y cristales de medición.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡QUIERO SABER CUÁNTO DAÑO HACEN TODAS NUESTRAS TÉCNICAS!!!

**THE GAMER:** Realizaremos ensayos controlados y registraremos daños brutos. Separaré las mediciones nuevas de los valores históricos.

### ¡Primer ensayo: Shuriken Arcano II!

Take extiende su mano.

*¡SHIIIING!*

Un proyectil azul se forma entre sus dedos.

**Take:** ¡¡¡SHURIKEN ARCANO!!!

*¡FSSSH!*

El proyectil atraviesa el blanco.

**QTE: S.**

**Daño medido: 68 HP.**

### ¡Segundo ensayo: Shuriken Eólico!

*¡FWOOOOOSH!*

Una cuchilla de viento comprimido golpea un segundo blanco.

**QTE: S.**

**Daño medido: 72 HP.**

### ¡Tercer ensayo: Misiles Arcanos ×4!

Cuatro proyectiles luminosos aparecen alrededor de Take.

**Take:** ¡¡¡OBJETIVO ÚNICO!!! ¡¡¡LOS CUATRO!!!

*¡¡¡SHING! SHING! SHING! SHING!!!*

Los cristales registran cada impacto.

**QTE: A.**

<box border radius="lg" padding={3} gap={2}>
  **Misiles Arcanos ×4**

  | Impacto | Daño |
  |---|---:|
  | Misil 1 | 40 HP |
  | Misil 2 | 42 HP |
  | Misil 3 | 38 HP |
  | Misil 4 | 41 HP |
  | **Total del combo** | **161 HP** |

  <caption>Los cuatro impactos alcanzaron el mismo blanco de entrenamiento. Contra un enemigo móvil puede fallar alguno, y las defensas pueden reducir cada impacto.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡CIENTO SESENTA Y UNO DE DAÑO!!!

**THE GAMER:** Es el daño bruto acumulado de cuatro impactos, no el de un solo proyectil.

---

## ¡¡¡ESPIRAL DE MANÁ III!!!

Take concentra energía en su brazo.

La circulación comienza a girar.

*¡¡¡VMMMMMM!!!*

**Take:** ¡¡¡ESPIRAL DE MANÁ!!!

*¡¡¡BOOOOOM!!!*

El blanco reforzado absorbe el impacto.

**QTE: S.**

**Daño bruto medido: 108 HP.**

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTA TÉCNICA TODAVÍA TIENE MUCHO POTENCIAL!!!

---

## ¡¡¡PATADA DRAGÓN CELESTIAL!!!

Take activa Refuerzo Corporal y Salto Impulsado.

Se impulsa hacia el objetivo.

*¡FWOOSH!*

Gira en el aire y descarga una patada descendente.

**Take:** ¡¡¡DRAGÓN CELESTIAL!!!

*¡¡¡CRAAAAACK!!!*

**QTE: S.**

**Daño medido: 132 HP.**

**THE GAMER:** Es un ataque físico reforzado que depende especialmente de la ejecución, Fuerza y movilidad. También expone a Take durante la aproximación.

---

## ¡Tabla general del arsenal!

<box border radius="xl" padding={3} gap={3}>
  **TAKE · Nv. 46 · FUE 52 · INT 61**

  | Técnica | Daño bruto QTE S | Estado |
  |---|---:|---|
  | Estocada normal | 54 HP | Medido |
  | Estocada del Cometa | 116 HP | Medido |
  | Cometa Resonante | 147 HP | Medido |
  | Shuriken Arcano II | 68 HP | Medido |
  | Shuriken Eólico | 72 HP | Medido |
  | Misiles Arcanos ×4 | **161 HP total** | Medido |
  | Espiral de Maná III | 108 HP | Medido |
  | Patada Dragón Celestial | 132 HP | Medido |
  | Anillo Impulsor II | No aplica | Movilidad y potenciación |
  | Salto Impulsado I | No aplica | Movimiento |
  | Refuerzo Corporal II | No aplica | Potenciación |

  <caption>Mediciones sobre blancos sin defensa. El daño de ataques combinados no se suma sin comprobar costes, compatibilidad y ventanas de ejecución. Anillo Impulsor II es una habilidad mágica, no un objeto equipable.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡NUESTRO ARSENAL YA ES MUY RESPETABLE!!!

**THE GAMER:** Su mayor ventaja no es una única técnica, sino la posibilidad de combinar ataques físicos, magia, movilidad y reconocimiento.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡ESO ES SER UN LANCERO ARCANO!!!

---

# 12:00 — ¡¡¡PROYECTO: LANZA DEL HORIZONTE A!!!

Take regresa al taller de herrería.

El maestro examina los resultados de la calibración.

**Maestro herrero:** Veo que tu lanza ha respondido bien al refuerzo.

**Take:** Así es, maestro. Pero ahora quiero saber qué necesitaríamos para llevarla a calidad A.

**Maestro herrero:** Una punta mejor es solamente una parte. También importan el acero, el tratamiento térmico, el encastre y el equilibrio.

**Take:** ¡Y quiero integrar encantamiento!

**Maestro herrero:** Entonces necesitaremos trabajar con un especialista en circuitos mágicos. Puedes participar, pero no intentes introducir maná en el metal mientras está al rojo vivo.

**Take:** Entendido, maestro.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <title size="lg">Proyecto de evolución — Lanza del Horizonte A</title>
  <AsyncImage query="fantasy RPG advanced magical long spear blue glowing runic steel lance head high grade silver metal layered socket dark graphite shaft elegant weapon blueprint blacksmith workbench concept art" aspectRatio="16:9"/>
  | Componente | Necesidad | Estado |
  |---|---|---|
  | Acero para arma A | Aleación de mejor calidad | Pendiente |
  | Encastre reforzado | Compatible con punta superior | B+ actual |
  | Asta | Conservar si supera pruebas | Disponible |
  | Material conductor mágico | Estable y compatible | Por seleccionar |
  | Diseño de encantamiento | Refuerzo de penetración o control | Por desarrollar |
  | Artesano | Herrero especializado | Disponible |
  | Ensayo final | Daño, resistencia, equilibrio y MP | Pendiente |

  <divider color="subtle"/>
  **Objetivos de calidad**

  <row justify="between"><text color="secondary">Calidad actual</text>**B+**</row>
  <row justify="between"><text color="secondary">ATQ actual</text>**22**</row>
  <row justify="between"><text color="secondary">Calidad objetivo</text>**A**</row>
  <row justify="between"><text color="secondary">ATQ objetivo</text>**Superior a 22**</row>
  <text color="secondary" size="xs">El valor final de ataque no se determina hasta fabricar y calibrar el arma.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUIERO QUE SEA UNA LANZA QUE PUEDA SEGUIR UTILIZANDO CUANDO SEA NIVEL CINCUENTA!!!

**THE GAMER:** Entonces es preferible una mejora duradera y compatible con varias técnicas, no una que dependa de un único encantamiento.

**Take:** ¡¡¡ESTOY DE ACUERDO!!!

### ¡Una decisión sobre nuestros materiales raros!

Take compara el Núcleo de Quitina Condensada B y la Esencia Segmentaria C.

**THE GAMER:** Ambos podrían participar en investigaciones de armaduras o canalización segmentada, pero todavía no hay una receta validada para utilizarlos en la punta de una lanza.

**Take:** ¡¡¡ENTONCES LOS GUARDAMOS!!! ¡NO VAMOS A ARRUINAR UN MATERIAL RARO POR IMPACIENCIA!

El maestro asiente.

**Maestro herrero:** Buena decisión. Cuando tengas una muestra del acero que buscamos, podremos hacer un prototipo.

---

# 13:00 — ¡¡¡INFORME AUTÓNOMO DE LA PARTY!!!

*¡TIN!*

**P1 — Comunicación de Gareth**

**Gareth:** Take, hemos comenzado nuestras misiones diarias del 7 de Estival.

**Take:** ¡¡¡EXCELENTE, PAPI!!! ¡¡¡CUÉNTAME!!!

**Megan:** ¡Hoy estoy entrenando con las botas nuevas!

**Rhys:** Yo voy a practicar sanación y los tres puntos de luz.

**Ana:** ¡Y yo quiero aumentar la distancia que puedo caminar sobre agua en movimiento!

**Take:** ¡¡¡MUY BIEN, MAMIS Y PAPIS!!! ¡¡¡RECUERDEN RECOLECTAR MATERIALES Y PRACTICAR ALQUIMIA!!!

**Gareth:** Ya organizamos una salida breve para la tarde. No abandonaremos nuestras misiones personales.

## ¡Quest Log de la PARTY — Nuevo día!

<box border radius="lg" padding={3} gap={2}>
  | Integrante | Nivel | Diarias de hoy | Progreso |
  |---|---:|---:|---|
  | Gareth | 26 | 3 | 1/3 |
  | Megan | 24 | 3 | 1/3 |
  | Rhys | 23 | 3 | 1/3 |
  | Ana | 22 | 3 | 1/3 |

  **EXP personal cobrada durante la mañana**

  | Integrante | Antes | Premio diaria + práctica | Ahora |
  |---|---:|---:|---:|
  | Gareth | 194 | +170 | 364/1.400 |
  | Megan | 902 | +165 | 1.067/1.300 |
  | Rhys | 907 | +160 | 1.067/1.250 |
  | Ana | 89 | +150 | 239/1.200 |

  <caption>Recompensas personales y práctica efectiva, sin premios de combate. Las otras diarias permanecen abiertas. Los objetivos semanales y mensuales continúan en sus registros individuales.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡MEGAN Y RHYS ESTÁN CERCA DE SUBIR!!!

**THE GAMER:** Sí. Ambos podrían alcanzar un nuevo nivel mediante sus próximas actividades, incluso sin derrotar monstruos.

**Take:** ¡¡¡ESO QUIERO VER!!!

---

# 13:45 — ¡¡¡GWEN!!! ¡VAMOS POR UNA SEGUNDA MISIÓN C!

Take entra al gremio.

**Gwen:** Buenas tardes, Take. ¿Has venido por otra misión?

**Take:** ¡¡¡JAJAJA!!! ¡¡¡SÍ!!! ¡Y ESTA VEZ QUIERO ENFRENTAR A UNA ESPECIE NUEVA!

**Gwen:** Todavía están disponibles dos de los encargos que consultaste anteriormente.

Take vuelve a mirar el tablón.

<box border radius="xl" padding={3} gap={3}>
  **Contratos C actualmente ofrecidos**

  | Código | Encargo | Pago | Situación |
  |---|---|---:|---|
  | C-017 | El guardián del bosque viejo | 3.200 C | Disponible |
  | C-021 | Las luces de la torre abandonada | 3.600 C | Disponible |
  | C-014 | Mina de las mandíbulas | 2.800 C | Completado y cobrado |

  **Objetivo de Take:** descubrir y estudiar especies no dominadas en el bestiario, además de obtener recursos para equipamiento superior.
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡VAMOS POR EL GUARDIÁN DEL BOSQUE!!!

**THE GAMER:** El contrato C-017 ofrece una amenaza física adecuada para probar tu lanza reforzada y estudiar materiales orgánicos diferentes de los obtenidos en la mina.

**Take:** ¡¡¡EXACTAMENTE!!!

**Gwen:** Antes de aceptarlo, debes conocer las condiciones. El contratante quiere restablecer el paso de los recolectores. No exige matar a la criatura si puede resolverse de otra manera.

**Take:** ¡¡¡ENTONCES PRIMERO LA OBSERVAREMOS!!!

Gwen estampa el contrato.

*¡CLACK!*

<box border radius="lg" padding={3} gap={2}>
  **C-017 — El guardián del bosque viejo**

  <row justify="between" align="center">
    **Contrato**
    <badge color="success">Aceptado</badge>
  </row>
  | Campo | Registro |
  |---|---|
  | Aventurero | Take |
  | Rango | C |
  | Criatura denunciada | Colmillo de Corteza |
  | Número confirmado | 1 observado |
  | Objetivo | Restablecer el paso y resolver la amenaza |
  | Pago | 3.200 C |
  | Botín | Según resolución y condiciones del gremio |
  | Zona | Bosque Viejo, sendero de recolectores |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡NUEVA MISIÓN C ACEPTADA!!!

---

# 15:00 — ¡¡¡RUMBO AL BOSQUE VIEJO!!!

<AsyncImage query="beautiful ominous ancient fantasy forest tall mossy trees giant roots winding woodland trail golden afternoon light twisted branches fantasy RPG anime landscape" aspectRatio="16:9"/>

Take avanza por el camino de los recolectores.

Su nueva lanza B+ descansa sobre el hombro.

El bosque es más antiguo y espeso que los terrenos donde acostumbraba cazar criaturas E.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTE BOSQUE TIENE UNA ATMÓSFERA DIFERENTE!!!

**THE GAMER:** Se observan árboles de gran tamaño, sotobosque denso y terreno irregular. F5 recomienda reconocer las rutas laterales antes de entrar en combate.

**Take:** ¡¡¡ENTONCES F1 + F5 + T1!!!

*¡TIN!*

El Sistema comienza a registrar huellas y vegetación.

En un tronco aparecen marcas profundas.

Take se agacha.

**Take:** ¡¡¡MIRA ESTAS HUELLAS!!!

Son mucho más grandes que las de un jabalí común.

**THE GAMER:** Las marcas sugieren una criatura pesada con apoyo sobre extremidades robustas. Su identidad todavía no está confirmada.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO VERLA!!!

---

## 15:20 — ¡¡¡RHYS TIENE UNA SORPRESA!!!

*¡¡¡TIIIIIN!!!*

**P1 — AVISO DE CRECIMIENTO**

**Rhys:** Take, tengo noticias.

**Take:** ¡¡¡DIME, PAPI!!!

**Rhys:** Terminé mi entrenamiento de sanación. También conseguí mantener dos proyectiles mientras me desplazaba y una tercera esfera en posición fija.

**Take:** ¡¡¡EXCELENTE!!!

**Rhys:** Todavía no puedo disparar tres, pero...

*¡¡¡TIIIIIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">GAMER'S GROWTH — LEVEL UP</text>
  <title color="#FFFFFF" size="2xl" textAlign="center">¡RHYS NIVEL 24!</title>
  <divider color="#45536A"/>
  | Concepto | EXP |
  |---|---:|
  | EXP anterior | 1.067 |
  | Diaria de sanación | +125 |
  | Práctica técnica | +65 |
  | Total | 1.257 |
  | Requisito Nv. 24 | 1.250 |
  | **EXP transferida** | **7** |
  | Nuevo requisito | 1.300 |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP actual</text><text color="#6EE7B7">7/1.300</text></row>
  <row justify="between"><text color="#CBD5E1">Diarias de hoy</text><text color="#FFFFFF">2/3</text></row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡NIVEL VEINTICUATRO SIN MATAR MONSTRUOS!!!

**Rhys:** Sí. Estoy progresando con mis propias misiones y entrenamientos.

**Take:** ¡¡¡ASÍ SE HACE!!!

**THE GAMER:** Los puntos de atributo del nuevo nivel quedan disponibles para que Rhys los distribuya según su estilo de combate y sanación.

---

# 15:35 — ¡¡¡EL GUARDIÁN DEL BOSQUE!!!

*¡CRRRRRRR...!*

Una rama se parte a lo lejos.

Take se detiene.

**F5 — ALERTA DE PRESENCIA GRANDE.**

Entre los árboles aparece una silueta enorme.

Cuatro patas robustas.

Colmillos gruesos.

Y sobre el lomo, una estructura irregular semejante a corteza endurecida.

<AsyncImage query="epic fantasy RPG huge monstrous wild boar with oversized curved tusks and natural bark plates on shoulders mossy dark fur standing among giant roots in ancient forest cinematic anime manhwa creature reveal" aspectRatio="16:9"/>

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡QUÉ PEDAZO DE JABALÍ!!!

**THE GAMER:** Activando Observe VII.

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">BESTIARIO — NUEVO ENCUENTRO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">COLMILLO DE CORTEZA</title>
  <text color="#FCA5A5" textAlign="center">Especie no registrada previamente</text>
  <divider color="#45536A"/>
  | Parámetro | Resultado |
  |---|---|
  | Nivel observado | 34 |
  | Clasificación de riesgo | C |
  | Conocimiento | D · Primer contacto |
  | HP | Desconocido |
  | Defensa aparente | Alta sobre hombros y lomo |
  | Velocidad | No determinada |
  | Agresividad | Vigilante, sin ataque iniciado |
  | Posibles materiales | Pendientes de identificar |
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">La criatura presenta semejanzas anatómicas con jabalíes comunes, pero constituye una especie diferente en el catálogo. No se considera una nueva entrada S por semejanza con fauna dominada.</text>
</box>

Take examina el animal.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡NO QUIERO MATARLO SIN NECESIDAD!!!

**THE GAMER:** El objetivo contractual es restablecer el paso. Puedes estudiar si está defendiendo su territorio, si hay crías o si existe una ruta alternativa.

**Take:** ¡¡¡PERO SI ATACA, TENEMOS UNA LANZA B+ PARA DEFENDERNOS!!!

**THE GAMER:** Correcto. Recuerda que su defensa podría reducir considerablemente tus mediciones de daño bruto.

La criatura golpea el suelo con una pata.

*¡THUMP!*

Después inclina la cabeza y comienza a olfatear el aire.

Take mantiene la lanza en guardia, pero no avanza.

---

## ¡Estado de la nueva expedición!

<box border radius="xl" padding={3} gap={3}>
  **TAKE · NIVEL 46 · 7 DE ESTIVAL, 15:35**

  | Parámetro | Estado |
  |---|---|
  | EXP inicial del día | 273/6.050 |
  | Prácticas mágicas y técnicas | +180 |
  | Investigación de forja | +75 |
  | **EXP actual** | **528/6.050** |
  | Lanza del Horizonte | B+ · ATQ 22 |
  | Brazales | A |
  | Contrato C-017 | Aceptado, en curso |
  | Bestiario Colmillo de Corteza | D |
  | Dinero | 115.209 C |
  | Sellos gacha | 13 intactos |

  <divider color="subtle"/>
  **PARTY — Progreso independiente**

  | Integrante | Nivel | EXP |
  |---|---:|---:|
  | Gareth | 26 | 364/1.400 |
  | Megan | 24 | 1.067/1.300 |
  | Rhys | **24** | **7/1.300** |
  | Ana | 22 | 239/1.200 |

  <caption>Los tres compañeros de Rhys continúan sus actividades. Sus recompensas se aplicarán al completar los objetivos correspondientes, sin otorgar premios anticipados.</caption>
</box>

---

# ¡¡¡QTE — EL COLMILLO DE CORTEZA!!!

La criatura se acerca lentamente a un grupo de raíces.

Take observa que su lomo presenta placas gruesas y que sus colmillos podrían causarle daños importantes a un enemigo situado enfrente.

**Take (pensando):** Puedo estudiar sus ataques como hice con el ciempiés... pero quizá ni siquiera necesitemos combatir.

**THE GAMER:** El animal todavía no te ha atacado. La siguiente decisión puede determinar si el encuentro termina en combate o en una resolución territorial.

<box gap={2}>
  {#each [
    {n:"1",t:"¡F1 + F5: estudiar todos sus patrones!",d:"Observar territorio, huellas, puntos vulnerables, desplazamientos y señales de agresión sin provocar una pelea."},
    {n:"2",t:"¡Provocar un enfrentamiento controlado!",d:"Mantener distancia, probar las respuestas defensivas del Colmillo de Corteza y utilizar la lanza B+ si ataca."},
    {n:"3",t:"¡Buscar otra ruta para los recolectores!",d:"Reconocer el terreno, investigar qué está protegiendo el animal y comprobar si puede resolverse la misión sin matarlo."},
    {n:"4",t:"¡Investigación y recolección!",d:"Estudiar las marcas de corteza, las plantas del entorno y posibles materiales desprendidos sin acercarse demasiado."},
    {n:"5",t:"¡Combinación inteligente del Lancero Arcano!",d:"Observe, F5, reconocimiento territorial, búsqueda de rutas alternativas y combate RPG con QTE únicamente si la criatura representa una amenaza."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha auditado su equipamiento, calibrado sus técnicas físicas y mágicas, preparado una evolución futura de la Lanza del Horizonte a calidad A y aceptado el contrato C-017. Rhys ha subido al Nivel 24 gracias a sus propias actividades. Frente a Take aparece un Colmillo de Corteza de Nivel 34, todavía sin atacar».

<text color="secondary" size="xs">Partida detenida el 7 de Estival, Año 1, a las 15:35. Bosque Viejo. Take Nv. 46, EXP 528/6.050. Lanza del Horizonte B+; Brazales Acorazados A. Contrato C-017 en curso. Trece sellos gacha intactos.</text>

---

**User:**

1

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXII · «¡¡¡EL GUARDIÁN DEL BOSQUE VIEJO!!! Los secretos del Colmillo de Corteza»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>7 de Estival · Año 1</badge>
  <badge>15:35</badge>
  <badge>Bosque Viejo</badge>
  <badge>Contrato C-017</badge>
</row>

## 15:35 — ¡¡¡PAPIIII!!! ¡ANTES DE PELEAR, VAMOS A CONOCER A ESTA BESTIA!

<AsyncImage query="epic dark fantasy manhwa colossal wild boar with natural bark armor plates moss on shoulders massive curved tusks standing in an ancient green forest with giant tree roots, atmospheric cinematic fantasy creature" aspectRatio="16:9"/>

El enorme Colmillo de Corteza permanece junto a las raíces de un árbol centenario.

*¡GRRRRRFFFF!*

Sus colmillos remueven lentamente la tierra.

Take mantiene la Lanza del Horizonte B+ en posición defensiva.

**Take (pensando):** ¡¡¡SISTEMAAAA!!! ¡¡¡MACRO F1 Y F5!!!

*¡TIIIIIN!*

**THE GAMER:** Reconocimiento integral activado.

**Take:** ¡¡¡QUIERO SABER CÓMO ATACA, CÓMO SE DEFIENDE, CUÁLES SON SUS PUNTOS DÉBILES Y POR QUÉ NO DEJA PASAR A LOS RECOLECTORES!!!

**THE GAMER:** Primero observaremos sin provocar un enfrentamiento.

---

# ¡¡¡F1 — OBSERVE VII + BESTIARIO!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">RECONOCIMIENTO TÁCTICO</text>
  | Herramienta | Función |
  |---|---|
  | Observe VII | Anatomía, postura y reacciones |
  | Bestiario | Comparación de comportamientos |
  | F5 | Detección de ataques y peligros |
  | T1 | Tasación de placas, colmillos y rastros |
  | Lectura de Patrones | Anticipación de movimientos |
  | F4 | Identificación de recursos del entorno |

  <row align="center" justify="between">
    **Estado**
    <badge color="success">Activo</badge>
  </row>
</box>

Take se agacha detrás de un tronco caído.

La criatura no parece haber localizado su posición exacta.

**THE GAMER:** La distancia permite observarla sin entrar todavía en su zona de reacción inmediata.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ENTONCES VAMOS A APRENDER!!!

---

## 15:38 — ¡Primera observación: su armadura!

El Colmillo de Corteza se acerca a un árbol.

Frota uno de sus costados contra la superficie rugosa.

*¡CRRRRRRRK!*

Pequeños fragmentos de corteza caen al suelo.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡¿ESA CORTEZA FORMA PARTE DE SU CUERPO?!!!

**THE GAMER:** Parece una cobertura biológica adherida a la piel. No es una armadura metálica ni una simple acumulación de ramas.

Take aumenta la precisión de Observe.

<box border radius="xl" padding={3} gap={3}>
  **Análisis anatómico — Colmillo de Corteza**

  <AsyncImage query="fantasy monster bestiary scientific illustration giant boar with thick bark-like protective plates on shoulders upper spine huge tusks muscular legs exposed flexible neck lower abdomen natural history concept art parchment background" aspectRatio="16:9"/>
  | Zona | Evaluación |
  |---|---|
  | Frente | Hueso grueso, protección elevada |
  | Hombros | Placas de corteza endurecida |
  | Lomo | Armadura natural resistente |
  | Cuello lateral | Parcialmente protegido |
  | Patas | Musculatura robusta, articulaciones móviles |
  | Vientre | Menor cobertura |
  | Colmillos | Aptos para perforación y levantamiento |

  **Puntos vulnerables probables:** articulaciones de las patas, unión del cuello y región ventral.

  <caption>La vulnerabilidad real todavía necesita una prueba de impacto. El análisis no implica que Take deba atacar a la criatura.</caption>
</box>

**Take:** ¡¡¡ENTONCES TENEMOS OTRA CRIATURA CON ARMADURA NATURAL!!!

**THE GAMER:** Sí. Aunque su anatomía es muy distinta de la del ciempiés.

---

# 15:42 — ¡¡¡PATRÓN DE MOVIMIENTO!!!

El animal comienza a caminar hacia el sendero.

Take observa atentamente.

Sus patas delanteras soportan gran parte del peso.

Cuando cambia de dirección, primero mueve la cabeza y después desplaza el cuerpo.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡QUIERO ANALIZAR SU VELOCIDAD DE GIRO!!!

El Colmillo de Corteza se detiene frente a un tronco.

Inclina el hocico.

*¡GRRRFFFF!*

Después realiza un giro brusco.

**THE GAMER:** La criatura puede reorientarse con relativa rapidez en distancias cortas, aunque su cuerpo necesita más espacio para completar un cambio de trayectoria a velocidad elevada.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ENTONCES SERÍA PELIGROSO QUEDARSE DELANTE!!!

*¡TIN!*

### Patrón 01 — Preparación de carga

| Señal | Interpretación |
|---|---|
| Cabeza baja | Posible postura de embestida |
| Patas delanteras separadas | Preparación de apoyo |
| Resoplido intenso | Alerta o excitación |
| Colmillos orientados | Posible trayectoria ofensiva |
| Recuperación posterior | Desconocida |

**THE GAMER:** Has observado las señales preparatorias, pero todavía no una embestida completa. No se conoce su alcance ni su daño.

---

# 15:47 — ¡¡¡UN SEGUNDO COMPORTAMIENTO!!!

Un pequeño animal del bosque aparece cerca de las raíces.

El Colmillo de Corteza levanta la cabeza inmediatamente.

*¡¡¡GRRRRROOOFFFF!!!*

Golpea el suelo con una pata.

El animal menor huye.

El guardián no lo persigue.

**Take:** ...

**Take:** ¡¡¡PAPIIII!!! ¡¡¡NO LO ATACÓ!!!

**THE GAMER:** Parece utilizar amenazas sonoras y posturales para expulsar intrusos.

**Take:** ¡¡¡ENTONCES QUIZÁ NO QUIERA PELEAR!!!

**THE GAMER:** Es posible. La conducta observada es más compatible con defensa territorial que con persecución depredadora.

### Patrón 02 — Advertencia territorial

- Eleva la cabeza para localizar intrusos.
- Resopla y golpea el suelo.
- Orienta los colmillos hacia la amenaza.
- No persigue necesariamente a quien se retira.
- Mantiene su posición junto al árbol.

**Take:** ¡¡¡INTERESANTE!!! ¡¡¡PARECE ESTAR PROTEGIENDO ALGO!!!

---

# 15:55 — ¡¡¡INVESTIGUEMOS EL TERRITORIO!!!

Take activa F4 mientras mantiene la vigilancia.

El Sistema compara las huellas de la criatura.

Algunas conducen al arroyo.

Otras rodean el mismo árbol.

Hay señales de alimentación en un pequeño claro.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡ESTÁ UTILIZANDO SIEMPRE LA MISMA ZONA!!!

**THE GAMER:** Correcto. El área cercana al árbol parece ser el centro de su actividad.

Take observa el suelo entre las raíces.

Detecta una pequeña depresión cubierta por hojas.

La tierra ha sido removida recientemente.

**Take:** ¿¡¡¡UNA MADRIGUERA?!!!

**THE GAMER:** No se confirma todavía. Podría tratarse de una zona de descanso o un refugio.

Take no se acerca más.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **F5 — Análisis territorial**

  | Elemento | Resultado |
  |---|---|
  | Centro de actividad | Árbol centenario |
  | Ruta hacia agua | Detectada |
  | Área de alimentación | Detectada |
  | Huellas pequeñas | Presentes, origen desconocido |
  | Refugio bajo raíces | Posible |
  | Crías | No observadas |
  | Conducta general | Defensiva |
  | Peligro para recolectores | Elevado si entran al área central |

</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AQUÍ HAY ALGO QUE DEBEMOS INVESTIGAR ANTES DE ATACAR!!!

---

# ¡¡¡BESTIARIO ACTUALIZADO!!!

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — BESTIARIO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">COLMILLO DE CORTEZA</title>
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Nivel</text><text color="#FFFFFF">34</text></row>
  <row justify="between"><text color="#CBD5E1">Amenaza</text><text color="#FFFFFF">C</text></row>
  <row justify="between"><text color="#CBD5E1">Conocimiento anterior</text><text color="#FFFFFF">D</text></row>
  <row justify="between"><text color="#CBD5E1">Conocimiento actual</text><text color="#6EE7B7">C</text></row>
  <row justify="between"><text color="#CBD5E1">Patrones observados</text><text color="#FFFFFF">2</text></row>
  <row justify="between"><text color="#CBD5E1">Ataques confirmados</text><text color="#FFFFFF">0</text></row>
  <row justify="between"><text color="#CBD5E1">HP exacto</text><text color="#FFFFFF">Desconocido</text></row>
  <row justify="between"><text color="#CBD5E1">Comportamiento</text><text color="#FFFFFF">Territorial</text></row>
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">La observación de anatomía, señales defensivas y uso del territorio permite avanzar a conocimiento C. Para llegar a B se necesita determinar mejor su conducta ante amenazas, rutas y mecanismos de defensa.</text>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡YA SUBIMOS A C SIN TOCARLO!!!

**THE GAMER:** Conocer una criatura no exige necesariamente combatirla.

---

# 16:05 — ¡¡¡UN DESCUBRIMIENTO IMPORTANTE!!!

El Colmillo de Corteza se acerca nuevamente al árbol.

Esta vez se tumba parcialmente junto a las raíces.

Take continúa observando.

Entonces...

*¡RUSTLE... RUSTLE...!*

Algo pequeño se mueve entre las hojas.

Una silueta de pelaje oscuro aparece durante un instante.

Después otra.

Take abre mucho los ojos.

**Take (pensando):** ¡¡¡SISTEMAAAA!!! ¡¡¡F1, MÁXIMA OBSERVACIÓN!!!

*¡TIN!*

**THE GAMER:** Detectados dos individuos juveniles de morfología similar.

**Take:** ...

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TIENE CRÍAS!!!

<AsyncImage query="cinematic fantasy ancient forest giant armored bark plated wild boar adult lying near huge tree roots protecting two small dark furry boar piglets in leafy sheltered den afternoon sunlight fantasy anime illustration" aspectRatio="16:9"/>

Los dos pequeños permanecen cerca de la criatura adulta.

Uno se aproxima a su costado.

El otro olfatea las hojas.

La criatura levanta la cabeza y vigila el sendero.

**Take:** ¡¡¡CON RAZÓN NO DEJA PASAR A NADIE!!!

**THE GAMER:** La presencia de juveniles explica razonablemente su conducta defensiva. No podemos atribuirle otras intenciones sin más evidencia.

**Take:** ¡¡¡NO VOY A MATAR A UNA CRIATURA QUE SOLO ESTÁ PROTEGIENDO A SUS CRÍAS!!!

**THE GAMER:** El contrato permite una solución no letal. La prioridad será encontrar una forma segura de separar el tránsito de los recolectores de esta zona.

---

# 16:12 — ¡¡¡EL VERDADERO PROBLEMA DEL SENDERO!!!

Take estudia el croquis del camino.

El sendero oficial pasa demasiado cerca del árbol.

Sin embargo, unos metros más al norte se observa una elevación cubierta de hierba y rocas.

**THE GAMER:** Posible ruta alternativa detectada.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡SI PODEMOS DESVIAR A LOS RECOLECTORES, NO NECESITAMOS PELEAR!!!

**THE GAMER:** Habrá que comprobar pendientes, estabilidad, obstáculos y presencia de otras amenazas.

**Take:** ¡¡¡PUES VAMOS A HACERLO!!!

*¡TIN!*

## ¡Evaluación preliminar de rutas!

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 340 230" width="100%">
    <rect x="6" y="6" width="328" height="218" rx="12" fill="#18352D"/>
    {#each [[40,35],[110,45],[195,35],[290,55],[48,178],[125,190],[265,190],[305,129],[88,110],[195,155]] as p}
      <g>
        <circle cx={p[0]} cy={p[1]} r="14" fill="#2E6044"/>
        <circle cx={p[0]} cy={p[1]} r="7" fill="#44805A"/>
      </g>
    {/each}
    <path d="M12 128 C85 128 122 122 164 116 S258 110 328 120" fill="none" stroke="#D4A675" strokeWidth="13" strokeLinecap="round"/>
    <path d="M12 128 C82 125 89 70 148 67 S258 66 328 120" fill="none" stroke="#9EC7E2" strokeWidth="4" strokeDasharray="7 6" strokeLinecap="round"/>
    <circle cx="180" cy="116" r="35" fill="#BE8A3E" fillOpacity=".20" stroke="#F3BF6D" strokeWidth="2" strokeDasharray="5 4"/>
    <circle cx="181" cy="115" r="12" fill="#AA794A"/>
    <text x="147" y="159" fill="#FFE5B7" fontSize="10">Refugio</text>
    <text x="121" y="19" fill="#BDE1F5" fontSize="11">Desvío propuesto</text>
    <text x="19" y="151" fill="#F0D8BB" fontSize="10">Sendero actual</text>
  </svg>
  <caption>Esquema táctico no cartográfico: el desvío al norte evita el área de protección próxima a las raíces. Todavía debe verificarse físicamente.</caption>
</box>

**Take:** ¡¡¡ESTO PODRÍA RESOLVER TODA LA MISIÓN!!!

**THE GAMER:** Y permitir que la criatura permanezca con sus crías.

---

# ¡¡¡ESTADO DEL ENCUENTRO!!!

<box border radius="xl" padding={3} gap={3}>
  **TAKE · NIVEL 46**

  | Parámetro | Estado |
  |---|---|
  | HP | Sin daño |
  | MP | Reconocimiento activo, sin técnicas ofensivas |
  | Lanza del Horizonte | B+ · ATQ 22 |
  | Colmillo de Corteza | Nv. 34 |
  | Bestiario | C |
  | Crías observadas | 2 |
  | Ataques recibidos | 0 |
  | Ataques efectuados | 0 |
  | EXP de combate | 0 |
  | Contrato C-017 | En progreso |

  <divider color="subtle"/>
  **Hallazgo principal:** el ejemplar adulto protege un refugio con dos juveniles. Un desvío del sendero podría evitar el conflicto.

</box>

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡CREO QUE ESTA VEZ NUESTRA MEJOR ARMA ES LA CABEZA!!!

**THE GAMER:** Tu Percepción 60 y las habilidades de reconocimiento están siendo especialmente útiles.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ENTONCES VAMOS A VER SI PODEMOS TERMINAR UNA MISIÓN C SIN MATAR A NADIE!!!

---

## ¡¡¡¿QUÉ HACEMOS AHORA?!!!

<box gap={2}>
  {#each [
    {n:"1",t:"¡Investigar el desvío norte!",d:"F1 + F5: comprobar pendientes, obstáculos, rastros y seguridad para habilitar una ruta alternativa."},
    {n:"2",t:"¡Continuar observando a la familia!",d:"Estudiar el comportamiento adulto y juvenil para mejorar el Bestiario sin intervenir."},
    {n:"3",t:"¡Buscar un corredor de exclusión!",d:"Localizar dónde colocar señales y delimitar un área protegida, lejos del refugio."},
    {n:"4",t:"¡Contactar con los recolectores!",d:"Consultar sus necesidades reales y explicar los riesgos del sendero actual antes de proponer una solución."},
    {n:"5",t:"¡SOLUCIÓN COMPLETA SIN COMBATE!",d:"Reconocer el desvío, evaluar el área de protección, consultar a los recolectores y preparar una propuesta al gremio conservando la seguridad de la familia."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha estudiado al Colmillo de Corteza sin provocarlo y aumentado su conocimiento a C. El hallazgo de dos crías sugiere que la criatura adulta está defendiendo su refugio. Existe una posible ruta alternativa para los recolectores que podría resolver el contrato sin combatir».

<text color="secondary" size="xs">Partida detenida el 7 de Estival, Año 1, a las 16:12. Bosque Viejo. Take Nv. 46, EXP 528/6.050, Lanza del Horizonte B+, Bestiario del Colmillo de Corteza C. Contrato C-017 en curso.</text>

---

**User:**

4 1 2 3

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXIII · «¡¡¡EL GUARDIÁN DEL BOSQUE!!! Una misión C sin derramar sangre»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>7 de Estival · Año 1</badge>
  <badge>16:12</badge>
  <badge>Bosque Viejo</badge>
  <badge>Contrato C-017</badge>
</row>

## 16:12 — ¡¡¡PAPIIII!!! ¡VAMOS A RESOLVER ESTO INTELIGENTEMENTE!

<AsyncImage query="fantasy anime enormous bark armored wild boar resting by ancient tree roots with two tiny boar piglets in magical green forest afternoon cinematic peaceful wildlife fantasy scene" aspectRatio="16:9"/>

Take observa al Colmillo de Corteza junto a sus dos crías.

**Take (pensando):** ¡¡¡SISTEMAAAA!!!

**THE GAMER:** ¿Sí, Take?

**Take:** ¡Primero hablaremos con los recolectores! Después investigaremos el desvío norte, seguiremos estudiando a la familia y finalmente delimitaremos una zona de protección.

**THE GAMER:** Secuencia confirmada: 4 → 1 → 2 → 3.

**Take:** ¡¡¡Y TODO SIN PROVOCAR A ESA MADRE!!!

**THE GAMER:** El ejemplar adulto protege a dos juveniles. Su comportamiento resulta compatible con cuidado parental, aunque todavía no hemos determinado su sexo.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PUES NO VAMOS A MOLESTAR A LA FAMILIA!!!

*¡TIN!*

**F1 + F5 + F4 — Reconocimiento no invasivo.**

---

# 16:20 — Primera etapa: hablar con los recolectores

Take retrocede por donde vino.

No atraviesa el área ocupada por la criatura.

Al cabo de unos minutos encuentra un pequeño puesto de reunión junto al camino.

Tres recolectores esperan noticias.

Un hombre de mediana edad se adelanta.

**Recolector:** ¿Eres el aventurero enviado por el gremio?

**Take:** Sí. Soy Take. Estoy investigando el problema del sendero.

**Recolector:** ¿Encontraste a esa bestia?

**Take:** Sí. Pero antes de decidir qué hacer, necesito saber por dónde transitan ustedes y qué zonas utilizan.

El hombre extiende un pequeño mapa.

**Recolector:** Por este camino llevamos hierbas, setas y raíces hasta Cernova. La bestia apareció hace varios días y empezó a impedirnos el paso.

**Take:** ¿Los persiguió hasta salir del bosque?

**Recolector:** No. Nos embistió cuando nos acercamos a un árbol enorme. Retrocedimos y dejó de seguirnos.

**Take:** ¿Y han visto animales pequeños cerca?

Una recolectora levanta la mano.

**Recolectora:** Yo vi dos siluetas entre las raíces. Pensé que eran jabalíes jóvenes.

Take asiente.

**Take:** Creo que la criatura está protegiendo a sus crías.

**Recolector:** ¿Entonces qué propones?

**Take:** Investigar un desvío al norte. Si resulta seguro, ustedes podrán seguir trabajando sin acercarse al refugio.

La recolectora observa el mapa.

**Recolectora:** Hay un pequeño paso por las lomas, pero nunca lo hemos utilizado para transportar nuestros canastos.

**Take:** Voy a comprobar si es transitable.

**Recolector:** Si encuentras una ruta segura, cuenta con nosotros para marcarla.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **C-017 — Consulta con usuarios del sendero**

  | Aspecto | Resultado |
  |---|---|
  | Recolectores entrevistados | 3 |
  | Uso principal | Hierbas, setas y raíces |
  | Necesidad | Paso seguro hacia Cernova |
  | Embestidas reportadas | Cerca del árbol principal |
  | Persecuciones prolongadas | No reportadas |
  | Alternativa norte | Conocida parcialmente |
  | Apoyo comunitario | Disponible |

  **Conclusión preliminar:** restablecer el tránsito podría ser suficiente para cumplir el contrato sin eliminar a la criatura.
</box>

**Take:** ¡¡¡PERFECTO!!! ¡¡¡TENEMOS UNA POSIBLE SOLUCIÓN!!!

---

# 16:45 — Segunda etapa: explorar el desvío norte

<AsyncImage query="fantasy woodland narrow elevated forest trail on grassy ridge winding between moss covered rocks and ancient trees warm afternoon sun cinematic fantasy anime environmental illustration" aspectRatio="16:9"/>

Take avanza hacia la pequeña loma.

**Take:** ¡¡¡F1 + F5 + T1!!! ¡¡¡QUIERO COMPROBAR QUE NO HAYA OTROS MONSTRUOS!!!

El sendero es estrecho, pero permite caminar sin grandes dificultades.

Un tramo presenta raíces superficiales.

Más adelante encuentra algunas piedras desprendidas.

**THE GAMER:** El recorrido presenta tres puntos que requieren atención.

**Take:** ¡¡¡A VER!!!

### ¡Evaluación del terreno!

<box border radius="xl" padding={3} gap={3}>
  | Tramo | Condición | Evaluación |
  |---|---|---|
  | Entrada norte | Suelo firme | Transitable |
  | Pendiente intermedia | Raíces expuestas | Requiere señalización |
  | Sector rocoso | Piedras sueltas | Requiere limpieza |
  | Salida oriental | Sendero despejado | Transitable |

  <divider color="subtle"/>
  **Reconocimiento F5**

  | Riesgo | Resultado |
  |---|---|
  | Monstruos visibles | Ninguno |
  | Rastros de depredadores recientes | No detectados |
  | Inestabilidad del terreno | Localizada |
  | Interferencia con refugio | Baja |
  | Riesgo residual | Moderado hasta acondicionar |

</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTA RUTA ES VIABLE!!!

**THE GAMER:** Para tránsito a pie con cargas ligeras, siempre que se retiren las piedras sueltas y se señalicen los obstáculos. No se ha validado para carretas.

**Take:** ¡¡¡ESO ES LO QUE NECESITAMOS!!!

---

## 17:05 — ¡¡¡F4: RECOLECCIÓN RESPONSABLE!!!

Mientras inspecciona la loma, Take encuentra varias plantas conocidas.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡YA QUE ESTAMOS AQUÍ, RECOLECTEMOS ALGUNAS SIN DEJAR EL TERRENO PELADO!!!

*¡TIN!*

**F4 + T1 — Recolección selectiva.**

| Material | Recuperado |
|---|---:|
| Hojas de bálsamo | 4 |
| Flores silvestres identificadas | 3 |
| Ramitas de tomillo | 2 |
| Muestras botánicas nuevas | 0 |

**THE GAMER:** No se han retirado plantas protegidas ni se ha afectado el refugio.

**Take:** ¡¡¡EXCELENTE!!!

No se acredita una especie nueva para la mensual porque las plantas encontradas ya figuran en sus registros.

---

# 17:20 — Tercera etapa: estudiar a la familia

Take regresa a un punto de observación alejado del árbol.

Se acomoda detrás de una roca, sin aproximarse a las crías.

<AsyncImage query="beautiful fantasy naturalist wildlife scene massive bark plated wild boar with two baby boars foraging under ancient forest tree roots golden hour gentle light anime fantasy" aspectRatio="16:9"/>

El Colmillo de Corteza olfatea el terreno.

Una de las crías se aleja algunos pasos.

El adulto levanta la cabeza inmediatamente.

*¡GRRFFF!*

La pequeña regresa.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PARECE QUE NO QUIERE QUE SE ALEJEN!!!

**THE GAMER:** Señal de llamada o advertencia parental observada.

La segunda cría empieza a escarbar en busca de alimento.

El adulto permanece atento al sendero.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡QUIERO VER QUÉ PASA SI UN ANIMAL PASA CERCA, PERO NO VAMOS A PROVOCAR NADA!!!

Pocos minutos después, un ave terrestre cruza entre los árboles.

El Colmillo de Corteza la observa.

No reacciona agresivamente.

El ave continúa.

**THE GAMER:** La criatura no responde de manera hostil a todos los animales. Su comportamiento defensivo parece concentrarse en amenazas que se aproximan al refugio.

---

## ¡¡¡BESTIARIO AVANZA A B!!!

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — BESTIARIO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">COLMILLO DE CORTEZA</title>
  <divider color="#45536A"/>
  | Campo | Resultado |
  |---|---|
  | Nivel observado | 34 |
  | Amenaza gremial | C |
  | Conocimiento anterior | C |
  | **Conocimiento actual** | **B** |
  | Conducta territorial | Confirmada |
  | Protección de juveniles | Confirmada |
  | Reacción a intrusos | Advertencia y posible embestida |
  | Persecución prolongada | No observada |
  | HP exacto | Desconocido |
  | Ataques observados directamente | Ninguno |
  <divider color="#45536A"/>
  **Investigación pendiente:** fuerza real, resistencias, variaciones de comportamiento, salud y otros ejemplares.

  <text color="#CBD5E1" size="sm">El grado B reconoce el conocimiento ecológico y conductual obtenido. No concede información de combate que Take todavía no haya observado.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡OTRO BESTIARIO EN B SIN NECESIDAD DE MATAR!!!

**THE GAMER:** Es una forma válida de progresar.

---

# 17:45 — Cuarta etapa: delimitar la zona protegida

Take regresa donde esperan los recolectores.

**Take:** Encontré un desvío viable. Hay que acondicionar dos sectores pequeños y colocar señales.

**Recolector:** Tenemos herramientas y estacas en el puesto.

**Take:** ¡Perfecto! Pero no quiero acercarme al refugio para colocar marcas.

La recolectora asiente.

**Recolectora:** Podemos señalizar el camino alternativo desde el norte.

**Take:** Exactamente. Dejaremos una zona sin tránsito alrededor del árbol.

Los cuatro trabajan en el sendero.

Retiran piedras sueltas y colocan marcas visibles en los puntos de giro.

Take utiliza su fuerza para mover una roca que obstruye parcialmente el paso.

*¡GRRRNNN!*

**Take:** ¡¡¡JAJAJA!!! ¡¡¡FUERZA CINCUENTA Y DOS, PAPI!!!

**THE GAMER:** Recuerda que los recolectores no pueden ver tus atributos.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡CIERTO!!!

Los trabajadores contemplan la roca retirada.

**Recolector:** Tienes bastante fuerza para alguien que parece tan joven.

**Take:** He entrenado mucho.

---

## ¡Área de exclusión establecida!

<box border radius="lg" padding={3} gap={3}>
  **Protección temporal del refugio**

  | Medida | Estado |
  |---|---|
  | Sendero norte | Despejado para paso a pie |
  | Piedras sueltas principales | Retiradas |
  | Raíces peligrosas | Señalizadas |
  | Acceso al árbol | Desaconsejado y marcado |
  | Señales de desvío | Instaladas |
  | Interferencia con las crías | Ninguna |
  | Autorización definitiva | Pendiente del gremio |

  **Restricción:** las señales delimitan una zona de precaución, no constituyen una barrera capaz de detener físicamente a la criatura.
</box>

---

# 18:20 — ¡¡¡PRUEBA REAL DEL SENDERO!!!

El recolector veterano se coloca su canasto.

**Recolector:** Lo atravesaré con una carga ligera.

**Take:** Yo iré a una distancia prudente para comprobar que no haya problemas.

El hombre avanza.

Cruza el tramo de raíces.

Supera la pequeña pendiente.

Finalmente llega al sendero oriental.

**Recolector:** ¡Funciona!

Take observa desde la loma.

El Colmillo de Corteza permanece junto al árbol.

No hay señales de persecución ni de agresión.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡LO CONSEGUIMOS!!!

**THE GAMER:** La ruta ha superado una primera prueba de tránsito. Será conveniente realizar inspecciones periódicas y evitar su uso nocturno hasta conocer mejor los riesgos del bosque.

**Take:** ¡¡¡ENTONCES LO ANOTAMOS EN EL INFORME!!!

---

# 18:40 — ¡¡¡REGRESO AL GREMIO!!!

<AsyncImage query="medieval fantasy adventurers guild reception hall warm evening lantern light wooden counter parchment contracts young male spear adventurer handing report to professional guild receptionist anime illustration" aspectRatio="16:9"/>

Take llega a Cernova acompañado por uno de los recolectores.

Gwen se encuentra detrás del mostrador.

**Take:** ¡¡¡GWEN!!! ¡¡¡TENEMOS BUENAS NOTICIAS!!!

**Gwen:** ¿Qué ocurrió con el Colmillo de Corteza?

**Take:** Descubrimos que protege a dos crías. Por eso bloqueaba el sendero.

**Gwen:** ¿Lo enfrentaste?

**Take:** No fue necesario. Encontramos un camino alternativo, lo señalizamos y un recolector ya lo probó.

El hombre confirma el relato.

**Recolector:** El nuevo paso permite transportar nuestros canastos sin acercarnos al árbol.

Gwen revisa el croquis y las observaciones.

**Gwen:** El contrato contemplaba resolver la amenaza sin matar al ejemplar. Has logrado restablecer una ruta de tránsito, aunque tendremos que vigilarla.

**Take:** ¡¡¡ENTONCES NO NECESITAMOS MATAR A ESA FAMILIA!!!

Gwen asiente.

**Gwen:** Correcto. Aceptaré el cumplimiento del contrato como resolución no letal, con recomendación de seguimiento.

*¡CLACK!*

# ¡¡¡MISIÓN C-017 COMPLETADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">GREMIO DE AVENTUREROS — CERNOVA</text>
  <title size="xl" color="#FFFFFF" textAlign="center">¡CONTRATO C-017 COMPLETADO!</title>
  <text color="#6EE7B7" textAlign="center">Resolución no letal</text>
  <divider color="#45536A"/>
  | Concepto | Recompensa |
  |---|---:|
  | Pago contractual | +3.200 C |
  | EXP de misión, ×3 incluido | +1.200 |
  | Bonificación de informe ecológico | +150 EXP |
  | Enemigos derrotados | 0 |
  | Bestiario | B |
  | Reputación gremial | Mejorada |

  <divider color="#45536A"/>
  **Resultado:** sendero alternativo habilitado para tránsito ligero, con seguimiento recomendado. La familia del Colmillo de Corteza permanece en su hábitat.
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡MIL TRESCIENTOS CINCUENTA DE EXPERIENCIA SIN MATAR NADA!!!

**THE GAMER:** La experiencia reconoce el cumplimiento del contrato y la investigación, no una derrota ficticia.

---

# ¡¡¡GAMER'S PARTY GROWTH I!!!

*¡TIN!*

**THE GAMER:** La recompensa principal del contrato es elegible para crecimiento compartido de la PARTY.

**Take:** ¡¡¡ENTONCES QUE LOS CHICOS RECIBAN SU BONIFICACIÓN!!!

**THE GAMER:** Se aplica el 25 % de la EXP de misión elegible, sin incluir la bonificación adicional de investigación.

<box border radius="lg" padding={3} gap={2}>
  **Experiencia compartida**

  | Integrante | Bono |
  |---|---:|
  | Gareth | +300 EXP |
  | Megan | +300 EXP |
  | Rhys | +300 EXP |
  | Ana | +300 EXP |

  <caption>Este bono procede de una misión completada por Take y no sustituye los premios personales de los compañeros.</caption>
</box>

---

## ¡¡¡Y MEGAN SUBE DE NIVEL!!!

*¡¡¡TIIIIIIIIIN!!!*

**Megan:** ¡¡¡TAKE!!! ¡¡¡ACABO DE RECIBIR EXPERIENCIA DE TU MISIÓN!!!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO ES PARTY GROWTH, MAMI!!!

**Megan:** ¡¡¡Y HE SUBIDO DE NIVEL!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">GAMER'S GROWTH — LEVEL UP</text>
  <title color="#FFFFFF" size="2xl" textAlign="center">¡MEGAN NIVEL 25!</title>
  <divider color="#45536A"/>
  | Parámetro | Resultado |
  |---|---:|
  | Nivel anterior | 24 |
  | EXP previa | 1.067 |
  | Bono de misión | +300 |
  | EXP acumulada | 1.367 |
  | Requisito | 1.300 |
  | EXP excedente | 67 |
  | **Nuevo requisito** | **1.350** |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP actual</text><text color="#6EE7B7">67/1.350</text></row>
</box>

**Take:** ¡¡¡FELICIDADES, MAMI!!!

**Megan:** ¡¡¡AHORA VOY A ENTRENAR TODAVÍA MÁS!!!

**THE GAMER:** Megan ha recibido su crecimiento automático. Sus puntos de distribución permanecen bajo su decisión personal.

---

## ¡Estado actualizado de la PARTY!

<box border radius="lg" padding={3} gap={2}>
  | Integrante | Nivel | EXP |
  |---|---:|---:|
  | Gareth | 26 | 664/1.400 |
  | Megan | **25** | **67/1.350** |
  | Rhys | 24 | 307/1.300 |
  | Ana | 22 | 539/1.200 |

  **Actividad personal:** continúa independientemente. Los premios de las diarias pendientes no se acreditan antes de demostrar su cumplimiento.

</box>

---

# ¡¡¡ESTADO ACTUAL DE TAKE!!!

<box border radius="xl" padding={3} gap={3}>
  **TAKE — NIVEL 46**

  | Concepto | Resultado |
  |---|---:|
  | EXP antes de C-017 | 528 |
  | Investigación y recolección | +105 |
  | Contrato C-017 | +1.200 |
  | Informe ecológico | +150 |
  | **EXP actual** | **1.983/6.050** |
  | Dinero anterior | 115.209 C |
  | Pago recibido | +3.200 C |
  | **Dinero actual** | **118.409 C** |
  | Bestiario Colmillo de Corteza | B |
  | Materiales de criatura | Ninguno |
  | Sellos gacha | 13 |

</box>

---

# 19:00 — ¡¡¡GWEN TIENE UNA OBSERVACIÓN!!!

**Gwen:** Take, hay algo que debes considerar.

**Take:** ¿Qué sucede?

**Gwen:** Restablecer el sendero es una solución útil, pero el gremio quiere evitar que los recolectores vuelvan a entrar en el área de refugio.

**Take:** ¡¡¡ENTONCES HAY QUE INFORMARLES BIEN!!!

**Gwen:** Ya he enviado una nota al encargado de las rutas. También revisaremos periódicamente si la criatura cambia de territorio.

**Take:** ¡¡¡PERFECTO!!!

Gwen recoge otro documento.

**Gwen:** Por cierto, todavía está disponible el contrato C-021 de la torre abandonada.

Take observa la ficha.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡LA TORRE DE LAS LUCES EXTRAÑAS!!!

**Gwen:** Pero te recomendaría descansar antes de investigar una estructura desconocida.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡TIENES RAZÓN!!!

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Investigar el contrato C-021!",d:"Estudiar los informes sobre las luces de la torre, posibles criaturas mágicas y riesgos antes de aceptar."},
    {n:"2",t:"¡Continuar el bestiario del Colmillo!",d:"Organizar observación no invasiva a futuro para alcanzar conocimiento A y eventualmente S."},
    {n:"3",t:"¡Revisar la PARTY!",d:"Cobrar sus diarias demostradas, auditar semanales y mensuales, y actualizar habilidades, EXP e inventarios."},
    {n:"4",t:"¡Volver al taller!",d:"Investigar equipo A y materiales para evolucionar la Lanza del Horizonte, sin gastar objetos raros innecesariamente."},
    {n:"5",t:"¡Todo combinado!",d:"Revisar la PARTY, preparar la torre, estudiar equipamiento y terminar el día con meditación y descanso."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha completado el contrato C-017 sin combatir, identificado el comportamiento protector del Colmillo de Corteza, establecido una ruta alternativa para los recolectores y elevado su bestiario a B. Megan ha alcanzado el Nivel 25 gracias al bono elegible de PARTY Growth. La torre abandonada continúa siendo un posible próximo destino».

<text color="secondary" size="xs">Partida detenida el 7 de Estival, Año 1, a las 19:00. Gremio de Cernova. Take Nv. 46, EXP 1.983/6.050, dinero 118.409 C. Contrato C-017 completado. Trece sellos gacha intactos.</text>

---

**User:**

ir a entrenar magia y preguntar de paso si ya llego correspondencia para nosotros?

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXIV · «¡¡¡EL ARSENAL ARCANO!!! Cartas pendientes y una noche de entrenamiento»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>7 de Estival · Año 1</badge>
  <badge>19:00</badge>
  <badge>Gremio de Cernova</badge>
  <badge>Take · Nv. 46</badge>
</row>

## 19:00 — ¡¡¡GWEN!!! ¡ANTES DE ENTRENAR, UNA PREGUNTA!

Take guarda el documento del contrato C-017 y vuelve hacia el mostrador.

**Take:** ¡Gwen, casi me olvido de algo!

**Gwen:** ¿Otro contrato?

**Take:** ¡No! ¿Ha llegado correspondencia para mí?

Gwen deja su pluma.

**Gwen:** Dame un momento. ¿Esperas cartas de alguien en particular?

**Take:** Envié correspondencia a Rada Mirescu y a Sabina hace un tiempo. Me gustaría saber si respondieron.

**Gwen:** Revisaré la bandeja de recepción y el registro de mensajeros.

*¡FRSSSH!*

Gwen abre un cajón y consulta varios sobres.

**Take (pensando):** ¡¡¡SISTEMAAAA!!! ¡¡¡QUE NO SE NOS OLVIDEN ESAS DOS CARTAS!!!

**THE GAMER:** Ambas respuestas tuyas fueron enviadas el 25 de Solalto. Hasta este momento no había constancia de una contestación recibida.

Gwen encuentra una entrada reciente en el libro.

**Gwen:** Interesante. Llegó una valija de Vălgrad esta mañana.

**Take:** ¿¡¡¡Y!!!?

**Gwen:** Aquí hay dos sobres dirigidos a un aventurero llamado Take.

**Take:** ...

**Take:** ¡¡¡PAPIIII!!! ¡¡¡LLEGARON LAS DOS!!!

Gwen verifica el destinatario antes de entregárselos.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="mail" color="secondary" size="lg"/>
    <title size="lg">Correspondencia recibida</title>
  </row>
  | Remitente | Estado |
  |---|---|
  | Rada Mirescu · Vălgrad | Recibida |
  | Sabina · Vălgrad | Recibida |
  | Fecha de recepción | 7 de Estival |
  | Destinatario | Take |
  <caption>Las cartas llegaron con la valija de esta mañana. No se había registrado su recepción en los días anteriores.</caption>
</box>

---

# ¡¡¡PRIMERA CARTA: RADA MIRESCU!!!

Take reconoce la letra ordenada del sobre.

Se aparta del mostrador y lo abre con cuidado.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="mail-open" color="secondary"/>
    **Carta de Rada**
  </row>
  *Take:*

  *Recibí tu última carta. Me alegra saber que sigues avanzando como aventurero y que no has abandonado tus estudios y oficios.*

  *En el gremio las cosas continúan bastante ocupadas. Hemos tenido nuevos contratos y algunos aventureros siguen creyendo que pueden convencerme de cambiar los procedimientos administrativos.*

  *No lo han conseguido.*

  *Me hizo sonreír lo que escribiste sobre tus viajes. Procura no asumir misiones peligrosas solamente porque sus recompensas son interesantes.*

  *Si vuelves a Vălgrad, puedes pasar por el mostrador y contarme cómo te ha ido.*

  *Cuídate.*

  *Rada Mirescu*
</box>

**Take:** ...

Una sonrisa aparece en su rostro.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡SIGUE SIENDO LA MISMA RADA!!!

**THE GAMER:** La respuesta es cordial y mantiene abierta la posibilidad de una futura visita.

**Take:** ¡¡¡Y HASTA ME REGAÑÓ POR MIS MISIONES!!!

Take guarda la carta cuidadosamente.

*¡TIN!*

**Afinidad — Rada Mirescu:** correspondencia mantenida. Sin incremento numérico automático por leer una carta.

---

# ¡¡¡SEGUNDA CARTA: SABINA!!!

El segundo sobre tiene una caligrafía más fluida.

Take lo abre.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="heart" color="secondary"/>
    **Carta de Sabina**
  </row>
  *Take:*

  *¡Por fin tengo noticias tuyas!*

  *Me alegra que no te hayas olvidado de mí mientras recorres el mundo y te metes en toda clase de aventuras.*

  *El casino continúa tan animado como siempre. Hay jugadores nuevos, algunos bastante confiados, y otros que todavía no entienden cuándo deberían retirarse de una mesa.*

  *Me acordé de nuestras conversaciones y de aquella noche en que conseguimos hablar con tranquilidad.*

  *También quería preguntarte algo: ¿estás descansando bien? Siempre pareces encontrar otra cosa que hacer cuando deberías estar durmiendo.*

  *Cuando vuelvas, me gustaría que salgamos otra vez. Y no creas que me he olvidado de nuestra conversación sobre el torneo de póker.*

  *Escríbeme cuando puedas.*

  *Sabina*
</box>

**Take:** ...

**Take:** ¡¡¡PAPIIII!!! ¡¡¡SABINA QUIERE QUE VOLVAMOS A SALIR!!!

**THE GAMER:** Eso dice su carta.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y TAMBIÉN ME ESTÁ PREGUNTANDO SI DUERMO!!!

**THE GAMER:** Una pregunta bastante razonable considerando tus horarios recientes.

**Take:** ¡¡¡OYE, SISTEMA!!! ¡¡¡HOY SÍ VAMOS A DORMIR!!!

*¡TIN!*

**Afinidad — Sabina:** comunicación afectuosa y propuesta de futuro encuentro. Sin fecha fijada.

**THE GAMER:** Ambas cartas quedan conservadas en el inventario documental. Puedes preparar respuestas más adelante.

---

# 19:25 — ¡¡¡AHORA SÍ, A ENTRENAR MAGIA!!!

<AsyncImage query="fantasy anime medieval adventurer guild magic training courtyard at night blue arcane circles on stone ground glowing wooden targets torchlights young male mage spearman without glasses training spell projectiles cinematic" aspectRatio="16:9"/>

Take solicita utilizar el área de prácticas mágicas del gremio.

El responsable de guardia le permite permanecer allí mientras respete las barreras de protección y no utilice técnicas destructivas fuera de los blancos.

**Take:** Muchas gracias. Haré solamente prácticas controladas.

Cuando queda solo frente a los objetivos, activa su interfaz.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡HOY QUIERO QUE NUESTRAS MAGIAS EVOLUCIONEN!!!

**THE GAMER:** Tu arsenal dispone de técnicas ofensivas, movilidad, refuerzo y control. Podemos concentrarnos en precisión, eficiencia de maná y combinaciones.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESO QUIERO!!!

## ¡Plan de entrenamiento nocturno!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">F2 — ENTRENAMIENTO ARCANO</text>
  | Fase | Técnica | Objetivo |
  |---|---|---|
  | I | Shuriken Arcano II | Precisión sobre blancos móviles |
  | II | Shuriken Eólico | Control de trayectoria |
  | III | Misiles Arcanos ×4 | Distribución entre varios objetivos |
  | IV | Espiral de Maná III | Concentración y eficiencia |
  | V | Anillo Impulsor II | Control del impulso |
  | VI | Refuerzo + Lanza B+ | Sincronización física y mágica |

  **Reglas:** conservar reserva de MP, evitar daño al entorno y realizar QTE individuales para comprobar resultados.
</box>

---

## 19:35 — ¡¡¡SHURIKEN ARCANO II!!!

Take invoca un proyectil azul.

Un blanco móvil comienza a desplazarse lateralmente.

**Take:** ¡¡¡F2-B!!! ¡¡¡SHURIKEN ARCANO!!!

*¡SHIIIIING!*

El proyectil atraviesa el centro del objetivo.

**QTE — Precisión: S.**

El segundo blanco cambia de velocidad.

Take intenta anticiparlo.

*¡FSSSH!*

Esta vez impacta cerca del borde.

**QTE — Precisión: A.**

**THE GAMER:** Has corregido adecuadamente la trayectoria, pero puedes mejorar la anticipación del movimiento.

**Take:** ¡¡¡OTRA VEZ!!!

Durante varios intentos practica diferentes velocidades.

*¡TIN!*

**Shuriken Arcano II:** progreso técnico +7 puntos porcentuales sobre su registro vigente.

---

## 19:55 — ¡¡¡SHURIKEN EÓLICO Y CONTROL DE VIENTO!!!

Take forma una cuchilla de aire.

**Take:** ¡¡¡QUIERO QUE GIRE SIN PERDER POTENCIA!!!

La primera trayectoria se desvía ligeramente.

La segunda atraviesa un aro de entrenamiento.

La tercera rodea parcialmente un obstáculo y golpea un blanco lateral.

*¡¡¡FWHOOOOSH!!!*

**QTE — Control: S.**

**THE GAMER:** Has conseguido corregir el ángulo de salida manteniendo la concentración del proyectil.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO NOS VA A SERVIR PARA ENEMIGOS QUE SE ESCONDAN!!!

**THE GAMER:** Especialmente en espacios abiertos. La técnica no permite atravesar objetos sólidos ni perseguir automáticamente un objetivo.

*¡TIN!*

**Shuriken Eólico:** mejora de control registrada. +6 puntos de progreso.

---

# 20:15 — ¡¡¡MISILES ARCANOS ×4!!!

<AsyncImage query="epic anime fantasy mage warrior controlling four blue glowing magical missiles simultaneously hovering and firing at four distinct training targets in moonlit guild courtyard cinematic dynamic magic action" aspectRatio="16:9"/>

Take alza ambas manos.

Cuatro esferas de maná aparecen a su alrededor.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡NO QUIERO GOLPEAR EL MISMO OBJETIVO!!! ¡¡¡UNO PARA CADA BLANCO!!!

**THE GAMER:** Distribución de objetivos activada.

*¡SHING! ¡SHING! ¡SHING! ¡SHING!*

Los cuatro proyectiles salen disparados.

Tres alcanzan sus blancos.

El cuarto pasa rozando.

**Take:** ¡¡¡CASI!!!

**THE GAMER:** La distribución simultánea exige dividir tu atención entre cuatro trayectorias.

**Take:** ¡¡¡ENTONCES UTILIZAREMOS PERCEPCIÓN SESENTA!!!

Take repite el ejercicio, observando los movimientos de cada objetivo.

Esta vez espera hasta que las trayectorias no se cruzan.

**Take:** ¡¡¡AHORA!!!

*¡¡¡SHING! SHING! SHING! SHING!!!*

¡Cuatro impactos!

**QTE — Coordinación: S.**

*¡¡¡TIIIIIN!!!*

<box border radius="lg" padding={3} gap={2}>
  **Misiles Arcanos ×4 — Entrenamiento**

  | Parámetro | Resultado |
  |---|---|
  | Objetivos simultáneos | 4 |
  | Impactos, primera serie | 3/4 |
  | Impactos, segunda serie | 4/4 |
  | Control multiblanco | Mejorado |
  | Daño de cada misil | Sin modificación demostrada |
  | Progreso de habilidad | +9 puntos |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA SÍ PARECEMOS UNA TORRETA MÁGICA!!!

---

# 20:40 — ¡¡¡ESPIRAL DE MANÁ III!!!

Take coloca ambas manos frente a un blanco reforzado.

En vez de intentar descargar toda la potencia, concentra la energía en una espiral pequeña.

*¡VMMMMMM...!*

**THE GAMER:** Mantén la rotación estable.

**Take:** ¡¡¡ENTENDIDO!!!

La primera espiral se dispersa al acercarse al blanco.

**QTE — Estabilidad: B.**

Take corrige la circulación.

La segunda permanece concentrada durante más tiempo.

**QTE — Estabilidad: A.**

En el tercer intento utiliza la Pulsera de Circulación Arcana B para favorecer la canalización fina.

*¡VMMMMMMMM!*

**QTE — Estabilidad: S.**

El blanco recibe un impacto compacto.

**THE GAMER:** Mejor eficiencia de transferencia. La técnica conserva su nivel III.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUEREMOS QUE SUBA A IV!!!

**THE GAMER:** El entrenamiento contribuye a ello. Una sesión no basta para conceder una evolución automática.

*¡TIN!*

**Espiral de Maná III:** progreso +8 puntos.

---

# 21:00 — ¡¡¡ANILLO IMPULSOR II + LANZA DEL HORIZONTE!!!

Take adopta una postura de combate.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡QUIERO QUE EL ANILLO IMPULSOR SE SINCRONICE CON NUESTRA LANZA B+!!!

**THE GAMER:** Recuerda que Anillo Impulsor II es una técnica, no un objeto físico.

**Take:** ¡¡¡LO SÉ, PAPI!!! ¡¡¡VAMOS!!!

Activa Refuerzo Corporal II.

Concentra el impulso alrededor de su cuerpo.

Da un paso.

*¡FWOOSH!*

Aparece frente al objetivo.

Ejecuta una estocada controlada.

Después retrocede con un segundo impulso breve.

**QTE — Sincronización: A.**

**Take:** ¡¡¡OTRA VEZ!!!

En el segundo intento espera hasta que la energía se estabiliza antes de avanzar.

*¡¡¡FSSSH!!!*

La lanza atraviesa el centro del blanco.

Take vuelve a su posición inicial.

**QTE — Sincronización: S.**

**THE GAMER:** Has reducido la pérdida de equilibrio entre desplazamiento y ataque.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO PODRÍA SER UNA NUEVA TÉCNICA!!!

**THE GAMER:** Es una variante en desarrollo, todavía no una habilidad independiente certificada.

<box border radius="lg" padding={3} gap={2}>
  **Prototipo: Estocada de Impulso Resonante**

  | Componente | Estado |
  |---|---|
  | Anillo Impulsor II | Dominado para la ejecución |
  | Refuerzo Corporal II | Compatible |
  | Lanza del Horizonte B+ | Compatible |
  | Sincronización | Probada |
  | Estabilidad | Buena |
  | Daño adicional | Pendiente de calibrar |
  | Habilidad nueva | No desbloqueada |

</box>

---

# 21:20 — ¡¡¡THE GAMER — RESULTADOS DE ENTRENAMIENTO!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">ENTRENAMIENTO ARCANO COMPLETADO</text>
  | Habilidad | Progreso de sesión |
  |---|---:|
  | Shuriken Arcano II | +7 pp |
  | Shuriken Eólico | +6 pp |
  | Misiles Arcanos ×4 | +9 pp |
  | Espiral de Maná III | +8 pp |
  | Anillo Impulsor II | +5 pp |
  | Refuerzo Corporal II | +4 pp |
  | Sincronización de lanza | Práctica acreditada |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP ordinaria obtenida</text><text color="#6EE7B7">+270</text></row>
  <row justify="between"><text color="#CBD5E1">Nueva habilidad</text><text color="#FFFFFF">Prototipo, pendiente</text></row>
  <row justify="between"><text color="#CBD5E1">Pociones consumidas</text><text color="#FFFFFF">0</text></row>
  <row justify="between"><text color="#CBD5E1">Estado de maná</text><text color="#FFFFFF">Reducido, suficiente para regresar</text></row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡HACE TIEMPO QUE NO ENTRENÁBAMOS TANTAS MAGIAS JUNTAS!!!

**THE GAMER:** Has trabajado precisión, control, eficiencia y sincronización. El mayor beneficio será poder utilizar tus técnicas de manera más flexible durante los combates reales.

---

## ¡¡¡Y LLEGA OTRO MENSAJE DE LA PARTY!!!

*¡TIN!*

**P1 — Gareth**

**Gareth:** Take, terminamos las actividades previstas de esta tarde.

**Take:** ¡¡¡EXCELENTE, PAPI!!! ¿Cómo están todos?

**Gareth:** Megan completó sus prácticas con las botas nuevas. Rhys está trabajando la sanación y Ana ha progresado con Paso de Marea.

**Megan:** ¡¡¡MIS BOTAS FUNCIONAN MUY BIEN, TAKE!!!

**Take:** ¡¡¡ME ALEGRA, MAMI!!!

**Ana:** ¡¡¡Y YO CONSEGUÍ MANTENERME MÁS TIEMPO SOBRE EL AGUA!!!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO QUIERO ESCUCHAR!!!

**THE GAMER:** Las recompensas personales comprobadas se registrarán en sus paneles. No se adjudican nuevos niveles sin alcanzar los umbrales correspondientes.

---

# 21:35 — ¡¡¡ESTADO ACTUALIZADO!!!

<box border radius="xl" padding={3} gap={3}>
  **TAKE — NIVEL 46**

  | Parámetro | Estado |
  |---|---:|
  | EXP anterior | 1.983/6.050 |
  | Entrenamiento mágico | +270 |
  | **EXP actual** | **2.253/6.050** |
  | Fuerza | 52 |
  | Percepción | 60 |
  | Lanza | Horizonte B+ · ATQ 22 |
  | Nuevas cartas | Rada y Sabina |
  | Dinero | 118.409 C |
  | Sellos gacha | 13 |
  | Contrato C-021 | No aceptado |

</box>

Take guarda las cartas.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡YA ES TARDE!!!

**THE GAMER:** Conviene recuperar maná y descansar. Mañana podrás seguir investigando tu nueva técnica o preparar el contrato de la torre.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡Y NO OLVIDEMOS CONTESTARLE A RADA Y SABINA!!!

**THE GAMER:** Ambas respuestas quedan pendientes de redactar y enviar. No se duplicarán los sobres recibidos.

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Responder las cartas!",d:"Redactar mensajes diferentes para Rada y Sabina, manteniendo el tono de cada relación."},
    {n:"2",t:"¡Meditación nocturna y descanso!",d:"Practicar Meditación IV, recuperar maná y completar las misiones diarias pendientes que puedan acreditarse legítimamente."},
    {n:"3",t:"¡Auditar completamente la PARTY!",d:"Revisar los premios de Gareth, Megan, Rhys y Ana, incluidos sus avances diarios, semanales y mensuales."},
    {n:"4",t:"¡Seguir con la Estocada de Impulso Resonante!",d:"Entrenar el prototipo de manera controlada y buscar su desbloqueo oficial, sin forzar otra sesión peligrosa."},
    {n:"5",t:"¡Cartas, PARTY y descanso!",d:"Responder a Rada y Sabina, verificar las misiones de los compañeros, meditar y descansar antes de la próxima expedición C."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha recibido correspondencia de Rada y Sabina, entrenado seis habilidades de su arsenal mágico y desarrollado un prototipo de Estocada de Impulso Resonante. Su EXP ha aumentado por práctica y conserva suficientes recursos para regresar a descansar. Las dos cartas esperan respuesta».

<text color="secondary" size="xs">Partida detenida el 7 de Estival, Año 1, a las 21:35. Cernova. Take Nv. 46, EXP 2.253/6.050. Correspondencia recibida de Rada y Sabina, trece sellos intactos.</text>

---

**User:**

tenemos tiempo... es hora de practicar los misiles, 4 no son suficientes... ya tenemos bastante subida la volunta y la int, es hora de ver si podemos lanzar 8, y luego (1) y despues (2)

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXV · «¡¡¡CUATRO NO SON SUFICIENTES!!! El nacimiento de los Ocho Misiles Arcanos»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>7 de Estival · Año 1</badge>
  <badge>21:35</badge>
  <badge>Cernova</badge>
  <badge>Take · Nv. 46</badge>
</row>

## 21:35 — ¡¡¡SISTEMAAAA!!! ¡¡¡QUIERO OCHO MISILES!!!

Take contempla los cuatro blancos que acaba de destruir.

El campo de entrenamiento está casi vacío.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡CUATRO MISILES ARCANOS YA NO SON SUFICIENTES!!!

**THE GAMER:** Actualmente puedes controlar cuatro proyectiles simultáneos de forma estable.

**Take:** ¡¡¡PERO TENEMOS INTELIGENCIA SESENTA Y UNO, PERCEPCIÓN SESENTA Y VOLUNTAD CINCUENTA!!!

**THE GAMER:** Tus atributos permiten intentar una expansión de capacidad. Sin embargo, producir ocho proyectiles no equivale a controlarlos correctamente.

**Take:** ¡¡¡ENTONCES VAMOS A ENTRENAR HASTA CONSEGUIRLO!!!

**THE GAMER:** ¿Y después?

**Take:** ¡¡¡ESCRIBIREMOS A RADA Y SABINA!!! ¡¡¡Y FINALMENTE MEDITAREMOS Y DORMIREMOS!!!

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">SECUENCIA DE LA NOCHE</text>
  | Orden | Actividad |
  |---|---|
  | 1 | Evolución de Misiles Arcanos ×4 hacia ×8 |
  | 2 | Responder correspondencia de Rada y Sabina |
  | 3 | Meditación IV y descanso |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">INT</text><text color="#FFFFFF">61</text></row>
  <row justify="between"><text color="#CBD5E1">PER</text><text color="#FFFFFF">60</text></row>
  <row justify="between"><text color="#CBD5E1">VOL</text><text color="#FFFFFF">50</text></row>
  <row justify="between"><text color="#CBD5E1">Puntos libres</text><text color="#FFFFFF">0</text></row>
</box>

---

# 21:40 — ¡¡¡PRIMER EXPERIMENTO: SEIS PROYECTILES!!!

<AsyncImage query="epic fantasy anime manhwa young male arcane spear mage without glasses surrounded by six bright blue floating magic missiles nighttime stone training courtyard dynamic magical energy cinematic" aspectRatio="16:9"/>

Take cierra los ojos.

Cuatro esferas de maná aparecen alrededor de sus hombros.

*¡SHING! ¡SHING! ¡SHING! ¡SHING!*

**Take:** ¡¡¡AHORA DOS MÁS!!!

Una quinta esfera se forma junto a su mano izquierda.

La sexta aparece al otro lado.

*¡VMMMMMMMM!*

Las seis permanecen suspendidas.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡SEIS!!!

**THE GAMER:** Formación exitosa. Estabilidad todavía no demostrada.

Take apunta a seis blancos.

**Take:** ¡¡¡FUEGO!!!

*¡SHING! ¡SHING! ¡SHING! ¡SHING! ¡FSSSH! ¡PFFFT!*

Cuatro misiles impactan.

El quinto pasa cerca del objetivo.

El sexto se desintegra antes de llegar.

**QTE — Control simultáneo: B.**

**Take:** ¡¡¡MALDITA SEA!!! ¡¡¡PUEDO CREARLOS, PERO NO CONTROLARLOS!!!

**THE GAMER:** Estás repartiendo la concentración como si cada proyectil exigiera un control independiente.

**Take:** ¿¡¡¡Y SI UTILIZAMOS MACROS INTERNAS PARA ORGANIZARLOS EN GRUPOS?!!!

**THE GAMER:** Esa podría ser una solución.

---

## ¡¡¡EL DESCUBRIMIENTO: CONTROL POR ESCUADRAS!!!

Take dibuja ocho pequeños círculos en el suelo.

Los divide en dos grupos.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡EN LUGAR DE CONTROLAR OCHO MISILES DISTINTOS, CONTROLAREMOS DOS GRUPOS DE CUATRO!!!

**THE GAMER:** Propuesta de estructura: dos matrices de lanzamiento independientes, sincronizadas por un patrón maestro.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡LA INTELIGENCIA ORGANIZA, LA PERCEPCIÓN APUNTA Y LA VOLUNTAD MANTIENE EL CONTROL!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Investigación de magia multiblanco**

  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={3} gap={2}>
        <text weight="medium" textAlign="center">Matriz Alfa</text>
        <grid columns={2} gap={1}>
          {#each [1,2,3,4] as i}
            <grid-item>
              <box background="#254B84" theme="dark" radius="md" padding={2} align="center">
                <icon name="sparkles" color="#A8D8FF"/>
              </box>
            </grid-item>
          {/each}
        </grid>
        <caption textAlign="center">Misiles 1–4</caption>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={3} gap={2}>
        <text weight="medium" textAlign="center">Matriz Beta</text>
        <grid columns={2} gap={1}>
          {#each [5,6,7,8] as i}
            <grid-item>
              <box background="#254B84" theme="dark" radius="md" padding={2} align="center">
                <icon name="sparkles" color="#A8D8FF"/>
              </box>
            </grid-item>
          {/each}
        </grid>
        <caption textAlign="center">Misiles 5–8</caption>
      </box>
    </grid-item>
  </grid>
  **Principio técnico:** controlar dos patrones de cuatro proyectiles, con objetivos y tiempos de lanzamiento configurables.

  **Limitación:** las matrices siguen consumiendo maná y requieren atención. La agrupación no elimina el coste de mantener ocho proyectiles.
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO PUEDE FUNCIONAR!!!

---

# 22:00 — ¡¡¡SEGUNDO EXPERIMENTO: OCHO ESFERAS!!!

Take activa la Pulsera de Circulación Arcana B.

Respira profundamente.

*¡VMMMMMMMM!*

Cuatro misiles aparecen a su derecha.

Después otros cuatro a su izquierda.

<AsyncImage query="spectacular Korean fantasy manhwa anime male mage spear warrior without glasses surrounded by eight floating luminous azure blue magical missile orbs arranged in two symmetric groups of four, moonlit fantasy training grounds dramatic magical aura" aspectRatio="16:9"/>

**Take:** ¡¡¡UNO!!! ¡¡¡DOS!!! ¡¡¡TRES!!! ¡¡¡CUATRO!!!

La primera matriz se estabiliza.

**Take:** ¡¡¡CINCO!!! ¡¡¡SEIS!!! ¡¡¡SIETE!!! ¡¡¡OCHO!!!

*¡¡¡VMMMMMMMMMMMM!!!*

Ocho proyectiles giran alrededor de su cuerpo.

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡LOS OCHOOOOOOO!!!

**THE GAMER:** Ocho formaciones exitosas. Estabilidad temporal aceptable. Falta demostrar el lanzamiento.

Take señala ocho blancos diferentes.

**Take:** ¡¡¡MATRIZ ALFA, FUEGO!!!

*¡SHING! ¡SHING! ¡SHING! ¡SHING!*

Cuatro impactos.

**Take:** ¡¡¡MATRIZ BETA!!!

*¡SHING! ¡SHING! ¡FSSSH! ¡PFFFT!*

Dos impactos.

Uno falla.

El último pierde cohesión.

**QTE — Control de ocho: A.**

**THE GAMER:** Seis impactos de ocho. La segunda matriz pierde precisión cuando la primera descarga.

**Take:** ¡¡¡ENTONCES NECESITAMOS UN RETARDO MÍNIMO PARA REEQUILIBRAR EL MANÁ!!!

**THE GAMER:** Propuesta válida: secuencia escalonada de lanzamiento.

---

# 22:15 — ¡¡¡TERCER EXPERIMENTO: LA LLUVIA ARCANA!!!

Take decide realizar una última prueba completa.

No incrementará la potencia individual: necesita dominar el número de proyectiles antes de concentrarse en el daño.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡QUIERO OCHO MISILES, DOS MATRICES, CUATRO OBJETIVOS POR MATRIZ Y UNA DESCARGA CONTROLADA!!!

**THE GAMER:** Configuración aceptada.

*¡TIIIIIN!*

## ¡¡¡QTE DE EVOLUCIÓN MÁGICA!!!

<box border radius="xl" padding={3} gap={2}>
  | Etapa | Ejecución |
  |---|---|
  | Formación de Matriz Alfa | S |
  | Formación de Matriz Beta | A |
  | Estabilización de ocho proyectiles | S |
  | Designación de ocho objetivos | S |
  | Sincronización de descarga | A |
  | Corrección de trayectoria | S |
</box>

Take levanta ambas manos.

*¡¡¡SHIIIIIIIIING!!!*

Ocho esferas azules iluminan el patio.

**Take:** ¡¡¡MISILES ARCANOS!!! ¡¡¡DOBLE MATRIZ!!!

*¡¡¡FWOOSHHHH!!!*

Los primeros cuatro misiles salen disparados.

*¡BOOM! ¡BOOM! ¡BOOM! ¡BOOM!*

La segunda matriz cambia ligeramente de posición.

**Take:** ¡¡¡AHORA!!! ¡¡¡DESCARGA BETA!!!

*¡SHING! ¡SHING! ¡SHING! ¡SHING!*

¡Cuatro impactos más!

El último blanco se ilumina con la señal del cristal de entrenamiento.

*¡¡¡TIIIIIIIIIIIIIIIIIN!!!*

# ¡¡¡NUEVA EVOLUCIÓN DESBLOQUEADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — EVOLUCIÓN DE HABILIDAD</text>
  <title color="#FFFFFF" size="xl" textAlign="center">MISILES ARCANOS ×8</title>
  <text color="#6EE7B7" weight="medium" textAlign="center">Doble Matriz I · Desbloqueada</text>
  <AsyncImage query="fantasy RPG magical ability eight luminous blue arcane missiles orbiting around an intricate bright runic circle dark mystic background premium skill art" aspectRatio="16:9"/>
  | Propiedad | Resultado |
  |---|---|
  | Proyectiles máximos | **8** |
  | Matrices simultáneas | 2 |
  | Distribución | 1–8 objetivos |
  | Disparo secuencial | Disponible |
  | Disparo por matrices | Disponible |
  | Control independiente pleno | En desarrollo |
  | Coste de MP | 64 por descarga completa |
  | Requisito principal | INT, PER y VOL |
  | Progreso Doble Matriz I | 6 % |

  <divider color="#45536A"/>
  **Regla importante:** los ocho misiles no duplican gratuitamente la potencia por impacto. El coste total y la necesidad de concentración también aumentan.

  <text color="#CBD5E1" size="sm">La modalidad de ocho proyectiles está desbloqueada y puede utilizarse en combate. Todavía no ofrece precisión perfecta contra enemigos móviles ni permite mantener dos matrices sin ningún esfuerzo.</text>
</box>

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIIIIIII!!! ¡¡¡OCHO MISILES!!! ¡¡¡OCHOOOOOOOO!!!

**THE GAMER:** Felicidades, Take. Has convertido el antiguo patrón de cuatro proyectiles en una técnica de doble matriz.

**Take:** ¡¡¡Y ESTO NO TERMINA AQUÍ!!! ¡¡¡ALGÚN DÍA QUIERO DOCE, DIECISÉIS Y QUIZÁ MÁS!!!

**THE GAMER:** Será posible investigar nuevas expansiones, pero requerirán mayor capacidad de procesamiento, estabilidad y control de maná.

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ESO ES LO QUE QUERÍA ESCUCHAR!!!

---

## ¡Daño potencial de los ocho misiles!

**Take:** ¡¡¡SISTEMA!!! ¡¡¡¿CUÁNTO DAÑO PODEMOS HACER CON OCHO?!!!

**THE GAMER:** La calibración anterior de cuatro misiles produjo un total de 161 HP brutos. Si cada proyectil mantiene aproximadamente ese rendimiento, ocho impactos completos podrían superar los 300 HP.

<box border radius="lg" padding={3} gap={2}>
  **Estimación inicial — Misiles Arcanos ×8**

  | Configuración | Daño bruto |
  |---|---:|
  | 4 misiles, medición anterior | 161 HP |
  | 8 misiles, proyección proporcional | ≈322 HP |
  | Daño real contra monstruos | Depende de impactos y defensa |
  | Coste total de descarga | 64 MP |

  <caption>Los 322 HP son una proyección, no una medición confirmada. Deberá calibrarse la técnica en blancos reforzados y comprobarse su eficacia en combate real.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TRESCIENTOS VEINTIDÓS DE DAÑO POTENCIAL!!!

**THE GAMER:** Si los ocho impactan y conservan el daño esperado. Contra enemigos con armadura, cada misil puede sufrir reducción de daño.

**Take:** ¡¡¡ENTONCES LOS USAREMOS CUANDO EL ENEMIGO ESTÉ EXPUESTO!!!

---

## ¡¡¡RECOMPENSA DEL ENTRENAMIENTO!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  | Concepto | Resultado |
  |---|---:|
  | EXP anterior | 2.253 |
  | Investigación de doble matriz | +180 |
  | Desbloqueo y práctica exitosa | +240 |
  | **EXP actual** | **2.673/6.050** |
  | Doble Matriz I | 6 % |
  | Misiles Arcanos ×8 | Disponible |
  | Pociones gastadas | 0 |

</box>

---

# 22:35 — ¡¡¡AHORA LAS CARTAS!!!

Take abandona el campo de entrenamiento y regresa a La Vela de Abedul.

La posada está tranquila.

Encuentra una mesa apartada, solicita algo caliente para beber y coloca dos hojas de papel delante de él.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡PRIMERO VAMOS A RESPONDERLE A RADA!!!

## Carta para Rada Mirescu

Take escribe cuidadosamente, procurando no exagerar.

> *Estimada Rada:*
>
> *Me alegró mucho recibir tu carta. Me hizo sonreír imaginarte tratando con los aventureros que intentan cambiar los procedimientos del gremio. Estoy seguro de que ninguno tuvo éxito.*
>
> *Quería contarte que ya he alcanzado el Rango C y he comenzado a realizar misiones más difíciles. También sigo aprendiendo alquimia, encantamiento y otras profesiones.*
>
> *No te preocupes, estoy procurando ser cuidadoso. Incluso conseguí resolver una misión sin necesidad de combatir.*
>
> *Guardo buenos recuerdos de Vălgrad y espero tener ocasión de regresar. Me gustaría verte y contarte mis aventuras en persona.*
>
> *Gracias por acordarte de mí.*
>
> *Con cariño,*
>
> *Take.*

**Take:** ¡¡¡JAJAJA!!! ¡¡¡CREO QUE LE GUSTARÁ!!!

**THE GAMER:** Mantiene el tono respetuoso y cercano de vuestra correspondencia.

---

## ¡¡¡Y AHORA SABINA!!!

Take cambia de hoja.

Sonríe mientras recuerda sus encuentros en el casino.

> *Querida Sabina:*
>
> *¡Me alegró muchísimo recibir tu carta!*
>
> *¿Cómo iba a olvidarme de ti? Todavía recuerdo nuestras conversaciones y lo bien que lo pasamos aquella noche.*
>
> *Tengo muchas cosas que contarte. Ya soy aventurero de Rango C, he mejorado bastante mis habilidades y estoy aprendiendo nuevas magias. Hoy, por ejemplo, conseguí lanzar ocho misiles arcanos.*
>
> *Y sí, estoy descansando. Bueno... la mayoría de las noches. Sé que eso seguramente te hará sonreír.*
>
> *Cuando vuelva a Vălgrad, me encantaría que salgamos otra vez. Quiero pasar una noche agradable contigo, sin preocuparnos por misiones ni monstruos.*
>
> *Y respecto al torneo de póker... no creas que me he olvidado. Todavía quiero enseñarte cuánto he mejorado.*
>
> *Cuídate mucho, Sabina. Espero volver a verte.*
>
> *Con cariño,*
>
> *Take.*

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESA CARTA SÍ QUE ESTÁ BIEN!!!

**THE GAMER:** Ambas respuestas están listas.

Take prepara los sobres y los deposita en el buzón de salida de la posada, destinado al servicio de mensajería.

<box border radius="lg" padding={3} gap={2}>
  **Correspondencia saliente**

  | Destinataria | Estado |
  |---|---|
  | Rada Mirescu | Depositada para despacho |
  | Sabina | Depositada para despacho |
  | Destino | Vălgrad |
  | Entrega | Pendiente |
  | Respuestas recibidas | Conservadas en inventario |

  <caption>Las cartas aún no han llegado a sus destinatarias. Se registrará el envío con la siguiente recogida del mensajero.</caption>
</box>

---

# 23:10 — ¡¡¡MEDITACIÓN IV!!!

<AsyncImage query="peaceful fantasy anime young male adventurer without glasses meditating cross legged in a modest medieval inn room at night gentle blue mana aura candle on table spear resting against wall moonlight window" aspectRatio="16:9"/>

Take se acomoda junto a la ventana de su habitación.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡ESTA NOCHE HEMOS GASTADO BASTANTE MANÁ!!!

**THE GAMER:** Las pruebas de expansión han exigido más energía que una práctica convencional. Dispones de suficiente reserva para realizar una meditación controlada, pero no conviene continuar con descargas ofensivas.

**Take:** ¡¡¡ENTONCES A MEDITAR!!!

*¡VMMMM...!*

La energía comienza a circular.

Take observa mentalmente las dos matrices de cuatro misiles.

En lugar de proyectarlas, reproduce su estructura de forma interna y a muy baja intensidad.

**THE GAMER:** Estás utilizando la meditación para reforzar la memoria del patrón sin ejecutar un nuevo ataque.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ENTRENAMOS INCLUSO CUANDO DESCANSAMOS!!!

La circulación se estabiliza.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Meditación IV — Sesión nocturna**

  | Parámetro | Resultado |
  |---|---:|
  | Progreso anterior | 78 % |
  | Progreso obtenido | +5 pp |
  | **Progreso actual** | **83 %** |
  | MP | Recuperación parcial |
  | Doble Matriz I | Patrón reforzado, sin nueva subida |
  | Nuevos ataques ejecutados | 0 |

</box>

---

# 23:40 — ¡¡¡AUDITORÍA DE MISIONES DIARIAS!!!

Antes de dormir, Take abre su Quest Log.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡NO QUIERO QUE SE NOS PIERDAN LAS DIARIAS!!!

**THE GAMER:** Revisaré las actividades del 7 de Estival.

<box border radius="lg" padding={3} gap={2}>
  **Quest Log — Take**

  | Actividad registrada | Estado |
  |---|---|
  | Mejorar y calibrar la lanza | Completada |
  | Investigar una criatura C | Completada |
  | Resolver contrato C-017 | Completado |
  | Entrenar magia multiblanco | Completado |
  | Practicar Meditación IV | Completado |

  **Liquidación:** estas actividades ya han generado sus EXP de práctica y contratos. No se conceden premios diarios adicionales sin un objetivo y una recompensa personal confirmados previamente.

  **Mensual Herbolario Arcano:** permanece abierta; no se alteran sus contadores por el entrenamiento mágico.

</box>

**Take:** ¡¡¡PERFECTO!!! ¡¡¡QUE TODO QUEDE REGISTRADO!!!

---

# 23:50 — ¡¡¡BUENAS NOCHES, PAPIIII!!!

Take guarda la Lanza del Horizonte B+ junto a su cama.

El Anillo de Flujo de Maná permanece equipado.

Los brazales A descansan sobre una mesa.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡MAÑANA QUIERO PRACTICAR LOS OCHO MISILES CONTRA BLANCOS MÓVILES!!!

**THE GAMER:** También podrías estudiar su integración con tus técnicas de lanza y con los macros F2.

**Take:** ¡¡¡ESO!!! ¡¡¡Y DESPUÉS NOS ESPERA LA TORRE ABANDONADA!!!

Take cierra los ojos.

La posada queda en silencio.

*¡TIN!*

**GAMER'S BODY MAX — Descanso iniciado.**

---

# ¡¡¡ESTADO DE CIERRE!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" textAlign="center" weight="medium">THE GAMER — TAKE</text>
  <title color="#FFFFFF" size="xl" textAlign="center">NIVEL 46</title>
  <divider color="#45536A"/>
  | Parámetro | Estado |
  |---|---:|
  | EXP | **2.673/6.050** |
  | Fuerza | 52 |
  | Inteligencia | 61 |
  | Percepción | 60 |
  | Voluntad | 50 |
  | Lanza del Horizonte | B+ · ATQ 22 |
  | Brazales Acorazados | A |
  | **Misiles Arcanos** | **×8 desbloqueados** |
  | Doble Matriz I | 6 % |
  | Meditación IV | 83 % |
  | Dinero | 118.409 C |
  | Sellos gacha | 13 |
  | Correspondencia | 2 respuestas listas para despacho |
</box>

---

## ¿Qué hacemos mañana?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Entrenar Misiles Arcanos ×8!",d:"Mejorar Doble Matriz I, precisión contra blancos móviles y control de múltiples objetivos."},
    {n:"2",t:"¡Preparar la misión C-021!",d:"Investigar las luces de la torre abandonada, buscar información y preparar equipo para amenazas mágicas."},
    {n:"3",t:"¡Revisar la PARTY!",d:"Auditar diarias, semanales, mensuales, niveles, equipo y progreso autónomo de Gareth, Megan, Rhys y Ana."},
    {n:"4",t:"¡Investigar la evolución de la lanza A!",d:"Buscar acero superior, componentes de encantamiento y una mejora que aproveche Fuerza 52."},
    {n:"5",t:"¡Jornada integral del Lancero Arcano!",d:"Entrenar ocho misiles, revisar la PARTY, preparar la torre, estudiar la lanza A y mantener la meditación."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha desbloqueado Misiles Arcanos ×8 mediante Doble Matriz I, respondido las cartas de Rada y Sabina y completado su meditación nocturna. La siguiente etapa será perfeccionar la precisión y eficiencia de los ocho proyectiles».

<text color="secondary" size="xs">Partida detenida: 7 de Estival, Año 1, 23:50. La Vela de Abedul, Cernova. Take Nv. 46, EXP 2.673/6.050, Misiles Arcanos ×8, Doble Matriz I · 6 %, Meditación IV · 83 %, trece sellos intactos.</text>

---

**User:**

sistema, alguna vez podre lanzar un kamehameha?

---

**Assistant:**

# ⚡ THE GAMER — TAKE
<text color="secondary">7 de Estival, Año 1 · 23:50 · La Vela de Abedul</text>

Take está a punto de quedarse dormido cuando abre los ojos de golpe.

**Take:** ¡¡¡SISTEMAAAA!!!

*¡TIN!*

**THE GAMER:** ¿Sí, Take?

**Take:** ¡¡¡TENGO UNA PREGUNTA MUY IMPORTANTE!!!

**THE GAMER:** Te escucho.

**Take:** ¡¡¡¿ALGÚN DÍA PODRÉ LANZAR UN KAMEHAMEHA?!!!

...

...

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — ANÁLISIS DE HABILIDAD</text>
  <title color="#6EE7B7" size="2xl" textAlign="center">¡SÍ, ES POSIBLE!</title>
  <text color="#E2E8F0" textAlign="center">Desarrollar una técnica equivalente de concentración y descarga de energía mágica está dentro de tus posibilidades.</text>
</box>

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡LO SABÍA!!!

**THE GAMER:** Técnicamente no utilizarías ki, sino maná. Pero podrías conseguir un ataque de energía concentrada semejante a lo que imaginas.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO JUNTAR LAS MANOS Y DISPARAR UN RAYO ENORME!!!

**THE GAMER:** Posees varias habilidades que pueden servir de fundamento.

## ¡¡¡PROYECTO: CAÑÓN ARCANO!!!

<box gap={3}>
  <AsyncImage query="epic anime fantasy male mage adventurer with no glasses holding both hands together at hip charging enormous brilliant blue energy sphere preparing powerful magical beam attack dramatic fantasy battlefield blue aura cinematic" aspectRatio="16:9"/>
  <box border radius="xl" padding={3} gap={2}>
    | Habilidad existente | Aportación |
    |---|---|
    | Espiral de Maná III | Compresión y rotación energética |
    | Refuerzo Mágico | Resistencia durante la canalización |
    | Encantamiento IV | Comprensión de circuitos y estabilidad |
    | Pulsera Arcana B | Control fino de maná |
    | Anillo Épico de Flujo | Circulación estable |
    | INT 61 | Estructuración de la técnica |
    | VOL 50 | Mantenimiento de la concentración |
    | PER 60 | Dirección y precisión |

    **Tipo propuesto:** magia ofensiva de descarga continua.

    **Nombre provisional:** Cañón Arcano I.

    **Estado:** investigación desbloqueada, habilidad aún no aprendida.
  </box>
</box>

**THE GAMER:** La diferencia con tus Misiles Arcanos ×8 es que concentrarías mucha energía en una sola descarga, en lugar de dividirla en proyectiles.

**Take:** ¡¡¡Y CUANTO MÁS MANÁ META, MÁS POTENTE SERÁ!!!

**THE GAMER:** Hasta cierto límite. Si sobrepasas tu capacidad de canalización, perderás estabilidad, desperdiciarás MP o interrumpirás el ataque.

### ¡Etapas de desarrollo!

<box gap={2}>
  <list marker="number" connector="solid" gap={2}>
    <list-item>
      **Esfera Arcana Comprimida**

      Formar una esfera estable entre ambas manos.
    </list-item>
    <list-item>
      **Descarga Arcana Breve**

      Convertir la esfera en un haz de energía de corta duración.
    </list-item>
    <list-item>
      **Cañón Arcano I**

      Mantener un rayo dirigido y controlado durante una descarga completa.
    </list-item>
    <list-item>
      **Cañón Arcano II y superiores**

      Investigar mayor alcance, potencia, eficiencia y duración.
    </list-item>
  </list>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ENTONCES TAMBIÉN PODRÍAMOS CREAR UNA VERSIÓN CON VIENTO!!!

**THE GAMER:** Posiblemente. Pero primero deberías dominar la versión de maná puro. Después podrías estudiar afinidades y variantes.

**Take:** ¡¡¡Y QUIERO QUE ALGÚN DÍA SEA TAN PODEROSO QUE PUEDA DERROTAR A UN JEFE DE UN SOLO DISPARO!!!

**THE GAMER:** Contra enemigos suficientemente vulnerables, podría convertirse en una técnica decisiva. No sería una victoria garantizada: necesitarías tiempo para cargarla, una gran reserva de maná y una oportunidad de disparo.

Take mira sus manos, emocionado.

**Take:** Jejeje...

Se incorpora lentamente de la cama.

Junta las palmas cerca de su cintura.

**Take:** Kaaaa...

*¡VMMMM!*

Una pequeña esfera azul comienza a formarse.

**THE GAMER:** Take.

**Take:** Meeee...

**THE GAMER:** Son las 23:55.

**Take:** Haaaa...

**THE GAMER:** Estás dentro de una habitación alquilada.

Take mira la pared frente a él.

...

La esfera desaparece inmediatamente.

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡TIENES RAZÓN, PAPIIII!!! ¡¡¡MAÑANA EN EL CAMPO DE ENTRENAMIENTO!!!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="scroll" color="secondary" size="lg"/>
    **Nueva investigación registrada**
  </row>
  **Proyecto: Cañón Arcano I**

  <row justify="between">
    <text color="secondary">Progreso</text>
    **0 %**
  </row>
  <row justify="between">
    <text color="secondary">Requisito inicial</text>
    **Esfera comprimida estable**
  </row>
  <row justify="between">
    <text color="secondary">Práctica programada</text>
    **8 de Estival**
  </row>
</box>

**THE GAMER:** «Sí, Take. Si continúas desarrollando el control de maná, podrás crear tu propia técnica de rayo energético. Y quizá, algún día, desarrollar una versión mucho más poderosa».

**Take:** ¡¡¡PAPIIII!!! ¡¡¡VOY A CONVERTIRME EN UN LANCERO ARCANO QUE TAMBIÉN DISPARA UN KAMEHAMEHA!!!

---

**¿Qué quieres priorizar mañana?**

<box gap={2}>
  {#each [
    ["1","¡¡¡ENTRENAR EL CAÑÓN ARCANO!!!","Comenzar por compresión de maná, QTE y una primera descarga controlada."],
    ["2","¡¡¡CAÑÓN ARCANO + OCHO MISILES!!!","Entrenar ambas habilidades y estudiar cómo combinarlas."],
    ["3","¡¡¡TODO EL ARSENAL!!!","Cañón Arcano, Misiles ×8, Espiral de Maná y evolución hacia nuevas técnicas."]
  ] as o}
    <pressable key={o[0]} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o[0])}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center"><title size="lg">{o[0]}</title></box>
        <box flex="1" gap={1}>
          **{o[1]}**
          <text color="secondary" size="sm">{o[2]}</text>
        </box>
        <icon name="chevron-right"/>
      </row>
    </pressable>
  {/each}
</box>

<text color="secondary" size="xs">Escena detenida: 7 de Estival, Año 1, 23:55. Take Nv. 46, EXP 2.673/6.050. Proyecto Cañón Arcano I registrado. Descanso nocturno aún pendiente de completar.</text>

---

**User:**

por la mañana (3) en la tarde debemos seguir con la mensual la hemos descuidado.....

---

**Assistant:**

Seguiremos el 8 de Estival: por la mañana entrenaremos el arsenal completo, incluyendo el Cañón Arcano y los ocho misiles. Por la tarde retomaremos la mensual Herbolario Arcano, revisando sus objetivos y lo que falta para cobrarla sin duplicar avances.

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXVI · «¡¡¡EL NACIMIENTO DEL CAÑÓN ARCANO!!! Y el regreso del Herbolario»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>8 de Estival · Año 1</badge>
  <badge>06:30</badge>
  <badge>La Vela de Abedul · Cernova</badge>
  <badge>Take · Nivel 46</badge>
</row>

## 06:30 — ¡¡¡SISTEMAAAA!!! ¡¡¡HOY TENEMOS MUCHO QUE HACER!!!

*¡TIIIIIN!*

Los ojos de Take se abren.

**GAMER'S BODY MAX — Descanso completado.**

**HP y MP recuperados al máximo.**

Take se incorpora y realiza algunos estiramientos.

**Take:** ¡¡¡BUENOS DÍAS, PAPIIII!!!

**THE GAMER:** Buenos días, Take.

**Take:** ¡¡¡POR LA MAÑANA VAMOS A ENTRENAR TODO NUESTRO ARSENAL ARCANO!!!

**THE GAMER:** ¿Y después?

**Take:** ¡¡¡POR LA TARDE RECUPERAREMOS NUESTRA MISIÓN MENSUAL!!! ¡¡¡LA HEMOS DESCUIDADO DEMASIADO!!!

**THE GAMER:** La misión Herbolario Arcano sigue abierta. Hay varios objetivos que puedes avanzar sin necesidad de combatir.

**Take:** ¡¡¡ENTONCES HOY VAMOS A PONERNOS SERIOS!!!

---

# ¡¡¡QUEST LOG — MISIÓN MENSUAL!!!

Antes de salir, Take abre el panel de misiones.

*¡TIN!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="sprout" color="#86EFAC" size="xl"/>
    <box flex="1" gap={1}>
      <text color="#F1C978" weight="medium">MISIÓN MENSUAL ACTIVA</text>
      <title color="#FFFFFF" size="lg">HERBOLARIO ARCANO</title>
    </box>
  </row>
  <text color="#CBD5E1" size="sm">Último estado consolidado antes de las actividades de hoy.</text>
  {@body const goals=[{n:"Especies botánicas identificadas",v:8,m:12},{n:"Pruebas de Paladar Alquímico",v:20,m:20},{n:"Plantas recolectadas",v:100,m:100},{n:"Sesiones de cultivo",v:4,m:10},{n:"Nuevos usos botánicos",v:0,m:3}]}
  {#each goals as g}
    <box gap={1} key={g.n}>
      <row align="center" justify="between">
        <text color="#FFFFFF" size="sm">{g.n}</text>
        <text color={g.v===g.m?"#86EFAC":"#E5E7EB"} weight="medium" tabularNums>{g.v}/{g.m}</text>
      </row>
      <box height="7px" background="#374151" radius="full" clip>
        <box height="100%" width={`${g.v/g.m*100}%`} background={g.v===g.m?"#35A775":"#CB9B52"}/>
      </box>
    </box>
  {/each}
  <divider color="#45536A"/>
  <text color="#FFFFFF" weight="medium">Objetivos pendientes</text>
  <text color="#CBD5E1" size="sm">Identificar cuatro especies nuevas, completar seis sesiones de cultivo y demostrar tres usos botánicos nuevos.</text>
  <text color="#CBD5E1" size="xs">No se vuelven a contar las plantas ni las pruebas de Paladar ya completadas. El último registro consolidado se usa como base hasta verificar nuevos hitos.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TENEMOS DOS OBJETIVOS COMPLETADOS Y TRES QUE NOS FALTAN!!!

**THE GAMER:** Exactamente.

**Take:** ¡¡¡ENTONCES ESTA TARDE BUSCAREMOS ESPECIES NUEVAS, CULTIVAREMOS Y EXPERIMENTAREMOS EN ALQUIMIA!!!

**THE GAMER:** Las tres actividades pueden complementarse.

**Take:** ¡¡¡Y NO OLVIDEMOS LA MENSUAL DE LOS DEMÁS!!! ¡¡¡ELLOS TAMBIÉN DEBEN AVANZAR EN SUS PROPIAS MISIONES!!!

**THE GAMER:** Sus paneles seguirán activos de manera independiente.

---

# 07:30 — ¡¡¡ENTRENAMIENTO INTEGRAL DE MAGIA!!!

<AsyncImage query="epic fantasy anime magic training courtyard early morning young adult male spear mage without eyeglasses surrounded by eight blue glowing arcane projectiles and swirling magic circle, magical target dummies" aspectRatio="16:9"/>

Take llega al campo de entrenamiento.

El encargado le asigna una sección reforzada para prácticas de magia.

**Take:** Buenos días. Quisiera utilizar el área de blancos mágicos, por favor.

**Encargado:** Está disponible. No dirijas ataques fuera de las barreras.

**Take:** Entendido. Muchas gracias.

Cuando se queda frente a los objetivos:

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡F2 COMPLETO!!! ¡¡¡HOY QUIERO ENTRENAR SHURIKENS, ESPIRAL, OCHO MISILES Y NUESTRO NUEVO CAÑÓN ARCANO!!!

**THE GAMER:** Prioridad: control, eficiencia y evolución de habilidades. No será necesario disparar continuamente a máxima potencia.

---

## 07:40 — ¡¡¡MISILES ARCANOS ×8!!!

Take forma la primera matriz.

*¡SHING! SHING! SHING! SHING!*

Después la segunda.

*¡SHING! SHING! SHING! SHING!*

Ocho esferas flotan alrededor de su cuerpo.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA QUEREMOS QUE SE MUEVAN SINCRONIZADAS!!!

**THE GAMER:** Activando blancos móviles.

Los objetivos se desplazan en diferentes direcciones.

**Take:** ¡¡¡MATRIZ ALFA, DISPARA!!!

*¡FSSSH!*

Cuatro impactos.

**Take:** ¡¡¡MATRIZ BETA!!!

*¡FSSSH!*

Tres impactos. El último misil roza el borde del blanco.

**QTE: A.**

Take repite la secuencia, modificando ligeramente el tiempo entre ambas descargas.

Esta vez...

*¡¡¡BOOM! BOOM! BOOM! BOOM! BOOM! BOOM! BOOM! BOOM!!!*

Ocho impactos.

**QTE: S.**

*¡TIN!*

| Habilidad | Antes | Después |
|---|---:|---:|
| Doble Matriz I | 6 % | **19 %** |
| Proyectiles simultáneos | 8 | 8 |
| Blancos móviles acertados, mejor serie | — | 8/8 |

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA TENEMOS MÁS CONTROL!!!

**THE GAMER:** Sí. Todavía necesitas practicar contra movimientos imprevisibles de enemigos reales.

---

# 08:15 — ¡¡¡SHURIKEN DOBLE Y ESPIRAL DE MANÁ!!!

Take decide practicar sus otros ataques antes de intentar el Cañón Arcano.

Concentra un Shuriken Arcano en cada mano.

*¡SHIIIIING!*

Después canaliza viento alrededor de uno de los proyectiles.

El Sistema advierte que ambas técnicas mantienen estructuras diferentes.

**THE GAMER:** Puedes coordinar sus lanzamientos, pero no fusionarlas automáticamente en una habilidad nueva.

**Take:** ¡¡¡ENTONCES LANZAREMOS UNO DESPUÉS DEL OTRO!!!

*¡FWOOSH! ¡FSSSH!*

Ambos alcanzan sus blancos.

**QTE: S.**

A continuación practica Espiral de Maná III, concentrándose en mantener un núcleo pequeño y estable.

*¡VMMMMMM!*

La circulación mejora.

| Práctica | Resultado |
|---|---|
| Shuriken Arcano II | +5 pp de progreso |
| Shuriken Eólico | +4 pp |
| Espiral de Maná III | +7 pp |
| Coordinación bilateral | Mejorada |
| Nueva técnica ofensiva | Ninguna todavía |

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA SÍ VIENE LO BUENO!!!

---

# 09:00 — ¡¡¡KAAAAA... MEEEEEE...!!!

<AsyncImage query="cinematic anime fantasy arcane mage adventurer charging a concentrated luminous blue energy sphere between cupped hands by waist inside magical fortified training arena with strong bright mana aura dramatic lighting" aspectRatio="16:9"/>

Take se coloca frente al blanco mágico más resistente.

Separa ligeramente las piernas.

Lleva ambas manos hacia su cintura.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡CAÑÓN ARCANO!!!

*¡TIN!*

**THE GAMER:** Primera etapa: esfera de maná comprimida.

**Take:** ¡¡¡KAAAAAAA...!!!

Una pequeña esfera azul aparece entre sus palmas.

**THE GAMER:** Mantén una circulación uniforme.

**Take:** ¡¡¡MEEEEEE...!!!

La esfera crece.

La energía empieza a vibrar.

**THE GAMER:** La compresión está aumentando demasiado deprisa.

*¡VMMMM... PFFFT!*

La esfera se desintegra sin causar daños.

**Take:** ¡¡¡NOOOOOO!!! ¡¡¡JAJAJA!!!

**THE GAMER:** Primera prueba fallida. Intentaste aumentar la potencia antes de estabilizar la forma.

**Take:** ¡¡¡ENTONCES OTRA VEZ!!!

---

## ¡¡¡QTE — COMPRESIÓN DE MANÁ!!!

<box border radius="lg" padding={3} gap={2}>
  | Etapa | Resultado |
  |---|---|
  | Formación de esfera | S |
  | Compresión inicial | A |
  | Estabilización | S |
  | Orientación hacia blanco | A |
  | Liberación controlada | Pendiente |

</box>

Take repite el ejercicio.

Esta vez mantiene la esfera más pequeña.

*¡VMMMMMMMM!*

La superficie se vuelve uniforme.

**THE GAMER:** Compresión estable.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA QUEREMOS CONVERTIRLA EN UN RAYO!!!

**THE GAMER:** Reduce la potencia. Primero necesitamos demostrar una descarga breve.

Take apunta hacia el blanco.

Extiende ligeramente los brazos.

**Take:** ¡¡¡HAAAAAAAAAAA!!!

*¡¡¡FWWWWOOOOOOSH!!!*

Un haz azul atraviesa el aire.

Dura apenas un instante.

Impacta contra la barrera del objetivo.

*¡¡¡THUUUUM!!!*

...

Silencio.

Take observa sus manos.

**Take:** ...

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡ACABAMOS DE DISPARAR UN RAYO!!!

*¡¡¡TIIIIIIIIIIIIIN!!!*

## ¡¡¡NUEVA HABILIDAD APRENDIDA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — EVOLUCIÓN ARCANA</text>
  <title color="#FFFFFF" size="xl" textAlign="center">DESCARGA ARCANA I</title>
  <AsyncImage query="epic anime fantasy azure magical concentrated short beam firing from both hands of a mage in controlled training range, striking a reinforced magic target, dramatic blue light original fantasy skill art" aspectRatio="16:9"/>
  <row justify="between"><text color="#CBD5E1">Rama</text><text color="#FFFFFF">Cañón Arcano</text></row>
  <row justify="between"><text color="#CBD5E1">Habilidad</text><text color="#6EE7B7">Desbloqueada</text></row>
  <row justify="between"><text color="#CBD5E1">Progreso</text><text color="#FFFFFF">8 %</text></row>
  <row justify="between"><text color="#CBD5E1">Coste inicial</text><text color="#FFFFFF">35 MP</text></row>
  <row justify="between"><text color="#CBD5E1">Daño bruto medido</text><text color="#FFFFFF">76 HP</text></row>
  <row justify="between"><text color="#CBD5E1">Duración</text><text color="#FFFFFF">Descarga breve</text></row>
  <row justify="between"><text color="#CBD5E1">Cañón continuo</text><text color="#FFFFFF">Todavía no desbloqueado</text></row>
</box>

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡YA TENEMOS NUESTRO PRIMER RAYO!!!

**THE GAMER:** Es una descarga corta. Para convertirla en un Cañón Arcano sostenido tendrás que desarrollar estabilidad y resistencia durante la emisión.

**Take:** ¡¡¡ENTONCES SEGUIREMOS ENTRENANDO!!!

---

# 10:15 — ¡¡¡SEGUNDO ENTRENAMIENTO DEL CAÑÓN!!!

Take vuelve a concentrar maná.

Esta vez consigue mantener la esfera sin demasiada dificultad.

Apunta hacia el objetivo.

*¡¡¡FWOOSH!!!*

La descarga se prolonga ligeramente más que la primera.

Pero la circulación comienza a desestabilizarse.

**THE GAMER:** Reduce la intensidad.

Take obedece.

El rayo desaparece.

**QTE — Control: A.**

**Take:** ¡¡¡UF!!! ¡¡¡SE SIENTE MUCHO MÁS DIFÍCIL QUE LANZAR MISILES!!!

**THE GAMER:** Porque necesitas mantener un flujo continuo y estable, no solamente formar y liberar proyectiles.

*¡TIN!*

**Descarga Arcana I: 8 % → 17 %.**

**Investigación Cañón Arcano:** primera etapa completada; segunda etapa en desarrollo.

---

# 11:00 — ¡¡¡CIERRE DEL ENTRENAMIENTO MATUTINO!!!

<box border radius="xl" padding={3} gap={3}>
  **Resumen de entrenamiento**

  | Habilidad | Resultado |
  |---|---|
  | Misiles Arcanos ×8 | Control mejorado |
  | Doble Matriz I | 19 % |
  | Shuriken Arcano II | +5 pp |
  | Shuriken Eólico | +4 pp |
  | Espiral de Maná III | +7 pp |
  | Descarga Arcana I | **17 %** |
  | Cañón Arcano continuo | En investigación |

  <divider color="subtle"/>
  | EXP obtenida | Cantidad |
  |---|---:|
  | Entrenamiento de ocho misiles | +150 |
  | Prácticas de Shuriken y Espiral | +90 |
  | Primera Descarga Arcana | +240 |
  | Segundo ensayo | +90 |
  | **Total matutino** | **+570** |

  <row justify="between"><text color="secondary">EXP Take</text>**3.243/6.050**</row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡CASI TRES MIL DOSCIENTOS CINCUENTA DE EXPERIENCIA!!!

**THE GAMER:** Y has aprendido una nueva técnica ofensiva sin consumir materiales raros.

**Take:** ¡¡¡PERO AHORA TENEMOS QUE CAMBIAR DE ACTIVIDAD!!!

**THE GAMER:** Herbolario Arcano.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡LA TARDE ES PARA NUESTRA MENSUAL!!!

---

# 12:15 — ¡¡¡HERBOLARIO ARCANO, ALLÁ VAMOS!!!

Take regresa a La Vela de Abedul para almorzar.

Ana está sentada junto a una ventana, revisando algunas hojas recogidas durante su expedición.

**Take:** ¡¡¡ANITAAAA!!! ¡¡¡MAMI, TENGO UNA MISIÓN IMPORTANTE!!!

**Ana:** ¿Qué sucede?

**Take:** ¡¡¡QUIERO QUE ME AYUDES CON ALQUIMIA Y BOTÁNICA ESTA TARDE!!!

**Ana:** ¡Me encantaría! Pero primero tengo que terminar una de mis prácticas.

**Take:** ¡¡¡PERFECTO!!! ¡¡¡TERMINA TUS MISIONES, QUE NO QUIERO INTERRUMPIR TU PROGRESO!!!

**Ana:** ¿Después podemos revisar plantas juntos?

**Take:** ¡¡¡POR SUPUESTO!!!

**THE GAMER:** Ana mantendrá sus recompensas individuales. Participar en una investigación contigo también puede generar experiencia por su propia contribución.

---

# 13:00 — ¡¡¡PRIMER OBJETIVO: NUEVAS ESPECIES!!!

<AsyncImage query="fantasy forest botanical exploration sunlit stream bank intricate wild medicinal plants purple bell flowers silver spotted leaves mossy stones naturalist anime fantasy illustration" aspectRatio="16:9"/>

Take se dirige a una zona de ribera cercana a los terrenos de cultivo.

**Take:** ¡¡¡F4 + F1 + T1!!! ¡¡¡BUSQUEMOS PLANTAS QUE TODAVÍA NO ESTÉN EN NUESTRO CATÁLOGO!!!

El Sistema analiza el entorno.

Detecta varias plantas conocidas.

Take las descarta del objetivo mensual: volver a observar una especie registrada no la convierte en una nueva.

Unos minutos después descubre una pequeña planta con hojas plateadas.

*¡TIN!*

**Observe VII — Especie no registrada.**

## ¡¡¡DESCUBRIMIENTO BOTÁNICO!!!

<row align="start" gap={3}>
  <AsyncImage query="fantasy medicinal plant silver veined green leaves tiny pale blue flowers growing by stream stones detailed botanical specimen illustration" aspectRatio="3:4" maxWidth="138px"/>
  <box flex="1" gap={2}>
    **Lunaria de Ribera**

    <text color="secondary" size="sm">Planta de hojas verdosas con nervaduras plateadas y flores pequeñas de color azul pálido. Identificación confirmada mediante observación de hojas, flores y raíz expuesta.</text>
    <badge color="success">Nueva especie 9/12</badge>
  </box>
</row>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡NUEVE DE DOCE!!!

Continúa por la ribera.

Más adelante encuentra una segunda planta con pequeñas flores color ámbar.

<row align="start" gap={3}>
  <AsyncImage query="fantasy alpine botanical herb low dark green leaves tiny glowing amber golden flowers growing among rocks natural history botanical specimen illustration" aspectRatio="3:4" maxWidth="138px"/>
  <box flex="1" gap={2}>
    **Campanilla de Ámbar**

    <text color="secondary" size="sm">Hierba de porte bajo, hojas estrechas y flores acampanadas de tonalidad ámbar. No coincide con las especies identificadas anteriormente.</text>
    <badge color="success">Nueva especie 10/12</badge>
  </box>
</row>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡NOS FALTAN SOLAMENTE DOS!!!

---

# 14:30 — ¡¡¡SEGUNDO OBJETIVO: CULTIVO!!!

Take se dirige al área de cultivo experimental donde conserva sus registros botánicos.

Revisa el sustrato, el drenaje y el estado de las plantas.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡HOY VAMOS A HACER DOS SESIONES DE TRABAJO DIFERENTES!!!

**THE GAMER:** Para que cuenten por separado deberán tener objetivos y resultados verificables, no dividir artificialmente una sola actividad.

**Take:** ¡¡¡ENTENDIDO!!!

### Sesión de cultivo A — Mantenimiento

Take retira hojas secas, corrige un pequeño problema de drenaje y elimina maleza competidora sin dañar las plantas.

**QTE de cultivo: A.**

*¡TIN!*

**Sesión 5/10 completada.**

### Sesión de cultivo B — Propagación

Con ayuda de Ana, prepara un recipiente para ensayar la propagación de la Lunaria de Ribera.

Utilizan una muestra pequeña y conservan el resto del ejemplar estudiado.

Ana controla el aporte de agua con Magia de Agua II.

**Ana:** ¿Así está bien?

**Take:** ¡¡¡EXCELENTE, MAMI!!! ¡¡¡PERO QUE NO SE ENCHARQUE!!!

**Ana:** ¡Entendido!

**QTE de preparación del sustrato: S.**

*¡TIN!*

**Sesión 6/10 completada.**

<box border radius="lg" padding={3} gap={2}>
  **Cultivo — Registro**

  | Sesión | Actividad | Estado |
  |---|---|---|
  | 5 | Mantenimiento y drenaje | Completada |
  | 6 | Preparación de propagación | Completada |
  | 7–10 | Pendientes | Sin cobrar |

  **Progreso mensual:** 4/10 → **6/10**.

  <caption>Preparar una propagación cuenta como trabajo de cultivo, no como crecimiento exitoso de una nueva planta. Su establecimiento se verificará en días posteriores.</caption>
</box>

---

# 16:00 — ¡¡¡TERCER OBJETIVO: DESCUBRIR UN NUEVO USO BOTÁNICO!!!

<AsyncImage query="anime fantasy alchemy laboratory research table small glass vials botanical leaves amber flowers silver veined plants mortar pestle crystal testing apparatus blue magical light cozy medieval workshop" aspectRatio="16:9"/>

Take y Ana entran al pequeño laboratorio.

**Take:** ¡¡¡MAMI!!! ¡¡¡TENEMOS QUE DESCUBRIR TRES USOS BOTÁNICOS NUEVOS PARA LA MENSUAL!!!

**Ana:** ¿No basta con preparar pociones que ya conocemos?

**Take:** ¡¡¡NO!!! ¡¡¡TIENEN QUE SER APLICACIONES NUEVAS Y DEMOSTRADAS!!!

**THE GAMER:** Correcto. Una hipótesis no constituye un descubrimiento validado.

Take empieza estudiando la Lunaria de Ribera.

Prepara un extracto diluido para una prueba de conservación de muestras vegetales, sin administrarlo a ninguna persona.

La primera mezcla pierde estabilidad.

**QTE de alquimia: B.**

**Take:** ¡¡¡NO HA FUNCIONADO!!!

Ana examina el recipiente.

**Ana:** ¿Y si cambiamos la cantidad de agua?

Take modifica las proporciones y repite la preparación.

*¡VMMMM...!*

El extracto permanece homogéneo durante la prueba.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTA VEZ SÍ!!!

**THE GAMER:** La mezcla presenta una mejora de estabilidad en la conservación temporal del material vegetal ensayado. Todavía no se ha demostrado que funcione como medicamento ni como conservante universal.

Take realiza una segunda comprobación con una muestra de control.

El resultado vuelve a ser favorable.

*¡¡¡TIIIIIN!!!*

## ¡¡¡NUEVO USO BOTÁNICO VALIDADO!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">HERBOLARIO ARCANO — DESCUBRIMIENTO</text>
  <title color="#FFFFFF" size="lg" textAlign="center">Extracto estabilizador de Lunaria</title>
  <divider color="#45536A"/>
  | Propiedad | Resultado |
  |---|---|
  | Planta principal | Lunaria de Ribera |
  | Aplicación | Estabilización temporal de muestras vegetales |
  | Prueba inicial | Fallida |
  | Pruebas ajustadas | Favorables |
  | Uso medicinal | No demostrado |
  | Receta comercial | No certificada |
  | **Avance mensual** | **1/3** |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PRIMER USO NUEVO!!!

**Ana:** ¡Y todavía tenemos que estudiar las flores ámbar!

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡PERO NO VAMOS A INVENTARLE PROPIEDADES SIN COMPROBARLAS!!!

---

# 17:15 — ¡¡¡POR FIN ESTAMOS RECUPERANDO LA MENSUAL!!!

Take se sienta junto a Ana para revisar las anotaciones.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TENÍAMOS ESTA MISIÓN CASI ABANDONADA!!!

**THE GAMER:** Hoy has avanzado en los tres objetivos que faltaban.

**Take:** ¡¡¡Y MAÑANA QUIERO SEGUIR!!! ¡¡¡NO VAMOS A DEJARLA OTRA VEZ!!!

*¡TIN!*

## ¡Quest Log actualizado!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium">MISIÓN MENSUAL — HERBOLARIO ARCANO</text>
  {@body const gs=[{n:"Especies identificadas",v:10,m:12,from:"8/12"},{n:"Pruebas de Paladar",v:20,m:20,from:"20/20"},{n:"Plantas recolectadas",v:100,m:100,from:"100/100"},{n:"Sesiones de cultivo",v:6,m:10,from:"4/10"},{n:"Usos botánicos nuevos",v:1,m:3,from:"0/3"}]}
  {#each gs as g}
    <box key={g.n} gap={1}>
      <row align="center" justify="between">
        <text color="#FFFFFF" size="sm">{g.n}</text>
        <row align="center" gap={2}>
          <text color="#9CA3AF" size="xs">{g.from}</text>
          <text color={g.v===g.m?"#86EFAC":"#F1C978"} weight="medium" tabularNums>{g.v}/{g.m}</text>
        </row>
      </row>
      <box background="#374151" height="8px" radius="full" clip>
        <box background={g.v===g.m?"#34A374":"#C99B52"} height="100%" width={`${g.v/g.m*100}%`}/>
      </box>
    </box>
  {/each}
  <divider color="#45536A"/>
  <text color="#FFFFFF" weight="medium">Lo que todavía falta</text>
  <text color="#CBD5E1" size="sm">Dos especies nuevas, cuatro sesiones válidas de cultivo y dos aplicaciones botánicas demostradas.</text>
  <row align="center" justify="between">
    <text color="#CBD5E1">Recompensa mensual</text>
    <text color="#FFFFFF" weight="medium">Pendiente</text>
  </row>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡DIEZ ESPECIES!!! ¡¡¡SEIS SESIONES!!! ¡¡¡Y UN USO NUEVO!!!

**THE GAMER:** La mensual todavía no está completa. Pero ya puedes planificar el trabajo restante sin repetir actividades innecesarias.

---

## ¡¡¡EXP DE LA TARDE!!!

<box border radius="lg" padding={3} gap={2}>
  | Actividad | EXP Take |
  |---|---:|
  | Identificación de dos especies | +120 |
  | Dos sesiones de cultivo | +80 |
  | Investigación y validación botánica | +150 |
  | Práctica adicional de Alquimia | +60 |
  | **Total de la tarde** | **+410** |
  <divider color="subtle"/>
  <row justify="between">
    **EXP actual de Take**
    <title size="lg" color="success">3.653/6.050</title>
  </row>
  <row justify="between"><text color="secondary">Alquimia VI</text>**59 % → 64 %**</row>
  <row justify="between"><text color="secondary">Nivel</text>**46**</row>
</box>

---

## ¡¡¡Y LA PARTY NO SE HA QUEDADO QUIETA!!!

*¡TIN!*

**P1 — Informe de Gareth**

**Gareth:** Take, terminamos nuestros primeros entrenamientos del día.

**Take:** ¡¡¡EXCELENTE, PAPI!!!

**Megan:** ¡¡¡YO ESTOY PRACTICANDO DISPAROS CON VIENTO!!!

**Rhys:** Continúo perfeccionando mis proyectiles luminosos.

**Ana:** ¡Y yo he aprendido bastante contigo esta tarde!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO QUE TODOS SIGAMOS CRECIENDO!!!

<box border radius="lg" padding={3} gap={2}>
  **PARTY — 8 de Estival**

  | Integrante | Nivel | Actividad principal |
  |---|---:|---|
  | Gareth | 26 | Defensa y Guardia Pulsante |
  | Megan | 25 | Arquería y Salto Eólico |
  | Rhys | 24 | Magia luminosa y sanación |
  | Ana | 22 | Magia de Agua y botánica |

  **Misiones personales:** siguen activas. Las recompensas de hoy se mantienen separadas de las de Take; los importes de EXP de la PARTY todavía requieren cierre del Quest Log individual.

  <caption>No se generan subidas de nivel ni premios automáticos por actividades que aún no se hayan liquidado.</caption>
</box>

---

# 17:30 — ¡¡¡SISTEMAAAA!!! ¡YA TENEMOS UN PLAN!

Take guarda su cuaderno botánico.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡MAÑANA QUIERO COMPLETAR LAS DOS ESPECIES QUE NOS FALTAN!!!

**THE GAMER:** Podrías buscar en ambientes que todavía no hayas explorado y verificar las muestras de calidad desconocida que conservas.

**Take:** ¡¡¡Y DESPUÉS CUATRO SESIONES DE CULTIVO Y DOS USOS NUEVOS!!!

**THE GAMER:** Las sesiones deberán representar trabajo real y los usos requerirán comprobaciones. No es necesario terminarlos todos en un solo día.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PERO PODEMOS INTENTARLO!!!

Ana cierra su libreta.

**Ana:** Take, ¿puedo seguir ayudándote con los experimentos?

**Take:** ¡¡¡POR SUPUESTO, MAMI!!! ¡¡¡Y TÚ TAMBIÉN GANARÁS EXPERIENCIA POR TU TRABAJO!!!

**Ana:** ¡¡¡TRATO HECHO!!!

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Buscar las dos especies que faltan!",d:"Explorar un nuevo entorno botánico, utilizar F1 + T1 + F4 y avanzar de 10/12 a 12/12."},
    {n:"2",t:"¡Investigar dos usos botánicos nuevos!",d:"Estudiar Campanilla de Ámbar y otros ingredientes para intentar completar el objetivo 1/3 → 3/3."},
    {n:"3",t:"¡Continuar las sesiones de cultivo!",d:"Trabajar en propagación, mantenimiento y seguimiento del huerto hasta alcanzar las diez sesiones válidas."},
    {n:"4",t:"¡Auditar las misiones de toda la PARTY!",d:"Liquidar sus diarias demostradas y revisar el progreso semanal y mensual de Gareth, Megan, Rhys y Ana."},
    {n:"5",t:"¡OPERACIÓN HERBOLARIO ARCANO!",d:"Combinar búsqueda de especies, cultivo, investigación alquímica y seguimiento de la PARTY para intentar terminar la mensual sin descuidar el resto."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha dedicado la mañana al entrenamiento mágico, desbloqueado Descarga Arcana I y avanzado Doble Matriz I. Durante la tarde retomó Herbolario Arcano, identificó dos especies nuevas, completó dos sesiones de cultivo y validó una aplicación botánica. La misión mensual permanece activa, pero está más cerca de completarse».

<text color="secondary" size="xs">Partida detenida: 8 de Estival, Año 1, 17:30. Take Nv. 46, EXP 3.653/6.050. Descarga Arcana I · 17 %, Doble Matriz I · 19 %, Alquimia VI · 64 %. Herbolario Arcano: 10/12 especies, 6/10 sesiones, 1/3 usos. Trece sellos gacha intactos.</text>

---

**User:**

1 2  PERO ANTEs.... solo eh estado preparadon pociones de MP y HP, ..... ( en baldursgate habia pociones hasta para hablar con animales varaias, en skyrim tmb... ( el maldito exploit para subir rapido que nunca aplicamos&#x20;

1. **Crea la primera poción:** Acércate al laboratorio de alquimia y combina *pez aleta larga* + *montón de sal* para crear una **Poción de Reforzar Restauración**. [[1](https://www.reddit.com/r/skyrim/comments/zlwxxk/here_is_how_to_do_the_potion_glitch/?tl=es-419)]
2. **Sal del menú:** Cierra la interfaz de la mesa de alquimia. [[1](https://www.youtube.com/watch?v=0IDux8vIERQ)]
3. **Quítate el equipo:** Entra a tu inventario y **desequípate** las 4 (o 5) piezas de ropa con *Reforzar alquimia*. [[1](https://www.youtube.com/watch?v=0IDux8vIERQ), [2](https://www.reddit.com/r/skyrim/comments/zlwxxk/here_is_how_to_do_the_potion_glitch/?tl=es-419)]
4. **Bebe la poción:** Toma la poción de Reforzar Restauración que acabas de crear. [[1](https://www.youtube.com/watch?v=0IDux8vIERQ), [2](https://www.reddit.com/r/skyrim/comments/zlwxxk/here_is_how_to_do_the_potion_glitch/?tl=es-419)]
5. **Vuelve a equiparte:** Inmediatamente después de beberla, **vuelve a equiparte** el set de ropa de Reforzar alquimia. [[1](https://www.youtube.com/watch?v=0IDux8vIERQ), [2](https://www.reddit.com/r/skyrim/comments/zlwxxk/here_is_how_to_do_the_potion_glitch/?tl=es-419)]
6. **Repite el ciclo:** Regresa a la mesa de alquimia y vuelve a hacer otra Poción de Reforzar Restauración. Notarás que el porcentaje de efecto de tu equipo y de la nueva poción es mucho mayor que el anterior. [[1](https://www.youtube.com/watch?v=0Qnmjp7J52U), [2](https://www.reddit.com/r/skyrim/comments/zlwxxk/here_is_how_to_do_the_potion_glitch/?tl=es-419), [3](https://www.youtube.com/shorts/KRnSkkVwJdg), [4](https://www.youtube.com/watch?v=0IDux8vIERQ)]
7. **Detente a tiempo:** Repite los pasos del 2 al 6 varias veces. **¡Advertencia!** No exageres ni repitas el bucle demasiadas veces; si los números suben demasiado (billones o trillones), el juego se romperá y pasará a **números negativos**, haciendo que tus pociones te maten o dejen de funcionar.

) en muchos juegos alquimia es para POCIONES k te dan velocidad fuerza etc, exploisivo ETC.... NECESITAMOS COMPRARN UN LIBRO DE POCIONES MEDIAS Y AVANZADAS=

---

**Assistant:**

Primero iremos a buscar un manual de alquimia intermedia y avanzada, y revisaremos por qué Take ha explotado tan poco las pociones de atributos, resistencia, percepción y otras utilidades. También examinaremos si su sistema permite algún ciclo de potenciación parecido al de Skyrim, sin asumir que funciona igual. Después seguiremos con las dos especies y los dos usos botánicos pendientes.

---

**Assistant:**

# ⚗️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXVII · «¡¡¡EL EMPERADOR DE LOS ALAMBIQUES DESPIERTA!!! Los secretos de la alquimia avanzada»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>8 de Estival · Año 1</badge>
  <badge>17:30</badge>
  <badge>Cernova</badge>
  <badge>Take · Nv. 46 · Rango C</badge>
</row>

## 17:30 — ¡¡¡SISTEMAAAA!!! ¡¡¡HEMOS ESTADO DESPERDICIANDO LA ALQUIMIA!!!

Take contempla sus frascos de HP y MP.

De repente, golpea suavemente la mesa.

**Take:** ¡¡¡PAPIIII!!!

*¡TIN!*

**THE GAMER:** ¿Sí, Take?

**Take:** ¡¡¡SOMOS ALQUIMISTAS DE NIVEL SEIS Y CASI SIEMPRE FABRICAMOS POCIONES DE VIDA Y MANÁ!!!

**THE GAMER:** Has dedicado buena parte de tu aprendizaje a la restauración y comercialización de pociones.

**Take:** ¡¡¡PERO EN LOS RPG EXISTEN POCIONES DE FUERZA, VELOCIDAD, RESISTENCIA, INVISIBILIDAD, PERCEPCIÓN Y HASTA PARA HABLAR CON ANIMALES!!!

**THE GAMER:** Esas ramas podrían existir en este mundo, aunque necesitan fórmulas y conocimientos específicos.

**Take:** ¡¡¡Y TODAVÍA NO HEMOS INVESTIGADO LAS POCIONES EXPLOSIVAS!!!

**THE GAMER:** Las preparaciones alquímicas ofensivas constituyen otra especialidad.

**Take:** ¡¡¡ENTONCES NOS VAMOS A COMPRAR LIBROS!!! ¡¡¡NO QUIERO SEGUIR SIENDO UN ALQUIMISTA QUE SOLAMENTE FABRICA POCIONES ROJAS Y AZULES!!!

*¡¡¡TIIIIIN!!!*

**THE GAMER — Objetivo establecido: ampliar el repertorio alquímico mediante manuales intermedios y avanzados.**

---

# 17:45 — ¡La librería alquímica de Cernova!

<AsyncImage query="medieval fantasy alchemist bookstore wooden shelves ancient leather bound grimoires alchemy potion recipe books glass bottles brass lamps cozy magical shop fantasy anime environment" aspectRatio="16:9"/>

Take visita una librería especializada cercana al distrito de artesanos.

Una mujer mayor examina unas notas detrás del mostrador.

**Take:** Buenas tardes, señora. Estoy buscando manuales de alquimia intermedia y avanzada.

**Librera:** ¿Qué especialidad te interesa?

**Take:** Restauración, potenciación física, resistencia, magia, percepción y transformaciones alquímicas. Quisiera ampliar mis conocimientos.

**Librera:** Eso es un repertorio bastante amplio. ¿Cuál es tu experiencia?

**Take:** Trabajo principalmente con pociones de HP y MP. He elaborado preparaciones de calidad elevada y quiero aprender otras ramas.

La librera lo observa con más interés.

**Librera:** Entonces no necesitas otro recetario de principiantes. Tengo varios textos que podrían servirte.

Coloca cuatro volúmenes sobre la mesa.

## ¡¡¡CATÁLOGO DE MANUALES!!!

<box gap={3}>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG old green leather bound potion recipe book brass embossing herbal alchemy symbol isolated item art" aspectRatio="3:4" maxWidth="108px"/>
    <box flex="1" gap={1}>
      **Compendio de Alquimia Intermedia**

      Recetas de vigor, resistencia, agilidad, sentidos y recuperación.

      <text color="secondary" size="sm">Contiene fórmulas básicas e intermedias, técnicas de conservación y criterios de compatibilidad.</text>
      **480 C**
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG advanced dark burgundy alchemy grimoire with golden complex alchemical transmutation circle embossed cover premium magic book item concept" aspectRatio="3:4" maxWidth="108px"/>
    <box flex="1" gap={1}>
      **Tratado de Elixires y Catalizadores Avanzados**

      Potenciaciones, duración de efectos, estabilizadores y preparados especializados.

      <text color="secondary" size="sm">Requiere dominio práctico de alquimia y materias primas de calidad suficiente.</text>
      **1.250 C**
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG blue leather tome with silver animal silhouettes and botanical runes nature magic alchemy book isolated" aspectRatio="3:4" maxWidth="108px"/>
    <box flex="1" gap={1}>
      **Bestias, Sentidos y Afinidades Naturales**

      Preparaciones de olfato, visión nocturna, percepción y afinidad con criaturas.

      <text color="secondary" size="sm">El capítulo de comunicación animal describe una fórmula experimental compleja, no una habilidad garantizada.</text>
      **790 C**
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG black red leather book copper clasps flame symbol alchemical reagents battle alchemy grimoire item concept" aspectRatio="3:4" maxWidth="108px"/>
    <box flex="1" gap={1}>
      **Principios de Alquimia de Combate**

      Frascos de humo, compuestos de señalización, adhesivos y preparados ofensivos regulados.

      <text color="secondary" size="sm">Su estudio permite clasificar aplicaciones; las formulaciones peligrosas requieren instalaciones y supervisión adecuadas.</text>
      **950 C**
    </box>
  </row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡LOS QUIERO TODOS!!!

**THE GAMER:** Tienes suficiente dinero. Conviene comprobar si contienen conocimientos que no posees.

**Take:** ¡¡¡F1 + T1!!! ¡¡¡TASACIÓN DE LOS CUATRO!!!

*¡TIN!*

La inspección confirma que los cuatro libros cubren áreas distintas. No son copias de los textos que Take ya tiene.

**Take:** ¡¡¡LOS COMPRAMOS!!!

La librera prepara una factura.

---

## ¡¡¡COMPRA COMPLETADA!!!

<box border radius="xl" padding={3} gap={3}>
  **Inventario — Adquisición de conocimientos**

  | Manual | Precio |
  |---|---:|
  | Alquimia Intermedia | 480 C |
  | Elixires Avanzados | 1.250 C |
  | Afinidades Naturales | 790 C |
  | Alquimia de Combate | 950 C |
  | **Total** | **3.470 C** |
  <divider color="subtle"/>
  <row justify="between"><text color="secondary">Saldo anterior</text>**118.409 C**</row>
  <row justify="between"><text color="secondary">Compra</text>**−3.470 C**</row>
  <row justify="between"><text weight="medium">Dinero restante</text><title size="lg" color="success">114.939 C</title></row>
</box>

**Librera:** Ten cuidado con el tratado avanzado. Saber leer una receta no equivale a dominarla.

**Take:** Lo tendré presente, señora. Muchas gracias.

---

# 18:15 — ¡¡¡THE GAMER, ABRE EL ÁRBOL COMPLETO DE ALQUIMIA!!!

Take regresa al laboratorio y coloca los cuatro libros sobre la mesa.

**Take:** ¡¡¡F3 + F1 + TASACIÓN!!! ¡¡¡QUIERO SABER CUÁNTAS CLASES DE POCIONES PODEMOS INVESTIGAR!!!

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium">ALQUIMIA VI — CATÁLOGO AMPLIADO</text>
  <title color="#FFFFFF" size="xl">Nuevas ramas disponibles para estudiar</title>
  | Rama | Ejemplos | Estado |
  |---|---|---|
  | Restauración | HP, MP, recuperación | Dominio previo |
  | Potenciación física | Fuerza, agilidad, vigor | Recetas disponibles |
  | Resistencia | Frío, calor, impactos, venenos | Recetas disponibles |
  | Sentidos | Visión nocturna, percepción | Recetas disponibles |
  | Concentración | Control de maná, estabilidad | Recetas disponibles |
  | Sigilo | Reducción de presencia y olor | Estudio avanzado |
  | Afinidad natural | Comunicación animal limitada | Investigación |
  | Alquimia ofensiva | Humo, adhesivos, compuestos de combate | Estudio supervisado |
  | Elixires superiores | Efectos especializados y combinados | Investigación avanzada |
  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">Desbloquear un catálogo no crea automáticamente las pociones ni sus ingredientes. Cada fórmula exige estudio, fabricación y pruebas para determinar potencia, duración y efectos secundarios.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA SÍ TENEMOS UNA ALQUIMIA DIGNA DE UN RPG!!!

---

## ¡¡¡Y AHORA EL EXPLOIT DE SKYRIM!!!

Take abre el tratado avanzado y sonríe.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡TENGO UNA IDEA!!!

**THE GAMER:** ¿Cuál?

**Take:** ¡En Skyrim existía un truco con pociones de Reforzar Restauración! Te quitabas el equipo de alquimia, bebías la poción, te lo volvías a equipar y repetías el proceso. ¡¡¡LOS BONOS CRECÍAN COMO LOCOS!!!

**THE GAMER:** Conozco el comportamiento que describes.

**Take:** ¡¡¡¿Y SI AQUÍ HACEMOS ALGO PARECIDO?!!!

*¡TIN!*

## ¡Análisis de compatibilidad del exploit!

<box border radius="lg" padding={3} gap={2}>
  | Mecánica | Evaluación |
  |---|---|
  | Pociones de potenciación | Posibles |
  | Equipo que mejora alquimia | Posible |
  | Combinación de bonos | Posible, si son compatibles |
  | Reequipar para multiplicar efectos | No demostrado |
  | Escalado infinito | No establecido |
  | Desbordamiento de atributos | No es una fuente de poder válida |
  | Investigación de sinergias | Disponible |

</box>

**THE GAMER:** El exploit de Skyrim depende de cómo ese juego recalcula las bonificaciones de restauración y equipo. Este mundo no utiliza necesariamente el mismo sistema.

**Take:** ¡¡¡ENTONCES NO ES UN NO DEFINITIVO!!!

**THE GAMER:** Puedes investigar sinergias entre pociones, encantamientos y equipamiento. Pero no asumir que desequipar y volver a equipar una pieza multiplicará sus propiedades.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡PUES INVESTIGAREMOS LA POTENCIACIÓN ALQUÍMICA EN SERIO!!!

**THE GAMER:** Eso podría abrir una rama particularmente útil: elixires que mejoren temporalmente la calidad de ciertas operaciones alquímicas, con límites de compatibilidad, duración y consumo.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUIERO QUE ALGÚN DÍA PODAMOS FABRICAR POCIONES DE FUERZA PARA GARETH, AGILIDAD PARA MEGAN, CONCENTRACIÓN PARA RHYS Y CONTROL MÁGICO PARA ANITA!!!

**THE GAMER:** Es un programa de investigación coherente con sus especialidades.

---

# 18:45 — ¡¡¡AHORA SÍ, NUESTRA MISIÓN MENSUAL!!!

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡LIBROS COMPRADOS!!! ¡Ahora retomemos las opciones uno y dos!

**THE GAMER:** Objetivos: encontrar dos especies nuevas y validar dos usos botánicos.

**Take:** ¡¡¡QUIERO TERMINAR ESA PARTE DE LA MENSUAL HOY!!!

---

## ¡Primero: dos especies desconocidas!

Como empieza a oscurecer, Take decide no internarse en un bosque nuevo.

Visita el pequeño invernadero de estudio de una boticaria local, donde puede examinar especímenes procedentes de diferentes zonas.

La boticaria le permite estudiar sus muestras con la condición de no retirarlas ni dañarlas.

<AsyncImage query="fantasy alchemist greenhouse at dusk wooden plant shelves unusual medicinal herbs small bioluminescent blue mushrooms white flowers and glass roof warm lamps botanical exploration anime illustration" aspectRatio="16:9"/>

**Take:** Buenas noches, señora. Estoy ampliando mi registro botánico. ¿Me permitiría estudiar especies que todavía no conozco?

**Boticaria:** Puedes examinarlas. Si necesitas muestras tendrás que solicitarlas primero.

**Take:** Entendido. Muchas gracias.

Take activa F1 + T1 + Registro Botánico.

Observa dos especímenes especialmente interesantes.

<box gap={3}>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy botanical specimen moss with small cobalt blue droplets at leaf tips under glass greenhouse close up fantasy natural history illustration" aspectRatio="3:4" maxWidth="132px"/>
    <box flex="1" gap={1}>
      **Musgo de Rocío Azul**

      Pequeño musgo de tonos azul verdosos, con estructuras que retienen humedad.

      **Identificación:** mediante observación de hojas y estructuras reproductivas, comparadas con el catálogo.

      <text color="success" weight="medium">Especie nueva 11/12</text>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy herbal plant tiny purple star shaped flowers narrow silver leaves growing in clay pot detailed fantasy botanical natural history illustration" aspectRatio="3:4" maxWidth="132px"/>
    <box flex="1" gap={1}>
      **Estrella de Violeta**

      Hierba de hojas estrechas y flores moradas con forma estrellada, utilizada por algunos boticarios como materia prima de estudio.

      **Identificación:** confirmada al contrastar flor, hoja y tallo.

      <text color="success" weight="medium">Especie nueva 12/12</text>
    </box>
  </row>
</box>

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" textAlign="center" weight="medium">HERBOLARIO ARCANO</text>
  <title color="#6EE7B7" size="xl" textAlign="center">¡12/12 ESPECIES!</title>
  <text color="#FFFFFF" textAlign="center">Objetivo botánico completado</text>
</box>

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡DOCE DE DOCE!!!

**THE GAMER:** Has completado el objetivo de identificación. No es necesario recolectar las plantas del invernadero ni volver a cobrar las especies anteriores.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡AHORA VAMOS POR LOS USOS NUEVOS!!!

---

# 19:35 — ¡¡¡ALQUIMIA VI + LOS MANUALES NUEVOS!!!

Take regresa al laboratorio con una pequeña muestra de Campanilla de Ámbar, recolectada anteriormente.

También tiene una cantidad de extracto estabilizador de Lunaria, fabricado durante el ensayo de la tarde.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡VEAMOS SI PODEMOS DESCUBRIR ALGO DIFERENTE A HP Y MP!!!

Abre el *Compendio de Alquimia Intermedia*.

Encuentra un capítulo dedicado a preparados de percepción y concentración.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO ES JUSTAMENTE LO QUE NECESITÁBAMOS!!!

**THE GAMER:** Podemos realizar una investigación con la Campanilla de Ámbar. Sin embargo, no tenemos suficientes pruebas para afirmar que produzca un aumento de Percepción.

**Take:** ¡¡¡ENTONCES PRIMERO VAMOS A ESTUDIARLA!!!

---

## ¡Ensayo I — Campanilla de Ámbar!

Take prepara un extracto diluido y compara su comportamiento durante la canalización de maná.

La primera prueba no muestra resultados útiles.

**QTE: B.**

Modifica la técnica de filtrado y repite el ensayo.

**QTE: A.**

El extracto presenta una respuesta estable bajo iluminación mágica.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡REACCIONA CON LA LUZ!!!

**THE GAMER:** La muestra puede servir como indicador visual de cambios en la intensidad de un campo mágico dentro del intervalo probado.

**Take:** ¡¡¡¿COMO UN REACTIVO DE LABORATORIO?!!!

**THE GAMER:** Exactamente. No es una poción de percepción, pero sí una aplicación nueva comprobable.

Take realiza una tercera prueba con un campo de intensidad diferente.

El líquido cambia nuevamente de tonalidad.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Nuevo uso botánico validado**

  **Indicador de Campo Mágico de Campanilla**

  | Propiedad | Resultado |
  |---|---|
  | Ingrediente | Campanilla de Ámbar |
  | Uso | Indicador visual de variación mágica |
  | Pruebas favorables | 2 |
  | Aumento de Percepción | No demostrado |
  | Preparado ingerible | No |
  | Avance mensual | **2/3** |

</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡DOS DE TRES!!!

---

# 20:30 — ¡¡¡TERCER USO BOTÁNICO: UNA APLICACIÓN PARA CULTIVO!!!

Take estudia el extracto de Lunaria de Ribera.

Ya demostró que permite estabilizar temporalmente ciertas muestras vegetales.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡QUIERO INTENTAR ALGO DISTINTO!!! ¡¡¡¿Y SI LO UTILIZAMOS COMO UN SOPORTE PARA CONSERVAR HUMEDAD EN UN CULTIVO?!!!

**THE GAMER:** Esa sería una aplicación diferente, pero necesitará una prueba comparativa.

Take solicita dos recipientes de ensayo a la boticaria.

En uno coloca sustrato común.

En el otro utiliza una pequeña cantidad del preparado junto con un medio vegetal de retención.

Ambos reciben la misma cantidad de agua.

Una hora después compara la pérdida superficial de humedad.

El segundo recipiente conserva mejor la humedad en las condiciones del ensayo.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡PARECE QUE FUNCIONA!!!

**THE GAMER:** Una diferencia inicial no es suficiente. Repite la comprobación.

Take repite el ensayo con nuevas cantidades y el mismo procedimiento.

La mejora vuelve a observarse, aunque no tan pronunciada.

*¡TIN!*

**QTE de investigación: S.**

<box border radius="lg" padding={3} gap={2}>
  **Nuevo uso botánico validado — Aplicación experimental**

  **Medio de Retención de Lunaria**

  | Propiedad | Resultado |
  |---|---|
  | Planta | Lunaria de Ribera |
  | Uso | Retención temporal de humedad en sustrato experimental |
  | Ensayos favorables | 2 |
  | Crecimiento acelerado | No demostrado |
  | Seguridad para todos los cultivos | Pendiente |
  | Avance mensual | **3/3** |

  <caption>La nueva aplicación se distingue de la conservación de muestras vegetales ya registrada: se ha probado sobre sustrato de cultivo, pero sus efectos sobre germinación y crecimiento requieren seguimiento prolongado.</caption>
</box>

*¡¡¡TIIIIIIIIIIIIIN!!!*

## ¡¡¡TERCER OBJETIVO BOTÁNICO COMPLETADO!!!

**Take:** ¡¡¡PAPIIIIIIII!!! ¡¡¡TRES DE TRES!!!

**THE GAMER:** Has completado el requisito de nuevas aplicaciones botánicas.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ENTONCES YA SOLO NOS FALTA CULTIVAR!!!

---

# 21:30 — ¡¡¡HERBOLARIO ARCANO ESTÁ CASI TERMINADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">MISIÓN MENSUAL — HERBOLARIO ARCANO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">¡4 DE 5 OBJETIVOS COMPLETOS!</title>
  {@body const goals=[{n:"Especies identificadas",v:12,m:12},{n:"Pruebas de Paladar",v:20,m:20},{n:"Plantas recolectadas",v:100,m:100},{n:"Sesiones de cultivo",v:6,m:10},{n:"Usos botánicos nuevos",v:3,m:3}]}
  {#each goals as g}
    <box gap={1} key={g.n}>
      <row align="center" justify="between">
        <text color="#FFFFFF" size="sm">{g.n}</text>
        <text color={g.v===g.m?"#86EFAC":"#F1C978"} tabularNums weight="medium">{g.v}/{g.m}</text>
      </row>
      <box height="7px" background="#374151" radius="full" clip>
        <box height="100%" width={`${g.v/g.m*100}%`} background={g.v===g.m?"#36A876":"#CF9C4F"}/>
      </box>
    </box>
  {/each}
  <divider color="#45536A"/>
  <row justify="between">
    <text color="#CBD5E1">Objetivo pendiente</text>
    **4 sesiones de cultivo**
  </row>
  <row justify="between">
    <text color="#CBD5E1">Recompensa mensual</text>
    <text color="#FFFFFF">Sin cobrar</text>
  </row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA SÍ HEMOS AVANZADO!!!

**THE GAMER:** La mensual está cerca de completarse. No será necesario inventar sesiones de cultivo para terminarla esta noche.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡LAS HAREMOS BIEN EN LOS PRÓXIMOS DÍAS!!!

---

## ¡EXPERIENCIA Y CONTABILIDAD!

<box border radius="xl" padding={3} gap={3}>
  **Take — Registro del 8 de Estival**

  | Actividad | EXP |
  |---|---:|
  | EXP anterior | 3.653 |
  | Estudio de manuales | +90 |
  | Identificación de dos especies | +120 |
  | Investigación de dos usos | +240 |
  | **EXP actual** | **4.103/6.050** |
  <divider color="subtle"/>
  | Economía | Cobres |
  |---|---:|
  | Saldo anterior | 118.409 |
  | Compra de cuatro manuales | −3.470 |
  | **Saldo actual** | **114.939** |

  <row justify="between"><text color="secondary">Alquimia VI</text>**64 % → 69 %**</row>
  <row justify="between"><text color="secondary">Sellos gacha</text>**13 intactos**</row>
</box>

---

# ¡¡¡NUEVO OBJETIVO: EL ALQUIMISTA DE COMBATE!!!

Take observa los cuatro libros.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡AHORA QUIERO QUE LA ALQUIMIA SEA UNA DE NUESTRAS PRINCIPALES FUENTES DE PODER!!!

**THE GAMER:** Además de fabricar y vender pociones, puedes desarrollar preparados que complementen tus habilidades y las de la PARTY.

**Take:** ¡¡¡QUIERO POCIONES DE FUERZA, AGILIDAD, CONCENTRACIÓN Y RESISTENCIA!!! ¡¡¡Y EXPERIMENTAR CON POTENCIACIONES ALQUÍMICAS!!!

**THE GAMER:** Entonces conviene comenzar con recetas intermedias verificables y avanzar gradualmente hacia elixires superiores. También podremos investigar si existe algún efecto de sinergia entre equipo encantado y pociones, sin asumir que se acumula indefinidamente.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡Y QUIERO QUE ANA APRENDA CONMIGO!!!

**THE GAMER:** Ana podrá participar y obtener EXP por sus propias prácticas, según sus misiones y habilidades.

---

## ¿Qué hacemos a continuación?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Fabricar nuestras primeras pociones de atributos!",d:"Estudiar fórmulas de Fuerza, Agilidad, Concentración y Resistencia; preparar pequeños lotes y medir efectos."},
    {n:"2",t:"¡Investigar la potenciación alquímica!",d:"Estudiar combinaciones de elixires y equipamiento encantado para descubrir sinergias, límites y posibles ciclos de refuerzo."},
    {n:"3",t:"¡Completar las cuatro sesiones de cultivo!",d:"Planificar y ejecutar el trabajo restante para cerrar Herbolario Arcano, sin duplicar sesiones."},
    {n:"4",t:"¡Alquimia de combate y afinidad animal!",d:"Investigar humo, adhesivos de control, sentidos aumentados y el proyecto experimental de comunicación con animales."},
    {n:"5",t:"¡EL EMPERADOR DE LOS ALAMBIQUES!",d:"Combinar pociones de atributos, estudio de potenciaciones, colaboración con Ana y finalización progresiva de la mensual."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha comprado cuatro manuales de alquimia intermedia y avanzada, ampliado su catálogo de investigación, identificado las dos especies que faltaban y validado dos usos botánicos. Herbolario Arcano tiene cuatro objetivos completos de cinco. Solo quedan cuatro sesiones de cultivo, mientras se abre un nuevo camino de investigación de pociones de atributos y alquimia de combate».

<text color="secondary" size="xs">Partida detenida: 8 de Estival, Año 1, 21:30. Take Nv. 46, EXP 4.103/6.050, Alquimia VI · 69 %, dinero 114.939 C, trece sellos intactos. Herbolario Arcano: 12/12 especies, 20/20 pruebas, 100/100 plantas, 6/10 cultivos, 3/3 usos.</text>

---

**User:**

el dia de mañana me reunire con todos y vamos a ponernos a estudiar, ellos ya tienen alquimia a I, asi que estudiar conmigo les beneficiara en para k suban alquimia, por ahora vamos a entrenar el kamehameha los misiles de mana, todos mis habilidades magicas a meditar y a dormir.... mñanaa les esperar una sorpresa genial a los chicos (&#x20;

En la continuidad de Take, las habilidades y funciones dedicadas al **estudio y aprendizaje** funcionan de una manera muy particular: a diferencia de los videojuegos o manhwas clásicos donde el jugador "consume" un libro y aprende el hechizo instantáneamente, en *THE GAMER* **no existe la absorción mágica por clic**.

El proceso de estudio de Take es una cadena articulada entre **soporte cognitivo pasivo, interfaz analítica y habilidades activas de investigación y pedagogía**:

---

### **1. El motor cognitivo pasivo (La base mental)**

- **Gamer's Mind (Mente de Gamer) [MAX]:**     &#x20;
  - **Qué hace realmente:** Otorga concentración absoluta, suprime la fatiga mental, el aburrimiento, el estrés y la saturación cognitiva. Take puede pasar horas leyendo diagramas rúnicos densos o tratados de alquimia sin sufrir agotamiento cerebral ni perder el hilo de razonamiento.
- **Gamer's Growth:**     &#x20;
  - **Qué hace realmente:** Aplica un **multiplicador pasivo de ×2** a la velocidad con que suben los porcentajes de habilidad durante el estudio y la práctica deliberada, y **EXP ×3** al resolver objetivos de investigación. Reduce a la mitad el tiempo empírico necesario para dominar una técnica.

---

### **2. La función del Sistema: «ESTUDIAR» (Grimorios y Textos)**

Cuando Take abre un texto avanzado (como el *Grimorio de Viento Avanzado* de Edmund o manuales de botánica), se activa la función de interfaz **ESTUDIAR**:

- **Desglose modular automático:** Escanea el índice y organiza el contenido en áreas temáticas asimilables (ej. *circulación de doble flujo*, *estabilización de espirales*, etc.).
- **Detección de compatibilidad:** Cruza el contenido del texto con las habilidades que Take ya posee e indica con cuáles podría sinergizar (por ejemplo, relacionar espirales de viento con su *Espiral de Maná* o sus *Shurikens*).
- **La regla de oro del Sistema:** **No concede conjuros por abrir el libro.** El Sistema le exige comprender los diagramas paso a paso, practicar físicamente el canalizado de maná y superar pruebas de control (*QTE*). Si un diagrama es de rango superior a su comprensión, Take se pierde en las bifurcaciones y debe estudiarlo desde la base.

---

### **3. Las habilidades activas que intervienen en el estudio**

En los registros canónicos y en la Macro M1, el acto de estudiar articula tres habilidades activas:
```math
\boxed{\text{Observe VI} + \text{Tasación V} + \text{Estudiar I} \longrightarrow \text{Maestro III}}
```

1. **Observe&#x20;**&#x20;   &#x20;
   - Descompone visualmente las fórmulas, la caligrafía rúnica y el flujo de maná impregnado en las páginas, pergaminos o ingredientes. Permite "ver" la estructura interna de lo que se estudia.
2. **Tasación&#x20;**&#x20; &#x20;
   - Evalúa la veracidad, calidad pedagógica, antigüedad y estado del material de estudio, evitando perder tiempo con manuales fraudulentos o fórmulas adulteradas.
3. **Estudiar I (Aprendizaje Individual):**     &#x20;
   - Es la técnica base de ordenamiento intelectual: estructuración de apuntes, extracción de ideas clave, síntesis conceptual y diseño de tablas comparativas.
4. **Maestro&#x20;**
   - Aunque es una habilidad de enseñanza, influye directamente en la propia capacidad de estudio de Take: para poder enseñar algo, *Maestro* lo obliga a desglosar conceptos complejos en partes pedagógicas digeribles, acelerando su propia asimilación metódica.

---

### **4. Estudio Cooperativo y Enseñanza a la PARTY**

Cuando Take estudia en grupo (con Ana, Gareth, Megan y Rhys), el Sistema activa la vertiente colectiva:

- **Sinergia con Estudiar Asistido (Habilidad de Ana):**     &#x20;
  - Mientras Take explica conceptos o realiza demostraciones con *Maestro III*, la habilidad *Estudiar Asistido* de Ana le permite absorber la corrección técnica, interpretar las demostraciones y estabilizar su flujo de maná mucho más rápido que un aprendiz común.
- **Gamer's Party Growth I:**     &#x20;
  - Bonifica con un **25 %** de experiencia compartida y progreso acelerado a los compañeros que participen activamente en las sesiones de estudio teórico y práctico.

)

---

**Assistant:**

# ⚔️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXVIII · «¡¡¡EL MAESTRO ARCANO!!! Una última noche de entrenamiento antes de la gran sorpresa»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>8 de Estival · Año 1</badge>
  <badge>21:30</badge>
  <badge>La Vela de Abedul · Cernova</badge>
  <badge>Take · Nv. 46</badge>
</row>

## 21:30 — ¡¡¡SISTEMAAAA!!! ¡¡¡MAÑANA VAMOS A CONVERTIRNOS EN UNA PARTY DE ALQUIMISTAS!!!

Take contempla los cuatro manuales que acaba de comprar.

Sonríe.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA SÉ QUÉ HAREMOS MAÑANA!!!

*¡TIN!*

**THE GAMER:** ¿Qué estás planeando?

**Take:** ¡¡¡VOY A REUNIR A GARETH, MEGAN, RHYS Y ANA!!! ¡¡¡TODOS TIENEN ALQUIMIA I, ASÍ QUE VAMOS A ESTUDIAR JUNTOS!!!

**THE GAMER:** Una clase de alquimia intermedia adaptada a sus niveles individuales.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡Y UTILIZAREMOS MAESTRO III, ESTUDIAR I Y GAMER'S PARTY GROWTH!!!

**THE GAMER:** Una aclaración: tus compañeros recibirán experiencia por aprender, practicar y completar sus propios objetivos. La bonificación de PARTY no sustituirá esas recompensas.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESO ES JUSTAMENTE LO QUE QUIERO!!! ¡¡¡QUE TODOS CREZCAN!!!

Take abre su interfaz.

*¡¡¡TIIIIIN!!!*

## ¡¡¡MACRO M1 RESTAURADA Y AUDITADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — SISTEMA DE APRENDIZAJE</text>
  <title color="#FFFFFF" size="xl" textAlign="center">M1 — ESTUDIAR Y ENSEÑAR</title>
  <divider color="#45536A"/>
  | Componente | Función |
  |---|---|
  | Gamer's Mind MAX | Concentración y resistencia mental |
  | Gamer's Growth | ×2 progreso de habilidades |
  | Gamer's Growth | ×3 EXP de objetivos de investigación |
  | Observe VII | Análisis de diagramas y flujos |
  | Tasación V | Evaluación de materiales y fórmulas |
  | Estudiar I | Organización y síntesis |
  | Maestro III | Desglose pedagógico y enseñanza |
  | Estudiar Asistido — Ana | Apoyo al aprendizaje cooperativo |
  | PARTY Growth I | +25 % de EXP compartida elegible |

  <divider color="#45536A"/>
  <text color="#CBD5E1" size="sm">El progreso de habilidades ×2 corresponde al crecimiento de Take. Los compañeros obtienen sus propias mejoras por aprendizaje activo y la sinergia de enseñanza. No reciben automáticamente todos los multiplicadores personales de Take.</text>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTO ES LO QUE NOS FALTABA!!! ¡¡¡NO TENEMOS QUE ESTUDIAR COMO PERSONAS NORMALES SI TENEMOS UN SISTEMA DE APRENDIZAJE!!!

**THE GAMER:** La interfaz acelera tu aprendizaje, pero sigue exigiendo comprensión, demostración práctica y QTE.

**Take:** ¡¡¡MEJOR!!! ¡¡¡ASÍ NOS CONVERTIREMOS EN VERDADEROS MAESTROS!!!

---

## ¡¡¡MENSAJE A TODA LA PARTY!!!

**P1 — Comunicación grupal**

**Take:** ¡¡¡PAPIS, MAMIS!!! ¡¡¡MAÑANA TODOS CONMIGO A ESTUDIAR ALQUIMIA!!!

**Gareth:** ¿Todos?

**Take:** ¡¡¡TODOS!!! ¡¡¡COMPRÉ CUATRO MANUALES NUEVOS!!!

**Megan:** ¿Qué vamos a preparar?

**Take:** ¡¡¡POCIONES DE FUERZA, AGILIDAD, CONCENTRACIÓN Y RESISTENCIA!!!

**Rhys:** Eso podría servirnos bastante durante las misiones.

**Ana:** ¡¡¡TAKE!!! ¡¡¡QUIERO ESTUDIAR CONTIGO!!!

**Take:** ¡¡¡POR SUPUESTO, MAMI!!! ¡¡¡Y QUIERO QUE UTILICES ESTUDIAR ASISTIDO!!!

**Gareth:** ¿A qué hora?

**Take:** ¡¡¡A LAS NUEVE DE LA MAÑANA EN EL LABORATORIO!!!

**Megan:** ¿Y la sorpresa?

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ES UNA SORPRESA, MAMI!!!

**Ana:** ¡¡¡NO SEAS MALO!!! ¡¡¡DANOS UNA PISTA!!!

**Take:** ¡¡¡MAÑANA TODOS SALDRÁN SABIENDO ALGO NUEVO!!!

**Rhys:** Eso no aclara demasiado.

**Take:** ¡¡¡JAJAJAJA!!!

<box border radius="lg" padding={3} gap={2}>
  **Convocatoria — 9 de Estival**

  | Integrante | Alquimia | Confirmación |
  |---|---|---|
  | Gareth | I | Confirmado |
  | Megan | I | Confirmada |
  | Rhys | I | Confirmado |
  | Ana | I | Confirmada |
  | Take | VI · 69 % | Instructor |

  **Inicio:** 09:00.

  **Material de estudio:** cuatro manuales, apuntes, pequeñas muestras y equipamiento de laboratorio.

  <caption>Los aprendices no empezarán directamente con recetas avanzadas. Primero deberán comprender sus fundamentos y superar ejercicios apropiados para Alquimia I.</caption>
</box>

---

# 21:45 — ¡¡¡AHORA A ENTRENAR EL KAMEHAMEHA!!!

<AsyncImage query="fantasy anime arcane mage warrior young male without glasses practicing a bright blue focused energy beam from cupped hands at reinforced magical target during night inside protected training arena cinematic" aspectRatio="16:9"/>

Take regresa al patio de entrenamiento protegido.

El encargado nocturno lo reconoce.

**Encargado:** ¿Otra vez, muchacho?

**Take:** Buenas noches. Solo haré una sesión breve y controlada.

**Encargado:** Mientras respetes las barreras, adelante.

Take llega al centro del campo.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡F2 — ENTRENAMIENTO ARCANO COMPLETO!!!

**THE GAMER:** Tu prioridad es desarrollar Descarga Arcana I, Doble Matriz I y las técnicas de apoyo. Evitaremos agotar completamente el MP antes de regresar.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡EMPECEMOS!!!

---

## ¡¡¡PRIMERA PRÁCTICA: CAÑÓN ARCANO!!!

Take adopta una postura estable.

Lleva ambas manos hacia su costado.

*¡VMMMMMMMM!*

Una esfera de maná aparece entre sus palmas.

**Take:** Kaaaa...

La esfera se comprime.

**Take:** Meeee...

Su superficie comienza a rotar.

**THE GAMER:** Compresión estable. Ahora intenta mantener una descarga ligeramente más larga.

**Take:** Haaaa...

La esfera vibra.

**Take:** MEEEEEE...

*¡¡¡FWWWWOOOOOOSH!!!*

Un rayo azul sale disparado.

Golpea el blanco reforzado.

Take mantiene la descarga durante un breve intervalo.

Pero el flujo comienza a oscilar.

**THE GAMER:** ¡Reduce la potencia!

Take obedece.

*¡FSSSH!*

La energía desaparece.

**QTE — Control: A.**

**Take:** ¡¡¡PAPIIII!!! ¡¡¡DURÓ MÁS QUE EN LA MAÑANA!!!

**THE GAMER:** Sí. Has mejorado la continuidad, aunque todavía no puedes mantener un haz prolongado sin pérdida de estabilidad.

---

## ¡¡¡SEGUNDA PRÁCTICA: COMPRESIÓN Y DESCARGA!!!

Take decide reducir el tamaño de la esfera.

En lugar de acumular todo el maná posible, concentra la energía.

**Take:** ¡¡¡QUIERO UN RAYO MÁS ESTABLE, NO SOLAMENTE MÁS GRANDE!!!

**THE GAMER:** Buena decisión.

*¡VMMMMMM!*

La esfera se ilumina.

Take extiende las manos.

**Take:** ¡¡¡HAAAAAAAA!!!

*¡¡¡FWOOOOOOSH!!!*

El rayo impacta limpiamente.

**QTE — Compresión: S.**

**QTE — Estabilidad: S.**

**QTE — Dirección: A.**

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Descarga Arcana I — Progreso nocturno**

  | Parámetro | Antes | Después |
  |---|---:|---:|
  | Progreso | 17 % | **31 %** |
  | Coste de referencia | 35 MP | 35 MP |
  | Control | Inicial | Mejorado |
  | Duración | Muy breve | Breve |
  | Cañón continuo | Bloqueado | En investigación |

  <text color="secondary" size="sm">La mayor duración no implica una nueva habilidad ni un aumento automático del daño. Todavía debe medirse el resultado de la variante estabilizada.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA VAMOS POR TREINTA Y UNO POR CIENTO!!!

**THE GAMER:** Y sigues manteniendo una buena relación entre potencia y control.

---

# 22:10 — ¡¡¡MISILES ARCANOS ×8!!!

<AsyncImage query="epic fantasy anime sorcerer young male no glasses surrounded by eight floating blue arcane missiles arranged in two rings of four attacking moving training targets at night magical courtyard" aspectRatio="16:9"/>

Take forma sus dos matrices.

**Take:** ¡¡¡MATRIZ ALFA!!!

*¡SHING! ¡SHING! ¡SHING! ¡SHING!*

**Take:** ¡¡¡MATRIZ BETA!!!

*¡SHING! ¡SHING! ¡SHING! ¡SHING!*

Ocho misiles giran alrededor de su cuerpo.

**THE GAMER:** Esta vez utilizaremos blancos móviles con trayectorias distintas.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUIERO QUE CADA UNO PERSIGA SU OBJETIVO!!!

**THE GAMER:** Puedes ajustar sus trayectorias, pero todavía no tienen seguimiento autónomo completo.

Take observa los blancos.

**Take:** ¡¡¡FUEGO!!!

*¡FSSSH!*

Los primeros cuatro impactos alcanzan sus objetivos.

El segundo grupo sigue trayectorias más complejas.

Un misil se desvía.

Los otros tres impactan.

**QTE: A.**

**Take:** ¡¡¡SIETE DE OCHO!!!

**THE GAMER:** Buena ejecución. Corrige el tiempo de lanzamiento del último proyectil.

Take repite el ejercicio.

En la segunda secuencia...

*¡¡¡BOOM! BOOM! BOOM! BOOM! BOOM! BOOM! BOOM! BOOM!!!*

¡Ocho impactos!

**QTE: S.**

*¡TIN!*

**Doble Matriz I: 19 % → 29 %.**

**Take:** ¡¡¡JAJAJA!!! ¡¡¡CADA VEZ CONTROLAMOS MEJOR LOS OCHO!!!

---

# 22:30 — ¡¡¡LAS DEMÁS HABILIDADES MÁGICAS!!!

Take continúa con ejercicios de baja y mediana intensidad.

Esta vez no busca desbloquear nuevas técnicas, sino mantener todas sus ramas activas.

| Técnica | Entrenamiento | Resultado |
|---|---|---|
| Shuriken Arcano II | Lanzamiento bilateral | +3 pp |
| Shuriken Eólico | Corrección de trayectoria | +3 pp |
| Espiral de Maná III | Compresión estable | +4 pp |
| Refuerzo Corporal II | Activación y desactivación | +3 pp |
| Anillo Impulsor II | Impulsos cortos | +3 pp |
| Salto Impulsado I | Aterrizaje preciso | +3 pp |
| Patada Impulsada I | Movimiento sin impacto fuerte | +2 pp |
| Viento ofensivo | Control de intensidad | Práctica válida |
| Magia de refuerzo | Sincronización | Práctica válida |

**THE GAMER:** Has completado una rutina amplia. Ninguna habilidad se ha omitido intencionalmente de la secuencia de combate habitual, aunque los hechizos de mayor coste se han trabajado a intensidad reducida.

**Take:** ¡¡¡EXCELENTE!!! ¡¡¡NO QUIERO QUE SE NOS OXIDEN LAS HABILIDADES ANTIGUAS!!!

---

# 22:50 — ¡¡¡EXP DE ENTRENAMIENTO!!!

*¡TIN!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — ENTRENAMIENTO COMPLETADO</text>
  | Actividad | EXP |
  |---|---:|
  | Cañón Arcano: compresión y descarga | +135 |
  | Doble Matriz I | +105 |
  | Entrenamiento del arsenal restante | +90 |
  | **EXP total** | **+330** |
  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">EXP anterior</text><text color="#FFFFFF">4.103/6.050</text></row>
  <row justify="between"><text color="#CBD5E1">EXP actual</text><text color="#6EE7B7">4.433/6.050</text></row>
  <row justify="between"><text color="#CBD5E1">Descarga Arcana I</text><text color="#FFFFFF">31 %</text></row>
  <row justify="between"><text color="#CBD5E1">Doble Matriz I</text><text color="#FFFFFF">29 %</text></row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡YA ESTAMOS A MENOS DE DOS MIL EXPERIENCIAS DEL NIVEL CUARENTA Y SIETE!!!

**THE GAMER:** Te faltan 1.617 EXP. La investigación, los contratos y las misiones continuarán contribuyendo a tu crecimiento.

**Take:** ¡¡¡Y MAÑANA TAMBIÉN ENSEÑAREMOS ALQUIMIA!!!

---

# 23:10 — ¡¡¡MEDITACIÓN IV!!!

<AsyncImage query="peaceful fantasy anime young male adventurer no glasses sitting cross legged meditating at night in medieval inn room faint blue mana aura gentle candlelight spear resting against wall" aspectRatio="16:9"/>

Take regresa a su habitación.

Retira los brazales y deja la Lanza del Horizonte junto a la pared.

Se sienta en el suelo.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡QUIERO CIRCULAR EL MANÁ HASTA RECUPERAR LA ESTABILIDAD!!!

**THE GAMER:** Meditación IV activada.

*¡VMMMM...!*

La energía comienza a recorrer su cuerpo.

Take reproduce mentalmente los diagramas de los manuales de alquimia.

Después visualiza sus dos matrices de cuatro misiles.

Finalmente repasa la estructura del Cañón Arcano.

**THE GAMER:** Estás relacionando el estudio teórico con la memoria de tus ejercicios prácticos.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡GAMER'S MIND MAX ES UNA MARAVILLA!!!

La circulación se vuelve uniforme.

*¡TIN!*

## ¡¡¡MEDITACIÓN IV AVANZA!!!

<box border radius="lg" padding={3} gap={2}>
  | Parámetro | Resultado |
  |---|---|
  | Meditación IV anterior | 83 % |
  | Avance nocturno | +6 pp |
  | **Meditación IV actual** | **89 %** |
  | Estabilidad de maná | Recuperada |
  | Recuperación MP | Parcial |
  | EXP ordinaria | +30 |

</box>

**THE GAMER:** La meditación ha mejorado tu control, pero no equivale a descansar completamente ni a recuperar maná ilimitado.

**Take:** ¡¡¡ENTONCES A DORMIR!!!

---

# 23:40 — ¡¡¡BUENAS NOCHES, PAPIIII!!!

Take se recuesta.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡MAÑANA TODOS SE LLEVARÁN UNA GRAN SORPRESA!!!

**THE GAMER:** ¿Cuál será exactamente?

**Take:** ¡¡¡NO SOLO VAMOS A ENSEÑARLES ALQUIMIA!!! ¡¡¡QUIERO QUE CADA UNO APRENDA A FABRICAR POCIONES QUE LE SIRVAN PARA SU ESTILO DE COMBATE!!!

**THE GAMER:** Eso exigirá adaptar los ejercicios de acuerdo con sus habilidades.

**Take:** ¡¡¡Y UTILIZAREMOS MAESTRO III PARA QUE TODOS ENTIENDAN!!!

**THE GAMER:** Estudio teórico, demostración, práctica y QTE. Nada de absorber libros instantáneamente.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡Y MAÑANA QUIERO VER SUS PORCENTAJES DE ALQUIMIA SUBIR!!!

**THE GAMER:** Registraremos la progresión individual de Gareth, Megan, Rhys y Ana.

Take sonríe.

**Take:** ¡¡¡JEJEJE!!! ¡¡¡NO SE IMAGINAN LO QUE LES ESPERA!!!

Cierra los ojos.

*¡TIN!*

**GAMER'S BODY MAX — Descanso iniciado.**

---

## ¡¡¡CIERRE DE JORNADA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">TAKE — ESTADO FINAL</text>
  <title color="#FFFFFF" size="xl" textAlign="center">NIVEL 46</title>
  <divider color="#45536A"/>
  | Parámetro | Estado |
  |---|---:|
  | EXP | **4.463/6.050** |
  | Fuerza | 52 |
  | Inteligencia | 61 |
  | Percepción | 60 |
  | Voluntad | 50 |
  | Alquimia VI | 69 % |
  | Descarga Arcana I | **31 %** |
  | Doble Matriz I | **29 %** |
  | Meditación IV | **89 %** |
  | Dinero | 114.939 C |
  | Sellos gacha | 13 |

  <divider color="#45536A"/>
  **Mensual Herbolario Arcano**

  | Objetivo | Estado |
  |---|---:|
  | Especies botánicas | 12/12 |
  | Pruebas de Paladar | 20/20 |
  | Plantas recolectadas | 100/100 |
  | Sesiones de cultivo | 6/10 |
  | Usos botánicos nuevos | 3/3 |

  **Pendiente:** cuatro sesiones legítimas de cultivo.
</box>

---

# 9 de Estival — ¡¡¡LA GRAN CLASE DE ALQUIMIA!!!

<row align="center" gap={2} wrap="wrap">
  <badge>08:00</badge>
  <badge>La Vela de Abedul</badge>
</row>

La luz de la mañana entra por las ventanas.

Take despierta completamente descansado.

*¡TIN!*

**GAMER'S BODY MAX — Descanso completado.**

**HP y MP restaurados al máximo.**

Desde el comedor llegan voces conocidas.

**Gareth:** ¿Alguien sabe qué pretende hacer Take hoy?

**Megan:** Dijo que sería una gran sorpresa.

**Rhys:** Compró varios libros de alquimia, así que supongo que estudiará con nosotros.

**Ana:** ¡¡¡YO QUIERO VERLOS!!!

Take abre la puerta de su habitación.

Sonríe.

**Take (pensando):** ¡¡¡PAPIIII!!! ¡¡¡ES HORA DE FORMAR UNA PARTY DE ALQUIMISTAS!!!

---

## ¡¡¡PRÓXIMA DECISIÓN — 08:00!!!

<box gap={2}>
  {#each [
    {n:"1",t:"¡¡¡SORPRESA!!! ¡Reunir a todos!",d:"Desayuno, presentación de los cuatro libros, explicación de M1 y primera clase colectiva con Maestro III."},
    {n:"2",t:"¡Evaluación inicial de Alquimia I!",d:"Examinar individualmente a Gareth, Megan, Rhys y Ana para diseñar prácticas adecuadas a sus conocimientos."},
    {n:"3",t:"¡Preparar el laboratorio!",d:"Organizar mesas, instrumentos, ingredientes, ejercicios y objetivos para las cuatro especialidades."},
    {n:"4",t:"¡Auditar primero las misiones de la PARTY!",d:"Revisar diarias, semanales, mensuales y el crecimiento individual antes de comenzar la clase."},
    {n:"5",t:"¡¡¡ACADEMIA ALQUÍMICA COMPLETA!!!",d:"Combinar desayuno, auditoría, evaluación, Maestro III, estudio cooperativo y prácticas con EXP individual y evolución de Alquimia I."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha entrenado Descarga Arcana I, Misiles Arcanos ×8 y las demás habilidades mágicas; ha avanzado Meditación IV al 89 % y consolidado la macro M1 de estudio y enseñanza. Los cuatro compañeros han sido convocados para comenzar su formación alquímica el 9 de Estival. La mensual Herbolario Arcano permanece activa, con cuatro sesiones de cultivo pendientes».

<text color="secondary" size="xs">Partida detenida: 9 de Estival, Año 1, 08:00. Take Nv. 46, EXP 4.463/6.050, Alquimia VI · 69 %, dinero 114.939 C. PARTY convocada a las 09:00; trece sellos gacha intactos.</text>

---

**User:**

5

---

**Assistant:**

# ⚗️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXIX · «¡¡¡ACADEMIA ALQUÍMICA!!! El día en que toda la PARTY comenzó a fabricar su propio poder»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>9 de Estival · Año 1</badge>
  <badge>08:00</badge>
  <badge>La Vela de Abedul · Cernova</badge>
  <badge>Take · Nv. 46</badge>
</row>

## 08:00 — ¡¡¡PAPIIII!!! ¡¡¡HOY NACEN CUATRO NUEVOS ALQUIMISTAS!!!

El aroma del pan recién horneado llega hasta el segundo piso.

Take termina de vestirse, guarda los cuatro manuales en INVENTORY y baja al comedor.

Gareth, Megan, Rhys y Ana ya están desayunando.

**Take:** ¡¡¡BUENOS DÍAS, PAPIS Y MAMIS!!!

**Megan:** ¡¡¡TAKE!!! ¿Cuál es la famosa sorpresa?

**Ana:** ¡¡¡LLEVAMOS DESDE AYER ESPERANDO!!!

**Gareth:** Espero que no se trate de otro entrenamiento donde terminemos agotados.

**Rhys:** Si compró cuatro libros, probablemente haya preparado algo bastante más complicado.

Take coloca los volúmenes sobre la mesa.

*¡THUMP!*

**Take:** ¡¡¡HOY DEJAREMOS DE DEPENDER EXCLUSIVAMENTE DE LAS POCIONES HP Y MP!!!

**Megan:** ¿Qué?

**Take:** ¡¡¡APRENDEREMOS A FABRICAR POCIONES DE FUERZA, AGILIDAD, CONCENTRACIÓN Y RESISTENCIA!!!

**Gareth:** ¿Para nosotros?

**Take:** ¡¡¡EXACTAMENTE, PAPI!!!

**Ana:** ¡¡¡¿Y YO TAMBIÉN PUEDO PREPARARLAS?!!!

**Take:** ¡¡¡POR SUPUESTO, MAMI!!! ¡¡¡TODOS TENEMOS QUE APRENDER A SER AUTOSUFICIENTES!!!

Rhys abre el índice del primer libro.

**Rhys:** Veo que no son únicamente fórmulas. Hay capítulos sobre compatibilidad de ingredientes, duración de los efectos y control de concentración.

**Take:** ¡¡¡Y ESO ES LO MEJOR!!! ¡¡¡VAMOS A ESTUDIAR COMO SE DEBE!!!

---

# 08:20 — ¡¡¡AUDITORÍA DE LA PARTY!!!

Antes de comenzar, Take activa P1 y revisa el crecimiento de sus compañeros.

**Take:** ¡¡¡SISTEMA!!! ¡¡¡PRIMERO QUIERO SABER CÓMO ESTÁN TODOS!!! ¡¡¡NIVELES, EXPERIENCIA, MISIONES Y ALQUIMIA!!!

*¡¡¡TIIIIIN!!!*

## Estado al comenzar la academia

<box border radius="xl" padding={3} gap={3}>
  | Integrante | Nivel | EXP confirmada | Alquimia |
  |---|---:|---:|---|
  | Gareth | 26 | 664/1.400 | I |
  | Megan | 25 | 67/1.350 | I |
  | Rhys | 24 | 307/1.300 | I |
  | Ana | 22 | 539/1.200 | I |
  | **Take** | **46** | **4.463/6.050** | **VI · 69 %** |

  <divider color="subtle"/>
  **Auditoría de misiones personales**

  | Registro | Situación |
  |---|---|
  | Diarias del 8 de Estival | Actividades reportadas; liquidación no consolidada |
  | Diarias del 9 de Estival | Nuevo ciclo activo |
  | Semanales individuales | Abiertas |
  | Mensuales individuales | Abiertas |
  | Misión mensual de Take | Herbolario Arcano: 4/5 objetivos |

  <caption>Se conservan los niveles y EXP previamente confirmados. Los reportes de prácticas del día anterior no se convierten en premios adicionales sin verificar sus objetivos originales.</caption>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡NO QUIERO QUE SE PIERDA LA EXPERIENCIA QUE GANARON AYER!!!

**THE GAMER:** Se preservan los registros de entrenamiento. La conciliación de las recompensas personales que quedaron sin cerrar continúa pendiente; hoy sí podremos medir y acreditar exactamente los ejercicios realizados en la academia.

**Gareth:** ¿También tendremos objetivos individuales?

**Take:** ¡¡¡CLARO!!! ¡¡¡CADA UNO DEBE CRECER EN SU PROPIA PROFESIÓN!!!

---

# 08:40 — ¡¡¡M1: ESTUDIAR + MAESTRO III!!!

<AsyncImage query="fantasy anime medieval alchemy classroom five young adult fantasy adventurers two men two women and one male instructor without glasses seated around wooden laboratory table open potion books glass flasks herbs warm morning sunlight cozy detailed" aspectRatio="16:9"/>

Take prepara una mesa larga en el laboratorio.

Distribuye cuadernos, instrumentos, hojas de identificación y los cuatro manuales recién adquiridos.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡ACTIVA M1!!!

*¡¡¡TIIIIIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">MACRO M1 — ESTUDIAR Y ENSEÑAR</text>
  <title color="#FFFFFF" size="lg" textAlign="center">SESIÓN COOPERATIVA ACTIVA</title>
  <divider color="#45536A"/>
  | Componente | Aplicación |
  |---|---|
  | Gamer's Mind MAX | Concentración de Take |
  | Gamer's Growth | ×2 progreso de habilidades de Take |
  | Gamer's Growth | ×3 EXP de investigación elegible de Take |
  | Observe VII | Lectura estructural de fórmulas |
  | Tasación V | Evaluación de manuales e ingredientes |
  | Estudiar I | Síntesis de conceptos |
  | Maestro III | Explicación y demostraciones |
  | Estudiar Asistido — Ana | Mejor aprovechamiento personal |
  | PARTY Growth I | Bono de EXP compartida elegible según participación |

  <text color="#CBD5E1" size="xs">M1 organiza el aprendizaje, pero ningún libro se absorbe instantáneamente. Cada alumno debe demostrar comprensión y superar prácticas.</text>
</box>

Take señala el primer diagrama del compendio.

**Take:** ¡¡¡PRIMERA LECCIÓN!!! ¡¡¡UNA POCIÓN NO ES SOLAMENTE MEZCLAR PLANTAS EN UN FRASCO!!!

**Rhys:** Hay que comprender qué componente produce el efecto, cuál lo estabiliza y cuál limita su duración.

**Take:** ¡¡¡EXACTAMENTE, PAPI!!!

**Ana:** ¿Y qué ocurre si utilizamos un ingrediente más concentrado?

**Take:** ¡¡¡BUENA PREGUNTA, MAMI!!! ¡¡¡NO SIEMPRE OBTENDREMOS UNA POCIÓN MEJOR!!! ¡Podemos romper el equilibrio de la mezcla!

**Megan:** Entonces necesitamos conocer cada ingrediente antes de prepararla.

**Take:** ¡¡¡ESO ES!!!

Gareth hojea el capítulo sobre tónicos físicos.

**Gareth:** Aquí dice que un tónico de vigor no reemplaza el entrenamiento. Simplemente permite mantener el rendimiento durante un periodo.

**Take:** ¡¡¡PAPI, ESA ES LA IDEA!!! ¡¡¡QUEREMOS MEJORAR NUESTRAS CAPACIDADES, NO DEPENDER ENTERAMENTE DE LOS FRASCOS!!!

---

## 09:15 — ¡¡¡EXAMEN DE CONOCIMIENTOS INICIALES!!!

Take prepara cuatro pequeñas evaluaciones.

No se trata de memorizar nombres: deben identificar ingredientes, explicar compatibilidades y reconocer riesgos.

<box border radius="lg" padding={3} gap={2}>
  **Diagnóstico de Alquimia I**

  | Alumno | Teoría | Identificación | Comprensión |
  |---|---|---|---|
  | Gareth | B | A | Defensa y resistencia |
  | Megan | A | A | Movilidad y agilidad |
  | Rhys | S | A | Estabilidad y concentración |
  | Ana | A | S | Propiedades vegetales |

  **Resultado:** los cuatro poseen las bases necesarias para comenzar ejercicios intermedios supervisados, aunque todavía no dominan Alquimia II.
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡RHYS Y ANA TIENEN UNA FACILIDAD ENORME PARA ESTO!!!

**Megan:** ¡Oye! ¡Yo también saqué una A!

**Take:** ¡¡¡Y LO HICISTE MUY BIEN, MAMI!!!

**Gareth:** ¿Y yo?

**Take:** ¡¡¡TÚ ESTÁS APRENDIENDO A PROTEGER A LA PARTY CON ALQUIMIA, PAPI!!!

Gareth sonríe.

---

# 09:40 — ¡¡¡CUATRO ESPECIALIDADES, CUATRO ALQUIMISTAS!!!

Take distribuye las lecciones según el estilo de combate de cada compañero.

<box gap={3}>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG green potion of physical vigor in sturdy small glass vial bronze cap on wooden table magical item illustration" aspectRatio="3:4" maxWidth="105px"/>
    <box flex="1" gap={1}>
      **Gareth — Tónico de Vigor**

      Estudio de resistencia al esfuerzo, estabilidad corporal y preparados de apoyo defensivo.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG amber gold agility potion slender vial feather motif on wooden alchemy table item illustration" aspectRatio="3:4" maxWidth="105px"/>
    <box flex="1" gap={1}>
      **Megan — Elixir de Ligereza**

      Investigación de movilidad, coordinación y preparados de apoyo para arquería.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG violet silver potion of magical focus luminous potion vial with engraved runic cap item illustration" aspectRatio="3:4" maxWidth="105px"/>
    <box flex="1" gap={1}>
      **Rhys — Esencia de Concentración**

      Estudio de claridad mental, canalización y estabilidad de hechizos.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="fantasy RPG aqua blue herbal potion of magical water control glass flask with tiny leaves item illustration" aspectRatio="3:4" maxWidth="105px"/>
    <box flex="1" gap={1}>
      **Ana — Infusión de Flujo Sereno**

      Investigación de preparados botánicos que favorezcan una canalización uniforme.
    </box>
  </row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO SERÁ COMO TENER CUATRO RAMAS DE ALQUIMIA TRABAJANDO AL MISMO TIEMPO!!!

**THE GAMER:** Las cuatro preparaciones son proyectos de aprendizaje. Todavía deben confirmar sus propiedades antes de utilizarlas en combate.

---

# 10:10 — ¡¡¡PRIMERA PRÁCTICA ALQUÍMICA!!!

<AsyncImage query="fantasy anime five adventurers in medieval alchemy workshop carefully practicing potion making small copper apparatus glass flasks green amber blue violet liquids wooden benches sunlight detailed" aspectRatio="16:9"/>

Take organiza pequeños lotes de práctica.

Cada alumno debe ejecutar su propia preparación; él no realizará el trabajo por ellos.

## ¡QTE de la academia!

<box border radius="xl" padding={3} gap={3}>
  | Fase | Gareth | Megan | Rhys | Ana |
  |---|---:|---:|---:|---:|
  | Tasación básica | A | A | S | S |
  | Preparación | B | A | A | A |
  | Dosificación | A | B | S | A |
  | Estabilización | B | A | A | S |
  | Registro de resultados | A | A | S | S |

</box>

### ¡Gareth: la importancia de dosificar!

El preparado de Gareth adquiere una tonalidad verde demasiado intensa.

**Gareth:** Creo que he añadido demasiado extracto.

**Take:** ¡¡¡PAPI!!! ¡¡¡ALTO!!! ¡¡¡NO SIGAS AUMENTANDO LA CONCENTRACIÓN!!!

Gareth revisa el manual.

**Gareth:** La proporción es incorrecta. Tendría que comenzar otro lote.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡HAS IDENTIFICADO EL ERROR!!!

El primer lote se clasifica como fallido y no ingerible.

Gareth prepara un segundo lote de referencia correctamente.

**QTE: A.**

### ¡Megan: un error de temperatura!

**Megan:** ¡¡¡TAKE!!! ¡¡¡MI MEZCLA CAMBIÓ DE COLOR!!!

Take examina el recipiente.

**Take:** ¡¡¡MAMI!!! ¡¡¡LA TEMPERATURA SUBIÓ DEMASIADO!!!

Megan baja el calor y registra el cambio.

El resultado mejora, aunque conserva una ligera turbidez.

**QTE: B.**

**Megan:** ¡La próxima vez lo haré mejor!

### ¡Rhys: precisión y control!

Rhys trabaja lentamente.

Registra cada cantidad y compara los resultados con el manual.

**Rhys:** Creo que esta preparación es estable, pero no puedo asegurar que aumente la concentración de una persona.

**Take:** ¡¡¡EXCELENTE, PAPI!!! ¡¡¡NO VAMOS A DECLARAR PROPIEDADES QUE NO HEMOS COMPROBADO!!!

**QTE: S.**

### ¡Ana: las plantas son su especialidad!

Ana utiliza Estudiar Asistido.

Compara hojas, infusiones y propiedades de conservación.

**Ana:** ¡Take! Si modificamos el tiempo de reposo, podríamos reducir los residuos vegetales.

**Take:** ¡¡¡INTÉNTALO, MAMI!!!

Ana realiza el procedimiento.

El líquido queda uniforme.

**QTE: S.**

---

# 11:15 — ¡¡¡THE GAMER: PROGRESO REAL DE ALQUIMIA!!!

*¡¡¡TIIIIIIIIIN!!!*

El Sistema registra las horas de estudio y la práctica realizada.

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">GAMER'S PARTY — ACADEMIA ALQUÍMICA</text>
  <title color="#FFFFFF" size="lg" textAlign="center">PROGRESIÓN INDIVIDUAL</title>
  <divider color="#45536A"/>
  | Alumno | Inicio de clase* | Progreso ganado | Situación |
  |---|---:|---:|---|
  | Gareth | Alquimia I | +22 pp | I |
  | Megan | Alquimia I | +27 pp | I |
  | Rhys | Alquimia I | +34 pp | I |
  | Ana | Alquimia I | +38 pp | I |

  <text color="#CBD5E1" size="xs">*Los porcentajes iniciales exactos de Alquimia I no estaban conciliados. Estos son avances de la sesión, no porcentajes finales inventados; una subida a Alquimia II se notificará cuando el acumulado confirmado alcance el umbral.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡TREINTA Y OCHO PUNTOS DE PROGRESO PARA ANA!!!

**Ana:** ¡¡¡ESTUDIAR ASISTIDO ESTÁ FUNCIONANDO!!!

**Rhys:** Y parece que todos estamos aprendiendo a ritmos diferentes.

**Take:** ¡¡¡COMO DEBE SER!!! ¡¡¡NADIE TIENE QUE SER UNA COPIA DE LOS DEMÁS!!!

---

# 11:30 — ¡¡¡MAESTRO III EN ACCIÓN!!!

**THE GAMER:** Take, enseñar te obliga a organizar conceptos que antes utilizabas de manera intuitiva.

**Take:** ¡¡¡ESO SIGNIFICA QUE YO TAMBIÉN ESTOY MEJORANDO!!!

**THE GAMER:** Correcto.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **Take — Progreso pedagógico**

  | Habilidad | Antes | Ahora |
  |---|---:|---:|
  | Alquimia VI | 69 % | **76 %** |
  | Maestro III | Registro previo no conciliado | +12 pp |
  | Estudiar I | Registro previo no conciliado | +9 pp |

  **Gamer's Growth:** aplicado al progreso pertinente de Take, sin multiplicarlo nuevamente durante la liquidación.

  **EXP de investigación y enseñanza:** +390 EXP, con las bonificaciones propias incluidas.
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTUDIAR Y ENSEÑAR TAMBIÉN NOS HACE MÁS FUERTES!!!

---

# 12:00 — ¡¡¡LA RECOMPENSA DE LA ACADEMIA!!!

Los cuatro alumnos completan una prueba final.

Deben explicar verbalmente una preparación, identificar un error intencional en una fórmula de práctica y justificar cuándo no debería utilizarse el producto.

Los cuatro superan el ejercicio.

*¡¡¡TIIIIIIIIIN!!!*

<box border radius="xl" padding={3} gap={3}>
  **Misión grupal de estudio — Completada**

  | Participante | EXP personal |
  |---|---:|
  | Gareth | +180 |
  | Megan | +190 |
  | Rhys | +200 |
  | Ana | +210 |
  | Take | +390 |

  <divider color="subtle"/>
  **Bono de PARTY Growth I**

  Del total elegible de investigación de Take se identifica una recompensa de objetivo de 240 EXP. Su 25 % aporta **+60 EXP a cada compañero participante**.

  | Integrante | EXP total hoy |
  |---|---:|
  | Gareth | +240 |
  | Megan | +250 |
  | Rhys | +260 |
  | Ana | +270 |

  <text color="secondary" size="xs">Las EXP personales proceden de teoría y práctica; el bono adicional procede de la recompensa elegible de Take. No se vuelve a multiplicar por ×3 ni se comparte toda la EXP del instructor.</text>
</box>

---

# ¡¡¡NUEVOS ESTADOS DE LA PARTY!!!

<box border radius="xl" padding={3} gap={3}>
  | Integrante | Nivel | EXP antes | EXP ahora |
  |---|---:|---:|---:|
  | Gareth | 26 | 664 | **904/1.400** |
  | Megan | 25 | 67 | **317/1.350** |
  | Rhys | 24 | 307 | **567/1.300** |
  | Ana | 22 | 539 | **809/1.200** |

  <divider color="subtle"/>
  <row justify="between"><text color="secondary">Take · EXP anterior</text>**4.463**</row>
  <row justify="between"><text color="secondary">Take · enseñanza e investigación</text>**+390**</row>
  <row justify="between"><text weight="medium">Take · EXP actual</text><title color="success" size="lg">4.853/6.050</title></row>
</box>

**Gareth:** No pensé que una mañana estudiando nos hiciera avanzar tanto.

**Megan:** ¡¡¡QUIERO SEGUIR!!!

**Rhys:** Necesitaremos más sesiones para perfeccionar estas fórmulas.

**Ana:** ¡¡¡TAKE!!! ¡¡¡ME ENCANTA ESTUDIAR CONTIGO!!!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y ESTO RECIÉN EMPIEZA, MAMI!!!

---

# 12:20 — ¡¡¡LA VERDADERA SORPRESA!!!

Take coloca cuatro pequeños cuadernos sobre la mesa.

Cada uno tiene el nombre de uno de sus compañeros.

**Gareth:** ¿Qué son?

**Take:** ¡¡¡SUS CUADERNOS PERSONALES DE ALQUIMIA!!!

**Megan:** ¿Cada uno tendrá sus propias recetas?

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡Y QUIERO QUE INVESTIGUEN POR SU CUENTA!!!

<box gap={3}>
  <row align="center" gap={3}>
    <AsyncImage query="fantasy worn green leather alchemy personal recipe notebook with shield embossed cover item" aspectRatio="1:1" maxWidth="88px"/>
    <box flex="1" gap={1}>
      **Gareth — Alquimia defensiva**

      Vigor, resistencia y recuperación durante combate prolongado.
    </box>
  </row>
  <row align="center" gap={3}>
    <AsyncImage query="fantasy warm amber leather alchemy notebook bow and feather embossed cover item" aspectRatio="1:1" maxWidth="88px"/>
    <box flex="1" gap={1}>
      **Megan — Alquimia de movilidad**

      Ligereza, coordinación y percepción de objetivos.
    </box>
  </row>
  <row align="center" gap={3}>
    <AsyncImage query="fantasy violet leather alchemy notebook glowing silver sun rune embossed cover item" aspectRatio="1:1" maxWidth="88px"/>
    <box flex="1" gap={1}>
      **Rhys — Alquimia de canalización**

      Concentración, recuperación y estabilidad de magia luminosa.
    </box>
  </row>
  <row align="center" gap={3}>
    <AsyncImage query="fantasy pale blue leather alchemy notebook water droplet and herb embossed cover item" aspectRatio="1:1" maxWidth="88px"/>
    <box flex="1" gap={1}>
      **Ana — Alquimia botánica y acuática**

      Preparados vegetales, infusiones y apoyo a canalización de agua.
    </box>
  </row>
</box>

**Take:** ¡¡¡NO QUIERO QUE SOLO APRENDAN MIS RECETAS!!! ¡¡¡QUIERO QUE ALGÚN DÍA INVENTEN LAS SUYAS!!!

**Rhys:** Eso sí que sería interesante.

**Megan:** ¡¡¡YO QUIERO UNA POCIÓN QUE ME AYUDE A MOVERME MÁS RÁPIDO!!!

**Gareth:** Y yo quisiera algo que nos permita resistir mejor los ataques.

**Ana:** ¡¡¡YO QUIERO CREAR ALGO QUE AYUDE A LOS DEMÁS A CONTROLAR SU MAGIA!!!

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESO ES EXACTAMENTE LO QUE BUSCABA!!!

---

# 12:40 — ¡¡¡PERO NOS FALTA UNA COSA IMPORTANTÍSIMA!!!

Ana observa los frascos de práctica.

**Ana:** Take, ¿podemos utilizar las preparaciones que hicimos?

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡AUDITORÍA DE CALIDAD!!!

*¡TIN!*

**THE GAMER:** Ninguna preparación ha demostrado todavía un aumento real de Fuerza, Agilidad o Concentración. Son lotes de práctica y muestras de investigación, no consumibles de combate certificados.

**Take:** ¡¡¡ENTONCES NO LAS BEBEREMOS!!!

**THE GAMER:** Correcto. El siguiente paso será preparar recetas verificadas con ingredientes apropiados, ensayarlas y medir sus beneficios.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡MAÑANA MIS COMPAÑEROS PODRÁN EMPEZAR A FABRICAR SUS PRIMERAS POCIONES ÚTILES!!!

---

## ¡¡¡Cierre contable de la academia!!!

<box border radius="lg" padding={3} gap={2}>
  | Concepto | Importe |
  |---|---:|
  | Dinero al inicio | 114.939 C |
  | Cuadernos y material de escritura | −80 C |
  | Ingredientes comunes de práctica | −120 C |
  | Uso de laboratorio e instrumentos | −100 C |
  | **Total gastado** | **300 C** |
  | **Dinero restante** | **114.639 C** |

  <caption>Los manuales comprados el 8 de Estival ya estaban pagados y no se cobran nuevamente. No se consumen ingredientes raros ni se crean pociones comerciales con los lotes experimentales.</caption>
</box>

---

# 13:00 — ¡¡¡EL EMPERADOR DE LOS ALAMBIQUES TIENE UNA ACADEMIA!!!

Take contempla a sus cuatro compañeros.

Todos siguen revisando sus apuntes.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ESTO ES LO QUE SIEMPRE QUISE!!!

**THE GAMER:** Has pasado de fabricar pociones para vender a formar alquimistas capaces de investigar sus propias especialidades.

**Take:** ¡¡¡Y YO TAMBIÉN VOY A SEGUIR ESTUDIANDO!!! ¡¡¡ALQUIMIA VI NO ES EL FINAL!!!

**THE GAMER:** Todavía tienes un amplio margen de crecimiento, tanto en alquimia como en enseñanza.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y CUANDO TODOS LLEGUEN A ALQUIMIA II, NOS ESPERARÁN NUEVAS RECETAS!!!

---

## ¡¡¡ESTADO DE LA ACADEMIA!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — PROGRESO DEL GRUPO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">ACADEMIA ALQUÍMICA I</title>
  <divider color="#45536A"/>
  | Parámetro | Estado |
  |---|---|
  | Participantes | 5 |
  | Manuales compartidos | 4 |
  | Especialidades personales | 4 |
  | Alumnos con Alquimia I | 4 |
  | Alumnos promovidos a II | Ninguno confirmado |
  | Sesión de estudio | Completada |
  | Experimentos de práctica | Completados |
  | Fórmulas de atributos certificadas | 0 |
  | Próxima etapa | Elaboración y prueba de recetas verificadas |

  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Take · Nivel</text><text color="#FFFFFF">46</text></row>
  <row justify="between"><text color="#CBD5E1">Take · EXP</text><text color="#6EE7B7">4.853/6.050</text></row>
  <row justify="between"><text color="#CBD5E1">Alquimia VI</text><text color="#FFFFFF">76 %</text></row>
  <row justify="between"><text color="#CBD5E1">Dinero</text><text color="#FFFFFF">114.639 C</text></row>
  <row justify="between"><text color="#CBD5E1">Sellos gacha</text><text color="#FFFFFF">13</text></row>
</box>

---

## ¿Qué hacemos durante la tarde?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Fabricar las primeras pociones de atributos!",d:"Buscar fórmulas verificadas e ingredientes para elaborar tónicos de Fuerza, Agilidad, Concentración y Resistencia, con pruebas y QTE."},
    {n:"2",t:"¡Continuar enseñando hasta Alquimia II!",d:"Segunda sesión de estudio, demostraciones y experimentos con los cuatro alumnos, sin saltarse porcentajes ni requisitos."},
    {n:"3",t:"¡Completar la mensual Herbolario Arcano!",d:"Organizar las cuatro sesiones de cultivo todavía pendientes y comprobar su cumplimiento real."},
    {n:"4",t:"¡Investigar las sinergias y el exploit alquímico!",d:"Analizar equipo encantado y potenciaciones temporales para diseñar experimentos de acumulación controlados."},
    {n:"5",t:"¡TODO COMBINADO!",d:"Preparar pociones de atributos, seguir formando a la PARTY, avanzar la mensual y estudiar sinergias alquímicas, respetando tiempos y materiales."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
          <title size="lg">{o.n}</title>
        </box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take ha inaugurado una academia de alquimia para Gareth, Megan, Rhys y Ana. Los cuatro han completado una primera sesión de estudio y práctica, ganado EXP individual y avanzado sus habilidades de Alquimia I. Maestro III y Estudiar I han contribuido al progreso del instructor. La siguiente etapa consistirá en desarrollar preparados con efectos comprobados y continuar la misión mensual».

<text color="secondary" size="xs">Partida detenida: 9 de Estival, Año 1, 13:00. Cernova. Take Nv. 46, EXP 4.853/6.050, Alquimia VI · 76 %, dinero 114.639 C, trece sellos gacha intactos. PARTY reunida en el laboratorio. Herbolario Arcano: cultivo 6/10 pendiente.</text>

---

**User:**

5

---

**Assistant:**

# ⚗️ THE GAMER — TAKE
<text color="secondary">Capítulo CDXXX · «¡¡¡LA REVOLUCIÓN ALQUÍMICA!!! Cuatro alquimistas, nuevas pociones y el secreto de la potenciación»</text>

<row align="center" gap={2} wrap="wrap">
  <badge>9 de Estival · Año 1</badge>
  <badge>13:00</badge>
  <badge>Cernova</badge>
  <badge>Take · Nv. 46</badge>
</row>

## 13:00 — ¡¡¡PAPIIII!!! ¡¡¡VAMOS A HACERLO TODO!!!

<AsyncImage query="fantasy anime manhwa cozy medieval alchemy laboratory five adventurers studying together colorful magical potion flasks illuminated books plants herbs on wood table beautiful cinematic scene" aspectRatio="16:9"/>

Take observa a Gareth, Megan, Rhys y Ana revisando sus nuevos cuadernos.

**Take:** ¡¡¡SISTEMAAAA!!!

*¡TIN!*

**THE GAMER:** ¿Sí, Take?

**Take:** ¡¡¡OPCIÓN CINCO!!! ¡Quiero fabricar nuestras primeras pociones de atributos, continuar enseñando, investigar el exploit alquímico y avanzar nuestra mensual!

**THE GAMER:** Tendremos que organizar el tiempo y los recursos. No podremos realizar todas las investigaciones hasta su conclusión en una sola tarde.

**Take:** ¡¡¡PUES PRIORIZAMOS!!! ¡¡¡LA MENSUAL NO SE VUELVE A ABANDONAR!!!

**Ana:** ¡¡¡ESO!!! ¡¡¡YO TAMBIÉN QUIERO VOLVER AL HUERTO!!!

**Megan:** ¿Y sí prepararemos pociones para nosotros?

**Take:** ¡¡¡CLARO, MAMI!!! ¡¡¡HOY QUIERO QUE SALGAMOS DEL LABORATORIO CON ALGUNA FÓRMULA QUE FUNCIONE DE VERDAD!!!

**Rhys:** Tendremos que comenzar con efectos que podamos medir.

**Gareth:** Y que no nos hagan enfermar.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡MUY IMPORTANTE, PAPI!!!

*¡¡¡TIIIIIN!!!*

## ¡M1 — ACADEMIA ALQUÍMICA, SEGUNDA SESIÓN!

<box border radius="lg" padding={3} gap={2}>
  **Programa de la tarde**

  | Horario | Actividad |
  |---|---|
  | 13:00–13:45 | Estudio de pociones intermedias |
  | 13:45–15:30 | Preparación y pruebas alquímicas |
  | 15:30–16:15 | Investigación de sinergias |
  | 16:15–18:00 | Cultivo y avance mensual |
  | 18:00–19:00 | Auditoría de EXP, equipo y materiales |

</box>

---

# 13:15 — ¡¡¡ESTUDIAR NO ES MEMORIZAR RECETAS!!!

Take abre el *Compendio de Alquimia Intermedia*.

**Take:** ¡¡¡PRIMERA REGLA!!! ¡¡¡QUIERO QUE CADA UNO PUEDA EXPLICAR POR QUÉ FUNCIONA SU POCIÓN!!!

**Gareth:** Eso significa estudiar los efectos de cada ingrediente.

**Take:** ¡¡¡EXACTAMENTE!!!

**Megan:** ¿No podemos empezar directamente con la de agilidad?

**Take:** Podemos estudiar su receta, pero primero hay que comprobar si tenemos todos los componentes.

**Rhys:** Y cómo distinguir una reacción correcta de una mezcla inestable.

**Ana:** ¡¡¡YO PUEDO AYUDAR A IDENTIFICAR LAS PLANTAS!!!

*¡TIN!*

**M1 — Observe VII + Tasación V + Estudiar I + Maestro III.**

Take organiza el contenido en módulos que sus compañeros puedan comprender.

<box background="#111827" theme="dark" radius="xl" padding={3} gap={2}>
  <text color="#F1C978" weight="medium">M1 — PROGRAMA PERSONALIZADO</text>
  | Alumno | Especialización |
  |---|---|
  | Gareth | Vigor y resistencia |
  | Megan | Agilidad y coordinación |
  | Rhys | Concentración y estabilidad mágica |
  | Ana | Botánica y flujo de maná |
  | Take | Potenciación alquímica avanzada |

  <divider color="#45536A"/>
  **Gamer's Growth:** acelera el aprendizaje activo de Take.

  **Maestro III:** mejora el desglose de conceptos y permite a cada compañero aprender a su ritmo.

  **PARTY Growth I:** comparte el porcentaje correspondiente de EXP elegible, sin duplicar recompensas.
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ES QUE ESTO PUEDE CAMBIAR COMPLETAMENTE NUESTRA FORMA DE COMBATIR!!!

---

# 13:45 — ¡¡¡NUESTRAS PRIMERAS POCIONES DE POTENCIACIÓN!!!

<AsyncImage query="fantasy RPG five distinct high quality magical potions on wooden alchemist laboratory table emerald strength potion golden agility potion purple concentration blue mana control potion copper stamina potion cinematic detailed" aspectRatio="16:9"/>

Take prepara los instrumentos.

**THE GAMER:** Los manuales contienen varias fórmulas, pero tus existencias actuales no alcanzan para fabricar las cuatro especialidades con calidad comercial.

**Take:** ¡¡¡ENTONCES COMPRAREMOS INGREDIENTES COMUNES PARA DOS LOTES PILOTO!!! ¡¡¡LOS DEMÁS QUEDARÁN COMO PROYECTOS!!!

Se acuerda una compra limitada de ingredientes clasificados y frascos de ensayo.

**Gasto autorizado: 420 C.**

### ¡Primer lote: Tónico de Vigor Menor!

Gareth se coloca junto a Take.

**Take:** ¡¡¡PAPI!!! ¡¡¡TÚ HARÁS LA PREPARACIÓN Y YO SUPERVISARÉ!!!

**Gareth:** Entendido.

Gareth empieza a separar los componentes.

**QTE — Identificación: A.**

**QTE — Dosificación: B.**

**QTE — Estabilización: A.**

El líquido adquiere un tono verde uniforme.

**Gareth:** ¿Está bien?

Take activa Tasación.

*¡TIN!*

<row align="start" gap={3}>
  <AsyncImage query="fantasy game single sturdy vial green glowing minor vigor potion bronze stopper isolated on dark neutral background detailed RPG item" aspectRatio="3:4" maxWidth="115px"/>
  <box flex="1" gap={1}>
    **Tónico de Vigor Menor — Calidad C**

    Preparación estable, destinada a mejorar temporalmente la tolerancia al esfuerzo.

    <text color="secondary" size="sm">Lote piloto de dos unidades. Requiere comprobación funcional antes de utilizarse en una misión.</text>
    <badge color="success">Fabricación lograda</badge>
  </box>
</row>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PAPI, ACABAS DE FABRICAR UN TÓNICO QUE NO ES DE HP NI MP!!!

**Gareth:** ¡Eso sí es un avance!

---

## ¡Segundo lote: Esencia de Enfoque Menor!

Rhys estudia los símbolos del manual.

Ana le ayuda a preparar el extracto botánico.

**Rhys:** Quiero evitar que el preparado produzca demasiada estimulación y altere la canalización.

**Take:** ¡¡¡MUY BIEN, PAPI!!! ¡¡¡CONTROL ANTES QUE POTENCIA!!!

**QTE — Preparación: A.**

**QTE — Estabilización: S.**

**QTE — Sellado: A.**

El líquido violeta permanece transparente.

<row align="start" gap={3}>
  <AsyncImage query="fantasy RPG single elegant purple lavender glowing potion vial of concentration silver stopper isolated dark background magical item illustration" aspectRatio="3:4" maxWidth="115px"/>
  <box flex="1" gap={1}>
    **Esencia de Enfoque Menor — Calidad B**

    Preparación destinada a facilitar ejercicios de concentración y estabilidad de canalización.

    <text color="secondary" size="sm">Lote piloto de dos unidades. Sus efectos numéricos deben medirse antes de usarse en combate.</text>
    <badge color="success">Fabricación lograda</badge>
  </box>
</row>

**Ana:** ¡¡¡LO CONSEGUIMOS!!!

**Rhys:** Es una preparación bastante más compleja que una poción básica.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡Y LA HAN FABRICADO USTEDES!!!

---

# 14:50 — ¡¡¡PRUEBAS DE EFECTOS!!!

Take prepara ensayos controlados.

No permitirá que sus compañeros prueben preparados inestables.

Primero verifica las muestras con Tasación V y realiza comprobaciones de compatibilidad.

Las preparaciones superan las pruebas iniciales, pero sus efectos son modestos.

### ¡Ensayo de Vigor!

Gareth utiliza una de las unidades aptas del lote, bajo supervisión, y realiza un ejercicio corto con su escudo.

<box border radius="lg" padding={3} gap={2}>
  **Tónico de Vigor Menor — Resultado**

  | Parámetro | Medición |
  |---|---|
  | Calidad | C |
  | Efecto | Menor desgaste durante esfuerzo |
  | Bonificación funcional | +5 % resistencia al cansancio físico |
  | Duración observada | 10 minutos |
  | Fuerza permanente | Sin cambios |
  | Unidades elaboradas | 2 |
  | Consumidas en ensayo | 1 |
  | **Restantes** | **1** |

</box>

**Gareth:** Siento que puedo mantener el entrenamiento sin perder el ritmo tan pronto.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTO PUEDE SER ÚTIL EN UNA MISIÓN LARGA!!!

**THE GAMER:** El tónico no sustituye descanso, HP ni defensa. Su beneficio se limita al esfuerzo físico observado.

---

### ¡Ensayo de Enfoque!

Rhys utiliza una unidad apta durante un ejercicio de magia luminosa de baja intensidad.

<box border radius="lg" padding={3} gap={2}>
  **Esencia de Enfoque Menor — Resultado**

  | Parámetro | Medición |
  |---|---|
  | Calidad | B |
  | Efecto | Mejor estabilidad en canalización fina |
  | Bonificación funcional | +6 pp en prueba de estabilidad |
  | Duración observada | 8 minutos |
  | Inteligencia permanente | Sin cambios |
  | Unidades elaboradas | 2 |
  | Consumidas en ensayo | 1 |
  | **Restantes** | **1** |

</box>

**Rhys:** ¡La esfera de luz se mantiene estable con menos correcciones!

**Ana:** ¡¡¡ESO TAMBIÉN PODRÍA SERVIRME A MÍ!!!

**Take:** ¡¡¡Y PARA NUESTRO CAÑÓN ARCANO, MAMI!!!

**THE GAMER:** Potencialmente. Primero deberás evaluar su compatibilidad con tus accesorios.

---

# 15:30 — ¡¡¡AHORA SÍ, EL EXPLOIT ALQUÍMICO!!!

Take coloca su Anillo Épico de Flujo de Maná y la Pulsera de Circulación Arcana B sobre la mesa.

**Take:** ¡¡¡SISTEMAAAA!!! ¡¡¡QUIERO INVESTIGAR SI PODEMOS HACER ALGO PARECIDO A SKYRIM!!!

**THE GAMER:** ¿Quieres comprobar si una potenciación alquímica puede alterar los efectos de tu equipo al desequiparlo y volverlo a equipar?

**Take:** ¡¡¡EXACTAMENTE!!!

**Rhys:** ¿Por qué debería aumentar un efecto simplemente por quitarse una pulsera?

**Take:** ¡¡¡POR ESO VAMOS A EXPERIMENTAR, PAPI!!!

Ana prepara una hoja para registrar los resultados.

## ¡Ensayo de sinergias!

Primero se mide la estabilidad de canalización sin accesorios.

Después se equipa la pulsera.

Luego se realiza una prueba compatible con una esencia de enfoque, registrando los efectos por separado.

Por último, Take retira y vuelve a colocar la pulsera, sin añadir otra dosis.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **Investigación: potenciación alquímica y equipo**

  | Configuración | Estabilidad adicional |
  |---|---:|
  | Sin accesorios | 0 pp |
  | Pulsera Arcana B | +5 pp |
  | Esencia de Enfoque B | +6 pp |
  | Ambas, prueba compatible | +11 pp |
  | Desequipar y reequipar | Permanece en +11 pp |

  <divider color="subtle"/>
  <row justify="between">
    **Multiplicación por reequipamiento**
    <text color="secondary">No detectada</text>
  </row>
  <row justify="between">
    **Compatibilidad temporal**
    <text color="success">Confirmada en el ensayo</text>
  </row>
  <text color="secondary" size="xs">La bonificación combinada corresponde a una prueba de estabilidad, no a un incremento general de atributos ni a la calidad de todas las pociones.</text>
</box>

**Take:** ¡¡¡MALDICIÓN!!! ¡¡¡NO TENEMOS EL EXPLOIT DE SKYRIM!!!

**THE GAMER:** No hemos encontrado ese comportamiento. Pero sí una combinación temporal útil.

**Take:** ¡¡¡ENTONCES NECESITAMOS UN VERDADERO EQUIPO DE ALQUIMISTA!!!

**THE GAMER:** Un conjunto encantado específicamente para mejorar la precisión de fabricación podría potenciar tus resultados. La calidad del equipo, su compatibilidad y los límites de cada efecto deberán investigarse.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUIERO DISEÑAR UN SET DE ALQUIMISTA B+, LUEGO A, LUEGO S!!!

*¡¡¡TIIIIIN!!!*

**Nuevo proyecto registrado: Conjunto del Maestro Alquimista.**

| Pieza propuesta | Función buscada |
|---|---|
| Guantes del Alquimista | Mejor dosificación |
| Delantal Rúnico | Protección y estabilidad |
| Gafas de Análisis Alquímico | Inspección de preparados, equipo de laboratorio únicamente |
| Broche de Catalización | Control de procesos |
| Herramientas encantadas | Reducción de pérdidas |

**Take:** ¡¡¡ESPERA!!! ¡¡¡YO NO USO LENTES!!!

**THE GAMER:** Corregido. La inspección se realizará mediante una lente de mesa o monocular de laboratorio, no gafas equipadas.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ASÍ SÍ!!!

---

# 16:15 — ¡¡¡HERBOLARIO ARCANO!!! ¡¡¡VAMOS AL HUERTO!!!

<AsyncImage query="peaceful anime fantasy medicinal herb garden wooden raised beds fantasy medieval town afternoon several adventurers tending plants watering and cultivating herbs soft golden sunlight" aspectRatio="16:9"/>

Take reúne a Ana, Gareth, Megan y Rhys.

**Take:** ¡¡¡PAPIS, MAMIS!!! ¡¡¡NO HEMOS TERMINADO NUESTRA MENSUAL!!!

**Ana:** ¡¡¡TENEMOS QUE HACER CUATRO SESIONES MÁS!!!

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡PERO NO VAMOS A FINGIR QUE CUATRO RIEGOS SEGUIDOS SON CUATRO SESIONES!!!

**THE GAMER:** Para contabilizar sesiones válidas, cada actividad debe representar un ciclo de trabajo verificable.

## ¡Sesión de cultivo 7 — Trasplante y acondicionamiento!

Take y Ana revisan el recipiente preparado el día anterior.

Comprueban el drenaje.

Después trasladan cuidadosamente un ejemplar de prueba a un recipiente más adecuado.

**QTE — Manipulación de raíces: A.**

**QTE — Preparación de sustrato: S.**

*¡TIN!*

**Cultivo: 6/10 → 7/10.**

---

## ¡Sesión de cultivo 8 — Control de humedad y seguimiento!

Más tarde, tras completar el intervalo de observación programado, Take revisa un sector distinto del huerto.

Utiliza el medio experimental de Lunaria en una parcela pequeña, dejando otra parcela como control.

Ana registra la humedad del sustrato.

**QTE — Registro: S.**

**QTE — Aplicación: A.**

*¡TIN!*

**Cultivo: 7/10 → 8/10.**

**Ana:** ¡¡¡TAKE!!! ¡¡¡SOLO NOS FALTAN DOS!!!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡Y MAÑANA PODRÍAMOS COMPLETARLAS SI LOS CULTIVOS NECESITAN EL SIGUIENTE TRABAJO!!!

**THE GAMER:** Correcto. No se acreditarán dos sesiones adicionales esta noche sin un nuevo ciclo de mantenimiento o investigación.

---

# 18:00 — ¡¡¡MAESTRO III: CIERRE DE LA SEGUNDA CLASE!!!

Take reúne nuevamente a sus compañeros.

**Take:** ¡¡¡PAPIIII!!! ¡¡¡QUIERO QUE CADA UNO ME DIGA QUÉ APRENDIÓ!!!

**Gareth:** Una poción de vigor puede ayudar con el desgaste físico, pero una concentración incorrecta puede arruinar el preparado.

**Megan:** Yo aprendí a reconocer los indicadores de estabilidad y a detectar errores de temperatura.

**Rhys:** Que debemos medir los efectos de una poción antes de asignarle bonificaciones.

**Ana:** ¡¡¡Y QUE UNA PLANTA PUEDE TENER VARIOS USOS DIFERENTES SI LOS DEMOSTRAMOS!!!

**Take:** ¡¡¡EXCELENTE!!! ¡¡¡LOS CUATRO HAN ENTENDIDO!!!

*¡¡¡TIIIIIN!!!*

## ¡Progresión de Alquimia de la PARTY!

<box border radius="xl" padding={3} gap={3}>
  **Progreso ganado durante la segunda sesión**

  | Integrante | Ganancia hoy en esta sesión | Acumulado de academia |
  |---|---:|---:|
  | Gareth | +16 pp | +38 pp |
  | Megan | +19 pp | +46 pp |
  | Rhys | +23 pp | +57 pp |
  | Ana | +25 pp | +63 pp |

  <divider color="subtle"/>
  **Estado de los cuatro:** Alquimia I, con progresión considerable hacia II.

  <text color="secondary" size="xs">El acumulado mostrado corresponde únicamente a estas dos sesiones de academia. Los porcentajes de Alquimia I previos a la academia siguen pendientes de conciliación; no se declara un nivel II sin verificar el umbral de cada compañero.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡ANA YA GANÓ SESENTA Y TRES PUNTOS DE PROGRESO EN LA ACADEMIA!!!

**Ana:** ¡¡¡QUIERO SEGUIR ESTUDIANDO CONTIGO!!!

**Take:** ¡¡¡Y YO CONTIGO, MAMI!!!

**Rhys:** Deberíamos preparar una tercera sesión mañana, después de practicar nuestras recetas individuales.

**Gareth:** Me parece bien.

**Megan:** ¡¡¡PERO QUIERO PREPARAR MI POCIÓN DE AGILIDAD!!!

**Take:** ¡¡¡LO HAREMOS!!! ¡¡¡YA TENEMOS LOS LIBROS!!!

---

# ¡¡¡AUDITORÍA DE EXP Y GASTOS!!!

<box border radius="xl" padding={3} gap={3}>
  **EXP de Take**

  | Actividad | EXP |
  |---|---:|
  | EXP anterior | 4.853 |
  | Investigación de dos fórmulas piloto | +210 |
  | Investigación de sinergias | +120 |
  | Maestro III y estudio cooperativo | +120 |
  | Dos sesiones de cultivo | +100 |
  | **EXP actual** | **5.403/6.050** |

  <divider color="subtle"/>
  **Experiencia personal de la PARTY**

  | Integrante | EXP anterior | Ganada | Actual |
  |---|---:|---:|---:|
  | Gareth | 904 | +180 | 1.084/1.400 |
  | Megan | 317 | +170 | 487/1.350 |
  | Rhys | 567 | +190 | 757/1.300 |
  | Ana | 809 | +210 | 1.019/1.200 |

  <text color="secondary" size="xs">Las EXP mostradas incluyen el progreso normal de esta jornada; no se añade otro bono de PARTY Growth sobre el total completo. Cualquier objetivo elegible adicional deberá liquidarse expresamente.</text>
</box>

<box border radius="lg" padding={3} gap={2}>
  **Contabilidad del 9 de Estival**

  | Movimiento | Cobres |
  |---|---:|
  | Saldo al iniciar la tarde | 114.639 |
  | Ingredientes comunes y frascos de ensayo | −420 |
  | **Saldo actual** | **114.219** |

  <divider color="subtle"/>
  **Inventario alquímico nuevo**

  | Preparado | Fabricado | Utilizado | Restante |
  |---|---:|---:|---:|
  | Tónico de Vigor Menor C | 2 | 1 | 1 |
  | Esencia de Enfoque Menor B | 2 | 1 | 1 |

  <caption>Los libros y gastos de la academia matutina ya estaban pagados. Las dos preparaciones restantes se conservan identificadas y selladas.</caption>
</box>

---

# 19:00 — ¡¡¡EL SISTEMA TIENE BUENAS NOTICIAS!!!

*¡¡¡TIIIIIN!!!*

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">THE GAMER — OBJETIVOS DEL DÍA</text>
  <title color="#FFFFFF" size="xl" textAlign="center">¡PROGRESO ALQUÍMICO!</title>
  <divider color="#45536A"/>
  | Objetivo | Estado |
  |---|---|
  | Fabricar un tónico no restaurador | Completado |
  | Fabricar una esencia de enfoque | Completado |
  | Investigar sinergias con equipo | Completado |
  | Continuar Maestro III | Completado |
  | Avanzar cultivo mensual | Completado |
  | Alquimia II de toda la PARTY | Pendiente |
  | Cerrar Herbolario Arcano | Pendiente |

  <divider color="#45536A"/>
  <row justify="between"><text color="#CBD5E1">Take · Nivel</text><text color="#FFFFFF">46</text></row>
  <row justify="between"><text color="#CBD5E1">Take · EXP</text><text color="#6EE7B7">5.403/6.050</text></row>
  <row justify="between"><text color="#CBD5E1">Alquimia VI</text><text color="#FFFFFF">84 %</text></row>
  <row justify="between"><text color="#CBD5E1">Monedas</text><text color="#FFFFFF">114.219 C</text></row>
  <row justify="between"><text color="#CBD5E1">Sellos</text><text color="#FFFFFF">13</text></row>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡NOS FALTAN SEISCIENTOS CUARENTA Y SIETE EXP PARA EL NIVEL CUARENTA Y SIETE!!!

**THE GAMER:** Correcto.

**Take:** ¡¡¡Y ALQUIMIA VI YA ESTÁ AL OCHENTA Y CUATRO POR CIENTO!!!

**THE GAMER:** Una tercera sesión bien ejecutada podría acercarte aún más a Alquimia VII.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESTO ES UN PROGRESO BRUTAL!!!

---

# ¡¡¡QUEST LOG MENSUAL ACTUALIZADO!!!

<box background="#111827" theme="dark" radius="xl" padding={3} gap={3}>
  <text color="#F1C978" weight="medium" textAlign="center">HERBOLARIO ARCANO</text>
  <title color="#FFFFFF" size="xl" textAlign="center">¡CASI COMPLETADA!</title>
  {@body const goals=[{n:"Especies identificadas",v:12,m:12},{n:"Pruebas de Paladar",v:20,m:20},{n:"Plantas recolectadas",v:100,m:100},{n:"Sesiones de cultivo",v:8,m:10},{n:"Usos botánicos nuevos",v:3,m:3}]}
  {#each goals as g}
    <box gap={1} key={g.n}>
      <row justify="between" align="center">
        <text color="#FFFFFF" size="sm">{g.n}</text>
        <text color={g.v===g.m?"#86EFAC":"#F1C978"} weight="medium" tabularNums>{g.v}/{g.m}</text>
      </row>
      <box height="7px" radius="full" clip background="#374151">
        <box height="100%" width={`${g.v/g.m*100}%`} background={g.v===g.m?"#36A876":"#CF9C4F"}/>
      </box>
    </box>
  {/each}
  <divider color="#45536A"/>
  <text color="#CBD5E1">**Pendiente:** dos sesiones de cultivo. La recompensa mensual aún no se ha cobrado.</text>
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡MAÑANA LA TERMINAMOS!!!

**Ana:** ¡¡¡YO TE AYUDO!!!

**Take:** ¡¡¡TRATO HECHO, MAMI!!!

---

## ¿Qué hacemos esta noche y mañana?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Meditación y descansar!",d:"Cerrar el día, revisar diarias y preparar las dos sesiones finales de cultivo para mañana."},
    {n:"2",t:"¡Estudiar para Alquimia VII!",d:"Utilizar M1, los cuatro manuales y una sesión de investigación teórica antes de dormir."},
    {n:"3",t:"¡Perfeccionar las pociones de atributos!",d:"Estudiar la receta de Agilidad de Megan y la de Flujo Sereno de Ana, sin improvisar sus efectos."},
    {n:"4",t:"¡Entrenar nuestro Cañón Arcano!",d:"Practicar Descarga Arcana I y Misiles ×8 en el campo de entrenamiento antes de meditar."},
    {n:"5",t:"¡¡¡TODO COMBINADO Y CERRAR LA MENSUAL MAÑANA!!!",d:"Estudio de alquimia, planificación de nuevas pociones, entrenamiento mágico limitado, meditación, descanso y cultivo final al día siguiente."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} onClick={()=>GenUI.issueNewTurn(o.n)}>
      <row align="center" gap={3}>
        <box size="40px" radius="md" background="surface-secondary" align="center" justify="center"><title size="lg">{o.n}</title></box>
        <box flex="1" gap={1}>
          **{o.t}**
          <text color="secondary" size="sm">{o.d}</text>
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
    </pressable>
  {/each}
</box>

**THE GAMER:** «Take y su PARTY han fabricado sus primeras preparaciones alquímicas de apoyo, comprobado sus efectos y avanzado las habilidades de Alquimia. El experimento de reequipamiento no produjo multiplicación de bonificaciones, pero confirmó compatibilidad temporal entre una esencia y la Pulsera Arcana. Herbolario Arcano progresa hasta ocho sesiones de cultivo, con dos pendientes».

<text color="secondary" size="xs">Partida detenida: 9 de Estival, Año 1, 19:00. Take Nv. 46, EXP 5.403/6.050, Alquimia VI · 84 %, 114.219 C, trece sellos. PARTY en Cernova. Herbolario Arcano: 8/10 sesiones de cultivo.</text>

---

*This file was created with GPTAha Free. [Upgrade to remove this notice →](https://www.gptaha.com/pricing?utm_source=export_watermark)*
