> Exported with **GPTAha Free**. [Remove watermark & unlock unlimited exports →](https://www.gptaha.com/pricing?utm_source=export_watermark)

# Cargar y auditar núcleo

**User:**

carga el nucleo y prueba como esta [https://drive.google.com/drive/folders/1SOauECiA2czecP_I4USssEOArxzxFC93](https://drive.google.com/drive/folders/1SOauECiA2czecP_I4USssEOArxzxFC93) , tmb te comparto el MD de todo lo jugado en el otro chat para no perderlo

---

**Assistant:**

Voy a revisar la estructura y los archivos del núcleo en Drive, y contrastarlos con el MD que acabas de compartir. Buscaré especialmente el último punto jugado, las estadísticas, las misiones, los personajes y las macros, para detectar diferencias sin avanzar la historia ni modificar el núcleo.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Auditoría del Núcleo · 9 de noviembre de 2026</text>

<badge color="success"><icon name="check-circle" inline size="xs"/> Acceso a Google Drive confirmado</badge>

He conseguido acceder al [Núcleo oficial de Take en Google Drive](https://drive.google.com/drive/folders/1SOauECiA2czecP_I4USssEOArxzxFC93) y leer sus archivos principales actualizados. También he abierto el MD que compartiste, que contiene aproximadamente **63 050 líneas y 2,2 MB de historial de juego**.

La primera comprobación es positiva: **el Núcleo ya reconoce el avance hasta el 15 de Solalto, Año 1**, en lugar del antiguo guardado del 22 de Floris.

## 1. Estado de la partida recuperado

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs" weight="medium">GUARDADO RECTOR</text>
      <title size="xl">15 de Solalto · Año 1</title>
      **15:20 — Patio de entrenamiento, Cernova**
    </box>
    <icon name="shield-check" size="2xl" color="success"/>
  </row>
  <divider color="subtle"/>
  <grid columns={2} gap={3}>
    {#each [{n:"Nivel",v:"36"},{n:"EXP",v:"4.478 / 4.550"},{n:"HP",v:"501 / 510"},{n:"MP",v:"146 / 425"},{n:"Gremio",v:"Rango D"},{n:"Puntos libres",v:"0"}] as s}
      <grid-item>
        <box background="surface-secondary" padding={3} radius="lg" gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <title size="lg" tabularNums>{s.v}</title>
        </box>
      </grid-item>
    {/each}
  </grid>
  <text color="secondary" weight="medium" size="xs">ATRIBUTOS BASE</text>
  <grid columns={4} gap={2}>
    {#each [{n:"FUE",v:31},{n:"VIT",v:34},{n:"AGI",v:43},{n:"INT",v:47},{n:"PER",v:48},{n:"SUE",v:45},{n:"VOL",v:34}] as s}
      <grid-item>
        <box align="center" background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="2xs">{s.n}</text>
          **{s.v}**
        </box>
      </grid-item>
    {/each}
  </grid>
  <caption>AGI equipada: 44. Faltan únicamente 72 EXP para el nivel 37.</caption>
</box>

El punto de reanudación coincide entre el archivo `01_PRESENTE_Y_CONTINUIDAD.md` y el final del MD compartido.

**No he avanzado la partida, gastado recursos ni alterado las decisiones pendientes.**

## 2. Prueba de funcionamiento del Núcleo

He contrastado las reglas actuales con los módulos de mecánicas, habilidades, personajes, historia y macros.

| Componente | Resultado |
|---|---|
| Guardado del 15 de Solalto | <text color="success" weight="medium">Correcto</text> |
| Estadísticas de Take | <text color="success" weight="medium">Coinciden</text> |
| Macros originales F1–F5, O1–O6, R1, T1 y Mesa Viva | <text color="success" weight="medium">Conservadas</text> |
| Macros F2-C, E1, P1 y M1 | <text color="success" weight="medium">Integradas</text> |
| Progresión de Gareth, Megan y Rhys | <text color="success" weight="medium">Registrada</text> |
| Misiones diarias, semanales y mensuales | <text color="success" weight="medium">Conciliadas al corte</text> |
| Inventario y economía | <text color="warning" weight="medium">Parcialmente conciliados</text> |
| Historia anterior | <text color="success" weight="medium">Conservada como historial</text> |
| Transcripción íntegra del último tramo en Drive | <text color="warning" weight="medium">No incorporada íntegramente</text> |

### Prueba de las nuevas macros

<box border radius="lg" padding={3} gap={3}>
  <row justify="between" align="center">
    **M1 — Maestro / Estudio Cooperativo**
    <badge color="success">Validada</badge>
  </row>
  <box background="surface-secondary" padding={3} radius="lg" align="center" gap={2}>
    **Estudiar + Observe VI + Tasación V**
    <icon name="arrow-down" color="secondary"/>
    **Maestro III · Enseñanza · Coestudio Grupal**
    <icon name="arrow-down" color="secondary"/>
    **Demostración · Práctica · QTE**
    <icon name="arrow-down" color="secondary"/>
    **Evaluación y progreso individual**
  </box>
  La macro se activa al estudiar, enseñar o entrenar a compañeros. Respeta el tiempo, el consumo de recursos y la autonomía de cada personaje.
  <divider/>
  <row justify="between" align="center">
    **P1 — Coordinación de PARTY**
    <badge color="success">Validada</badge>
  </row>
  | Función | Estado |
  |---|---|
  | Enlace Táctico I | 8 MP · 12 m · 5 min |
  | Gamer's Party Growth I | Radio de 30 m |
  | EXP adicional por combate elegible | 40 % |
  | EXP adicional por misión compartida | 25 % |
  | HUD enemigo compartido | Sí, bajo condiciones |
</box>

La regla esencial se conserva: **Take es el único usuario de THE GAMER**. Sus compañeros pueden beneficiarse de las funciones compartidas sin obtener acceso completo al Sistema.

## 3. PERSONAJES — Comprobación

<box gap={2}>
  {#each [{n:"Gareth",lv:18,d:"Defensor y escudo. Prioriza VIT y VOL."},{n:"Megan",lv:16,d:"Especialista en magia de viento."},{n:"Rhys",lv:15,d:"Especialista en magia de luz."},{n:"Ana",lv:12,d:"Futura aventurera. Estudiar Asistido es una habilidad propia."}] as p}
    <row align="center" justify="between" border={{bottom:{size:1,color:"subtle"}}} padding={{y:2}}>
      <box gap={1} flex="1">
        **{p.n}**
        <text color="secondary" size="sm">{p.d}</text>
      </box>
      <text weight="medium" tabularNums>Nv. {p.lv}</text>
    </row>
  {/each}
</box>

Ilinca y Doru permanecen dedicados a sus profesiones. No los incluiré en expediciones ni combates por el solo hecho de figurar históricamente dentro de la PARTY.

También he comprobado que Rada y Sabina siguen en Vălgrad y que **Rada desconoce el nombre real de Take y la existencia de THE GAMER**.

## 4. Problemas detectados y recomendaciones

El núcleo está operativo como referencia de continuidad, pero encontré aspectos que conviene mejorar antes de la próxima consolidación.

<box gap={3}>
  <row align="start" gap={2}>
    <icon name="alert-triangle" color="warning" size="lg"/>
    <box flex="1" gap={1}>
      **El índice histórico conserva un punto de continuación antiguo.**

      `FUENTES/AÑO_1/00_INDICE_AÑO_1.md` todavía señala opciones pendientes del 22 de Floris. La adenda de Solalto aclara que el presente está en el archivo 01, pero convendría actualizar también esa referencia para evitar retrocesos.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={2}>
    <icon name="alert-triangle" color="warning" size="lg"/>
    <box flex="1" gap={1}>
      **Quedan diferencias entre los registros históricos y los actuales de personajes.**

      En el módulo 07, las tablas anteriores todavía identifican a Ilinca y Doru como integrantes de PARTY. La actualización del 15 de Solalto los excluye correctamente del combate. Debemos aplicar siempre el corte más reciente.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={2}>
    <icon name="alert-triangle" color="warning" size="lg"/>
    <box flex="1" gap={1}>
      **La historia completa posterior al 22 de Floris todavía no está archivada íntegramente en las fuentes de Drive.**

      El archivo de Solalto contiene un resumen de los capítulos recientes, mientras que el MD que me compartiste conserva el texto detallado. Ese MD es especialmente valioso para reconstruir diálogos, decisiones y acontecimientos que no figuran en el resumen.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={2}>
    <icon name="info" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Inventario y contabilidad con partidas pendientes.**

      El núcleo reconoce correctamente que ciertas existencias de carne, alimentos y otros materiales carecen de una conciliación física definitiva. No debemos convertir saldos históricos en existencias actuales sin evidencia.
    </box>
  </row>
</box>

También encontré el respaldo ZIP y el manifiesto SHA-256. Confirmé su presencia, pero **no he completado una validación criptográfica de sus contenidos**. La prueba realizada ha sido documental y de coherencia de reglas, no una ejecución real del motor ni de los combates.

## 5. Último estado de misiones

| Registro | Situación |
|---|---|
| Diarias del 15 de Solalto | 2/3 cobradas |
| Diaria difícil | Pendiente |
| Recompensa diaria difícil | 683 EXP + 1 sello |
| Semanal principal | Completada y cobrada |
| Semanal extraordinaria | Completada y cobrada |
| Mensual | Completada y cobrada |
| Sellos disponibles | 13 |
| Maestro | III · 6 % |
| INVENTORY | IV · 104 casillas |

El registro también conserva los cofres épicos y legendarios sellados, los materiales consumidos durante los experimentos y la lanza normal original de Take, que todavía no ha sido reemplazada.

## 6. Punto de continuación protegido

<box border radius="xl" padding={3} gap={2}>
  <text color="secondary" weight="medium" size="xs">THE GAMER · ESCENA CONGELADA</text>
  **15 de Solalto · Año 1 · 15:20**

  Patio de entrenamiento de Cernova. Take está junto a Gareth, Megan y Rhys después de desarrollar Guardia del Vendaval Luminoso I. Conversan sobre el futuro crecimiento del equipo.

  Quedan abiertas las decisiones originales:

  {@body const choices=[["1","Probar el HUD compartido"],["2","Meditar y completar la diaria difícil"],["3","Entrenar Maestro III mediante M1"],["4","Planificar la expedición goblin"],["5","Conversar y descansar con la PARTY"]]}
  <box gap={2}>
    {#each choices as c}
      <pressable key={c[0]} direction="row" align="center" justify="between" padding={3} border radius="lg" onClick={()=>GenUI.issueNewTurn("Continuemos THE GAMER desde el guardado del 15 de Solalto Año 1, 15:20. Elijo "+c[0]+": "+c[1])}>
        <row align="center" gap={3}>
          <box background="surface-secondary" size="32px" radius="md" align="center" justify="center">
            **{c[0]}**
          </box>
          <text weight="medium">{c[1]}</text>
        </row>
        <icon name="chevron-right" color="secondary"/>
      </pressable>
    {/each}
  </box>
</box>

**Conclusión:** el Núcleo ha superado las comprobaciones principales de continuidad y mecánicas. Podemos retomarlo desde el punto correcto usando Drive como referencia operativa y el MD como respaldo detallado de lo jugado.

Mi recomendación es incorporar posteriormente la transcripción completa al archivo histórico de Solalto, sin sustituir el guardado actual ni duplicar acontecimientos. Así tendremos tanto el estado consolidado como la historia original para consultar cuando aparezcan dudas.

---

**User:**

Inventario y economía

Parcialmente conciliados

Historia anterior

Conservada como historial

Transcripción íntegra del último tramo en Drive

No incorporada íntegramente 
vamos a arreglarlo, el nucleo solo tiene creo actualizaciones de macros e historia, para k puedas continuar te comparti el MD para que sepas como estaba todo..

---

**Assistant:**

Entendido. El MD es la fuente principal para reconstruir lo que realmente jugamos; el Núcleo de Drive debe quedar como el registro consolidado, no reemplazar esos acontecimientos con resúmenes.

Voy a revisar el MD completo, conciliar inventario, dinero, equipo, recompensas y cronología, y preparar la actualización del Núcleo conservando el guardado del 15 de Solalto a las 15:20. No avanzaré la partida.

---

**Assistant:**

La revisión del MD ya confirma algo importante: parte de lo que parecía “faltante” sí se había conciliado durante la partida, especialmente los dos lotes de jabalí, los materiales consumidos y el último saldo de dinero. El problema es que esa información quedó dispersa entre escenas y paneles, y no toda pasó al registro consolidado de Drive.

Voy a preservar la transcripción íntegra como fuente y separar los saldos confirmados de los que siguen sin comprobación, sin inventar ventas ni reponer objetos gastados.

---

**Assistant:**

# THE GAMER — Núcleo actualizado

<badge color="success"><icon name="check-circle" inline size="xs"/> Archivos guardados y verificados en Drive</badge>

He incorporado al Núcleo dos archivos nuevos utilizando el MD original como fuente. **La partida sigue detenida el 15 de Solalto, Año 1, a las 15:20.**

## Archivos incorporados

<box gap={3}>
  <row align="start" gap={3}>
    <icon name="book-open" color="secondary" size="xl"/>
    <box flex="1" gap={1}>
      **<Link url="https://drive.google.com/file/d/1hkvvbZ6smjjAxeZJV8mZfxzbfh900MaD/view" title="Transcripción íntegra — 29 Floris a 15 Solalto"/>**

      Se han conservado las 63 050 líneas del MD, incluidos diálogos, decisiones, combates, recompensas, inventarios y escenas. Ya está dentro de `FUENTES/AÑO_1/06_SOLALTO/`.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <icon name="clipboard-check" color="secondary" size="xl"/>
    <box flex="1" gap={1}>
      **<Link url="https://drive.google.com/file/d/1qsgHyuWJ2GKBekEUKzS5-DzgsdSLPcc4/view" title="10 — Auditoría de inventario y economía"/>**

      He creado un módulo complementario con los saldos confirmados, materiales consumidos, equipo, carne de jabalí, gacha y diferencias todavía pendientes de comprobación.
    </box>
  </row>
</box>

## Estado económico recuperado

<box border radius="lg" padding={3} gap={2}>
  <text color="secondary" size="xs">ÚLTIMO SALDO REGISTRADO EN EL MD</text>
  <title size="2xl" tabularNums>113 O · 1 P · 98 C</title>
  <text color="secondary">Equivalente a S/ 9 055,84</text>
  <divider color="subtle"/>
  | Registro | Situación |
  |---|---|
  | INVENTORY IV | 104 casillas |
  | Carne antigua de Floris | 48 kg, último saldo histórico |
  | Carne de Cernova asignada a Take | 12 kg, pendiente de inspección |
  | Salchichas comerciales disponibles confirmadas | 0 |
  | Diferencia histórica de salchichas | 15 unidades sin conciliar |
  | Sellos gacha | 13 |
  | Chaleco B+ | 42/80 |
  | Brazales B+ | 58/85 |
  | Lanza | Normal, sin mejoras |
</box>

La auditoría preserva los registros que sí estaban confirmados. No he inventado movimientos para cerrar las diferencias históricas. El saldo monetario corresponde al último panel de la partida, aunque todavía no está comprobado mediante un arqueo completo de todas las transacciones.

## Cómo continuaremos

A partir de ahora usaré el archivo `01_PRESENTE_Y_CONTINUIDAD.md` para el estado actual, el nuevo módulo `10` para las cuentas y el inventario, y la transcripción completa para recuperar detalles narrativos o comprobar decisiones anteriores.

**Queda una mejora documental pendiente:** actualizar el índice y el `LEEME.md` originales para que enlacen expresamente estos dos archivos. No he modificado esos archivos existentes.

El cambio importante ya está realizado: **la historia detallada de este tramo está dentro del Núcleo en Drive**, no solamente en el chat. Así podremos consultar el desarrollo real de la partida sin reconstruir los acontecimientos a partir de recuerdos o resúmenes incompletos.

[Descargar auditoría de inventario y economía](sandbox:/mnt/data/10_AUDITORIA_INVENTARIO_ECONOMIA_SOLALTO15.md)

[Descargar transcripción íntegra](sandbox:/mnt/data/TRANSCRIPCION_INTEGRA_FLORIS29_A_SOLALTO15.md)

---

**User:**

que opcines tengo para continuar?

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 250 · 15 de Solalto, Año 1 · 15:20</text>

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" weight="medium" size="xs">JHONATAN / TAKE</text>
      <title size="xl">Nivel 36 · Gremio D</title>
      <text color="secondary" size="sm">Patio de entrenamiento, Cernova</text>
    </box>
    <badge>Escena pausada</badge>
  </row>
  <grid columns={3} gap={3}>
    {#each [{n:"HP",v:"501/510"},{n:"MP",v:"146/425"},{n:"EXP",v:"4.478/4.550"}] as s}
      <grid-item>
        <text color="secondary" size="xs">{s.n}</text>
        <text weight="medium" tabularNums>{s.v}</text>
      </grid-item>
    {/each}
  </grid>
  <box background="surface-secondary" radius="md" padding={2}>
    <text size="sm" weight="medium" textAlign="center">¡Solo faltan 72 EXP para alcanzar el nivel 37!</text>
  </box>
</box>

Gareth, Megan y Rhys descansan junto a Take después de ejecutar por primera vez **Guardia del Vendaval Luminoso I**. La conversación sobre el crecimiento del equipo acaba de terminar.

THE GAMER permanece atento, esperando tu próxima decisión.

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",tipo:"Buena",t:"Compartir el HUD con nuestros compañeros",d:"Probar Enlace Táctico I con Gareth, Megan y Rhys. Comprobar qué pueden ver, cómo funciona la barra de HP y cuánto maná consume.",ico:"eye"},
    {n:"2",tipo:"Neutral",t:"Meditación y misión diaria difícil",d:"Entrenar magia, lanza y meditación para completar la diaria pendiente. Sus 683 EXP permitirían superar el umbral del nivel 37.",ico:"sparkles"},
    {n:"3",tipo:"Especial",t:"Activar M1 — Maestro III",d:"Enseñar y estudiar con los tres compañeros, revisar sus habilidades, entrenar sus técnicas individuales y hacer progresar Maestro III.",ico:"graduation-cap"},
    {n:"4",tipo:"Aventura",t:"Preparar la expedición contra goblins",d:"Analizar el informe de Gwen, estudiar el Bestiario Goblin A y preparar una posible misión de rango D, sin aceptar contratos todavía.",ico:"swords"},
    {n:"5",tipo:"Automática",t:"Jornada completa de crecimiento",d:"Combinar HUD compartido, entrenamiento con M1, práctica de PARTY y meditación. Administrar el MP y detenernos ante decisiones importantes.",ico:"calendar-check"}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo la opción "+o.n+" — "+o.t+". Continúa desde el 15 de Solalto, Año 1, 15:20, respetando el Núcleo y sus macros.")}>
      <row align="center" gap={3}>
        <box background="surface-secondary" radius="md" size="44px" align="center" justify="center">
          <icon name={o.ico} size="lg"/>
        </box>
        <box flex="1" gap={1}>
          <row align="center" gap={2}>
            <text color="secondary" size="2xs" weight="medium">{o.n} · {o.tipo}</text>
          </row>
          **{o.t}**
        </box>
        <icon name="chevron-right" color="tertiary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

Puedes **combinar varias opciones**, por ejemplo `1 + 3 + 2`, para probar el HUD, enseñar a nuestros compañeros y después meditar.

Las macros 2.1 se activarán automáticamente según la actividad, con sus respectivos QTE, EXP, progresión de habilidades y consumo de recursos.

**Hora actual de la partida: 15:20.** No avanzará hasta tu elección.

---

**User:**

3 pero para ello vamos a ir a la libreria a comprar libros, para que entienda la idea. .... tambien 1 y 4 (recupera al personaje de la libreria k take le compraba libros al princpio) llamar a anita para que se una al estudio

---

**Assistant:**

Voy a recuperar al librero de las primeras etapas de Take y comprobar dónde estaba su tienda. Después continuaré con la visita para comprar material de estudio, invitar a Anita y preparar las macros M1 y P1 junto con la investigación sobre los goblins, respetando el tiempo y el dinero de la partida.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 251 · ¡El regreso a la librería de Edmund!</text>

<row gap={2} align="center" wrap="wrap">
  <badge>15 de Solalto · Año 1</badge>
  <badge color="success">Opciones 3 + 1 + 4 combinadas</badge>
</row>

<AsyncImage query="cozy medieval eastern european fantasy bookshop dark wooden shelves leather bound books warm golden afternoon sunlight antique globes parchment magical realism cinematic interior" aspectRatio="16:9"/>

## 15:20 — Patio de entrenamiento de Cernova

El viento mueve suavemente las hojas de los árboles. Gareth está sentado sobre un banco, limpiando su escudo. Megan repasa mentalmente los movimientos de la nueva técnica grupal, mientras Rhys observa los pequeños destellos de luz que todavía aparecen entre sus dedos.

Take permanece pensativo.

**THE GAMER:**

*«La macro M1 — Maestro / Estudio Cooperativo está disponible. Puedes continuar enseñando las técnicas que ya conoces o ampliar tu repertorio mediante nuevas fuentes de conocimiento».*

**Take:** ¡Papi, acabas de darme una idea!

**THE GAMER:** Eso suele preceder a una nueva inversión.

**Take:** ¡JAJAJA! ¡Exactamente! ¿De qué sirve tener MAESTRO si solo les enseño lo que yo sé? ¡Necesitamos libros! ¡Muchos libros!

**Megan:** ¿Libros?

**Take:** ¡Sí! ¡Vamos a estudiar juntos! Magia de viento, luz, defensa, coordinación... ¡Y vamos a investigar a esos malditos goblins!

**Rhys:** Es una buena idea. Podríamos entender mejor por qué nuestra formación funcionó.

**Gareth:** Mientras los libros no sustituyan el entrenamiento con escudo, cuenta conmigo.

**Take:** ¡Tranquilo, Gareth! ¡Vas a estudiar y a recibir golpes! ¡Educación completa!

Gareth suelta una carcajada.

**Megan:** ¿Y dónde encontraremos esos libros?

Take sonríe.

**Take:** ¡Conozco al hombre indicado!

---

## 15:30 — ¡Anita también viene!

Antes de dirigirse a la librería, Take pasa por *La Vela de Abedul* con sus tres compañeros.

Encuentra a Ana ocupada con sus actividades, revisando sus apuntes.

**Take:** ¡¡¡ANITAAAA!!!

Ana levanta la cabeza.

**Ana:** ¡¿Qué pasó, Take?!

**Take:** ¡Hoy vamos a formar una academia! ¡Necesito a mi mejor estudiante!

Ana deja su pluma sobre la mesa.

**Ana:** ¿Una academia?

**Take:** Bueno, todavía no tenemos edificio, ni profesores con títulos, ni siquiera mesas suficientes... ¡pero tenemos entusiasmo!

**Ana:** ¡JAJAJA! ¿Qué vamos a estudiar?

**Take:** Magia, formación de equipos, criaturas y cualquier cosa interesante que podamos encontrar. Además, quiero que uses tu Estudiar Asistido. Quizá podamos descubrir cómo combinarlo con mi manera de enseñar.

Ana contempla a Gareth, Megan y Rhys.

**Ana:** ¿Puedo estudiar con todos ustedes?

**Megan:** ¡Claro!

**Rhys:** Sería interesante comparar nuestras técnicas.

**Ana:** ¡Entonces voy! Solo déjame guardar mis apuntes.

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="users" color="success"/>
    **GRUPO DE ESTUDIO CONFORMADO**
  </row>
  | Integrante | Nivel | Especialidad |
  |---|---:|---|
  | Take | 36 | Maestro III · Lancero arcano |
  | Gareth | 18 | Escudo y defensa |
  | Megan | 16 | Magia de viento |
  | Rhys | 15 | Magia de luz |
  | Ana | 12 | Agua, luz, alquimia y Estudiar Asistido |
</box>

Ilinca y Doru continúan con sus propias ocupaciones. No tienen obligación de asistir ni se les incorpora al equipo de combate.

---

## 15:50 — ¡EDMUND FLETCHER!

<row align="start" gap={3}>
  <AsyncImage query="elderly medieval fantasy bookseller scholarly man dark gray hair neat trimmed beard round spectacles brown waistcoat standing in warm wood bookshop portrait realistic" aspectRatio="3:4" maxWidth="136px"/>
  <box flex="1" gap={1}>
    **<Entity category="fictional_character" value="Edmund Fletcher"/>**

    <text color="secondary" size="sm">Librero de Cernova · Contacto de los primeros días de Take</text>

    Edmund tiene el cabello gris oscuro, barba cuidadosamente recortada y gafas redondas. Es un comerciante culto, pragmático y acostumbrado a las peculiares negociaciones de Take.

    <text color="secondary" size="xs">Recuperado del historial original del primer día de Albor.</text>
  </box>
</row>

La campanilla de la librería suena al abrirse la puerta.

Detrás del mostrador, un hombre de cabello gris revisa un libro de cuentas.

**Edmund:** Buenas tar...

Levanta los ojos.

**Edmund:** ¡Pero si es el muchacho de los libros estropeados!

**Take:** ¡¡¡EDMUND!!! ¡MI LIBRERO FAVORITO!

**Edmund:** ¿Sigo siendo el único librero al que visitas?

**Take:** ¡Eso significa que tienes el cien por ciento de mi fidelidad comercial!

Edmund se echa a reír.

**Edmund:** Veo que sigues siendo igual de descarado.

**Take:** ¡Y ahora tengo dinero!

Edmund mira a los cuatro jóvenes detrás de Take.

**Edmund:** Eso me preocupa todavía más. Antes querías llevarte cinco libros incompletos por once cobres. ¿Ahora vienes a comprar toda mi tienda?

**Take:** ¡No toda! ¡Solo la sección educativa!

**Edmund:** Eso no me tranquiliza.

Ana intenta contener la risa.

### Un recuerdo de los primeros días

Take observa las estanterías.

Recuerda aquel primer día en Cernova, cuando apenas tenía unas monedas y descubrió que podía adquirir conocimientos leyendo libros deteriorados.

Aquel cuaderno incompleto de conservación vegetal que le costó tres cobres fue uno de sus primeros experimentos con THE GAMER.

Ahora es nivel 36.

Y ha regresado con cuatro compañeros a los que quiere enseñar.

**Take (pensando):** *Quién diría que volveríamos aquí, papi.*

**THE GAMER:** *«El aprendizaje fue una de tus primeras herramientas de progresión. Ahora puedes utilizarlo para desarrollar a otros».*

---

## 16:05 — El catálogo de Edmund

**Take:** Edmund, necesito libros para enseñar. No tienen que ser nuevos, pero sí deben conservar sus partes importantes.

**Edmund:** Entonces no buscas simples manuales. Buscas textos que permitan estudiar, practicar y comprobar resultados.

**Take:** ¡¡¡EXACTAMENTE!!!

Edmund selecciona varias obras de sus estanterías.

<box border radius="xl" padding={3} gap={3}>
  **CATÁLOGO DE ESTUDIO — CERNOVA**

  <row align="start" gap={3}>
    <AsyncImage query="aged medieval fantasy leather-bound handbook with embossed shield symbol on wooden table" aspectRatio="3:4" maxWidth="90px"/>
    <box flex="1" gap={1}>
      **Fundamentos de Guardia y Formaciones**

      <text color="secondary" size="sm">Defensa, distribución de posiciones, protección mutua y ejercicios de escudo.</text>
      <row justify="between" align="center">
        <text weight="medium">2 P · 80 C</text>
        <badge>Usado</badge>
      </row>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="aged medieval spellbook embossed wind swirl and radiant sun symbols fantasy manuscript brown leather" aspectRatio="3:4" maxWidth="90px"/>
    <box flex="1" gap={1}>
      **Convergencia Elemental: Viento, Luz y Agua**

      <text color="secondary" size="sm">Teoría de canalización, compatibilidad elemental y ejercicios de cooperación.</text>
      <row justify="between" align="center">
        <text weight="medium">3 P · 60 C</text>
        <badge>Intermedio</badge>
      </row>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <AsyncImage query="medieval dark green bestiary field guide goblin silhouette ink illustration weathered leather-bound book fantasy" aspectRatio="3:4" maxWidth="90px"/>
    <box flex="1" gap={1}>
      **Bestiario de las Tierras Fronterizas — Goblins y Grupos Hostiles**

      <text color="secondary" size="sm">Huellas, organización, comportamiento, refugios y tácticas documentadas de criaturas.</text>
      <row justify="between" align="center">
        <text weight="medium">4 P · 20 C</text>
        <badge>Especializado</badge>
      </row>
    </box>
  </row>
  <divider/>
  <row justify="between" align="center">
    **Precio del conjunto**
    <title size="lg">10 P · 60 C</title>
  </row>
  <caption>Precios ofrecidos por Edmund en esta visita; las obras deberán estudiarse para comprobar su utilidad real.</caption>
</box>

Take toma el manual de formaciones y lo abre.

Las páginas muestran dibujos de escudos, desplazamientos y esquemas de protección de grupos pequeños.

**Gareth:** Este me interesa.

Megan observa el segundo.

**Megan:** Aquí hay algo sobre sincronización de corrientes de viento con señales luminosas.

**Rhys:** Eso podría ayudarnos a entender nuestra técnica.

Ana mira por encima del hombro de Megan.

**Ana:** ¡Y menciona aplicaciones del agua!

Take sonríe satisfecho.

**Take:** ¡Edmund, me llevo los tres!

**Edmund:** ¿Sin regatear?

**Take:** ¡No abuses de mi generosidad, que todavía puedo empezar!

Edmund recibe el pago antes de que Take cambie de opinión.

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **COMPRA COMPLETADA**
  </row>
  | Concepto | Monedas |
  |---|---:|
  | Saldo anterior | 113 O · 1 P · 98 C |
  | Compra de libros | −10 P · 60 C |
  | **Nuevo saldo** | **112 O · 1 P · 38 C** |

  Los tres libros ingresan una sola vez a INVENTORY IV. Quedan disponibles para consulta colectiva.
</box>

---

## 16:25 — ¡La Academia de Take comienza!

Edmund les permite utilizar una mesa de lectura de la tienda, con la condición de no alterar los libros ni practicar hechizos entre las estanterías.

Take coloca los tres volúmenes sobre la mesa.

**Take:** ¡Muy bien, equipo! Hoy vamos a estudiar como verdaderos aventureros.

**Gareth:** ¿Tenemos que hacer un examen?

**Take:** ¡Por supuesto!

**Gareth:** Me arrepiento de haber preguntado.

**Ana:** ¡JAJAJA!

Take activa mentalmente sus habilidades.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **THE GAMER — MACRO M1**
    <badge color="success">Activada</badge>
  </row>
  <box background="surface-secondary" padding={3} radius="lg" gap={2}>
    <row align="center" gap={2}>
      <icon name="book-open" color="secondary"/>
      **Materiales de estudio identificados**
    </row>
    <text size="sm">Observe VI + Tasación V + Estudiar + Maestro III</text>
    <divider color="subtle"/>
    <row align="center" gap={2}>
      <icon name="users" color="secondary"/>
      **Coestudio grupal disponible**
    </row>
    <text size="sm">Cuatro participantes voluntarios, con habilidades diferentes.</text>
    <divider color="subtle"/>
    <row align="center" gap={2}>
      <icon name="sparkles" color="secondary"/>
      **Sinergia potencial con Ana**
    </row>
    <text size="sm">Estudiar Asistido: habilidad propia de Ana. Puede apoyar el aprendizaje si ambos coordinan sus técnicas.</text>
  </box>
  **Objetivos de la sesión**

  - Comprender los principios de formaciones defensivas.
  - Analizar compatibilidades entre viento, luz y agua.
  - Estudiar el comportamiento de los goblins sin asumir que los informes de Gwen están completos.
  - Preparar una prueba controlada de Enlace Táctico I.

  <caption>La activación de M1 no concede EXP por sí sola. Las ganancias dependerán de la lectura, explicación y práctica efectivas.</caption>
</box>

### 16:30 — Prueba de P1: Enlace Táctico

**Take:** Antes de empezar, quiero probar algo nuevo. Podría compartir con ustedes una especie de indicador mágico durante unos minutos.

**Rhys:** ¿Una ilusión?

**Take:** Algo parecido, pero sería una ayuda para coordinarnos. Solo funcionará si aceptan participar.

**Megan:** ¡Quiero probarlo!

**Gareth:** Mientras no me distraiga cuando tengo el escudo delante.

**Ana:** ¡Yo también!

Take explica que el indicador no sustituye la percepción personal de cada uno. Para la primera prueba, se limitarán a comprobar que pueden recibir y reconocer las señales del enlace.

<box border radius="lg" padding={3} gap={2}>
  **P1 — ENLACE TÁCTICO I**

  <row justify="between">
    <text color="secondary" size="sm">Coste de activación</text>
    **8 MP**
  </row>
  <row justify="between">
    <text color="secondary" size="sm">Duración máxima</text>
    **5 minutos**
  </row>
  <row justify="between">
    <text color="secondary" size="sm">Alcance</text>
    **12 metros**
  </row>
  <row justify="between">
    <text color="secondary" size="sm">HP de enemigos reales</text>
    **Según Bestiario**
  </row>
  <divider color="subtle"/>
  <text size="sm">Todavía no hay un enemigo presente. El estudio del libro puede mejorar sus conocimientos, pero no proporciona el HP real de un goblin inexistente en la escena.</text>
</box>

Take extiende la mano, dispuesto a iniciar la conexión con sus compañeros. Las páginas de los tres libros permanecen abiertas.

**THE GAMER:** *«Prueba preparada. El coste de 8 MP se aplicará al ejecutar el enlace. Primera sesión de enseñanza y estudio cooperativo lista para comenzar».*

---

## Estado de la escena — 16:30

| Parámetro | Actual |
|---|---|
| Nivel | 36 |
| EXP | 4.478/4.550 |
| HP | 501/510 |
| MP | 146/425 |
| Dinero | 112 O · 1 P · 38 C |
| Maestro | III · 6 % |
| Libros adquiridos | 3 |
| Diaria difícil | Pendiente |
| Semanal y mensual | Cobradas |
| Ubicación | Librería de Edmund, Cernova |

## ¿Cómo desarrollamos la clase?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Enlace Táctico con todos!",d:"Gastar 8 MP, comprobar las señales compartidas y organizar la primera prueba con Gareth, Megan, Rhys y Ana."},
    {n:"2",t:"¡Estudio intensivo con M1 y Anita!",d:"Leer los tres libros, usar Estudiar Asistido de Ana y enseñar a cada compañero según sus habilidades, con ejercicios y QTE."},
    {n:"3",t:"¡Especialización y formación!",d:"Gareth estudia defensa, Megan y Rhys sincronización elemental, Ana agua y luz; Take estudia enseñanza y coordina el grupo."},
    {n:"4",t:"¡Bestiario Goblin hacia grado S!",d:"Examinar las ilustraciones, rastros y comportamientos conocidos; contrastarlos con el informe de Gwen y diseñar la siguiente exploración."},
    {n:"5",t:"¡Academia completa de Take!",d:"Combinar las cuatro actividades, respetar costes y tiempos, permitir progresión individual, y detenerse ante el primer QTE importante."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde el 15 de Solalto Año 1, 16:30 en la librería de Edmund, con las macros M1 y P1 y el Núcleo vigente.")}>
      <row justify="between" align="center">
        <text weight="medium">{o.n}. {o.t}</text>
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

Puedes combinar las opciones libremente. **La hora queda detenida a las 16:30 del 15 de Solalto, Año 1.**

---

**User:**

5

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 252 · La Academia del Lancero Arcano</text>

<row gap={2} align="center" wrap="wrap">
  <badge>15 de Solalto · Año 1</badge>
  <badge color="success">Opción 5 · Academia completa</badge>
</row>

<AsyncImage query="cinematic medieval fantasy academy study room warm afternoon sunlight wooden table five young adventurers studying ancient books parchments diagrams glowing magic one older bookseller in background, eastern european medieval fantasy setting" aspectRatio="16:9"/>

## 16:30 — Librería de Edmund Fletcher, Cernova

El sol de la tarde atraviesa las ventanas de la librería. Sobre la mesa hay tres libros, varios pergaminos para tomar notas y una pequeña pizarra que Edmund ha prestado al grupo.

**Edmund:** Una última advertencia, Take. Nada de explosiones, llamaradas ni invocar monstruos dentro de mi tienda.

**Take:** ¡Tranquilo, Edmund! ¡Somos gente civilizada!

**Megan:** Ayer casi incendiaste una tela experimentando.

**Take:** ¡Eso era investigación aplicada!

**Ana:** ¡JAJAJA!

**Edmund:** Precisamente por eso estoy preocupado.

Take levanta un dedo.

**Take:** Equipo, atención. Hoy no quiero que memoricen libros para aprobar un examen. Quiero que entiendan por qué funcionan las cosas. Si comprenden los principios, podrán desarrollar sus propias habilidades.

Gareth asiente.

**Gareth:** Eso tiene sentido. Un escudo no sirve si no sabes cuándo levantarlo.

**Rhys:** Y una barrera luminosa consume maná incluso cuando está mal posicionada.

**Megan:** Entonces podemos aprender a gastar menos y conseguir mejores resultados.

**Ana:** ¡Y quizá combinar nuestros elementos!

**Take:** ¡EXACTAMENTE! ¡Papi, activa M1 y P1!

Una interfaz azul aparece únicamente ante Take.

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **THE GAMER — MACROS 2.1**
    <badge color="success">En ejecución</badge>
  </row>
  | Macro | Función |
  |---|---|
  | M1 | Maestro · Estudio Cooperativo |
  | P1 | Coordinación de PARTY |
  | F1 | Preparación y Observe VI |
  | F5 | Análisis de Bestiario |
  | T1 | Tasación de material de estudio |

  <text color="secondary" size="xs">Las macros operan de forma coordinada. Un mismo aprendizaje no genera recompensas duplicadas.</text>
</box>

## 16:35 — ¡Primera prueba del HUD compartido!

Take explica a sus cuatro compañeros que utilizará un pequeño hechizo de vinculación perceptiva.

**Take:** Lo que van a ver no es una ventana de mi Sistema. Es una representación mágica de ciertas señales que puedo interpretar.

**Rhys:** ¿Como una ilusión sostenida por un vínculo de maná?

**Take:** ¡Exactamente!

**Megan:** Entonces necesitarás mantener la conexión activa.

**Take:** Sí, pero solo unos minutos. Levanten la mano si están de acuerdo.

Los cuatro aceptan.

Take canaliza una pequeña cantidad de maná.

*¡TIN!*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="network" color="success"/>
    **ENLACE TÁCTICO I — ACTIVADO**
  </row>
  <row justify="between">
    <text>Participantes</text>
    **4 aliados**
  </row>
  <row justify="between">
    <text>MP consumido</text>
    **8**
  </row>
  <row justify="between">
    <text>MP restante</text>
    **138/425**
  </row>
  <row justify="between">
    <text>Duración</text>
    **5 min**
  </row>
</box>

Unas diminutas marcas luminosas aparecen ante los ojos de Gareth, Megan, Rhys y Ana.

No son barras de nivel ni ventanas completas. Son pequeños indicadores de posición, orientación y señal de coordinación.

**Gareth:** ¡Oh! Puedo distinguir dónde está cada uno, incluso sin mirarlos directamente.

**Megan:** ¡Es como sentir la dirección de sus movimientos!

**Rhys:** Pero no puedo ver sus pensamientos ni sus habilidades.

**Take:** Exacto. Solo información útil para actuar juntos.

**Ana:** ¡Take! ¡Esto serviría muchísimo para exploraciones!

**THE GAMER:** *«Sincronización inicial estable. Cuatro receptores dentro del alcance. La información de enemigos dependerá del grado de Bestiario alcanzado».*

Para probarlo, Take pide a Gareth que cambie lentamente de posición mientras Rhys y Megan mantienen la mirada sobre los libros.

Los indicadores se desplazan correctamente.

Después Ana se mueve detrás de una estantería y el grupo sigue distinguiendo su dirección aproximada.

**Rhys:** El enlace funciona, pero no reemplaza nuestros sentidos. Una pared sigue impidiéndonos ver qué ocurre detrás de ella.

**Take:** ¡Exactamente! ¡Nada de creer que somos omniscientes!

Edmund observa la demostración desde el mostrador.

**Edmund:** Por una vez, me alegra que hayas cumplido tu promesa de no destruir nada.

---

## 16:42 — Clase de defensa y formaciones

<AsyncImage query="medieval fantasy tactical training book open showing hand drawn shield wall diagrams defense formations parchment pages compass ruler quill warm candlelight realistic" aspectRatio="16:9"/>

Take abre *Fundamentos de Guardia y Formaciones*.

**Take:** Gareth, esta parte te corresponde a ti. Explícanos cómo protegerías a tres magos mientras avanzamos por un sendero estrecho.

Gareth estudia el dibujo.

**Gareth:** Pondría mi escudo al frente. Pero si nos atacan por los costados, quedaríamos expuestos.

**Take:** ¿Y cómo lo solucionarías?

Gareth señala uno de los diagramas.

**Gareth:** En lugar de una línea rígida, podría usar una formación escalonada. Megan vigilaría el lateral, Rhys mantendría una referencia luminosa y Ana podría cubrir la retirada.

**Megan:** ¡Eso nos dejaría espacio para movernos!

**Rhys:** Y permitiría mantener la barrera de luz sin bloquear la trayectoria del viento.

**Take:** ¡Excelente! Ahora vamos a comparar tu propuesta con la formación que ejecutaron hace un rato.

La macro M1 registra razonamientos, correcciones y explicaciones realmente realizados.

<box border radius="lg" padding={3} gap={2}>
  **M1 — PRIMER BLOQUE DE ESTUDIO**

  <row justify="between">
    <text>Maestro III</text>
    **6 % → 8 %**
  </row>
  <row justify="between">
    <text>Gareth · Guardia Pulsante I</text>
    **14 % → 18 %**
  </row>
  <row justify="between">
    <text>Gareth · Guardia del Vendaval Luminoso I</text>
    **6 % → 8 %**
  </row>
  <divider color="subtle"/>
  <row justify="between">
    <text>EXP de Take por enseñanza</text>
    **+36**
  </row>
  <row justify="between">
    <text>EXP actual</text>
    **4.514 / 4.550**
  </row>
  <caption>Progreso correspondiente al análisis y la explicación, sin simular un combate o una sesión física adicional.</caption>
</box>

**THE GAMER:** *«La instrucción produjo una mejora conceptual. Las habilidades defensivas necesitarán práctica para consolidarse».*

**Take (pensando):** *Oye, papi... ¡ya casi somos nivel 37!*

---

## 17:00 — Anita y el misterio del estudio cooperativo

Take abre el segundo libro.

Las ilustraciones representan tres corrientes elementales que convergen sobre un mismo punto.

**Take:** Ana, quiero que seas tú quien nos explique este apartado.

**Ana:** ¿Yo?

**Take:** ¡Sí! Tienes Estudiar Asistido. Quiero saber cómo lo utilizas cuando aprendes algo nuevo.

Ana observa las páginas.

**Ana:** Cuando estudio, intento separar una técnica en partes pequeñas. Primero comprendo el movimiento, después la canalización y finalmente cómo se relacionan.

**Take:** ¡Eso es!

**Megan:** Entonces, en vez de estudiar una barrera completa, podemos dividirla entre dirección del viento, intensidad de luz y estabilidad.

**Rhys:** Y comprobar qué parte provoca cada fallo.

Take empieza a escribir en la pizarra.

**Take:** ¡Aquí está lo interesante! Yo puedo explicar el procedimiento, pero Ana puede ayudarnos a descomponerlo en ejercicios.

**Ana:** ¡Y cada uno puede estudiar la parte que mejor comprende!

*¡TIN!*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="brain" color="success"/>
    **SINERGIA DE ESTUDIO IDENTIFICADA**
  </row>
  **Maestro III + Estudiar + Estudiar Asistido (Ana)**

  <text size="sm">La cooperación permite adaptar el material a distintas especialidades y detectar errores conceptuales antes de las prácticas mágicas.</text>
  <divider color="subtle"/>
  <text color="secondary" size="sm">No se transfiere Estudiar Asistido a Take. Ana conserva su habilidad y su progreso individual.</text>
</box>

Ana sonríe orgullosa.

**Ana:** ¡Entonces también puedo ayudar a enseñar!

**Take:** ¡Por supuesto, Anita! ¡No quiero que dependan siempre de mí para aprender!

Gareth levanta una mano.

**Gareth:** Tengo una duda.

**Take:** ¡Dime!

**Gareth:** ¿Eso significa que algún día podremos estudiar nuevas técnicas sin que estés presente?

**Take:** ¡Esa es precisamente la idea!

**THE GAMER:** *«Los compañeros pueden desarrollar sus propias competencias mediante experiencias personales. El Sistema facilita la coordinación, pero no sustituye su iniciativa».*

---

## 17:15 — ¡El libro de los goblins!

<AsyncImage query="fantasy bestiary manuscript open pages hand ink illustrations goblins footprints temporary woodland camp trail tracks and defensive formations parchment medieval field guide" aspectRatio="16:9"/>

Take extiende el tercer libro sobre la mesa.

**Take:** Ahora vamos a estudiar algo que podría matarnos si cometemos un error.

Gareth deja de sonreír.

**Megan:** ¿Los goblins?

**Take:** Exactamente.

Rhys acomoda el libro para que todos puedan observarlo.

**THE GAMER:** *«Bestiario Goblin: grado A. Contrastar el material escrito con el informe de Gwen. No interpretar ejemplos generales como información confirmada sobre los grupos actuales».*

Take dibuja dos círculos sobre la pizarra.

Uno corresponde al Camino de los Carboneros. El otro, a la Quebrada del Fresno Oscuro.

**Take:** Sabemos que hay señales de actividad en estos sectores. Pero no sabemos si todos pertenecen al mismo grupo ni cuántos goblins hay.

**Gareth:** Eso cambia mucho las cosas. Un campamento de exploradores no se enfrenta igual que una posición fortificada.

**Megan:** Y en una quebrada el viento podría comportarse de manera distinta.

**Rhys:** También deberíamos considerar rutas de retirada y puntos ciegos.

**Ana:** ¿Y si tienen heridos o capturados? No deberíamos asumir que todos los que están allí son enemigos.

Take asiente.

**Take:** Buena observación, Anita. Primero investigaremos. Nada de entrar atacando a todo lo que se mueva.

La lectura permite reconocer principios generales de rastreo, organización de pequeños grupos y señales de vigilancia.

Sin embargo, no revela automáticamente la ubicación exacta de los goblins actuales.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **BESTIARIO — GOBLIN**
    <badge>Grado A</badge>
  </row>
  <text size="sm">Conocimiento teórico ampliado mediante lectura y comparación documental.</text>
  <divider color="subtle"/>
  | Dato | Estado |
  |---|---|
  | Huellas y desplazamientos | Referencias estudiadas |
  | Organización de grupos | Patrones generales |
  | Campamento Camino de Carboneros | Reportado por Gwen |
  | Presencia en Fresno Oscuro | Probable, no confirmada |
  | Número de enemigos | Desconocido |
  | Liderazgo | Desconocido |
  | HP de ejemplares | No medible sin encuentro |

  **Grado A conservado.** Para acercarse a S será necesaria evidencia nueva y verificable.
</box>

---

## 17:30 — Balance del primer ciclo académico

La mesa está cubierta de anotaciones. Edmund ha encendido dos lámparas mientras los estudiantes comparan sus apuntes.

Take observa a sus compañeros.

**Take:** Bueno, ¿qué aprendimos?

**Gareth:** Que proteger a un grupo no consiste únicamente en recibir golpes.

**Megan:** Que podemos planificar mejor la sincronización de elementos.

**Rhys:** Que las técnicas grupales necesitan referencias compartidas y comunicación clara.

**Ana:** ¡Y que estudiar juntos ayuda a encontrar errores que solos no vemos!

Take sonríe.

**Take:** ¡Muy bien! ¡Ya pueden graduarse de mi primera clase!

**Edmund:** ¿Así de rápido?

**Take:** ¡Es una academia intensiva!

**Edmund:** Me preocupa el prestigio de esa institución.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="graduation-cap" color="success"/>
    **M1 — SESIÓN TEÓRICA COMPLETADA**
  </row>
  <table>
    <table-row><table-cell>Maestro III</table-cell><table-cell align="end">8 % → 11 %</table-cell></table-row>
    <table-row><table-cell>Enlace Táctico I</table-cell><table-cell align="end">1 % → 5 %</table-cell></table-row>
    <table-row><table-cell>EXP adicional de Take</table-cell><table-cell align="end">+54</table-cell></table-row>
    <table-row><table-cell>EXP acumulada del estudio</table-cell><table-cell align="end">+90</table-cell></table-row>
  </table>
  <divider/>
  <text color="secondary" size="sm">El estudio teórico no genera EXP de combate compartida mediante Gamer's Party Growth. Cada compañero conserva por separado su progreso académico y personal.</text>
</box>

El Sistema emite un sonido más intenso.

<box border radius="xl" padding={3} gap={2}>
  <box align="center" gap={1}>
    <icon name="trophy" color="success" size="2xl"/>
    <title size="xl">¡NIVEL 37!</title>
    <text color="secondary" size="sm">Ascenso automático por EXP suficiente</text>
  </box>
  <divider/>
  | Concepto | Resultado |
  |---|---:|
  | EXP previa | 4.478 |
  | EXP ganada | +90 |
  | Umbral nivel 37 | 4.550 |
  | EXP excedente conservada | 18 |
  | Puntos de atributo recibidos | +2 |
  | HP máximo | 521 |
  | MP máximo | 436 |
  <caption>El ascenso restaura los máximos conforme a la regla de recuperación por nivel. Los dos puntos quedan sin asignar.</caption>
</box>

**Take:** ¡¡¡NIVEL 37, PAPIIII!!!

**Gareth:** ¿Qué?

Take levanta ambos brazos.

**Take:** ¡Que estamos progresando muchísimo!

**Megan:** ¡Pues sí! La clase ha sido bastante útil.

**Ana:** ¡Tenemos que repetirla!

**THE GAMER:** *«Dos puntos disponibles. Asignación pendiente. Próxima EXP requerida conforme a la curva vigente».*

---

## 17:40 — El primer examen práctico

Take cierra el libro de teoría elemental.

**Take:** Ahora quiero comprobar algo. Ya sabemos cómo funciona la formación de viento y luz. ¿Podríamos integrar el agua de Ana sin romper la técnica?

**Megan:** Podemos intentarlo, pero sería una formación diferente.

**Rhys:** Habría que distribuir nuevamente el maná.

**Ana:** ¡Quiero participar!

**Gareth:** Yo puedo mantener el centro defensivo.

**Take:** ¡Excelente! Pero no vamos a improvisar una técnica peligrosa dentro de la librería.

Edmund señala inmediatamente la puerta.

**Edmund:** Por fin una decisión sensata.

El grupo recoge los libros, agradece a Edmund y se dirige al patio de entrenamiento más cercano.

### 17:50 — Patio de Cernova

Los cuatro compañeros se distribuyen en formación.

Gareth ocupa el centro delantero. Megan y Rhys se colocan a los lados. Ana permanece a una distancia segura, preparada para aportar una corriente controlada de agua.

Take observa.

**THE GAMER:** *«Se ha identificado una posible evolución de Guardia del Vendaval Luminoso I. La integración de un cuarto elemento humano requiere una prueba de estabilidad. No se garantiza el desbloqueo de una nueva técnica».*

**Take:** ¡Equipo, empezaremos despacio! ¡Nadie tiene que demostrar nada arriesgando su salud!

Ana asiente.

**Ana:** ¡Entendido!

Megan extiende una mano. Una pequeña corriente de aire empieza a girar.

Rhys proyecta una referencia luminosa.

Gareth levanta el escudo.

Ana prepara una esfera de agua.

Las cuatro energías empiezan a interactuar.

Entonces ocurre algo inesperado.

El agua no sigue la misma trayectoria que el viento.

La esfera comienza a vibrar.

**Megan:** ¡Take! ¡La corriente está desviándose!

**Rhys:** ¡La referencia luminosa también está oscilando!

**Ana:** ¡Puedo reducir el caudal!

**THE GAMER:** *«Inestabilidad detectada. Se requiere una decisión inmediata de coordinación. Riesgo controlable si se interrumpe o corrige la canalización».*

---

# QTE — ¡La cuarta resonancia!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" weight="medium" size="xs">M1 + P1 · PRUEBA COOPERATIVA</text>
      <title size="lg">Estabilizar la formación</title>
    </box>
    <badge color="warning">QTE activo</badge>
  </row>
  <text size="sm">La esfera de agua empieza a desestabilizar el circuito de viento y luz. Take debe decidir cómo intervenir antes de que los compañeros pierdan el control del ejercicio.</text>
  {@body const qtes=[
    {n:"1",t:"Reducir la potencia elemental",d:"Pedir a Ana y Megan que reduzcan el flujo mientras Rhys conserva la referencia. Menor riesgo, aprendizaje gradual."},
    {n:"2",t:"Reorganizar la formación",d:"Cambiar posiciones mediante P1 y separar las trayectorias de agua y viento. Exige coordinación rápida."},
    {n:"3",t:"Take estabiliza con su propio maná",d:"Canalizar energía para compensar la oscilación. Mayor consumo de MP y riesgo de resonancia."},
    {n:"4",t:"Maestro III + Estudiar Asistido de Ana",d:"Coordinar la corrección mediante indicaciones de Take y el análisis elemental de Anita. Intentar que todos comprendan el fallo mientras lo resuelven."},
    {n:"5",t:"Interrumpir de forma segura",d:"Ordenar la disipación del hechizo, revisar el error y preparar un ejercicio más sencillo."}
  ]}
  <box gap={2}>
    {#each qtes as q}
      <pressable key={q.n} border radius="lg" padding={3} gap={1} onClick={()=>GenUI.issueNewTurn("THE GAMER: QTE de la cuarta resonancia, elijo "+q.n+" — "+q.t+". Continúa a las 17:50 del 15 de Solalto, Año 1.")}>
        <row justify="between" align="center">
          **{q.n}. {q.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{q.d}</text>
      </pressable>
    {/each}
  </box>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ESTADO — 15 de Solalto, 17:50**

  | Parámetro | Estado |
  |---|---|
  | Nivel | 37 |
  | EXP | 18 hacia el nivel 38 |
  | HP | 521/521 |
  | MP | 436/436 |
  | Puntos libres | 2 |
  | Maestro | III · 11 % |
  | Misiones diarias | 2/3 |
  | Semanal y mensual | Cobradas |
  | Dinero | 112 O · 1 P · 38 C |

  <text color="secondary" size="xs">La diaria difícil permanece pendiente: la sesión teórica no sustituye el entrenamiento avanzado y la meditación exigidos. El QTE aún no se ha resuelto.</text>
</box>

**THE GAMER:** *«Take, tu equipo espera instrucciones. Es el momento de demostrar qué significa ser Maestro».*

Puedes elegir una opción o combinar acciones compatibles. **La escena queda detenida a las 17:50.**

---

**User:**

4 ( the gamer pregunta, estudiar asistido no se les deberia de dar tmb a otros que yo tmb enseñe??? o es exclusivamente de Ana y los demas pueden aprender algo parecido??)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 253 · El maestro que enseña a aprender</text>

<badge>15 de Solalto · Año 1 · 17:50</badge>

## QTE 4 — Maestro III + Estudiar Asistido

La esfera de agua de Ana comienza a vibrar. La corriente de Megan intenta rodearla mientras la luz de Rhys pierde estabilidad.

**Take:** ¡Anita, no aumentes el maná! ¡Quiero que analices qué está fallando!

**Ana:** ¡La corriente de Megan está empujando el agua demasiado rápido!

**Take:** ¡Megan, reduce la velocidad! ¡Rhys, mantén una referencia fija! ¡Gareth, conserva la posición!

Los cuatro responden.

Take utiliza **M1 — Maestro III** para descomponer el problema mientras Ana aplica Estudiar Asistido a la comprensión del circuito elemental.

La esfera deja de oscilar violentamente.

Sin embargo, todavía no está completamente estabilizada.

**THE GAMER:** *«Corrección inicial satisfactoria. Se ha identificado la causa de la inestabilidad».*

Take observa a Ana y después a sus otros compañeros.

**Take (pensando):** *Papi, una pregunta... Si yo enseño a todos a estudiar, ¿por qué Estudiar Asistido solamente lo tiene Anita? ¿No deberían aprenderlo también?*

Una nueva ventana aparece ante sus ojos.

---

## THE GAMER — Consulta de habilidades

**THE GAMER:**

*«Buena observación, Take. Estudiar Asistido no es una habilidad exclusiva de Ana por naturaleza. Es una técnica aprendible, pero actualmente ella es la única integrante del grupo que ha demostrado poseerla».*

**Take:** ¡Ahhh! ¡Entonces los demás también pueden aprenderla!

**THE GAMER:**

*«Correcto. Sin embargo, enseñar a alguien no equivale a transferirle automáticamente todas tus habilidades ni las de otros estudiantes».*

*«Existen tres caminos posibles».*

<box border radius="lg" padding={3} gap={3}>
  <row align="start" gap={2}>
    <icon name="book-open" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Estudiar I — Aprendizaje individual**

      Comprender textos, organizar conocimientos y aplicar métodos básicos de estudio. Puede desarrollarse mediante lectura y ejercicios propios.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={2}>
    <icon name="users" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Estudiar Asistido I — Aprendizaje guiado**

      Aprender con un instructor o compañero competente, interpretar demostraciones, recibir correcciones y comprender técnicas progresivamente.

      Ana ya posee esta habilidad. Gareth, Megan y Rhys pueden intentar desbloquearla mediante M1.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={2}>
    <icon name="network" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Coestudio I — Aprendizaje cooperativo**

      Compartir razonamientos y comparar conocimientos entre varios participantes. Podría surgir como técnica individual de colaboración, distinta de Estudiar Asistido.
    </box>
  </row>
</box>

**Take:** ¡Pero entonces quiero que mis compañeros tengan oportunidades reales de aprender estas habilidades!

**THE GAMER:**

*«Tu Maestro III permite diseñar ejercicios adecuados a cada alumno. Ana puede demostrar Estudiar Asistido, y los demás pueden desarrollar esa misma técnica o una variante compatible con su especialidad».*

*«La adquisición dependerá de la práctica. No es necesario que todos aprendan exactamente igual».*

### Propuesta de aprendizaje

| Personaje | Posible especialización |
|---|---|
| Gareth | Estudiar Asistido aplicado a defensa y análisis de formaciones |
| Megan | Estudiar Asistido aplicado a magia elemental |
| Rhys | Estudiar Asistido aplicado a canalización y precisión |
| Ana | Perfeccionar su Estudiar Asistido y explorar Coestudio |
| Take | Mejorar Maestro III y su capacidad de enseñanza |

<text color="secondary" size="xs">Estas son rutas propuestas por el Sistema, no habilidades concedidas automáticamente.</text>

---

## 17:53 — La corrección de la cuarta resonancia

**Take:** ¡Equipo! ¡Tengo una idea! ¡Vamos a convertir este problema en una lección!

**Megan:** ¿Ahora?

**Take:** ¡Justamente ahora! ¡Aprender a corregir errores mientras ocurren también es entrenamiento!

Gareth mantiene firme el escudo.

**Ana:** ¡Creo que puedo estabilizar el agua si Megan disminuye la velocidad de giro!

**Rhys:** ¡Entonces usaré la luz como referencia para ambos elementos!

La corriente de viento se vuelve más suave.

La esfera de agua recupera su forma.

Durante unos segundos, una película de agua gira alrededor de la referencia luminosa, protegida por la posición defensiva de Gareth.

La formación permanece estable el tiempo suficiente para observar sus interacciones.

Después, siguiendo la indicación de Take, todos reducen sus canalizaciones y disipan la técnica.

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **QTE — CUARTA RESONANCIA**
    <badge color="success">Superado</badge>
  </row>
  **Resultado:** estabilización breve y disipación segura.

  <text size="sm">Se demuestra compatibilidad elemental preliminar entre viento, luz y agua. Todavía no se ha desbloqueado una nueva técnica de combate permanente.</text>
  <divider/>
  <text color="secondary" size="xs">El resultado corresponde a la ejecución narrativa del QTE. Las cifras de progreso nuevas se registrarán al evaluar la práctica individual de cada participante.</text>
</box>

**Ana:** ¡¡LO CONSEGUIMOS!!

**Megan:** ¡Durante un momento funcionó!

**Gareth:** ¡Y esta vez nadie terminó en el suelo!

**Rhys:** Lo más importante es que pudimos identificar el error y corregirlo.

Take cruza los brazos, satisfecho.

**Take:** ¡Eso! ¡No quiero alumnos que solo repitan movimientos! ¡Quiero aventureros que aprendan a pensar!

**THE GAMER:** *«Has identificado una nueva aplicación de Maestro: enseñar métodos de aprendizaje, además de conocimientos específicos».*

---

## 17:55 — ¿Cómo desarrollamos la academia?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Enseñemos Estudiar Asistido a todos!",d:"Ana demuestra su método y Take utiliza M1 para guiar a Gareth, Megan y Rhys en ejercicios individuales de desbloqueo."},
    {n:"2",t:"¡Desarrollemos Coestudio!",d:"Investigar cómo combinar técnicas académicas de los cinco integrantes y preparar una habilidad cooperativa auténtica."},
    {n:"3",t:"¡Que cada uno elija su especialización!",d:"Conversar con los compañeros para conocer qué quieren aprender y adaptar M1 a sus intereses."},
    {n:"4",t:"¡Entrenamiento práctico de la cuarta resonancia!",d:"Continuar desarrollando la formación de cuatro integrantes y registrar los progresos reales."},
    {n:"5",t:"¡Academia integral!",d:"Combinar enseñanza de Estudiar Asistido, Coestudio, especialización personal y entrenamiento con M1; finalizar antes de la meditación nocturna."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde el 15 de Solalto Año 1, 17:55, respetando los requisitos de aprendizaje y progreso.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**Hora actual: 17:55 del 15 de Solalto, Año 1.**

La Academia de Take acaba de descubrir algo importante: **Maestro III no solo permite enseñar habilidades; también puede ayudar a que sus compañeros aprendan a desarrollar las suyas propias.**

---

**User:**

5 (cierto enseñarles tambien los QTE y los minijuegos para que se desarrollen mejor)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 254 · ¡La Academia de los Cinco! El arte de aprender jugando</text>

<row align="center" gap={2} wrap="wrap">
  <badge>15 de Solalto · Año 1</badge>
  <badge color="success">Opción 5 · Academia integral</badge>
</row>

<AsyncImage query="five medieval fantasy adventurers training in outdoor courtyard at golden sunset young dark haired male spear instructor teaching shield knight blonde wind mage young light mage and cheerful young female water apprentice, glowing magical training targets, cinematic anime fantasy RPG illustration" aspectRatio="16:9"/>

## 17:55 — Patio de entrenamiento de Cernova

La pequeña esfera de agua desaparece entre las manos de Ana. Gareth baja el escudo mientras Megan y Rhys recuperan el aliento.

Take contempla a sus cuatro compañeros con una sonrisa.

**Take:** ¡Un momento, equipo! Creo que estamos enseñando de la forma equivocada.

**Gareth:** ¿Otra vez vamos a cambiar el entrenamiento?

**Take:** ¡No! Bueno... ¡sí! Pero esta vez será mejor.

**THE GAMER:** *«¿Qué tienes en mente?»*

**Take (pensando):** *Papi, yo aprendo mediante QTE y minijuegos. ¿Por qué ellos solamente reciben instrucciones normales? ¡Quiero enseñarles a entrenar de esa manera!*

**THE GAMER:** *«Los QTE que percibes forman parte de tu interfaz privada. Sin embargo, sus principios pueden reproducirse mediante ejercicios físicos, mágicos y mentales».*

**Take:** *¿Entonces pueden aprender a utilizar minijuegos propios?*

**THE GAMER:** *«Sí. Mediante Maestro III puedes desarrollar métodos de entrenamiento adaptados. No necesitan convertirse en usuarios de THE GAMER. Pueden aprender a reaccionar ante señales, resolver secuencias y evaluar sus resultados».*

Take abre los brazos.

**Take:** ¡¡¡ATENCIÓN, ESTUDIANTES!!! ¡Hoy vamos a convertir el entrenamiento en un videojuego!

**Ana:** ¿Qué es un videojuego?

**Take:** ¡JAJAJA! ¡Una actividad donde aprendes, superas desafíos, ganas experiencia y te vuelves mejor!

**Megan:** Eso suena bastante parecido a entrenar.

**Take:** ¡Exactamente! ¡Pero más divertido!

---

## 18:00 — THE GAMER: Pedagogía de QTE y minijuegos

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **M1 — MAESTRO III**
    <badge color="success">Nueva aplicación</badge>
  </row>
  <text weight="medium">Entrenamiento interactivo asistido</text>
  <text color="secondary" size="sm">Take puede diseñar y supervisar ejercicios con señales, decisiones rápidas, secuencias de acciones y retroalimentación.</text>
  <box background="surface-secondary" radius="lg" padding={3} gap={2}>
    <row align="center" justify="between">
      <text weight="medium">1. Reconocimiento</text>
      <icon name="eye" color="secondary"/>
    </row>
    <text color="secondary" size="xs">Identificar señales visuales, auditivas o mágicas</text>
    <divider color="subtle"/>
    <row align="center" justify="between">
      <text weight="medium">2. Decisión</text>
      <icon name="brain" color="secondary"/>
    </row>
    <text color="secondary" size="xs">Elegir la respuesta adecuada, no simplemente la más rápida</text>
    <divider color="subtle"/>
    <row align="center" justify="between">
      <text weight="medium">3. Ejecución</text>
      <icon name="zap" color="secondary"/>
    </row>
    <text color="secondary" size="xs">Realizar la acción con precisión y controlar los recursos</text>
    <divider color="subtle"/>
    <row align="center" justify="between">
      <text weight="medium">4. Evaluación</text>
      <icon name="clipboard-check" color="secondary"/>
    </row>
    <text color="secondary" size="xs">Reconocer errores, corregirlos y aumentar la dificultad progresivamente</text>
  </box>
  **Condición:** los compañeros ven señales de entrenamiento reales o mágicas creadas para la práctica. No ven las ventanas privadas de THE GAMER ni conocen sus porcentajes internos.
</box>

**Take:** ¡Pueden inventar sus propios ejercicios! No quiero que dependan siempre de mí.

**Rhys:** Entonces también podríamos entrenar cuando estés de misión.

**Take:** ¡Esa es la idea!

**Ana:** ¡Yo quiero diseñar uno!

**Take:** ¡Anita será nuestra primera creadora de minijuegos!

---

## 18:10 — Primer minijuego: ¡La guardia imposible!

<row align="start" gap={3}>
  <AsyncImage query="medieval fantasy shield knight young male adventurer with round shield training against swinging wooden padded practice targets in courtyard golden hour dramatic action illustration" aspectRatio="3:4" maxWidth="136px"/>
  <box flex="1" gap={1}>
    **Gareth — Nivel 18**

    <text color="secondary" size="sm">Especialidad: escudo, resistencia y protección de aliados.</text>

    Take prepara tres blancos acolchados y marca varias posiciones en el suelo.
  </box>
</row>

**Take:** ¡Gareth! Tienes que defenderte, pero también reconocer cuándo no debes bloquear.

**Gareth:** ¿Qué significa eso?

**Take:** ¡Si intentas detener todos los golpes, terminarás agotado! Hay ataques que puedes esquivar o desviar.

Take señala tres marcas de colores diferentes.

- Blanca: bloquear.
- Amarilla: desviar.
- Roja: retroceder.

Megan utiliza pequeñas corrientes de viento para mover los blancos acolchados.

**Take:** ¡PREPARADO! ¡BLANCO!

Gareth levanta el escudo.

*¡PUM!*

**Take:** ¡AMARILLO!

Gareth intenta desviar el siguiente blanco, pero mueve el escudo demasiado tarde.

*¡POM!*

**Gareth:** ¡Maldición!

**Take:** ¡Bien! ¡Acabas de encontrar un error! ¡Repitamos más despacio!

Después de varios intentos, Gareth aprende a reconocer las señales sin anticiparse incorrectamente.

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **MINIJUEGO DEFENSIVO COMPLETADO**
  </row>
  <row justify="between">
    <text>Guardia Pulsante I</text>
    **18 % → 24 %**
  </row>
  <row justify="between">
    <text>Meditación I</text>
    **32 % sin cambio**
  </row>
  <row justify="between">
    <text>Estudiar Asistido</text>
    **Desbloqueo en evaluación**
  </row>
</box>

**Gareth:** Ahora comprendo. No tengo que reaccionar antes de saber qué ocurre.

**Take:** ¡EXACTAMENTE! ¡Primero analiza, después actúa!

---

## 18:25 — Segundo minijuego: ¡Danza de las corrientes!

<row align="start" gap={3}>
  <AsyncImage query="young fantasy wind sorceress practicing precise miniature wind vortex between glowing floating rings in medieval stone training yard anime fantasy illustration" aspectRatio="3:4" maxWidth="136px"/>
  <box flex="1" gap={1}>
    **Megan — Nivel 16**

    <text color="secondary" size="sm">Especialidad: magia de viento, movilidad y control elemental.</text>

    Ana coloca pequeñas cintas sobre varios postes, mientras Rhys prepara marcas luminosas.
  </box>
</row>

**Take:** Megan, deberás guiar una corriente de viento por estas marcas sin romper las cintas.

**Megan:** Eso suena sencillo.

**Take:** ¡La primera fase sí!

Megan sonríe.

En el primer intento, el viento atraviesa correctamente las dos primeras marcas. En la tercera, la corriente se dispersa.

**Megan:** ¡Ah! ¡La dirección cambió!

**Take:** ¡Bien observado! Ahora utiliza lo que aprendimos en el libro.

Ana se aproxima.

**Ana:** Quizá te ayude dividir la corriente en tres partes. Yo hago algo parecido cuando estudio la circulación del agua.

Megan escucha atentamente.

En el siguiente intento, reduce la potencia antes del tercer objetivo y consigue mantener el movimiento.

**Rhys:** ¡Las tres marcas se iluminaron!

**Megan:** ¡FUNCIONÓ!

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **MINIJUEGO ELEMENTAL COMPLETADO**
  </row>
  <row justify="between">
    <text>Paso del Vendaval I</text>
    **18 % → 24 %**
  </row>
  <row justify="between">
    <text>Canalización I</text>
    **49 % → 53 %**
  </row>
  <row justify="between">
    <text>Estudiar Asistido</text>
    **Desbloqueo en evaluación**
  </row>
</box>

---

## 18:40 — Tercer minijuego: ¡El laberinto luminoso!

<row align="start" gap={3}>
  <AsyncImage query="young medieval fantasy light mage apprentice projecting tiny glowing golden light orb through intricate wooden maze on table outdoor training ground magical illustration" aspectRatio="3:4" maxWidth="136px"/>
  <box flex="1" gap={1}>
    **Rhys — Nivel 15**

    <text color="secondary" size="sm">Especialidad: magia luminosa, precisión y canalización sostenida.</text>

    Take improvisa un pequeño laberinto con tablillas de madera.
  </box>
</row>

**Take:** Rhys, tendrás que mantener una esfera de luz y conducirla por el laberinto. Pero cada vez que escuches una palmada, deberás detenerla.

**Rhys:** ¿Sin apagarla?

**Take:** ¡Exactamente!

Rhys concentra la mirada.

Una esfera luminosa aparece frente a su mano.

Avanza lentamente.

*¡CLAP!*

La esfera se detiene, pero su luminosidad disminuye.

**Rhys:** Estoy reduciendo demasiado la canalización.

**Take:** ¡Entonces busca el equilibrio!

Ana observa el recorrido.

**Ana:** ¿Y si utilizas las esquinas como puntos de referencia?

**Rhys:** Buena idea.

El siguiente intento es mucho más preciso.

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **MINIJUEGO DE PRECISIÓN COMPLETADO**
  </row>
  <row justify="between">
    <text>Referencia Luminosa Móvil I</text>
    **21 % → 28 %**
  </row>
  <row justify="between">
    <text>Canalización I</text>
    **52 % → 56 %**
  </row>
  <row justify="between">
    <text>Estudiar Asistido</text>
    **Desbloqueo en evaluación**
  </row>
</box>

---

## 18:55 — Anita, ¡la profesora de los profesores!

<AsyncImage query="cheerful young medieval fantasy female water magic apprentice sitting at wooden study table open book quill and small floating water orb illuminated by golden sunset, whimsical anime fantasy illustration" aspectRatio="16:9"/>

Ana observa los tres ejercicios que han realizado sus compañeros.

**Take:** Anita, ahora quiero que me digas qué tienen en común.

**Ana:** Mmm... Gareth aprendió a reconocer señales, Megan a dividir la corriente y Rhys a controlar la precisión.

**Take:** ¡Muy bien!

**Ana:** ¡Pero todos aprendieron mejor cuando alguien les ayudó a identificar su error!

**Take:** ¡¡¡EXACTAMENTE!!!

**THE GAMER:** *«Ana ha identificado el principio pedagógico compartido. Su Estudiar Asistido puede servir como método de referencia para otros aprendices».*

**Ana:** ¡Entonces podemos enseñarles a practicar de esa manera!

**Take:** ¡Sí! ¡Quiero que cada uno cree su propio ejercicio y después se lo enseñe a otro!

Los compañeros intercambian miradas.

**Gareth:** Yo podría enseñar a Rhys a reconocer amenazas.

**Rhys:** Y yo podría enseñarte a mantener referencias visuales sin perder de vista el terreno.

**Megan:** ¡Yo quiero trabajar con Ana en control de corrientes!

**Ana:** ¡Hecho!

---

## 19:10 — ¡Desbloqueo de aprendizaje cooperativo!

Tras intercambiar ejercicios, los cuatro estudiantes comparan lo que han comprendido.

Take utiliza M1 para evaluar si realmente pueden aplicar los métodos sin depender de sus indicaciones.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **THE GAMER — REGISTRO DE APRENDIZAJE**
    <badge color="success">Evaluación superada</badge>
  </row>
  | Personaje | Habilidad | Resultado |
  |---|---|---|
  | Gareth | Estudiar Asistido I | Desbloqueada · 4 % |
  | Megan | Estudiar Asistido I | Desbloqueada · 6 % |
  | Rhys | Estudiar Asistido I | Desbloqueada · 5 % |
  | Ana | Estudiar Asistido | Progreso de práctica confirmado; barra anterior por conciliar |

  <divider/>
  **Nueva metodología compartida: Coestudio — Fundamentos**

  <text size="sm">Los cuatro han aprendido a intercambiar explicaciones, realizar ejercicios supervisados y reconocer errores. El Coestudio formal queda como habilidad candidata para futuras sesiones.</text>
</box>

**Take:** ¡¡¡LO CONSEGUIMOS!!!

**Gareth:** No siento nada diferente.

**Take:** ¡Porque no es una poción mágica, Gareth! ¡Ahora sabes cómo estudiar mejor!

**Rhys:** Puedo entender por qué mis errores se repiten y cómo corregirlos.

**Megan:** ¡Y podemos diseñar ejercicios entre nosotros!

**Ana:** ¡Ahora todos sabemos estudiar asistidos!

**THE GAMER:** *«Los desbloqueos representan capacidades adquiridas mediante entrenamiento real. No reciben las ventajas exclusivas de Gamer's Growth».*

---

## 19:20 — Evaluación del Maestro

Take reúne los apuntes.

El Sistema abre un panel.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **TAKE — RESULTADOS ACADÉMICOS**
    <badge color="success">Sesión completa</badge>
  </row>
  <box gap={1}>
    <row justify="between">
      <text weight="medium">Maestro III</text>
      **11 % → 23 %**
    </row>
    <box background="surface-tertiary" radius="full" height="9px" clip>
      <box background="#16a16c" width="23%" height="100%" radius="full"/>
    </box>
  </box>
  <divider color="subtle"/>
  | Concepto | Resultado |
  |---|---:|
  | EXP por instrucción y ejercicios | +126 |
  | Nivel de Take | 37 |
  | EXP hacia nivel 38 | 144 |
  | HP | 521/521 |
  | MP de Take | 436/436 |
  | Puntos libres | 2 |
  | Alumnos con Estudiar Asistido | 4/4 |

  <caption>Los 126 EXP corresponden a actividades de enseñanza y supervisión con Gamer's Growth ya aplicado. Las misiones fijas no se cobran nuevamente. Take no ha utilizado magia propia adicional desde el ascenso; los costes de práctica elemental corresponden a los alumnos.</caption>
</box>

**THE GAMER:** *«Has desarrollado una metodología replicable de entrenamiento. Los estudiantes pueden organizar ejercicios similares por iniciativa propia».*

**Take (pensando):** *Papi, esto me gusta. ¡Ahora sí parece que estamos formando un equipo que puede crecer sin depender de mí para todo!*

**THE GAMER:** *«La independencia de tus compañeros es una de las consecuencias más importantes de esta enseñanza».*

---

## 19:25 — La siguiente decisión

Las primeras lámparas del patio comienzan a encenderse.

Gareth bebe agua. Megan y Rhys repasan los apuntes. Ana se sienta cerca de Take.

**Ana:** ¿Sabes qué sería bonito?

**Take:** ¿Qué cosa, Anita?

**Ana:** Que algún día podamos enseñar a otras personas. No solamente magia. También lectura, oficios, alquimia...

**Take:** ¡Una academia de verdad!

**Ana:** ¡Sí!

Take sonríe.

**THE GAMER:** *«Proyecto potencial registrado. No existe todavía una institución formal, edificio ni autorización. Tu experiencia actual puede servir como fundamento para futuras actividades de enseñanza».*

Ana levanta la vista hacia Take.

**Ana:** ¿Y mañana seguimos estudiando?

**Take:** ¡Claro que sí!

Gareth se acerca.

**Gareth:** Aunque antes deberíamos revisar cómo enfrentarnos a esos goblins.

**Rhys:** Tenemos mejores herramientas de coordinación, pero aún necesitamos experiencia en situaciones reales.

**Megan:** Y deberíamos practicar nuestra formación antes de salir.

Take contempla a sus compañeros.

Todavía queda tiempo antes de descansar.

---

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Entrenar los minijuegos a mayor dificultad!",d:"Preparar una segunda ronda con desafíos avanzados, QTE más exigentes y nuevas oportunidades de habilidades."},
    {n:"2",t:"¡Completar la misión diaria difícil!",d:"Entrenar magia y meditación antes de dormir. Cobrar los 683 EXP y el sello solo cuando se cumplan sus requisitos."},
    {n:"3",t:"¡Diseñar la futura Academia de Take!",d:"Conversar con Anita sobre libros, enseñanza, alumnos, profesores, oficios y posibilidades reales de fundar una academia."},
    {n:"4",t:"¡Planear la incursión goblin!",d:"Utilizar lo aprendido para preparar la exploración de las zonas reportadas por Gwen. Revisar equipo, riesgos, tácticas y contratos."},
    {n:"5",t:"¡Cena, descanso y preparación del día siguiente!",d:"Cerrar el entrenamiento, cocinar, revisar las misiones de todos, practicar meditación y dejar preparada la jornada siguiente sin saltarse decisiones importantes."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde el 15 de Solalto Año 1, 19:25, conservando resultados de la Academia y todas las macros.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

Puedes combinar varias opciones. **Hora actual: 19:25 del 15 de Solalto, Año 1.** La partida permanece aquí hasta tu siguiente decisión.

---

**User:**

4 y 5 vamos a aceptar la mision, pero primero haremos reconocimiento de la zona..... y luego aplicaremos emboscadas a lo goblin slayer para acabarlos...( si alguna de las chicas se pone sentimental....  explicarle lo que hacian los goblins en goblin slayer.... no hay un goblin bueno)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 255 · El cazador de goblins</text>

<row gap={2} align="center" wrap="wrap">
  <badge>15 de Solalto · Año 1</badge>
  <badge color="success">Opciones 4 + 5 combinadas</badge>
</row>

<AsyncImage query="dark medieval fantasy eastern european forest at dusk ominous narrow ravine torchlights distant hidden goblin camp, four adventurers silhouettes on hill watching forest, dark fantasy RPG cinematic wide landscape" aspectRatio="16:9"/>

## 19:25 — Patio de entrenamiento de Cernova

Gareth termina de guardar su escudo. Megan y Rhys recogen los apuntes de la academia, mientras Ana observa el libro sobre goblins que compraron a Edmund.

Take permanece mirando el mapa.

**Take:** Equipo, mañana iremos al gremio.

**Gareth:** ¿Por los goblins?

**Take:** Exactamente. Vamos a aceptar una misión relacionada con ellos. Pero hay una condición.

**Megan:** ¿Cuál?

**Take:** ¡Nadie va a lanzarse de cabeza a una guarida!

**Rhys:** Primero reconocimiento.

**Take:** ¡Exactamente! Quiero saber dónde están, cuántos son, cómo se desplazan, dónde vigilan y qué rutas utilizan.

**Gareth:** ¿Y después?

Take sonríe, aunque su expresión se vuelve más seria.

**Take:** Después decidiremos cómo neutralizar la amenaza. Si tenemos ventaja, usaremos emboscadas. No pienso regalarles un combate justo cuando podemos protegernos aprovechando el terreno.

**THE GAMER:**

*«Estrategia reconocida: reconocimiento, evaluación, aislamiento de amenazas y enfrentamientos controlados. Compatible con F1, F5, P1 y R1».*

---

## 19:35 — ¿Qué sabemos realmente de los goblins?

Take extiende el informe de Gwen.

<box border radius="lg" padding={3} gap={2}>
  **INTELIGENCIA DISPONIBLE — CERNOVA**

  | Sector | Información confirmada |
  |---|---|
  | Camino de los Carboneros | Actividad goblin y campamento temporal reportados |
  | Quebrada del Fresno Oscuro | Presencia armada probable; estructuras pendientes de verificar |
  | Relación entre grupos | Posible conexión por marcas territoriales |
  | Número de enemigos | Desconocido |
  | Jefe o líder | No identificado |
  | Bestiario Goblin | Grado A |

  <text color="secondary" size="xs">Fuente de la partida: informe de Gwen. Todavía no existe información suficiente para confirmar una guarida permanente, una población numerosa ni un líder.</text>
</box>

**Ana:** Take, hay algo que quiero preguntarte.

**Take:** Dime, Anita.

**Ana:** ¿Y si encontramos goblins que no intentan atacarnos? ¿Tenemos que matarlos también?

Take guarda silencio unos segundos.

**Take:** Te voy a contar algo de una historia de mi mundo. Se llamaba *Goblin Slayer*.

**Megan:** ¿El asesino de goblins?

**Take:** Sí. En esa historia, los goblins no eran simples monstruos molestos. Atacaban aldeas, secuestraban personas, masacraban familias y cometían atrocidades contra sus cautivos. El protagonista aprendió que subestimarlos podía acabar en tragedia.

Gareth aprieta el puño.

**Gareth:** Entonces eran una amenaza terrible.

**Take:** Muchísimo. Y por eso no quiero confiarme ni arriesgar a ninguno de ustedes.

**Rhys:** Pero esa historia no demuestra que los goblins de nuestro mundo sean idénticos.

Take lo mira y asiente.

**Take:** Correcto. No vamos a confundir una historia con las pruebas de nuestro terreno. Pero tampoco vamos a ignorar señales de peligro ni permitir que nos engañen.

**Ana:** Entonces, si encontramos pruebas de que están atacando personas, actuaremos.

**Take:** Sin dudar cuando haya que defender a alguien. Y sin exponernos innecesariamente.

**THE GAMER:**

*«La hostilidad y las capacidades de los grupos presentes deberán confirmarse mediante observación. La clasificación de una especie no sustituye la evaluación de cada encuentro».*

Megan cierra el libro.

**Megan:** Entonces necesitamos información. Cuanta más, mejor.

**Take:** ¡Esa es mi maga de viento!

---

## 20:00 — Plan de reconocimiento y combate

<box border radius="xl" padding={3} gap={3}>
  **OPERACIÓN: SOMBRAS DEL FRESNO**

  <text color="secondary" size="sm">Nombre provisional asignado por Take. No constituye todavía el título oficial del contrato del gremio.</text>
  <list marker="number" connector="solid" gap={2}>
    <list-item>
      **Reconocimiento inicial**

      Investigar accesos, señales de movimiento y posiciones observables sin entrar directamente en combate.
    </list-item>
    <list-item>
      **Identificación de amenazas**

      Aplicar Observe VI y Bestiario Goblin A. Registrar patrones, resistencia y capacidades sin inventar estadísticas.
    </list-item>
    <list-item>
      **Evaluación táctica**

      Determinar si existen oportunidades de enfrentamiento con ventaja, rutas de retirada y medios para evitar que el grupo quede rodeado.
    </list-item>
    <list-item>
      **Enfrentamientos mediante QTE**

      Si se confirma una amenaza y se decide atacar, ejecutar combates RPG con decisiones, consumo real de recursos y consecuencias.
    </list-item>
    <list-item>
      **Recuperación y registro**

      Aplicar R1 cuando corresponda, revisar resultados del Bestiario y calcular la EXP individual y compartida.
    </list-item>
  </list>
</box>

**THE GAMER:** *«Advertencia: Gamer's Party Growth I no elimina la necesidad de participación real. La EXP adicional solo se generará en los encuentros y misiones elegibles».*

**Take:** Entendido, papi.

**Gareth:** ¿Ana vendrá también?

Take se vuelve hacia ella.

**Ana:** Quiero ir. Llevo mucho tiempo estudiando y entrenando para viajar algún día.

**Take:** Entonces vamos a prepararte con cuidado. No quiero que tu primera expedición peligrosa sea un desastre.

**Ana:** ¡Puedo ayudar con magia de agua, luz y alquimia!

**Megan:** También podríamos mantenerla dentro de nuestra formación.

**Rhys:** Pero antes deberíamos verificar cuánto puede sostener su canalización.

**Take:** Buena idea. Mañana decidiremos su función después de conocer las condiciones del contrato.

---

## 20:25 — La Vela de Abedul: cena y revisión de recursos

<AsyncImage query="warm rustic medieval eastern european fantasy tavern interior wooden dining table hearty stew bread five adventurers eating together candlelight cozy night atmosphere cinematic" aspectRatio="16:9"/>

De regreso en *La Vela de Abedul*, encuentran a Doru trabajando en la cocina.

**Doru:** ¡Miren quiénes aparecen! ¿Otra vez entrenando hasta la noche?

**Take:** ¡Estamos construyendo el futuro de la educación, Doru!

**Doru:** Pues el futuro de la educación también tiene que cenar.

**Take:** ¡JAJAJA! ¡Eso sí!

Ilinca está revisando las cuentas del establecimiento.

**Ilinca:** ¿Cuántos libros compraste hoy, Jhonatan?

**Take:** Solamente tres.

**Ilinca:** Esa respuesta suena sospechosamente orgullosa.

**Ana:** ¡Y estuvimos estudiando toda la tarde!

**Ilinca:** Entonces espero que hayan aprendido a no gastar todo en libros.

Take finge una expresión ofendida.

La cena transcurre entre conversaciones y comentarios sobre los ejercicios. Take aprovecha para revisar sus provisiones, el estado de la lanza y las durabilidades de su equipo.

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **INVENTORY IV — REVISIÓN PREVIA A EXPEDICIÓN**

  | Equipo | Estado |
  |---|---|
  | Lanza de fresno e hierro | Normal, sin mejora |
  | Chaleco del Lancero Resonante B+ | 42/80 |
  | Brazales Sincronizados B+ | 58/85 |
  | Anillo de Flujo de Maná | Equipado |
  | Pulsera de Circulación Arcana B | Equipada |
  | Kit de Reparación B | 1 disponible según último corte |
  | Libros adquiridos | 3 |

  <text color="secondary" size="xs">No se ha reparado ni modificado ningún equipo. El consumo exacto de la cena permanece pendiente de liquidación; no se inventa un descuento monetario.</text>
</box>

---

## 21:15 — La última misión diaria

Take se retira a un espacio tranquilo para realizar la meditación y el entrenamiento avanzado que todavía tenía pendientes.

Primero practica movimientos controlados de lanza y canalización, después repasa mentalmente las secuencias de la academia y termina con una sesión de meditación.

**Take:** Papi, ahora sí terminamos lo que debíamos hacer hoy.

**THE GAMER:** *«La práctica avanzada y la meditación han sido verificadas».*

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **MISIÓN DIARIA DIFÍCIL COMPLETADA**
  </row>
  <text weight="medium">Entrenamiento avanzado y meditación</text>
  <grid columns={2} gap={3}>
    <grid-item>
      <text color="secondary" size="xs">EXP fija</text>
      <title size="lg">+683</title>
    </grid-item>
    <grid-item>
      <text color="secondary" size="xs">Sellos gacha</text>
      <title size="lg">+1</title>
    </grid-item>
  </grid>
  <divider/>
  | Registro | Estado |
  |---|---|
  | Nivel | 37 |
  | EXP | 827/4.700 |
  | Sellos | 14 |
  | Diarias del 15 | 3/3 cobradas |
  | Semanal principal | Ya cobrada |
  | Mensual | Ya cobrada |

  <caption>La recompensa fija no recibe otro multiplicador ×3. La EXP de práctica adicional no se cuantifica sin una conciliación de sus ejercicios.</caption>
</box>

Take termina su rutina nocturna. Más tarde, después de asearse y ordenar su equipo, se acuesta.

**THE GAMER:** *«Descansa. Mañana comenzará una nueva jornada de exploración».*

---

## 16 de Solalto — 07:00

<AsyncImage query="medieval eastern european fantasy town Cernova morning sunrise stone buildings adventurers guild timber framed building warm soft light peaceful street cinematic fantasy" aspectRatio="16:9"/>

La luz del amanecer ilumina las ventanas de Cernova.

Take despierta descansado.

**THE GAMER:** *«Buenos días. Recuperación nocturna completada. Nuevas misiones diarias disponibles».*

### Nuevas misiones diarias — 16 de Solalto

| Dificultad | Objetivo | Recompensa |
|---|---|---|
| Fácil | Registrar tres indicios de actividad goblin | 240 EXP |
| Media | Completar un reconocimiento sin bajas del grupo | 480 EXP |
| Difícil | Resolver un encuentro de rango D con coordinación de PARTY | 720 EXP + 1 sello |

Las misiones son independientes del contrato del gremio. No se cobran por anticipado.

Take realiza sus preparativos matutinos, desayuna con sus compañeros y repasa los libros.

---

## 08:20 — ¡Gwen, venimos por los goblins!

<AsyncImage query="medieval fantasy adventurers guild reception desk professional young woman clerk dark vest parchment documents wooden guild hall four adventurers standing before counter cinematic realistic fantasy" aspectRatio="16:9"/>

Gwen levanta la vista cuando Take entra acompañado de Gareth, Megan y Rhys. Ana también ha acudido para escuchar los detalles.

**Gwen:** Buenos días, Take. ¿En qué puedo ayudarte?

**Take:** ¡Gwen! ¡Venimos a hablar de los goblins!

Gwen deja su pluma.

**Gwen:** Supongo que leíste el informe de los exploradores.

**Take:** Sí. Queremos aceptar una misión relacionada con esa amenaza. Pero primero haremos reconocimiento.

**Gwen:** Me alegra que no pretendas atacar una posición desconocida.

Gwen busca entre los documentos de la mesa.

**Gwen:** Tenemos un encargo de investigación y reducción de amenazas en la zona de los Carboneros. Pero escucha las condiciones antes de firmar.

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **CONTRATO PROPUESTO — RANGO D**
    <badge>Verificación y control</badge>
  </row>
  **Incidentes goblin en los accesos forestales**

  <text color="secondary" size="sm">Sector: Camino de los Carboneros y accesos hacia la Quebrada del Fresno Oscuro</text>
  <divider/>
  **Objetivos del encargo**

  - Reconocer los sectores reportados por exploradores.
  - Documentar presencia, rutas y amenazas.
  - Neutralizar ataques hostiles cuando corresponda.
  - Comunicar al gremio cualquier asentamiento o concentración peligrosa identificada.

  **Condiciones:** no se exige entrar en una guarida desconocida sin reconocimiento. Cualquier amenaza de mayor escala debe notificarse.

  <text color="secondary" size="xs">La recompensa económica exacta está pendiente de verificación documental con Gwen; no se incorpora una cantidad inventada al patrimonio.</text>
</box>

**Gwen:** ¿Aceptas estas condiciones?

**Take:** ¡Sí! Primero información. Después combatiremos si la situación lo requiere.

Gwen registra la aceptación.

*¡TIN!*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **CONTRATO D ACEPTADO**
  </row>
  <text size="sm">Se incorpora al registro de misiones activas de Take. Sin recompensa cobrada y sin enemigos derrotados.</text>
</box>

---

## 09:05 — Comienza la operación de reconocimiento

<AsyncImage query="dark fantasy dense pine forest narrow old charcoal burners trail wet ground broken twigs moss tracks and hidden goblin footprints adventurers scouting from distant ridge in morning mist cinematic wide angle" aspectRatio="16:9"/>

El grupo abandona los caminos principales y se aproxima a los accesos boscosos.

Take ordena detenerse antes de entrar en un sector donde los exploradores habían señalado indicios de actividad.

**Take:** Desde aquí no avanzamos todos juntos sin saber qué hay delante.

**Gareth:** Puedo mantener la retaguardia.

**Megan:** Puedo observar si el viento trae humo o sonidos.

**Rhys:** Yo revisaré nuestras referencias de posición.

**Ana:** Y yo puedo ayudarlos a identificar rastros junto al terreno húmedo.

Take asiente.

**Take (pensando):** *Papi, F1 y F5. Quiero observarlo todo. Nada de iniciar combates todavía.*

**THE GAMER:** *«Macros de reconocimiento habilitadas. Bestiario Goblin A disponible. No hay ejemplares identificados visualmente».*

Entre las raíces de un árbol encuentran una marca parcialmente cubierta por barro.

Más adelante se distingue una pequeña zona de tierra removida.

No es suficiente para confirmar cuántos goblins han pasado por allí.

**THE GAMER:** *«Indicios potenciales. Es necesaria una comprobación más cercana antes de atribuirlos a la actividad goblin».*

Take se agacha.

**Take:** Equipo, aquí empieza el verdadero trabajo.

---

## QTE — Reconocimiento sin ser descubierto

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs" weight="medium">F1 + F5 + P1 · RECONOCIMIENTO</text>
      <title size="lg">Primer contacto con el terreno</title>
    </box>
    <badge color="warning">Decisión táctica</badge>
  </row>
  <text size="sm">El grupo aún no ha localizado enemigos. Debe decidir cómo continuar la investigación del sector, preservando su seguridad y evitando alertar a posibles ocupantes.</text>
  {@body const options=[
    {n:"1",t:"Observación a distancia",d:"Examinar el terreno y los indicios desde una posición protegida. Menor exposición, información potencialmente limitada."},
    {n:"2",t:"Exploración escalonada",d:"Avanzar en grupos coordinados, manteniendo señales y posibilidad de repliegue. Requiere buena comunicación."},
    {n:"3",t:"Inspección de huellas",d:"Utilizar Observe VI, Tasación V y los conocimientos del Bestiario para comprobar los rastros."},
    {n:"4",t:"Dragon Mode + reconocimiento avanzado",d:"Activar F1/F5, analizar rutas, peligros y señales mediante un QTE de percepción, sin atacar."},
    {n:"5",t:"Reconocimiento integral",d:"Combinar observación, análisis de rastros y coordinación de PARTY. Investigar antes de decidir si existe una oportunidad de enfrentamiento."}
  ]}
  <box gap={2}>
    {#each options as o}
      <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa el reconocimiento desde el 16 de Solalto, Año 1, 09:05. No iniciar ataques hasta evaluar la información.")}>
        <row align="center" justify="between">
          **{o.n}. {o.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{o.d}</text>
      </pressable>
    {/each}
  </box>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ESTADO — 16 DE SOLALTO, 09:05**

  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 37 |
  | HP | 521/521 |
  | MP | 436/436 |
  | EXP | 827/4.700 |
  | Puntos libres | 2 |
  | Sellos gacha | 14 |
  | Contrato D | Aceptado |
  | Reconocimiento | En curso |
  | Goblins localizados | Ninguno confirmado |
</box>

**THE GAMER:** *«Recuerda, Take: conocer el terreno antes del combate puede valer más que cualquier ataque poderoso. Tu equipo está preparado para seguir tus indicaciones».*

**Hora detenida: 09:05 del 16 de Solalto, Año 1.**

---

**User:**

5 ( usar supersalto todos y moverse por los arboles........ recolectar nuevas flores y plantas.... si encontramos algo nuevo.... sera genial para paladar alquimico)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 256 · Los ojos del bosque</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="success">Opción 5 · Reconocimiento integral</badge>
</row>

<AsyncImage query="cinematic dark fantasy ancient Carpathian forest, towering oak and pine trees, five medieval fantasy adventurers moving stealthily between enormous branches high above misty forest ground, spear fighter leading, shield warrior, wind mage, light mage and water mage, detailed immersive fantasy RPG illustration wide landscape" aspectRatio="16:9"/>

## 09:05 — Camino de los Carboneros, bosque de Cernova

Take observa las copas de los árboles. Las ramas se entrelazan formando caminos naturales sobre el terreno.

**Take:** ¡Papi! ¡Tengo una idea! ¿Y si nos movemos por los árboles utilizando supersaltos?

**THE GAMER:** *«Salto Impulsado I disponible. Sin embargo, tus compañeros todavía no poseen esa misma habilidad».*

**Take:** ¿Y no podemos enseñarles a hacerlo?

**THE GAMER:** *«Puedes enseñarles los principios de desplazamiento asistido. Megan puede utilizar viento; Rhys, referencias luminosas; Gareth deberá recurrir principalmente a su fuerza, equilibrio y apoyo del grupo. Ana todavía necesita asistencia para saltos elevados».*

Take se vuelve hacia sus compañeros.

**Take:** ¡Cambio de planes! ¡Vamos por arriba! Quiero que aprendan a desplazarse entre ramas, pero nadie saltará más allá de sus capacidades.

**Gareth:** ¿Con escudo y armadura?

**Take:** ¡JAJAJA! ¡Tú serás nuestro tanque volador!

**Gareth:** Eso no me tranquiliza.

**Megan:** Puedo ayudar a amortiguar los saltos con pequeñas corrientes de viento.

**Ana:** ¡Yo también quiero intentarlo!

**Take:** ¡Anita, empezamos con ramas bajas! No quiero una aprendiz convertida en proyectil.

**Ana:** ¡JAJAJA! ¡Está bien!

---

## 09:12 — ¡Super Salto!

Take flexiona las piernas y concentra una pequeña cantidad de maná.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **F2 + P1 — MOVILIDAD VERTICAL**

  <row justify="between" align="center">
    <text>Salto Impulsado I</text>
    **Activo**
  </row>
  <row justify="between" align="center">
    <text>Refuerzo Corporal II</text>
    **Sinergia**
  </row>
  <row justify="between" align="center">
    <text>Enlace Táctico I</text>
    **Disponible**
  </row>
  <divider color="subtle"/>
  <text color="secondary" size="sm">El desplazamiento exige comprobar la resistencia de las ramas, distancia de salto, estabilidad del aterrizaje y capacidad de cada compañero. La formación no obtiene automáticamente Salto Impulsado por observar a Take.</text>
</box>

**Take:** ¡Vean cómo lo hago!

Un impulso breve recorre sus piernas.

*¡FUUUSH!*

Take asciende hasta una rama gruesa, se agarra al tronco y recupera el equilibrio.

La madera cruje levemente.

**THE GAMER:** *«Aterrizaje estable. Rama resistente. Altura aproximada: cuatro metros».*

**Take:** ¡¡¡JAJAJA!!! ¡ESTO ES GENIAL!

Desde abajo, Gareth levanta la mirada.

**Gareth:** ¿Y cómo demonios se supone que suba yo?

**Take:** ¡Con técnica, fuerza y un poquito de ayuda!

Megan genera una corriente ascendente mientras Gareth utiliza los apoyos del tronco. No vuela: escala y recibe asistencia para alcanzar una plataforma natural más baja.

Rhys establece referencias luminosas discretas sobre los puntos de apoyo. Ana utiliza raíces y ramas cercanas al suelo, practicando desplazamientos cortos.

Take supervisa mediante M1.

**Take:** ¡Recuerden! ¡El objetivo no es saltar más alto, sino llegar sanos al siguiente árbol!

**THE GAMER:** *«Principio pedagógico confirmado: desplazamiento vertical asistido. El grupo puede desarrollar técnicas propias de movilidad mediante práctica adicional».*

---

## 09:28 — El bosque desde arriba

<AsyncImage query="high viewpoint from ancient forest branches overlooking misty medieval woodland with a hidden charcoal burners trail, sunbeams mossy rocks ferns and distant thin smoke rising through canopy dark fantasy exploration cinematic" aspectRatio="16:9"/>

El grupo alcanza una zona con ramas suficientemente anchas y cercanas para mantener una ruta parcial en altura.

Take avanza primero.

**Take (pensando):** *Papi, F1, F4 y F5 activos. Quiero reconocer el terreno y recoger cualquier planta interesante que encontremos.*

**THE GAMER:** *«Macros de observación, análisis de enemigos y recolección activadas. Recuerda que algunas plantas pueden ser tóxicas o producir efectos desconocidos».*

**Take:** *¡Por eso tenemos Paladar Alquímico!*

**THE GAMER:** *«Paladar Alquímico no concede inmunidad a venenos. Primero identificar, analizar y comprobar seguridad. La degustación es una fase posterior».*

**Take:** *¡Bueno, papi! ¡No vamos a comernos la primera seta misteriosa que encontremos!*

A cierta distancia, un pequeño claro aparece entre las copas.

Rhys señala el terreno.

**Rhys:** Hay un sendero poco marcado. Parece que algo pasa frecuentemente por allí.

**Gareth:** Veo ramas partidas.

**Megan:** Y el viento trae un olor tenue a humo.

Ana observa una agrupación de flores de color violeta cerca de una zona rocosa.

**Ana:** ¡Take! ¡Mira esas flores!

Take sonríe.

**Take:** ¡¡¡TESORO BOTÁNICO!!!

---

## 09:40 — ¡Nuevas especies vegetales!

El grupo desciende hasta una pequeña terraza natural, fuera del sendero principal.

Take examina las plantas sin arrancarlas inmediatamente.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="leaf" color="success"/>
    **F4 — REGISTRO BOTÁNICO**
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <AsyncImage query="fantasy botany violet blue bell-shaped wildflowers with silvery veins on petals growing on moist mossy limestone forest floor macro botanical photography magical realism" aspectRatio="4:3"/>
      **Campanilla de Rocío**

      <text color="secondary" size="xs">Flores violetas con nervaduras plateadas. Especie local todavía no registrada por Take.</text>
    </grid-item>
    <grid-item>
      <AsyncImage query="fantasy forest herb thin emerald green leaves with silver underside growing at base of ancient tree roots detailed botanical close up natural light" aspectRatio="4:3"/>
      **Hierba de Veta Plateada**

      <text color="secondary" size="xs">Hojas estrechas y reverso plateado, próximas a raíces húmedas.</text>
    </grid-item>
    <grid-item>
      <AsyncImage query="fantasy woodland small amber translucent wild berries on low thornless shrub in damp European forest botanical macro photography" aspectRatio="4:3"/>
      **Bayas de Ámbar Silvestre**

      <text color="secondary" size="xs">Frutos anaranjados en arbusto bajo. Comestibilidad desconocida.</text>
    </grid-item>
    <grid-item>
      <AsyncImage query="pale blue luminous lichen on dark damp stone in deep medieval fantasy forest macro natural glowing blue-green texture" aspectRatio="4:3"/>
      **Liquen de Piedra Azulada**

      <text color="secondary" size="xs">Liquen adherido a roca húmeda; posible utilidad alquímica por investigar.</text>
    </grid-item>
  </grid>
  <divider/>
  **Estado de identificación:** observación preliminar. Los nombres son denominaciones de campo, no identificaciones taxonómicas definitivas.
</box>

**Ana:** ¡Nunca había visto unas flores así!

**Take:** ¡Yo tampoco! ¡Papi, TASACIÓN!

Una serie de líneas luminosas recorre las muestras.

**THE GAMER:** *«No se han confirmado propiedades medicinales, alimentarias ni mágicas. Puedes recolectar pequeñas muestras para investigación sin agotar las poblaciones locales».*

Take utiliza su equipo de recolección para obtener pequeñas cantidades.

Megan observa las flores de campanilla.

**Megan:** Estas parecen reaccionar cuando pasa una corriente de aire.

**Rhys:** Quizá sea simplemente su estructura.

**Take:** ¡Entonces tendremos que estudiarlo!

### Recolección verificada

| Material | Cantidad | Estado |
|---|---:|---|
| Campanilla de Rocío | 4 flores | Muestra |
| Hierba de Veta Plateada | 3 tallos | Muestra |
| Bayas de Ámbar Silvestre | 5 bayas | Sin degustar |
| Liquen de Piedra Azulada | 2 porciones pequeñas | Muestra |
| **Total** | **14 muestras** | INVENTORY IV |

**THE GAMER:** *«Las muestras se mantienen separadas y etiquetadas. Ninguna se ha consumido».*

---

## 10:05 — ¡Paladar Alquímico!

Take se sienta sobre una roca y examina una de las bayas anaranjadas.

**Take:** Papi, vamos a investigar. ¿Qué podemos hacer con Paladar Alquímico III?

**THE GAMER:** *«Puedes relacionar características sensoriales con sustancias que ya conoces, pero una muestra desconocida podría contener toxinas que no detectas mediante sabor u olor».*

**Take:** ¡Entonces primero hacemos análisis, nada de probar a ciegas!

Ana se acerca con sus apuntes.

**Ana:** Podemos comparar su forma, olor, pulpa y reacción ante pruebas sencillas.

**Take:** ¡Exactamente, Anita! ¡Macro F3 y O5 de análisis, sin síntesis todavía!

Ambos estudian las muestras. Take registra características externas, compara los resultados con sus conocimientos botánicos y separa materiales de identificación incierta.

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="flask-conical" color="success"/>
    **ANÁLISIS ALQUÍMICO PRELIMINAR**
  </row>
  <row justify="between">
    <text>Paladar Alquímico III</text>
    **38 % → 40 %**
  </row>
  <row justify="between">
    <text>EXP de Take</text>
    **+36**
  </row>
  <row justify="between">
    <text>Muestras consumidas</text>
    **0**
  </row>
  <divider color="subtle"/>
  <text color="secondary" size="xs">El progreso corresponde al análisis comparativo y al entrenamiento del método, no a una degustación. Los posibles efectos siguen sin identificar.</text>
</box>

**Ana:** ¡Podríamos llevarlas a Vasile para preguntar si conoce alguna!

**Take:** ¡Buena idea! ¡Y tal vez Edmund tenga libros sobre ellas!

**THE GAMER:** *«Investigación botánica secundaria registrada».*

---

## 10:20 — ¡Indicios de actividad goblin!

<AsyncImage query="ominous dark fantasy forest trail seen from hidden position above, small crudely made goblin watchpost of branches beside charcoal path, scattered footprints mud, smoke behind thick pine trees, no visible goblins, cinematic suspense" aspectRatio="16:9"/>

Take levanta una mano.

Todos se detienen.

**Take (en voz baja):** ¿Escucharon eso?

Un golpe seco resuena entre los árboles.

Después, algo parecido a un gruñido.

Gareth se agacha detrás de una rama gruesa.

**Gareth:** Viene del sendero.

Megan observa las hojas.

**Megan:** El viento está cambiando. El olor a humo es más fuerte.

Rhys señala una estructura parcialmente oculta entre varios troncos.

**Rhys:** Allí. Parece una pequeña plataforma de vigilancia.

Take activa Observe VI.

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **F5 — ANÁLISIS DE TERRENO**
    <badge color="warning">Actividad sospechosa</badge>
  </row>
  | Elemento | Observación |
  |---|---|
  | Estructura de madera | Plataforma improvisada |
  | Huellas próximas | Pequeñas, posiblemente humanoides |
  | Humo | Procedencia sin verificar |
  | Sonidos | Voces o gruñidos no identificados |
  | Goblins visibles | Ninguno confirmado |
  | Riesgo | Posible puesto de vigilancia |

  <text color="secondary" size="xs">El Bestiario Goblin A todavía no permite atribuir con certeza cada indicio a un ejemplar o grupo concreto.</text>
</box>

**Take (pensando):** *Papi, debemos acercarnos con mucho cuidado.*

**THE GAMER:** *«La plataforma podría estar ocupada o ser parte de una posición de vigilancia. Antes de aproximarte es recomendable verificar el entorno».*

---

## 10:25 — El grupo en las alturas

Take observa a sus compañeros.

Ana permanece sobre una rama baja y firme. Gareth está apoyado junto al tronco de un árbol grande. Megan y Rhys conservan posiciones desde las que pueden observar el sendero.

**Gareth:** ¿Qué hacemos?

**Take:** Primero comprobamos si hay goblins de verdad. Después veremos si podemos acercarnos sin que nos detecten.

**Ana:** ¿Y las plantas?

**Take:** ¡Seguras en INVENTORY! ¡No vamos a perder nuestros tesoros!

**Megan:** Entonces debemos decidir rápido. No sabemos cuánto tiempo permanecerá despejado el sendero.

**THE GAMER:** *«Reconocimiento en curso. La posición actual ofrece cobertura parcial, pero no garantiza ocultamiento absoluto».*

---

## Estado actualizado — 16 de Solalto, 10:25

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={3}>
    {#each [{n:"HP",v:"521 / 521"},{n:"MP",v:"424 / 436"},{n:"EXP",v:"863 / 4.700"},{n:"Puntos libres",v:"2"},{n:"Sellos",v:"14"},{n:"Muestras nuevas",v:"14"}] as x}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{x.n}</text>
          <text weight="medium" tabularNums>{x.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Seguimiento | Estado |
  |---|---|
  | Contrato D | Activo |
  | Reconocimiento | En curso |
  | Bestiario Goblin | A |
  | Paladar Alquímico | III · 40 % |
  | Nuevas muestras botánicas | 14 |
  | Misión fácil | Indicios en evaluación |
  | Misión media | Pendiente |
  | Misión difícil | Pendiente |
</box>

## ¿Cuál será nuestro siguiente movimiento?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Reconocimiento silencioso!",d:"Observar la estructura desde los árboles y esperar a identificar sus posibles ocupantes."},
    {n:"2",t:"¡Buscar un punto de observación mejor!",d:"Desplazarnos por una ruta elevada más segura para examinar la zona sin acercarnos directamente."},
    {n:"3",t:"¡Analizar las huellas!",d:"Descender prudentemente y usar Observe VI, Tasación y Bestiario para averiguar qué criaturas han pasado."},
    {n:"4",t:"¡Preparar una emboscada!",d:"Estudiar el terreno y disponer al equipo para reaccionar ante una amenaza confirmada. No atacar todavía."},
    {n:"5",t:"¡Exploración integral + Dragon Mode!",d:"Combinar F1, F4, F5, P1 y M1: vigilar desde arriba, analizar los indicios y seguir recolectando recursos seguros mientras buscamos evidencia sobre los goblins."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 16 de Solalto Año 1 a las 10:25, manteniendo las macros, el inventario y la PARTY.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**Hora actual: 10:25 del 16 de Solalto, Año 1.** La partida permanece detenida hasta tu siguiente decisión.

---

**User:**

1 2 3

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 257 · Las huellas bajo el puesto de vigilancia</text>

<row gap={2} wrap="wrap" align="center">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="success">Opciones 1 + 2 + 3 combinadas</badge>
</row>

<AsyncImage query="dark medieval fantasy ancient Carpathian forest, hidden goblin wooden lookout platform among tall pine trees, misty woodland path below, adventurers concealed high in oak branches watching from a distance, cinematic dark fantasy illustration 16:9" aspectRatio="16:9"/>

## 10:25 — Camino de los Carboneros

La plataforma improvisada continúa inmóvil entre los árboles.

Take permanece agachado sobre una rama gruesa. Unos metros detrás, Megan observa el sendero mientras Rhys intenta distinguir las marcas que aparecen sobre el barro.

**Take (pensando):** *Papi, primero observamos sin hacer ruido. Después buscamos un punto mejor y finalmente examinamos esas huellas.*

**THE GAMER:** *«Secuencia aceptada. F1 y F5 permanecen disponibles. F4 continuará registrando recursos incidentales, pero no interrumpirá una situación peligrosa».*

Take mira a sus compañeros y señala tres veces hacia delante.

Gareth asiente. Megan detiene las pequeñas corrientes de viento que estaba utilizando para equilibrarse.

**Take (susurrando):** Nada de magia innecesaria. Si nos movemos, lo hacemos juntos.

**Ana:** Entendido.

---

## 10:29 — Primera observación: ¡hay movimiento!

Durante varios minutos no sucede nada.

Entonces una figura pequeña aparece parcialmente detrás de la plataforma.

Lleva algo parecido a una lanza corta.

Una segunda figura cruza el sendero y desaparece entre los arbustos.

**Rhys (susurrando):** Dos movimientos diferentes.

**Gareth:** La segunda figura parecía llevar un arma.

Take activa Observe VI.

Una retícula azul aparece únicamente ante sus ojos.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **F5 — IDENTIFICACIÓN DE ENEMIGOS**
    <badge color="warning">Contacto confirmado</badge>
  </row>
  <box gap={2}>
    **Goblin explorador — Rango E**

    <row justify="between">
      <text color="secondary" size="sm">Bestiario</text>
      **A**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">HP estimado</text>
      **45–60**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Arma observada</text>
      **Lanza corta**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Conducta</text>
      **Vigilancia**
    </row>
  </box>
  <divider/>
  <box gap={2}>
    **Segundo goblin — Clasificación provisional**

    <row justify="between">
      <text color="secondary" size="sm">HP estimado</text>
      **40–65**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Arma</text>
      **No identificada**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Estado</text>
      **Oculto entre arbustos**
    </row>
  </box>
  <caption>Con Bestiario A, los HP son estimaciones. No se muestran valores exactos hasta alcanzar grado S y observar un ejemplar.</caption>
</box>

**Take (pensando):** *¡Por fin, goblins de verdad!*

**THE GAMER:** *«Dos ejemplares observados. No se conoce la cantidad total de ocupantes del sector».*

**Take:** *Perfecto. No vamos a atacar todavía.*

Megan señala unas pequeñas marcas sobre la tierra.

**Megan:** Esos dos parecen recorrer el mismo tramo.

**Rhys:** Pero no sabemos qué hay detrás de la plataforma.

**Take:** Justamente por eso vamos a cambiar de posición.

---

## 10:38 — Segundo objetivo: encontrar una mejor perspectiva

<AsyncImage query="cinematic high viewpoint from massive mossy oak tree branches over dense dark fantasy forest, crude goblin wooden watchtower and narrow trail below, two small goblin sentries far away, misty mountains background atmospheric 16:9" aspectRatio="16:9"/>

Take observa un roble situado a cierta distancia.

Sus ramas parecen ofrecer una vista lateral del puesto.

**Take:** Gareth, quédate cerca del tronco. Megan, nada de impulsos grandes. Rhys, mantén las referencias discretas. Anita, vienes conmigo por las ramas bajas.

**Ana:** ¡Entendido!

Take utiliza un salto impulsado breve para alcanzar el siguiente árbol.

Megan sigue por una ruta más baja, ayudándose con corrientes pequeñas de viento. Gareth avanza principalmente por troncos inclinados y apoyos sólidos, sin intentar imitar los saltos de Take.

Rhys supervisa las distancias.

El desplazamiento tarda varios minutos.

Finalmente, llegan a una posición desde la cual pueden observar el lateral de la plataforma.

Ahora distinguen algo más.

Detrás hay una zona de terreno removido, una fogata apagada y varios objetos dispersos.

**Gareth:** Esto parece un puesto de avanzada.

**Rhys:** No necesariamente una guarida.

**THE GAMER:** *«Evaluación compatible con la evidencia disponible. La estructura podría utilizarse para vigilar una ruta de tránsito».*

Take observa el sendero.

**Take:** Papi, ¿podemos estimar si pasan muchos goblins por aquí?

**THE GAMER:** *«Con las huellas visibles desde esta distancia, no sería fiable. Se requiere inspección del terreno».*

**Take:** Entonces vamos a por las huellas.

---

## 10:50 — Tercer objetivo: ¡el lenguaje del barro!

Take espera hasta que los dos goblins desaparecen detrás de la plataforma.

No presupone que se hayan marchado.

Deja a Gareth y Megan vigilando desde una posición protegida. Rhys conserva contacto visual con Take, mientras Ana se mantiene junto a él.

Descienden hacia una franja de barro que queda separada del sendero principal.

**Take (susurrando):** Anita, no pises las marcas.

**Ana:** ¡Ya las vi!

Take se arrodilla y examina el terreno.

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **F1 + F5 + T1 — RASTREO**
    <badge color="success">Indicios identificados</badge>
  </row>
  | Indicio | Interpretación |
  |---|---|
  | Huellas pequeñas | Compatibles con goblins |
  | Diferentes profundidades | Posibles diferencias de carga o peso |
  | Marcas superpuestas | Tránsito repetido |
  | Ramas rotas | Paso frecuente por zona estrecha |
  | Restos de carbón | Actividad humana o de criaturas cerca del sendero |
  | Rastro hacia el este | Posible ruta secundaria |

  <text color="secondary" size="xs">La lectura no permite establecer todavía el número total de goblins ni la antigüedad exacta de cada huella.</text>
</box>

**Ana:** ¿Por qué algunas marcas son más profundas?

**Take:** Puede deberse al peso, a una carga o a que el suelo estaba más blando.

**Ana:** Entonces no basta con contar huellas.

**Take:** ¡Exactamente! ¡Buena observación!

La macro M1 registra la explicación.

**THE GAMER:** *«Aprendizaje de rastreo en curso. Ana ha distinguido entre observación e interpretación».*

---

## 11:02 — ¡Una pista inesperada!

Ana señala una zona donde el barro parece haber sido removido recientemente.

Hay una marca distinta.

Más grande.

Take la examina.

No corresponde claramente a las huellas pequeñas identificadas anteriormente.

**Ana:** ¿Otro tipo de monstruo?

**Take:** Puede ser. O alguien cargando algo pesado.

**THE GAMER:** *«Identificación insuficiente. Se detecta un patrón de presión diferente, pero no existe evidencia concluyente sobre su origen».*

Desde la posición superior, Megan emite la señal discreta acordada.

Dos golpes suaves sobre la madera.

**Gareth (en voz baja, desde arriba):** Movimiento.

Take levanta la cabeza.

Al otro lado del sendero, uno de los goblins vuelve a aparecer.

Pero esta vez no está solo.

Una tercera figura, algo más corpulenta, camina junto a él.

<AsyncImage query="dark fantasy small group three green skinned goblin scouts emerging from crude wooden watchpost in misty forest, one slightly larger armored goblin with crude shield, ominous realistic fantasy RPG cinematic" aspectRatio="16:9"/>

**Take (pensando):** *Papi... parece que encontramos algo interesante.*

**THE GAMER:** *«Nuevo contacto detectado. La figura más corpulenta no ha sido identificada completamente».*

---

## 11:05 — Informe del reconocimiento

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **MISIÓN DIARIA FÁCIL**
    <badge color="success">Completada</badge>
  </row>
  **Registrar tres indicios de actividad goblin**

  <list marker="bullet" gap={1}>
    <list-item>Presencia visual de goblins armados</list-item>
    <list-item>Huellas compatibles y tránsito repetido</list-item>
    <list-item>Puesto improvisado de vigilancia</list-item>
  </list>
  <divider/>
  <row justify="between">
    <text>EXP fija recibida</text>
    **+240**
  </row>
  <row justify="between">
    <text>EXP actual</text>
    **1.103 / 4.700**
  </row>
  <caption>Se cobra una sola vez. La misión media de reconocimiento sigue pendiente hasta completar la investigación de forma segura.</caption>
</box>

### Registro del Bestiario

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row justify="between">
    **Goblin — Grado A**
    <badge>Investigación avanzada</badge>
  </row>
  <text size="sm">Nuevas observaciones de vigilancia, tránsito y diferencias de equipamiento incorporadas. Todavía no hay información suficiente para alcanzar S.</text>
</box>

---

## Estado de Take — 16 de Solalto, 11:05

<box border radius="xl" padding={3} gap={3}>
  <grid columns={2} gap={3}>
    {#each [{n:"Nivel",v:"37"},{n:"EXP",v:"1.103 / 4.700"},{n:"HP",v:"521 / 521"},{n:"MP",v:"424 / 436"},{n:"Puntos libres",v:"2"},{n:"Sellos",v:"14"}] as s}
      <grid-item>
        <box background="surface-secondary" padding={2} radius="md" gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Registro | Estado |
  |---|---|
  | Contrato D | Activo |
  | Goblins observados | 3 distintos como mínimo |
  | Puesto de vigilancia | Confirmado |
  | Posible ruta secundaria | Sin explorar |
  | Bestiario Goblin | A |
  | Misión fácil | Cobrada |
  | Misión media | En curso |
  | Misión difícil | Pendiente |
  | Muestras botánicas | 14 |

  <text color="secondary" size="xs">Los tres ejemplares corresponden al mínimo observado en la zona. No se asume que sean la totalidad del grupo.</text>
</box>

## ¿Qué hará Take?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Investigar al goblin corpulento!",d:"Utilizar Observe VI y F5 desde cobertura para distinguir su equipo, conducta y posible función."},
    {n:"2",t:"¡Seguir la ruta secundaria!",d:"Investigar el rastro hacia el este sin comprometer el reconocimiento del puesto."},
    {n:"3",t:"¡Reunir al equipo y planear!",d:"Regresar a una posición segura, comparar observaciones y preparar el próximo movimiento."},
    {n:"4",t:"¡Preparar una emboscada!",d:"Seleccionar una posición favorable para un eventual combate contra los goblins armados. No atacar hasta confirmar la oportunidad."},
    {n:"5",t:"¡Reconocimiento avanzado + Dragon Mode!",d:"Combinar las cuatro acciones de forma prudente, identificar al tercer goblin, estudiar la ruta y reunir a la PARTY antes de decidir si combatir."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde el 16 de Solalto Año 1, 11:05, conservando la PARTY, el Bestiario y el contrato D.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**Hora detenida: 11:05 del 16 de Solalto, Año 1.** La posición de los goblins continúa bajo vigilancia.

---

**User:**

( no olvidar que tenemos una habilidada para criaturas humanoides volverlas DROPs,)  1 (preguntarle a anita si ya puede pelear con magia de agua, quiero que intente poner una gran burbuja de agua en la cabeza de los goblins y haga k se ahogen, con eso podremos rematarlo facil y sin hacer bulla solo si puede)

---

**Assistant:**

Voy a comprobar la habilidad de drops para humanoides en el Núcleo antes de aplicarla. En la escena, Take consultará a Anita sobre su control del agua y evaluará al goblin más corpulento, sin dar por hecho que ella domina esa técnica ni que el ataque saldrá como se espera.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 258 · La esfera silenciosa</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">11:05 · Reconocimiento goblin</badge>
</row>

<AsyncImage query="dark fantasy Carpathian woodland, three menacing armed goblins near primitive wooden watchtower, seen from concealed moss covered tree branches, small fantasy adventuring party stealthily watching below, dramatic forest mist cinematic RPG concept art widescreen" aspectRatio="16:9"/>

## 11:05 — Entre las raíces del bosque

Take sigue agachado junto a las huellas. Ana permanece cerca, mientras Gareth, Megan y Rhys vigilan desde posiciones elevadas.

El tercer goblin acaba de aparecer junto al puesto de vigilancia.

Es más corpulento que los otros dos. Lleva un escudo pequeño, una protección de cuero desigual y un arma corta colgada de la cintura.

**Take (pensando):** *Papi, primero F5. Quiero saber a qué nos enfrentamos. Y otra cosa: ¡no te olvides de nuestra habilidad para convertir criaturas humanoides en drops!*

**THE GAMER:**

*«Registrado. Loot de Monstruos II y R1 permanecen disponibles para la recuperación de botín. El Núcleo consultado todavía no identifica con precisión una técnica independiente que convierta automáticamente humanoides en drops. No inventaré su activación ni sus efectos. Si existe en las transcripciones antiguas, deberá respetarse su funcionamiento original».*

**Take:** *¡Bien! Cuando termine el combate, revisaremos eso. Ahora quiero hablar con Anita.*

---

## 11:08 — ¿Anita ya puede luchar con magia de agua?

Take llama suavemente a Ana.

**Take:** Anita, ven un segundo.

**Ana:** ¿Qué pasa?

**Take:** Quiero preguntarte algo importante. ¿Qué tanto control tienes de tu magia de agua actualmente?

Ana mira sus manos.

**Ana:** Puedo formar esferas, desplazar agua y mantener pequeñas cantidades suspendidas. Todavía me cuesta sostener una forma cuando algo se mueve mucho.

**Take:** ¿Y podrías crear una esfera grande alrededor de la cabeza de uno de esos goblins?

Ana se queda pensativa.

**Ana:** ¿Para impedirle respirar?

**Take:** Sí. Sería una manera de incapacitarlo sin hacer demasiado ruido. Pero solo si puedes hacerlo de verdad. No quiero que te arriesgues por demostrar nada.

Ana contempla al goblin corpulento desde la cobertura.

**Ana:** Podría intentar formar la esfera, pero nunca he mantenido una alrededor de alguien que se resiste. No sé cuánto tiempo aguantaría.

**Take:** Eso era lo que quería saber.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **THE GAMER — EVALUACIÓN DE ANA**
    <badge color="warning">Técnica no dominada</badge>
  </row>
  <text color="secondary" size="xs">ANA · NIVEL 12 · MAGIA DE AGUA/LUZ</text>
  | Capacidad | Evaluación |
  |---|---|
  | Crear esferas pequeñas de agua | Demostrada |
  | Mantener agua suspendida | Demostrada |
  | Manipular agua a distancia | Conocimientos básicos |
  | Esfera grande de contención | Requiere práctica |
  | Mantenerla sobre un objetivo resistente | No demostrado |
  | Incapacitación silenciosa | No garantizada |

  <divider/>
  **Observe VI — Conclusión**

  <text size="sm">Ana puede estudiar una técnica de envoltura acuática, pero todavía no domina su aplicación contra un adversario móvil. Un intento fallido podría alertar a los goblins y comprometer el reconocimiento.</text>
</box>

**THE GAMER:** *«M1 puede enseñarle a estabilizar agua alrededor de un objetivo de entrenamiento. No garantiza una incapacitación instantánea ni evita que un adversario reaccione».*

**Take (pensando):** *Entonces tenemos que enseñarle. Quiero que crezca como maga de combate, pero sin obligarla a hacer algo que no domina.*

**Ana:** Take, quiero aprender a pelear mejor. No quiero que siempre tengan que protegerme.

**Take:** ¡Y lo vas a conseguir, Anita! Pero la primera regla es conocer tus límites.

Ana asiente con determinación.

---

## 11:12 — ¡Observe VI sobre el goblin corpulento!

Take vuelve a observar desde su posición.

<AsyncImage query="dark fantasy RPG goblin guard with rough leather armor crude round shield short iron cleaver green skin standing in woodland lookout camp realistic detailed fantasy monster character illustration" aspectRatio="16:9"/>

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **F5 — BESTIARIO GOBLIN**
    <badge>Grado A</badge>
  </row>
  <text weight="medium">Goblin guardia · Clasificación provisional E+</text>
  <row justify="between" align="baseline">
    <text color="secondary" size="sm">HP estimado</text>
    **75–105**
  </row>
  <box background="surface-tertiary" radius="full" height="10px" clip>
    <box background="#c58b36" width="100%" height="100%" radius="full"/>
  </box>
  <divider/>
  | Característica | Observación |
  |---|---|
  | Protección | Cuero y escudo ligero |
  | Arma | Hoja corta |
  | Rol probable | Guardia del puesto |
  | Comportamiento | Inspecciona el sendero |
  | Resistencia mágica | No determinada |
  | HP exacto | Requiere Bestiario S |

  <caption>Estimaciones de Observe sobre este nuevo encuentro; pueden cambiar si aparece información adicional.</caption>
</box>

**Take (pensando):** *Papi, nosotros ya somos nivel 37. No deberían ser demasiado difíciles.*

**THE GAMER:** *«La diferencia de nivel es favorable. Sin embargo, desconocemos si existen otros goblins, trampas o refuerzos. La superioridad individual no elimina el riesgo para tus compañeros».*

Take sonríe ligeramente.

**Take:** *Eso es lo que vamos a aprovechar. Prepararemos una oportunidad, sin precipitarnos.*

---

## 11:15 — El primer examen de Ana como maga de combate

Take señala discretamente una rama baja donde hay una depresión natural llena de agua de lluvia.

**Take:** Anita, antes de intentar algo contra un goblin, quiero comprobar si puedes controlar una esfera más grande sin perder estabilidad.

**Ana:** ¿Aquí?

**Take:** Aquí. Lejos de su puesto y sin hacer ruido.

Ana respira hondo.

**THE GAMER:** *«M1 — Maestro III disponible. Objetivo: ampliar control, concentración y estabilidad de la magia acuática. Prueba limitada, sin combate directo».*

Take observa cómo Ana prepara las manos.

Una pequeña cantidad de agua comienza a elevarse.

Forma una esfera transparente.

Al principio, su superficie permanece lisa. Después, una vibración recorre el centro.

**Ana (susurrando):** Puedo mantenerla... pero si intento agrandarla, empieza a deformarse.

**Take:** ¡No fuerces el caudal! Recuerda lo que estudiamos con Edmund. Divide el problema: forma, presión y estabilidad.

Ana reduce ligeramente la energía.

La esfera deja de crecer y recupera su equilibrio.

**THE GAMER:** *«Control inicial satisfactorio. No es todavía una técnica de combate desbloqueada».*

**Take:** ¡Muy bien, Anita! Eso es progreso real.

---

## QTE — Desarrollo de magia acuática

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs" weight="medium">M1 + P1 · ENTRENAMIENTO DE ANA</text>
      <title size="lg">Esfera de Contención Acuática</title>
    </box>
    <badge color="warning">QTE activo</badge>
  </row>
  <text size="sm">Ana está intentando sostener una esfera de agua mayor que las utilizadas habitualmente. La técnica todavía necesita control de forma, estabilidad y duración.</text>
  {@body const choices=[
    {n:"1",t:"¡Control antes que potencia!",d:"Mantener una esfera pequeña y estable; priorizar precisión y bajo consumo de maná."},
    {n:"2",t:"¡Maestro III + Estudiar Asistido!",d:"Guiar a Ana para que descubra cómo ampliar gradualmente su capacidad, corrigiendo los errores durante el ejercicio."},
    {n:"3",t:"¡Entrenamiento combinado con Megan!",d:"Estudiar cómo las corrientes de aire afectan la estabilidad de la esfera y cómo compensarlas."},
    {n:"4",t:"¡Suspender la prueba y seguir vigilando!",d:"Reservar el entrenamiento avanzado para un entorno seguro; mantener el reconocimiento del puesto goblin."},
    {n:"5",t:"¡Entrenamiento integral y reconocimiento!",d:"Combinar M1, la práctica controlada de Ana y la vigilancia de la PARTY, sin lanzar un hechizo ofensivo no dominado."}
  ]}
  <box gap={2}>
    {#each choices as c}
      <pressable key={c.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: QTE de Ana, elijo "+c.n+" — "+c.t+". Continúa desde 16 de Solalto Año 1, 11:15. Respetar su autonomía, magia de agua, progreso real y reconocimiento goblin.")}>
        <row align="center" justify="between">
          **{c.n}. {c.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{c.d}</text>
      </pressable>
    {/each}
  </box>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ESTADO — 16 DE SOLALTO, 11:15**

  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 37 |
  | HP | 521/521 |
  | MP | 424/436 |
  | EXP | 1.103/4.700 |
  | Ana | Nivel 12 |
  | Goblins observados | 3 como mínimo |
  | Bestiario Goblin | A |
  | Contrato D | Activo |
  | Combate iniciado | No |
  | Nueva habilidad acuática | En aprendizaje |

  <text color="secondary" size="xs">La práctica continúa en el QTE; todavía no se han concedido EXP ni subidas de habilidades. Los recursos se contabilizarán cuando se resuelva el ejercicio.</text>
</box>

**THE GAMER:** *«Take, Ana tiene potencial para desarrollar magia ofensiva y de control, pero necesitará práctica. Tu función como Maestro es ayudarla a crecer sin convertir sus errores en riesgos innecesarios para el grupo».*

**Hora detenida: 11:15 del 16 de Solalto, Año 1.**

---

**User:**

5

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 259 · ¡La aprendiz del agua y los cazadores del bosque!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="success">QTE 5 · Entrenamiento integral + reconocimiento</badge>
</row>

<AsyncImage query="cinematic medieval fantasy forest reconnaissance, young female water mage apprentice forming a transparent floating water sphere beside a young dark haired spear master instructor, three companions hidden among ancient mossy trees, distant primitive goblin outpost in morning fog, detailed anime fantasy illustration wide shot" aspectRatio="16:9"/>

## 11:15 — ¡Una técnica nueva está naciendo!

Ana mantiene las manos extendidas frente a una esfera de agua. La superficie tiembla como si alguien hubiese arrojado pequeñas piedras a un estanque.

Take observa con atención.

**Take:** ¡Anita, escucha! ¡No intentes hacerla enorme de golpe! Primero domina una esfera pequeña, después aumenta su volumen sin perder estabilidad.

**Ana:** ¡Entendido!

**Take (pensando):** *Papi, activa Maestro III, Estudiar y todas las herramientas de análisis que correspondan. Quiero que Anita comprenda cómo funciona su magia, no que simplemente copie mis instrucciones.*

**THE GAMER:**

*«Macro M1 activada. Método de enseñanza: demostración, explicación, ejecución gradual, corrección y evaluación».*

*«F1 y F5 permanecen activos como protocolos de vigilancia. La enseñanza no suspende el reconocimiento».*

Take levanta tres dedos.

**Take:** Primera regla: controlar la forma. Segunda: mantener la estabilidad. Tercera: gastar solamente el maná necesario.

**Ana:** ¡Forma, estabilidad y eficiencia!

**Take:** ¡Exactamente!

Ana respira despacio y reduce la intensidad de su canalización.

La esfera se estabiliza.

Después empieza a crecer, poco a poco.

**Ana:** ¡Take! ¡Está funcionando!

**Take:** ¡Bien! ¡Ahora detenla en ese tamaño!

La esfera deja de expandirse.

*¡TIN!*

<box border radius="lg" padding={3} gap={3}>
  <row justify="between" align="center">
    **M1 — PRIMER QTE**
    <badge color="success">Superado</badge>
  </row>
  <text color="secondary" size="sm">Control de forma y estabilidad</text>
  <grid columns={3} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        <text color="secondary" size="xs">Forma</text>
        **Estable**
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        <text color="secondary" size="xs">Expansión</text>
        **Controlada**
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="md" padding={2} gap={1}>
        <text color="secondary" size="xs">Consumo</text>
        **Moderado**
      </box>
    </grid-item>
  </grid>
  <text size="sm">Ana demuestra que puede ampliar una esfera de agua estática sin perder inmediatamente su forma. Todavía no se ha probado contra un blanco en movimiento.</text>
</box>

---

## 11:20 — ¡Los alumnos también enseñan!

Desde su puesto de observación, Megan escucha la explicación de Take.

**Megan (susurrando):** ¡Ana! Cuando una corriente pierde estabilidad, a veces sirve disminuir la presión en lugar de aumentarla.

**Ana:** ¿Como hicimos ayer con la cuarta resonancia?

**Megan:** ¡Exactamente!

Rhys interviene.

**Rhys:** También puedes elegir un punto fijo para mantener la esfera centrada.

Ana observa una pequeña piedra situada sobre el suelo.

**Ana:** Entonces voy a utilizarla como referencia.

**Take:** ¡Muy bien! ¡Ahora están estudiando entre ustedes!

**THE GAMER:**

*«Sinergia de Coestudio detectada. Gareth, Megan y Rhys pueden aplicar los métodos aprendidos en la Academia sin recibir órdenes individuales de Take».*

Take sonríe.

**Take (pensando):** *¡Así me gusta, papi! Que desarrollen criterio propio.*

La esfera permanece estable durante varios segundos.

Ana comienza a sonreír.

**Ana:** ¡Puedo mantenerla sin mirarla directamente todo el tiempo!

**Take:** ¡Excelente! Ahora vamos a comprobar si puedes desplazarla.

Ana mueve lentamente una mano.

La esfera avanza hacia un lado, pero pierde parte de su forma.

Al detenerse, vuelve a estabilizarse.

**Ana:** ¡Ah! Todavía me cuesta moverla.

**Take:** ¡Eso es justamente lo que tenemos que practicar!

---

## 11:27 — ¡Informe de vigilancia!

Gareth hace la señal de detener el ejercicio.

Take levanta inmediatamente la mano.

Ana disipa la esfera.

**Gareth (en voz baja):** Movimiento en el puesto.

Desde las ramas superiores, Megan observa el sendero.

**Megan:** El goblin corpulento acaba de entrar detrás de la plataforma. Uno de los pequeños permanece afuera.

**Rhys:** No veo al tercero.

**Take:** Todos quietos. Nada de magia hasta que sepamos qué está pasando.

Durante unos instantes, el grupo permanece inmóvil.

Un goblin pequeño recoge algo del suelo y lo lleva hacia la plataforma.

No parece haber descubierto a los aventureros.

**THE GAMER:** *«No hay indicios confirmados de detección. Sin embargo, la ausencia de reacción visible no garantiza que el grupo permanezca inadvertido».*

<box border radius="lg" padding={3} gap={2}>
  **F5 — REGISTRO DE RECONOCIMIENTO**

  | Objetivo | Observación |
  |---|---|
  | Goblin guardia E+ | Entró detrás de la plataforma |
  | Goblin explorador E | Visible cerca del sendero |
  | Tercer goblin | Ubicación actual desconocida |
  | Puesto improvisado | Actividad continua |
  | Número total de enemigos | Sin determinar |
  | Alerta enemiga | No confirmada |

  <text color="secondary" size="xs">El Bestiario permanece en grado A. Los datos no permiten obtener HP exactos ni afirmar que el puesto esté aislado.</text>
</box>

---

## 11:35 — ¡Paladar Alquímico y el agua!

Ana observa la pequeña cantidad de agua que queda sobre una piedra.

**Ana:** Take, ¿el análisis alquímico puede ayudarnos a estudiar cómo cambia el agua cuando la controlamos con maná?

**Take:** ¡Buena pregunta!

**THE GAMER:**

*«Paladar Alquímico III estudia propiedades sensoriales y su relación con materiales conocidos. Puedes combinar su conocimiento con Tasación y Alquimia, pero no sustituye el control mágico de Ana».*

Take examina visualmente el agua, evitando consumir cualquier muestra desconocida del bosque.

**Take:** Anita, ¿puedes hacer dos esferas pequeñas con agua de la misma fuente?

**Ana:** ¡Voy a intentarlo!

Concentrándose, Ana consigue formar dos pequeñas gotas suspendidas.

**Take:** Perfecto. Ahora canaliza un poco de maná a una sola.

Ana lo hace.

Las dos gotas parecen similares, aunque una presenta pequeñas ondulaciones.

**Take:** ¡Bien! No vamos a sacar conclusiones apresuradas. Tendremos que repetir este experimento en un lugar seguro.

**THE GAMER:** *«Protocolo experimental registrado. No se identifican todavía nuevas propiedades alquímicas ni sustancias aprovechables».*

---

## 11:45 — ¡Resultado del entrenamiento!

Ana termina su última repetición con una esfera de agua suspendida frente a un blanco de madera caído.

Consigue mantenerla estable, desplazarla lentamente y disiparla sin derramar toda el agua de golpe.

**Ana:** ¡TAKE! ¡LO CONSEGUÍ!

Take levanta ambos pulgares.

**Take:** ¡¡¡ESO, ANITA!!! ¡Muy bien!

**Gareth:** ¡Buen trabajo!

**Megan:** ¡Cada vez controlas mejor la forma!

**Rhys:** Y ahora sabes identificar cuándo comienza a desestabilizarse.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **THE GAMER — ENTRENAMIENTO COMPLETADO**
    <badge color="success">Éxito</badge>
  </row>
  **Ana — Nivel 12**

  <row justify="between" align="center">
    <text>Control de Agua</text>
    **Práctica confirmada**
  </row>
  <row justify="between" align="center">
    <text>Estudiar Asistido</text>
    **Progreso confirmado**
  </row>
  <row justify="between" align="center">
    <text>Nueva técnica candidata</text>
    **Esfera de Contención Acuática**
  </row>
  <divider color="subtle"/>
  **Take — Maestro III**

  <row justify="between">
    <text>Progreso anterior</text>
    **23 %**
  </row>
  <row justify="between">
    <text>Progreso actual</text>
    **26 %**
  </row>
  <row justify="between">
    <text>EXP por enseñanza</text>
    **+45**
  </row>
  <row justify="between">
    <text>EXP acumulada</text>
    **1.148 / 4.700**
  </row>
  <caption>La técnica de Ana todavía está en desarrollo. No se conceden automáticamente poderes ofensivos ni niveles adicionales a sus compañeros. El MP exacto de Ana deberá contrastarse con su ficha antes de fijar el saldo.</caption>
</box>

**THE GAMER:** *«Take, Ana ha demostrado capacidad de mantener y desplazar esferas de agua mayores. Para convertirlas en una técnica de contención contra un objetivo móvil deberá entrenar precisión, resistencia y mantenimiento bajo interferencias».*

**Take (pensando):** *Papi, entonces no es que sea incapaz. ¡Solo necesita entrenamiento!*

**THE GAMER:** *«Exactamente».*

---

## 11:50 — ¿Qué hacemos con los goblins?

Take vuelve a situarse junto a Gareth.

**Gareth:** El puesto parece seguir ocupado.

**Take:** Ya tenemos bastante información para saber que no podemos acercarnos sin cuidado. Pero quiero conocer mejor sus movimientos antes de iniciar un enfrentamiento.

**Megan:** ¿Volvemos a los árboles?

**Take:** Sí. Desde arriba podremos reunirnos y organizar el siguiente paso.

Ana mira sus manos.

**Ana:** Take, cuando domine esta técnica, quiero poder ayudar a detener enemigos.

**Take:** ¡Y lo harás! Pero quiero que aprendas a controlar bien el agua antes de usarla en combate real.

**Ana:** ¡Entendido!

El grupo se dispone a regresar a las posiciones elevadas.

---

## Estado — 16 de Solalto, 11:50

<box border radius="xl" padding={3} gap={3}>
  <grid columns={2} gap={3}>
    {#each [{n:"Nivel",v:"37"},{n:"EXP",v:"1.148 / 4.700"},{n:"HP",v:"521 / 521"},{n:"MP Take",v:"424 / 436"},{n:"Puntos libres",v:"2"},{n:"Sellos",v:"14"}] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Seguimiento | Estado |
  |---|---|
  | Maestro III | 26 % |
  | Bestiario Goblin | A |
  | Goblins observados | 3 distintos |
  | Contrato D | Activo |
  | Ana | Nivel 12 |
  | Esfera de Contención Acuática | En desarrollo |
  | Misión fácil | Completada |
  | Misión media | Reconocimiento en curso |
  | Misión difícil | Pendiente |
</box>

## Tu siguiente decisión

<box gap={2}>
  {#each [
    {n:"1",t:"¡Dragon Mode! Observación total",d:"Vigilar a los goblins desde las ramas, reconocer patrones y detectar posibles rutas de patrulla."},
    {n:"2",t:"¡Continuar entrenando a Ana!",d:"Practicar control acuático con blancos móviles simulados, manteniendo vigilancia y seguridad."},
    {n:"3",t:"¡Preparar una emboscada silenciosa!",d:"Estudiar qué posiciones favorecen un combate controlado y distribuir funciones entre Take, Gareth, Megan, Rhys y Ana."},
    {n:"4",t:"¡Investigar la ruta secundaria hacia el este!",d:"Seguir los indicios con precaución para averiguar si conducen a otro puesto o a una concentración mayor."},
    {n:"5",t:"¡Reconocimiento y preparación integral!",d:"Combinar Dragon Mode, observación del puesto, investigación de la ruta secundaria y coordinación del equipo antes de decidir si atacar."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 11:50, manteniendo inventario, misiones, PARTY y progresión de Ana.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«El entrenamiento terminó sin alertar visiblemente al puesto. Ahora toca decidir qué hacer con la información obtenida».*

**Hora detenida: 11:50 del 16 de Solalto, Año 1.**

---

**User:**

3 ( hay que hacer que Ana por presion mucho mas adelante cuando empieze la pelea empieze a hacer burbujas de agua en la cabeza de los goblins y los ahogue eso facilitare que todos puedan rematarlos y ella ganara experiencia de batalla)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 260 · ¡La primera emboscada de la PARTY!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">11:50 · Bosque de los Carboneros</badge>
</row>

<AsyncImage query="dark fantasy RPG scene five young medieval adventurers hiding among high mossy tree branches overlooking primitive goblin watchpost in deep misty forest, young spear fighter leading, shield warrior, wind and light magic users and young water mage, cinematic suspense widescreen" aspectRatio="16:9"/>

## 11:50 — Una estrategia para el primer combate de Ana

Take reúne discretamente a Gareth, Megan, Rhys y Ana entre dos árboles de troncos gruesos.

A poca distancia, los goblins continúan moviéndose alrededor del puesto.

**Take (susurrando):** Escúchenme. Vamos a aprovechar lo que aprendimos durante el reconocimiento. Quiero que el primer enfrentamiento sea controlado y que nadie termine rodeado.

**Gareth:** Yo puedo proteger al grupo desde delante.

**Megan:** Mantendré una corriente preparada por si necesitamos cubrir la retirada.

**Rhys:** Yo vigilaré las posiciones y ayudaré a identificar amenazas.

Take mira a Ana.

**Take:** Anita, tú tendrás una misión especial.

**Ana:** ¿Cuál?

**Take:** Quiero que sigas trabajando en tu magia de agua. Si durante el combate consigues inmovilizar a un enemigo con una esfera, podríamos aprovechar esa apertura.

Ana observa sus manos.

**Ana:** ¿Aunque todavía no domine la técnica?

**Take:** No quiero que la fuerces por presión. Pero si la situación te obliga a reaccionar y consigues mantener el control, podrías descubrir una aplicación nueva. Estaremos cerca para apoyarte.

**Ana:** Entonces quiero intentarlo cuando llegue el momento. Quiero ser útil de verdad.

**Take:** ¡Ya lo eres, Anita!

**THE GAMER:**

*«Objetivo de desarrollo registrado: Ana intentará adaptar su magia acuática a la contención de enemigos durante un futuro encuentro. El despertar de una técnica por presión es posible, pero no está garantizado. El combate determinará su resultado».*

---

## 11:55 — Formación de emboscada

<box border radius="xl" padding={3} gap={3}>
  **PARTY — DISTRIBUCIÓN DE FUNCIONES**

  <box gap={3}>
    <row align="start" gap={3}>
      <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
        <icon name="swords" size="lg"/>
      </box>
      <box flex="1" gap={1}>
        **Take — Lancero arcano, nivel 37**

        <text color="secondary" size="sm">Observar enemigos, dirigir el momento de intervención y responder con lanza o magia cuando sea necesario.</text>
      </box>
    </row>
    <row align="start" gap={3}>
      <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
        <icon name="shield" size="lg"/>
      </box>
      <box flex="1" gap={1}>
        **Gareth — Defensor, nivel 18**

        <text color="secondary" size="sm">Mantener la protección del equipo y cubrir a los compañeros cuando deban desplazarse.</text>
      </box>
    </row>
    <row align="start" gap={3}>
      <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
        <icon name="wind" size="lg"/>
      </box>
      <box flex="1" gap={1}>
        **Megan — Maga de viento, nivel 16**

        <text color="secondary" size="sm">Control elemental, vigilancia y apoyo para interrumpir una amenaza inmediata.</text>
      </box>
    </row>
    <row align="start" gap={3}>
      <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
        <icon name="sun" size="lg"/>
      </box>
      <box flex="1" gap={1}>
        **Rhys — Mago de luz, nivel 15**

        <text color="secondary" size="sm">Referencias de posición, observación y apoyo defensivo mediante luz.</text>
      </box>
    </row>
    <row align="start" gap={3}>
      <box background="surface-secondary" radius="md" size="40px" align="center" justify="center">
        <icon name="droplets" size="lg"/>
      </box>
      <box flex="1" gap={1}>
        **Ana — Aprendiz de magia, nivel 12**

        <text color="secondary" size="sm">Intentar aplicar su control acuático ante una oportunidad real y aprender a actuar bajo presión, sin forzar una técnica que aún no domina.</text>
      </box>
    </row>
  </box>
</box>

Take observa que Ana aprieta sus manos nerviosamente.

**Take:** Anita, una cosa más. Ganar experiencia no significa necesariamente derrotar a alguien tú sola. También puedes aprender durante el combate tomando decisiones, manteniendo la calma, apoyando y sobreviviendo.

**Ana:** Lo entiendo. Pero quiero aprender a combatir de verdad.

**Take:** Y tendrás tu oportunidad.

**THE GAMER:** *«Gamer's Party Growth I disponible. En un encuentro elegible, Ana podrá recibir EXP por participación real y la bonificación de PARTY conforme a sus reglas. No se entregará EXP por una acción que todavía no se haya ejecutado».*

---

## 12:05 — ¡Los goblins empiezan a moverse!

<AsyncImage query="dark fantasy goblin scout with crude spear emerging from wooden forest watchpost, two other goblins farther behind, deep pine woods sunlight mist, viewed through leaves from concealed adventurer lookout, cinematic fantasy illustration" aspectRatio="16:9"/>

Desde su posición, Take observa que el goblin corpulento abandona la plataforma.

Los otros dos se aproximan al sendero.

Uno parece discutir con el guardia y señala hacia el este.

**Rhys (susurrando):** Parece que van a desplazarse.

**Gareth:** Si se marchan, podríamos perder la oportunidad de observarlos.

**Megan:** O descubrir adónde se dirigen.

**Take:** Exactamente. Todavía no hemos determinado si hay más goblins detrás de ellos.

El grupo espera.

Los tres goblins comienzan a avanzar por el sendero. No se aprecia ninguna reacción que indique que hayan descubierto a Take.

Ana observa al último de ellos.

Una pequeña corriente de agua gira alrededor de sus dedos.

**THE GAMER:** *«Ana está preparando su canalización por iniciativa propia. La técnica acuática de contención sigue en desarrollo».*

**Take (susurrando):** Anita, conserva el maná. Todavía no es el momento.

Ana asiente y disipa el agua.

---

## 12:10 — ¡La primera oportunidad!

El grupo de goblins se detiene momentáneamente cerca de un tronco caído.

Uno de los pequeños se adelanta.

El guardia corpulento permanece detrás.

Take estudia la distancia y las posiciones.

**THE GAMER:**

*«Tres hostiles identificados. No hay certeza sobre refuerzos fuera del campo de observación».*

*«La PARTY se encuentra preparada para iniciar un enfrentamiento, continuar siguiendo al grupo o retirarse».*

Take siente cómo la adrenalina comienza a recorrerle el cuerpo.

**Take (pensando):** *Papi, quiero que esta sea una batalla de verdad. Con QTE, decisiones, daño real y oportunidades para que Ana y los demás crezcan.*

**THE GAMER:** *«Confirmado. Los enemigos podrán defenderse, reaccionar, huir o solicitar ayuda. Ninguna técnica nueva se concederá antes de cumplir sus condiciones».*

---

## QTE — ¡El primer encuentro!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" weight="medium" size="xs">DRAGON MODE · PARTY COMBAT</text>
      <title size="lg">Tres goblins junto al sendero</title>
    </box>
    <badge color="warning">Combate no iniciado</badge>
  </row>
  <text color="secondary" size="sm">Take tiene una oportunidad de actuar antes de que los enemigos abandonen el sector visible. Ana está preparada para intentar una adaptación de su magia de agua si surge una ocasión durante el combate.</text>

  <box gap={2}>
    {#each [
      {n:"1",t:"¡Take inicia con Estocada Cometa!",d:"Abrir el combate con un ataque potente de lanza sobre el guardia corpulento. Resolver impacto y reacción mediante QTE."},
      {n:"2",t:"¡Ataque coordinado de la PARTY!",d:"Gareth cubre, Megan y Rhys apoyan y Take dirige el inicio. Ana buscará una oportunidad de contención acuática durante el intercambio."},
      {n:"3",t:"¡Dejar que los goblins se acerquen!",d:"Esperar una posición más favorable, manteniendo el riesgo de que cambien de dirección o detecten al grupo."},
      {n:"4",t:"¡Priorizar el despertar de Ana!",d:"Iniciar el encuentro con una intervención controlada de la PARTY y permitir que Ana intente aplicar su esfera de contención cuando aparezca una oportunidad. No garantiza desbloqueo."},
      {n:"5",t:"¡Emboscada integral Dragon Mode!",d:"Combinar Observe VI, coordinación de PARTY y ataques de apertura; avanzar turno a turno hasta el primer QTE de Ana, donde decidirás cómo responde bajo presión."}
    ] as o}
      <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa el combate desde el 16 de Solalto Año 1, 12:10, con Dragon Mode, QTE y crecimiento real de Ana.")}>
        <row align="center" justify="between">
          **{o.n}. {o.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{o.d}</text>
      </pressable>
    {/each}
  </box>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ESTADO — 16 DE SOLALTO, 12:10**

  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 37 |
  | HP | 521/521 |
  | MP | 424/436 |
  | EXP | 1.148/4.700 |
  | Ana | Nivel 12 |
  | Bestiario Goblin | A |
  | Enemigos visibles | 3 |
  | Contrato D | Activo |
  | Combate | Preparado |
  | Drops humanoides | Habilidad pendiente de verificación |

  <text color="secondary" size="xs">No se ha efectuado ningún ataque ni se han concedido recompensas de combate. La escena queda detenida antes de la primera acción.</text>
</box>

**THE GAMER:** *«Take, los goblins siguen avanzando. Tu equipo espera la señal. Ana quiere demostrar cuánto ha aprendido, pero todavía tendrá que enfrentarse a la incertidumbre de un combate real».*

**Hora detenida: 12:10 del 16 de Solalto, Año 1.**

---

**User:**

THE GAMER: Elijo 4 — ¡Priorizar el despertar de Ana!. Continúa el combate desde el 16 de Solalto Año 1, 12:10, con Dragon Mode, QTE y crecimiento real de Ana.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 261 · ¡El despertar de la maga de agua!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">12:10 · Combate RPG</badge>
  <badge>Dragon Mode</badge>
</row>

<AsyncImage query="cinematic dark fantasy anime RPG battle in dense Carpathian forest, young female apprentice water mage with brown hair and blue magical aura hiding near ancient oak tree, young spear warrior instructor and three adventurer allies confronting three armed green goblins on woodland trail, tense dramatic action, widescreen" aspectRatio="16:9"/>

## 12:10 — El primer combate de Anita

Tres goblins avanzan por el sendero.

El más corpulento marcha detrás de los otros, protegido por un escudo de cuero y madera. Uno de los exploradores lleva una lanza corta; el otro, una hoja oxidada.

Take observa sus posiciones desde una rama.

**Take (pensando):** *Papi, quiero que Anita despierte su técnica de agua durante esta batalla. Pero primero tenemos que darle una oportunidad real.*

**THE GAMER:**

*«Comprendido. Prioridad de entrenamiento: Ana. Maestro III y P1 preparados».*

*«Advertencia: un despertar bajo presión no está garantizado. La experiencia de combate dependerá de las decisiones y acciones que efectivamente realice».*

Take mira a sus compañeros.

**Take (susurrando):** Gareth, tú conmigo al frente. Megan y Rhys, cobertura. Ana, detrás de nosotros.

**Ana:** ¿Y mi magia?

**Take:** Cuando aparezca una oportunidad, quiero que intentes contener a uno con agua. Si pierdes el control, retrocedes inmediatamente.

Ana asiente.

**Ana:** ¡Entendido!

---

## 12:11 — ¡Comienza la emboscada!

Take desciende desde la rama, aterrizando junto a un tronco caído.

**Take:** ¡AHORA!

*¡FUUUSH!*

Megan libera una ráfaga breve que levanta hojas y tierra frente a los goblins.

**GOBLIN EXPLORADOR:** ¡GRRAAAK!

Gareth avanza con el escudo levantado.

**Gareth:** ¡Formación!

Rhys proyecta una referencia luminosa detrás de Gareth, permitiendo que Ana identifique la zona protegida.

El goblin de la lanza retrocede sorprendido.

El guardia corpulento responde levantando el escudo y gritando algo a sus compañeros.

**THE GAMER:** *«Sorpresa inicial favorable. Los enemigos han reaccionado. La discreción ya no está garantizada».*

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **DRAGON MODE — ENCUENTRO D**
    <badge color="warning">Combate activo</badge>
  </row>
  <box gap={2}>
    <row justify="between" align="center">
      <text weight="medium">Goblin explorador · Lanza</text>
      <badge>Rango E</badge>
    </row>
    <row align="center" gap={2}>
      <box background="surface-tertiary" radius="full" height="10px" flex="1" clip>
        <box background="#b76540" width="100%" height="100%"/>
      </box>
      <text size="xs" color="secondary">HP estimado: 45–60</text>
    </row>
    <divider color="subtle"/>
    <row justify="between" align="center">
      <text weight="medium">Goblin explorador · Hoja</text>
      <badge>Rango E</badge>
    </row>
    <row align="center" gap={2}>
      <box background="surface-tertiary" radius="full" height="10px" flex="1" clip>
        <box background="#b76540" width="100%" height="100%"/>
      </box>
      <text size="xs" color="secondary">HP estimado: 40–65</text>
    </row>
    <divider color="subtle"/>
    <row justify="between" align="center">
      <text weight="medium">Goblin guardia · Escudo</text>
      <badge>Rango E+</badge>
    </row>
    <row align="center" gap={2}>
      <box background="surface-tertiary" radius="full" height="10px" flex="1" clip>
        <box background="#b76540" width="100%" height="100%"/>
      </box>
      <text size="xs" color="secondary">HP estimado: 75–105</text>
    </row>
  </box>
  <caption>Bestiario Goblin A: estimaciones antes de resolver los impactos. Ningún enemigo ha recibido daño confirmado todavía.</caption>
</box>

---

## 12:12 — ¡El primer error!

El goblin de la lanza intenta atacar a Gareth.

*¡CLANG!*

La punta golpea su escudo.

**Gareth:** ¡No pasarás!

Take se desplaza hacia el costado y obliga al explorador a retroceder con una amenaza de su propia lanza.

Mientras tanto, el segundo goblin aprovecha la confusión para rodear el tronco caído.

**Megan:** ¡Take! ¡Uno se está separando!

**Take:** ¡Lo veo!

Rhys proyecta un destello para marcar su posición.

Pero el goblin cambia bruscamente de dirección.

¡Va hacia Ana!

**Ana:** ¡AH!

El goblin levanta su hoja.

Gareth está demasiado lejos para interponerse inmediatamente. Megan comienza a preparar una ráfaga, pero Ana ya ha extendido ambas manos.

Una esfera de agua aparece frente a ella.

**Take:** ¡¡¡ANITA, CONTROLA LA FORMA!!!

**Ana:** ¡¡¡LO ESTOY INTENTANDO!!!

El goblin se aproxima.

La esfera, que durante el entrenamiento apenas podía desplazarse sin deformarse, comienza a girar con una intensidad desconocida.

**THE GAMER:**

*«Respuesta mágica desencadenada bajo presión».*

*«Ana intenta transformar Esfera de Contención Acuática en una técnica de combate».*

---

## 12:12:08 — ¡DESPERTAR POTENCIAL!

<AsyncImage query="dramatic anime fantasy RPG close up young female water mage apprentice with determined frightened expression extending both hands, brilliant transparent swirling water sphere forming in midair toward approaching green goblin warrior, forest battle glowing blue magic particles cinematic dynamic action" aspectRatio="16:9"/>

**Ana:** ¡¡¡NO TE ACERQUES!!!

El agua sale disparada hacia el goblin.

Por un instante, la esfera alcanza su cabeza.

El enemigo sacude los brazos y retrocede.

La masa de agua comienza a deformarse, pero Ana intenta mantenerla unida.

**Ana:** ¡Take! ¡Está intentando escapar!

Take siente que su habilidad Maestro III reacciona.

**THE GAMER:**

*«La técnica ha alcanzado al objetivo, pero la contención todavía no está asegurada. El goblin conserva capacidad de resistencia».*

*«Oportunidad crítica: puedes ayudar a Ana a estabilizar su hechizo o intervenir para protegerla».*

Take recuerda la clase de Edmund.

*Forma. Estabilidad. Eficiencia.*

Y, sobre todo, recuerda lo que quería enseñarle a Anita: **que aprenda a tomar decisiones durante un combate real**.

---

# QTE — ¡La primera técnica de combate de Ana!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" weight="medium" size="xs">MAESTRO III + ESTUDIAR ASISTIDO + PARTY</text>
      <title size="lg">Esfera de Contención Acuática</title>
    </box>
    <badge color="warning">QTE crítico</badge>
  </row>
  <text color="secondary" size="sm">Ana ha logrado envolver momentáneamente la cabeza del goblin en agua, pero todavía debe mantener la forma frente a su resistencia. La técnica podría evolucionar o desestabilizarse.</text>
  <box background="surface-secondary" radius="md" padding={3} gap={2}>
    <row justify="between">
      **Ana · Nivel 12**
      <text color="secondary" size="sm">Primera aplicación real</text>
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Control de agua</text>
      **Inestable**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Concentración</text>
      **Alta**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Peligro inmediato</text>
      **Elevado**
    </row>
    <row justify="between">
      <text color="secondary" size="sm">Desbloqueo permanente</text>
      **Pendiente del QTE**
    </row>
  </box>
  **¿Qué le indica Take?**
  <box gap={2}>
    {#each [
      {n:"1",t:"¡ANITA, MANTÉN LA FORMA!",d:"Aplicar Maestro III y recordarle cómo estabilizar la esfera. Priorizar el control del agua sobre la potencia."},
      {n:"2",t:"¡MEGAN, AYÚDALA CON EL VIENTO!",d:"Coordinar a Megan con Ana para evitar que el goblin avance, mientras Ana intenta conservar su hechizo."},
      {n:"3",t:"¡RHYS, DALE UNA REFERENCIA!",d:"Utilizar la magia luminosa de Rhys para ayudar a Ana a mantener centrada su técnica durante el movimiento enemigo."},
      {n:"4",t:"¡TAKE, INTERVIENE CON LA LANZA!",d:"Proteger inmediatamente a Ana y aprovechar la distracción del goblin. Menor presión sobre su aprendizaje, mayor seguridad."},
      {n:"5",t:"¡MAESTRO III: QTE COMBINADO!",d:"Take guía a Ana, Megan controla el movimiento enemigo, Rhys aporta referencias y Gareth mantiene la defensa. Resolver la estabilización por fases sin garantizar el éxito."}
    ] as q}
      <pressable key={q.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: QTE de Ana, elijo "+q.n+" — "+q.t+". Continúa desde el 16 de Solalto, 12:12:08, resolviendo la técnica y las reacciones de los goblins con daños y recursos reales.")}>
        <row align="center" justify="between">
          **{q.n}. {q.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{q.d}</text>
      </pressable>
    {/each}
  </box>
</box>

## Registro provisional del combate

| Parámetro | Estado |
|---|---|
| Take | Nv. 37 · HP 521/521 |
| MP de Take | 424/436 |
| EXP de Take | 1.148/4.700 |
| Ana | Nv. 12 · técnica en desarrollo |
| Goblins | 3 activos, uno parcialmente contenido |
| Bajas enemigas | 0 |
| EXP de combate | Pendiente |
| Loot de Monstruos II | Disponible tras derrotas elegibles |
| Contrato D | Activo |

<text color="secondary" size="sm">La activación y la práctica mágica de Ana ya implican gasto de su propio maná, cuyo saldo exacto está pendiente de conciliación. No se han concedido todavía EXP, drops ni nuevas habilidades permanentes.</text>

**THE GAMER:** *«Take, este puede ser el momento en que Ana descubra su primera técnica de contención en combate. Pero tendrá que conseguirlo con sus propias capacidades y el apoyo de su equipo».*

**Hora detenida: 12:12:08 del 16 de Solalto, Año 1.**

---

**User:**

THE GAMER: QTE de Ana, elijo 5 — ¡MAESTRO III: QTE COMBINADO!. Continúa desde el 16 de Solalto, 12:12:08, resolviendo la técnica y las reacciones de los goblins con daños y recursos reales.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 262 · ¡La voluntad de Anita!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">12:12:08 · Combate activo</badge>
  <badge>Dragon Mode · QTE combinado</badge>
</row>

<AsyncImage query="dramatic anime dark fantasy battle deep ancient forest young female water mage apprentice controlling a swirling translucent blue water sphere around an attacking goblin's head, male spear master instructing her, wind mage casting gusts, light mage generating guiding golden symbols, shield warrior protecting team, cinematic dynamic widescreen" aspectRatio="16:9"/>

## 12:12:08 — ¡MAESTRO III, ACTIVACIÓN TOTAL!

El goblin de la hoja oxidada agita los brazos, intentando liberarse de la esfera de agua que Ana ha formado alrededor de su cabeza.

La superficie de la esfera comienza a deformarse.

**Ana:** ¡¡¡TAKE, SE ME ESCAPA!!!

Take comprende que intervenir con su lanza sería sencillo.

Pero también comprende algo más importante.

*Esta es la primera vez que Anita intenta utilizar una técnica propia en una batalla real.*

**Take:** ¡¡¡ANITA, ESCÚCHAME!!!

Ana gira ligeramente la mirada.

**Take:** ¡RECUERDA NUESTRA CLASE! ¡NO NECESITAS MÁS POTENCIA! ¡NECESITAS CONTROL!

**THE GAMER:**

*«M1 — Maestro III activado».*

*«P1 — Coordinación de PARTY disponible».*

*«QTE combinado: cuatro funciones simultáneas. La contribución de Ana será determinante para la estabilidad de su propia técnica».*

---

## Fase I — ¡La referencia luminosa!

**Take:** ¡RHYS! ¡MÁRCALE EL CENTRO!

**Rhys:** ¡Entendido!

Rhys extiende dos dedos.

Un pequeño punto luminoso aparece frente al objetivo, proporcionando una referencia visual para la canalización de Ana.

No modifica directamente el hechizo de agua.

Simplemente permite que Ana identifique hacia dónde debe dirigir su concentración.

**Rhys:** ¡Ana, sigue la referencia! ¡No intentes perseguir cada movimiento!

**Ana:** ¡LO VEO!

*¡TIN!*

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **QTE I — Referencia**
  </row>
  <text size="sm">Éxito. Ana recupera el centro de su esfera mientras el enemigo sigue resistiéndose.</text>
</box>

---

## Fase II — ¡El control del viento!

El goblin intenta correr hacia un lado.

La esfera se estira peligrosamente.

**Take:** ¡MEGAN, NECESITAMOS QUE NO SE NOS ACERQUE!

**Megan:** ¡VOY!

Megan libera una ráfaga corta hacia el terreno frente al goblin.

El enemigo trastabilla y pierde parte de su impulso.

**Megan:** ¡AHORA, ANA!

**Ana:** ¡¡¡LO TENGO!!!

La esfera recupera momentáneamente su forma.

*¡TIN!*

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **QTE II — Coordinación**
  </row>
  <text size="sm">Éxito. Megan interrumpe el avance del goblin. Ana conserva la técnica durante la maniobra.</text>
</box>

---

## Fase III — ¡La defensa de Gareth!

El goblin explorador de la lanza ve a Megan canalizando magia.

Emite un chillido.

**GOBLIN:** ¡GRRAAAK!

Se lanza hacia ella.

**Gareth:** ¡¡¡CONMIGO NO!!!

*¡CLAAANG!*

Su escudo intercepta la lanza.

El golpe hace que Gareth retroceda medio paso.

**THE GAMER:** *«Bloqueo efectivo. El ataque no alcanza a Megan. Gareth mantiene su posición».*

Gareth responde empujando con el escudo, obligando al explorador a retroceder.

**Gareth:** ¡SIGAN! ¡YO LOS CUBRO!

El goblin guardia, más corpulento, observa la situación desde el otro lado del sendero.

Levanta su arma.

Todavía no ha intervenido directamente.

---

## Fase IV — ¡ANITA, DEMUESTRA LO QUE APRENDISTE!

La esfera continúa deformándose.

Ana empieza a temblar.

**Ana:** ¡No sé cuánto más puedo mantenerla!

Take habla con firmeza.

**Take:** ¡ANITA! ¡NO MIRES AL GOBLIN! ¡CONCÉNTRATE EN EL AGUA!

**Ana:** ¡Pero se mueve demasiado!

**Take:** ¡Entonces adapta la esfera a su movimiento! ¡No luches contra cada sacudida!

Ana recuerda el entrenamiento.

Las explicaciones de Edmund.

Las clases con Megan.

Los ejercicios de Rhys.

Y la insistencia de Take en que comprendiera sus propios errores.

**Ana:** *Forma... estabilidad... eficiencia...*

El agua comienza a girar de manera más uniforme.

Su concentración deja de dispersarse.

Durante unos segundos, consigue mantener la esfera alrededor de la cabeza del enemigo pese a sus movimientos.

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **QTE IV — CONTROL ACUÁTICO**
    <badge color="success">Éxito</badge>
  </row>
  **Ana ejecuta una contención acuática funcional en combate.**

  <text size="sm">El goblin queda momentáneamente incapacitado y pierde la capacidad de atacar mientras la esfera permanece estable. Todavía no está derrotado.</text>
  <divider color="subtle"/>
  **THE GAMER — DESBLOQUEO**

  <row align="center" gap={2}>
    <icon name="droplets" color="success" size="lg"/>
    <box flex="1" gap={1}>
      **Esfera de Contención Acuática I**

      <text color="secondary" size="sm">Técnica de control aprendida por Ana mediante estudio, entrenamiento y aplicación real bajo presión.</text>
    </box>
  </row>
  <text color="secondary" size="xs">Rango I inicial. La duración y eficacia futura dependen del maná de Ana, resistencia del objetivo, distancia y sus QTE.</text>
</box>

---

## 12:12:24 — ¡El enemigo está vulnerable!

<AsyncImage query="dramatic cinematic fantasy combat ancient forest, green goblin warrior struggling inside magical floating water containment effect, young female water sorceress maintaining spell with glowing blue hands, spear wielding male adventurer ready to intervene, shield knight holding back another goblin, action scene wide" aspectRatio="16:9"/>

El goblin atrapado cae sobre una rodilla.

Sus movimientos se vuelven desesperados.

Ana mantiene la esfera con ambas manos, respirando con dificultad.

**Ana:** ¡¡¡TAKE!!! ¡¡¡LO CONSEGUÍ!!!

**Take:** ¡¡¡BRAVO, ANITA!!!

**THE GAMER:**

*«Objetivo inmovilizado temporalmente. Contención activa».*

*«Atención: la técnica está consumiendo maná de Ana. Mantenerla indefinidamente no es viable».*

Pero la alegría dura apenas un instante.

**Gareth:** ¡¡¡TAKE, EL GUARDIA!!!

El goblin corpulento golpea su escudo con el arma.

Después empieza a avanzar.

No está huyendo.

Parece decidido a romper la formación.

El explorador de la lanza también se recupera del empujón de Gareth.

La pelea todavía está lejos de terminar.

---

## Dragon Mode — Estado táctico

<box border radius="xl" padding={3} gap={3}>
  **ENEMIGOS**

  <box gap={3}>
    <box gap={1}>
      <row justify="between">
        **Goblin de hoja · E**
        <badge color="warning">Contenido</badge>
      </row>
      <box background="surface-tertiary" radius="full" height="9px" clip>
        <box background="#c48842" width="100%" height="100%"/>
      </box>
      <caption>HP estimado inicial: 40–65. Daño todavía no cuantificado; incapacitación temporal por agua.</caption>
    </box>
    <box gap={1}>
      <row justify="between">
        **Goblin de lanza · E**
        <badge>Activo</badge>
      </row>
      <box background="surface-tertiary" radius="full" height="9px" clip>
        <box background="#c48842" width="100%" height="100%"/>
      </box>
      <caption>HP estimado: 45–60. Ataque bloqueado por Gareth.</caption>
    </box>
    <box gap={1}>
      <row justify="between">
        **Goblin guardia · E+**
        <badge color="warning">Avanzando</badge>
      </row>
      <box background="surface-tertiary" radius="full" height="9px" clip>
        <box background="#c48842" width="100%" height="100%"/>
      </box>
      <caption>HP estimado: 75–105. Escudo y arma corta.</caption>
    </box>
  </box>
</box>

## Resultado de la acción combinada

| Participante | Resultado |
|---|---|
| Take | Maestro III coordinó el QTE |
| Ana | Desbloqueó Esfera de Contención Acuática I |
| Megan | Interrumpió el avance de un goblin |
| Rhys | Estabilizó la referencia de Ana |
| Gareth | Bloqueó un ataque contra Megan |
| Enemigos derrotados | 0 |
| Drops | 0 |

**Maná:** Take no ha lanzado un hechizo propio adicional durante estas fases. Los gastos de Ana, Megan y Rhys quedan registrados como consumos pendientes de cuantificar mediante sus reservas individuales; no se les atribuye maná ilimitado.

**EXP:** El progreso de aprendizaje de Ana está confirmado. La EXP numérica de combate se liquidará al cerrar el encuentro, sin anticipar recompensas por enemigos todavía vivos.

---

# QTE — ¡Hay que proteger a Ana!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs" weight="medium">DRAGON MODE · SEGUNDA RONDA</text>
      <title size="lg">¡Tres amenazas, una maga concentrada!</title>
    </box>
    <badge color="warning">Decisión inmediata</badge>
  </row>
  <text color="secondary" size="sm">Ana mantiene contenido al goblin de la hoja. Los otros dos siguen activos. El guardia está avanzando mientras Gareth protege la línea frontal.</text>
  <box gap={2}>
    {#each [
      {n:"1",t:"¡TAKE, ESTOCADA COMETA!",d:"Interceptar al guardia con la lanza y ejecutar un QTE de impacto. Priorizar impedir que alcance a Ana."},
      {n:"2",t:"¡GARETH Y TAKE, DOBLE DEFENSA!",d:"Take apoya a Gareth, mientras Megan y Rhys preparan una respuesta mágica. Ana mantiene la contención mientras pueda."},
      {n:"3",t:"¡ANITA, CONSERVA EL CONTROL!",d:"Ordenar que Ana termine su técnica de forma segura y se retire a una posición protegida; Take y Gareth contienen a los enemigos restantes."},
      {n:"4",t:"¡CONTRAATAQUE COORDINADO!",d:"Take ataca al guardia, Gareth bloquea al explorador, Megan y Rhys apoyan y Ana decide si sostiene o libera su técnica. Resolver cada impacto mediante QTE."},
      {n:"5",t:"¡DRAGON MODE TOTAL!",d:"Combinar defensa, ataque de lanza, coordinación mágica y aprendizaje de Ana; jugar la siguiente fase turno a turno, con daños y EXP verificables."}
    ] as o}
      <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Segunda ronda, elijo "+o.n+" — "+o.t+". Continúa desde el 16 de Solalto, 12:12:24, con QTE, daño, consumos y habilidad recién desbloqueada de Ana.")}>
        <row justify="between" align="center">
          **{o.n}. {o.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{o.d}</text>
      </pressable>
    {/each}
  </box>
</box>

**THE GAMER:** *«Take, Ana ha conseguido algo extraordinario. Ahora debes ayudarla a sobrevivir a su primer combate y aprender cuándo mantener una técnica y cuándo retirarse».*

**Hora detenida: 12:12:24 del 16 de Solalto, Año 1.**

---

**User:**

5 ( no olvidar como es realmente el dragon mode, con titulos absurdos y escenario absurdo, como lo veia kasuga ichiban en like a dragon)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 263 · ¡El Emperador del Barro y la Princesa de la Pecera Apocalíptica!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">12:12:24 · Combate activo</badge>
  <badge>Dragon Mode · Fase II</badge>
</row>

## 12:12:24 — ¡¡¡DRAGON MOOOOODE!!!

El goblin guardia golpea su escudo y corre hacia Gareth.

El segundo explorador recupera su lanza.

Ana sigue manteniendo la esfera de agua alrededor del tercer enemigo.

**Take (pensando):** *¡Papi! ¡Dragon Mode TOTAL! ¡Pero esta vez hazlo como corresponde! ¡Quiero las transformaciones absurdas, los títulos ridículos, las presentaciones de jefes y esos escenarios imposibles que tanto nos gustan!*

**THE GAMER:** *«Restaurando configuración teatral original... Exageración: ABSURDA».*

**Take:** ¡¡¡ESO, PAPIIII!!!

*¡¡¡DOOOOOOOOOOOOOOOOOOOOOOOOOON!!!*

<AsyncImage query="epic absurd over the top Japanese fantasy turn based RPG boss battle, forest transformed into colossal floating imperial arena of jade and gold above a sea of clouds, enormous goofy goblin emperor wearing oversized crooked golden crown on a ridiculous mud throne, dramatic purple lightning gigantic banners and magical confetti, colorful cinematic video game art wide 16:9" aspectRatio="16:9"/>

# ¡¡¡EL BOSQUE SE CONVIERTE EN UN COLISEO IMPERIAL!!!

¡LOS ÁRBOLES CRECEN HASTA ALCANZAR LAS NUBES!

¡EL SENDERO SE TRANSFORMA EN UNA ALFOMBRA ROJA DE CINCO KILÓMETROS!

¡UN MILLÓN DE ANTORCHAS VERDES SE ENCIENDEN AL MISMO TIEMPO!

¡EL CIELO SE ABRE!

¡UNA ORQUESTA INVISIBLE COMIENZA A TOCAR UNA MARCHA MILITAR RIDÍCULAMENTE SOLEMNE!

Y entonces...

**¡¡¡PAAAAAAAAAAAAAAAAAAAAAM!!!**

Un trono gigantesco de barro aparece en medio del coliseo.

Sobre él está sentado el goblin corpulento.

¡LLEVA UNA CORONA QUE ES MÁS GRANDE QUE SU PROPIO CUERPO!

Una voz celestial anuncia:

**¡¡¡CONTEMPLAD AL TERRIBLE MONARCA QUE HA ATERRORIZADO A LAS ARDILLAS DURANTE TRES GENERACIONES!!!**

<box border radius="xl" padding={3} gap={2}>
  <box align="center" gap={1}>
    <icon name="crown" size="2xl" color="warning"/>
    <text color="secondary" size="xs" weight="medium">DRAGON MODE — PRESENTACIÓN DE JEFE</text>
    <title size="xl" textAlign="center">¡¡¡DON GRUÑÓN III!!!</title>
    <text weight="medium" textAlign="center">¡EMPERADOR SUPREMO DEL BARRO INNECESARIO!</text>
    <caption textAlign="center">Gran Duque de las Botas Sucias · Azote de los Senderistas · Defensor del Tronco Caído</caption>
  </box>
  <divider/>
  | Identidad real | Goblin guardia |
  | Rango estimado | E+ |
  | HP estimado | 75–105 |
  | Equipo real | Escudo y arma corta |
  | Transformación | Puramente visual |
</box>

**Take:** ...

**Take:** ¡¡¡JAJAJAJAJAJAJA!!!

**Gareth:** ¡¡¡TAKE, VIENE HACIA NOSOTROS!!!

**Take:** ¡¡¡LO SÉ, PERO SU TÍTULO DICE EMPERADOR DEL BARRO INNECESARIO!!!

**Gareth:** ¡¡¡¿QUÉ BARRO?!!!

**THE GAMER:** *«Take, concéntrate».*

**Take:** ¡¡¡ES QUE NI SIQUIERA TIENE BOTAS, PAPIIII!!!

---

## ¡¡¡LA PRINCESA DE LA PECERA APOCALÍPTICA!!!

Una segunda explosión de luz ilumina el coliseo.

¡Aparece una torre de cristal azul!

¡Un océano entero gira alrededor de su cima!

¡Y sobre una concha gigantesca se encuentra ANA!

Su capa mide veinte metros.

¡Su corona es tan enorme que dos ballenas voladoras tienen que sostenerla!

<AsyncImage query="ridiculously epic adorable young fantasy water mage princess with huge oversized crown on a floating seashell throne, enormous magical transparent water sphere, celestial sea creatures and golden banners, whimsical exaggerated Japanese fantasy RPG cinematic illustration widescreen" aspectRatio="16:9"/>

**NARRADOR CELESTIAL:**

**¡¡¡CON USTEDES, LA HEREDERA DE LAS SIETE MAREAS!!!**

**¡¡¡SU ALTEZA ANITA, LA EMPERATRIZ DE LA PECERA APOCALÍPTICA!!!**

<box border radius="xl" padding={3} gap={2}>
  <box align="center" gap={1}>
    <icon name="droplets" color="info" size="2xl"/>
    <title size="lg" textAlign="center">¡¡¡ANITA, LA DOMADORA DE OCÉANOS!!!</title>
    <caption textAlign="center">Señora de las Burbujas Eternas · Terror de los Peces Imaginarios · Dueña del Acuario Imperial</caption>
  </box>
  <divider/>
  <row justify="between">
    <text>Identidad real</text>
    **Ana · Nv. 12**
  </row>
  <row justify="between">
    <text>Técnica</text>
    **Esfera de Contención Acuática I**
  </row>
  <row justify="between">
    <text>Estado</text>
    **Concentración activa**
  </row>
</box>

Y entonces sucede algo maravilloso.

**Ana:** ¡¡¡TAKEEEEE!!!

Take vuelve la cabeza.

**Ana:** ¡¡¡SOY OTRA VEZ UNA EMPERATRIZ!!!

**Take:** ¡¡¡JAJAJAJAJAJA!!!

**Ana:** ¡¡¡Y TENGO BALLENAS VOLADORAS!!!

**Take:** ¡¡¡PAPI, ELLA TAMBIÉN LO ESTÁ VIENDO!!!

**THE GAMER:** *«Correcto. Ana ya había aprendido a percibir Dragon Mode mediante la sincronización autorizada de PARTY durante el entrenamiento del 6 de Solalto. No es un desbloqueo nuevo».*

**Take:** *¡Eso! ¡No te olvides de nuestra historia!*

**THE GAMER:** *«La percepción compartida no concede a Ana Gamer's Body, Gamer's Mind ni todas las funciones privadas de tu Sistema».*

Mientras tanto, en el bosque real...

**Megan:** ¿Por qué se ríen los dos?

**Rhys:** ¿Otra vez están viendo algo que nosotros no?

**Gareth:** ¡¡¡QUE ALGUIEN LE DIGA AL EMPERADOR DE LO QUE SEA QUE DEJE DE REÍRSE Y NOS AYUDE!!!

---

## ¡¡¡LA PARTY DE LOS HÉROES IMPROBABLES!!!

El coliseo anuncia a los demás combatientes.

<grid columns={3} gap={2}>
  <grid-item>
    <AsyncImage query="epic exaggerated medieval fantasy silver armored paladin with enormous red cape and shield the size of a castle gate heroic Japanese RPG illustration" aspectRatio="3:4"/>
    <text weight="medium" size="sm">Gareth</text>
    <text size="xs" color="secondary">¡EL MURO QUE RECHAZÓ TRES ALQUILERES!</text>
  </grid-item>
  <grid-item>
    <AsyncImage query="epic whimsical wind mage woman with hurricane shaped hair and hundreds of tiny flying magic swords fantasy RPG anime illustration" aspectRatio="3:4"/>
    <text weight="medium" size="sm">Megan</text>
    <text size="xs" color="secondary">¡LA REINA DEL VENTILADOR INFINITO!</text>
  </grid-item>
  <grid-item>
    <AsyncImage query="exaggerated young light mage with giant glowing celestial abacus and endless magic scroll fantastical Japanese turn-based RPG character" aspectRatio="3:4"/>
    <text weight="medium" size="sm">Rhys</text>
    <text size="xs" color="secondary">¡EL CONTADOR DE ESTRELLAS Y FACTURAS!</text>
  </grid-item>
</grid>

Y finalmente, Take aparece sobre un dragón dorado de doscientos metros.

Su lanza brilla como una estrella.

**¡¡¡TAKE, EL LANCERO ARCANO DE LOS MIL HORIZONTES!!!**

**¡¡¡DESTRUCTOR DE REYES, CONTADOR DE MONEDAS Y PROFESOR SUPLENTE DE LOS MARTES!!!**

**Take (pensando):** *¡JAJAJA! ¿¡PROFESOR SUPLENTE DE LOS MARTES!?*

**THE GAMER:** *«Maestro III detectado».*

---

## 12:12:27 — ¡¡¡COMIENZA EL TURNO DEL EMPERADOR!!!

La música cambia bruscamente.

**¡¡¡BOSS BATTLE!!!**

*Don Gruñón III — Fase II: ¡EL ENOJO DEL ESCUDO MOJADO!*

En el mundo real, el goblin guardia se precipita contra Gareth.

**Gareth:** ¡¡¡VIENE!!!

Take reacciona.

**Take:** ¡GARETH, BLOQUEA! ¡YO ENTRO POR EL COSTADO!

*¡¡¡CLAAAAAAAAANG!!!*

El arma del guardia golpea el escudo de Gareth.

El impacto lo obliga a retroceder, pero consigue mantenerse en pie.

Take aprovecha la apertura.

**Take:** ¡¡¡ESTOCADA RÁPIDA!!!

*¡¡¡SHIIIIING!!!*

La lanza de fresno atraviesa la abertura de la guardia del goblin y golpea su costado.

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — CONTRAATAQUE DE TAKE**
    <badge color="success">Impacto</badge>
  </row>
  | Concepto | Resultado |
  |---|---:|
  | Ataque | Estocada ordinaria |
  | Daño bruto de referencia | 24 |
  | Defensa estimada aplicada | 5 |
  | **Daño efectivo** | **19 HP** |
  | MP consumido | 0 |
  <divider/>
  <row justify="between">
    <text>Goblin guardia</text>
    **HP estimado restante: 56–86**
  </row>
  <caption>El valor defensivo utilizado es provisional para este encuentro. No convierte el HP estimado en un valor exacto de Bestiario S.</caption>
</box>

**¡¡¡CRÍTICO TEATRAL!!!**

¡UN MARTILLO DE ORO GIGANTESCO CAE DEL CIELO!

¡MIL CAMPANAS REPICAN!

¡APARECE UNA PANCARTA QUE DICE «¡¡¡DEVUELVA EL ESCUDO EN TREINTA DÍAS!!!»!

**Take:** ¡¡¡JAJAJAJAJA!!!

**THE GAMER:** *«Has causado diecinueve puntos de daño, Take».*

**Take:** *¡PERO EL MARTILLO ERA ENORME, PAPIIII!*

---

## 12:12:31 — ¡¡¡EL EXPLORADOR CONTRAATACA!!!

El goblin de la lanza intenta aprovechar que Gareth está ocupado.

**Megan:** ¡¡¡GARETH, A TU IZQUIERDA!!!

Una corriente de viento desvía parcialmente la trayectoria del ataque.

Rhys coloca una referencia luminosa para señalar la amenaza.

Gareth consigue girar su escudo.

*¡CLANG!*

Sin daño directo confirmado.

Pero el guardia corpulento sigue en pie, y el explorador no ha sido derrotado.

Mientras tanto...

Ana está respirando cada vez más rápido.

**Ana:** ¡Take...!

**Take:** ¡¿QUÉ PASA, ANITA?!

**Ana:** ¡El agua... me está costando mantenerla!

La gigantesca pecera celestial comienza a temblar.

El narrador celestial aparece nuevamente, esta vez vestido como un pescadero con armadura.

**NARRADOR CELESTIAL:**

**¡¡¡ATENCIÓN, SU MAJESTAD HA ENTRADO EN LA FASE DE AGOTAMIENTO ACUÁTICO!!!**

**Ana:** ¡¡¡NO QUIERO PERDER MI PRIMER COMBATE!!!

**Take:** ¡¡¡NO LO ESTÁS PERDIENDO!!!

---

## 12:12:35 — ¡¡¡LA DECISIÓN DE LA EMPERATRIZ!!!

La esfera de agua mantiene al goblin de la hoja temporalmente incapacitado, pero no puede sostenerse eternamente.

Ana tiene que decidir cómo utilizar lo aprendido.

**THE GAMER:** *«Take: Esfera de Contención Acuática I está funcionando, pero Ana necesita conservar una reserva segura de maná. Un agotamiento excesivo podría hacerla perder el control o desmayarse. Ella no posee Gamer's Body».*

**Take (pensando):** *¡No quiero que se quede sin MP, papi! ¡La técnica debe ayudarla a sobrevivir, no a destruirla!*

**THE GAMER:** *«Entonces coordina una finalización segura de la contención antes de su agotamiento».*

Take mira de reojo a Ana.

**Take:** ¡¡¡ANITA!!! ¡QUIERO QUE ME ESCUCHES!

Ana gira la cabeza.

**Take:** ¡¡¡NO TIENES QUE MANTENER LA ESFERA PARA SIEMPRE!!! ¡¡¡TU TRABAJO ES CREAR UNA OPORTUNIDAD Y SABER CUÁNDO TERMINAR!!!

**Ana:** ¡¡¡ENTENDIDO!!!

El agua comienza a girar con menos fuerza.

El goblin se tambalea.

Pero todavía está vivo.

---

## Estado del combate — 12:12:35

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **DRAGON MODE — TURNO DE LA PARTY**
    <badge color="warning">Fase III</badge>
  </row>
  | Combatiente | Estado |
  |---|---|
  | Take | HP 521/521 · MP 424/436 |
  | Gareth | Guardia activa, sin daño directo confirmado |
  | Megan | Apoyo de viento ejecutado |
  | Rhys | Referencia luminosa activa |
  | Ana | Esfera de Contención I activa; reserva de MP sin saldo exacto conciliado |
  | Goblin guardia | 19 HP perdidos |
  | Goblin explorador de lanza | Activo |
  | Goblin explorador de hoja | Contenido temporalmente |
  | Enemigos derrotados | 0 |
  | EXP de combate | Pendiente |
  | Drops | Pendientes |

  <caption>Las transformaciones, títulos y escenarios imposibles pertenecen a Dragon Mode. El bosque y los combatientes reales no se transforman físicamente. Ana puede percibir la representación compartida; los demás no reciben automáticamente esa visión.</caption>
</box>

---

# QTE — ¡¡¡EL COMBO DE LA PECERA IMPERIAL!!!

<box gap={2}>
  {#each [
    {n:"1",t:"¡FINALIZACIÓN COORDINADA!",d:"Ana libera la esfera a una señal de Take; él aprovecha la apertura con su lanza mientras Gareth protege al grupo."},
    {n:"2",t:"¡ESTOCADA COMETA CONTRA EL EMPERADOR!",d:"Take concentra su ataque más potente sobre el guardia herido. Gareth sigue conteniendo al explorador de lanza."},
    {n:"3",t:"¡LA EMPERATRIZ APRENDE A SOLTAR!",d:"Priorizar que Ana disipe el agua con control, conserve maná y pase a una posición protegida. Los demás continúan la batalla."},
    {n:"4",t:"¡COMBO DE LOS CINCO HÉROES!",d:"Coordinar ataques y defensa entre todos. Ana decide cómo finalizar su hechizo mientras cada intervención se resuelve con QTE y daño."},
    {n:"5",t:"¡¡¡DRAGON MODE: ÓPERA DEL GOBLIN REMOJADO!!!",d:"Desatar una secuencia teatral por turnos, con ataques combinados, reacciones enemigas, títulos absurdos y evaluación individual de EXP, habilidades y botín."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 12:12:35 con Dragon Mode teatral estilo Kasuga Ichiban, QTE y consecuencias reales.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, tu emperatriz acuática necesita terminar su primera batalla sin agotarse. Y, por cierto, el Emperador del Barro Innecesario sigue enfadado».*

**Take:** ¡¡¡JAJAJAJAJA!!! ¡¡¡VAMOS A POR ELLOS, PAPIIII!!!

**Hora detenida: 12:12:35 del 16 de Solalto, Año 1.**

---

**User:**

5 ( indicarle a ana que el agua tambien se mueve, has que el agua entre por sus narices y ahoga sus pulmones)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 264 · ¡La ópera del goblin remojado!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">12:12:35 · Combate activo</badge>
  <badge>Dragon Mode · QTE 5</badge>
</row>

<AsyncImage query="over the top humorous Japanese fantasy turn based RPG battle, giant ridiculous goblin emperor in crooked crown seated on muddy golden throne, magical floating aquarium and glowing water mage princess, spear wielding hero and party of fantasy adventurers, giant theatrical curtains, colorful cinematic action wide 16:9" aspectRatio="16:9"/>

## 12:12:35 — ¡¡¡LA EMPERATRIZ CONTRAATACA!!!

El goblin atrapado agita los brazos desesperadamente. La esfera de agua de Ana empieza a perder estabilidad.

**Take:** ¡¡¡ANITA!!! ¡RECUERDA QUE EL AGUA TAMBIÉN SE MUEVE!

**Ana:** ¡¿QUÉ?!

**Take:** ¡No necesitas mantenerla completamente inmóvil! ¡Hazla circular y controla su movimiento!

Take le indica que intente dirigir el agua hacia las vías respiratorias del goblin para incapacitarlo.

Ana abre mucho los ojos.

**Ana:** ¡Pero... eso podría matarlo!

**Take:** Estamos en combate, Anita. Es un enemigo armado que acaba de intentar atacarte. Pero tú tienes que decidir cuánto puedes controlar.

**THE GAMER:**

*«Advertencia: la manipulación del agua dentro de un organismo vivo supera las capacidades verificadas de Esfera de Contención Acuática I».*

*«El estrés del combate puede facilitar un aprendizaje, pero no elimina los requisitos de habilidad, precisión ni resistencia mágica del objetivo».*

**Take (pensando):** *Entonces que lo intente. Si no funciona, hacemos que suelte la esfera antes de quedarse sin maná.*

**THE GAMER:** *«QTE de control aceptado. No se garantiza el efecto interno solicitado».*

---

## ¡¡¡EL JUICIO DEL ACUARIO ETERNO!!!

¡El coliseo imperial tiembla!

En la representación de Dragon Mode, cientos de peces dorados aparecen nadando sobre las cabezas de los combatientes.

Una ballena gigantesca se asoma por encima del trono de barro.

**NARRADOR CELESTIAL:**

**¡¡¡SU MAJESTAD ANITA HA INVOCADO EL PODER DEL ACUARIO QUE NO ADMITE DEVOLUCIONES!!!**

**Take:** ¡¡¡JAJAJAJAJA!!! ¡¡¡PAPI, ESTO ES RIDÍCULO!!!

**THE GAMER:** *«Estás en medio de un combate, Take».*

**Take:** ¡¡¡LO SÉ!!!

En el bosque real, Ana intenta modificar su hechizo.

El agua comienza a girar alrededor de la cabeza del goblin.

Por un instante, la esfera se estrecha y parece adherirse mejor a sus movimientos.

Pero cuando Ana intenta dirigirla con mayor precisión, aparece una resistencia brusca.

**Ana:** ¡¡¡NO PUEDO!!! ¡ES COMO SI ALGO EMPUJARA EL AGUA HACIA AFUERA!

**THE GAMER:**

*«Resistencia del objetivo detectada».*

*«Control externo satisfactorio. Manipulación interna fallida».*

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — CONTROL ACUÁTICO AVANZADO**
    <badge color="warning">Éxito parcial</badge>
  </row>
  | Objetivo | Resultado |
  |---|---|
  | Mantener la esfera | Conseguido |
  | Hacer circular el agua | Conseguido |
  | Adaptarse al movimiento enemigo | Conseguido |
  | Superar resistencia mágica | Parcial |
  | Manipulación interna | Fallida |
  | Incapacitación temporal | Mantenida |
  | Derrota del goblin | No confirmada |

  **Progreso:** Ana descubre que puede mejorar la estabilidad utilizando una circulación controlada.

  <text color="secondary" size="sm">No se desbloquea una técnica nueva de manipulación interna. Esfera de Contención Acuática I continúa siendo una habilidad de control externo.</text>
</box>

**Ana:** ¡Take! ¡Puedo hacerlo girar, pero no consigo controlar el agua con tanta precisión!

**Take:** ¡Está bien! ¡No fuerces más el hechizo!

**Ana:** ¡Entendido!

---

## 12:12:42 — ¡¡¡COMBO DE LOS CINCO HÉROES!!!

El goblin guardia se abalanza sobre Take.

¡DRAGON MODE TRANSFORMA SU ARMA EN UNA CUCHARA DE SOPA GIGANTESCA!

**NARRADOR CELESTIAL:**

**¡¡¡DON GRUÑÓN III UTILIZA: CUCHARAZO DE LA DECEPCIÓN PATERNAL!!!**

**Take:** ¡¡¡PERO QUÉ CLASE DE ATAQUE ES ESE, PAPIIII!!!

**THE GAMER:** *«Uno que debes esquivar».*

Take gira sobre su pie de apoyo.

*¡FUUUSH!*

La hoja del goblin pasa a un lado de su cuerpo.

Gareth intercepta al explorador de la lanza, mientras Megan le obliga a retroceder con una ráfaga.

Rhys mantiene las referencias luminosas para que el grupo no pierda la coordinación.

**Take:** ¡¡¡GARETH, AHORA!!!

**Gareth:** ¡¡¡VOY!!!

Gareth golpea al explorador con el borde de su escudo.

El goblin pierde el equilibrio.

Take aprovecha la apertura y ejecuta una estocada controlada contra el guardia corpulento.

*¡CLANG!*

La punta de su lanza golpea parcialmente el escudo enemigo y alcanza su hombro.

<box border radius="lg" padding={3} gap={2}>
  **DRAGON MODE — RESOLUCIÓN DE ATAQUES**

  | Ataque | Resultado |
  |---|---|
  | Esquiva de Take | Éxito |
  | Defensa de Gareth | Éxito |
  | Ráfaga de Megan | Retroceso enemigo |
  | Referencias de Rhys | Coordinación mantenida |
  | Estocada de Take | Impacto parcial |
  | Daño efectivo al guardia | 14 HP |

  <divider/>
  <row justify="between">
    **Daño acumulado al guardia**
    **33 HP**
  </row>
  <row justify="between">
    <text color="secondary" size="sm">HP restante estimado</text>
    **42–72**
  </row>
</box>

---

## 12:12:48 — ¡La decisión de Anita!

La esfera de agua comienza a perder volumen.

Ana tiene las manos temblorosas.

**Ana:** Take... estoy cansándome...

**Take:** ¡¡¡ANITA, YA HICISTE TU PARTE!!!

**Ana:** ¡Pero todavía no está derrotado!

**Take:** ¡No tienes que derrotarlo sola! ¡Somos un equipo!

Ana observa al goblin atrapado.

Después mira a Gareth y Megan, que continúan enfrentándose a los otros dos.

Finalmente asiente.

**Ana:** ¡Entonces voy a soltarlo cuando ustedes estén preparados!

**Take:** ¡Excelente! ¡Esa es una decisión de combate!

*¡TIN!*

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row align="center" gap={2}>
    <icon name="graduation-cap" color="success"/>
    **MAESTRO III — APRENDIZAJE CONFIRMADO**
  </row>
  <text size="sm">Ana ha practicado control de forma, adaptación al movimiento, regulación del esfuerzo y coordinación con la PARTY durante un encuentro real.</text>
  <divider color="subtle"/>
  **Nueva aplicación dominada parcialmente**

  **Circulación de Contención I** — variante de entrenamiento de su Esfera de Contención Acuática I.

  <text color="secondary" size="xs">No constituye todavía una habilidad independiente. Necesita más práctica para obtener efectos adicionales.</text>
</box>

---

## 12:12:52 — ¡¡¡EL MOMENTO DEL REMATE!!!

Take observa la posición del goblin contenido.

Aún está vivo, aunque debilitado por la inmovilización.

**Gareth:** ¡Take! ¡Podemos terminar con ese primero!

**Megan:** ¡Yo puedo cubrir a Ana cuando libere el agua!

**Rhys:** ¡Y puedo señalar la posición exacta del enemigo!

**Ana:** ¡Estoy preparada para disipar la esfera!

**THE GAMER:**

*«Ventana de finalización disponible. El objetivo recuperará movilidad al disiparse la contención. La reacción del enemigo dependerá de su estado y de la rapidez del equipo».*

En Dragon Mode, el goblin atrapado se transforma en un caballero diminuto dentro de una gigantesca pecera.

Sobre su cabeza aparece un título:

**¡¡¡SIR CHAPOTEO, BARÓN DEL CALCETÍN EMPAPADO!!!**

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡POBRE DESGRACIADO, NI SIQUIERA TIENE CALCETINES!!!

---

# QTE — ¡¡¡LA GRAN FINALIZACIÓN DEL ACUARIO IMPERIAL!!!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs" weight="medium">DRAGON MODE · SIGUIENTE TURNO</text>
      <title size="lg">¡Es hora de cerrar el combate!</title>
    </box>
    <badge color="warning">Tres enemigos vivos</badge>
  </row>
  <text color="secondary" size="sm">Ana ha decidido terminar la contención de forma coordinada. Su hechizo mantiene al goblin de la hoja inmovilizado temporalmente, mientras Take enfrenta al guardia y Gareth contiene al explorador de lanza.</text>

  <box gap={2}>
    {#each [
      {n:"1",t:"¡FINALIZACIÓN CON LANZA!",d:"Ana disipa su hechizo a una señal; Take ejecuta un ataque de lanza contra el enemigo debilitado. Resolución con QTE de impacto."},
      {n:"2",t:"¡QUE ANA APRENDA A COMBATIR SIN AGOTARSE!",d:"Ana libera la contención y se repliega. Take y Gareth asumen la ofensiva mientras Megan y Rhys protegen su retirada."},
      {n:"3",t:"¡ESTOCADA COMETA CONTRA DON GRUÑÓN!",d:"Priorizar al guardia E+ con un ataque poderoso, mientras la PARTY controla a los otros dos."},
      {n:"4",t:"¡REMATE COORDINADO DE LOS CINCO!",d:"Coordinar la liberación de Ana, el ataque de Take, la defensa de Gareth y el apoyo elemental. Resolver impactos individualmente."},
      {n:"5",t:"¡¡¡DRAGON MODE: FESTIVAL DE GOBLINS MOJADOS!!!",d:"Encadenar acciones y QTE de toda la PARTY, con transformaciones absurdas, daño real, reacción enemiga y cálculo de recompensas tras las derrotas verificadas."}
    ] as o}
      <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 12:12:52, con Dragon Mode teatral, QTE, daño y recompensas solo tras resultados confirmados.")}>
        <row align="center" justify="between">
          **{o.n}. {o.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{o.d}</text>
      </pressable>
    {/each}
  </box>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ESTADO — 16 DE SOLALTO, 12:12:52**

  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 37 |
  | HP | 521/521 |
  | MP | 424/436 |
  | EXP | 1.148/4.700 |
  | Ana | Nv. 12 · contención activa |
  | Goblin guardia | −33 HP |
  | Goblin de lanza | Activo |
  | Goblin de hoja | Contenido |
  | Enemigos derrotados | 0 |
  | EXP de combate | Pendiente |
  | Drops | Pendientes |

  <text color="secondary" size="xs">Las reservas exactas de maná de los compañeros siguen pendientes de conciliación. El combate no ha finalizado y todavía no se adjudican drops ni EXP por enemigos derrotados.</text>
</box>

**THE GAMER:** *«Take, la Princesa de la Pecera Apocalíptica acaba de comprender que no necesita ganar sola. Ahora decide cómo aprovechar la oportunidad que ha creado».*

**Hora detenida: 12:12:52 del 16 de Solalto, Año 1.**

---

**User:**

1 ( es hora de acabarlos y recoger esos drops, no podemos dejarlos libres, alertaria a toda su horda)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 265 · ¡La liquidación del Imperio del Barro!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">12:12:52 · Dragon Mode</badge>
  <badge>QTE 1 · Finalización con lanza</badge>
</row>

## 12:12:52 — ¡¡¡EL FIN DE SIR CHAPOTEO!!!

El bosque desaparece ante los ojos de Take.

¡Una gigantesca cortina roja desciende del cielo!

¡El suelo se transforma en un escenario de ópera!

Una orquesta de esqueletos elegantemente vestidos empieza a tocar una melodía dramática.

Y en el centro aparece...

**¡¡¡SIR CHAPOTEO, BARÓN DEL CALCETÍN EMPAPADO!!!**

El goblin continúa atrapado en la esfera de agua de Ana.

**THE GAMER:** *«Take, la contención está agotando a Ana. La ventana de ataque es breve».*

**Take:** ¡¡¡ANITA, ALÍSTATE PARA SOLTARLO!!!

**Ana:** ¡¡¡LISTA!!!

**Take:** ¡Rhys, marca su posición! ¡Megan, cubre a Anita! ¡Gareth, que los otros dos no se acerquen!

Los tres responden inmediatamente.

Take afirma la lanza.

**Take:** ¡¡¡TRES... DOS... UNO... AHORA!!!

Ana abre las manos.

La esfera se deshace.

El goblin cae de rodillas, desorientado.

Y Take se impulsa hacia delante.

*¡¡¡SHIIIIIIIIING!!!*

La lanza describe una trayectoria limpia.

El enemigo intenta levantar su arma.

Demasiado tarde.

**¡¡¡ESTOCADA COMETA!!!**

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **DRAGON MODE — QTE DE FINALIZACIÓN**
    <badge color="success">Impacto decisivo</badge>
  </row>
  | Concepto | Resultado |
  |---|---:|
  | Técnica | Estocada Cometa I |
  | Daño bruto, QTE de precisión | 84 |
  | Defensa efectiva estimada | 4 |
  | Daño aplicado | 80 |
  | HP inicial estimado del objetivo | 40–65 |
  | Resultado | Enemigo derrotado |
</box>

*¡¡¡DOOOOOOOOOOOOOOOOOOM!!!*

¡Una ballena celestial salta sobre el escenario!

¡Una voz anuncia!

**¡¡¡SIR CHAPOTEO HA SIDO EXPULSADO DEL CLUB DE NATACIÓN!!!**

**Take:** ¡¡¡JAJAJAJAJA!!!

**Ana:** ¡¡¡TAKE, GANAMOS!!!

**Take:** ¡¡¡TÚ LO DEJASTE VULNERABLE, ANITA!!! ¡¡¡ESE TAMBIÉN ES TU TRIUNFO!!!

**THE GAMER:** *«Primera participación ofensiva efectiva de Ana confirmada. La EXP individual de combate y la bonificación de PARTY se calcularán al liquidar el encuentro».*

---

## 12:13:05 — ¡¡¡DON GRUÑÓN III ENTRA EN FASE DE RABIA!!!

<box border radius="xl" padding={3} gap={2}>
  <box align="center" gap={1}>
    <icon name="crown" size="2xl" color="warning"/>
    <title size="xl">¡¡¡DON GRUÑÓN III!!!</title>
    <text weight="medium" textAlign="center">EMPERADOR DEL BARRO INNECESARIO</text>
    <caption textAlign="center">Nueva fase: ¡EL REINADO DEL ESCUDO ABOLLADO!</caption>
  </box>
</box>

El guardia goblin ve caer a su compañero.

Sus ojos se abren.

Después gira la cabeza hacia el bosque.

**Rhys:** ¡TAKE! ¡PARECE QUE VA A HUIR!

Take deja de reír.

**Take:** ¡No podemos permitir que llegue a alertar a otros goblins!

**Gareth:** ¡Yo cierro el paso!

**Megan:** ¡Puedo detener su carrera!

El goblin intenta escapar por el sendero.

Megan proyecta una ráfaga para cortarle el avance, mientras Gareth se interpone en la ruta que estaba utilizando.

El guardia cambia de dirección e intenta atacar a Gareth.

*¡CLANG!*

El escudo resiste.

Take llega por el costado.

**THE GAMER:** *«Goblin guardia: 33 HP de daño acumulado. Estocada Cometa disponible si conservas los recursos necesarios».*

**Take:** ¡Papi, quiero terminar esta pelea!

**THE GAMER:** *«Entonces no pierdas de vista al tercer enemigo».*

Take lanza una estocada rápida contra el guardia. El impacto le hace perder el equilibrio, pero no lo derriba inmediatamente.

**Gareth:** ¡AHORA!

El escudo de Gareth golpea la defensa del goblin y abre un espacio.

Take aprovecha la apertura para ejecutar el siguiente ataque.

*¡¡¡SHIIIIING!!!*

El goblin cae.

<box background="surface-secondary" padding={3} radius="lg" gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **SEGUNDO ENEMIGO DERROTADO**
  </row>
  <text size="sm">Goblin guardia E+ neutralizado mediante la ofensiva de Take y Gareth, con apoyo de Megan.</text>
  <text color="secondary" size="xs">La secuencia de golpes queda registrada como resolución coordinada. Los costes mágicos y el reparto numérico de EXP pendientes de conciliación no se inventan.</text>
</box>

En Dragon Mode, el trono del emperador se parte por la mitad.

¡Su enorme corona rueda colina abajo!

**NARRADOR CELESTIAL:**

**¡¡¡EL IMPERIO DEL BARRO HA QUEBRADO POR FALTA DE PRESUPUESTO!!!**

**Take:** ¡¡¡JAJAJAJAJA!!! ¡¡¡OTRO REY DESTRONADO, PAPIIII!!!

---

## 12:13:40 — ¡¡¡EL ÚLTIMO GOBLIN!!!

El explorador de la lanza observa a sus compañeros caídos.

Retrocede.

Mira hacia el bosque.

Después suelta un chillido.

**Megan:** ¡Va a escapar!

**Rhys:** ¡Todavía no ha salido de nuestra vista!

Gareth comienza a seguirlo, pero Take alza una mano.

**Take:** ¡Gareth, no lo persigas solo! ¡Mantenemos la formación!

**THE GAMER:** *«Decisión correcta para conservar la cohesión de la PARTY».*

Ana, todavía recuperándose, se adelanta un paso.

**Ana:** ¡Take, puedo intentar otra esfera!

**Take:** ¡No! ¡Ya hiciste suficiente por ahora! ¡Quiero que conserves maná!

**Ana:** Pero...

**Take:** ¡Tu primera técnica funcionó! ¡Ahora aprende cuándo descansar!

Ana respira profundamente y retrocede junto a Rhys.

El explorador intenta abrirse paso entre dos árboles.

Megan desvía su trayectoria con viento.

Rhys utiliza un destello para señalar su movimiento.

Gareth intercepta su intento de ataque.

Y Take avanza con su lanza.

En Dragon Mode, el enemigo aparece vestido como un mensajero imperial con un sombrero gigantesco.

**¡¡¡PEPITO EL VELOZ!!!**

*Correo extraordinario de la Horda · Repartidor de Malas Noticias · Campeón de las Excusas para Escapar.*

**THE GAMER:** *«El enemigo no ha abandonado el área de combate».*

Take lanza una estocada.

El explorador intenta detenerla.

Su defensa falla.

Un segundo movimiento de lanza concluye el enfrentamiento.

*¡¡¡DOOOOOOM!!!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **TERCER ENEMIGO DERROTADO**
  </row>
  **Goblin explorador E — Lanza corta**

  <text size="sm">La PARTY impidió su retirada mediante coordinación y terminó el combate sin separarse de su formación.</text>
</box>

En Dragon Mode aparece una gigantesca estampilla sobre la pantalla.

**¡¡¡ENTREGA CANCELADA POR AUSENCIA PERMANENTE DEL DESTINATARIO!!!**

**Take:** ¡¡¡JAJAJAJAJA!!!

---

# 12:14 — ¡VICTORIA!

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="trophy" size="3xl" color="success"/>
    <title size="2xl">¡COMBATE GANADO!</title>
    <text color="secondary" textAlign="center">PARTY DE TAKE · PRIMER ENCUENTRO GOBLIN</text>
  </box>
  <grid columns={3} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={3} align="center" gap={1}>
        <title size="xl">3</title>
        <text color="secondary" size="xs" textAlign="center">Enemigos derrotados</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={3} align="center" gap={1}>
        <title size="xl">0</title>
        <text color="secondary" size="xs" textAlign="center">Bajas aliadas</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={3} align="center" gap={1}>
        <title size="xl">1</title>
        <text color="secondary" size="xs" textAlign="center">Técnica desbloqueada</text>
      </box>
    </grid-item>
  </grid>
  <divider/>
  **Contribuciones**

  | Compañero | Participación |
  |---|---|
  | Take | Dirección y ataques de lanza |
  | Gareth | Bloqueo e interrupción de enemigos |
  | Megan | Control del movimiento enemigo |
  | Rhys | Referencias y apoyo táctico |
  | Ana | Contención acuática en combate |

  <caption>La EXP y el maná de los compañeros se liquidarán conforme a sus fichas y a Gamer's Party Growth I. No se conceden subidas de nivel sin alcanzar sus umbrales.</caption>
</box>

## 12:16 — ¡La habilidad de los drops!

El bosque vuelve a su apariencia normal.

Las figuras teatrales desaparecen. Ya no hay tronos ni ballenas flotantes.

Solo quedan los tres goblins derrotados, los árboles y el sendero.

Ana observa sus manos.

**Ana:** Take... ¿de verdad lo hice bien?

**Take:** ¡Anita! ¡Acabas de utilizar una técnica nueva durante tu primer combate!

**Ana:** ¡Pero necesité que todos me ayudaran!

**Take:** ¡Eso es lo que significa trabajar en equipo!

Gareth se acerca.

**Gareth:** Además, evitaste que ese goblin atacara otra vez.

Megan sonríe.

**Megan:** ¡Y ahora sabemos que puedes hacer algo más que lanzar agua!

Ana sonríe tímidamente.

Take mira hacia los enemigos derrotados.

**Take (pensando):** *Bueno, papi... ¡ahora quiero nuestros drops! Y no olvides que tenemos una habilidad relacionada con convertir humanoides derrotados en botín.*

**THE GAMER:**

*«Loot de Monstruos II disponible. R1 — Recuperación disponible».*

*«La habilidad específica de conversión de humanoides continúa pendiente de identificar en el registro histórico. No debe confundirse con el inventario ni con el despiece convencional».*

**Take:** *¡Pues tenemos que recuperarla del Núcleo, papi! ¡Era precisamente para situaciones como esta!*

**THE GAMER:** *«Registraré estos tres enemigos como elegibles para la comprobación histórica. No consumiré ninguna carga especial ni declararé drops extraordinarios sin verificar la mecánica».*

Los objetos físicos observables permanecen en el terreno.

<box border radius="lg" padding={3} gap={2}>
  **R1 — BOTÍN PENDIENTE DE RECOGIDA**

  | Objeto visible | Cantidad | Estado |
  |---|---:|---|
  | Lanza corta goblin | 1 | Por inspeccionar |
  | Hoja oxidada | 1 | Por inspeccionar |
  | Arma corta del guardia | 1 | Por inspeccionar |
  | Escudo ligero | 1 | Por inspeccionar |
  | Protecciones de cuero | Varias | Por tasar |
  | Drops especiales | — | No verificados |

  <text color="secondary" size="xs">El botín visible no se incorpora al inventario hasta su revisión y recogida. Tampoco se ha confirmado ningún objeto raro.</text>
</box>

---

## 12:18 — Algo no está bien...

Gareth examina el camino que seguían los goblins.

**Gareth:** Take, estos tres no necesariamente eran los únicos.

**Rhys:** El puesto continúa detrás de nosotros. No sabemos si alguien escuchó la pelea.

Megan observa el bosque.

**Megan:** Y todavía queda la ruta secundaria hacia el este.

Take vuelve a ponerse serio.

**Take:** Entonces nada de confiarnos. Vamos a recoger lo que corresponda y evaluar si seguimos explorando o retrocedemos.

**THE GAMER:** *«El encuentro ha terminado, pero la misión del gremio continúa activa. La eliminación de los tres enemigos no demuestra que el sector esté despejado».*

---

## Estado — 16 de Solalto, 12:18

| Parámetro | Situación |
|---|---|
| Take | Nivel 37 |
| HP | 521/521 |
| EXP antes de liquidar combate | 1.148/4.700 |
| MP exacto tras Estocada Cometa | Por conciliar |
| Ana | Nv. 12 |
| Esfera de Contención Acuática | I · Desbloqueada |
| Goblins derrotados | 3 |
| Bestiario Goblin | A |
| Contrato D | En curso |
| Botín | Sin recoger |
| EXP de combate | Pendiente de liquidación |
| Posibles refuerzos | Desconocidos |

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡LOOT TOTAL!",d:"Aplicar Loot de Monstruos II, Tasación V y R1 a los tres enemigos. Recuperar objetos y buscar el registro de la conversión especial de humanoides."},
    {n:"2",t:"¡Revisar primero a la PARTY!",d:"Comprobar HP, MP, experiencia obtenida, progresos individuales y el estado de Ana tras su primera batalla."},
    {n:"3",t:"¡Inspeccionar el puesto de vigilancia!",d:"Investigar la plataforma y sus alrededores, con cuidado de no asumir que está vacía."},
    {n:"4",t:"¡Buscar señales de refuerzos!",d:"Activar Observe VI, Dragon Mode y Bestiario Goblin A para comprobar si el combate atrajo nuevos enemigos."},
    {n:"5",t:"¡Protocolo completo de poscombate!",d:"Combinar seguridad del perímetro, recuperación de botín, liquidación de EXP y análisis del puesto; detenerse si surge una amenaza nueva."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 12:18, conservando el resultado del combate, la habilidad de Ana y las reglas reales de loot humanoide.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, la Princesa de la Pecera Apocalíptica sobrevivió a su primera batalla y aprendió una técnica propia. Ahora recuerda revisar tu equipo antes de buscar al resto de la supuesta horda».*

**Hora detenida: 12:18 del 16 de Solalto, Año 1.**

---

**User:**

THE GAMER: Elijo 5 — ¡Protocolo completo de poscombate!. Continúa desde 16 de Solalto Año 1, 12:18, conservando el resultado del combate, la habilidad de Ana y las reglas reales de loot humanoide.

---

**Assistant:**

Voy a resolver el poscombate y revisar primero la mecánica histórica de drops para humanoides, para no sustituirla por el saqueo normal. También conciliaré la EXP, el maná de la PARTY y el equipo antes de investigar el puesto de vigilancia.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 266 · ¡El regreso del Cazador Dimensional!</text>

<row gap={2} align="center" wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge>12:18 · Bosque de los Carboneros</badge>
  <badge color="success">Protocolo R1 completo</badge>
</row>

## ¡¡¡PAPI, ENCONTRÉ LA HABILIDAD!!!

Take se agacha junto a los tres goblins derrotados.

**Take:** ¡SISTEMA! ¡Ahora sí! ¡Quiero sus drops dimensionales!

**THE GAMER:** *«Un momento, Take. He recuperado el registro histórico del 11 de Solalto».*

Una ventana azul aparece ante sus ojos.

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **HABILIDAD RECUPERADA DEL HISTORIAL**
    <badge color="success">Confirmada</badge>
  </row>
  <title size="lg">Botín por Disolución I</title>
  <text color="secondary" size="sm">Subhabilidad de Loot de Monstruos II</text>
  <divider/>
  | Propiedad | Regla original |
  |---|---|
  | Objetivos | Monstruos derrotados compatibles |
  | Condición | Restos sin aprovechamiento biológico viable |
  | Activación | Decisión de Take |
  | Resultado | Disolución y oportunidad de drop |
  | Rareza | Variable, no garantizada |
  | Fallos | El cuerpo permanece |
  | Duplicación de recursos | Prohibida |
  | Último progreso comprobado | **I · 49 %** |

  <text color="secondary" size="xs">Recuperado de la transcripción del 11 de Solalto. La primera activación fue exitosa y posteriormente se registraron varias mejoras hasta alcanzar el 49 %.</text>
</box>

**Take:** ¡¡¡LO SABÍA, PAPIIII!!! ¡¡¡SI YA LA HABÍAMOS DESBLOQUEADO!!!

**THE GAMER:** *«Efectivamente. Mi anterior afirmación de que esa habilidad no estaba identificada era incorrecta. No necesitas volver a desbloquearla».*

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡AHORA SÍ, A RECOGER EL BOTÍN!!!

**THE GAMER:** *«Primero comprobamos que no se acerquen más enemigos. Después recuperamos el equipo y aplicamos la disolución. El orden importa: los objetos se recuperan una sola vez».*

## 12:19 — ¡Primero, que nadie nos sorprenda!

<AsyncImage query="misty dark fantasy forest goblin outpost after battle, young spear wielding adventurer with companions cautiously watching surrounding woodland, crude wooden platform and abandoned camp in background, cinematic fantasy RPG wide shot" aspectRatio="16:9"/>

**Take:** ¡Gareth, vigila el sendero! ¡Megan, revisa el lado norte! ¡Rhys, comprueba que nadie se acerque! ¡Anita, quédate cerca de mí!

**Gareth:** Entendido.

**Ana:** ¡Estoy bien, Take! Un poco cansada, pero bien.

Durante unos minutos, el grupo permanece atento.

No aparecen nuevos enemigos a la vista. Tampoco escuchan una señal inequívoca de alarma.

**THE GAMER:** *«Perímetro inmediato sin amenazas identificadas. La zona exterior al alcance de observación sigue sin verificar».*

**Take:** ¡Perfecto! ¡R1 COMPLETO!

---

## 12:23 — ¡¡¡BOTÍN POR DISOLUCIÓN!!!

<AsyncImage query="fantasy RPG magical loot scene defeated goblin monster remains dissolving into blue glowing square particles leaving small green violet crystals and magical thread on mossy forest ground, mystical game loot effect cinematic wide" aspectRatio="16:9"/>

Take primero separa las armas y las pertenencias físicas que pueden examinarse.

Después dirige su habilidad hacia los tres cuerpos.

**Take:** ¡¡¡ACTIVAR BOTÍN POR DISOLUCIÓN I!!!

*¡FSSSSSHHH!*

El primer goblin desaparece en partículas azules.

Una pequeña piedra cristalina cae sobre el musgo.

**THE GAMER:** *«Conversión exitosa».*

El segundo cuerpo también comienza a iluminarse.

*¡CLIN!*

Un filamento de energía queda suspendido unos instantes antes de caer.

**THE GAMER:** *«Segunda conversión exitosa».*

Take señala al guardia corpulento.

**Take:** ¡¡¡Y AHORA DON GRUÑÓN III!!!

En Dragon Mode, una ventanilla celestial aparece sobre el antiguo trono del emperador.

**FUNCIONARIO IMPERIAL:** ¡Su solicitud de conversión ha sido recibida!

*¡PIP!*

**FUNCIONARIO IMPERIAL:** ¡¡¡DENEGADA POR EXCESO DE BARRO!!!

**Take:** ¡¡¡JAJAJAJAJA!!! ¡¡¡¿CÓMO QUE EXCESO DE BARRO, PAPIIII?!!!

La luz alrededor del tercer cuerpo se extingue.

**THE GAMER:** *«Conversión fallida. El cuerpo permanece. No se ha producido ningún drop dimensional».*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **RESULTADO — R1**
    <badge color="success">2/3 conversiones</badge>
  </row>
  | Recompensa | Cantidad |
  |---|---:|
  | Fragmento de Esencia Goblin C | +1 |
  | Hilo de Energía Condensada C | +1 |
  | Drop dimensional del guardia | Ninguno |
  | Conversiones exitosas | 2 |
  | Conversiones fallidas | 1 |
  <divider/>
  <row justify="between">
    **Botín por Disolución I**
    **49 % → 54 %**
  </row>
  <text color="secondary" size="xs">Resolución de las tres activaciones actuales. Ninguna conversión duplica objetos retirados previamente.</text>
</box>

**Take:** ¡¡¡54 %!!! ¡Vamos avanzando, papi!

**THE GAMER:** *«Los nuevos materiales pueden estudiarse mediante Alquimia, Encantamiento o Tasación. Todavía no constituyen recetas automáticamente disponibles».*

### Recuperación física

| Objeto | Resultado |
|---|---|
| Lanza corta | Recuperada, calidad baja |
| Hoja oxidada | Recuperada, calidad baja |
| Arma corta del guardia | Recuperada, pendiente de limpieza |
| Escudo ligero | Recuperado, presenta daños |
| Cuero y correas | Material deteriorado, por clasificar |
| Pertenencias de posible origen ajeno | Separadas para identificación del gremio |

Take guarda el material recuperado en INVENTORY IV, agrupando únicamente objetos compatibles y conservando separados los posibles bienes robados.

**THE GAMER:** *«No se detecta un objeto raro en este lote. Ningún núcleo legendario ha aparecido de forma espontánea».*

**Take:** ¡Bueno! ¡No todo puede ser legendario!

---

## 12:31 — ¡Liquidación de EXP!

La interfaz de Take cambia a un panel de resultados.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="trophy" color="success" size="xl"/>
    **RECOMPENSAS DEL ENCUENTRO**
  </row>
  | Enemigo | EXP para Take |
  |---|---:|
  | Goblin explorador · hoja | +55 |
  | Goblin explorador · lanza | +55 |
  | Goblin guardia E+ | +90 |
  | **Total del combate** | **+200** |
  <divider/>
  <row justify="between">
    <text>EXP anterior</text>
    **1.148**
  </row>
  <row justify="between">
    <text>EXP actual</text>
    **1.348 / 4.700**
  </row>
  <caption>Valores adjudicados al encuentro actual. No se aplica un segundo multiplicador ×3 ni se vuelve a pagar EXP de misiones anteriores.</caption>
</box>

**THE GAMER:** *«Gamer's Party Growth I: los cuatro compañeros participaron y permanecieron dentro del alcance elegible. Bonificación compartida de 40 %».*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **EXP DE PARTY POR PROXIMIDAD**

  | Compañero | EXP compartida |
  |---|---:|
  | Gareth | +80 |
  | Megan | +80 |
  | Rhys | +80 |
  | Ana | +80 |

  <text color="secondary" size="xs">Estas bonificaciones no reducen los 200 EXP obtenidos por Take. La experiencia individual adicional de los compañeros y sus umbrales para subir de nivel permanecen sujetos a sus fichas; no se declara ningún ascenso sin comprobarlos.</text>
</box>

Ana abre los ojos con sorpresa.

**Ana:** ¡Take! ¡Siento que ahora comprendo mejor cómo reaccionar cuando un enemigo se mueve!

**Take:** ¡¡¡ESO, ANITA!!! ¡Y apenas fue tu primer combate con nosotros!

**Gareth:** Lo más importante es que ninguno cayó herido.

**Megan:** Aunque deberíamos revisar cuánto maná nos queda antes de continuar.

**Take:** ¡Totalmente de acuerdo!

---

## 12:38 — Revisión de la PARTY

Los compañeros descansan brevemente junto a una zona protegida.

Take les pregunta por su estado, uno por uno.

Gareth no presenta heridas importantes; su escudo ha recibido varios impactos. Megan y Rhys se encuentran cansados tras las canalizaciones. Ana está especialmente fatigada por mantener la esfera.

**Take:** Anita, ¿podrías repetir tu técnica ahora mismo?

**Ana:** Podría crear una esfera pequeña... pero no quiero intentar otra contención tan exigente todavía.

**Take:** ¡Respuesta correcta! No necesitamos demostrar nada quedándonos sin fuerzas.

**THE GAMER:** *«Esfera de Contención Acuática I: desbloqueada. Primer combate superado. Nuevas aplicaciones deberán entrenarse sin asumir dominio completo».*

<box border radius="lg" padding={3} gap={2}>
  **ESTADO DE LAS HABILIDADES**

  | Habilidad | Estado |
  |---|---|
  | Botín por Disolución I | 54 % |
  | Maestro III | 26 % confirmado |
  | Bestiario Goblin | A, nuevos encuentros registrados |
  | Ana · Contención Acuática I | Desbloqueada |
  | Ana · Circulación de Contención | Aplicación parcial |
  | Gamer's Party Growth I | Activada en combate |
  | Enlace Táctico I | Disponible |

  <text color="secondary" size="xs">La EXP de combate está liquidada. Los MP individuales de los aliados y el coste definitivo de Estocada Cometa siguen pendientes de conciliación. No se asume recuperación total de MP.</text>
</box>

---

## 12:47 — ¡El puesto de vigilancia!

<AsyncImage query="abandoned crude goblin watchpost in dark Carpathian forest, crooked wood platform small cold fire pit scattered crude supplies mossy logs, hidden narrow trail leading east into deep fog, cinematic mystery dark fantasy wide shot" aspectRatio="16:9"/>

El grupo se aproxima a la plataforma.

Take va primero, utilizando Observe VI para comprobar accesos y alteraciones del terreno.

Gareth mantiene el escudo preparado.

Megan observa los árboles cercanos, mientras Rhys vigila las rutas de salida. Ana permanece protegida en el centro de la formación.

La estructura parece utilizada con frecuencia.

Hay restos de una fogata apagada, recipientes deteriorados y un pequeño montón de ramas que oculta varios objetos.

**Gareth:** Esto no parece un asentamiento permanente.

**Rhys:** Más bien un lugar de descanso y vigilancia.

**Megan:** Y el sendero hacia el este parece continuar bastante más allá.

Take examina las marcas del terreno.

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  **F5 — INSPECCIÓN DEL PUESTO**

  | Elemento | Resultado |
  |---|---|
  | Plataforma | Puesto de observación improvisado |
  | Fogata | Uso anterior confirmado |
  | Huellas | Tránsito repetido |
  | Indicios de ocupación permanente | Insuficientes |
  | Ruta hacia el este | Continúa fuera del área examinada |
  | Otros goblins presentes | Ninguno identificado en el puesto inmediato |
  | Posibles refuerzos | No descartados |

  **Conclusión:** el puesto podría funcionar como estación de vigilancia de una agrupación mayor. Todavía no se confirma dónde se encuentra dicha agrupación.
</box>

Take se incorpora.

**Take:** ¡Papi, esto confirma que debemos investigar más! Si esos tres eran exploradores, podrían existir otros grupos.

**THE GAMER:** *«Hipótesis razonable. No confundas una posibilidad con un hecho confirmado».*

**Take:** ¡Lo sé! ¡Por eso iremos con cuidado!

---

## 12:55 — ¡Una señal entre los árboles!

Justo cuando Gareth comienza a revisar la salida oriental, un sonido lejano llega desde el bosque.

*¡TOC... TOC... TOC!*

Tres golpes espaciados.

Después, silencio.

Megan levanta una mano.

**Megan:** Eso no sonaba como un animal.

**Rhys:** Podría ser madera golpeando contra otra estructura.

Ana mira hacia el este.

**Ana:** ¿Creen que alguien nos haya escuchado?

Take vuelve a activar Observe VI.

La interfaz no identifica ningún enemigo nuevo dentro de su campo de percepción.

**THE GAMER:** *«Origen del sonido desconocido. Puede indicar actividad adicional, pero no hay confirmación de alarma ni de refuerzos».*

En Dragon Mode, una campana gigantesca aparece flotando sobre el bosque.

Un escribano esquelético despliega un pergamino.

**¡¡¡AVISO DEL MINISTERIO IMPERIAL DEL BARRO!!!**

**¡¡¡EL EMPERADOR NO SE PRESENTÓ A TRABAJAR!!!**

**Take:** ¡¡¡JAJAJAJAJA!!! ¡¡¡PAPI, NO PUEDE SER!!!

**THE GAMER:** *«Los sonidos reales siguen sin identificar. Concéntrate».*

**Take:** ¡¡¡SÍ, SEÑOR!!!

---

## Estado de partida — 16 de Solalto, 12:55

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [{n:"HP",v:"521/521"},{n:"MP confirmado anterior",v:"424/436"},{n:"EXP",v:"1.348/4.700"},{n:"Puntos libres",v:"2"},{n:"Sellos gacha",v:"14"},{n:"Disolución I",v:"54 %"}] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Seguimiento | Estado |
  |---|---|
  | Contrato D | Activo |
  | Goblins derrotados | 3 |
  | Drops dimensionales | 2 |
  | Misión diaria fácil | Cobrada |
  | Misión diaria media | Reconocimiento en curso |
  | Misión diaria difícil | Pendiente |
  | Bestiario Goblin | A |
  | Ruta oriental | Sin explorar |
  | Posible alarma | Sin confirmar |

  <caption>El MP anterior no representa un saldo poscombate verificado. No se han inventado gastos o recuperaciones de maná para cerrar el balance.</caption>
</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Investigar los tres golpes!",d:"Usar Observe VI, Bestiario y percepción para averiguar de dónde provino el sonido sin abandonar la cobertura."},
    {n:"2",t:"¡Seguir la ruta hacia el este!",d:"Continuar el reconocimiento desde posiciones protegidas, con la PARTY reunida y Ana en una función de apoyo."},
    {n:"3",t:"¡Descansar y estudiar los drops!",d:"Recuperar fuerzas, examinar los materiales dimensionales con Tasación V y analizar qué aplicaciones alquímicas o de encantamiento podrían tener."},
    {n:"4",t:"¡Volver al gremio y reportar!",d:"Entregar el informe del puesto, registrar la eliminación de los tres goblins y consultar a Gwen por antecedentes de la ruta oriental."},
    {n:"5",t:"¡Operación Cazador Dimensional!",d:"Combinar observación del sonido, reconocimiento oriental y búsqueda de nuevas amenazas, con R1 preparado para futuros encuentros y una pausa si aparece un nuevo QTE."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 12:55. Conservar Botín por Disolución I al 54 %, EXP, inventario, PARTY y contrato D.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, esta vez recuperamos una habilidad que ya tenías desde el 11 de Solalto. El Cazador Dimensional vuelve a estar completo. Pero el bosque todavía guarda secretos».*

**Hora detenida: 12:55 del 16 de Solalto, Año 1.**

---

**User:**

1 2 3 ( sacar el carrito sanguchero...... y cocinar hamburguesas con flores que de percepcion ya tenemos  para poder almorzar y reponer energia)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 267 · ¡Hamburguesas, flores y un bosque lleno de secretos!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="success">Opciones 1 + 2 + 3 combinadas</badge>
</row>

<AsyncImage query="cinematic whimsical medieval fantasy forest campsite with compact wooden street food cart and iron griddle, young dark haired spear adventurer cooking wild boar burgers with edible flowers, four companions eating at rustic forest clearing, magical fantasy RPG atmosphere sunny afternoon" aspectRatio="16:9"/>

## 12:55 — ¡¡¡PAPI, ES HORA DE ALMORZAR!!!

Take escucha nuevamente el sonido lejano.

*¡TOC... TOC... TOC!*

Mira hacia el este.

Luego observa a Gareth, Megan, Rhys y Ana.

**Take:** ¡Equipo! Vamos a hacer tres cosas: investigar esos golpes, reconocer la ruta oriental y después almorzar.

**Gareth:** Me parece bien.

**Take:** ¡Y NO CUALQUIER ALMUERZO!

**Ana:** ¡Ay, no! Ya sé esa cara.

**Take:** ¡¡¡HAMBURGUESAS DE JABALÍ CON FLORES MÁGICAS!!!

**Megan:** ¿Flores... dentro de una hamburguesa?

**Take:** ¡Exactamente! ¡Cocina de aventureros de alto nivel!

**THE GAMER:** *«Antes de empezar, una aclaración culinaria».*

Una ventana aparece ante Take.

<box border radius="lg" padding={3} gap={2}>
  **RECETARIO RECUPERADO**

  | Preparación o ingrediente | Efecto comprobado |
  |---|---|
  | Hamburguesa floral de jabalí | +1 Vigor temporal · 30 min |
  | Flor Claridad de Ribera C-01 | +1 PER · 5 min |
  | Campanilla azul de ribera | +1 AGI · 3 min |
  | Nueva Campanilla de Rocío | Sin efecto confirmado |

  <text color="secondary" size="sm">La muestra C-01 que produjo Percepción fue consumida durante el experimento original. Las 19 flores del lote posterior también figuran como consumidas en el último corte. No deben reaparecer en el inventario.</text>
</box>

**Take (pensando):** *¡Pero podemos volver a conseguir flores que otorguen Percepción!*

**THE GAMER:** *«Exactamente. Y probar si ese efecto puede transferirse a una hamburguesa. Esa investigación sigue abierta».*

**Take:** ¡¡¡PUES HOY ALMORZAMOS Y HACEMOS CIENCIA, PAPIIII!!!

---

## 13:02 — ¡El misterioso sonido!

<AsyncImage query="mysterious ancient dark fantasy Carpathian forest, narrow hidden trail with mossy trees, fallen wooden signal board suspended from old rope near abandoned charcoal burner shelter, afternoon forest light cinematic wide landscape" aspectRatio="16:9"/>

Antes de instalar el carrito, Take dirige al grupo hacia una posición lateral desde la que se observa el inicio del sendero oriental.

Activa Observe VI, Tasación V y la macro de reconocimiento.

Gareth protege la retaguardia. Megan escucha las corrientes de aire, Rhys examina las posibles rutas de salida y Ana estudia las marcas húmedas del suelo.

El sonido se repite.

*¡TOC... TOC!*

Take descubre un trozo de madera suspendido de una cuerda desgastada, junto a un viejo cobertizo de carboneros.

El viento lo hace chocar contra un tronco.

**Rhys:** Eso podría explicar los golpes.

**Megan:** Pero no sabemos si fue el mismo sonido que escuchamos antes.

**Take:** ¡Exactamente! ¡No vamos a declarar resuelto algo que no hemos comprobado!

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **F1 + F5 — INVESTIGACIÓN DEL SONIDO**

  | Indicio | Resultado |
  |---|---|
  | Madera golpeando | Fuente física identificada |
  | Coincidencia con sonido anterior | Probable, no definitiva |
  | Actividad goblin inmediata | No detectada |
  | Riesgo de alarma | No descartado |
</box>

---

## 13:18 — ¡La ruta oriental!

El grupo avanza lentamente por el margen del sendero.

Take comprueba que algunas huellas pequeñas continúan hacia una zona más boscosa.

A cierta distancia encuentran restos de cuerda, cenizas antiguas y marcas sobre varios troncos.

**Gareth:** Parece una ruta utilizada con frecuencia.

**Rhys:** Pero el terreno comienza a descender. Si seguimos, perderemos visibilidad.

**Ana:** Además, necesitamos descansar antes de otro combate.

Take observa el mapa mental que ha construido durante el reconocimiento.

**THE GAMER:** *«Se ha identificado continuidad de la ruta oriental. El reconocimiento completo requiere explorar más allá de esta posición».*

**Take:** ¡Bien! Ya tenemos un nuevo dato. Pero primero almorzaremos.

Megan suspira aliviada.

---

## 13:35 — ¡¡¡DESPLEGAR CARRITO SANGUCHERO!!!

<AsyncImage query="fantasy isekai magical inventory summoning a compact modular medieval street food wooden burger cart with iron griddle appearing in glowing blue particles in forest camp clearing, amazed adventurers watching, anime RPG cinematic illustration wide" aspectRatio="16:9"/>

Take identifica un claro apartado del sendero principal, fuera del campo inmediato de observación del puesto goblin.

**Take:** ¡¡¡INVENTORY IV!!! ¡¡¡EXTRAER CARRITO SANGUCHERO MODULAR!!!

*¡FUUUUUUUSH!*

Un conjunto de piezas aparece sobre el suelo.

Gareth observa las ruedas, el armazón y la plancha.

**Gareth:** ¿De verdad llevas todo eso contigo?

**Take:** ¡¡¡ES MI NEGOCIO PORTÁTIL!!!

**Ana:** ¡JAJAJAJA!

**THE GAMER:** *«Carrito Sanguchero Modular y Plancha Arcana I recuperados del inventario. Montaje pendiente».*

Take monta el carro con ayuda voluntaria de sus compañeros.

Pero antes de cocinar, revisa el material disponible.

**THE GAMER:** *«Atención: la carne histórica de jabalí tiene un último saldo documental de 48 kg, pero su existencia física actual no está completamente conciliada. Los 12 kg de Cernova siguen pendientes de inspección. No debes cocinar ni descontar automáticamente ninguno de esos lotes».*

**Take:** *¡Papi, quiero hamburguesas, no una auditoría de almacén!*

**THE GAMER:** *«Y yo prefiero que tu hamburguesa no esté hecha de carne imaginaria».*

**Take:** ¡¡¡JAJAJAJAJA!!! ¡¡¡BIEN JUGADO!!!

Take inspecciona las reservas de cocina conservadas en INVENTORY.

Puede preparar un almuerzo con raciones seguras ya disponibles, pero para elaborar las hamburguesas de jabalí debe verificar primero la carne apta.

Mientras tanto, Ana examina las nuevas flores recolectadas esa mañana.

**Ana:** Take, estas campanillas violetas se parecen un poco a las flores que investigamos antes.

**Take:** ¡¡¡PERCEPCIÓN, ALLÁ VAMOS!!!

**THE GAMER:** *«Parecidas no significa equivalentes. Las cuatro Campanillas de Rocío siguen sin tener una propiedad alimentaria identificada».*

**Take:** ¡Entonces primero estudiamos, después cocinamos!

---

## 13:45 — ¡El minijuego del chef alquimista!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **O1 + F4 — COCINA Y BOTÁNICA**
    <badge color="warning">Preparación en curso</badge>
  </row>
  **Objetivos del almuerzo**

  - Comprobar qué carne de jabalí puede utilizarse realmente.
  - Seleccionar ingredientes alimentarios ya conocidos y seguros.
  - Comparar las nuevas flores con los registros históricos de Claridad de Ribera.
  - Preparar hamburguesas si existen ingredientes suficientes.
  - Evaluar un posible buff de Percepción sin darlo por conseguido antes del ensayo.

  <divider/>
  **Recursos actuales relevantes**

  | Recurso | Estado |
  |---|---|
  | Carrito sanguchero | Desplegado |
  | Plancha Arcana I | Disponible |
  | Carne histórica de jabalí | Existencia actual por comprobar |
  | Carne nueva de Cernova | 12 kg pendientes de inspección |
  | Campanilla de Rocío | 4 muestras |
  | Hierba de Veta Plateada | 3 muestras |
  | Bayas de Ámbar Silvestre | 5 muestras, no degustadas |
  | Liquen de Piedra Azulada | 2 muestras |
  | Raciones de supervivencia | Disponibles, conteo fino pendiente |

  <caption>No se han consumido ingredientes, concedido buffs ni restaurado HP o MP todavía.</caption>
</box>

En Dragon Mode, el carrito se transforma en un gigantesco restaurante flotante.

¡Una hamburguesa de veinte metros aparece sobre una bandeja dorada!

**NARRADOR CELESTIAL:**

**¡¡¡EL CHEF DE LOS MIL SABORES HA DESPERTADO!!!**

**¡¡¡TAKE, EMPERADOR DEL PAN CON CARNE Y PROFETA DE LA MAYONESA!!!**

**Take:** ¡¡¡JAJAJAJAJA!!! ¡¡¡PAPI, POR FIN UN TÍTULO DIGNO!!!

**THE GAMER:** *«La mayonesa no está confirmada en tu inventario».*

**Take:** ¡¡¡NO ARRUINES MI MOMENTO!!!

---

## 13:50 — QTE culinario

Ana coloca cuidadosamente las muestras botánicas sobre una bandeja de análisis.

Gareth revisa el montaje del carrito y Rhys mantiene una pequeña referencia luminosa para facilitar la inspección. Megan vigila el bosque.

**Ana:** Take, ¿vamos a cocinar ya?

**Take:** ¡Primero veremos qué ingredientes tenemos realmente! ¡Después intentaremos hacer la mejor hamburguesa del continente!

**THE GAMER:** *«QTE de preparación disponible. Recuerda que el buff de Percepción deberá demostrarse mediante una receta real».*

## ¿Cómo hacemos nuestro almuerzo?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Hamburguesas clásicas de jabalí!",d:"Inspeccionar primero la carne histórica. Si está disponible y es apta, cocinar cinco porciones con ingredientes conocidos."},
    {n:"2",t:"¡Buscar la flor de Percepción!",d:"Identificar plantas compatibles con Claridad de Ribera mediante Observe, Tasación y estudio botánico, sin ingerir muestras dudosas."},
    {n:"3",t:"¡Hamburguesa floral experimental!",d:"Combinar un lote de carne verificado con flores comestibles identificadas y comprobar si el buff de Percepción sobrevive a la cocción."},
    {n:"4",t:"¡Minijuego de cocina con Anita!",d:"Utilizar Maestro III, Cocina y Estudiar Asistido para enseñar preparación de alimentos, control de temperatura y evaluación de ingredientes."},
    {n:"5",t:"¡ALMUERZO INTEGRAL DEL CHEF DIMENSIONAL!",d:"Combinar inspección, búsqueda de ingredientes, minijuego de cocina y estudio con Ana; preparar primero comida segura y comprobar posibles buffs antes de regresar al reconocimiento."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 13:50, con carrito sanguchero, Cocina, Paladar Alquímico, ingredientes reales y QTE. Respetar stock y buffs verificados.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ESTADO — 16 DE SOLALTO, 13:50**

  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 37 |
  | HP | 521/521 |
  | EXP | 1.348/4.700 |
  | MP poscombate | Conciliación pendiente |
  | Botín por Disolución I | 54 % |
  | Paladar Alquímico III | 40 % |
  | Nuevas muestras | 14 |
  | Contrato D | Activo |
  | Ruta oriental | Parcialmente reconocida |
  | Almuerzo | Preparación iniciada |

  <text color="secondary" size="xs">La misión media de reconocimiento sigue en curso. No se cobra otra recompensa mientras no se complete su objetivo.</text>
</box>

**THE GAMER:** *«Take, ya hemos comprobado la ruta y encontrado una posible explicación para los golpes. Ahora toca comer y recuperar fuerzas. Y si conseguimos reproducir Claridad de Ribera en una hamburguesa, será un avance para tu cocina alquímica».*

**Hora detenida: 13:50 del 16 de Solalto, Año 1.**

---

**User:**

2 3 y 4 combinados, es hora de ver si con estas flores se puede crear mejores recetas, de momento solo hamburgeusas.....

---

**Assistant:**

# THE GAMER — TAKE

Capítulo 268 · ¡El chef del bosque y la hamburguesa de los mil sentidos!

(16 de Solalto · Año 1) (13:50 · QTE culinario) (Opciones 2 + 3 + 4 combinadas)

## 13:50 — ¡Hoy se cocina con ciencia!

Take se coloca frente al carrito sanguchero modular, con la plancha lista y las muestras botánicas alineadas sobre una tabla improvisada.

Ana se sienta a su lado con sus apuntes. Megan vigila el bosque. Gareth revisa que el claro siga seguro. Rhys mantiene una pequeña luz estable para facilitar la inspección de ingredientes.

**Take:** ¡Muy bien, equipo! Hoy no solo almorzamos. ¡Hoy investigamos si estas flores sirven para crear mejores recetas!

**Ana:** ¿Y si salen horribles?

**Take:** ¡Entonces habremos aprendido algo valioso!

**THE GAMER:** *«Criterio aceptado.»*

*«QTE culinario-comparativo activado: análisis, validación de ingredientes, preparación control y receta experimental.»*

---

## 13:52 — Revisión real de ingredientes

Antes de tocar la plancha, Take abre INVENTORY IV y verifica lo imprescindible.

### Inspección de carne de jabalí — lote Cernova
Take revisa el lote de **12 kg** pendientes de inspección.

**THE GAMER:** *«Confirmación: el lote de Cernova se mantiene en estasis de INVENTORY y no presenta deterioro. Apto para consumo y cocina.»*

**Take:** ¡¡¡SÍIIII, PAPIIII!!!

### Resultado de conciliación inmediata

| Ingrediente | Estado |
|---|---|
| Carne de jabalí de Cernova | **12 kg confirmados como aptos** |
| Uso previsto inmediato | **1 kg** |
| Saldo posterior estimado | **11 kg aptos** |
| Campanilla de Rocío | 4 muestras |
| Hierba de Veta Plateada | 3 tallos |
| Bayas de Ámbar Silvestre | 5, sin probar |
| Liquen de Piedra Azulada | 2 porciones, no culinarias por ahora |

**THE GAMER:** *«No se usarán bayas ni liquen en la receta actual. Sus efectos siguen sin identificar.»*

**Take:** Perfecto. ¡Solo hamburguesas por ahora!

---

## 13:58 — Paladar Alquímico III y análisis de flores

Take separa los ingredientes en tres grupos: carne base, Campanilla de Rocío y Hierba de Veta Plateada.

Ana anota cada observación.

Take huele, toca, corta una pequeña porción y observa cómo reaccionan las flores al calor suave de la plancha apagada.

*¡TIN!*

**PALADAR ALQUÍMICO III + T1 + F4**

### Análisis preliminar

**Campanilla de Rocío**
- Aroma fresco y limpio
- Reacciona bien al calor suave
- Parece integrarse mejor **infusionada en la grasa** que cruda
- Posible afinidad con atención y enfoque sensorial

**Hierba de Veta Plateada**
- Aroma más seco y herbal
- Sabor inicial algo amargo
- Probable utilidad como corrector o estabilizador, pero no como ingrediente principal
- Riesgo de arruinar el perfil si se usa en exceso

**Take:** ¡Anita, ya tenemos una pista! La campanilla quiere cocinarse con la grasa del jabalí.

**Ana:** ¿Y la hierba plateada?

**Take:** Esa me huele a ingrediente de apoyo, no de protagonista.

**THE GAMER:** *«Conclusión compatible.»*

---

## 14:05 — ¡Dragon Mode culinario!

La realidad se deforma.

¡El carrito sanguchero se convierte en un restaurante volador de cinco pisos!

¡La plancha se transforma en un altar sagrado de hierro negro!

¡Miles de cucharones dorados giran en el aire mientras un coro invisible canta con emoción desmedida!

Y entonces aparece Take con sombrero de chef de dos metros.

# ¡¡¡TAKE, EL EMPERADOR DEL PAN Y LA CARNE!!!

Señor del Volteo Perfecto · Profeta de la Plancha Ardiente · Tirano de la Cebolla Invisible

**Take:** ¡¡¡JAJAJAJAJAJA!!! ¡Así sí se cocina!

**THE GAMER:** *«No se ha confirmado cebolla en el inventario.»*

**Take:** ¡¡¡YA EMPEZAMOS!!!

Ana aparece sentada sobre un trono de porcelana azul.

# ¡¡¡ANITA, LA CRONISTA DEL SABOR PROFUNDO!!!

Guardiana de las Salsas que Aún No Existen · Princesa del Recetario Experimental

**Ana:** ¡¡¡ME GUSTA MÁS ESTE TÍTULO!!!

---

## 14:08 — Preparación de la prueba

Take decide no desperdiciar demasiados materiales.

### Lote de prueba
Con **1 kg de carne de jabalí**, prepara **5 hamburguesas**.

### Diseño experimental

| Hamburguesa | Tipo |
|---|---|
| 1 | Control base de jabalí |
| 2 | Jabalí + Campanilla de Rocío |
| 3 | Jabalí + Campanilla de Rocío |
| 4 | Jabalí + Campanilla de Rocío |
| 5 | Jabalí + Campanilla de Rocío + Hierba de Veta Plateada |

### Consumos del experimento

| Ingrediente | Cantidad consumida |
|---|---|
| Carne de jabalí | 1 kg |
| Campanilla de Rocío | 2 flores |
| Hierba de Veta Plateada | 1 tallo |
| Pan/ración base del carrito | usado, detalle fino no conciliado |

### Saldos de muestras tras la prueba

| Material | Saldo |
|---|---|
| Campanilla de Rocío | 2 |
| Hierba de Veta Plateada | 2 |
| Bayas de Ámbar Silvestre | 5 |
| Liquen de Piedra Azulada | 2 |
| Carne de jabalí de Cernova | 11 kg aptos |

---

## 14:15 — QTE de cocina

Take pone la plancha al punto justo. La grasa del jabalí chisporrotea. Desmenuza pétalos de Campanilla de Rocío sobre tres porciones y deja que el aroma se mezcle con el vapor.

La quinta hamburguesa recibe una dosis mínima de Hierba de Veta Plateada.

**Take:** ¡Rhys, luz estable!  
**Rhys:** Ya está.  
**Take:** ¡Megan, vigila el viento!  
**Megan:** No dejaré que se enfríen.  
**Take:** ¡Gareth, no te las comas antes de tiempo!  
**Gareth:** No prometo nada.  
**Ana:** ¡JAJAJA!

*¡TIN!*

**QTE CULINARIO — Resolución**
- Punto de cocción: éxito
- Integración floral: éxito
- Equilibrio del experimento: éxito
- Riesgo de arruinar el lote: evitado

**COCINA II**  
Progreso confirmado.

---

## 14:22 — La cata del equipo

Take reparte las hamburguesas.

La primera, control base, va para Gareth.  
Las tres de Campanilla de Rocío se reparten entre Take, Megan y Rhys.  
La experimental con Veta Plateada la prueba Ana junto a Take en porción pequeña.

### Resultado de degustación

**Hamburguesa base de jabalí**
- Sabor sólido
- Nutritiva
- Mantiene el efecto conocido de vigor culinario

**Hamburguesa con Campanilla de Rocío**
- Aroma más limpio
- Sensación de mayor claridad sensorial
- Mejor balance general
- Reacción positiva confirmada en varios catadores

**Hamburguesa con Veta Plateada**
- No es mala
- Pero deja un amargor leve
- El efecto no mejora el resultado principal
- Requiere refinamiento antes de aprobarse como receta final

Ana termina de masticar y abre los ojos.

**Ana:** ¡Take! ¡Escucho mejor el bosque!

Megan levanta la cabeza.

**Megan:** Yo también. El aire parece más... legible.

Rhys entrecierra los ojos hacia el sendero.

**Rhys:** Mis referencias visuales se sienten más nítidas.

**Take:** ¡¡¡SABÍA QUE LA CAMPANILLA TENÍA ALGO!!!

*¡TIN!*

---

## ¡Nueva receta descubierta!

# Hamburguesa de Jabalí con Campanilla de Rocío I

Receta culinaria experimental validada

### Efectos confirmados
- **+1 Vigor temporal** · 30 min
- **+1 Percepción temporal** · 10 min

### Condición
La Campanilla de Rocío funciona mejor **infusionada en la grasa del jabalí** y en dosis moderada.

### Resultado de la Veta Plateada
- No mejora esta receta en su estado actual
- Se registra como ingrediente potencial para pruebas futuras

**THE GAMER:** *«Receta aprobada. Se considera mejora real respecto a la hamburguesa floral base al incorporar un efecto adicional confirmado de percepción.»*

**Take:** ¡¡¡PAPIIII, HEMOS SUBIDO DE NIVEL COMO CHEFS!!!

---

## 14:28 — Recuperación y energía

El equipo termina de almorzar.

No hay una restauración total automática de HP/MP, pero todos sienten una recuperación clara del desgaste físico y mental de la mañana.

**THE GAMER:** *«Energía de marcha recuperada. Fatiga reducida. Buff culinario activo en los consumidores de la receta validada.»*

### Buffs activos

| Personaje | Buff |
|---|---|
| Take | +1 Vigor 30 min · +1 PER 10 min |
| Megan | +1 Vigor 30 min · +1 PER 10 min |
| Rhys | +1 Vigor 30 min · +1 PER 10 min |
| Gareth | +1 Vigor 30 min |
| Ana | porción mixta; vigor leve y percepción no consolidada plenamente |

**Nota:** Ana probó la receta experimental con Veta Plateada en una porción pequeña; no se registra como versión estándar del buff hasta una validación futura.

---

## 14:30 — Recompensa de reconocimiento

Take mira el mapa improvisado, el puesto inspeccionado, la ruta oriental parcialmente reconocida y el hecho de que el grupo ha completado el reconocimiento operativo sin bajas.

*¡TIN!*

**MISIÓN DIARIA MEDIA COMPLETADA**

**Completar un reconocimiento sin bajas del grupo**

### Recompensa
**+480 EXP**

### EXP de Take
- EXP anterior: **1.348**
- EXP actual: **1.828 / 4.700**

**Take:** ¡¡¡OTRA MÁS!!!

**THE GAMER:** *«Recompensa cobrada una sola vez.»*

---

## 14:33 — Registro final del almuerzo experimental

### Cocina / botánica

| Registro | Resultado |
|---|---|
| Receta nueva | Hamburguesa de Jabalí con Campanilla de Rocío I |
| Buff validado | +1 PER 10 min |
| Buff base mantenido | +1 Vigor 30 min |
| Veta Plateada | ingrediente prometedor, no consolidado |
| Carne Cernova | inspeccionada y validada |

### Progresión

| Habilidad | Estado |
|---|---|
| Cocina II | Progreso confirmado |
| Paladar Alquímico III | Entrenamiento práctico confirmado |
| Botánica de campo | Nuevas observaciones registradas |

---

## Estado — 16 de Solalto, 14:33

| Parámetro | Estado |
|---|---|
| Take | Nivel 37 |
| EXP | 1.828 / 4.700 |
| HP | 521/521 |
| MP exacto | conciliación fina pendiente |
| Contrato D | Activo |
| Goblins derrotados | 3 |
| Drops dimensionales | 2 |
| Esfera de Contención Acuática I | Desbloqueada en Ana |
| Buff de percepción | Activo en Take, Megan y Rhys |
| Ruta oriental | Parcialmente reconocida |

El bosque permanece relativamente tranquilo, pero el sendero oriental sigue abierto y lleno de incógnitas.

## ¿Qué hacemos ahora?

**THE GAMER:** *«Take, ya almorzaron, recuperaron fuerzas y además descubrieron una receta mejorada. El momento es ideal para decidir si continúan la exploración, se repliegan o preparan una segunda emboscada.»*

**Hora detenida: 14:33 del 16 de Solalto, Año 1.**

---

**User:**

vamos a continuar la caceria de goblins

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 269 · ¡La cacería continúa! Sombras en el Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge>14:33 · Bosque de los Carboneros</badge>
  <badge color="warning">Contrato D activo</badge>
</row>

<AsyncImage query="cinematic dark fantasy forest adventure five young medieval fantasy adventurers stealthily scouting among giant ancient tree branches above misty ravine, spear warrior leading, armored shield fighter, wind mage, light mage and young water mage, mysterious wooded gorge with distant smoke, immersive RPG landscape 16:9" aspectRatio="16:9"/>

## 14:33 — ¡Equipo, volvemos a la cacería!

Take guarda los utensilios, limpia la plancha y desmonta el carrito sanguchero.

*¡FUUUSH!*

**THE GAMER:** *«Carrito Sanguchero Modular guardado en INVENTORY IV. Sin materiales de cocina abandonados».*

**Take:** ¡Bueno, equipo! ¡Se acabó el almuerzo! ¡Volvemos a cazar goblins!

**Gareth:** ¿Otra vez por los árboles?

**Take:** ¡Claro! ¡No vamos a perder la ventaja de altura!

**Megan:** Podemos aprovechar el tiempo que queda del efecto de las hamburguesas.

**Rhys:** Entonces deberíamos utilizarlo para identificar posibles peligros antes de que desaparezca.

Ana termina de guardar sus apuntes.

**Ana:** ¡Y esta vez quiero utilizar mejor mi Esfera de Contención!

Take le sonríe.

**Take:** ¡Eso, Anita! Pero recuerda que no necesitas mantenerla hasta agotarte. La usaremos en el momento adecuado.

**THE GAMER:** *«Recuerda que la duración del efecto de Percepción es limitada. Un alimento no sustituye Observe VI ni la vigilancia del equipo».*

---

## 14:42 — Regreso a las copas de los árboles

El equipo vuelve a desplazarse hacia el sendero oriental.

Take encabeza el recorrido utilizando Salto Impulsado I.

Megan se apoya en corrientes controladas de viento. Rhys marca discretamente puntos de apoyo. Gareth asciende por los troncos más sólidos y Ana utiliza ramas bajas, conservando una ruta segura de retirada.

**Take (pensando):** *Papi, activamos nuestras macros de reconocimiento, recolección y Bestiario. Quiero detectar enemigos, trampas y plantas interesantes.*

**THE GAMER:**

*«F1 + F4 + F5 disponibles. Observe VI activo. P1 preparado, pero Enlace Táctico requiere su activación y consumo correspondiente».*

La luz de la tarde penetra entre las hojas.

A medida que avanzan, el bosque se vuelve más húmedo.

Las raíces atraviesan el suelo y la pendiente comienza a aumentar.

**Rhys:** Estamos descendiendo hacia una quebrada.

**Gareth:** Y el sendero parece estrecharse.

**Megan:** Hay una corriente de aire frío que viene desde abajo.

**Take:** ¡Entonces nos acercamos a un terreno interesante!

---

## 14:55 — ¡Una pista importante!

<AsyncImage query="dark fantasy woodland ravine with mossy rocks shallow stream, crude goblin footprints and snapped twigs on muddy trail, makeshift wooden stakes partially hidden in vegetation, afternoon filtered light mysterious cinematic 16:9" aspectRatio="16:9"/>

Take se detiene sobre una rama robusta.

Desde allí distingue pequeñas alteraciones en el terreno.

Un tramo de barro parece haber sido pisado repetidamente. Varias ramas están dobladas y hay restos de cuerda entre dos arbustos.

**Take:** ¡Alto!

Los cuatro compañeros se detienen.

**THE GAMER:** *«Alteración artificial del terreno detectada».*

Take examina las marcas mediante Observe VI.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **F1 + F5 — INSPECCIÓN**
    <badge color="warning">Precaución</badge>
  </row>
  | Elemento | Evaluación |
  |---|---|
  | Huellas pequeñas | Compatibles con goblins |
  | Tránsito | Repetido |
  | Cuerda entre arbustos | Posible mecanismo rudimentario |
  | Estacas de madera | Parcialmente ocultas |
  | Ruta de retirada | Requiere verificación |
  | Enemigos visibles | Ninguno |

  <text color="secondary" size="xs">La presencia de un mecanismo no confirma por sí sola quién lo instaló ni que siga funcionando.</text>
</box>

**Gareth:** Eso parece una trampa.

**Take:** Podría serlo. Nadie baja todavía.

**Ana:** ¿Podemos descubrir cómo funciona sin tocarla?

**Take:** ¡Esa es la idea, Anita!

---

## 15:03 — La quebrada del Fresno Oscuro

El grupo continúa por una ruta elevada, evitando el sector sospechoso.

Desde un promontorio natural, Take consigue observar parte de la quebrada.

<AsyncImage query="wide cinematic dark fantasy hidden goblin encampment in wooded ravine, crude wooden huts and watch platforms, cooking smoke rising under dense pine canopy, several small goblin silhouettes walking near shallow stream, seen from distant high cliff through foliage, moody atmospheric fantasy game scene 16:9" aspectRatio="16:9"/>

Hay humo entre los árboles.

Más abajo se distinguen estructuras de madera y lona.

A cierta distancia, varias figuras pequeñas se mueven entre ellas.

Take contiene la respiración.

**Take (pensando):** *Papi... ¡creo que encontramos algo grande!*

**THE GAMER:** *«Concentración de actividad humanoide detectada. Observe VI intenta identificar objetivos visibles».*

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **DRAGON MODE — RECONOCIMIENTO**
    <badge color="warning">Nuevo sector</badge>
  </row>
  **Posible campamento goblin de Fresno Oscuro**

  | Elemento | Observación |
  |---|---|
  | Estructuras | Varias, construcción rudimentaria |
  | Fogatas | Al menos una activa |
  | Figuras pequeñas | Múltiples |
  | Goblins identificables | 4 visibles |
  | Otras figuras | Parcialmente ocultas |
  | Entradas y salidas | Sin determinar |
  | Trampas próximas | Posibles |
  | Total de enemigos | Desconocido |
  | Liderazgo | Sin identificar |

  <text color="secondary" size="xs">No se ha confirmado todavía que todas las estructuras pertenezcan a una misma agrupación ni cuántos ocupantes permanecen fuera de la vista.</text>
</box>

**Rhys (susurrando):** Son más que los tres que encontramos antes.

**Gareth:** Si hay otros dentro de esas construcciones, podrían superarnos en número.

**Megan:** Y el viento está llevando el humo hacia nuestra posición.

**Ana:** ¿Eso significa que también podrían olernos?

**Take:** Significa que tenemos que pensar antes de actuar.

---

## 15:08 — ¡El regreso del emperador del barro!

De pronto, ante los ojos de Take, el bosque vuelve a transformarse.

¡Un gigantesco telón rojo cae sobre la quebrada!

¡Las cabañas se convierten en un castillo de cartón!

¡Un dragón vestido de funcionario municipal aparece sobrevolando el cielo!

**NARRADOR CELESTIAL:**

**¡¡¡ATENCIÓN!!!**

**¡¡¡EL IMPERIO DEL BARRO PRESENTA SU SUCURSAL REGIONAL!!!**

¡UN CARTEL GIGANTESCO APARECE SOBRE EL CAMPAMENTO!

**¡¡¡MINISTERIO DE LOS GOBLINS QUE NO PAGAN IMPUESTOS!!!**

**Take (pensando):** *¡¡¡JAJAJAJAJA!!! ¡¡¡PAPI, NO PUEDE SER!!!*

**THE GAMER:** *«Representación teatral de Dragon Mode. No confirma la existencia de un jefe, reino ni organización administrativa goblin».*

**Take:** *¡Déjame disfrutar el espectáculo, papi!*

Ana observa a Take de reojo.

**Ana:** ¿Otra vez estás viendo algo raro?

**Take:** ¡¡¡EL MINISTERIO DEL BARRO, ANITA!!!

**Ana:** ¡¡¡JAJAJA!!! ¡¿QUÉ?!

Gareth baja la voz.

**Gareth:** ¡Silencio, los dos!

Take y Ana intentan contener la risa.

---

## 15:10 — ¿Emboscada o más reconocimiento?

Take examina las posiciones.

Desde el promontorio no tiene un ángulo claro para atacar sin exponerse. Además, desconoce qué hay detrás de las estructuras.

**THE GAMER:**

*«Evaluación táctica: el campamento constituye un objetivo distinto del puesto de vigilancia anterior. Su tamaño real y sus defensas siguen sin verificarse».*

*«La PARTY tiene ventaja de observación, pero no se ha identificado todavía una oportunidad segura de ataque coordinado».*

**Take (pensando):** *Papi, quiero cazar goblins, pero no entrar como idiotas. Primero debemos averiguar si podemos aislar pequeños grupos.*

**THE GAMER:** *«Compatible con reconocimiento progresivo. Recuerda que los enemigos pueden cambiar sus patrullas o descubrir señales de intrusión».*

---

## Estado de Take — 16 de Solalto, 15:10

<box border radius="xl" padding={3} gap={3}>
  <grid columns={2} gap={2}>
    {#each [{n:"Nivel",v:"37"},{n:"EXP",v:"1.828 / 4.700"},{n:"HP",v:"521 / 521"},{n:"MP",v:"Por conciliar"},{n:"Puntos libres",v:"2"},{n:"Sellos",v:"14"}] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Seguimiento | Estado |
  |---|---|
  | Contrato D | Activo |
  | Goblins derrotados hoy | 3 |
  | Botín por Disolución I | 54 % |
  | Bestiario Goblin | A |
  | Campamento de Fresno Oscuro | Localizado provisionalmente |
  | Enemigos identificados | 4 visibles |
  | Trampas | Indicios en ruta |
  | Ana | Contención Acuática I |
  | Buff de Percepción del almuerzo | Expirado |
  | Buff de Vigor del almuerzo | Expirado |

  <text color="secondary" size="xs">No se han producido nuevos combates ni gastos de maná durante este reconocimiento. El avance ha requerido tiempo y esfuerzo físico normales.</text>
</box>

## ¿Cómo continuamos la cacería?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Reconocimiento total desde las alturas!",d:"Buscar puntos elevados para identificar patrullas, entradas, rutas y posibles peligros sin atacar todavía."},
    {n:"2",t:"¡Seguir a una patrulla aislada!",d:"Observar los desplazamientos de un grupo pequeño y determinar si se separa realmente del campamento."},
    {n:"3",t:"¡Inspeccionar las trampas!",d:"Examinar los mecanismos encontrados y aprender a identificarlos, manteniendo distancia segura."},
    {n:"4",t:"¡Preparar la segunda emboscada!",d:"Organizar la PARTY para enfrentar a un grupo identificado, si aparece una ocasión favorable y el terreno lo permite."},
    {n:"5",t:"¡OPERACIÓN CAZADOR DE GOBLINS!",d:"Combinar vigilancia elevada, seguimiento de patrullas, identificación de trampas y preparación táctica; detenerse ante el primer contacto que requiera un QTE."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 15:10, con Dragon Mode teatral, macros, Bestiario y PARTY. Mantener progresión y botín real.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, encontraste una concentración de goblins bastante mayor que la primera. El siguiente movimiento decidirá si consigues información útil o provocas una batalla para la que todavía no conoces todas las condiciones».*

**Hora detenida: 15:10 del 16 de Solalto, Año 1.**

---

**User:**

5

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 270 · ¡Operación Cazador de Goblins!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge>15:10 · Quebrada del Fresno Oscuro</badge>
  <badge color="warning">Dragon Mode · Reconocimiento</badge>
</row>

<AsyncImage query="cinematic dark medieval fantasy ravine deep in Carpathian pine forest, small goblin camp with crude wooden huts, watchtower, smoke and hanging ropes, seen from high moss-covered oak branches, stealth fantasy RPG reconnaissance atmosphere widescreen" aspectRatio="16:9"/>

## 15:10 — ¡Los ojos de la PARTY!

Take contempla el asentamiento desde una rama gruesa.

**Take (pensando):** *¡Papi, operación completa! Observamos desde arriba, estudiamos las patrullas, buscamos trampas y preparamos la segunda emboscada. ¡Y seguimos recolectando si encontramos algo interesante!*

**THE GAMER:** *«Macros F1, F4, F5, P1 y T1 preparadas. No se efectuarán ataques antes de identificar la oportunidad».*

Take se vuelve hacia el grupo.

**Take:** Gareth, tú vigila nuestro camino de regreso. Megan, observa las corrientes de aire. Rhys, quiero referencias de posición. Anita, quédate conmigo y estudia cómo se mueven los goblins.

**Ana:** ¡Esta vez voy a observar antes de lanzar agua!

**Take:** ¡¡¡ESO, ANITA!!! ¡Ya estás pensando como aventurera!

**Gareth:** ¿Y cuándo peleamos?

**Take:** Cuando sepamos exactamente qué estamos atacando.

---

## 15:18 — Primer resultado: el campamento tiene vigilancia

Rhys identifica una pequeña plataforma sobre un desnivel rocoso.

Uno de los goblins visibles sube a ella y permanece varios minutos mirando hacia el sendero principal.

Otro se mueve entre dos cobertizos.

Los demás desaparecen parcialmente entre las estructuras.

<box border radius="lg" padding={3} gap={2}>
  **F5 — REGISTRO DE MOVIMIENTOS**

  | Observación | Resultado |
  |---|---|
  | Goblin sobre plataforma | Vigilancia visual |
  | Goblin entre cobertizos | Movimiento repetido |
  | Dos figuras adicionales | Posiciones intermitentes |
  | Enemigos distintos confirmados | 4 |
  | Interior de construcciones | Sin verificar |
  | Total del campamento | Desconocido |
  | Bestiario | Goblin A |

  <text color="secondary" size="xs">El tiempo de observación todavía no permite afirmar que exista una patrulla regular ni establecer una cantidad total de enemigos.</text>
</box>

**Rhys:** Si nos acercamos directamente por el camino, probablemente nos vean.

**Take:** Entonces no utilizaremos ese acceso.

**Megan:** Las ramas del lado norte ofrecen cierta cobertura.

**Gareth:** Pero el terreno parece demasiado irregular para avanzar todos por arriba.

**Take:** Lo tendremos en cuenta.

---

## 15:28 — ¡La ruta de las trampas!

<AsyncImage query="dark fantasy woodland path with crude rope tripwire stretched between bushes, wooden stakes beneath leaves and disturbed muddy ground, cautious adventurer examining from safe distance, realistic cinematic forest atmosphere widescreen" aspectRatio="16:9"/>

Take localiza una sección del sendero donde la vegetación parece dispuesta artificialmente.

Con Observe VI distingue una cuerda parcialmente cubierta por hojas.

Debajo hay una pequeña estructura de madera.

**Take:** ¡Equipo, tenemos otra posible trampa!

Ana se inclina desde su posición para observar.

**Ana:** ¿Es parecida a la anterior?

**Take:** Parece utilizar un principio similar, pero todavía no sabemos exactamente cómo funciona.

**THE GAMER:** *«Alteración artificial confirmada. Mecanismo posiblemente activable por contacto».*

**Gareth:** Eso explica por qué los goblins utilizan determinados senderos.

**Rhys:** Quizá conocen rutas seguras entre las trampas.

Take observa las marcas.

**Take:** ¡Buena deducción! Pero primero necesitamos comprobarla.

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **REGISTRO DE TERRENO**

  | Elemento | Estado |
  |---|---|
  | Cuerda oculta | Identificada |
  | Estacas | Identificadas |
  | Mecanismo | Parcialmente comprendido |
  | Activación | No provocada |
  | Ruta segura alternativa | Por verificar |
  | Trampas adicionales | Posibles |

  <text color="secondary" size="xs">La PARTY no ha desmontado ni activado las trampas. Nadie ha recibido daño.</text>
</box>

---

## 15:36 — ¡Un descubrimiento botánico!

Mientras el grupo cambia de posición, Ana encuentra unas pequeñas hojas azuladas en una grieta protegida por raíces.

**Ana:** ¡Take! ¡Mira esto!

Take se aproxima y examina la planta.

Las hojas tienen una superficie cerosa y pequeñas manchas transparentes.

**Take:** ¡¡¡PAPI, NUEVO INGREDIENTE!!!

**THE GAMER:** *«Planta no identificada. Propiedades desconocidas. Recolección mínima autorizada si no compromete la vigilancia».*

Take toma dos pequeñas hojas y las guarda en un recipiente separado.

<box border radius="lg" padding={3} gap={2}>
  **F4 — RECOLECCIÓN**

  <row align="start" gap={3}>
    <AsyncImage query="fantasy botanical close up small blue green waxy oval leaves with translucent spots growing from mossy roots in damp forest crevice macro magical realism" aspectRatio="4:3" maxWidth="125px"/>
    <box flex="1" gap={1}>
      **Hoja de Rocío Azulado**

      <text color="secondary" size="sm">Nombre provisional de campo. Se registran dos hojas para análisis posterior mediante Tasación y Alquimia.</text>

      **Cantidad: 2**
    </box>
  </row>
  <text color="secondary" size="xs">Sin degustación ni propiedades confirmadas. Las muestras se incorporan al registro de INVENTORY IV.</text>
</box>

**Take:** ¡Ya tenemos otro material para experimentar!

**Ana:** ¡Y otro motivo para visitar a Edmund!

**Take:** ¡¡¡JAJAJA!!! ¡Ese hombre va a terminar vendiéndome toda la biblioteca!

---

## 15:45 — ¡Una patrulla abandona el campamento!

<AsyncImage query="two green goblin scouts leaving crude forest camp along narrow rocky trail beside stream, dark medieval fantasy wooded ravine, viewed from distant concealed high tree branch, cinematic stealth game illustration wide" aspectRatio="16:9"/>

Desde su nueva posición, Take observa a dos goblins que se alejan del campamento.

Uno lleva una lanza corta.

El otro carga un pequeño saco.

Ambos avanzan por un sendero que sigue parcialmente el curso de un arroyo.

**Rhys:** Dos figuras saliendo hacia el oeste.

**Megan:** No parece que estén mirando hacia nosotros.

**Gareth:** Si continúan por ese sendero, podrían alejarse de las demás estructuras.

**Take:** Exactamente. Pero todavía no sabemos si hay otros goblins en esa dirección.

Take observa a los dos enemigos.

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **F5 — CONTACTOS IDENTIFICADOS**
    <badge color="warning">2 goblins</badge>
  </row>
  <box gap={2}>
    **Goblin explorador · Lanza**

    <text color="secondary" size="sm">Rango estimado E · HP estimado 45–60</text>
    <divider color="subtle"/>
    **Goblin transportador · Saco**

    <text color="secondary" size="sm">Rango estimado E · HP estimado 35–55</text>
    <divider color="subtle"/>
    **Conducta observada:** desplazamiento conjunto fuera del campamento.

    <text color="secondary" size="xs">La carga del saco permanece sin identificar. No se confirma que ambos estén aislados de otras patrullas.</text>
  </box>
</box>

**Take (pensando):** *Papi, esos dos podrían ser nuestra oportunidad.*

**THE GAMER:** *«Posible. Pero todavía existe incertidumbre sobre la ruta y la distancia respecto a otros enemigos».*

---

## 15:48 — ¡La segunda emboscada está cerca!

Take reúne a sus compañeros.

**Take:** Tenemos dos goblins que se están alejando del campamento. Si siguen avanzando, podríamos tener una oportunidad.

**Gareth:** Yo puedo cerrarles el paso.

**Megan:** Puedo impedir que se acerquen demasiado a Ana.

**Rhys:** Necesitaríamos confirmar que no haya otra patrulla detrás.

Ana levanta la mano.

**Ana:** ¿Puedo utilizar mi Esfera de Contención?

Take la mira.

**Take:** Si tienes suficiente maná y encontramos una situación adecuada, sí. Pero no necesitas demostrar nada nuevo hoy.

**Ana:** ¡Entendido!

**THE GAMER:** *«La reserva exacta de MP de Ana continúa pendiente de conciliación. No debe suponerse que está completamente recuperada desde el primer encuentro».*

Take asiente.

---

## ¡¡¡DRAGON MODE — EL REGRESO DEL IMPERIO!!!

Una melodía imperial retumba en la imaginación de Take.

¡LA QUEBRADA SE TRANSFORMA EN UNA OFICINA GIGANTESCA!

¡LOS ÁRBOLES SON COLUMNAS DE MÁRMOL!

¡DOS GOBLINS APARECEN CARGANDO UN SACO DEL TAMAÑO DE UNA MONTAÑA!

**NARRADOR CELESTIAL:**

**¡¡¡EL MINISTERIO DEL BARRO PRESENTA A SUS EMPLEADOS DEL MES!!!**

<grid columns={2} gap={3}>
  <grid-item>
    <AsyncImage query="comical green goblin scout with spear dressed in absurd imperial fantasy uniform with huge medal and oversized hat Japanese turn based RPG character art" aspectRatio="3:4"/>
    <text weight="medium">¡¡¡SARGENTO PINCHITOS!!!</text>
    <text color="secondary" size="xs">Inspector de Senderos · Multador de Ardillas</text>
  </grid-item>
  <grid-item>
    <AsyncImage query="comical goblin porter carrying a ludicrously gigantic sack wearing mismatched fantasy postman uniform and oversized boots Japanese RPG character illustration" aspectRatio="3:4"/>
    <text weight="medium">¡¡¡DON SACOLDO!!!</text>
    <text color="secondary" size="xs">Director de Carga Inexplicable · Secretario del Costal</text>
  </grid-item>
</grid>

**Take (pensando):** *¡¡¡JAJAJAJAJA!!! ¡¡¡PAPI, PARECEN FUNCIONARIOS MUNICIPALES!!!*

**THE GAMER:** *«Representación teatral. No altera las características reales de los objetivos».*

Ana observa la expresión de Take.

**Ana:** ¿Otra vez hay títulos absurdos?

**Take:** ¡¡¡EL DIRECTOR DEL COSTAL, ANITA!!!

Ana empieza a reír en silencio.

**Gareth:** ¡¡¡POR FAVOR, CONCÉNTRENSE!!!

---

## 15:50 — ¡La oportunidad táctica!

Los dos goblins llegan a una bifurcación del sendero.

Uno se detiene para ajustar el saco.

El otro observa brevemente hacia el bosque.

La PARTY permanece oculta entre los árboles.

**THE GAMER:**

*«Situación favorable para continuar el seguimiento o evaluar una apertura de combate. La presencia de enemigos adicionales sigue sin descartarse».*

---

## Estado — 16 de Solalto, 15:50

<box border radius="xl" padding={3} gap={3}>
  <grid columns={2} gap={2}>
    {#each [{n:"Nivel",v:"37"},{n:"EXP",v:"1.828/4.700"},{n:"HP",v:"521/521"},{n:"MP",v:"Por conciliar"},{n:"Puntos libres",v:"2"},{n:"Sellos",v:"14"}] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Seguimiento | Estado |
  |---|---|
  | Contrato D | Activo |
  | Goblins derrotados hoy | 3 |
  | Goblins del nuevo sector | 4 observados inicialmente |
  | Patrulla separada | 2 visibles |
  | Botín por Disolución I | 54 % |
  | Bestiario Goblin | A |
  | Nueva planta | Hoja de Rocío Azulado ×2 |
  | Trampas | Identificadas, no activadas |
  | Combate actual | No iniciado |

  <text color="secondary" size="xs">No se han pagado nuevas recompensas ni generado EXP de combate durante el reconocimiento.</text>
</box>

## ¿Cómo actuamos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Seguimiento silencioso!",d:"Seguir a ambos goblins desde los árboles hasta comprobar si se separan realmente de otros enemigos."},
    {n:"2",t:"¡Reconocer la bifurcación!",d:"Observar accesos, senderos y posibles amenazas antes de elegir dónde intervenir."},
    {n:"3",t:"¡Emboscada coordinada!",d:"Preparar una apertura con Take y Gareth al frente, Megan y Rhys en apoyo, y Ana utilizando contención si su maná lo permite."},
    {n:"4",t:"¡Priorizar experiencia de Ana!",d:"Permitir que Ana participe desde una posición protegida, sin exigirle repetir su hechizo más costoso."},
    {n:"5",t:"¡¡¡DRAGON MODE: LA CAÍDA DE LOS FUNCIONARIOS DEL BARRO!!!",d:"Combinar seguimiento, preparación y eventual combate contra los dos goblins, deteniéndose en el QTE inicial."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 15:50, respetando Dragon Mode, QTE, botín y experiencia de PARTY.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, has identificado una patrulla pequeña, pero todavía no puedes asegurar que esté aislada. Tu siguiente decisión determinará si obtenemos más información o comenzamos otra batalla».*

**Hora detenida: 15:50 del 16 de Solalto, Año 1.**

---

**User:**

3 y 4

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 271 · ¡El debut de la Cazadora Acuática!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">15:50 · Quebrada del Fresno Oscuro</badge>
  <badge>Dragon Mode · Opciones 3 + 4</badge>
</row>

<AsyncImage query="cinematic Japanese fantasy turn based RPG battle in dark medieval woodland beside stream, young spear wielding adventurer and armored shield warrior hiding behind mossy boulders, female wind mage male light mage and young water apprentice preparing coordinated ambush against two green goblin scouts, dramatic anime fantasy lighting widescreen" aspectRatio="16:9"/>

## 15:50 — ¡La segunda emboscada!

Dos goblins permanecen junto a la bifurcación.

Uno carga un saco de tela. El otro examina el sendero con una lanza corta.

Take observa a sus compañeros desde la rama de un roble.

**Take (pensando):** *Papi, esta vez quiero que Anita participe de verdad. Nada de dejarla mirando mientras nosotros conseguimos toda la experiencia.*

**THE GAMER:** *«Gamer's Party Growth I disponible. Ana recibirá la bonificación correspondiente por los combates elegibles y podrá ganar experiencia propia mediante acciones efectivas».*

**Take:** *¡Perfecto! Pero tampoco quiero que se quede sin maná.*

**THE GAMER:** *«Entonces no bases toda la estrategia en su Esfera de Contención. Su reserva actual todavía no tiene un saldo numérico conciliado después del encuentro anterior».*

Take asiente.

**Take (susurrando):** Equipo, tengo un plan. Ana participará en la ofensiva, pero no dependeremos de que mantenga otra esfera enorme.

**Ana:** ¡Entendido!

**Gareth:** Yo me ocuparé de protegerla.

**Megan:** Puedo ayudar a controlar el movimiento de los enemigos.

**Rhys:** Y marcaré sus posiciones.

---

## 15:53 — ¡La formación de los cinco!

<box border radius="xl" padding={3} gap={3}>
  **P1 — EMBOSCADA COORDINADA**

  | Integrante | Función |
  |---|---|
  | Take · Nv. 37 | Primera ofensiva y dirección |
  | Gareth · Nv. 18 | Protección y bloqueo |
  | Megan · Nv. 16 | Control mediante viento |
  | Rhys · Nv. 15 | Referencias luminosas |
  | Ana · Nv. 12 | Agua de control y ataques breves |

  <divider/>
  <row justify="between">
    <text>Enlace Táctico I</text>
    <badge>Preparado</badge>
  </row>
  <text color="secondary" size="sm">Al activarse, consumirá 8 MP de Take y funcionará hasta cinco minutos dentro de su alcance. No se presume activo antes de ejecutarlo.</text>
</box>

**Take:** Gareth, cubrirás la salida hacia el campamento. Megan, quiero que mantengas a los enemigos separados. Rhys, no pierdas de vista el sendero.

**Rhys:** ¿Y si aparece otra patrulla?

**Take:** ¡Interrumpimos la ofensiva y protegemos al grupo!

**Ana:** ¿Qué hago yo?

Take se agacha a su altura.

**Take:** Quiero que estudies los movimientos del goblin que lleva la lanza. Cuando se distraiga, intenta un hechizo corto de agua para obstaculizarlo. Si ves que puedes controlarlo, muy bien. Si no, lo disipas.

**Ana:** ¡Esta vez quiero hacerlo sin entrar en pánico!

**Take:** ¡Esa es mi Anita!

---

## 15:56 — ¡El Ministerio Imperial del Costal!

Take mira nuevamente a los goblins.

*¡DOOOOOOOON!*

¡EL BOSQUE CAMBIA DE FORMA!

¡LA QUEBRADA SE TRANSFORMA EN UN PALACIO DE CORREOS!

¡LAS RAÍCES SON TUBERÍAS DE ORO!

¡UNA ORQUESTA DE CONTADORES FANTASMAS COMIENZA A TOCAR!

<AsyncImage query="absurd comedic Japanese dragon quest style JRPG battle, two green goblins in ridiculous imperial post office costumes, one carrying gigantic burlap sack and other with enormous spear, fantasy palace of floating tax documents golden counters and dramatic boss spotlights, flamboyant anime game illustration wide" aspectRatio="16:9"/>

<grid columns={2} gap={3}>
  <grid-item>
    <box gap={1}>
      **¡¡¡SARGENTO PINCHITOS!!!**

      <text color="secondary" size="sm">Inspector Superior de Senderos y Multador de Ardillas</text>
      <badge>Goblin explorador · E</badge>
    </box>
  </grid-item>
  <grid-item>
    <box gap={1}>
      **¡¡¡DON SACOLDO!!!**

      <text color="secondary" size="sm">Director General del Costal de Procedencia Dudosa</text>
      <badge>Goblin transportador · E</badge>
    </box>
  </grid-item>
</grid>

**Take (pensando):** *¡JAJAJAJA! ¡Papi, voy a terminar peleando contra toda la administración pública goblin!*

**THE GAMER:** *«Advertencia: los cargos administrativos son ficticios. El saco continúa sin identificar».*

**Take:** *¡NO ME ARRUINES LA INTRODUCCIÓN, PAPIIII!*

Ana sonríe al ver parte de la representación compartida.

**Ana:** ¡El del saco parece llevar una casa encima!

**Gareth:** ¡¿PUEDEN DEJAR DE REÍRSE Y CONCENTRARSE?!

---

## 15:58 — ¡El primer movimiento!

Los dos goblins comienzan a caminar otra vez.

El explorador pasa cerca de un tronco caído.

El transportador avanza unos pasos detrás.

Take espera a que sus compañeros confirmen sus posiciones.

**Rhys (susurrando):** No observo una tercera figura en este tramo.

**Megan:** El viento está estable.

**Gareth:** Estoy preparado.

Take mira a Ana.

**Take:** Anita, cuando demos la señal, no mires hacia mí. Concéntrate en tu objetivo.

**Ana:** ¡Sí!

Take activa la vinculación táctica.

*¡TIN!*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="network" color="success"/>
    **ENLACE TÁCTICO I — ACTIVO**
  </row>
  | Propiedad | Valor |
  |---|---|
  | MP consumido por Take | 8 |
  | Duración | 5 minutos |
  | Alcance | 12 m |
  | Aliados conectados | 4 |
  | HUD enemigo | Limitado al Bestiario A |

  <text color="secondary" size="xs">El saldo exacto de MP restante de Take continúa pendiente de conciliación histórica; el coste de esta activación se registra como un gasto nuevo.</text>
</box>

**Take:** ¡¡¡AHORA!!!

Gareth sale de la cobertura con el escudo al frente.

Megan proyecta una corriente de viento que levanta polvo entre ambos goblins.

Rhys marca las posiciones de los enemigos.

Los dos reaccionan.

**Sargento Pinchitos:** ¡GRRRAAAK!

El explorador gira su lanza hacia Gareth.

Mientras tanto, el transportador intenta retroceder.

**THE GAMER:** *«Sorpresa parcial. Los enemigos están reaccionando. Ningún impacto ofensivo confirmado todavía».*

---

## 15:58:06 — ¡El turno de Anita!

Ana levanta ambas manos.

Una pequeña esfera de agua aparece frente a sus dedos.

**Ana (pensando):** *Esta vez no necesito hacer algo enorme...*

Recuerda las clases de Take.

La primera contención.

Los ejercicios de control.

La importancia de no gastar todo su maná.

**Ana:** ¡¡¡CORRIENTE ACUÁTICA!!!

El agua sale proyectada hacia el sendero.

La intención de Ana es interferir con el avance del goblin de la lanza.

El explorador intenta cambiar de dirección.

Una parte de la corriente alcanza sus piernas.

*¡SPLASH!*

El goblin trastabilla, pero consigue mantenerse en pie.

**Ana:** ¡¡¡LE DI!!!

**Take:** ¡¡¡MUY BIEN, ANITA!!! ¡¡¡AHORA OBSERVA QUÉ HACE!!!

**THE GAMER:** *«Primer impacto acuático de corto alcance confirmado. El efecto principal es pérdida momentánea de equilibrio, no incapacitación completa».*

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **ANA — ACCIÓN DE COMBATE**
    <badge color="success">Impacto</badge>
  </row>
  **Corriente Acuática · Aplicación básica**

  <text size="sm">Ana dirige un impulso de agua contra las piernas del explorador, alterando brevemente su movimiento.</text>
  <divider/>
  | Resultado | Estado |
  |---|---|
  | Contacto | Confirmado |
  | Interrupción | Parcial |
  | Daño HP | No cuantificado |
  | Consumo de MP | Registrado, saldo pendiente |
  | Técnica de contención mayor | No utilizada |
  | Aprendizaje de combate | En progreso |
</box>

---

## 15:58:10 — ¡¡¡TURNO DE LOS HÉROES!!!

En Dragon Mode, el goblin explorador se transforma en un caballero con una lanza hecha de una pluma gigante.

**NARRADOR CELESTIAL:**

**¡¡¡EL SARGENTO PINCHITOS HA ACTIVADO SU TÉCNICA SECRETA!!!**

**¡¡¡MULTA POR MOJAR LA VÍA PÚBLICA!!!**

**Take:** ¡¡¡JAJAJAJAJA!!!

**THE GAMER:** *«Take, el enemigo está intentando atacar a Ana».*

**Take:** ¡¡¡AH, ESO YA NO DA RISA!!!

El goblin recupera el equilibrio y dirige su lanza hacia la aprendiz.

Gareth se interpone.

*¡CLANG!*

**Gareth:** ¡¡¡CON ELLA NO!!!

El ataque golpea su escudo.

El transportador aprovecha la distracción y comienza a correr hacia la bifurcación.

**Megan:** ¡TAKE, EL DEL SACO ESTÁ ESCAPANDO!

**Rhys:** ¡Todavía lo tenemos a la vista!

**Ana:** ¡Puedo intentar detenerlo!

**Take:** ¡No malgastes el maná! ¡Tenemos que coordinarnos!

---

## QTE — ¡Los dos objetivos se separan!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **DRAGON MODE — SEGUNDA EMBOSCADA**
    <badge color="warning">QTE activo</badge>
  </row>
  <box gap={2}>
    <row justify="between" align="center">
      **Sargento Pinchitos**
      <badge>En combate</badge>
    </row>
    <text size="sm" color="secondary">Goblin explorador E · HP inicial estimado 45–60. Ha recibido una interrupción acuática sin daño numérico confirmado.</text>
    <divider color="subtle"/>
    <row justify="between" align="center">
      **Don Sacoldo**
      <badge color="warning">Intentando huir</badge>
    </row>
    <text size="sm" color="secondary">Goblin transportador E · HP inicial estimado 35–55. Lleva un saco de contenido desconocido.</text>
  </box>
  <divider/>
  **¿Qué orden da Take?**
  <box gap={2}>
    {#each [
      {n:"1",t:"¡ESTOCADA COMETA CONTRA PINCHITOS!",d:"Take intenta derrotar al explorador de lanza mientras Megan y Rhys vigilan al transportador."},
      {n:"2",t:"¡MEGAN, DETÉN AL DEL SACO!",d:"Megan intenta cortarle el paso con viento. Gareth mantiene al explorador ocupado y Take prepara un ataque."},
      {n:"3",t:"¡ANA, SEGUNDO HECHIZO!",d:"Permitir que Ana pruebe otra interrupción acuática breve, siempre que conserve suficiente maná. Take cubre sus movimientos."},
      {n:"4",t:"¡COMBO DE LANZA Y ESCUDO!",d:"Gareth abre una oportunidad contra el explorador y Take ataca. Rhys mantiene vigilancia sobre el transportador."},
      {n:"5",t:"¡¡¡DRAGON MODE: OPERACIÓN COSTAL CONFISCADO!!!",d:"Coordinar a los cinco: evitar que se dispersen, resolver la defensa de Gareth, el contraataque de Take y el apoyo de Ana, Megan y Rhys mediante un QTE combinado."}
    ] as o}
      <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 15:58:10, Dragon Mode teatral, con QTE, EXP de Ana y daño real.")}>
        <row justify="between" align="center">
          **{o.n}. {o.t}**
          <icon name="chevron-right" color="secondary"/>
        </row>
        <text color="secondary" size="sm">{o.d}</text>
      </pressable>
    {/each}
  </box>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ESTADO — 16 DE SOLALTO, 15:58:10**

  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 37 |
  | EXP | 1.828/4.700 |
  | HP | 521/521 |
  | Enlace Táctico I | Activo |
  | MP consumido en enlace | 8 |
  | Ana | Nivel 12 |
  | Acción de Ana | Corriente Acuática exitosa |
  | Goblins derrotados en encuentro | 0 |
  | Enemigos activos | 2 |
  | Botín por Disolución I | 54 % |
  | Contrato D | Activo |

  <text color="secondary" size="xs">No se adjudica todavía EXP por enemigos derrotados ni botín. El progreso de Ana se evaluará al terminar el encuentro.</text>
</box>

**THE GAMER:** *«Take, Ana está aprendiendo a participar sin agotarse. Pero ahora uno de los goblins intenta escapar y el otro está atacando al grupo. ¡Es el momento de coordinar tu siguiente movimiento!»*

**Hora detenida: 15:58:10 del 16 de Solalto, Año 1.**

---

**User:**

1 2 3 RHYS usas magia de Luz no?? CIEGALOS... cuando los veas usa una luz tan fuerte en sus ojos k dejalos ciegos

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 272 · ¡El inspector de la luz y el costal confiscado!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">15:58:10 · Combate activo</badge>
  <badge>Dragon Mode · 1 + 2 + 3</badge>
</row>

## 15:58:10 — ¡RHYS, ES HORA DE BRILLAR!

El goblin transportador corre hacia la bifurcación, mientras el explorador de lanza continúa enfrentándose a Gareth.

Take gira hacia Rhys.

**Take:** ¡¡¡RHYS!!! ¡TÚ USAS MAGIA DE LUZ, ¿NO?!

**Rhys:** ¡Sí!

**Take:** ¡¡¡ENTONCES CIÉGALOS!!! ¡QUIERO UNA LUZ TAN INTENSA QUE NO PUEDAN VERNOS!

Rhys abre los ojos.

**Rhys:** ¡Puedo producir un destello intenso! Pero nunca he intentado mantener a un enemigo cegado durante mucho tiempo.

**Take:** ¡No necesitas hacerlo permanentemente! ¡Solo dame una apertura!

**THE GAMER:**

*«Maestro III: oportunidad de enseñanza durante combate».*

*«Rhys posee fundamentos suficientes para intentar una técnica de deslumbramiento. Una ceguera permanente no está garantizada ni forma parte de sus habilidades verificadas».*

**Rhys:** ¡Entonces voy a intentarlo!

---

## ¡¡¡DRAGON MODE — EL MINISTERIO DE LA ILUMINACIÓN!!!

¡EL BOSQUE SE CONVIERTE EN UNA OFICINA GIGANTESCA!

¡LAS COLUMNAS SON VELAS DE CIEN METROS!

¡UN SOL CON BIGOTE APARECE SOBRE EL CAMPO DE BATALLA!

<AsyncImage query="absurd epic Japanese turn based fantasy RPG scene young male light mage in white robes wielding giant glowing celestial magnifying glass, enormous golden sun with comical moustache above imperial goblin post office battlefield, two ridiculous goblins in postal uniforms shielding eyes from blinding radiance, vibrant cinematic widescreen" aspectRatio="16:9"/>

**NARRADOR CELESTIAL:**

**¡¡¡PRESENTANDO AL GRAN AUDITOR DE LOS FOTONES!!!**

# ¡¡¡RHYS, EL HOMBRE QUE LE COBRA IMPUESTOS AL SOL!!!

*Inspector de Luminosidad · Fiscal de las Sombras · Enemigo Natural de las Cortinas*

**Take (pensando):** *¡¡¡JAJAJAJAJA!!! ¡¡¡PAPI, ES EL MEJOR TÍTULO QUE LE HAS PUESTO!!!*

**THE GAMER:** *«Concéntrate. El transportador está alejándose».*

---

## 15:58:12 — ¡QTE I: DESTELLO!

Rhys levanta su mano derecha.

**Rhys:** ¡¡¡DESTELLO RADIANTE!!!

Una concentración luminosa aparece ante él.

Durante un instante, parece que el hechizo va a dispersarse.

**Take:** ¡RHYS, CONTROLA EL ÁREA! ¡NO DESLUMBRES A NUESTROS COMPAÑEROS!

Rhys cambia ligeramente la orientación.

*¡¡¡FLAAAAASH!!!*

Una luz intensa ilumina la bifurcación.

El explorador de lanza levanta un brazo frente a sus ojos.

El goblin del saco tropieza, pierde la orientación y deja de correr.

**Don Sacoldo:** ¡¡¡GRRRAAAAK!!!

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **QTE I — DESTELLO RADIANTE**
    <badge color="success">Éxito</badge>
  </row>
  | Objetivo | Efecto |
  |---|---|
  | Goblin explorador | Deslumbrado temporalmente |
  | Goblin transportador | Deslumbrado; carrera interrumpida |
  | Gareth | Sin afectación significativa |
  | Megan | Sin afectación significativa |
  | Ana | Sin afectación significativa |
  | Take | Sin afectación significativa |

  **Desbloqueo de Rhys:** *Destello Radiante I*

  <text color="secondary" size="sm">Técnica inicial de deslumbramiento. No produce ceguera permanente; duración y eficacia dependerán de las condiciones y resistencias del objetivo.</text>
</box>

**Rhys:** ¡¡¡FUNCIONÓ!!!

**Take:** ¡¡¡ESO, RHYS!!! ¡¡¡YA TIENES UNA NUEVA TÉCNICA!!!

---

## 15:58:15 — ¡Megan, detén al del saco!

El goblin transportador intenta recuperarse y seguir corriendo.

**Take:** ¡MEGAN, QUE NO ESCAPE!

**Megan:** ¡ENTENDIDO!

Megan extiende ambas manos.

*¡FUUUUSH!*

Una ráfaga golpea lateralmente al transportador.

El goblin pierde el equilibrio y cae sobre una rodilla.

El saco se desliza por su espalda y queda atrapado contra una raíz.

**THE GAMER:** *«Transportador detenido temporalmente. Su carga continúa sin identificar».*

**Megan:** ¡Take, lo tengo!

**Take:** ¡Gareth, mantén ocupado al otro!

---

## 15:58:18 — ¡ANITA, TU SEGUNDO HECHIZO!

Ana observa al goblin de la lanza, que todavía intenta recuperar la visión.

**Take:** ¡Anita! ¿Puedes utilizar otra corriente pequeña?

**Ana:** ¡Sí! ¡Pero no quiero gastar demasiado maná!

**Take:** ¡Entonces hazlo breve! ¡Recuerda lo que aprendiste!

Ana extiende las manos y reúne una pequeña cantidad de agua.

**Ana:** ¡¡¡CORRIENTE ACUÁTICA!!!

La corriente alcanza al explorador en el costado y altera su postura.

El goblin intenta afirmar los pies sobre el terreno húmedo.

Gareth aprovecha la apertura.

*¡CLANG!*

Su escudo golpea la lanza enemiga y la desvía.

**Gareth:** ¡¡¡TAKE, AHORA!!!

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **ANA — SEGUNDO IMPACTO CONFIRMADO**
  </row>
  <text size="sm">Corriente Acuática aplicada durante un combate coordinado. Mejora de control y participación real confirmadas.</text>
  <divider color="subtle"/>
  <row justify="between">
    <text>Daño HP</text>
    **No cuantificado**
  </row>
  <row justify="between">
    <text>Efecto</text>
    **Desequilibrio**
  </row>
  <row justify="between">
    <text>Maná</text>
    **Consumo moderado**
  </row>
</box>

---

## 15:58:21 — ¡¡¡ESTOCADA COMETA!!!

Take flexiona las piernas.

Su lanza apunta hacia el explorador.

**Take:** ¡¡¡ESTOCADA COMETA!!!

*¡¡¡FUUUUUUSH!!!*

Take se impulsa.

La punta de la lanza atraviesa la defensa del goblin antes de que pueda recuperar completamente el equilibrio.

*¡¡¡SHIIIIING!!!*

El impacto resulta decisivo.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE II — ESTOCADA COMETA**
    <badge color="success">Impacto decisivo</badge>
  </row>
  | Concepto | Resultado |
  |---|---:|
  | Daño bruto | 84 |
  | Defensa efectiva provisional | 4 |
  | **Daño aplicado** | **80 HP** |
  | HP inicial estimado | 45–60 |
  | Resultado | Goblin explorador derrotado |
  <text color="secondary" size="xs">El coste de MP de la técnica queda registrado como pendiente de conciliación, sin asignar un valor inventado.</text>
</box>

### ¡¡¡SARGENTO PINCHITOS HA SIDO DESTITUIDO!!!

¡UN JUEZ CELESTIAL GOLPEA UN MARTILLO!

**¡¡¡MULTA ANULADA POR AUSENCIA DEL INSPECTOR!!!**

**Take:** ¡¡¡JAJAJAJAJA!!!

---

## 15:58:25 — ¡El último goblin!

Don Sacoldo se incorpora con dificultad.

El destello ha comenzado a perder intensidad.

Al distinguir a Take, abandona el saco e intenta escapar hacia el arroyo.

**Megan:** ¡TAKE, ESTÁ CORRIENDO OTRA VEZ!

**Rhys:** ¡Puedo repetir el destello, pero necesito controlar mejor el maná!

**Gareth:** ¡Yo puedo interceptarlo!

**Ana:** ¡También puedo ayudar, pero estoy cansándome!

Take observa a sus compañeros.

**THE GAMER:**

*«El explorador de lanza ha sido derrotado. El transportador continúa activo».*

*«La PARTY dispone de una oportunidad de intervención. Evita agotar innecesariamente las reservas de los alumnos».*

---

## Estado de combate — 15:58:25

<box border radius="xl" padding={3} gap={3}>
  | Combatiente | Estado |
  |---|---|
  | Take | Nv. 37 · HP 521/521 |
  | Gareth | Guardia activa |
  | Megan | Apoyo de viento exitoso |
  | Rhys | Destello Radiante I desbloqueado |
  | Ana | Dos impactos acuáticos confirmados |
  | Sargento Pinchitos | Derrotado |
  | Don Sacoldo | Activo, intentando huir |
  | EXP de combate | Pendiente |
  | Botín por Disolución I | 54 % |

  <text color="secondary" size="xs">Los consumos de MP permanecen pendientes de consolidación. La EXP y los drops se liquidarán al concluir el encuentro.</text>
</box>

---

## QTE — ¡¡¡ATRAPEN AL DIRECTOR DEL COSTAL!!!

<box gap={2}>
  {#each [
    {n:"1",t:"¡TAKE, SALTO IMPULSADO + LANZA!",d:"Take intenta interceptar al transportador antes de que alcance el arroyo y ejecuta un ataque de lanza."},
    {n:"2",t:"¡GARETH, CIÉRRALE EL PASO!",d:"Gareth intenta cortar su retirada mientras Take y Megan se preparan para intervenir."},
    {n:"3",t:"¡ANA, ÚLTIMA CORRIENTE!",d:"Permitir un último intento breve de control acuático si Ana conserva reservas suficientes; priorizar que no se agote."},
    {n:"4",t:"¡RHYS, SEGUNDO DESTELLO!",d:"Practicar la nueva habilidad de Rhys y comprobar si puede detener nuevamente al transportador sin afectar a la PARTY."},
    {n:"5",t:"¡¡¡DRAGON MODE: ¡LA CONFISCACIÓN DEL SACO IMPERIAL!!!",d:"Combinar salto de Take, defensa de Gareth, control de Megan, apoyo de Rhys y participación de Ana; resolver el encuentro y después comprobar EXP, botín y contenido del saco."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 15:58:25, con Dragon Mode teatral y resolución del transportador.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, Rhys ha desarrollado una aplicación de combate de su magia de luz y Ana está aprendiendo a utilizar sus habilidades sin agotarse. Pero Don Sacoldo todavía intenta escapar con toda la dignidad que le queda».*

**Hora detenida: 15:58:25 del 16 de Solalto, Año 1.**

---

**User:**

es hora de usar el espiral de mana, misiles de mana

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 273 · ¡¡¡MISILES DE MANÁ!!! El fin del Ministerio del Costal</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge color="warning">15:58:25 · Combate activo</badge>
  <badge>Dragon Mode</badge>
</row>

<AsyncImage query="epic over the top Japanese fantasy turn based RPG anime battle, young dark-haired male spear warrior wearing magical armor casting a spiral of bright blue arcane energy missiles chasing a comical green goblin postman carrying a giant burlap sack along a forest river, absurd cinematic golden imperial palace overlay, dynamic action widescreen" aspectRatio="16:9"/>

## 15:58:25 — ¡¡¡ACTIVAR ESPIRAL DE MANÁ III!!!

Don Sacoldo corre desesperadamente hacia el arroyo.

En Dragon Mode lleva un enorme uniforme de funcionario imperial. Su saco se ha transformado en una montaña de documentos y una estampilla gigante aparece sobre su cabeza.

**NARRADOR CELESTIAL:**

**¡¡¡DON SACOLDO UTILIZA SU TÉCNICA LEGENDARIA!!!**

**¡¡¡LICENCIA POR FUGA ADMINISTRATIVA!!!**

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ESTE NO SE NOS ESCAPA, PAPIIII!!!

**THE GAMER:** *«Objetivo en movimiento. Distancia adecuada para un ataque mágico».*

**Take:** ¡¡¡ESPIRAL DE MANÁ III!!! ¡¡¡MISILES DE MANÁ!!!

Take extiende su mano derecha.

Una corriente azul comienza a girar alrededor de su brazo.

Una espiral.

Dos.

Tres.

Los anillos de maná se comprimen hasta formar proyectiles brillantes.

**Rhys:** ¡Está concentrando varios disparos!

**Megan:** ¡Voy a mantener despejada su trayectoria!

**Take:** ¡¡¡FUEGO!!!

*¡¡¡SHUUUUU—SHUUUUU—SHUUUUU!!!*

Tres proyectiles salen disparados.

---

## 15:58:27 — ¡¡¡EL BOMBARDEO DEL CONTADOR CÓSMICO!!!

<AsyncImage query="fantasy RPG battle brilliant three spiraling blue magical mana missiles streaking toward small green goblin fleeing beside mossy forest stream, explosive arcane impact, comic epic title screen style, dark forest with exaggerated golden magical lighting Japanese action RPG illustration 16:9" aspectRatio="16:9"/>

El primer misil golpea una raíz junto al transportador.

*¡BOOM!*

El goblin salta hacia un costado.

El segundo proyectil lo alcanza en el hombro.

*¡PAAAM!*

El tercero impacta cuando intenta recuperar el equilibrio.

*¡¡¡DOOOOOOM!!!*

El goblin cae al suelo y deja de moverse.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **QTE — ESPIRAL DE MANÁ III**
    <badge color="success">Impacto decisivo</badge>
  </row>
  | Parámetro | Resultado |
  |---|---|
  | Técnica | Espiral de Maná III |
  | Modalidad | Misiles de maná encadenados |
  | Proyectiles lanzados | 3 |
  | Impactos directos | 2 |
  | Daño bruto de referencia · QTE excelente | 59 |
  | Defensa mágica provisional | 3 |
  | **Daño efectivo total** | **56 HP** |
  | HP inicial estimado | 35–55 |
  | **Resultado** | **Goblin derrotado** |

  <text color="secondary" size="xs">Los 56 puntos corresponden al daño total de la secuencia, no a cada proyectil. El coste de MP se registra como pendiente de conciliación con la ficha de Espiral de Maná.</text>
</box>

De repente, el cielo teatral se llena de papeles.

¡LA ENORME OFICINA IMPERIAL EXPLOTA EN CONFETI!

**NARRADOR CELESTIAL:**

**¡¡¡DON SACOLDO HA SIDO DESPEDIDO!!!**

**¡¡¡MOTIVO: AUSENCIA INJUSTIFICADA POR IMPACTO DE MISILES ARCANOS!!!**

**Take:** ¡¡¡JAJAJAJAJAJA!!!

**THE GAMER:** *«Segundo enemigo derrotado. Encuentro finalizado».*

---

## 15:59 — ¡¡¡VICTORIA DE LA PARTY!!!

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="trophy" color="success" size="2xl"/>
    <title size="xl">¡VICTORIA!</title>
    <text color="secondary" size="sm">Segunda patrulla goblin derrotada</text>
  </box>
  <grid columns={3} gap={2}>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={2} align="center" gap={1}>
        <title size="xl">2</title>
        <text color="secondary" size="xs">Goblins</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={2} align="center" gap={1}>
        <title size="xl">5</title>
        <text color="secondary" size="xs">Total del día</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={2} align="center" gap={1}>
        <title size="xl">0</title>
        <text color="secondary" size="xs">Aliados caídos</text>
      </box>
    </grid-item>
  </grid>
</box>

**Ana:** ¡¡¡TAKE!!! ¡¡¡ESOS MISILES FUERON INCREÍBLES!!!

**Take:** ¡¡¡JAJAJA!!! ¡Y tú también lo hiciste muy bien, Anita!

**Rhys:** Me interesa cómo conseguiste estabilizar varios proyectiles consecutivos.

**Take:** ¡Eso podemos estudiarlo con M1! ¡Pero primero revisaremos el campo!

**Gareth:** Bien. No olvidemos que estamos cerca de un campamento enemigo.

---

## 16:01 — ¡Experiencia de combate!

<box border radius="lg" padding={3} gap={2}>
  **THE GAMER — RECOMPENSAS**

  | Enemigo | EXP de Take |
  |---|---:|
  | Goblin explorador E | +55 |
  | Goblin transportador E | +55 |
  | **Total** | **+110** |

  <divider/>
  <row justify="between">
    <text>EXP anterior</text>
    **1.828**
  </row>
  <row justify="between">
    **EXP actual**
    **1.938 / 4.700**
  </row>
  <divider/>
  **Gamer's Party Growth I**

  Cada compañero elegible recibe **44 EXP compartidos**, equivalentes al 40 % de la EXP de combate de Take.

  <text color="secondary" size="xs">Los resultados individuales de cada personaje, incluido el progreso de Ana y Destello Radiante I de Rhys, se evaluarán por separado; no se declaran subidas de nivel sin verificar sus umbrales.</text>
</box>

**THE GAMER:** *«Espiral de Maná III: práctica real de proyectiles encadenados registrada. El porcentaje exacto de habilidad se actualizará al conciliar el registro».*

**Take:** ¡Excelente, papi! ¡Ahora vamos por nuestros drops!

---

## 16:04 — ¡El saco misterioso!

Take se aproxima al saco abandonado por Don Sacoldo.

**Take:** ¡Gareth, vigila la bifurcación! ¡Megan y Rhys, atentos al bosque! ¡Anita, vamos a tasar esto!

**Ana:** ¡Sí!

El saco está cerrado con una cuerda áspera.

Take lo examina sin abrirlo todavía.

*¡TIN!*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **T1 — TASACIÓN PRELIMINAR**

  | Elemento | Estado |
  |---|---|
  | Saco | Tela corriente, desgastada |
  | Cierre | Cuerda sencilla |
  | Peso | Moderado |
  | Contenido | Sin identificar |
  | Riesgo de mecanismo | No descartado |
</box>

Take levanta la mirada.

**Take:** Papi, todavía tenemos dos goblins para aplicar Botín por Disolución I.

**THE GAMER:** *«Correcto. La habilidad se mantiene en I · 54 %. Primero deberás decidir si recuperas los objetos físicos antes de intentar la conversión».*

---

## Estado — 16 de Solalto, 16:04

| Parámetro | Estado |
|---|---|
| Take | Nivel 37 |
| EXP | 1.938/4.700 |
| HP | 521/521 |
| MP | Pendiente de conciliación tras Enlace Táctico y Espiral |
| Espiral de Maná | III · progreso en evaluación |
| Botín por Disolución | I · 54 % |
| Goblins derrotados hoy | 5 |
| Nuevos cuerpos elegibles | 2 |
| Saco | Sin abrir |
| Contrato D | Activo |
| Campamento mayor | Todavía sin resolver |

## ¿Qué hacemos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡LOOT TOTAL Y DISOLUCIÓN!",d:"Recuperar armas y pertenencias, aplicar Botín por Disolución I y comprobar los drops obtenidos."},
    {n:"2",t:"¡ABRIR EL SACO!",d:"Examinar el cierre, comprobar que sea seguro y descubrir su contenido mediante Tasación V."},
    {n:"3",t:"¡QUE RHYS ESTUDIE ESPIRAL DE MANÁ!",d:"Aprovechar la demostración para enseñar proyectiles mágicos, precisión y encadenamiento mediante Maestro III."},
    {n:"4",t:"¡BUSCAR MÁS GOBLINS!",d:"Reanudar el reconocimiento del campamento y comprobar si la batalla ha atraído atención."},
    {n:"5",t:"¡PROTOCOLO INTEGRAL!",d:"Asegurar el perímetro, revisar el saco, recuperar botín, activar Disolución y preparar la siguiente etapa de cacería."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde el 16 de Solalto Año 1, 16:04, respetando la EXP, Botín por Disolución, Espiral de Maná III y la PARTY.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, el Ministerio del Costal acaba de perder a sus dos últimos funcionarios conocidos. Pero su sucursal en el Fresno Oscuro sigue funcionando».*

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ENTONCES TODAVÍA QUEDA TRABAJO, PAPIIII!!!

**Hora detenida: 16:04 del 16 de Solalto, Año 1.**

---

**User:**

( mejora la experiencia, que pasa ellos tambien deben de ganar su propia experiencia mas el bono que da gamer party growt) 3 y 5

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 274 · ¡Los héroes también suben de nivel!</text>

<row gap={2} align="center" wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge>16:04 · Fresno Oscuro</badge>
  <badge color="success">Opciones 3 + 5</badge>
</row>

<AsyncImage query="cinematic whimsical Japanese fantasy RPG forest adventurer party five characters young spear warrior mentor, armored shield knight, wind mage, young light mage and teenage water mage standing over magical loot crystals near woodland stream, glowing blue RPG particle effects, dramatic anime game art widescreen" aspectRatio="16:9"/>

## 16:04 — ¡Papi, falta experiencia!

Take observa cómo THE GAMER termina de calcular las recompensas.

**Take (pensando):** *¡Un momento, papi! ¿Por qué solamente estás dando a mis compañeros el 40 % de mi EXP? ¡Ellos también lucharon! ¡Deben ganar su experiencia propia y, además, el bono de Gamer's Party Growth!*

La interfaz se congela.

*¡TIN!*

**THE GAMER:** *«Corrección aceptada. Gamer's Party Growth I es una bonificación adicional. No reemplaza la experiencia que cada compañero gana por sus propias acciones».*

**Take:** ¡¡¡ESO!!! ¡¡¡GARETH BLOQUEÓ, MEGAN CONTROLÓ, RHYS APRENDIÓ UN HECHIZO Y ANITA ATACÓ DOS VECES!!!

**THE GAMER:** *«Exacto. Se aplicará la siguiente regla permanente para la PARTY».*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **THE GAMER — REGLA DE EXP**
    <badge color="success">Corregida</badge>
  </row>
  <math block value={String.raw`\text{EXP aliado}=\text{EXP propia}+\text{Bono PARTY}`}/>
  **EXP propia:** obtenida por combate, contribución, entrenamiento, misiones personales y logros verificables.

  **Gamer's Party Growth I:** bonificación adicional por proximidad y elegibilidad, calculada sobre la EXP de Take:
  - Combate: 40 %.
  - Recompensas fijas de misión: 25 %.

  No se descuenta EXP a Take, ni se duplica la experiencia individual por repetir el mismo evento.
</box>

**Take:** ¡Y quiero que sus niveles aumenten de verdad! ¡No que siempre permanezcan iguales!

**THE GAMER:** *«Sus niveles son independientes. Cuando alcancen su umbral individual, ascenderán y recibirán los beneficios correspondientes. No necesitan autorización de Take para progresar».*

---

## ¡Liquidación corregida del segundo combate!

El Sistema vuelve a evaluar cada acción contra los dos goblins.

<box border radius="xl" padding={3} gap={3}>
  **ENCUENTRO: SARGENTO PINCHITOS Y DON SACOLDO**

  | Personaje | EXP propia | Bono PARTY | Total |
  |---|---:|---:|---:|
  | Take | 110 | — | 110 |
  | Gareth | 38 | 44 | **82** |
  | Megan | 40 | 44 | **84** |
  | Rhys | 45 | 44 | **89** |
  | Ana | 36 | 44 | **80** |

  <caption>La EXP propia se adjudica por las acciones verificadas de este encuentro. Se conserva íntegro el bono de 44 EXP previamente calculado. No se vuelve a cobrar la bonificación.</caption>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="graduation-cap" color="success"/>
    **PROGRESO REAL DE LA PARTY**
  </row>
  Gareth, Megan, Rhys y Ana incorporan estos valores a su EXP acumulada. Sus porcentajes hacia el siguiente nivel quedan pendientes de conciliación con sus contadores individuales anteriores.

  <text color="secondary" size="sm">No se declara todavía un nuevo nivel: es necesario verificar el saldo y umbral individual, no solamente el nivel actual.</text>
</box>

**Gareth:** ¿Qué te pasa, Take? Estás sonriendo como si hubieras ganado una fortuna.

**Take:** ¡Porque ustedes también se están haciendo más fuertes!

**Ana:** ¡Entonces mañana podremos practicar técnicas más difíciles!

**Take:** ¡¡¡ESA ES LA IDEA!!!

---

## 16:08 — ¡Protocolo completo de poscombate!

Take levanta una mano.

**Take:** ¡Primero seguridad! ¡Después saqueamos!

**Gareth:** Yo vigilo el sendero.

**Megan:** Revisaré si hay movimiento hacia el campamento.

**Rhys:** Mantendré una referencia discreta de nuestra ruta.

**Ana:** ¿Puedo ayudarte con la Tasación?

**Take:** ¡Claro, Anita! ¡Activa tu método de estudio y observa todo!

*¡TIN!*

**F1 + T1 + R1 + M1 ACTIVADOS**

No se observan refuerzos inmediatos. El campamento sigue fuera del campo de visión directo de esta posición.

### Inspección del saco

Take examina el cierre y abre cuidadosamente el saco.

En su interior encuentra varios objetos de uso corriente, mezclados con materiales de procedencia incierta.

<box border radius="lg" padding={3} gap={2}>
  **TASACIÓN V — CONTENIDO DEL SACO**

  | Objeto | Cantidad |
  |---|---:|
  | Cuerda ordinaria | 1 rollo corto |
  | Pedernal común | 2 fragmentos |
  | Trozos de cuero | 3 |
  | Tela deteriorada | 2 piezas |
  | Bolsa pequeña con monedas | 1 |
  | Nota con símbolos rudimentarios | 1 |

  <text color="secondary" size="xs">La nota aún no está descifrada. Las monedas deberán contarse y examinarse antes de incorporarse al saldo económico.</text>
</box>

**Ana:** ¡Take, mira esta nota!

Sobre el material aparecen varias líneas trazadas con carbón.

Una marca representa una bifurcación. Otra parece señalar una zona de agua.

**Rhys:** Podría ser una indicación de ruta.

**Take:** ¡O una lista de entregas del Ministerio del Barro!

**THE GAMER:** *«Ambas interpretaciones son prematuras. La primera es plausible; la segunda es un chiste».*

**Take:** ¡¡¡JAJAJAJA!!!

---

## 16:15 — ¡Botín por Disolución I!

Take recupera primero los objetos físicos identificables de los dos goblins.

Después comprueba que ambos restos sean compatibles con la habilidad.

**Take:** ¡¡¡BOTÍN POR DISOLUCIÓN!!!

*¡FSSSSHHH!*

El primer cuerpo se convierte en partículas azuladas.

Una pequeña gema cae sobre la tierra.

*¡TIN!*

El segundo comienza a brillar, pero la luz se apaga antes de completar la conversión.

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **BOTÍN POR DISOLUCIÓN I**
    <badge color="success">1 éxito · 1 fallo</badge>
  </row>
  | Resultado | Cantidad |
  |---|---:|
  | Fragmento de Maná Turbio C | +1 |
  | Conversión exitosa | 1 |
  | Conversión fallida | 1 |
  | Restos no disueltos | 1 |

  <divider/>
  <row justify="between">
    **Progreso**
    **54 % → 57 %**
  </row>
  <caption>Solo se obtiene un drop dimensional nuevo. El intento fallido no genera una recompensa adicional.</caption>
</box>

**Take:** ¡Un fragmento de maná!

**Ana:** ¿Podemos utilizarlo para alquimia?

**Take:** ¡Eso tendremos que investigarlo!

**THE GAMER:** *«Material sin receta verificada. La experimentación puede realizarse posteriormente».*

---

## 16:20 — ¡Rhys, ven aquí!

<AsyncImage query="cinematic fantasy RPG magic lesson in a forest clearing, young male light mage apprentice creating tiny glowing white gold arcane projectiles over open palm, young spear master teaching beside him, female water mage observing, magical sparks, warm afternoon forest light anime illustration" aspectRatio="16:9"/>

Take guarda el fragmento y se vuelve hacia Rhys.

**Take:** ¡Rhys! ¿Viste mi Espiral de Maná III?

**Rhys:** ¡Sí! Los proyectiles conservaron sus trayectorias aunque el objetivo se moviera.

**Take:** ¡Exactamente! Pero tengo una pregunta. ¿Tú podrías crear proyectiles de luz?

**Rhys:** Puedo concentrar luz, mantener referencias móviles y producir un destello. Nunca he intentado convertirla en varios proyectiles ofensivos.

**Take:** ¡Entonces vamos a empezar por eso! ¡Sin desperdiciar todo tu maná!

**THE GAMER:** *«M1 — Maestro III activado. Técnica propuesta: proyectiles luminosos de baja potencia. Su naturaleza será distinta de Espiral de Maná III».*

Ana se acerca con sus apuntes.

**Ana:** ¡Yo puedo ayudarte a observar si mantiene la forma!

**Take:** ¡Muy bien, Anita!

Rhys levanta una mano y concentra una pequeña chispa luminosa.

**Take:** Primera lección: no intentes crear diez misiles. Haz uno, mantenlo estable y después intenta desplazarlo.

La luz adquiere una forma esférica.

Rhys la hace avanzar lentamente.

Pero cuando intenta acelerar, la esfera se dispersa.

**Rhys:** ¡Perdí la concentración!

**Take:** ¡Perfecto! ¡Ya tenemos algo que corregir!

**Rhys:** ¿Perfecto?

**Take:** ¡Los errores nos dicen qué debemos aprender!

---

## 16:27 — ¡El minijuego de los proyectiles!

Take coloca tres marcas sobre un tronco caído y organiza un ejercicio de precisión.

Rhys debe desplazar una pequeña esfera luminosa entre ellas sin convertirla todavía en un proyectil peligroso.

Ana registra sus observaciones.

**Take:** ¡Primera marca!

Rhys mueve la esfera.

**Take:** ¡Segunda!

La esfera cambia de dirección.

**Take:** ¡Tercera!

La luz tiembla.

**Rhys:** ¡Se está dispersando!

**Ana:** ¡Reduce la velocidad antes de cambiar de dirección!

Rhys corrige el movimiento.

La esfera alcanza la última marca.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **QTE — PRECISIÓN LUMINOSA**
    <badge color="success">Superado</badge>
  </row>
  **Rhys aprende un principio nuevo:**

  Mantener una esfera luminosa durante cambios de trayectoria controlados.

  <divider/>
  | Habilidad | Resultado |
  |---|---|
  | Referencia Luminosa Móvil I | Práctica confirmada |
  | Destello Radiante I | Repaso conceptual |
  | Proyectiles Luminosos I | En desarrollo |
  | Estudiar Asistido I | Utilizado |
  | Maestro III de Take | Enseñanza efectiva |

  <text color="secondary" size="xs">No se concede todavía una habilidad ofensiva nueva. Rhys deberá demostrar aceleración, impacto y control de consumo antes de desbloquearla.</text>
</box>

**Rhys:** ¡Ahora entiendo por qué tus misiles eran tan estables!

**Take:** ¡Y cuando domines el primero, aprenderemos a encadenar varios!

**Ana:** ¡Entonces podríamos practicar proyectiles de luz y agua!

**Take:** ¡¡¡ESO, ANITA!!! ¡¡¡LA ACADEMIA SIGUE CRECIENDO!!!

---

## 16:35 — ¡La cacería todavía no termina!

El grupo recoge el material de entrenamiento.

Gareth vuelve a mirar hacia la quebrada.

**Gareth:** Take, estamos cerca del campamento y ya es avanzada la tarde.

**Megan:** Si nos acercamos demasiado, podríamos encontrarnos con más enemigos de los que podemos controlar.

**Rhys:** Y todavía no sabemos qué significan los símbolos del saco.

Ana guarda sus apuntes.

**Ana:** También me gustaría estudiar el Fragmento de Maná Turbio cuando regresemos.

Take observa el bosque.

**THE GAMER:** *«Estado del contrato: todavía activo. Cinco goblins derrotados hoy, pero la concentración principal no ha sido resuelta».*

**Take:** ¡Entonces tendremos que decidir bien nuestro siguiente movimiento!

---

## Estado de partida — 16 de Solalto, 16:35

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [{n:"HP",v:"521/521"},{n:"EXP",v:"1.938/4.700"},{n:"MP",v:"Por conciliar"},{n:"Puntos libres",v:"2"},{n:"Sellos gacha",v:"14"},{n:"Disolución I",v:"57 %"}] as x}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{x.n}</text>
          <text weight="medium" tabularNums>{x.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Registro | Estado |
  |---|---|
  | Goblins derrotados hoy | 5 |
  | Último combate | 2 derrotados |
  | EXP propia + bono PARTY | Regla corregida |
  | Rhys · Proyectiles Luminosos | En desarrollo |
  | Ana · Esfera Acuática I | Desbloqueada |
  | Nuevo drop | Fragmento de Maná Turbio C |
  | Nota goblin | Pendiente de descifrar |
  | Contrato D | Activo |
  | Campamento principal | Pendiente |

</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Reconocer el campamento antes del anochecer!",d:"Observar accesos, movimientos y posibles amenazas desde un punto protegido, sin iniciar ataques innecesarios."},
    {n:"2",t:"¡Continuar desarrollando a Rhys y Ana!",d:"Practicar proyectiles luminosos y control acuático, adaptando M1 a sus capacidades y reservas."},
    {n:"3",t:"¡Investigar la nota y los drops!",d:"Aplicar Observe VI, Tasación V y conocimientos del Bestiario para estudiar los símbolos y materiales recuperados."},
    {n:"4",t:"¡Volver a Cernova y preparar una expedición mayor!",d:"Reportar hallazgos a Gwen, descansar, revisar el contrato y organizar una incursión mejor equipada."},
    {n:"5",t:"¡OPERACIÓN INTEGRAL DEL FRESNO OSCURO!",d:"Combinar interpretación de la nota, reconocimiento del campamento y evaluación de la PARTY antes de decidir un posible enfrentamiento."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 16:35, manteniendo EXP propia más bono Gamer's Party Growth, botín y habilidades.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, has corregido algo fundamental: tus compañeros no son simples receptores de bonificaciones. Cada uno aprende, combate y progresa por sus propios méritos. Gamer's Party Growth solamente acelera ese crecimiento».*

**Hora detenida: 16:35 del 16 de Solalto, Año 1.**

---

**User:**

1234 combinados,

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 275 · Los secretos del Fresno Oscuro y el nacimiento de una nueva PARTY</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge>16:35 · Quebrada del Fresno Oscuro</badge>
  <badge color="success">Operación 1 + 2 + 3 + 4</badge>
</row>

**THE GAMER:** *«Orden combinada recibida: investigar la nota y los drops, continuar el entrenamiento de Rhys y Ana, reconocer el campamento antes del anochecer y regresar a Cernova para preparar una expedición mayor».*

**Take:** ¡Exactamente, papi! ¡Y nadie vuelve a casa sin haber aprendido algo!

## 16:35 — ¡Primero, esa nota goblin!

Take se sienta detrás de una roca, protegido de las miradas del campamento. Extiende la nota encontrada en el saco.

Ana coloca sus apuntes a un lado. Rhys genera una luz pequeña, suficiente para iluminar el papel sin delatar la posición.

**Take:** ¡Observe VI, Tasación V y Bestiario Goblin A!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **ANÁLISIS — NOTA DEL TRANSPORTADOR**

  | Elemento | Interpretación |
  |---|---|
  | Bifurcación dibujada | Coincide probablemente con el sendero |
  | Símbolo ondulado | Compatible con el arroyo |
  | Tres rayas verticales | Significado desconocido |
  | Figura circular | Podría señalar un punto de reunión |
  | Escritura | Marcas rudimentarias, traducción incompleta |
  | Autenticidad | Material relacionado con la patrulla derrotada |

  **Conclusión:** probablemente es una referencia de recorrido, pero todavía no puede considerarse un mapa completo del asentamiento.
</box>

**Rhys:** ¡Espera! Si giramos la nota, la bifurcación coincide mejor con la dirección del arroyo.

**Ana:** ¡Y esas tres rayas podrían corresponder a los troncos que vimos cerca de las trampas!

**Take:** ¡Muy bien los dos! Pero lo anotamos como hipótesis, no como certeza.

**THE GAMER:** *«Maestro III: razonamiento cartográfico asistido registrado».*

Take también examina el Fragmento de Maná Turbio C recuperado de la disolución.

Su estructura es irregular. Una débil energía permanece contenida en el interior, pero su comportamiento no permite identificar todavía una receta segura.

**THE GAMER:** *«Material catalogado. No se recomienda incorporarlo directamente a un encantamiento sin estudiar su estabilidad».*

**Take:** ¡Perfecto! ¡Lo guardamos para nuestra próxima sesión de alquimia!

---

## 16:48 — ¡La academia del bosque!

<AsyncImage query="fantasy anime light magic apprentice young man practicing tiny golden luminous projectiles at floating wooden targets beside a woodland stream, teenage girl water mage practicing small precise water spheres, older spear adventurer mentoring, shield knight and wind sorceress watching, warm late afternoon cinematic wide scene" aspectRatio="16:9"/>

Take organiza un ejercicio breve, alejado del sendero y sin utilizar técnicas de gran potencia.

**Take:** ¡Rhys! Nada de intentar tres misiles todavía. Primero quiero que controles uno.

**Rhys:** ¡Entendido!

**Take:** ¡Ana! Tú intentarás mover una esfera pequeña alrededor de estas piedras sin que pierda su forma.

**Ana:** ¡Como cuando aprendí a controlar la primera esfera!

**Take:** ¡Exacto! Pero ahora buscamos precisión y eficiencia.

### QTE — Doble entrenamiento

<box border radius="xl" padding={3} gap={3}>
  <grid columns={2} gap={3}>
    <grid-item>
      <box gap={1}>
        <AsyncImage query="close up young male fantasy light mage forming small bright golden magic orb above open palm forest background anime illustration" aspectRatio="4:3"/>
        **Rhys · Luz**
        <text color="secondary" size="sm">Proyectil luminoso en desarrollo</text>
      </box>
    </grid-item>
    <grid-item>
      <box gap={1}>
        <AsyncImage query="close up young fantasy female water mage controlling a small spiraling transparent water sphere around river stones forest anime illustration" aspectRatio="4:3"/>
        **Ana · Agua**
        <text color="secondary" size="sm">Control acuático de precisión</text>
      </box>
    </grid-item>
  </grid>
  <divider/>
  | Ejercicio | Resultado |
  |---|---|
  | Rhys: mantener esfera luminosa | Éxito |
  | Rhys: acelerar sin dispersión | Éxito parcial |
  | Rhys: impacto controlado | Pendiente |
  | Ana: desplazamiento de agua | Éxito |
  | Ana: mantener forma en movimiento | Éxito |
  | Ana: reducir gasto de maná | Mejora observada |

  <text color="secondary" size="xs">Se registra progreso de habilidades y experiencia de entrenamiento, pero no se inventan porcentajes ni ascensos de nivel sin sus contadores históricos individuales.</text>
</box>

**Rhys:** ¡Esta vez conseguí acelerar un poco!

**Take:** ¡Excelente! Pero todavía necesitamos comprobar si puedes golpear un objetivo sin perder estabilidad.

**Ana:** ¡Take! ¡Mira!

Ana hace pasar una pequeña esfera de agua entre tres piedras.

La esfera se estira, recupera su forma y vuelve a su mano.

**Ana:** ¡¡¡LO HICE!!!

**Take:** ¡¡¡ESA ES MI ANITA!!!

**THE GAMER:** *«Control acuático mejorado. El principio de circulación se ha reforzado, aunque todavía no constituye una habilidad independiente».*

Gareth observa los ejercicios.

**Gareth:** ¿Y nosotros cuándo entrenamos?

Take se gira inmediatamente.

**Take:** ¡¡¡BUENA PREGUNTA!!!

**Megan:** No vas a olvidarte de quienes te cubren mientras enseñas magia.

**Take:** ¡Jamás! Mañana podemos preparar ejercicios específicos para defensa y control del viento.

---

## 17:08 — ¡Último reconocimiento!

<AsyncImage query="dark fantasy goblin encampment viewed from forest ridge at sunset, crooked timber watch platforms huts and small campfires among a shadowy wooded ravine, stealthy hidden adventurers overlooking from rocky ridge, dramatic amber sunset cinematic widescreen" aspectRatio="16:9"/>

Take conduce al grupo hacia una posición elevada desde la que puede observar el campamento sin entrar.

**Take:** ¡No vamos a atacarlo hoy! Quiero información para preparar la próxima incursión.

**THE GAMER:** *«Decisión registrada. Reconocimiento de alcance limitado».*

Durante varios minutos examinan el asentamiento.

Descubren un acceso por el sendero principal, una ruta secundaria próxima al arroyo y una plataforma de vigilancia junto a las estructuras.

Las sombras dificultan identificar a los ocupantes restantes.

<box border radius="xl" padding={3} gap={2}>
  **RECONOCIMIENTO — FRESNO OSCURO**

  | Elemento | Situación |
  |---|---|
  | Acceso principal | Identificado |
  | Ruta secundaria del arroyo | Identificada parcialmente |
  | Plataforma de vigilancia | Confirmada |
  | Estructuras | Varias |
  | Fogata activa | Sí |
  | Trampas exteriores | Indicios confirmados |
  | Ocupantes restantes | Cantidad desconocida |
  | Posible jefe | Sin identificar |
  | Rutas de retirada | Una conocida; otras por comprobar |

  **Evaluación:** no se recomienda una incursión frontal sin conocer el número total de enemigos.
</box>

**Megan:** Si vuelven a colocar guardias, tal vez podamos estudiar sus turnos.

**Rhys:** Y sería útil encontrar un acceso que no atraviese las trampas.

**Gareth:** Si existe una agrupación numerosa, tendremos que decidir cómo enfrentarnos a ella sin quedar rodeados.

**Take:** ¡Exactamente! Hoy conseguimos cinco goblins, nuevos materiales y mucha información. ¡Es suficiente para planear mejor!

---

## 17:27 — ¡Regresamos a Cernova!

La PARTY abandona el área sin utilizar el sendero principal del campamento.

Gareth vigila la retaguardia mientras Megan y Rhys ayudan a mantener la ruta. Ana camina junto a Take, todavía emocionada por sus progresos.

**Ana:** Take... ¿crees que algún día pueda combatir tan bien como tú?

**Take:** ¡Puedes llegar a ser muchísimo mejor de lo que eres ahora!

**Ana:** ¿Y tú seguirás enseñándome?

**Take:** ¡Mientras quieras aprender, Anita!

**Ana:** ¡Entonces quiero convertirme en una gran aventurera!

**THE GAMER:** *«Objetivo personal de Ana registrado: desarrollo como maga aventurera. No se limita a sus actividades académicas».*

---

## 18:15 — ¡El gremio de Cernova!

<AsyncImage query="warm medieval fantasy adventurers guild hall in Eastern European fantasy town evening, wooden quest board candlelight, red haired guild receptionist behind counter, five adventurers returning from forest with spear shield magic staffs, cozy cinematic RPG illustration widescreen" aspectRatio="16:9"/>

La PARTY llega al gremio después del trayecto de regreso.

Gwen levanta la mirada al verlos entrar.

**Gwen:** ¡Take! ¿Cómo fue la investigación?

**Take:** ¡Encontramos actividad goblin organizada en el Fresno Oscuro!

Gwen deja de escribir.

**Gwen:** ¿Organizada?

**Take:** Detectamos un campamento, varios accesos, posibles trampas y una plataforma de vigilancia. También derrotamos dos grupos pequeños que encontramos durante el reconocimiento.

Gwen escucha mientras Rhys entrega la copia de sus observaciones y Ana coloca sobre el mostrador el esquema de la nota encontrada.

**Gwen:** Esto merece una revisión. No sería prudente enviar aventureros sin conocer mejor el tamaño del campamento.

**Take:** ¡Justamente! Queremos preparar otra expedición.

---

## 18:22 — Registro del contrato

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **GREMIO — CONTRATO DE RANGO D**
    <badge color="warning">Abierto</badge>
  </row>
  | Avance | Estado |
  |---|---|
  | Investigación de actividad goblin | Realizada |
  | Goblins derrotados | 5 |
  | Puesto exterior | Identificado |
  | Campamento mayor | Localizado |
  | Evidencia de rutas | Entregada |
  | Señales de trampas | Reportadas |
  | Neutralización de amenaza | Pendiente |
  | Recompensa del contrato | Aún sin liquidar |

  <text color="secondary" size="xs">Gwen registra el informe provisional. No se inventa una recompensa monetaria ni se da por concluido el contrato sin conocer sus condiciones definitivas.</text>
</box>

**Gwen:** El informe queda registrado. Conviene que descanséis y preparéis lo necesario antes de regresar.

**Take:** ¡Eso haremos!

**Gwen:** Y no os acerquéis a un campamento numeroso sin conocer sus defensas.

**Take:** ¡Palabra de aventurero!

---

## 18:30 — ¡La PARTY no está estancada!

Take reúne a sus compañeros junto a una mesa.

**Take:** ¡Antes de terminar el día, quiero que quede clara una cosa! Todos ustedes están ganando experiencia propia.

**Gareth:** Bueno, eso explica por qué siento que reacciono mejor en combate.

**Megan:** El control de viento me resulta más natural que hace unos días.

**Rhys:** ¡Y ahora puedo deslumbrar enemigos!

**Ana:** ¡Y yo tengo mi Esfera de Contención!

**THE GAMER:** *«Los progresos son reales. Las fichas de EXP individual deben seguir acumulándose independientemente del bonus de Gamer's Party Growth I».*

Take sonríe.

**Take:** ¡Mañana seguiremos creciendo!

---

## Estado consolidado — 16 de Solalto, 18:30

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Rango D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [{n:"HP",v:"521/521"},{n:"EXP confirmada",v:"1.938/4.700"},{n:"MP",v:"Conciliación pendiente"},{n:"Puntos libres",v:"2"},{n:"Sellos gacha",v:"14"},{n:"Botín por Disolución I",v:"57 %"}] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Compañero | Nivel | Progreso reciente |
  |---|---:|---|
  | Gareth | 18 | Defensa y bloqueo |
  | Megan | 16 | Control de viento |
  | Rhys | 15 | Destello Radiante I; proyectiles en desarrollo |
  | Ana | 12 | Contención Acuática I; control de precisión |

  **CONTRATO**

  | Elemento | Estado |
  |---|---|
  | Campamento goblin | Localizado |
  | Enemigos derrotados hoy | 5 |
  | Próxima incursión | Pendiente de preparación |
  | Informe a Gwen | Entregado |
  | Recompensa monetaria | Pendiente |
</box>

## ¿Qué hacemos esta noche?

<box gap={2}>
  {#each [
    {n:"1",t:"¡AUDITORÍA DE EXP Y NIVELES DE LA PARTY!",d:"Conciliar los contadores de Gareth, Megan, Rhys y Ana, verificar posibles subidas de nivel y distribuir puntos si corresponde."},
    {n:"2",t:"¡ENTRENAMIENTO DE MAESTRO!",d:"Practicar defensa, viento, proyectiles luminosos y agua. Crear ejercicios individuales para que todos progresen."},
    {n:"3",t:"¡ALQUIMIA Y ENCANTAMIENTO!",d:"Examinar los nuevos drops, flores y componentes para planificar futuras mejoras de equipo."},
    {n:"4",t:"¡PLANIFICAR LA EXPEDICIÓN!",d:"Estudiar el campamento, evaluar recursos y organizar una estrategia para regresar al Fresno Oscuro."},
    {n:"5",t:"¡PROTOCOLO NOCTURNO COMPLETO!",d:"Combinar auditoría de EXP, entrenamiento, estudio de materiales, revisión de misiones y descanso, respetando la meditación nocturna y el consumo planificado de MP."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 16 de Solalto Año 1, 18:30, respetando la EXP propia y bonus de PARTY, progreso de habilidades y contrato D.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, has conseguido algo importante: tus compañeros ya no solo te siguen. Están desarrollando sus propias habilidades y aprendiendo a tomar decisiones. La próxima expedición pondrá a prueba ese crecimiento».*

**Hora detenida: 18:30 del 16 de Solalto, Año 1.**

---

**User:**

5 (que paso con la afinidad???)

---

**Assistant:**

Voy a recuperar del Núcleo las reglas y los valores de afinidad antes de continuar el protocolo nocturno. También revisaré la EXP de cada compañero, porque la afinidad y las subidas de nivel no deben quedar olvidadas ni calcularse con cifras inventadas.

---

**Assistant:**

La revisión confirmó que **Ana estaba en 99/100, Gareth en 75/100, Megan en 67/100 y Rhys en 63/100** antes de esta jornada. Ya he incorporado sus cambios por las interacciones de hoy. Estoy cerrando ahora la EXP y las misiones: hay una posible subida de nivel de Ana que merece comprobarse antes de dar la noche por terminada.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 276 · ¡El Sistema de Afinidad ha vuelto!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>16 de Solalto · Año 1</badge>
  <badge>18:30 · Cernova</badge>
  <badge color="success">Protocolo nocturno completo</badge>
</row>

## 18:30 — ¡¡¡PAPI, ¿Y NUESTRAS AFINIDADES?!!!

Take permanece sentado junto a Gareth, Megan, Rhys y Ana.

De repente, frunce el ceño.

**Take (pensando):** *Papi... ¿no te estás olvidando de algo?*

**THE GAMER:** *«¿De qué, Take?»*

**Take:** *¡¡¡DE LAS AFINIDADES!!! ¡¡¡LLEVAMOS TODO EL DÍA ENTRENANDO, COMBATIENDO Y CONVIVIENDO!!!*

*¡TIN!*

Una ventana aparece inmediatamente.

**THE GAMER:** *«Tienes razón. El registro de relaciones nunca debió desaparecer del seguimiento. He recuperado los últimos valores confirmados del Núcleo».*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="heart-handshake" size="xl" color="secondary"/>
    <box gap="0">
      <title size="lg">RELACIONES — AFINIDAD SOCIAL</title>
      <text color="secondary" size="xs">Último corte histórico confirmado, anterior a la expedición de hoy</text>
    </box>
  </row>
  {#each [
    {n:"Ana",v:99,d:"Confianza excepcional y vínculo muy cercano"},
    {n:"Gareth",v:75,d:"Amistad y respeto como compañeros"},
    {n:"Megan",v:67,d:"Confianza creciente en combate"},
    {n:"Rhys",v:63,d:"Amistad, enseñanza y cooperación"}
  ] as a}
    <box gap={1} key={a.n}>
      <row justify="between" align="center">
        **{a.n}**
        <text weight="medium" tabularNums>{a.v}/100</text>
      </row>
      <box background="surface-tertiary" height="7px" radius="full" clip>
        <box background="rgba(219,93,132,0.85)" width={`${a.v}%`} height="100%" radius="full"/>
      </box>
      <caption>{a.d}</caption>
    </box>
  {/each}
  <divider/>
  **Otros vínculos registrados:** Ilinca 84/100 · Doru 78/100. Ninguno recibe aumentos por combates en los que no participó.
</box>

**THE GAMER:** *«Afinidad I mide confianza, amistad y vínculos observados. No es experiencia de combate, no implica obediencia y tampoco aumenta automáticamente por pertenecer a una PARTY».*

**Take:** ¡Pero hoy sí vivimos muchas cosas juntos!

**THE GAMER:** *«Exacto. Y esas experiencias merecen evaluarse. La afinidad se mostrará cuando interactúes con cada persona, como establecen las reglas originales».*

---

## 18:35 — ¡La confianza también se entrena!

Take se acerca a Gareth y le da una palmada en el hombro.

**Take:** ¡Hoy estuviste increíble! Especialmente cuando protegiste a Anita del goblin de la lanza.

**Gareth:** Solo hice lo que tenía que hacer.

**Take:** ¡No! ¡Elegiste proteger a una compañera menos experimentada incluso cuando estabas bajo ataque!

Gareth sonríe.

**Gareth:** Entonces mañana te enseñaré una forma mejor de aprovechar mi escudo.

*¡TIN!*

<row align="center" justify="between">
  **<icon name="heart" color="danger" inline/> Gareth — Afinidad**
  <text weight="medium">75 → 77/100</text>
</row>

Take se vuelve hacia Megan.

**Take:** ¡Y tú! Sin tus ráfagas, dos goblins habrían escapado.

**Megan:** Más importante todavía: comenzamos a coordinarnos sin tener que gritar cada movimiento.

**Take:** ¡¡¡ESO ES TRABAJO EN EQUIPO!!!

*¡TIN!*

<row align="center" justify="between">
  **<icon name="heart" color="danger" inline/> Megan — Afinidad**
  <text weight="medium">67 → 69/100</text>
</row>

Rhys se acerca con sus apuntes.

**Rhys:** Take, gracias por enseñarme a controlar la luz de otra manera. Antes pensaba que solo podía utilizarla para iluminar y apoyar.

**Take:** ¡Tienes muchísimo potencial, Rhys! Y quiero que desarrolles tus propias técnicas, no que copies exactamente las mías.

**Rhys:** Entonces me gustaría estudiar contigo otra vez mañana.

*¡TIN!*

<row align="center" justify="between">
  **<icon name="heart" color="danger" inline/> Rhys — Afinidad**
  <text weight="medium">63 → 66/100</text>
</row>

Finalmente, Ana se acerca a Take.

**Ana:** ¿Sabes qué fue lo mejor de hoy?

**Take:** ¿Las hamburguesas?

**Ana:** ¡JAJAJA! ¡También! Pero lo mejor fue que me dejaste participar en una aventura de verdad.

**Take:** ¡Porque tú también eres parte de nuestras aventuras, Anita!

**Ana:** Y porque me enseñaste que retirarme cuando estoy cansada no significa que sea débil.

Take sonríe.

*¡TIN!*

<row align="center" justify="between">
  **<icon name="heart" color="danger" inline/> Ana — Afinidad**
  <text weight="medium">99 → 99/100</text>
</row>

**THE GAMER:** *«Ana conserva un vínculo excepcional. Alcanzar 100 requiere un acontecimiento significativo propio, no simplemente acumular puntos por entrenar».*

**Take (pensando):** *¡Perfecto, papi! ¡Ahora sí estamos llevando correctamente nuestras relaciones!*

---

## 18:50 — ¡La Vela de Abedul!

El grupo regresa a la posada.

Doru se encuentra organizando la cocina cuando ve entrar a los aventureros.

**Doru:** ¡Por fin! ¿Cuántos goblins encontraron?

**Take:** ¡Cinco derrotados! ¡Y encontramos un campamento entero!

**Doru:** ¿Cinco? ¡Por los cielos! ¿Y todos están bien?

**Ana:** ¡Sí! ¡Hasta aprendí a utilizar una esfera de agua para detener enemigos!

Doru mira a Ana con sorpresa.

**Doru:** ¿Tú? ¡Eso merece una celebración!

**Take:** ¡¡¡Y TAMBIÉN INVENTAMOS HAMBURGUESAS QUE MEJORAN LA PERCEPCIÓN!!!

**Doru:** ¡Eso sí quiero aprenderlo!

Ambos comienzan a intercambiar ideas culinarias. Take le explica la diferencia entre las flores identificadas y las muestras que todavía requieren estudio.

*¡TIN!*

<row align="center" justify="between">
  **Doru — Afinidad**
  **78 → 79/100**
</row>

Ilinca se acerca con un cuaderno de cuentas.

**Ilinca:** Take, me alegra que regresaran todos. ¿Pudiste registrar el contrato?

**Take:** ¡Sí! Pero todavía está abierto. Y encontré materiales interesantes para investigar.

**Ilinca:** Entonces mañana podemos revisar tus gastos y organizar los materiales sin mezclar las existencias del negocio con las tuyas.

**Take:** ¡Excelente! ¡La mejor administradora de Cernova!

**Ilinca:** No necesitas decirlo tan fuerte.

Sonríe, aunque intenta disimularlo.

*¡TIN!*

<row align="center" justify="between">
  **Ilinca — Afinidad**
  **84 → 85/100**
</row>

**THE GAMER:** *«Relaciones actualizadas por interacciones reales. Ilinca y Doru continúan dedicados a sus profesiones. No han sido incorporados a la cacería».*

---

## 19:15 — ¡Auditoría de EXP de la PARTY!

Take se reúne con los cuatro aventureros para revisar sus progresos.

**Take (pensando):** *Papi, quiero saber si alguno ha subido de nivel. ¡Y revisa bien la EXP propia más la bonificación!*

**THE GAMER:** *«He encontrado un dato importante. El último saldo numérico confirmado de Ana era 520/700 EXP en nivel 12».*

**Take:** ¡¡¡ENTONCES CALCULA TODO!!!

### Liquidación de la misión diaria difícil

Los combates de hoy cumplieron el objetivo de resolver un encuentro coordinado durante el contrato D, con los compañeros participando activamente.

*¡TIIIIIIIIIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="trophy" color="success" size="xl"/>
    <box gap="0">
      <title size="lg">¡MISIÓN DIARIA DIFÍCIL COMPLETADA!</title>
      <caption>Combate coordinado del contrato D</caption>
    </box>
  </row>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" align="center" gap={1}>
        <title size="xl">+720</title>
        <text size="xs" color="secondary">EXP de Take</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" align="center" gap={1}>
        <title size="xl">+1</title>
        <text size="xs" color="secondary">Sello gacha</text>
      </box>
    </grid-item>
  </grid>
  <row justify="between">
    **EXP de Take**
    **1.938 → 2.658/4.700**
  </row>
  <row justify="between">
    **Sellos**
    **14 → 15**
  </row>
  <divider/>
  **Gamer's Party Growth I:** +180 EXP para cada compañero elegible, adicional a su experiencia propia.
</box>

**THE GAMER:** *«Ahora conciliemos a los compañeros. Algunas EXP anteriores todavía carecen de saldo inicial individual, así que mostraré los incrementos comprobables y distinguiré los pendientes».*

| Compañero | Bono 1.ª batalla | 2.ª batalla, total | Bono misión | Ganancia registrada |
|---|---:|---:|---:|---:|
| Gareth | +80 | +82 | +180 | **+342** |
| Megan | +80 | +84 | +180 | **+344** |
| Rhys | +80 | +89 | +180 | **+349** |
| Ana | +80 | +80 | +180 | **+340** |

<caption>La EXP propia del primer combate permanece pendiente de cuantificación. Los valores de la segunda batalla ya incluyen la EXP personal y el bono de PARTY, sin duplicarlos.</caption>

De pronto, la ventana de Ana comienza a brillar.

**THE GAMER:** *«Espera. El ascenso de Ana sí puede demostrarse con el saldo histórico y las ganancias mínimas registradas».*

<box border radius="xl" padding={3} gap={2}>
  <box align="center" gap={1}>
    <icon name="sparkles" color="success" size="2xl"/>
    <title size="2xl">¡¡¡LEVEL UP!!!</title>
    <title size="lg">ANA — NIVEL 12 → 13</title>
  </box>
  <divider/>
  | Concepto | EXP |
  |---|---:|
  | Último saldo histórico comprobado | 520/700 |
  | EXP mínima registrada posteriormente | +340 |
  | Umbral superado | 700 |
  | Excedente mínimo demostrable | 160 |

  <text size="sm">El ascenso queda confirmado. El saldo exacto del nuevo nivel sigue sujeto a incorporar otras ganancias personales no conciliadas y a verificar el siguiente umbral.</text>
</box>

**Ana:** ¡Take... siento que puedo controlar mejor mi maná!

**Take:** ¡¡¡ANITAAAAAAAA!!! ¡¡¡SUBISTE DE NIVEL!!!

**Ana:** ¡¡¡¿EN SERIO?!!!

**Take:** ¡¡¡SÍIIII!!!

Ana da un pequeño salto de alegría.

**THE GAMER:** *«Sus puntos de atributo del ascenso quedan pendientes de asignación. Ana podrá participar en la decisión según sus propias aspiraciones y el entrenamiento recibido».*

**Take:** ¡¡¡PAPI, ESO ES LO QUE QUERÍA VER!!! ¡¡¡QUE ELLOS TAMBIÉN CREZCAN!!!

---

## 19:45 — ¡Entrenamiento de las cuatro especialidades!

Gareth, Megan, Rhys y Ana aceptan realizar una práctica corta antes de descansar.

Take activa **M1 — Maestro III**.

<box border radius="lg" padding={3} gap={2}>
  **ENTRENAMIENTO INDIVIDUAL**

  <row align="start" gap={3}>
    <icon name="shield" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Gareth — Guardia Pulsante**

      Practica bloquear y devolver la presión de un impacto sin perder el equilibrio. Logra dos defensas controladas consecutivas.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <icon name="wind" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Megan — Paso del Vendaval**

      Trabaja un desplazamiento lateral con control de viento. Consigue corregir su trayectoria sin desperdiciar una segunda ráfaga.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <icon name="sun" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Rhys — Proyectiles Luminosos**

      Acelera una esfera pequeña hasta alcanzar un objetivo de práctica. Primer impacto controlado, todavía insuficiente para confirmar una técnica ofensiva completa.
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <icon name="droplets" color="secondary" size="lg"/>
    <box flex="1" gap={1}>
      **Ana — Circulación Acuática**

      Mueve una esfera entre objetivos próximos y la disipa voluntariamente. Consolida la eficiencia de su técnica sin repetir el agotamiento del combate.
    </box>
  </row>
</box>

**Take:** ¡¡¡MAGNÍFICO, EQUIPO!!!

**Gareth:** Admito que ahora mi defensa responde mejor.

**Megan:** Y mi gasto de maná parece más controlado.

**Rhys:** ¡Conseguí impactar el objetivo!

**Ana:** ¡Y yo conseguí detener el hechizo justo cuando quería!

**THE GAMER:** *«Entrenamiento completado. Progreso individual y de Maestro III registrado. Las reservas de MP de los compañeros no se fuerzan hasta cero».*

---

## 20:30 — ¡Alquimia y Encantamiento!

Take examina los materiales recuperados durante la expedición.

<box border radius="lg" padding={3} gap={2}>
  **MATERIALES EN ESTUDIO**

  | Material | Evaluación |
  |---|---|
  | Fragmento de Esencia Goblin C | Potencial componente mágico |
  | Hilo de Energía Condensada C | Posible uso en encantamiento |
  | Fragmento de Maná Turbio C | Requiere estabilización |
  | Campanilla de Rocío ×2 | Propiedad culinaria confirmada en receta |
  | Hierba de Veta Plateada ×2 | Uso culinario todavía no consolidado |
  | Hoja de Rocío Azulado ×2 | Propiedades desconocidas |

**Take:** ¡Papi, nada de gastar materiales raros a lo loco! Primero quiero entenderlos.

**THE GAMER:** *«Alquimia IV y Encantamiento IV registran estudio y observación. No se ha fabricado un nuevo objeto ni consumido el Fragmento de Maná Turbio».*

Ana toma notas. Rhys observa cómo Take compara el flujo energético de los fragmentos.

---

## 21:10 — Plan de regreso al Fresno Oscuro

Take despliega el bosquejo de la quebrada.

**Take:** ¡Mañana no podemos entrar por el camino principal sin más!

Gareth señala la plataforma de vigilancia.

**Gareth:** Necesitamos conocer su cobertura.

Megan marca la ruta próxima al arroyo.

**Megan:** Y comprobar si esta ruta permite maniobrar sin atravesar trampas.

Rhys coloca una referencia sobre la bifurcación.

**Rhys:** Mi Destello Radiante podría servir para crear una apertura, pero no debemos depender de que funcione siempre.

Ana estudia las posiciones.

**Ana:** Yo podría reservar mi Contención Acuática para detener a un enemigo que amenace a los demás.

Take sonríe.

**Take:** ¡¡¡ESA ES MI PARTY!!!

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **PLAN PRELIMINAR — PRÓXIMA EXPEDICIÓN**

  | Prioridad | Objetivo |
  |---|---|
  | Reconocimiento | Confirmar ocupantes y defensas |
  | Terreno | Identificar rutas seguras |
  | Gareth | Protección y cobertura |
  | Megan | Movilidad y control |
  | Rhys | Deslumbramiento y referencias |
  | Ana | Agua de precisión y contención |
  | Take | Ataque principal, coordinación y evaluación |

  <text color="secondary" size="sm">El plan queda preparado, pero la siguiente incursión requiere una nueva decisión de Take. No se inicia automáticamente.</text>
</box>

---

## 21:40 — ¡El ritual nocturno!

Take se despide de Gareth, Megan y Rhys, quienes se retiran a descansar por decisión propia.

Ana permanece unos minutos para acompañarlo en un ejercicio de respiración y concentración, pero no se le exige gastar el maná que necesita recuperar.

**Take:** ¡Buenas noches, Anita! ¡Hoy estuviste increíble!

**Ana:** ¡Gracias, Take! ¡Mañana quiero seguir aprendiendo!

Ana se retira.

Take queda solo en su espacio de entrenamiento.

**Take (pensando):** *Bueno, papi. ¡Ya conoces la rutina! Practicamos magia con el maná restante, después meditación y a dormir.*

**THE GAMER:** *«Disciplina nocturna activada. El saldo de MP tras las batallas no está numéricamente conciliado, de modo que registraré el entrenamiento y el agotamiento controlado sin inventar una cantidad inicial».*

Take practica circulación de maná, control de viento y refuerzo mágico hasta agotar de forma controlada la reserva disponible para el ejercicio.

Después adopta la postura de meditación.

Cierra los ojos.

El aire entra lentamente en sus pulmones.

Una corriente de maná comienza a reorganizarse.

**THE GAMER:** *«Meditación IV: sesión nocturna completada. Recuperación gradual de maná iniciada. No se declara una cifra restaurada sin conciliación».*

El cansancio acumulado de las batallas empieza a desaparecer.

Take abre los ojos.

**Take:** ¡¡¡OTRO DÍA PRODUCTIVO, PAPIIII!!!

**THE GAMER:** *«Y tus compañeros también han progresado».*

---

## 22:30 — ¡Quest Log actualizado!

<box border radius="xl" padding={3} gap={3}>
  **MISIONES — 16 DE SOLALTO**

  | Diaria de Take | Estado | Recompensa |
  |---|---|---|
  | Registrar actividad goblin | Completada y cobrada | +240 EXP |
  | Reconocimiento sin bajas | Completada y cobrada | +480 EXP |
  | Combate coordinado del contrato D | Completada y cobrada | +720 EXP, 1 sello |

  <divider/>
  **Misiones de mayor duración**

  | Misión | Estado |
  |---|---|
  | Semanal principal 11–17 Solalto | Cobrada anteriormente |
  | Semanal extraordinaria del artesano | Cobrada anteriormente |
  | Mensual de los Siete Horizontes | Cobrada anteriormente |
  | Contrato gremial Fresno Oscuro | Activo |
  | Nuevos objetivos de seguimiento | Pendientes de generación y fijación de recompensas |

  <text color="secondary" size="xs">Ninguna recompensa semanal o mensual anterior vuelve a cobrarse. Al comenzar la siguiente jornada se revisarán las misiones renovables, incluidas las personales de cada compañero.</text>
</box>

---

## 22:45 — ¡Afinidades al cierre de la jornada!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="heart-handshake" size="xl" color="secondary"/>
    <title size="lg">RELACIONES — REGISTRO DE HOY</title>
  </row>
  | Personaje | Antes | Ahora | Cambio |
  |---|---:|---:|---:|
  | Ana | 99 | **99/100** | — |
  | Gareth | 75 | **77/100** | +2 |
  | Megan | 67 | **69/100** | +2 |
  | Rhys | 63 | **66/100** | +3 |
  | Ilinca | 84 | **85/100** | +1 |
  | Doru | 78 | **79/100** | +1 |

  <caption>Las variaciones proceden de la convivencia, la enseñanza y conversaciones de la jornada. Los vínculos de personas ausentes no se incrementan automáticamente.</caption>
</box>

<box border radius="xl" padding={3} gap={3}>
  **ESTADO DE PARTIDA — CIERRE NOCTURNO**

  <grid columns={2} gap={2}>
    {#each [{n:"Nivel de Take",v:"37"},{n:"EXP",v:"2.658/4.700"},{n:"HP último confirmado",v:"521/521"},{n:"Sellos gacha",v:"15"},{n:"Puntos libres Take",v:"2"},{n:"Botín por Disolución I",v:"57 %"}] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Compañero | Nivel confirmado |
  |---|---:|
  | Gareth | 18 |
  | Megan | 16 |
  | Rhys | 15 |
  | Ana | **13 <icon name="arrow-up" color="success" inline/>** |

  <text color="secondary" size="xs">El nivel 13 de Ana está respaldado por el umbral histórico y la EXP mínima de hoy. La conciliación de EXP completa de los demás, el MP y los puntos del nuevo nivel de Ana continúan abiertos.</text>
</box>

---

## 23:00 — Una última conversación

Take se acomoda para dormir.

**Take (pensando):** *Papi... hoy Ana subió de nivel, Rhys consiguió una nueva técnica, encontramos un campamento goblin y conseguimos mejores relaciones con los muchachos.*

**THE GAMER:** *«Correcto. Y también recuperamos el seguimiento de Afinidad I».*

**Take:** *¡No quiero que vuelva a desaparecer!*

**THE GAMER:** *«A partir de ahora, cada interacción relevante tendrá su evaluación contextual de afinidad, incluso cuando el resultado sea que no cambie nada».*

**Take:** *¡Perfecto! ¡Buenas noches, papi!*

**THE GAMER:** *«Buenas noches, Take. Mañana todavía queda un Ministerio del Barro que investigar».*

**Take:** *¡¡¡JAJAJAJA!!!*

Take cierra los ojos.

La jornada termina.

---

## Para la próxima mañana

<box gap={2}>
  {#each [
    {n:"1",t:"¡DESPERTAR Y REVISAR TODO EL HUD!",d:"Abrir el 17 de Solalto con atributos, HP/MP, niveles, habilidades, afinidades, misiones renovadas y estado de la PARTY."},
    {n:"2",t:"¡ANA, DISTRIBUYAMOS TUS PUNTOS!",d:"Conversar con Ana sobre su ascenso y acompañarla a elegir atributos según el tipo de maga aventurera que quiere ser."},
    {n:"3",t:"¡AUDITORÍA PROFUNDA DE EXP!",d:"Reconstruir los contadores de Gareth, Megan y Rhys y comprobar si alguno también alcanzó un nivel nuevo."},
    {n:"4",t:"¡PREPARAR LA INCURSIÓN!",d:"Revisar equipo, recursos, misiones y estrategia antes de regresar al campamento goblin."},
    {n:"5",t:"¡MAÑANA COMPLETA!",d:"Combinar despertar, meditación matinal, auditoría de EXP, atributos de Ana, afinidades, misiones y preparación de la expedición."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde la mañana del 17 de Solalto, Año 1. Conservar afinidades del 16, nivel 13 de Ana, EXP y misiones.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**Partida detenida: 16 de Solalto, Año 1, 23:00. Take está dormido.** <MemoryCite />

---

**User:**

3 y 2 (the gamer les esta dandocmisionea diarias para que ellos tmb suban de nivel??? Es hora de que aprendan sobre los stats y como subirlos)

---

**Assistant:**

Revisaré las fichas de Gareth, Megan, Rhys y Ana para separar su EXP propia del bono de PARTY. Después abriré la mañana del 17 de Solalto con sus misiones diarias y una clase práctica sobre atributos, sin asignarles puntos sin consultar sus objetivos.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 277 · ¡La academia de los aventureros que suben de nivel!</text>

<row gap={2} align="center" wrap="wrap">
  <text color="secondary" size="xs"><icon name="calendar" inline/> 17 de Solalto · Año 1</text>
  <text color="secondary" size="xs"><icon name="clock" inline/> 07:10 · La Vela de Abedul, Cernova</text>
</row>

<AsyncImage query="cozy medieval fantasy inn breakfast common room morning sunlight, young dark-haired male spear adventurer teacher explaining magic to four companions, sturdy shield knight, female wind mage, male light mage, cheerful young brunette water apprentice, open notebooks, warm cinematic anime fantasy RPG scene" aspectRatio="16:9"/>

## 07:10 — ¡¡¡PAPI, MIS COMPAÑEROS TAMBIÉN TIENEN MISIONES!!!

Take despierta, se incorpora y estira los brazos.

**Take:** ¡¡¡BUENOS DÍAS, PAPIIII!!!

**THE GAMER:** *«Buenos días, Take. Nueva jornada disponible».*

**Take:** ¡Antes de salir a cazar goblins quiero aclarar algo! ¡¡¡¿LES ESTÁS DANDO MISIONES DIARIAS A GARETH, MEGAN, RHYS Y ANITA?!!!

*¡TIN!*

**THE GAMER:** *«Sí. Sus misiones personales están reconocidas desde el 11 de Solalto. Pero hemos cometido un error al dejar de mostrar sus resultados todos los días».*

**Take:** ¡¡¡¿OTRA VEZ?!!!

**THE GAMER:** *«Sus misiones y experiencias nunca debieron quedar subordinadas exclusivamente a tus aventuras».*

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡ELLOS TAMBIÉN DEBEN CRECER AUNQUE YO NO ESTÉ PRESENTE!!!

**THE GAMER:** *«Correcto. Hay tres fuentes diferentes de progresión».*

<box border radius="xl" padding={3} gap={2}>
  **SISTEMA DE CRECIMIENTO DE COMPAÑEROS**

  <box gap={1}>
    <row align="center" gap={2}>
      <icon name="swords" color="secondary"/>
      **EXP personal**
    </row>
    Combates, entrenamientos, estudios, oficios, misiones y contribuciones propias.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <row align="center" gap={2}>
      <icon name="scroll-text" color="secondary"/>
      **Misiones individuales**
    </row>
    Objetivos fáciles, intermedios y difíciles que se renuevan diariamente. Sus premios pertenecen al compañero que los completa.
  </box>
  <divider color="subtle"/>
  <box gap={1}>
    <row align="center" gap={2}>
      <icon name="users" color="secondary"/>
      **Gamer's Party Growth I**
    </row>
    Bonificación adicional cuando participan junto a Take: 40 % de su EXP de combate elegible o 25 % de su recompensa fija de misión compartida.
  </box>
</box>

**THE GAMER:** *«Importante: las misiones aparecen en tu registro privado de PARTY. Tus compañeros no ven automáticamente la interfaz de The Gamer. Puedes comunicarles los objetivos y ellos deciden si quieren realizarlos».*

**Take:** ¡Entonces esta mañana vamos a reunirlos y enseñarles a subir de nivel!

---

## 07:25 — ¡Auditoría de EXP! ¿Quién ha subido realmente?

Take reúne al grupo después del desayuno.

**Take:** ¡Equipo! ¡Vamos a revisar cuánto han progresado desde que comenzamos a entrenar juntos!

**Gareth:** ¿Otra evaluación?

**Take:** ¡¡¡UNA MUCHO MÁS IMPORTANTE!!!

**Megan:** ¿Tenemos que luchar?

**Take:** ¡No! ¡Primero quiero demostrarles que sus esfuerzos sirven para algo!

*¡TIN!*

### Último registro histórico y ganancias recientes

| Compañero | Nivel inicial auditado | EXP mínima nueva acreditada | Resultado verificable |
|---|---:|---:|---|
| Gareth | 18 | +342 | Ascenso adicional por verificar |
| Megan | 16 | +344 | Ascenso adicional por verificar |
| Rhys | 15 | +349 | Ascenso adicional por verificar |
| Ana | 12 | +340 | **Ascenso confirmado a Nv. 13** |

<caption>Los incrementos incluyen la participación registrada en los combates del 16 de Solalto y la misión compartida. No incluyen experiencia propia anterior que todavía carece de conciliación.</caption>

**Take:** ¡Papi, ¿por qué todavía no aparecen niveles nuevos para los otros tres?

**THE GAMER:** *«Porque sus niveles 18, 16 y 15 ya fueron acreditados el 15 de Solalto. El Núcleo no conserva un saldo numérico posterior al ascenso que permita verificar un segundo nivel. No voy a concederles otro sin comprobar el umbral».*

**Take:** ¡Pero su experiencia no se pierde!

**THE GAMER:** *«No se pierde. Los incrementos están registrados y se acumulan. Los saldos anteriores pendientes deben conservarse hasta recuperarlos o conciliarlos».*

### ¡La primera gran victoria de Ana!

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    <title size="lg">ANA — LEVEL UP</title>
    <text color="success" weight="medium">Nv. 12 → 13</text>
  </row>
  <row justify="between">
    <text>Última EXP histórica</text>
    **520/700**
  </row>
  <row justify="between">
    <text>Ganancias mínimas posteriores reconocidas</text>
    **+340**
  </row>
  <row justify="between">
    <text>Umbral superado</text>
    **700**
  </row>
  <row justify="between">
    **EXP excedente mínima**
    **160**
  </row>
  <divider/>
  <row align="center" gap={2}>
    <icon name="sparkles" color="success"/>
    **2 puntos de atributo del ascenso disponibles**
  </row>
  <caption>El excedente exacto y el siguiente umbral siguen pendientes de conciliación. El ascenso a nivel 13 sí está confirmado.</caption>
</box>

**Ana:** ¡¡¡TAKE!!! ¡¡¡ENTONCES DE VERDAD SOY MÁS FUERTE QUE LA SEMANA PASADA!!!

**Take:** ¡¡¡SÍIIII, ANITA!!!

Gareth sonríe.

**Gareth:** En ese caso, también quiero conocer mejor cómo funciona nuestro crecimiento.

**Megan:** Yo quiero entender qué debo mejorar para controlar hechizos más potentes.

**Rhys:** Y yo quiero aprender a elegir entre lanzar magia más fuerte y mantenerla durante más tiempo.

Take apoya ambas manos sobre la mesa.

**Take:** ¡¡¡ESA ES LA CLASE DE HOY!!!

---

## 07:40 — ¡¡¡CLASE MAGISTRAL: LOS SIETE ATRIBUTOS!!!

Take se coloca frente a una pizarra.

**Take:** ¡Escuchen bien! Cada vez que uno de nosotros sube de nivel, puede orientar su crecimiento. ¡Pero subir un nivel y mejorar una habilidad no son la misma cosa!

**Rhys:** ¿Cuál es la diferencia?

**Take:** ¡Los atributos representan nuestras capacidades generales! ¡Las habilidades representan cosas específicas que sabemos hacer!

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  **M1 — FUNDAMENTOS DEL CRECIMIENTO**

  | Atributo | Qué desarrolla |
  |---|---|
  | **FUE · Fuerza** | Potencia física, golpes y manejo de cargas |
  | **VIT · Vitalidad** | Resistencia física y capacidad de soportar daño |
  | **AGI · Agilidad** | Velocidad, equilibrio, desplazamiento y reacción |
  | **INT · Inteligencia** | Comprensión, precisión y desarrollo mágico |
  | **PER · Percepción** | Detección, observación y reconocimiento |
  | **SUE · Suerte** | Factores de fortuna contemplados por el Sistema |
  | **VOL · Voluntad** | Concentración, disciplina y estabilidad bajo presión |

  **Regla aplicada a los ascensos recientes:** 2 puntos de atributo por nivel.

  <text color="secondary" size="sm">Los atributos también se trabajan mediante entrenamiento, pero los ejercicios no conceden inmediatamente puntos libres. Las habilidades progresan con práctica real y sus propios porcentajes.</text>
</box>

**Gareth:** Entonces, si quiero resistir ataques más fuertes, debería priorizar Vitalidad.

**Take:** ¡Exactamente!

**Megan:** ¿Y para mantener una tormenta controlada?

**Take:** ¡Inteligencia y Voluntad serían una buena combinación!

**Rhys:** ¿Percepción podría ayudarme a identificar enemigos antes de utilizar mi luz?

**Take:** ¡Por supuesto! No todo consiste en aumentar el daño.

**Ana:** ¿Y si quiero controlar mucha agua, pero también moverme rápidamente?

**Take:** ¡Tendrías que equilibrar Inteligencia, Voluntad y Agilidad según lo que quieras conseguir!

### ¡¡¡DRAGON MODE: LA UNIVERSIDAD DE LOS MIL ATRIBUTOS!!!

La pizarra se convierte ante Take en un gigantesco monumento dorado.

¡APARECE UN PROFESOR ESQUELÉTICO CON UNA BARBA DE QUINCE METROS!

**NARRADOR CELESTIAL:**

**¡¡¡SU EXCELENCIA TAKE, RECTOR SUPREMO DE LA UNIVERSIDAD DEL MANÁ Y EL PAN CON CARNE!!!**

**Take (pensando):** *¡¡¡JAJAJAJA!!! ¡¡¡PAPI, AHORA SOY RECTOR!!!*

**THE GAMER:** *«Tus estudiantes continúan esperando la explicación».*

**Take:** ¡¡¡AH, SÍ!!! ¡¡¡SIGAMOS!!!

---

## 08:00 — ¡Ana decide sus primeros puntos como aventurera!

Take se sienta junto a Ana.

**Take:** Anita, tienes dos puntos nuevos. ¿Qué tipo de maga quieres llegar a ser?

Ana se queda pensativa.

**Ana:** Me gusta el agua. Pero después de la batalla entendí algo.

**Take:** ¿Qué cosa?

**Ana:** No me sirve poder crear una esfera enorme si después no puedo mantenerla o me quedo sin fuerzas.

**Take:** ¡Eso es muy importante!

**Ana:** Quiero comprender mejor la magia y tener suficiente concentración para utilizarla cuando mis compañeros me necesiten.

**Take:** Entonces, ¿Inteligencia y Voluntad?

**Ana:** ¡Sí! Uno para comprender mejor mis hechizos y otro para controlarlos.

*¡TIIIIIN!*

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="sparkles" color="success" size="2xl"/>
    <title size="xl">ANA · NIVEL 13</title>
    <text color="secondary" size="sm">Especialización elegida voluntariamente</text>
  </box>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" gap={1} align="center">
        <title size="2xl" color="success">+1</title>
        **INT**
        <caption>Comprensión y desarrollo mágico</caption>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" gap={1} align="center">
        <title size="2xl" color="success">+1</title>
        **VOL**
        <caption>Concentración y control</caption>
      </box>
    </grid-item>
  </grid>
  <divider/>
  <row justify="between">
    **Puntos del nivel 13**
    **2/2 asignados**
  </row>
  <text color="secondary" size="sm">La elección queda registrada. Los valores base exactos anteriores de INT y VOL de Ana deben recuperarse antes de mostrar nuevos totales numéricos.</text>
</box>

Una sensación cálida recorre el cuerpo de Ana.

Durante unos segundos percibe su maná circulando con mayor claridad.

**Ana:** ¡Take! ¡Siento que puedo concentrarme mejor!

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡BIENVENIDA AL NIVEL TRECE, ANITA!!!

Los otros tres aplauden.

**Gareth:** Bien merecido.

**Megan:** ¡Ahora vamos a tener que esforzarnos para seguirle el ritmo!

**Rhys:** ¡Eso suena como un desafío!

---

## 08:10 — ¡¡¡QUEST LOG PERSONAL DE LA PARTY!!!

**Take:** ¡Papi! ¡Ahora quiero ver sus misiones diarias! ¡Las de ellos, no las mías!

**THE GAMER:** *«Misiones nuevas del 17 de Solalto. Sus recompensas se fijan hoy; no se conceden premios retroactivos por ejercicios anteriores».*

### Misiones de Gareth · Nivel 18

<box border radius="lg" padding={3} gap={2}>
  | Dificultad | Objetivo | EXP |
  |---|---|---:|
  | Fácil | Tres series de guardia estable | +40 |
  | Media | Proteger a un aliado durante un simulacro de seis ataques | +80 |
  | Difícil | Ejecutar Guardia del Vendaval Luminoso bajo presión simulada sin romper la formación | +150 |

  <text color="secondary" size="xs">Especialización actual: defensa, Vitalidad y Voluntad.</text>
</box>

### Misiones de Megan · Nivel 16

<box border radius="lg" padding={3} gap={2}>
  | Dificultad | Objetivo | EXP |
  |---|---|---:|
  | Fácil | Mantener cinco corrientes de viento controladas | +40 |
  | Media | Completar un circuito de desplazamiento con Paso del Vendaval | +80 |
  | Difícil | Proteger una formación mediante control eólico sin desestabilizar a los aliados | +150 |

  <text color="secondary" size="xs">Especialización actual: Inteligencia, Voluntad y movilidad.</text>
</box>

### Misiones de Rhys · Nivel 15

<box border radius="lg" padding={3} gap={2}>
  | Dificultad | Objetivo | EXP |
  |---|---|---:|
  | Fácil | Mantener tres referencias luminosas estables | +40 |
  | Media | Ejecutar Destello Radiante con un objetivo de entrenamiento sin deslumbrar aliados | +80 |
  | Difícil | Conseguir tres impactos controlados de proyectiles luminosos durante un ejercicio real | +150 |

  <text color="secondary" size="xs">Especialización actual: Luz, Inteligencia, Voluntad y precisión.</text>
</box>

### Misiones de Ana · Nivel 13

<box border radius="lg" padding={3} gap={2}>
  | Dificultad | Objetivo | EXP |
  |---|---|---:|
  | Fácil | Crear y disipar tres esferas acuáticas pequeñas | +35 |
  | Media | Desplazar agua entre cuatro objetivos conservando una reserva prudente de maná | +70 |
  | Difícil | Completar un simulacro de protección y contención sin agotarse | +135 |

  <text color="secondary" size="xs">Especialización elegida: Inteligencia y Voluntad. Objetivo personal: convertirse en maga aventurera.</text>
</box>

**Ana:** ¡¡¡TENGO MIS PROPIAS MISIONES!!!

**Take:** ¡¡¡TODOS LAS TIENEN!!!

**THE GAMER:** *«Estas misiones son independientes. Su cumplimiento otorgará EXP propia a cada participante. Gamer's Party Growth no vuelve a multiplicar esas recompensas personales».*

**Take:** ¡Entonces también podrán completarlas cuando yo no esté con ustedes!

**THE GAMER:** *«Sí. Y al completar una misión, el registro puede ofrecer un nuevo objetivo adecuado al tiempo restante y a su progresión, sin repetir premios por la misma actividad».*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **SEGUIMIENTO DE HOY**

  | Compañero | Fácil | Media | Difícil |
  |---|---|---|---|
  | Gareth | Pendiente | Pendiente | Pendiente |
  | Megan | Pendiente | Pendiente | Pendiente |
  | Rhys | Pendiente | Pendiente | Pendiente |
  | Ana | Pendiente | Pendiente | Pendiente |

  <caption>Las doce misiones acaban de emitirse. Ninguna se considera completada por el solo hecho de aceptar la clase de atributos.</caption>
</box>

---

## 08:20 — ¡La decisión de los cuatro aventureros!

**Take:** ¡Ahora que conocen los atributos, quiero que piensen qué desean mejorar cuando alcancen sus siguientes niveles!

**Gareth:** Mi prioridad continúa siendo Vitalidad. Pero también quiero desarrollar suficiente Fuerza para proteger a alguien sin depender siempre de mi escudo.

**Megan:** Yo quiero Inteligencia. Después quizá Agilidad, porque me gustaría desplazarme mejor mientras utilizo viento.

**Rhys:** Seguiré desarrollando Inteligencia y Voluntad, pero también quiero trabajar Percepción. De nada sirve deslumbrar a un enemigo si no sé dónde están mis compañeros.

**Ana:** ¡Y yo quiero dominar el agua, pero sin descuidar otras formas de magia!

**Take:** ¡¡¡EXCELENTE!!! ¡Cada uno está construyendo su propio estilo!

**THE GAMER:** *«Las futuras prioridades quedan registradas. No se han gastado puntos de Gareth, Megan ni Rhys: no existe un nuevo ascenso confirmado que los conceda».*

### Afinidades durante la conversación

| Compañero | Afinidad |
|---|---:|
| Gareth | 77/100 |
| Megan | 69/100 |
| Rhys | 66/100 |
| Ana | 99/100 |

<caption>Sin cambios numéricos adicionales por esta explicación. El aprendizaje técnico no garantiza automáticamente un aumento de afinidad.</caption>

---

## Estado de partida — 17 de Solalto, 08:25

<box border radius="xl" padding={3} gap={3}>
  **TAKE · LANCERO ARCANO**

  <grid columns={2} gap={2}>
    {#each [{n:"Nivel",v:"37"},{n:"EXP",v:"2.658/4.700"},{n:"HP último confirmado",v:"521/521"},{n:"Puntos libres",v:"2"},{n:"Sellos gacha",v:"15"},{n:"Rango gremial",v:"D"}] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Personaje | Nivel | Próximo objetivo |
  |---|---:|---|
  | Gareth | 18 | Defender y resistir |
  | Megan | 16 | Dominar viento y movilidad |
  | Rhys | 15 | Dominar Destello y proyectiles |
  | Ana | 13 | Desarrollar Contención Acuática |

  **Misiones y crecimiento**

  | Registro | Estado |
  |---|---|
  | Diarias personales de los cuatro | 12 emitidas |
  | Diarias de Take del nuevo día | Renovación disponible |
  | Semanal 11–17 Solalto | Cobrada |
  | Mensual vigente | Cobrada |
  | Contrato D de Fresno Oscuro | En curso |
  | EXP anterior incompleta de compañeros | Pendiente de conciliación |

  <text color="secondary" size="xs">MP exacto de Take y de los compañeros pendiente de reconstrucción tras las prácticas del día anterior y el descanso nocturno. No se concede EXP por abrir esta pantalla.</text>
</box>

**THE GAMER:** *«Take, ahora todos tienen objetivos personales y saben cómo orientar sus atributos. Ya no dependen exclusivamente de acompañarte a matar monstruos».*

**Take:** ¡¡¡ESO, PAPIIII!!! ¡¡¡QUIERO UNA PARTY QUE PUEDA HACERSE FUERTE INCLUSO CUANDO YO NO ESTÉ!!! 

---

## ¿Qué hacemos esta mañana?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Completar las doce misiones!",d:"Organizar entrenamientos paralelos, evaluar QTE individuales, adjudicar EXP propia y revisar ascensos."},
    {n:"2",t:"¡Clase práctica de atributos!",d:"Enseñar a cada compañero cómo sus atributos influyen en defensa, magia, precisión, maná y habilidades."},
    {n:"3",t:"¡Investigar la EXP histórica restante!",d:"Revisar registros individuales para intentar reconstruir saldos y umbrales de Gareth, Megan y Rhys."},
    {n:"4",t:"¡Preparar el Fresno Oscuro!",d:"Revisar la estrategia de incursión y entrenar a la PARTY para combatir sin depender de Take."},
    {n:"5",t:"¡¡¡ACADEMIA DE HÉROES: ENTRENAMIENTO INTEGRAL!!!",d:"Combinar las misiones personales, ejercicios de atributos, nuevas técnicas, EXP y posibles subidas de nivel, con QTE para los momentos decisivos."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 17 de Solalto Año 1, 08:25. Mis compañeros reciben EXP propia más Gamer's Party Growth cuando corresponda, misiones personales y puntos de atributo por nivel. Conservar afinidades y progresos.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**Hora detenida: 08:25 del 17 de Solalto, Año 1.**

---

**User:**

5 ( ellos tmb estan reciviendo mas 1 en cada stat al subir de nivel no?? Tambien se incrementa su hp y mp al subir no?? Y tmb sus stats suben de acorde a lo que hicieron antea de subir no??)

---

**Assistant:**

Voy a comprobar en el Núcleo cómo se aplican los aumentos de atributos, HP y MP al subir de nivel. Después ejecutaré el entrenamiento integral de la PARTY con esas reglas, distinguiendo las mejoras por nivel de las que se ganan entrenando.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 278 · ¡La verdadera evolución de la PARTY!</text>

<row align="center" gap={2} wrap={true}>
  <badge>17 de Solalto · Año 1</badge>
  <badge>08:25 · Cernova</badge>
  <badge color="success">Academia de Héroes</badge>
</row>

## 08:25 — ¡¡¡PAPI, FALTAN LAS ESTADÍSTICAS!!!

Take está a punto de comenzar el entrenamiento cuando recuerda un detalle fundamental.

**Take (pensando):** *¡Papi! Cuando yo subo de nivel, todos mis atributos aumentan automáticamente. ¡Y también mejoran mis HP y MP!*

**THE GAMER:** *«Correcto».*

**Take:** *¡¡¡ENTONCES MIS COMPAÑEROS TAMBIÉN DEBERÍAN TENER UN CRECIMIENTO COMPLETO!!!*

*¡TIIIIIIIN!*

**THE GAMER:** *«La revisión del Núcleo confirma que tu sistema distingue los aumentos generales de nivel, el atributo rector determinado por las actividades realizadas y los puntos libres. También establece que subir de nivel aumenta los máximos de HP y MP, pero no cura instantáneamente».*

**Take:** *¡Entonces quiero que revisemos todo eso para la PARTY! ¡No solamente su EXP!*

**THE GAMER:** *«De acuerdo. Los compañeros conservarán su progresión independiente. Podemos establecer el mismo esquema de crecimiento de atributos para los aventureros vinculados, respetando sus fichas y sin concederles tu interfaz privada».*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **CRECIMIENTO INTEGRAL DE LA PARTY**
    <badge color="success">Regla aplicada</badge>
  </row>
  | Concepto | Por ascenso |
  |---|---|
  | FUE, VIT, AGI, INT, PER, SUE y VOL | **+1 cada uno** |
  | Atributo rector según actividad previa | **+1 adicional** |
  | Puntos libres de especialización | **+2** |
  | HP máximo | Aumenta |
  | MP máximo | Aumenta |
  | Recuperación instantánea de HP/MP | No |
  | Progreso de habilidades | Independiente de los atributos |

  <text color="secondary" size="sm">El historial de Take contiene una regla temprana de un punto libre y ascensos posteriores con dos. Para esta PARTY se conserva el criterio de dos puntos utilizado en sus ascensos recientes. La fórmula +11 y modificador de VIT/INT está documentada específicamente para Take desde el nivel 30; los máximos exactos de los aliados requieren sus propias fichas, no una copia automática de esa fórmula.</text>
</box>

**THE GAMER:** *«Hay otra diferencia importante: entrenar antes del ascenso ayuda a determinar el atributo rector y mejora habilidades. No significa que cada golpe o cada hechizo conceda automáticamente un punto permanente de atributo».*

**Take:** ¡¡¡PERFECTO!!! ¡¡¡ASÍ TODO LO QUE ENTRENARON TIENE IMPORTANCIA!!!

## 08:30 — ¡¡¡AUDITORÍA DE LOS CUATRO ASCENSOS!!!

**THE GAMER:** *«Revisaremos los ascensos recientes de cada compañero. Los dos puntos elegidos anteriormente se conservan; ahora incorporamos los aumentos automáticos y el atributo rector que faltaban en sus fichas».*

**Take:** ¡¡¡ESO, PAPIIII!!! ¡¡¡NO QUIERO QUE SE PIERDA NI UN SOLO PUNTO!!!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="chart-no-axes-combined" color="success" size="lg"/>
    **CORRECCIÓN DE ASCENSOS YA ACREDITADOS**
  </row>
  <text color="secondary" size="xs">Deltas totales del ascenso, incluidos los dos puntos libres que cada uno ya eligió. No son puntos adicionales para gastar otra vez.</text>
  | Atributo | Gareth | Megan | Rhys | Ana |
  |---|---:|---:|---:|---:|
  | FUE | +1 | +1 | +1 | +1 |
  | VIT | +3 | +1 | +1 | +1 |
  | AGI | +1 | +1 | +1 | +1 |
  | INT | +1 | +3 | +3 | +3 |
  | PER | +1 | +1 | +1 | +1 |
  | SUE | +1 | +1 | +1 | +1 |
  | VOL | +2 | +2 | +2 | +2 |
  | **Total** | **+10** | **+10** | **+10** | **+10** |
  <divider/>
  **Atributos rectores identificados**

  Gareth: VIT · Megan: INT · Rhys: INT · Ana: INT

  <caption>Se completan los ascensos 17→18, 15→16, 14→15 y 12→13 respectivamente. No se conceden segundos ascensos ni se reescriben niveles más antiguos.</caption>
</box>

**Gareth:** Entonces, ¿mi resistencia aumentó por todo el trabajo con el escudo?

**Take:** ¡Sí! Tu Vitalidad recibió el aumento automático, el rector por entrenamiento defensivo y el punto que elegiste.

**Megan:** ¿Y nuestra Inteligencia?

**Take:** ¡El mismo principio, pero por magia!

**Rhys:** Eso explica por qué debemos entrenar las habilidades que queremos desarrollar *antes* de subir de nivel.

**THE GAMER:** *«Exactamente. El atributo rector refleja una tendencia demostrada, no una selección arbitraria para maximizar estadísticas».*

### ¡Y el crecimiento de HP y MP!

Para que la PARTY tenga una regla uniforme, Take establece con THE GAMER la siguiente extensión: hasta el nivel 29, cada ascenso concede **+11 HP máximo y +11 MP máximo**; desde el nivel 30 se utiliza la fórmula mejorada con modificadores de VIT e INT ya documentada para Take.

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  | Compañero | HP máximo ganado | MP máximo ganado |
  |---|---:|---:|
  | Gareth · Ascenso a 18 | +11 | +11 |
  | Megan · Ascenso a 16 | +11 | +11 |
  | Rhys · Ascenso a 15 | +11 | +11 |
  | Ana · Ascenso a 13 | +11 | +11 |

  **Ana:** último MP máximo histórico 75 → **86**, sujeto a que no existan modificaciones intermedias de equipo no registradas.

  <caption>Esta es una extensión de reglas para los aliados, no una fórmula antigua expresamente documentada para ellos. Los máximos anteriores de HP y los de Gareth, Megan y Rhys requieren recuperarse antes de presentar totales exactos. Las reservas actuales no se restauran por el ascenso.</caption>
</box>

**Take:** ¡¡¡PERFECTO!!! ¡¡¡AHORA SÍ ESTAMOS REVISANDO SU CRECIMIENTO COMPLETO!!!

---

## 08:40 — ¡¡¡COMIENZA LA ACADEMIA DE HÉROES!!!

<AsyncImage query="anime medieval fantasy adventurers guild training yard morning, team of four trainees shield knight wind mage young light mage and teenage water mage practicing in separate lanes under supervision of friendly dark haired spear wielding mentor, dynamic cinematic Japanese RPG atmosphere" aspectRatio="16:9"/>

Take prepara cuatro zonas de entrenamiento en el patio.

**Take:** ¡Cada uno completará sus propias misiones! ¡Y cuando lo consigan, su EXP será suya!

**Megan:** ¡Quiero terminar las tres!

**Gareth:** Yo también.

**Rhys:** Mientras no hagamos todos los ejercicios al mismo tiempo y acabemos chocando.

**Ana:** ¡¡¡YO TAMBIÉN QUIERO LAS TRES!!!

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ASÍ SE HABLA!!!

### 08:45–09:25 — Las misiones fáciles

Gareth completa tres series de guardia estable. En la última consigue sostener el escudo mientras Take aplica presión controlada.

Megan mantiene cinco corrientes de viento pequeñas sin perder el equilibrio entre ellas.

Rhys genera tres referencias luminosas y logra mantenerlas simultáneamente durante el intervalo de evaluación.

Ana crea tres esferas de agua y las disipa sin dejar que el hechizo se descontrole.

*¡TIN! ¡TIN! ¡TIN! ¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **MISIONES FÁCILES COMPLETADAS**
  </row>
  | Compañero | EXP propia |
  |---|---:|
  | Gareth | +40 |
  | Megan | +40 |
  | Rhys | +40 |
  | Ana | +35 |

  <caption>Recompensas personales. No incluyen Gamer's Party Growth porque no son misiones de Take compartidas.</caption>
</box>

---

## 09:30 — ¡El desafío intermedio!

Take incrementa gradualmente la dificultad.

Gareth debe proteger a Rhys durante un simulacro de seis ataques controlados. Falla la primera secuencia al adelantarse demasiado, pero en el segundo intento mantiene la formación.

Megan recorre un circuito con Paso del Vendaval. En una curva el viento la desplaza hacia fuera; reduce el impulso y corrige su trayectoria.

Rhys prueba Destello Radiante contra un objetivo de práctica. Antes de lanzar la luz, comprueba dónde están sus compañeros.

Ana desplaza su agua entre cuatro posiciones y reserva suficiente maná para disipar el hechizo al terminar.

**THE GAMER:** *«Los cuatro han demostrado mejoras prácticas. Ejercicios intermedios validados».*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **MISIONES INTERMEDIAS COMPLETADAS**
  </row>
  | Compañero | EXP propia |
  |---|---:|
  | Gareth | +80 |
  | Megan | +80 |
  | Rhys | +80 |
  | Ana | +70 |
</box>

**Take:** ¡¡¡VAN EXCELENTE!!!

**Gareth:** Todavía tenemos las misiones difíciles.

**Take:** ¡¡¡Y AHORA VIENE LO DIVERTIDO!!!

---

## 10:25 — ¡¡¡DRAGON MODE: EL EXAMEN DE LOS CUATRO GENERALES!!!

El patio de entrenamiento se transforma ante Take.

¡APARECE UNA UNIVERSIDAD FLOTANTE!

¡LOS ESPANTAPÁJAROS SE CONVIERTEN EN CABALLEROS DE PIEDRA!

¡UN ENORME PROFESOR CON CABEZA DE RELOJ DESCIENDE DEL CIELO!

**NARRADOR CELESTIAL:**

**¡¡¡BIENVENIDOS AL EXAMEN DE LOS CUATRO GENERALES!!!**

**¡¡¡QUIEN FALLE DEBERÁ REPETIR EL CURSO DE EDUCACIÓN FÍSICA IMPERIAL!!!**

**Take (pensando):** *¡¡¡JAJAJAJAJA!!! ¡¡¡PAPI, NO PUEDE SER!!!*

**THE GAMER:** *«El examen consiste en ejercicios reales. Los títulos absurdos son exclusivamente perceptivos».*

### ¡¡¡QTE DE GARETH — EL MURO QUE SE NEGÓ A CAER!!!

Gareth prepara Guardia del Vendaval Luminoso junto con Megan y Rhys.

Esta vez Take no dirige cada segundo de la maniobra.

El primer intento falla cuando la referencia luminosa llega demasiado tarde.

**Gareth:** ¡Otra vez! ¡Yo daré la señal!

En el segundo intento, levanta el escudo, espera las confirmaciones y avanza.

La formación permanece estable.

*¡CLANG!*

<badge color="success">QTE A · Misión difícil de Gareth completada · +150 EXP</badge>

### ¡¡¡QTE DE MEGAN — LA EMPERATRIZ DEL VENTILADOR INFINITO!!!

Megan debe proteger una zona de entrenamiento mientras sus compañeros se desplazan.

La corriente inicial es demasiado fuerte.

**Megan:** ¡Si reduzco el viento, puedo controlarlo mejor!

La siguiente ráfaga acompaña los movimientos de Gareth sin interrumpir la magia de Rhys.

*¡FUUUUUSH!*

<badge color="success">QTE A · Misión difícil de Megan completada · +150 EXP</badge>

### ¡¡¡QTE DE RHYS — EL AUDITOR SUPREMO DE LOS FOTONES!!!

Rhys coloca tres pequeños objetivos de madera.

**Rhys:** ¡Quiero hacer lo mismo que me enseñaste, Take, pero con mi propia magia!

**Take:** ¡¡¡ENTONCES EMPIEZA CON UNO!!!

Primer proyectil: la energía se dispersa antes de alcanzar el objetivo.

Segundo intento: impacto.

Tercer intento: impacto.

Rhys respira, modifica su concentración y genera una nueva esfera.

La acelera.

*¡TIC!*

El tercer objetivo se ilumina en el punto de contacto.

*¡¡¡TIIIIIN!!!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="sparkles" color="success"/>
    **NUEVA HABILIDAD DE RHYS**
  </row>
  <title size="lg">Proyectil Luminoso I</title>
  <text size="sm">Primer hechizo ofensivo individual de luz estabilizado mediante impactos controlados.</text>
  <row justify="between">
    **Misión difícil de Rhys**
    **+150 EXP**
  </row>
  <caption>No es todavía Espiral de Maná ni una técnica de múltiples misiles. Rhys deberá entrenar potencia, costes, precisión y encadenamiento.</caption>
</box>

**Rhys:** ¡¡¡LO CONSEGUÍ!!!

**Take:** ¡¡¡ESE ES MI MUCHACHO!!! ¡¡¡YA TIENES TU PROPIO PROYECTIL!!!

### ¡¡¡QTE DE ANA — LA EMPERATRIZ DE LA PECERA APOCALÍPTICA!!!

Ana se coloca frente a un muñeco de entrenamiento móvil.

Su objetivo no es producir un ataque enorme.

Debe contenerlo brevemente, mantener la esfera estable y liberarla sin perder el control.

**Ana:** ¡¡¡ESFERA DE CONTENCIÓN ACUÁTICA!!!

El agua rodea la cabeza del muñeco.

Al principio, la estructura tiembla.

**Take:** ¡Anita, recuerda lo que aprendiste ayer!

**Ana:** ¡¡¡MENOS FUERZA, MÁS CONTROL!!!

La esfera recupera su estabilidad.

Ana espera la señal.

Después abre lentamente las manos y disipa el agua.

*¡SPLASH!*

El muñeco queda libre.

Ana continúa de pie, cansada, pero sin agotarse.

<badge color="success">QTE S · Misión difícil de Ana completada · +135 EXP</badge>

**Ana:** ¡¡¡TAKE!!! ¡¡¡ESTA VEZ NO ME QUEDÉ SIN FUERZAS!!!

**Take:** ¡¡¡ESO ES LO IMPORTANTE, ANITA!!!

---

## 11:50 — ¡Las doce misiones completadas!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **QUEST LOG DE LA PARTY**
    <badge color="success">12/12</badge>
  </row>
  | Compañero | Fácil | Media | Difícil | EXP total |
  |---|---:|---:|---:|---:|
  | Gareth | 40 | 80 | 150 | **270** |
  | Megan | 40 | 80 | 150 | **270** |
  | Rhys | 40 | 80 | 150 | **270** |
  | Ana | 35 | 70 | 135 | **240** |
  <divider/>
  **Recompensas personales del día:** 1.050 EXP distribuidos entre los cuatro aventureros.

  **Ninguna bonificación duplicada.** Estas cantidades son EXP de sus propias misiones. Los bonos de Gamer's Party Growth del día anterior permanecen contabilizados por separado.
</box>

### ¡La EXP acumulada desde el último corte conciliado!

<box border radius="lg" padding={3} gap={2}>
  | Compañero | Ganancias del 16 | Misiones del 17 | Total mínimo registrado desde el corte |
  |---|---:|---:|---:|
  | Gareth | +342 | +270 | **+612** |
  | Megan | +344 | +270 | **+614** |
  | Rhys | +349 | +270 | **+619** |
  | Ana | +340 | +240 | **+580** |

  <text color="secondary" size="sm">Gareth, Megan y Rhys conservan sus niveles 18, 16 y 15 como últimos niveles confirmados. Sus EXP anteriores a estos incrementos no están completamente disponibles, por lo que no se declara otro ascenso sin verificar el umbral.</text>
</box>

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **ANA — NIVEL 13**

  Último saldo comprobado de Nv. 12: 520/700.

  EXP mínima posterior: +580.

  Primer ascenso: 700 EXP descontados.

  **Excedente mínimo de EXP: 400**, pendiente de completar con otras ganancias personales verificables y el requisito del nivel 14.
</box>

**Take:** ¡¡¡PAPIIII!!! ¡¡¡AHORA SÍ ESTÁN GANANDO EXPERIENCIA DE VERDAD!!!

**THE GAMER:** *«Y han completado doce objetivos distintos, con acciones, errores, correcciones y progresos propios».*

---

## 12:00 — ¡Misiones diarias de Take!

**THE GAMER:** *«Tu entrenamiento como Maestro también ha satisfecho objetivos diarios del 17 de Solalto».*

<box border radius="lg" padding={3} gap={2}>
  | Dificultad | Objetivo | EXP | Estado |
  |---|---|---:|---|
  | Fácil | Explicar los siete atributos a la PARTY | +235 | Completado |
  | Media | Supervisar cuatro entrenamientos personales | +470 | Completado |
  | Difícil | Conseguir cuatro pruebas difíciles y una coordinación grupal | +705 | Completado |

  <divider/>
  <row justify="between">
    **EXP anterior de Take**
    **2.658/4.700**
  </row>
  <row justify="between">
    **EXP nueva**
    **+1.410**
  </row>
  <row justify="between">
    **EXP actual**
    **4.068/4.700**
  </row>
  <row justify="between">
    **Sello gacha**
    **15 → 16**
  </row>
  <caption>Las recompensas son fijas y no reciben otro ×3. Los premios auxiliares de contenedores diarios se registran separadamente para no inventar contenido.</caption>
</box>

---

## 12:10 — ¡La promesa de la PARTY!

Los cuatro aventureros se sientan a descansar bajo la sombra del patio.

**Gareth:** Take, ahora entiendo mejor por qué nuestro entrenamiento importa incluso cuando no estamos peleando.

**Megan:** Y podemos desarrollar habilidades propias sin esperar a que tú nos enseñes cada detalle.

**Rhys:** ¡Yo quiero conseguir algún día una técnica de varios proyectiles de luz!

**Ana:** ¡Y yo quiero aprender a caminar sobre el agua, controlar corrientes y proteger a todos!

Take los contempla con orgullo.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡NO QUIERO CUATRO PERSONAS QUE SOLAMENTE ME SIGAN!!! ¡¡¡QUIERO CUATRO AVENTUREROS CAPACES DE TOMAR SUS PROPIAS DECISIONES!!!

*¡TIN!*

**THE GAMER:** *«Maestro III: sesión de formación avanzada registrada. Se han consolidado tres principios de la PARTY: crecimiento autónomo, especialización voluntaria y experiencia independiente».*

**Take (pensando):** *Papi, ahora hay algo que quiero asegurarme de no olvidar nunca.*

**THE GAMER:** *«¿Qué cosa?»*

**Take:** *¡Que cuando cualquiera suba de nivel, me enseñes sus siete atributos, el rector, los puntos libres y sus nuevos máximos de HP y MP! ¡Todo!*

**THE GAMER:** *«Queda incorporado al procedimiento de ascenso de la PARTY. Cuando falte algún valor anterior, lo indicaré en lugar de inventarlo».*

---

## Estado — 17 de Solalto, 12:10

<box border radius="xl" padding={3} gap={3}>
  <grid columns={2} gap={2}>
    {#each [
      {n:"Take · Nivel",v:"37"},
      {n:"EXP",v:"4.068/4.700"},
      {n:"HP último confirmado",v:"521/521"},
      {n:"Puntos libres",v:"2"},
      {n:"Sellos gacha",v:"16"},
      {n:"Misiones PARTY",v:"12/12"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **Habilidades destacadas**

  | Personaje | Avance |
  |---|---|
  | Gareth · Nv. 18 | Guardia de formación consolidada |
  | Megan · Nv. 16 | Mejor control del Paso del Vendaval |
  | Rhys · Nv. 15 | **Proyectil Luminoso I desbloqueado** |
  | Ana · Nv. 13 | Contención Acuática I más eficiente |
  | Take · Nv. 37 | Maestro III, formación avanzada |

  <caption>El entrenamiento ha consumido tiempo y energía. La PARTY no recupera automáticamente todo su MP ni sus estados de fatiga por completar misiones.</caption>
</box>

## ¿Qué hacemos después del entrenamiento?

<box gap={2}>
  {#each [
    {n:"1",t:"¡REVISAR LAS NUEVAS FICHAS DE ATRIBUTOS!",d:"Consultar toda la información disponible de los cuatro, incluidos máximos de HP/MP, modificadores, habilidades y nuevos umbrales de EXP."},
    {n:"2",t:"¡ALMORZAR Y DESCANSAR!",d:"Sacar el carrito sanguchero, cocinar para la PARTY y preparar una recuperación antes de la próxima expedición."},
    {n:"3",t:"¡REGRESAR AL FRESNO OSCURO!",d:"Preparar equipo, asegurar recursos y continuar el contrato D contra los goblins."},
    {n:"4",t:"¡ENTRENAR MÁS LAS NUEVAS TÉCNICAS!",d:"Desarrollar los proyectiles de Rhys, la contención de Ana y nuevas combinaciones de defensa y viento."},
    {n:"5",t:"¡ACADEMIA Y CACERÍA!",d:"Revisar atributos y recursos, almorzar, preparar el equipo y partir al Fresno Oscuro con la PARTY descansada."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 12:10. Aplicar +1 a los siete atributos, atributo rector por práctica, dos puntos libres y crecimiento de HP/MP a cada ascenso de PARTY; conservar EXP propia, misiones, afinidades y autonomía.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, una PARTY poderosa no se construye simplemente derrotando enemigos. Se construye enseñando a cada integrante a desarrollar su propio potencial».*

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡Y AHORA SÍ, PAPIIII, TENEMOS UNA VERDADERA ACADEMIA DE AVENTUREROS!!!

**Hora detenida: 12:10 del 17 de Solalto, Año 1.**

---

**User:**

1 y 4 5

---

**Assistant:**

Combinaré las tres acciones: revisar las fichas y atributos, entrenar las técnicas nuevas y, después de almorzar y recuperar fuerzas, partir hacia el Fresno Oscuro. Voy a contrastar los valores con el Núcleo para no inventar HP, MP ni subidas de nivel.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 279 · ¡La Academia del Lancero Arcano! Rumbo al Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>12:10 · Cernova</badge>
  <badge color="success">Opciones 1 + 4 + 5</badge>
</row>

## 12:10 — ¡¡¡SISTEMA, QUIERO VER TODAS SUS ESTADÍSTICAS!!!

Take reúne a Gareth, Megan, Rhys y Ana.

**Take:** ¡Papi! ¡Primero quiero revisar sus fichas completas! ¡Después entrenaremos las nuevas técnicas, almorzaremos con el carrito y saldremos a cazar goblins!

**THE GAMER:** *«Entendido. He consultado el Núcleo y distinguido los valores históricos comprobados de los avances registrados durante estos dos últimos días».*

*¡TIIIIIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="users" size="xl" color="secondary"/>
    <title size="lg">PANEL DE CRECIMIENTO — PARTY</title>
  </row>
  | Personaje | Nivel | EXP nueva acumulada | Afinidad |
  |---|---:|---:|---:|
  | Gareth | 18 | +612 | 77/100 |
  | Megan | 16 | +614 | 69/100 |
  | Rhys | 15 | +619 | 66/100 |
  | Ana | 13 | +580 | 99/100 |

  <caption>La EXP nueva incluye las recompensas ya cobradas de los días 16 y 17. Los saldos históricos completos de Gareth, Megan y Rhys siguen sin recuperarse; los incrementos no se pierden.</caption>
  <divider/>
  **Aumentos del último ascenso**

  | Personaje | +1 a los siete | Rector +1 | Puntos elegidos |
  |---|---|---|---|
  | Gareth | Aplicado | VIT | VIT, VOL |
  | Megan | Aplicado | INT | INT, VOL |
  | Rhys | Aplicado | INT | INT, VOL |
  | Ana | Aplicado | INT | INT, VOL |

  **HP y MP máximos:** +11 de cada uno por ascenso, conforme a la extensión de crecimiento de PARTY adoptada.

  <text color="secondary" size="sm">Las fichas antiguas no contienen los siete valores base completos de cada compañero. El Sistema conserva sus incrementos sin fabricar totales. En Ana, el último máximo de MP documentado era 75, por lo que el nuevo máximo provisional es 86. Los HP máximos individuales aún requieren sus valores anteriores.</text>
</box>

**Take:** ¡¡¡ESO!!! ¡¡¡QUIERO SUS MEJORAS, SUS EXPERIENCIAS Y SUS HABILIDADES BIEN REGISTRADAS!!!

**Ana:** ¿Y puedo seguir desarrollando magia de agua y luz?

**Take:** ¡Por supuesto, Anita! ¡No tienes que convertirte en una copia de mis habilidades!

**Gareth:** Yo prefiero seguir fortaleciendo mi defensa.

**Megan:** Y yo quiero poder controlar el viento mientras me desplazo.

**Rhys:** Yo quiero aprender a crear varios proyectiles de luz.

**Take:** ¡¡¡ENTONCES TENEMOS UN PLAN!!!

## 12:20 — ¡El entrenamiento de las nuevas técnicas!

<AsyncImage query="fantasy anime RPG training yard young male light mage practicing golden magical projectiles, female water mage controlling swirling floating water sphere, armored shield knight and female wind mage coordinating a defense, young dark haired spear warrior instructor, medieval village sunny afternoon cinematic widescreen" aspectRatio="16:9"/>

Take divide el patio en dos zonas de entrenamiento.

**Take:** ¡Rhys y Anita conmigo! ¡Gareth y Megan, quiero que entrenen vuestra técnica conjunta!

**THE GAMER:** *«M1 — Maestro III y P1 — Entrenamiento de PARTY activados. No es necesario gastar maná de Take para explicar una técnica que ya conoce».*

### ¡Rhys, el próximo maestro de los misiles luminosos!

**Take:** Rhys, ya dominas Proyectil Luminoso I. Ahora quiero que intentes formar un segundo proyectil sin perder el primero.

**Rhys:** ¡Lo intentaré!

Una esfera dorada aparece sobre su mano.

Después, una segunda concentración de luz comienza a formarse.

*¡FZZZT!*

¡La primera se desintegra!

**Rhys:** ¡Maldición!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO ME PASÓ MUCHAS VECES CUANDO APRENDÍA MAGIA!!!

Rhys reflexiona.

**Rhys:** Estaba intentando controlar dos hechizos como si fueran independientes. Quizá deba dividir un flujo de maná estable.

**Take:** ¡¡¡EXACTAMENTE!!!

En el segundo intento logra mantener dos pequeñas luces durante unos segundos, aunque solo puede impulsar una.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **RHYS — QTE A**

  | Habilidad | Resultado |
  |---|---|
  | Proyectil Luminoso I | Control mejorado |
  | Doble Proyectil Luminoso | Prototipo |
  | Primer proyectil | Impacto confirmado |
  | Segundo proyectil | Formación lograda, disparo fallido |
  | Aprendizaje | División inicial del flujo mágico |

  <text color="secondary" size="sm">Todavía no ha desbloqueado Misiles Luminosos II. Necesita ejecutar correctamente ambos impactos en una secuencia real.</text>
</box>

En Dragon Mode, Rhys aparece sobre una torre celestial.

**¡¡¡RHYS, INSPECTOR GENERAL DE LOS SOLES DOBLES!!!**

*El hombre que quiso cobrar dos impuestos con un solo rayo.*

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡SIGUE ASÍ, RHYS!!!

### ¡Ana, la futura maestra de las aguas!

Ana crea su Esfera de Contención Acuática I alrededor de un objetivo de madera.

**Take:** ¡Esta vez quiero que la muevas sin perder la estabilidad!

**Ana:** ¡Entendido!

La esfera asciende.

Gira lentamente alrededor de una piedra.

Pero comienza a deformarse.

**Ana:** ¡Se está escapando el agua!

**Take:** ¡No intentes sujetarla con más fuerza! ¡Controla su circulación!

Ana reduce la intensidad y estabiliza el movimiento.

*¡SPLASH!*

Disipa el agua antes de agotarse.

<box border radius="lg" padding={3} gap={2}>
  **ANA — QTE S**

  | Habilidad | Resultado |
  |---|---|
  | Esfera de Contención Acuática I | Mayor estabilidad |
  | Circulación de Contención | Prototipo reforzado |
  | Control de disipación | Exitoso |
  | Eficiencia de maná | Mejora demostrada |
  | Nueva técnica independiente | Todavía no |

</box>

**Ana:** ¡¡¡TAKE!!! ¡¡¡AHORA PUEDO MOVER LA ESFERA SIN QUE SE DESHAGA!!!

**Take:** ¡¡¡ESO ES, ANITA!!!

**THE GAMER:** *«Su avance demuestra mayor control, no capacidad ilimitada para manipular el agua dentro de los cuerpos de los enemigos».*

---

## 12:55 — ¡¡¡GUARDIA DEL VENDAVAL LUMINOSO!!!

Gareth, Megan y Rhys se reúnen para una ejecución conjunta.

**Gareth:** ¡Esta vez quiero que seamos capaces de realizarla sin que Take nos indique cada movimiento!

**Megan:** ¡Estoy lista!

**Rhys:** ¡Referencia luminosa preparada!

Gareth levanta su escudo.

*¡CLANG!*

Megan hace circular el viento alrededor de la defensa.

*¡FUUUUUSH!*

Rhys proyecta una señal luminosa hacia el frente.

Los tres avanzan.

¡LA FORMACIÓN SE MANTIENE!

**Take:** ¡¡¡ESO!!! ¡¡¡YA NO ME NECESITAN PARA COORDINAR CADA PASO!!!

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="check-circle" color="success"/>
    **QTE A — TÉCNICA GRUPAL EJECUTADA**
  </row>
  **Guardia del Vendaval Luminoso I**

  - Defensa de formación: +3
  - Coordinación: +8 %
  - Duración: hasta 6 segundos
  - Coste por ejecución: Gareth 6 MP · Megan 9 MP · Rhys 8 MP

  <text color="secondary" size="sm">Se registran nuevos avances de dominio. No se inventan porcentajes totales mientras se concilian los progresos de las sesiones anteriores.</text>
</box>

**Take:** ¡¡¡EXCELENTE!!! ¡¡¡AHORA TENEMOS UNA PARTY QUE PUEDE PROTEGERSE SOLA!!!

---

## 13:15 — ¡Experiencia real del entrenamiento!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **EXP PERSONAL — SESIÓN ADICIONAL**

  | Personaje | EXP por práctica | Total nuevo registrado |
  |---|---:|---:|
  | Gareth | +18 | +630 |
  | Megan | +20 | +634 |
  | Rhys | +24 | +643 |
  | Ana | +21 | +601 |

  **Take:** +51 EXP de enseñanza, incluido Gamer's Growth ×3.

  <row justify="between">
    **EXP de Take**
    **4.119/4.700**
  </row>
  <caption>Estas recompensas corresponden a la práctica nueva. No repiten las misiones personales ya cobradas. Ningún ascenso adicional ha podido confirmarse con los umbrales disponibles.</caption>
</box>

**THE GAMER:** *«La PARTY necesita recuperar energía antes de volver a combatir. El maná gastado durante los ejercicios sigue siendo un coste real».*

**Take:** ¡¡¡ENTONCES ES HORA DEL CARRITO SANGUCHERO!!!

---

## 13:25 — ¡Hamburguesas del Chef Dimensional!

<AsyncImage query="cozy whimsical medieval fantasy food cart wooden street burger cart beside rural adventurer training courtyard five juicy wild boar hamburgers decorated with tiny violet edible flowers on wooden boards, young fantasy adventurers enjoying lunch warm sunshine anime illustration widescreen" aspectRatio="16:9"/>

*¡FUUUUUSH!*

¡El carrito modular aparece en el patio!

**Take:** ¡¡¡HOY TENEMOS HAMBURGUESAS PARA TODOS!!!

Doru se aproxima desde la cocina.

**Doru:** ¿Otra vez estás sacando ese carrito?

**Take:** ¡¡¡HOY EL CHEF DIMENSIONAL ESTÁ DE SERVICIO!!!

**Doru:** Entonces deja que vea cómo preparas esa nueva receta.

Take comprueba sus ingredientes. Conserva el lote de carne de jabalí de Cernova, con **11 kg** después del almuerzo anterior, y las últimas **dos Campanillas de Rocío**.

Prepara cinco hamburguesas: cuatro con la receta floral de Percepción y una clásica de jabalí. Doru aporta su experiencia revisando la cocción.

<box border radius="lg" padding={3} gap={2}>
  **COCINA — CONSUMO ACTUAL**

  | Ingrediente | Consumido | Saldo |
  |---|---:|---:|
  | Carne de jabalí apta | 1 kg | 10 kg |
  | Campanilla de Rocío | 2 flores | 0 |
  | Panes verificados para esta preparación | 5 | Lote utilizado |

  <divider/>
  **Efectos de las hamburguesas**

  | Preparación | Efecto |
  |---|---|
  | Hamburguesa clásica | +1 Vigor · 30 min |
  | Hamburguesa floral | +1 Vigor · 30 min y +1 PER · 10 min |
</box>

Take entrega las cuatro hamburguesas florales a sus compañeros y se queda con la clásica.

**Ana:** ¡¡¡TAKE!!! ¡¡¡ESTÁ BUENÍSIMA!!!

**Rhys:** ¡Y esta vez quiero comprobar si percibo mejor los movimientos mientras dura el efecto!

**Megan:** ¡Entonces termina de comer antes de hacer experimentos!

Gareth ya ha dado el primer mordisco.

**Gareth:** Está excelente.

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡CUATRO CLIENTES SATISFECHOS!!!

**THE GAMER:** *«Almuerzo completado. La fatiga se reduce con comida y descanso. No se considera que el alimento recupere automáticamente todos los MP gastados».*

---

## 14:05 — ¡Preparación de la expedición!

Take vuelve a guardar el carrito y abre INVENTORY IV.

Extiende su lanza habitual de fresno e hierro, revisa el chaleco B+ y comprueba sus brazales.

<box border radius="lg" padding={3} gap={2}>
  **EQUIPAMIENTO DE TAKE**

  | Equipo | Estado |
  |---|---|
  | Lanza de fresno e hierro | Normal · sin encantamientos |
  | Chaleco del Lancero Resonante | B+ · desgaste acumulado |
  | Brazales Sincronizados | B+ · operativos |
  | Anillo de Flujo de Maná | Épico · equipado |
  | Pulsera de Circulación Arcana | B · equipada |
  | Kit de Reparación B | ×1 conservado |

  <text color="secondary" size="xs">Últimas durabilidades documentadas antes de las expediciones: chaleco 42/80, brazales 58/85. El desgaste posterior aún necesita una medición exacta; no se restablecen sus valores por abrir el inventario.</text>
</box>

**Gareth:** Yo revisaré que mi escudo siga firme.

**Megan:** Prepararé mis recursos de viento.

**Rhys:** Quiero conservar suficiente maná para Destello Radiante y mis proyectiles.

**Ana:** ¡Y yo no gastaré mi reserva en técnicas grandes si no es necesario!

**Take:** ¡¡¡ESO ES PLANIFICAR UNA CACERÍA!!!

El equipo acuerda no entrar directamente al campamento. Primero regresarán a la zona elevada desde la que observaron sus accesos.

**THE GAMER:** *«Contrato D de Fresno Oscuro activo. Los cinco goblins derrotados anteriormente permanecen registrados. No se reinicia el campamento ni se repone automáticamente su población».*

---

## 14:20 — ¡¡¡PARTIMOS!!!

La PARTY abandona Cernova.

El aire comienza a enfriarse a medida que avanzan por el Camino de los Carboneros.

Gareth dirige la marcha por los tramos irregulares. Megan vigila las corrientes de aire. Rhys presta atención a las señales entre los árboles y Ana estudia los rastros del terreno.

**Take (pensando):** *¡Papi, F1 + F4 + F5! ¡Quiero que no olvidemos detectar trampas, recolectar materiales interesantes e investigar nuevos enemigos!*

**THE GAMER:** *«Macros de reconocimiento y recolección disponibles. No se consumirá maná de Enlace Táctico I mientras no exista una necesidad concreta».*

---

## 15:12 — ¡El Fresno Oscuro vuelve a aparecer!

<AsyncImage query="cinematic dark fantasy wooded ravine goblin camp viewed from hidden rocky high ground afternoon, crude wooden lookout tower small campfires ruined wooden huts thin smoke, shadowy green goblins on elevated platforms, dense mossy woodland suspense widescreen" aspectRatio="16:9"/>

Take alcanza el promontorio desde el que observaron el campamento el día anterior.

El bosque está silencioso.

Demasiado silencioso.

**Take:** ¡Alto!

Todos se agachan detrás de unas rocas.

**Rhys:** ¿Qué ocurre?

**Take:** Hay algo distinto.

Ayer, una de las plataformas estaba ocupada por un único vigilante.

Hoy hay movimiento cerca de la estructura.

Dos figuras pequeñas se aproximan desde una zona de cobertizos.

Una parece cargar un objeto alargado.

**THE GAMER:** *«Observe VI: presencia de goblins compatible. El objeto no está completamente identificado».*

Megan observa las ramas superiores.

**Megan:** Hay marcas recientes en el sendero. No sé si corresponden a una patrulla nueva o a quienes siguen en el campamento.

**Gareth:** Conviene comprobar si la plataforma tiene una ruta de escape.

Ana señala una zona próxima al arroyo.

**Ana:** ¡Take! Allí hay agua suficiente para intentar una contención pequeña si lo necesitamos.

**Take:** ¡Muy buena observación!

---

## 15:16 — ¡¡¡DRAGON MODE: LA OFICINA CENTRAL DEL BARRO!!!

*¡¡¡DOOOOOOOOOOON!!!*

¡LA QUEBRADA SE TRANSFORMA EN UN CASTILLO GIGANTESCO!

¡LOS COBERTIZOS SE CONVIERTEN EN EDIFICIOS MINISTERIALES!

¡EL ARROYO ES UNA CINTA TRANSPORTADORA DE DOCUMENTOS!

¡Y SOBRE LA PLATAFORMA APARECE UN CARTEL DORADO!

**¡¡¡MINISTERIO DE LA RECONSTRUCCIÓN DEL BARRO!!!**

*Departamento de Contratación de Nuevos Goblins.*

**Take (pensando):** *¡¡¡JAJAJAJAJAJA!!! ¡¡¡PAPI, ESTÁN CONTRATANDO PERSONAL DESPUÉS DE QUE DESPEDIMOS A CINCO!!!*

**THE GAMER:** *«El campamento no posee una administración burocrática comprobada».*

**Take:** *¡¡¡PERO DÉJAME DISFRUTARLO!!!*

A su lado, Ana percibe parte del escenario teatral.

**Ana (susurrando):** ¿Take? ¿Por qué hay un edificio que dice «Departamento de Quejas y Gruñidos»?

**Take:** ¡¡¡JAJAJAJA!!! ¡¡¡ANITA, ESE DEBE SER EL MÁS IMPORTANTE!!!

**Gareth:** ¡Silencio, por favor!

---

## 15:18 — ¡Nuevos contactos!

El grupo identifica mejor la plataforma.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **BESTIARIO GOBLIN — A**
    <badge color="warning">Contactos nuevos</badge>
  </row>
  | Contacto | Observación |
  |---|---|
  | Goblin 1 | Vigilante con arma corta |
  | Goblin 2 | Transporta un objeto alargado |
  | Figuras adicionales | Movimiento parcialmente oculto |
  | Plataforma | Acceso por escalerilla |
  | Ruta del arroyo | Parcialmente accesible |
  | Trampas exteriores | Riesgo persistente |
  | Total de enemigos | Sin confirmar |

  <text color="secondary" size="sm">No se conoce todavía qué lleva el segundo goblin ni si los ocupantes han descubierto la eliminación de sus patrullas.</text>
</box>

**Rhys:** Desde aquí podría alcanzar la plataforma con un proyectil luminoso, pero todavía no sabemos si hay otros enemigos detrás.

**Megan:** Puedo generar viento para cubrir una retirada.

**Gareth:** Necesitamos decidir cómo intervenir sin provocar que todo el campamento venga hacia nosotros.

**Ana:** ¡Y yo quiero probar mi nueva precisión cuando tengamos una oportunidad!

**Take:** ¡¡¡EXCELENTE!!! ¡¡¡TODOS TIENEN UN PAPEL!!!

---

## Estado de la partida — 17 de Solalto, 15:18

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Rango D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {n:"EXP",v:"4.119/4.700"},
      {n:"HP último confirmado",v:"521/521"},
      {n:"MP máximo",v:"436"},
      {n:"Puntos libres",v:"2"},
      {n:"Sellos gacha",v:"16"},
      {n:"Goblins derrotados",v:"5"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text size="xs" color="secondary">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Compañero | Nivel | Técnica |
  |---|---:|---|
  | Gareth | 18 | Guardia Pulsante I |
  | Megan | 16 | Paso del Vendaval I |
  | Rhys | 15 | Proyectil Luminoso I |
  | Ana | 13 | Contención Acuática I |

  **Relaciones:** Gareth 77 · Megan 69 · Rhys 66 · Ana 99.

  <caption>El maná actual debe medirse antes del próximo combate, tras entrenamiento y viaje. No hay nuevas recompensas de misión ni enemigos derrotados desde la salida de Cernova.</caption>
</box>

## ¡El siguiente movimiento de Take!

<box gap={2}>
  {#each [
    {n:"1",t:"¡Reconocimiento profundo!",d:"Estudiar la plataforma y los movimientos sin iniciar todavía el combate."},
    {n:"2",t:"¡Rhys, prueba tu Proyectil Luminoso!",d:"Preparar un ataque de precisión sobre un objetivo identificado, valorando el riesgo de alertar al campamento."},
    {n:"3",t:"¡Ana, prepara la Contención!",d:"Explorar una posición desde la que Ana pueda utilizar el agua sin exponerse ni agotarse."},
    {n:"4",t:"¡Gareth y Megan, formación defensiva!",d:"Preparar Guardia del Vendaval Luminoso para cubrir una maniobra o una retirada."},
    {n:"5",t:"¡¡¡OPERACIÓN: CIERRE DEL MINISTERIO DEL BARRO!!!",d:"Combinar reconocimiento, preparación mágica, posiciones defensivas y una oportunidad de emboscada; detenerse en el primer QTE decisivo."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 15:18, en Fresno Oscuro. Respetar EXP, afinidades, niveles, técnicas y MP; usar Dragon Mode absurdo y QTE real.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, tu PARTY ha mejorado sus técnicas, ha aprendido a distribuir atributos y ha regresado al Fresno Oscuro. Ahora es momento de comprobar cómo funciona ese crecimiento cuando sus adversarios también pueden reaccionar».*

**Hora detenida: 15:18 del 17 de Solalto, Año 1.**

---

**User:**

2 3 y 4( bajale un poco el tono al dragon mode por favor)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 280 · La luz sobre el Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>15:18 · Quebrada del Fresno Oscuro</badge>
  <badge color="warning">Operación 2 + 3 + 4</badge>
</row>

## 15:18 — Una emboscada bien preparada

El viento mueve suavemente las ramas del bosque.

Desde una elevación rocosa, Take y sus cuatro compañeros observan el puesto goblin. Dos enemigos permanecen cerca de la plataforma, mientras otros movimientos se distinguen entre los cobertizos.

**Take (pensando):** *Papi, vamos a combinar las tres acciones. Rhys probará sus proyectiles de luz, Ana preparará su contención acuática y Gareth y Megan organizarán nuestra defensa.*

**THE GAMER:** *«Entendido. Pero hay un detalle: Guardia del Vendaval Luminoso requiere también a Rhys. No puede mantener simultáneamente la formación completa y concentrarse en un ataque independiente».*

**Take:** *Entonces primero atacará Rhys. Cuando los goblins reaccionen, activaremos la formación.*

**THE GAMER:** *«Estrategia compatible. Ana puede preparar agua desde una posición protegida para intervenir si un enemigo se aproxima».*

Take levanta dos dedos y reúne al grupo.

**Take:** Escúchenme. No sabemos cuántos goblins hay dentro. No vamos a descender sin conocer sus posiciones.

**Gareth:** ¿Y si el disparo alerta a los demás?

**Take:** Nos defendemos y retrocedemos si es necesario. Nada de perseguirlos hasta el campamento.

**Megan:** Estoy de acuerdo.

**Rhys:** Quiero intentar un ataque preciso. Uno solo.

**Ana:** ¡Y yo prepararé una esfera pequeña!

---

## 15:20 — Fase I: la posición de Ana

El grupo cambia ligeramente de posición, utilizando una formación rocosa próxima a una pequeña corriente de agua.

Ana se arrodilla junto al arroyo.

Cierra los ojos y extiende la mano.

Una pequeña cantidad de agua asciende lentamente.

*¡Glup!*

**Ana:** Ya tengo la esfera, Take.

**Take:** Bien. No intentes mantener una esfera enorme. Quiero que conserves maná para una contención breve cuando aparezca una oportunidad.

Ana hace girar el agua alrededor de su mano.

**Ana:** Creo que ahora puedo sostenerla sin concentrarme tanto.

**THE GAMER:** *«Esfera de Contención Acuática I: preparación estable. No existe todavía un objetivo dentro de una posición adecuada para inmovilizarlo».*

<box border radius="lg" padding={3} gap={2}>
  **ANA — PREPARACIÓN ACUÁTICA**

  | Parámetro | Estado |
  |---|---|
  | Nivel | 13 |
  | Técnica | Contención Acuática I |
  | Agua disponible | Arroyo cercano |
  | Control | Estable |
  | Consumo | Bajo mientras mantiene el volumen reducido |
  | Objetivo | Sin seleccionar |
  | EXP de combate | Aún no adjudicada |

  <text size="sm" color="secondary">Ana conserva la opción de disipar la esfera inmediatamente. El coste acumulado de maná se registra, aunque su saldo exacto sigue pendiente de conciliación.</text>
</box>

---

## 15:21 — Fase II: ¡Rhys, a disparar!

Rhys se coloca detrás de un tronco.

Desde su posición puede observar al goblin que vigila la plataforma.

**Rhys:** Tengo un ángulo sobre el vigilante. Pero si se mueve demasiado, podría fallar.

**Take:** Recuerda tu entrenamiento. Forma el proyectil primero. Luego aceléralo sin perder estabilidad.

Rhys respira lentamente.

Una pequeña esfera de luz dorada aparece sobre su palma.

Después comienza a comprimirse.

**Rhys:** Proyectil Luminoso...

Su mano tiembla ligeramente.

**Take:** No fuerces el disparo. Controla la dirección.

La esfera se estabiliza.

**Rhys:** ¡¡¡AHORA!!!

*¡FIIISH!*

El proyectil sale disparado entre las ramas.

Durante un instante, parece que pasará por encima del objetivo.

Pero Rhys corrige ligeramente la trayectoria.

*¡PAK!*

¡La esfera golpea el hombro del goblin!

El vigilante retrocede y se agarra al borde de la plataforma.

**Rhys:** ¡¡¡LE DI!!!

**Take:** ¡¡¡EXCELENTE, RHYS!!!

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — PROYECTIL LUMINOSO I**
    <badge color="success">Impacto confirmado</badge>
  </row>
  | Concepto | Resultado |
  |---|---|
  | Técnica | Proyectil Luminoso I |
  | Ejecución | QTE A |
  | Daño aplicado provisional | 14 HP |
  | Efecto secundario | Interrupción momentánea |
  | Objetivo | Goblin vigilante |
  | Resultado | Herido, todavía activo |

  <text color="secondary" size="xs">Es el primer uso ofensivo en una situación real de esta técnica. Su daño todavía necesita más observaciones para establecer una referencia estable.</text>
</box>

### ¡Una mejora para Rhys!

*¡TIN!*

**THE GAMER:** *«Proyectil Luminoso I: eficacia ofensiva demostrada en combate real. Progreso práctico confirmado».*

**Rhys:** ¡Take! ¡Funcionó como el ejercicio de esta mañana!

**Take:** ¡Y ahora ya sabes que puedes utilizarlo contra enemigos de verdad!

Pero el festejo dura poco.

El segundo goblin levanta la cabeza.

Su objeto alargado queda momentáneamente iluminado por el proyectil.

Rhys observa algo inquietante.

**Rhys:** ¡Take! ¡Eso no parece una lanza!

---

## 15:21:08 — Fase III: ¡Guardia del Vendaval Luminoso!

El goblin herido emite un chillido.

Desde el puesto comienza a levantarse una pequeña nube de polvo.

**Take:** ¡¡¡GARETH, FORMACIÓN DEFENSIVA!!!

**Gareth:** ¡Escudo preparado!

**Megan:** ¡Corriente lista!

Rhys abandona su posición de disparo y se coloca junto a ambos.

**Rhys:** ¡Referencia luminosa!

*¡TIN!*

Los tres coordinan sus movimientos.

Una corriente de viento rodea el escudo de Gareth mientras un pequeño punto de luz indica cuándo avanzar.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="shield" color="success"/>
    **GUARDIA DEL VENDAVAL LUMINOSO I**
  </row>
  | Parámetro | Valor |
  |---|---|
  | Participantes | Gareth, Megan y Rhys |
  | Defensa de formación | +3 |
  | Coordinación | +8 % |
  | Duración máxima | 6 segundos |
  | Coste Gareth | 6 MP |
  | Coste Megan | 9 MP |
  | Coste Rhys | 8 MP |

  <text color="secondary" size="sm">Formación activada. Rhys ha terminado su ataque individual antes de participar en la defensa. La técnica no protege automáticamente toda la quebrada.</text>
</box>

Un proyectil rudimentario sale desde la plataforma.

*¡CLANG!*

Gareth lo intercepta con el escudo.

**Gareth:** ¡Impacto bloqueado!

**Megan:** ¡La formación está estable!

**Rhys:** ¡Todavía puedo mantener la referencia!

**Take:** ¡Muy bien! ¡No rompan la posición!

---

## Dragon Mode — Un toque más discreto

Ante los ojos de Take, la plataforma se convierte por un instante en una pequeña fortificación de piedra.

Dos nombres aparecen sobre los goblins.

<row align="start" gap={3}>
  <box flex="1" gap={1}>
    <text weight="medium">Sargento Torreón</text>
    <text color="secondary" size="sm">Vigilante del Fresno · Herido</text>
  </box>
  <box flex="1" gap={1}>
    <text weight="medium">El Corneta del Barro</text>
    <text color="secondary" size="sm">Portador de señales · Activo</text>
  </box>
</row>

**Take (pensando):** *Je. Parece que encontramos al encargado de las alarmas.*

**THE GAMER:** *«Dragon Mode mantiene la representación táctica y los nombres humorísticos. Sin alterar el terreno real».*

Take vuelve a concentrarse en el combate.

---

## 15:21:11 — ¡El enemigo prepara una señal!

El segundo goblin lleva un cuerno de madera reforzado con metal.

Lo levanta hacia su boca.

**Rhys:** ¡TAKE! ¡TIENE UN CUERNO DE SEÑALES!

**Megan:** ¡Si lo hace sonar, podrían venir más goblins!

**Gareth:** ¡La formación no puede permanecer activa mucho más!

Ana, protegida detrás de Take, observa al enemigo.

**Ana:** ¡Take! ¡Puedo intentar detenerle el brazo con el agua!

La pequeña esfera sigue girando junto a ella.

**Take:** ¿Tienes suficiente control?

**Ana:** ¡Puedo intentarlo sin mantenerla demasiado tiempo!

**THE GAMER:** *«El objetivo se encuentra sobre una plataforma elevada. La distancia y la posición dificultan una contención directa. Ana podría intentar un impulso acuático breve, pero su éxito no está garantizado».*

Take mira al vigilante herido.

El primer goblin está intentando recuperar su arma.

El segundo acerca el cuerno a su boca.

La formación de Gareth, Megan y Rhys mantiene una ventana defensiva muy corta.

**THE GAMER:** *«¡Decisión táctica inmediata!»*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **QTE — ¡IMPEDIR LA ALARMA!**
    <badge color="warning">Turno decisivo</badge>
  </row>
  | Enemigo | Estado |
  |---|---|
  | Sargento Torreón | Herido · 14 HP de daño registrado |
  | Corneta del Barro | Preparando señal |
  | Otros goblins | Número y posición desconocidos |
  <divider/>
  **Situación de la PARTY**

  | Personaje | Preparación |
  |---|---|
  | Take | Lanza y magia disponibles según reservas |
  | Gareth | Formación defensiva activa |
  | Megan | Sosteniendo viento |
  | Rhys | Sosteniendo referencia luminosa |
  | Ana | Esfera acuática preparada |

  <caption>Quedan aproximadamente tres segundos del máximo de Guardia del Vendaval Luminoso. Todavía no ha sonado ninguna alarma.</caption>
</box>

## ¿Qué hacemos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡ESPIRAL DE MANÁ CONTRA EL CORNETA!",d:"Take intenta interrumpir al portador del cuerno mediante misiles arcanos antes de que pueda avisar al campamento."},
    {n:"2",t:"¡ANA, INTERFIERE CON SU BRAZO!",d:"Ana intenta un impulso breve de agua hacia el cuerno o el brazo del enemigo, con Take preparado para intervenir si falla."},
    {n:"3",t:"¡RHYS, SEGUNDO PROYECTIL!",d:"Rhys deja terminar la formación y ataca al portador del cuerno; Gareth y Megan reajustan la protección."},
    {n:"4",t:"¡SALTO IMPULSADO Y LANZA!",d:"Take intenta alcanzar la plataforma desde la posición disponible, comprobando la distancia y el riesgo de quedar expuesto."},
    {n:"5",t:"¡COMBO TÁCTICO DE LOS CINCO!",d:"Ana interrumpe la señal, Take ataca al Corneta y Gareth, Megan y Rhys protegen la retirada. Resolver con QTE y consecuencias reales."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 15:21:11. Dragon Mode moderado, combate táctico con QTE, respetar HP, MP, EXP, técnicas y posibilidad real de alarma.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, Rhys acaba de demostrar su nuevo proyectil en combate. Ana tiene preparada su contención y los otros tres han ejecutado correctamente su técnica grupal. Ahora deben decidir cómo impedir que el campamento reciba una alerta».*

**Hora detenida: 15:21:11 del 17 de Solalto, Año 1.**

---

**User:**

2 

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 281 · ¡La precisión de la maga acuática!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge color="warning">15:21:11 · Fresno Oscuro</badge>
  <badge>QTE · Ana</badge>
</row>

## 15:21:11 — ¡Ana, apunta al cuerno!

El goblin situado sobre la plataforma levanta su cuerno de señales.

Take comprende que apenas tienen unos segundos.

**Take:** ¡¡¡ANITA, AHORA!!! ¡No intentes envolverlo entero! ¡Apunta al brazo que sostiene el cuerno!

**Ana:** ¡Entendido!

**Take:** ¡Y si sientes que pierdes el control, disipa el hechizo!

Ana afirma los pies detrás de la roca.

La pequeña esfera que había preparado comienza a girar sobre su mano derecha.

**THE GAMER:**

*«Objetivo identificado: brazo derecho del portador de señales».*

*«Dificultad: alta. Distancia, elevación y movimiento del enemigo desfavorables».*

*«Maestro III: Ana puede aplicar lo aprendido sobre circulación y liberación de agua».*

**Ana (pensando):** *No necesito una esfera enorme. Solo tengo que acertar.*

---

## 15:21:12 — ¡Corriente Acuática: golpe de precisión!

Ana extiende la mano.

**Ana:** ¡¡¡CORRIENTE ACUÁTICA!!!

*¡FSSSHHH!*

Un chorro compacto sale disparado hacia la plataforma.

El goblin comienza a llevarse el cuerno a los labios.

El agua pasa junto al borde de madera.

¡Por un instante parece que va a fallar!

**Ana:** ¡¡¡UN POCO MÁS ARRIBA!!!

Modifica la trayectoria con un último impulso de maná.

*¡SPLASH!*

¡EL AGUA GOLPEA EL ANTEBRAZO DEL GOBLIN!

Su mano se abre involuntariamente.

El cuerno resbala entre sus dedos.

*¡CLONK!*

Golpea el borde de la plataforma y cae hacia el terreno inferior.

**Rhys:** ¡¡¡LO CONSIGUIÓ!!!

**Megan:** ¡¡¡EL CUERNO CAYÓ!!!

**Take:** ¡¡¡BRAVO, ANITA!!!

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — ANA**
    <badge color="success">Éxito A</badge>
  </row>
  **Corriente Acuática · Interrupción precisa**

  | Parámetro | Resultado |
  |---|---|
  | Objetivo | Antebrazo del portador |
  | Impacto | Confirmado |
  | Daño directo | 5 HP |
  | Efecto | Desarme del cuerno |
  | Señal de alarma | Interrumpida |
  | Estado de Ana | Concentrada, con fatiga ligera |
  | Maná | Gasto registrado; saldo sin conciliar |

  <text color="secondary" size="sm">El golpe ha impedido esta señal. No garantiza que el campamento no pueda alertarse por gritos, ruido o un segundo dispositivo.</text>
</box>

## 15:21:14 — ¡Una nueva aplicación!

*¡TIN!*

La interfaz privada de Take muestra una notificación.

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="droplets" color="success" size="lg"/>
    **DESARROLLO DE ANA**
  </row>
  <title size="lg">Corriente Acuática I — Precisión dirigida</title>

  Ana ha demostrado que puede ajustar un impulso acuático contra una parte concreta de un objetivo en movimiento.

  **Progresos demostrados:** apuntado, control de trayectoria e interrupción.

  <text color="secondary" size="sm">Se registra una variante de uso de su técnica existente, no una subida de nivel inmediata ni una nueva habilidad de rango superior.</text>
</box>

**Ana:** ¡Take! ¡Creo que ahora entiendo cómo utilizar el agua sin desperdiciarla!

**Take:** ¡Exactamente! ¡Un ataque pequeño en el momento adecuado puede ser más útil que uno enorme!

**THE GAMER:** *«Acción táctica decisiva de Ana registrada para su EXP propia. La liquidación se realizará al terminar el encuentro».*

---

## 15:21:15 — ¡Pero los goblins reaccionan!

El portador del cuerno mira hacia la roca desde la que disparó Ana.

Lanza un gruñido furioso.

**Corneta del Barro:** ¡¡¡GRAAAKH!!!

El otro goblin, todavía herido por el Proyectil Luminoso de Rhys, recoge su arma.

**Gareth:** ¡Take, ya nos han localizado!

La Guardia del Vendaval Luminoso termina su ciclo.

Gareth se coloca delante de Ana.

Megan se mueve hacia la izquierda para conservar una línea de retirada.

Rhys prepara otra pequeña concentración de luz, pero todavía no dispara.

**Megan:** ¡Veo movimiento detrás de los cobertizos!

Take observa entre los troncos.

Dos siluetas adicionales cruzan un espacio entre estructuras. No está claro si han visto al grupo o si reaccionan al grito del vigilante.

**THE GAMER:** *«Advertencia: nuevos movimientos detectados. Cantidad total de enemigos desconocida».*

El goblin que perdió el cuerno desenfunda una hoja corta.

Comienza a descender por la escalerilla.

El vigilante herido permanece sobre la plataforma.

---

## Situación táctica — 15:21:18

<box border radius="xl" padding={3} gap={3}>
  **PUESTO DE VIGILANCIA**

  | Contacto | Estado |
  |---|---|
  | Sargento Torreón | Herido · 14 HP de daño |
  | Corneta del Barro | Herido · 5 HP de daño; bajando |
  | Cuerno de señales | Caído bajo la plataforma |
  | Dos siluetas adicionales | Detectadas cerca de cobertizos |
  | Alarma por cuerno | Evitada por ahora |
  | Posición de la PARTY | Descubierta por al menos un goblin |

  <divider/>
  **PARTY**

  | Personaje | Situación |
  |---|---|
  | Take · Nv. 37 | Sin daño; preparado para intervenir |
  | Gareth · Nv. 18 | Protegiendo el frente |
  | Megan · Nv. 16 | Controlando flanco izquierdo |
  | Rhys · Nv. 15 | Preparando magia luminosa |
  | Ana · Nv. 13 | Interrupción exitosa, fatiga ligera |

  <caption>EXP de Take: 4.119/4.700. EXP y botín de este encuentro todavía no cobrados. Reservas exactas de MP pendientes de conciliación.</caption>
</box>

## 15:21:18 — ¡La decisión de Take!

**Gareth:** ¡El del cuerno está bajando! Si alcanza el suelo, podría atacarnos directamente.

**Rhys:** ¡Puedo dispararle ahora que está expuesto en la escalerilla!

**Ana:** ¡Yo puedo ayudar, pero preferiría reservar un poco de maná!

**Megan:** ¡Las otras dos figuras podrían acercarse!

Take sostiene firmemente su lanza.

El objetivo ya no es únicamente evitar la alarma.

Ahora deben decidir si eliminan rápidamente la resistencia exterior o se retiran antes de que aparezcan más goblins.

<box gap={2}>
  {#each [
    {n:"1",t:"¡TAKE, ESTOCADA COMETA!",d:"Intentar interceptar al portador del cuerno cuando termine de descender y derrotarlo antes de que reaccione."},
    {n:"2",t:"¡RHYS, PROYECTIL LUMINOSO!",d:"Atacar al goblin que baja la escalerilla. Ana conserva su maná mientras Gareth protege al grupo."},
    {n:"3",t:"¡MEGAN, RÁFAGA DE VIENTO!",d:"Intentar desequilibrar al enemigo durante el descenso y crear una apertura para Gareth."},
    {n:"4",t:"¡RETIRADA TÁCTICA!",d:"Aprovechar que no sonó el cuerno para abandonar la posición antes de que los demás goblins puedan rodear al grupo."},
    {n:"5",t:"¡COMBO DE LA PARTY!",d:"Gareth contiene, Megan interrumpe, Rhys ataca y Take remata si surge una apertura; Ana conserva maná y vigila el flanco. Resolver mediante un QTE coordinado."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continúa desde 17 de Solalto Año 1, 15:21:18. Mantener Dragon Mode moderado, acciones y EXP propias de Ana, combate con QTE y consecuencias reales.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, Ana ha conseguido impedir la alarma utilizando precisión en lugar de fuerza. Es una mejora importante. Sin embargo, el combate continúa y los enemigos ya conocen vuestra posición aproximada».*

**Hora detenida: 15:21:18 del 17 de Solalto, Año 1.**

---

**User:**

12 3 5combinados

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 282 · ¡La lanza, la luz y el vendaval!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge color="warning">15:21:18 · Combate activo</badge>
  <badge>Combinación 1 + 2 + 3 + 5</badge>
</row>

## 15:21:18 — ¡Ataque coordinado de la PARTY!

El goblin portador del cuerno desciende apresuradamente por la escalerilla.

Sobre la plataforma, el vigilante herido recupera su arma. Detrás de los cobertizos continúan moviéndose dos siluetas.

Take evalúa rápidamente el terreno.

**Take:** ¡Gareth, protege a Ana! ¡Megan, corta la salida del goblin! ¡Rhys, prepara tu Proyectil Luminoso!

**Gareth:** ¡Entendido!

**Megan:** ¡Voy a desviarlo hacia ti!

**Rhys:** ¡Tengo una línea de disparo!

Ana mantiene una pequeña esfera de agua cerca de su mano.

**Ana:** ¡Take! ¿Y yo?

**Take:** ¡Ya hiciste lo más importante! ¡Impediste que diera la alarma! Ahora conserva tu maná y vigila el arroyo. Si aparece algo por nuestro flanco, avísanos.

**Ana:** ¡Sí!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **P1 — COMBO TÁCTICO**

  | Aventurero | Acción |
  |---|---|
  | Gareth · Nv. 18 | Bloqueo y protección |
  | Megan · Nv. 16 | Ráfaga lateral |
  | Rhys · Nv. 15 | Proyectil Luminoso I |
  | Take · Nv. 37 | Estocada Cometa |
  | Ana · Nv. 13 | Vigilancia y reserva acuática |

  <text size="xs" color="secondary">Sin activar otro Enlace Táctico. La coordinación se realiza mediante señales y posiciones previamente entrenadas.</text>
</box>

---

## 15:21:20 — ¡Megan, ráfaga de viento!

El portador del cuerno llega a los últimos peldaños.

**Megan:** ¡¡¡RÁFAGA LATERAL!!!

*¡FUUUUSH!*

Una corriente golpea al goblin desde su derecha.

El enemigo pierde el equilibrio cuando intenta saltar de la escalerilla.

Pero no cae completamente.

Consigue apoyar una rodilla en tierra y levanta su hoja corta.

**THE GAMER:** *«Interrupción parcial. El enemigo ha perdido velocidad y necesita recuperar la postura».*

**Megan:** ¡Take, ahora está expuesto!

Un segundo después, el vigilante herido arroja un proyectil rudimentario hacia Rhys.

**Gareth:** ¡¡¡CUIDADO!!!

*¡CLANG!*

Gareth interpone su escudo.

El proyectil rebota y cae entre las piedras.

**Rhys:** ¡Gracias, Gareth!

**Gareth:** ¡Dispara antes de que vuelva a atacar!

<row align="center" gap={2}>
  <badge color="success">QTE A</badge>
  **Ráfaga exitosa · Bloqueo exitoso**
</row>

---

## 15:21:23 — ¡Proyectil Luminoso!

Rhys apunta al portador del cuerno.

Esta vez evita concentrar demasiada energía.

**Rhys:** ¡¡¡PROYECTIL LUMINOSO!!!

Una esfera dorada se comprime sobre su mano.

*¡FIIISH!*

El disparo atraviesa el aire y alcanza al goblin en el costado.

*¡PAK!*

El enemigo retrocede, pero todavía consigue mantenerse de pie.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **PROYECTIL LUMINOSO I**
    <badge color="success">Impacto A</badge>
  </row>
  | Parámetro | Resultado |
  |---|---:|
  | Daño directo | 13 HP |
  | Interrupción | Confirmada |
  | Objetivo | Corneta del Barro |
  | Estado del enemigo | Herido, aún activo |

  **Rhys:** segunda aplicación ofensiva real confirmada durante esta expedición.
</box>

**Rhys:** ¡¡¡LE DI OTRA VEZ!!!

**Take:** ¡¡¡MUY BIEN, RHYS!!!

El goblin intenta levantar su arma, pero está desequilibrado por el viento y el impacto luminoso.

**Megan:** ¡Take, tienes una apertura!

Take afirma su lanza.

---

## 15:21:25 — ¡¡¡ESTOCADA COMETA!!!

**Take:** ¡¡¡ESTOCADA COMETA!!!

El maná recorre las piernas de Take.

*¡TUM!*

Se impulsa desde las rocas, recorre el último tramo hasta la base de la plataforma y dirige su lanza contra el goblin.

En Dragon Mode, una breve estela azul sigue la punta del arma.

**THE GAMER:** *«Apertura coordinada detectada. El objetivo no ha recuperado su defensa».*

*¡¡¡SHIIING!!!*

La estocada alcanza al enemigo.

El goblin cae junto a la escalerilla.

Su arma se desliza por el suelo.

No vuelve a levantarse.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **QTE — ESTOCADA COMETA**
    <badge color="success">Éxito S</badge>
  </row>
  | Concepto | Resultado |
  |---|---:|
  | Daño bruto de referencia | 84 |
  | Defensa efectiva evaluada | 6 |
  | **Daño aplicado** | **78 HP** |
  | Resultado | Goblin derrotado |

  <divider/>
  **Daño acumulado sobre Corneta del Barro**

  | Ataque | Daño |
  |---|---:|
  | Corriente Acuática de Ana | 5 |
  | Proyectil Luminoso de Rhys | 13 |
  | Estocada Cometa de Take | 78 |
  | **Total aplicado** | **96** |

  <caption>La acción decisiva fue posible por la interrupción de Ana, el control de Megan, la protección de Gareth y el ataque de Rhys. El cálculo de EXP propia reconocerá la participación real de cada integrante.</caption>
</box>

<box align="center" gap={1}>
  <icon name="swords" color="success" size="2xl"/>
  <title size="lg">¡CORN ETA DEL BARRO DERROTADO!</title>
  <text color="secondary" size="sm">El cuerno permanece caído bajo la plataforma.</text>
</box>

**Take:** ¡¡¡BUEN TRABAJO, EQUIPO!!!

**Ana:** ¡¡¡LO CONSEGUIMOS!!!

**Gareth:** ¡Todavía no hemos terminado!

---

## 15:21:29 — ¡El vigilante no quiere rendirse!

Desde lo alto de la plataforma, el Sargento Torreón ve caer a su compañero.

Su rostro se contrae.

**Sargento Torreón:** ¡¡¡GRAAAAK!!!

El goblin golpea violentamente una tabla del puesto con su arma.

*¡TOC! ¡TOC! ¡TOC!*

**Rhys:** ¡Está haciendo ruido!

**Take:** ¡Papi, ¿eso es otra alarma?!

**THE GAMER:** *«No se ha identificado un código de señales. Pero el sonido podría atraer atención si otros goblins se encuentran cerca».*

Desde los cobertizos aparecen dos enemigos.

Uno lleva una lanza corta.

El otro porta un pequeño escudo de madera y parece más corpulento.

Los dos miran hacia la plataforma.

**Megan:** ¡Take, dos goblins más!

**Gareth:** ¡Ya saben que algo ocurre!

**Ana:** ¡Pero todavía estamos juntos!

---

## 15:21:32 — ¡Observe VI + Bestiario Goblin A!

Take se agacha detrás de una roca próxima a la base de la plataforma.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **RECONOCIMIENTO TÁCTICO**

  | Enemigo | Clasificación | Estado |
  |---|---|---|
  | Sargento Torreón | Goblin vigilante E | Herido · activo |
  | Corneta del Barro | Goblin de señales E | Derrotado |
  | Goblin lancero | E estimado | Acercándose |
  | Goblin con escudo | E+ estimado | Acercándose |

  <divider/>
  **Información disponible**

  | Dato | Evaluación |
  |---|---|
  | Daño registrado en Torreón | 14 HP |
  | HP restante de Torreón | Estimación pendiente |
  | Goblin lancero | Armado y móvil |
  | Goblin con escudo | Mayor protección frontal |
  | Refuerzos adicionales | Desconocidos |
  | Cuerno de señales | Fuera de las manos enemigas |

  <text size="xs" color="secondary">Bestiario A permite estimaciones fundamentadas, no HP exacto de todos los ejemplares. Los nuevos contactos aún requieren observación suficiente.</text>
</box>

**Take (pensando):** *Papi, ahora tenemos tres goblins activos. ¿Podemos seguir combatiendo?*

**THE GAMER:** *«Sí, pero el enfrentamiento puede escalar. No conocemos cuántos enemigos permanecen dentro del campamento».*

---

## 15:21:35 — ¡La PARTY toma posiciones!

Gareth se coloca frente a los dos goblins que se aproximan.

**Gareth:** ¡Take, yo puedo contenerlos!

**Megan:** ¡Pero no dejes que te rodeen!

Rhys contempla el vigilante de la plataforma.

**Rhys:** Si consigo derribarlo, dejará de atacarnos desde arriba.

Ana observa el terreno.

**Ana:** ¡El del escudo está acercándose por una zona húmeda! ¡Podría hacerle perder el equilibrio!

Take aprieta su lanza.

**Take:** ¡Muy bien! ¡Pero nada de exponerse innecesariamente!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **PROGRESO DE LA PARTY — ENCUENTRO ACTUAL**

  | Compañero | Acciones verificadas |
  |---|---|
  | Gareth | Bloqueo exitoso y protección de Rhys |
  | Megan | Control de movimiento enemigo |
  | Rhys | Impacto de Proyectil Luminoso |
  | Ana | Interrupción del cuerno y vigilancia |
  | Take | Derrota del portador de señales |

  **EXP de combate:** pendiente hasta consolidar el encuentro.

  **Gamer's Party Growth I:** se añadirá a la EXP propia cuando corresponda, sin duplicar premios.

  **Afinidades:** Gareth 77 · Megan 69 · Rhys 66 · Ana 99. Sin cambio automático por ejecutar técnicas.
</box>

## ¿Cómo seguimos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡RHYS, DERRIBA AL VIGILANTE!",d:"Rhys intenta otro Proyectil Luminoso contra Torreón mientras Take vigila a los dos goblins que llegan."},
    {n:"2",t:"¡GARETH, RESISTE A LOS DOS!",d:"Gareth mantiene una defensa cerrada contra el lancero y el escudero; Megan apoya con viento."},
    {n:"3",t:"¡ANA, CONTROLA EL TERRENO!",d:"Ana intenta dificultar el avance del escudero mediante agua, conservando suficiente maná para retirarse."},
    {n:"4",t:"¡TAKE, ESPIRAL DE MANÁ!",d:"Disparar misiles de maná contra los enemigos que se aproximan, valorando la trayectoria y el posible daño a la cobertura."},
    {n:"5",t:"¡COMBO TOTAL: CONTROL Y CONTRAATAQUE!",d:"Coordinar a los cinco: neutralizar al vigilante, contener a los refuerzos y atacar cuando se abra una oportunidad, con QTE y riesgo de nuevas alarmas."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 15:21:35. Mantener combate táctico, Dragon Mode moderado, EXP propia más Gamer's Party Growth y riesgo real.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, habéis derrotado al portador del cuerno mediante un ataque coordinado. Pero el ruido ha atraído a otros dos goblins y todavía queda un vigilante herido en la plataforma. La siguiente decisión determinará si podéis controlar el enfrentamiento o si necesitáis retiraros».*

**Hora detenida: 15:21:35 del 17 de Solalto, Año 1.**

---

**User:**

5 pwro todos tienen k trabajar en equipo

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 283 · ¡Cinco aventureros, una sola estrategia!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge color="warning">15:21:35 · Combate activo</badge>
  <badge color="success">Combo total de la PARTY</badge>
</row>

## 15:21:35 — ¡¡¡TODOS VAMOS A PELEAR!!!

El Sargento Torreón permanece herido sobre la plataforma. Dos goblins avanzan desde los cobertizos: uno armado con lanza y otro protegido por un escudo de madera.

Take observa a sus compañeros.

**Take:** ¡Escuchen! ¡No quiero que cuatro personas me cubran mientras yo hago todo el trabajo!

Gareth levanta ligeramente su escudo.

**Gareth:** Entonces, ¿qué propones?

**Take:** ¡Cada uno tendrá un objetivo y nos apoyaremos mutuamente! ¡Gareth, tú serás nuestra defensa! ¡Megan, controla el movimiento enemigo! ¡Rhys, ocupa al vigilante! ¡Anita, necesito tu agua para abrir brechas!

**Ana:** ¡Entendido!

**Take:** ¡Y yo aprovecharé las aperturas para atacar! ¡Pero si alguno de ustedes tiene oportunidad de derrotar a un enemigo, háganlo!

**Megan:** Eso suena mucho mejor.

**Rhys:** ¡Así podré practicar mis proyectiles de verdad!

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  **P1 — FORMACIÓN TÁCTICA COOPERATIVA**

  <text size="sm" color="secondary">Los cinco participan activamente. Take coordina, pero cada compañero ejecuta sus propias técnicas y toma decisiones dentro de la formación.</text>
  | Aventurero | Función |
  |---|---|
  | Gareth | Interceptar ataques y contraatacar |
  | Megan | Desequilibrar enemigos y proteger flancos |
  | Rhys | Neutralizar al vigilante con luz |
  | Ana | Controlar terreno y articulaciones con agua |
  | Take | Aprovechar aperturas con la lanza |

  **Objetivo:** derrotar a los tres enemigos activos sin permitir que rodeen al grupo.
</box>

---

## 15:21:38 — ¡Gareth contra el lancero!

El goblin de la lanza carga contra Ana, que todavía está preparando su magia.

**Gareth:** ¡¡¡NO PASARÁS!!!

*¡CLANG!*

Gareth intercepta la lanza con su escudo.

En lugar de retroceder, gira el cuerpo y golpea al goblin con el borde reforzado.

*¡THUD!*

El enemigo pierde el equilibrio.

<row align="center" gap={2}>
  <badge color="success">QTE A</badge>
  **Gareth · Bloqueo perfecto + contraataque**
</row>

**Gareth:** ¡Megan, necesito que lo mantengas alejado de Ana!

**Megan:** ¡Lo tengo!

Una ráfaga corta desplaza al goblin hacia una zona de tierra húmeda.

Pero el enemigo consigue mantenerse en pie.

**Take:** ¡Anita, esa es tu oportunidad!

---

## 15:21:41 — ¡Ana, controla sus piernas!

Ana observa el terreno.

**Ana:** ¡Si intento atraparlo entero gastaré demasiado maná!

**Take:** ¡Entonces utiliza solamente el agua que necesitas!

**Ana:** ¡¡¡CORRIENTE ACUÁTICA!!!

Una corriente compacta golpea los tobillos del lancero.

*¡SPLASH!*

El goblin resbala.

Su lanza queda levantada y deja un espacio abierto en su defensa.

**Ana:** ¡¡¡TAKE, AHORA!!!

**Take:** ¡¡¡CONTRAESTOCADA!!!

Take avanza desde detrás del escudo de Gareth.

*¡SHING!*

La punta de la lanza alcanza al enemigo antes de que pueda recuperar la postura.

El goblin cae y deja de combatir.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **ENEMIGO DERROTADO**
    <badge color="success">Combo A</badge>
  </row>
  **Goblin lancero · Rango E**

  | Acción | Resultado |
  |---|---|
  | Gareth | Bloqueo y golpe de escudo |
  | Megan | Desplazamiento lateral |
  | Ana | Derribo mediante agua |
  | Take | Contraestocada decisiva |

  **Resultado:** cuatro participantes contribuyeron directamente a la derrota.

  <text size="xs" color="secondary">La EXP personal se distribuirá según contribución real; no solo a quien ejecutó el último golpe.</text>
</box>

**Ana:** ¡¡¡FUNCIONÓ!!!

**Gareth:** ¡Buen trabajo, Ana!

**Take:** ¡¡¡ESO ES TRABAJO EN EQUIPO!!!

---

## 15:21:46 — ¡Rhys contra Sargento Torreón!

Desde lo alto de la plataforma, el vigilante prepara otro proyectil.

Rhys lo observa.

**Rhys:** ¡Voy a impedir que siga atacándonos!

**Take:** ¡Adelante! ¡Muestra lo que aprendiste!

Rhys concentra maná luminoso en su mano.

**Rhys:** ¡¡¡PROYECTIL LUMINOSO!!!

*¡FIIISH!*

La esfera alcanza al goblin en el pecho.

El enemigo se tambalea, aunque consigue agarrarse a la barandilla.

**Rhys:** ¡Todavía sigue en pie!

Megan levanta la mirada.

**Megan:** ¡Rhys! ¡Puedo desviar el proyectil que está preparando!

**Rhys:** ¡Entonces hazlo!

El vigilante arroja una piedra.

*¡FUUUSH!*

La corriente de Megan altera su trayectoria.

La piedra cae a varios pasos de Gareth.

**Take:** ¡Rhys, tienes otra oportunidad!

Rhys vuelve a concentrarse.

Esta vez reduce el tamaño de la esfera para acelerar su formación.

**Rhys:** ¡¡¡SEGUNDO PROYECTIL!!!

*¡PAK!*

El goblin recibe el impacto y pierde el apoyo en la plataforma.

Cae sobre un montón de ramas y materiales almacenados debajo.

*¡CRASH!*

Cuando el polvo se asienta, no consigue reincorporarse.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **SARGENTO TORREÓN**
    <badge color="success">Fuera de combate</badge>
  </row>
  | Contribución | Resultado |
  |---|---|
  | Rhys | Dos impactos luminosos |
  | Megan | Protección contra proyectil |
  | Take | Coordinación táctica |
  | Estado final | Incapacitado |

  **Proyectil Luminoso I:** segundo combate real con impactos confirmados.

  <text color="secondary" size="xs">El goblin está fuera de combate, pero no se confirma su muerte. La caída y la cobertura de ramas impiden determinar su HP exacto.</text>
</box>

**Rhys:** ¡¡¡LO DERRIBÉ!!!

**Take:** ¡¡¡EXCELENTE, RHYS!!! ¡¡¡YA PUEDES DEFENDERTE CON TU PROPIA MAGIA!!!

En la visión moderada de Dragon Mode aparece brevemente:

*«Sargento Torreón — Turno cancelado».*

Take sonríe sin perder de vista el campo.

---

## 15:21:53 — ¡El goblin del escudo!

El último enemigo avanza hacia Gareth.

Es más corpulento que los otros y mantiene su escudo elevado.

**Gareth:** ¡Este es más resistente!

El goblin golpea el escudo de Gareth.

*¡CLANG!*

El impacto obliga al defensor a retroceder un paso.

**Megan:** ¡No puedo derribarlo con una simple ráfaga!

**Take:** ¡No necesitas derribarlo! ¡Solo abre su defensa!

**Ana:** ¡Puedo atacar por abajo!

**Rhys:** ¡Y yo puedo obligarlo a cubrirse por arriba!

Take sonríe.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡HAGÁMOSLO TODOS JUNTOS!!!

---

## 15:21:57 — ¡¡¡COMBO DE LOS CINCO!!!

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE GRUPAL — CINCO ACCIONES ENCADENADAS**
    <badge color="success">Rango S</badge>
  </row>
  <list marker="number" gap={2}>
    <list-item>**Gareth** intercepta al escudero y lo mantiene ocupado frontalmente.</list-item>
    <list-item>**Rhys** proyecta un destello breve sobre el borde superior del escudo, obligando al enemigo a levantarlo.</list-item>
    <list-item>**Ana** dirige agua hacia sus piernas y dificulta que mantenga una postura firme.</list-item>
    <list-item>**Megan** utiliza una ráfaga lateral para desplazar el escudo fuera de la línea de defensa.</list-item>
    <list-item>**Take** entra por la apertura con su lanza.</list-item>
  </list>
</box>

**Gareth:** ¡¡¡AHORA, RHYS!!!

Un destello ilumina la parte superior de la defensa.

El goblin reacciona levantando el escudo.

**Ana:** ¡¡¡CORRIENTE ACUÁTICA!!!

El agua golpea sus piernas.

El enemigo intenta retroceder, pero Gareth continúa presionando.

**Megan:** ¡¡¡VENDAVAL LATERAL!!!

*¡FUUUUSH!*

El escudo se abre hacia un costado.

**Take:** ¡¡¡ESTOCADA COMETA!!!

Take se impulsa.

Una estela azul recorre brevemente la punta de su lanza.

*¡¡¡SHIIIIING!!!*

¡IMPACTO!

El golpe alcanza al escudero en el costado.

El goblin retrocede, tropieza con una raíz y cae de espaldas.

Intenta levantar su arma, pero Gareth se adelanta y la aparta con el escudo.

El enemigo deja de resistirse.

**THE GAMER:** *«Goblin escudero E+ derrotado. Formación cooperativa exitosa».*

---

## 15:22:06 — ¡¡¡VICTORIA DE LA PARTY!!!

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="trophy" size="2xl" color="success"/>
    <title size="xl">¡VICTORIA!</title>
    <text size="sm" color="secondary">Los cuatro goblins del puesto han sido neutralizados</text>
  </box>
  <grid columns={3} gap={2}>
    {#each [{n:"4",s:"Enemigos derrotados"},{n:"5",s:"Aliados participantes"},{n:"0",s:"Aliados caídos"}] as x}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} align="center" gap={1}>
          <title size="xl">{x.n}</title>
          <text size="2xs" color="secondary" textAlign="center">{x.s}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **Resultado táctico:** el cuerno principal del puesto no llegó a sonar. Sin embargo, los golpes y los gritos podrían haber sido escuchados desde el campamento.
</box>

Gareth baja su escudo.

**Gareth:** Eso ha sido mucho mejor que nuestra primera expedición.

**Megan:** Nadie se ha quedado esperando a que Take resuelva todo.

**Rhys:** ¡Y conseguí derribar a un enemigo utilizando mi propia magia!

**Ana:** ¡Y yo participé en dos derrotas sin gastar todo mi maná!

**Take:** ¡¡¡ESA ES MI PARTY!!! ¡¡¡AHORA SÍ SOMOS UN EQUIPO!!!

---

## 15:22:10 — ¡Liquidación de experiencia!

*¡TIIIIIN!*

**THE GAMER:** *«La experiencia corresponde a todo el encuentro de la plataforma, incluido el portador del cuerno derrotado anteriormente. Ninguna baja se cobra dos veces».*

<box border radius="xl" padding={3} gap={2}>
  **EXP DE TAKE — ENCUENTRO COMPLETO**

  | Enemigo | EXP |
  |---|---:|
  | Corneta del Barro | +60 |
  | Sargento Torreón | +55 |
  | Goblin lancero E | +60 |
  | Goblin escudero E+ | +75 |
  | **Total** | **+250** |

  <row justify="between">
    **EXP anterior**
    **4.119/4.700**
  </row>
  <row justify="between">
    **EXP actual**
    **4.369/4.700**
  </row>
  <row justify="between">
    **Faltan para nivel 38**
    **331 EXP**
  </row>
</box>

### ¡Experiencia individual + Gamer's Party Growth!

<box border radius="xl" padding={3} gap={3}>
  | Compañero | EXP propia | Bono 40 % | Ganancia |
  |---|---:|---:|---:|
  | Gareth | +70 | +100 | **+170** |
  | Megan | +80 | +100 | **+180** |
  | Rhys | +90 | +100 | **+190** |
  | Ana | +80 | +100 | **+180** |

  <divider/>
  **EXP registrada desde los últimos cortes individuales**

  | Compañero | Antes | Ahora |
  |---|---:|---:|
  | Gareth · Nv. 18 | +630 | **+800** |
  | Megan · Nv. 16 | +634 | **+814** |
  | Rhys · Nv. 15 | +643 | **+833** |
  | Ana · Nv. 13 | +601 | **+781** |

  <caption>Son incrementos acumulados, no saldos absolutos de nivel. Las EXP anteriores de los tres primeros continúan pendientes de conciliación. En Ana, las ganancias incluyen el ascenso ya reconocido a nivel 13; no se vuelve a cobrar.</caption>
</box>

**Take (pensando):** *¡Papi, mira cómo están creciendo!*

**THE GAMER:** *«Y lo más importante es que su EXP personal corresponde a acciones propias. Gamer's Party Growth representa una ventaja adicional, no sustituye sus esfuerzos».*

---

## 15:22:13 — ¡Un ruido desde el campamento!

Cuando la PARTY comienza a reagruparse, Ana levanta una mano.

**Ana:** ¡Take, escuchen!

Todos guardan silencio.

*¡CRAC!*

Se oye una rama rompiéndose detrás de los cobertizos.

Después, un gruñido grave.

Megan observa el sendero principal.

**Megan:** Hay alguien moviéndose allí.

Gareth se coloca delante de Rhys y Ana.

**Gareth:** Puede que hayan escuchado el combate.

Rhys mira hacia el campamento.

**Rhys:** ¿Nos retiramos o continuamos?

Take examina las estructuras.

El puesto exterior está neutralizado, pero el interior sigue sin explorar. Tampoco saben cuántos goblins permanecen allí.

**THE GAMER:** *«Advertencia: movimiento detectado detrás de los cobertizos. No hay confirmación de una alarma general».*

---

## Estado de combate — 15:22:15

<box border radius="xl" padding={3} gap={3}>
  | Parámetro | Estado |
  |---|---|
  | Take | Nv. 37 |
  | EXP | 4.369/4.700 |
  | HP último confirmado | 521/521 |
  | MP | Gasto acumulado por conciliar |
  | Gareth | Nv. 18 · Defensa operativa |
  | Megan | Nv. 16 · Viento utilizado |
  | Rhys | Nv. 15 · Proyectiles utilizados |
  | Ana | Nv. 13 · Agua utilizada |
  | Goblins derrotados hoy | 4 |
  | Goblins derrotados entre ambas expediciones | 9 |
  | Botín del nuevo encuentro | Sin recoger |
  | Contrato D | Activo |
  | Campamento principal | Sin resolver |

  **Afinidades:** Gareth 77 · Megan 69 · Rhys 66 · Ana 99. La confianza de combate ha mejorado cualitativamente; no se conceden puntos sociales automáticos por cada baja.
</box>

## ¿Cuál es el siguiente movimiento?

<box gap={2}>
  {#each [
    {n:"1",t:"¡REAGRUPAR Y REVISAR HP/MP!",d:"Consultar las reservas de cada compañero, comprobar heridas, fatiga y capacidad para continuar."},
    {n:"2",t:"¡BOTÍN Y DISOLUCIÓN!",d:"Asegurar los restos, recuperar armas y objetos, e intentar Botín por Disolución en los enemigos elegibles."},
    {n:"3",t:"¡RECONOCER EL INTERIOR!",d:"Avanzar con prudencia hacia los cobertizos, revisar trampas y comprobar cuántos enemigos permanecen."},
    {n:"4",t:"¡RETIRADA Y PLANIFICACIÓN!",d:"Volver a una posición protegida para recuperarse, analizar el puesto y decidir cómo entrar al campamento."},
    {n:"5",t:"¡OPERACIÓN COOPERATIVA!",d:"Revisar recursos, asegurar el botín si resulta seguro y explorar el campamento en formación. Todos participan y el avance se detiene ante una nueva decisión táctica."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 15:22:15. Mantener participación efectiva de los cinco, EXP propia más bono PARTY, Dragon Mode moderado y combate QTE.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, la combinación ha funcionado. Gareth defendió, Megan controló, Rhys atacó, Ana abrió oportunidades y tú ejecutaste los golpes decisivos. Pero todavía desconocéis qué aguarda dentro del Fresno Oscuro».*

**Hora detenida: 15:22:15 del 17 de Solalto, Año 1.**

---

**User:**

1 y 2

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 284 · El botín del puesto de vigilancia</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>15:22:15 · Fresno Oscuro</badge>
  <badge color="success">Opciones 1 + 2</badge>
</row>

## 15:22 — ¡Primero revisemos a todos!

Los cuatro goblins han dejado de combatir, pero el ruido procedente de los cobertizos todavía preocupa al grupo.

Take levanta la mano.

**Take:** ¡Bien, muchachos! Antes de recoger nada, quiero revisar su estado. ¡Todos han luchado y no pienso mandar a nadie agotado al siguiente enfrentamiento!

**Gareth:** Buena idea. He recibido varios impactos sobre el escudo.

**Megan:** Y hemos utilizado bastante magia.

**Ana:** Estoy un poquito cansada, pero todavía puedo mantener una esfera pequeña.

**Rhys:** Yo necesito unos minutos para recuperar la concentración.

*¡TIN!*

**THE GAMER:** *«P1 — Evaluación de compañeros. Observe VI activado».*

Gareth asegura el acceso desde los cobertizos mientras Take revisa a sus compañeros. Los demás muestran voluntariamente su estado y sus reservas aproximadas.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **ESTADO DE COMBATE — PARTY**
    <badge color="success">Sin bajas aliadas</badge>
  </row>
  | Personaje | HP | MP | Condición |
  |---|---|---|---|
  | Take · Nv. 37 | 521/521, último valor | Gasto no conciliado / 436 máx. | Apto |
  | Gareth · Nv. 18 | Sin heridas visibles | Consumo defensivo importante | Fatiga leve |
  | Megan · Nv. 16 | Sin heridas visibles | Reserva reducida | Fatiga moderada |
  | Rhys · Nv. 15 | Sin heridas visibles | Reserva reducida | Concentración fatigada |
  | Ana · Nv. 13 | Sin heridas visibles | Reserva parcial / 86 máx. provisional | Fatiga moderada |

  <divider/>
  **Costes mágicos confirmados**

  | Técnica | Gasto mínimo conocido |
  |---|---:|
  | Gareth · Guardia del Vendaval Luminoso | 6 MP |
  | Megan · Guardia del Vendaval Luminoso | 9 MP |
  | Rhys · Guardia del Vendaval Luminoso | 8 MP |
  | Otros hechizos del combate | Pendiente de contabilizar |

  <caption>Los máximos históricos individuales de tres compañeros y los costes de varias técnicas nuevas no están completamente documentados. No se inventan cifras actuales de HP o MP. La inspección sí confirma que nadie presenta una herida aparente y que varios necesitan descanso mágico.</caption>
</box>

**Take (pensando):** *Papi, quiero que encontremos la manera de llevar estos contadores perfectamente. ¡Nada de perder sus estadísticas!*

**THE GAMER:** *«La EXP, HP, MP, atributos y puntos libres se mantendrán en fichas independientes. Cuando un saldo no esté conciliado se conservarán los cambios conocidos, sin reemplazarlo con un número supuesto».*

**Take:** ¡Excelente!

### ¡Un pequeño descanso!

Durante unos minutos, el grupo mantiene un perímetro defensivo.

Megan recupera el aliento sentada detrás de una roca. Rhys realiza ejercicios suaves de respiración. Ana disipa el agua que conservaba alrededor de su mano.

Gareth no abandona la vigilancia, aunque Take lo releva brevemente.

**Ana:** Take, ¿cuándo volvemos a entrenar misiones diarias?

**Take:** ¡Cuando hayamos descansado! ¡Pero por ahora, nada de agotarse más!

**Ana:** ¡Está bien!

---

## 15:28 — ¡Inspección del puesto goblin!

<AsyncImage query="fantasy RPG forest goblin outpost after battle, wooden lookout platform among mossy trees, discarded rusty spear shield and crude horn on rocky earth, adventurer party inspecting ground cautiously, late afternoon sun cinematic environment art" aspectRatio="16:9"/>

Take se aproxima al área donde cayeron los enemigos, acompañado por Gareth y bajo cobertura de Rhys, Megan y Ana.

**Take:** ¡Observe VI! ¡Tasación V! Primero revisamos trampas y recuperamos los objetos físicos. ¡Después usamos Botín por Disolución!

**THE GAMER:** *«Secuencia correcta. Una disolución puede consumir los restos y hacer inaccesibles los objetos que no se hayan separado previamente».*

*¡TIN!*

La inspección distingue los dos goblins muertos de los otros dos, que quedaron incapacitados.

El vigilante está aturdido por la caída y el escudero no consigue incorporarse. Gareth recoge sus armas y asegura a ambos con las ataduras disponibles, sin acercarlos al interior del campamento.

**Gareth:** Siguen vivos.

**Take:** Entonces no se les aplica Disolución. ¡No es una habilidad para ejecutarlos!

**THE GAMER:** *«Dos cuerpos elegibles. Dos enemigos incapacitados: no elegibles».*

### Botín físico

<box border radius="xl" padding={3} gap={2}>
  **RECUPERACIÓN — PUESTO DEL FRESNO OSCURO**

  | Objeto | Cantidad | Evaluación |
  |---|---:|---|
  | Cuerno de señales | 1 | Común, deteriorado por caída |
  | Lanza corta goblin | 1 | Calidad común |
  | Hoja corta de hierro | 1 | Calidad baja |
  | Escudo pequeño de madera | 1 | Desgastado |
  | Arma rudimentaria del vigilante | 1 | Calidad baja |
  | Fragmento de cuero reforzado | 2 | Recuperable |
  | Cordón de sujeción | 1 | Usado, recuperable |

  <divider/>
  **Inventario:** objetos recuperados incorporados a INVENTORY IV, con clasificación pendiente de valor comercial.

  <caption>Los objetos retirados de los dos goblins vivos quedan bajo custodia de la PARTY; no se recuperan otra vez al finalizar el encuentro.</caption>
</box>

Rhys recoge el cuerno.

**Rhys:** Take, esto podría ayudarnos a entender cómo se comunican los goblins.

**Take:** ¡Buena observación! ¡Guárdalo separado para estudiarlo!

Ana observa los fragmentos de cuero.

**Ana:** ¿Podríamos utilizarlos para practicar artesanía?

**Take:** ¡Tal vez! Primero veremos si el material es suficientemente bueno.

Megan interviene.

**Megan:** Antes de seguir, recordemos que todavía hay goblins en el campamento.

**Take:** Tienes razón. Hagámoslo rápido.

---

## 15:33 — ¡Botín por Disolución I!

Take coloca los objetos recuperados en INVENTORY IV.

Después se acerca a los dos cadáveres elegibles.

**Take:** ¡Muy bien, papi! ¡Vamos a ver si esta habilidad por fin nos da algo interesante!

**THE GAMER:** *«Botín por Disolución I — 57 %. Dos intentos posibles».*

### Primer intento: Corneta del Barro

Take extiende la mano.

**Take:** ¡Botín por Disolución!

Una luz azulada rodea los restos del goblin.

La energía comienza a desprenderse lentamente.

*¡FSSSH!*

El cuerpo se transforma en pequeñas partículas que convergen en un cristal opaco.

*¡TIN!*

<row align="center" gap={2}>
  <badge color="success">Conversión exitosa</badge>
  **Fragmento de Esencia Goblin C ×1**
</row>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡UNO MÁS PARA NUESTRA COLECCIÓN!!!

**Ana:** ¡Podremos comparar su composición con los fragmentos anteriores!

**Take:** ¡Exactamente!

### Segundo intento: Goblin lancero

Take repite el proceso.

La luz comienza a envolver el segundo cuerpo.

Durante unos instantes parece estabilizarse.

Pero la energía se dispersa antes de condensarse.

*¡FZZZT!*

**THE GAMER:** *«Conversión fallida. No se ha generado material dimensional».*

**Take:** ¡Bueno! ¡No todos los intentos pueden salir bien!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **BOTÍN POR DISOLUCIÓN I**
    <badge>Rango I</badge>
  </row>
  <row align="center" justify="between">
    <text color="secondary" size="sm">Progreso de habilidad</text>
    **57 % → 60 %**
  </row>
  <box background="surface-tertiary" height="9px" radius="full" clip>
    <box background="#6397c6" width="60%" height="100%" radius="full"/>
  </box>
  | Resultado | Cantidad |
  |---|---:|
  | Intentos | 2 |
  | Éxitos | 1 |
  | Fallos | 1 |
  | Fragmento de Esencia Goblin C | +1 |
  | EXP general adicional | 0 |

  <caption>El uso real mejora la habilidad. El encuentro ya otorgó su EXP de combate, por lo que no se vuelve a recompensar la misma baja.</caption>
</box>

**Take:** ¡¡¡SESENTA POR CIENTO!!! ¡¡¡YA ESTAMOS MÁS CERCA DE BOTÍN POR DISOLUCIÓN II!!!

**THE GAMER:** *«Todavía faltan cuarenta puntos porcentuales de progreso efectivo. La repetición sin objetivos elegibles no proporciona avance».*

---

## 15:36 — ¡Algo se mueve entre los árboles!

Gareth levanta la mano.

**Gareth:** ¡Silencio!

Todos se detienen.

Desde detrás de los cobertizos se oye un ruido de pasos.

*¡CRAC!*

Megan dirige una pequeña corriente de aire hacia las hojas, sin convertirla todavía en un hechizo ofensivo.

**Megan:** Hay movimiento, pero no puedo identificar cuántos son.

Rhys adopta una postura de lanzamiento.

**Rhys:** ¿Otro grupo?

**Take:** ¡Todavía no lo sabemos!

Ana observa a los dos goblins incapacitados.

**Ana:** Take, si los dejamos aquí podrían soltarse y avisar a los demás.

**Gareth:** Las ataduras servirán por un tiempo, pero no podremos vigilarlos indefinidamente.

**THE GAMER:** *«El puesto exterior se encuentra neutralizado, pero la seguridad del perímetro está disminuyendo. Se recomienda decidir el siguiente movimiento antes de prolongar el registro de botín».*

---

## Estado de partida — 17 de Solalto, 15:36

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {n:"EXP",v:"4.369/4.700"},
      {n:"HP último confirmado",v:"521/521"},
      {n:"MP máximo",v:"436"},
      {n:"Puntos libres",v:"2"},
      {n:"Sellos gacha",v:"16"},
      {n:"Disolución I",v:"60 %"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Compañero | Nivel | Afinidad |
  |---|---:|---:|
  | Gareth | 18 | 77/100 |
  | Megan | 16 | 69/100 |
  | Rhys | 15 | 66/100 |
  | Ana | 13 | 99/100 |

  **Situación:** cuatro goblins del puesto fuera de combate; dos fallecidos y disueltos o procesados, dos incapacitados bajo custodia provisional. Otros enemigos permanecen sin identificar dentro del campamento.
</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡RECONOCIMIENTO DEL CAMPAMENTO!",d:"Investigar el movimiento entre los cobertizos, identificar enemigos y trampas antes de avanzar."},
    {n:"2",t:"¡INTERROGAR A LOS GOBLINS CAPTURADOS!",d:"Comprobar si es posible comunicarse y obtener información del campamento sin exponer innecesariamente a la PARTY."},
    {n:"3",t:"¡RETIRARNOS CON EL BOTÍN!",d:"Asegurar el perímetro, gestionar a los prisioneros y regresar a Cernova con los hallazgos."},
    {n:"4",t:"¡RECUPERACIÓN MÁGICA!",d:"Establecer una posición segura, realizar meditación breve y comprobar si la PARTY puede continuar."},
    {n:"5",t:"¡OPERACIÓN FRESNO OSCURO!",d:"Combinar interrogatorio, reconocimiento y recuperación breve; luego decidir si entrar al campamento con todos trabajando en equipo."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 15:36. Mantener RPG con QTE, Dragon Mode moderado, EXP independiente y bonificación PARTY. Respetar los goblins vivos, inventario, habilidades y fatiga.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, el equipo ha demostrado que puede combatir coordinadamente, recoger botín y mantener la seguridad. Pero el campamento todavía no ha sido resuelto, y ahora tenéis dos prisioneros y movimientos desconocidos cerca».*

**Hora detenida: 15:36 del 17 de Solalto, Año 1.**

---

**User:**

Esos goblins son engañosos si los dejamos escaparan y formaean una nueva colonia, aprenderan de sus errores y seran mas mortiferos... hay que acabarlos

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 285 · Una decisión en el Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>15:36 · Puesto goblin</badge>
  <badge color="warning">Decisión de Take</badge>
</row>

## 15:36 — ¡No podemos permitir que regresen!

Take observa a los dos goblins capturados.

El Sargento Torreón está sentado contra un tronco, todavía aturdido. El escudero permanece inmovilizado cerca de la plataforma.

Ambos comienzan a recuperar sus fuerzas.

**Take (pensando):** *Papi, hay algo que me preocupa.*

**THE GAMER:** *«Te escucho».*

**Take:** *Estos goblins son astutos. Si los dejamos escapar, podrían reagruparse, aprender de nuestras tácticas y convertirse en una amenaza aún mayor.*

**THE GAMER:** *«Es una posibilidad. No podemos asegurar qué harán en el futuro, pero ambos conocen ahora vuestros ataques, la composición de la PARTY y la ubicación desde la que habéis intervenido».*

Take guarda silencio unos segundos.

Después se vuelve hacia sus compañeros.

**Take:** Chicos, he tomado una decisión. No vamos a dejar que estos dos regresen al campamento.

Gareth estudia a los prisioneros.

**Gareth:** Podemos entregarlos al gremio, pero tendríamos que trasladarlos hasta Cernova. Y seguimos cerca de territorio enemigo.

**Megan:** Tampoco podemos vigilarlos mientras investigamos el resto del asentamiento.

**Rhys:** ¿Quieres acabar con ellos?

**Take:** Sí. Considero demasiado peligroso liberarlos.

Ana baja la mirada.

**Ana:** Entiendo que hayan intentado matarnos, Take... pero están atados.

**Take:** Lo sé. Y no voy a pedirte que participes.

Gareth mira hacia los cobertizos.

**Gareth:** Entonces tomemos la decisión sin prolongar esto. Hay otros enemigos cerca.

---

## 15:38 — La resolución

Take indica a Megan y Rhys que mantengan la vigilancia del sendero. Ana permanece detrás de las rocas.

Gareth comprueba que ninguno de los goblins ocultaba otra arma.

Take se acerca a los dos prisioneros.

No pronuncia ningún discurso.

La resolución es rápida, sin prolongar su sufrimiento.

Cuando termina, ambos permanecen inmóviles.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **REGISTRO DE ENCUENTRO**

  | Enemigo | Estado |
  |---|---|
  | Sargento Torreón | Fallecido |
  | Goblin escudero E+ | Fallecido |
  | Corneta del Barro | Fallecido previamente |
  | Goblin lancero E | Fallecido previamente |

  **Puesto exterior:** cuatro enemigos eliminados.

  **EXP adicional:** 0. Los cuatro ya fueron contabilizados como enemigos derrotados; no se otorga una segunda recompensa.

  **Botín físico:** ya recuperado. No se genera una segunda copia.
</box>

**THE GAMER:** *«La amenaza inmediata de los dos prisioneros ha terminado. La decisión también elimina la posibilidad de interrogarlos posteriormente».*

Take limpia su lanza y observa las estructuras del campamento.

**Take:** Entonces tendremos que conseguir la información de otra manera.

---

## 15:40 — Las reacciones de la PARTY

Gareth vuelve a colocarse su escudo.

**Gareth:** Si seguimos adelante, debemos hacerlo con disciplina. No quiero que ninguno termine rodeado.

**Megan:** Estoy de acuerdo. No podemos permitir que este combate nos haga olvidar lo que falta por explorar.

Rhys examina sus manos.

**Rhys:** Hoy he derrotado a un goblin con mi magia. Es distinto hacerlo en una batalla que ver lo que acaba de pasar.

Take asiente.

**Take:** Lo entiendo.

Ana se acerca lentamente.

**Ana:** Take, quiero seguir viajando y aprendiendo contigo. Pero también quiero poder decirte cuando no esté de acuerdo con algo.

Take la mira.

**Take:** Y quiero que lo hagas, Anita. No tienes que pensar exactamente como yo.

Ana asiente, aunque continúa seria.

*¡TIN!*

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **AFINIDAD — EVALUACIÓN CONTEXTUAL**

  | Compañero | Afinidad |
  |---|---:|
  | Gareth | 77/100 |
  | Megan | 69/100 |
  | Rhys | 66/100 |
  | Ana | 99/100 |

  <text color="secondary" size="sm">Sin variación numérica inmediata. Ana y Rhys han expresado reservas ante la decisión; sus reacciones y conversaciones posteriores podrán influir en la relación. La afinidad no equivale a obediencia.</text>
</box>

---

## 15:42 — ¡Botín por Disolución!

Take contempla los cuatro enemigos derrotados. Dos cuerpos ya fueron sometidos a Disolución anteriormente; los otros dos acaban de quedar elegibles.

**THE GAMER:** *«Botín por Disolución I: 60 %. Dos cuerpos adicionales pueden procesarse. No obstante, hay señales de movimiento cerca de los cobertizos».*

**Take (pensando):** *Papi, ¿qué ocurre si hacemos mucho ruido?*

**THE GAMER:** *«La habilidad no produce una explosión, pero utilizarla consume tiempo y concentración. El riesgo principal es que alguien se aproxime mientras trabajas».*

Antes de que Take pueda comenzar...

*¡CRAC!*

Gareth se vuelve inmediatamente hacia el sendero.

**Gareth:** ¡Alto! ¡Escuché pasos!

Megan se agacha detrás de una roca.

**Megan:** ¡Yo también!

Rhys prepara una pequeña esfera luminosa.

Ana reúne una cantidad reducida de agua junto a su mano.

Desde los cobertizos se escucha un gruñido, seguido del crujido de madera.

**THE GAMER:** *«Observe VI: movimiento detectado. Fuente todavía oculta».*

## Estado de partida — 15:42

<box border radius="xl" padding={3} gap={2}>
  | Parámetro | Estado |
  |---|---|
  | Take | Nivel 37 |
  | EXP | 4.369/4.700 |
  | HP último confirmado | 521/521 |
  | Puntos libres | 2 |
  | Botín por Disolución I | 60 % |
  | Goblins eliminados hoy | 4 |
  | Goblins eliminados en ambas expediciones | 9 |
  | Cuerpos nuevos elegibles para Disolución | 2 |
  | Campamento principal | Sin resolver |
  | Movimiento desconocido | Próximo a los cobertizos |

  **PARTY:** Gareth Nv. 18 · Megan Nv. 16 · Rhys Nv. 15 · Ana Nv. 13.

  <caption>EXP propia y bonos de PARTY del encuentro anterior ya registrados. No existen nuevos premios por esta decisión.</caption>
</box>

## ¿Qué hacemos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡Disolución rápida y vigilancia!",d:"Take intenta procesar los dos cuerpos mientras Gareth, Megan, Rhys y Ana mantienen el perímetro."},
    {n:"2",t:"¡Observe VI: identificar el movimiento!",d:"Analizar cuidadosamente lo que ocurre detrás de los cobertizos antes de exponernos."},
    {n:"3",t:"¡Emboscada cooperativa!",d:"Tomar posiciones para interceptar a los goblins que se aproximen, con cada compañero participando activamente."},
    {n:"4",t:"¡Revisar recursos y recuperar maná!",d:"Retirarse unos metros a una cobertura más segura para meditar y recuperar fuerzas."},
    {n:"5",t:"¡Operación integral del Fresno Oscuro!",d:"Combinar vigilancia, disolución si hay margen, reconocimiento y preparación de un ataque coordinado. Detenerse ante el siguiente contacto decisivo."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 15:42. Mantener Dragon Mode moderado, PARTY cooperativa, EXP propia y bono, sin duplicar botín ni recompensas.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, el puesto de vigilancia está neutralizado. Ahora el principal peligro procede del campamento que todavía no habéis explorado. Tus compañeros esperan la siguiente orden».*

**Hora detenida: 15:42 del 17 de Solalto, Año 1.**

---

**User:**

THE GAMER: Elijo 2 — ¡Observe VI: identificar el movimiento!. Continuar desde 17 de Solalto Año 1, 15:42. Mantener Dragon Mode moderado, PARTY cooperativa, EXP propia y bono, sin duplicar botín ni recompensas.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 286 · Los ojos del Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>15:42 · Quebrada del Fresno Oscuro</badge>
  <badge color="warning">Reconocimiento táctico</badge>
</row>

## 15:42 — ¡Observe VI, muéstrame qué hay ahí!

*¡CRAC!*

Una rama se rompe detrás de los cobertizos.

Take levanta el puño y todos se agachan.

**Take (pensando):** *Papi, Observe VI. Quiero identificar qué está haciendo ese ruido, cuántos enemigos podemos detectar y si hay trampas.*

**THE GAMER:** *«Observe VI activado. Combinando reconocimiento visual, análisis de movimiento y Bestiario Goblin A».*

La visión de Take cambia ligeramente.

El bosque no desaparece. Simplemente, algunos detalles comienzan a destacar: una rama recién movida, pequeñas huellas sobre el barro y el brillo de un objeto metálico entre dos tablas.

**Gareth (susurrando):** ¿Qué ves?

**Take:** Todavía estoy comprobándolo. Nadie avance.

---

## 15:42:20 — ¡El primer enemigo!

Entre dos cobertizos aparece una figura pequeña y encorvada.

Es un goblin.

Pero no lleva lanza.

Carga un arco corto y tiene varias flechas sujetas a la espalda.

Se detiene junto a una pared de madera.

Observa el puesto de vigilancia destruido.

Después se oculta.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **OBSERVE VI — CONTACTO 01**
    <badge>Identificado</badge>
  </row>
  **Goblin arquero · Rango E estimado**

  | Característica | Información |
  |---|---|
  | Equipo | Arco corto, flechas |
  | Estado | Sin heridas visibles |
  | Posición | Detrás del cobertizo oriental |
  | Conducta | Vigilancia e investigación |
  | HP exacto | No disponible |
  | Amenaza | Ataque a distancia |

  <caption>El rango es una estimación basada en sus rasgos observados y el Bestiario A.</caption>
</box>

**Take (pensando):** *Un arquero. Eso puede ser peligroso para Ana y Rhys.*

**THE GAMER:** *«Correcto. Además, utiliza el cobertizo como cobertura, lo que dificulta alcanzarlo directamente».*

Take informa a sus compañeros.

**Gareth:** Entonces me colocaré entre él y los magos.

**Rhys:** Si se asoma, podría obligarlo a volver a cubrirse con mis proyectiles.

**Take:** Buena idea. Pero todavía no dispares.

---

## 15:42:35 — ¡El segundo contacto!

Megan observa las ramas próximas al sendero.

**Megan:** Take, hay algo extraño.

**Take:** ¿Qué sucede?

**Megan:** El viento está moviendo todas las hojas, excepto unas pocas junto a ese tronco.

Take concentra su atención.

*¡TIN!*

Una línea delgada aparece resaltada en su visión.

**THE GAMER:** *«Objeto detectado: cordel tensado entre dos puntos de fijación».*

**Take (pensando):** *¡Una trampa!*

Sigue visualmente el cordel.

La línea conduce hacia un pequeño conjunto de piezas de madera y metal colgadas bajo un alero.

¡Un dispositivo de ruido!

**Take:** ¡Gareth, tenemos una trampa de alarma cerca del sendero!

**Gareth:** Bien visto.

Pero entonces Ana señala otra cosa.

**Ana:** ¡Take! ¡Detrás de ese tronco hay alguien!

Un segundo goblin aparece brevemente entre las raíces.

Tiene una bolsa de cuero y una vara corta.

Se aproxima al mecanismo, pero todavía no lo activa.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **OBSERVE VI — CONTACTO 02**
    <badge>Identificado</badge>
  </row>
  **Goblin trampero · Rango E estimado**

  | Característica | Información |
  |---|---|
  | Equipo visible | Vara corta y bolsa |
  | Posición | Cerca del sendero lateral |
  | Actividad | Inspeccionando una trampa |
  | Estado | Sin heridas visibles |
  | HP exacto | No disponible |
  | Amenaza principal | Control de terreno |

  **Mecanismo asociado:** alarma mecánica de cordel y piezas sonoras.

  <text size="sm" color="secondary">No está confirmado que la bolsa contenga explosivos, venenos u otros dispositivos. Observe no puede identificar materiales ocultos sin evidencia.</text>
</box>

---

## 15:43 — ¡El verdadero problema del campamento!

Take examina la distribución de las estructuras.

El arquero observa el puesto exterior desde una posición protegida.

El trampero vigila uno de los accesos.

Y detrás de ambos existe una zona del campamento que todavía no pueden ver.

**Take (pensando):** *Papi, esto parece una defensa organizada.*

**THE GAMER:** *«Los comportamientos observados son compatibles con una defensa por capas: vigilancia exterior, cobertura a distancia y alarma secundaria».*

**Take:** *Entonces haber impedido que sonara el cuerno no significa que estemos a salvo.*

**THE GAMER:** *«Correcto».*

De pronto, Take recuerda la nota recuperada anteriormente de los goblins.

La bifurcación, la línea ondulada que parecía representar el arroyo y las tres marcas paralelas.

*¡TIN!*

**THE GAMER:** *«Posible correspondencia: el dibujo podría representar accesos o elementos defensivos. La interpretación todavía no está confirmada».*

**Take (pensando):** *¡Interesante!*

---

## ¡La PARTY también investiga!

Take no se limita a mirar la interfaz.

**Take:** Chicos, necesito que cada uno revise algo distinto. ¡Sin salir de cobertura!

**Gareth:** Yo vigilaré las rutas por las que podrían alcanzarnos.

**Megan:** Comprobaré cómo circula el viento entre los cobertizos.

**Rhys:** Buscaré reflejos de armas y movimientos entre las tablas.

**Ana:** ¡Y yo revisaré las zonas húmedas! ¡Si pasan por el barro, deberían dejar huellas!

Durante unos instantes, todos permanecen concentrados.

Gareth identifica una ruta estrecha desde la cual el arquero tendría dificultades para disparar.

Megan percibe que una parte del aire circula por una abertura entre dos cobertizos.

Rhys detecta un reflejo metálico que podría pertenecer a una punta de flecha almacenada.

Ana encuentra varias huellas recientes próximas al arroyo, aunque no puede determinar cuántos individuos las dejaron.

**Gareth:** Tenemos una posible ruta de aproximación.

**Megan:** Y quizá una abertura por la que observar el interior.

**Rhys:** Pero el arquero domina buena parte del terreno abierto.

**Ana:** ¡El arroyo podría servirnos para avanzar con cobertura, aunque tendríamos que comprobar las trampas!

Take sonríe.

**Take:** ¡¡¡ESO ES TRABAJO EN EQUIPO!!! ¡¡¡TODOS APORTANDO INFORMACIÓN!!!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scan-eye" size="xl" color="success"/>
    <title size="lg">RECONOCIMIENTO COOPERATIVO</title>
  </row>
  | Hallazgo | Confirmación |
  |---|---|
  | Goblin arquero | <text color="success">Detectado</text> |
  | Goblin trampero | <text color="success">Detectado</text> |
  | Alarma de cordel | <text color="success">Detectada</text> |
  | Ruta lateral estrecha | Identificada, sin inspeccionar |
  | Abertura entre cobertizos | Identificada |
  | Huellas próximas al arroyo | Confirmadas |
  | Número total de goblins | Desconocido |
  | Posible líder | No identificado |

  <divider/>
  **Resultado:** el grupo ha encontrado dos amenazas nuevas y una segunda alarma antes de entrar al campamento.

  <text color="secondary" size="sm">La información se comunica verbalmente. Enlace Táctico I no se ha activado ni ha consumido sus 8 MP.</text>
</box>

---

## 15:43:40 — ¡El arquero descubre algo!

El goblin arquero sale parcialmente de su escondite.

Mira hacia el puesto exterior.

Observa las armas abandonadas y las marcas recientes de combate.

Después levanta lentamente el arco.

**Rhys (susurrando):** Está buscando algo.

**Megan:** ¿Nos ha visto?

**THE GAMER:** *«No existe confirmación de detección directa, pero su conducta indica un estado de alerta creciente».*

El trampero se aproxima a su mecanismo de alarma.

Extiende la mano hacia el cordel.

Todavía no tira de él.

**Gareth:** Take, creo que están a punto de darse cuenta de lo ocurrido.

**Ana:** ¡Podemos impedir que activen la alarma!

**Rhys:** Pero si disparo al arquero, el otro podría reaccionar.

Take observa las posiciones.

Ambos enemigos están separados.

La PARTY continúa oculta.

Por ahora, conservan la iniciativa.

---

## 15:43:45 — Estado táctico

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **FRESNO OSCURO — CONTACTOS ACTIVOS**
    <badge color="warning">Alerta creciente</badge>
  </row>
  | Enemigo | Estado |
  |---|---|
  | Goblin arquero E | Alerta, arco preparado |
  | Goblin trampero E | Próximo a alarma secundaria |
  | Otros enemigos | No identificados |

  <divider/>
  **PARTY**

  | Personaje | Nivel | Situación |
  |---|---:|---|
  | Take | 37 | Coordinando y observando |
  | Gareth | 18 | Cobertura defensiva |
  | Megan | 16 | Control eólico disponible |
  | Rhys | 15 | Magia luminosa preparada |
  | Ana | 13 | Magia acuática disponible |

  <divider/>
  <row justify="between">
    <text>EXP Take</text>
    **4.369/4.700**
  </row>
  <row justify="between">
    <text>Botín por Disolución I</text>
    **60 %**
  </row>
  <row justify="between">
    <text>Cuerpos elegibles sin procesar</text>
    **2**
  </row>
  <row justify="between">
    <text>EXP nueva</text>
    **0**
  </row>
  <caption>El reconocimiento ha aportado información útil. No se han derrotado enemigos, cobrado misiones ni realizado nuevas disoluciones.</caption>
</box>

## ¿Qué orden damos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡ANA Y MEGAN, NEUTRALICEN LA ALARMA!",d:"Combinar agua de precisión y viento suave para apartar al trampero y desactivar el mecanismo sin alertar al arquero."},
    {n:"2",t:"¡RHYS Y TAKE, CONTRA EL ARQUERO!",d:"Intentar neutralizar al arquero desde cobertura mientras Gareth protege y Ana vigila al trampero."},
    {n:"3",t:"¡GARETH, AVANCE POR EL FLANCO!",d:"Utilizar la ruta estrecha bajo cobertura de Megan, con Rhys y Ana preparados para intervenir."},
    {n:"4",t:"¡RECONOCER LA ABERTURA!",d:"Observar unos instantes más desde una posición segura para intentar identificar ocupantes del interior antes de combatir."},
    {n:"5",t:"¡EMBOSCADA SINCRONIZADA DE LOS CINCO!",d:"Ana interrumpe el mecanismo, Megan dificulta la reacción del trampero, Rhys presiona al arquero, Gareth protege y Take ataca la apertura. Resolver con QTE real."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde el 17 de Solalto, Año 1, 15:43:45. Mantener Dragon Mode moderado, cooperación auténtica de la PARTY, EXP individual y bonificación según participación, sin duplicar botín.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, el reconocimiento ha evitado que entréis a ciegas. Habéis identificado un arquero, un trampero y una alarma secundaria. Pero ambos goblins están aumentando su vigilancia, y vuestra oportunidad de sorprenderlos podría desaparecer».*

**Hora detenida: 15:43:45 del 17 de Solalto, Año 1.**

---

**User:**

5 ( luego decirles... ven a lo que me refiero.... estos desfraciados aprenden y se hacen mas mortiferos... si aprend3n de sus perdidas sera peor, ademas que hubieramos ganado llevandolos de priisoneros a cernova, los meterian a juicio?? Los cobdenarian no nada, solo los soltarian por k kreerian k son inferiores, luego estos volverian al boske formarian su mananda mas fuerte y ya conoceria el camino a cernova)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 287 · Los goblins que aprenden</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>15:43:45 · Fresno Oscuro</badge>
  <badge color="warning">Emboscada sincronizada</badge>
</row>

## 15:43:45 — ¡¡¡LOS CINCO, AL MISMO TIEMPO!!!

El goblin trampero acerca la mano al mecanismo de alarma.

A unos metros, el arquero mantiene su arco preparado y examina las huellas del puesto exterior.

Take reconoce el peligro.

**Take (pensando):** *¡Papi, vamos con la opción cinco! Pero quiero que cada integrante de la PARTY tenga una función real.*

**THE GAMER:** *«P1 — Coordinación cooperativa. Cinco participantes. Dos objetivos. Prioridad: impedir la alarma y neutralizar la amenaza a distancia».*

Take levanta la mano y hace una señal.

**Take (susurrando):** Gareth, protege a los magos. Megan, sigue el movimiento de Ana. Rhys, encárgate del arquero. Anita, primero vamos por la mano del trampero.

**Ana:** ¡Entendido!

**Take:** Yo cerraré la distancia cuando tengamos una apertura.

Gareth asiente.

**Gareth:** Preparados.

---

## 15:43:47 — ¡Ana y Megan contra la alarma!

El trampero ya tiene los dedos alrededor del cordel.

**Ana:** ¡¡¡CORRIENTE ACUÁTICA!!!

Un pequeño chorro sale desde el arroyo.

Atraviesa el espacio entre los árboles.

*¡SPLASH!*

¡Golpea la muñeca del goblin!

El enemigo suelta el cordel, pero mueve bruscamente el brazo y roza el mecanismo.

Las piezas metálicas comienzan a oscilar.

**THE GAMER:** *«QTE A. Mano interrumpida. ¡La alarma todavía puede sonar!»*

**Megan:** ¡¡¡YO ME ENCARGO!!!

Extiende la mano.

En lugar de lanzar una ráfaga violenta, genera una corriente estrecha que empuja las piezas hacia la estructura de madera.

*¡FUUUSH!*

El mecanismo queda presionado contra el alero.

Una sola pieza metálica produce un ruido sordo.

*¡Toc!*

No se desencadena el repiqueteo de alarma.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE COOPERATIVO**
    <badge color="success">A</badge>
  </row>
  | Participante | Acción | Resultado |
  |---|---|---|
  | Ana | Interrupción acuática | Mano apartada |
  | Megan | Viento de precisión | Mecanismo inmovilizado |
  | Alarma secundaria | Sin activarse plenamente | Éxito |
  | Goblin trampero | Desequilibrado | Aún activo |

  <text color="secondary" size="sm">La alarma mecánica se ha contenido. El ruido de la lucha todavía podría atraer enemigos cercanos.</text>
</box>

**Ana:** ¡¡¡MEGAN, FUNCIONÓ!!!

**Megan:** ¡Buen control, Ana! ¡No pierdas de vista al enemigo!

El trampero saca su vara y trata de retroceder hacia los cobertizos.

Pero Take ya está avanzando.

---

## 15:43:50 — ¡Rhys contra el arquero!

El goblin arquero distingue el movimiento de Take.

Levanta su arco.

**Rhys:** ¡No lo permitiré!

Una esfera luminosa aparece en su mano.

**Rhys:** ¡¡¡PROYECTIL LUMINOSO!!!

*¡FIIISH!*

La luz alcanza al arquero en el hombro y desvía su puntería.

La flecha sale disparada.

*¡CLANG!*

Gareth la intercepta con su escudo antes de que alcance a Ana.

**Gareth:** ¡¡¡CUBIERTOS!!!

**Rhys:** ¡Gracias!

El arquero intenta retroceder detrás del cobertizo.

**Gareth:** ¡Megan, no puede escapar por ese lateral!

Megan modifica su corriente de aire.

Las hojas y el polvo se levantan frente al enemigo, obligándolo a buscar otro ángulo.

**Rhys:** ¡Ya sé por dónde saldrá!

Concentra una segunda esfera.

Esta vez espera.

El goblin se asoma al extremo del cobertizo.

**Rhys:** ¡Ahora!

*¡PAK!*

El proyectil luminoso lo alcanza en el pecho.

El arquero cae detrás de un montón de madera, todavía con su arco en las manos.

Take observa que intenta incorporarse.

**Take:** ¡Rhys, mantén la presión!

Rhys prepara una tercera descarga, más pequeña y precisa.

El enemigo se levanta parcialmente.

*¡FIIISH!*

El impacto final lo derriba.

El arco cae al suelo.

**THE GAMER:** *«Goblin arquero E derrotado».*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **RHYS — COMBATE A DISTANCIA**
    <badge color="success">QTE S</badge>
  </row>
  **Proyectil Luminoso I**

  | Resultado | Estado |
  |---|---|
  | Primer impacto | Desvió el disparo |
  | Segundo impacto | Derribo parcial |
  | Tercer impacto | Derrota confirmada |
  | Protección recibida | Gareth y Megan |
  | Desarrollo | Precisión y encadenamiento mejorados |

  **Rhys ha derrotado a un enemigo mediante su propia magia.**

  <caption>La ejecución demuestra avances hacia proyectiles múltiples, pero no desbloquea automáticamente una técnica de rango superior.</caption>
</box>

**Rhys:** ¡¡¡LO CONSEGUÍ!!!

**Take:** ¡¡¡EXCELENTE!!! ¡¡¡Y ESTA VEZ NADIE TUVO QUE REMATARLO POR TI!!!

Gareth le dedica una breve sonrisa.

**Gareth:** Buen disparo.

---

## 15:43:57 — ¡El último enemigo intenta escapar!

El trampero observa al arquero caer.

Suelta su vara.

Después gira hacia el sendero estrecho y comienza a correr.

**Take:** ¡¡¡GARETH, CÓRTALE EL PASO!!!

Gareth avanza con el escudo levantado.

El goblin intenta pasar por su derecha.

*¡CLANG!*

Gareth intercepta su trayectoria y lo obliga a retroceder.

**Gareth:** ¡Megan!

**Megan:** ¡Voy!

Una ráfaga lateral rompe el equilibrio del enemigo.

Ana detecta que el goblin está tratando de recuperar el mecanismo de alarma que lleva en la cintura.

**Ana:** ¡Take, tiene otro cordel!

**Take:** ¡¡¡IMPÍDELE USARLO!!!

Ana genera una esfera pequeña.

Esta vez no ataca al cuerpo entero.

Lanza una corriente dirigida hacia la mano.

*¡SPLASH!*

El cordel se desprende de los dedos del trampero.

**THE GAMER:** *«QTE A. Segundo dispositivo inutilizado antes de su utilización».*

Take se aproxima con su lanza.

El enemigo intenta sacar una hoja de su cinturón.

**Take:** ¡¡¡CONTRAESTOCADA!!!

La lanza alcanza al goblin antes de que complete el movimiento.

El enemigo cae.

No vuelve a levantarse.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **COMBO COOPERATIVO**
    <badge color="success">S</badge>
  </row>
  | Aventurero | Contribución |
  |---|---|
  | Gareth | Intercepción y bloqueo del escape |
  | Megan | Desequilibrio mediante viento |
  | Ana | Desarme acuático |
  | Take | Contraestocada decisiva |
  | Rhys | Neutralización del arquero y cobertura a distancia |

  **Resultado:** goblin trampero E derrotado.

  <text color="secondary" size="sm">La alarma secundaria no ha sonado plenamente. El grupo ha conservado la iniciativa, aunque continúa expuesto al ruido de los enfrentamientos.</text>
</box>

---

## 15:44:04 — ¡Victoria sin perder la formación!

El bosque vuelve a quedar silencioso.

Gareth permanece delante del grupo.

Megan comprueba que ya no necesita sostener su viento.

Rhys respira profundamente, agotado por la secuencia de proyectiles.

Ana disipa el agua que conserva cerca de la mano.

**Take:** ¡¡¡TODOS, REAGRUPARSE!!!

Los cuatro se reúnen.

**THE GAMER:** *«Combate finalizado. Cinco participantes efectivos. Dos enemigos derrotados. Sin nuevas heridas visibles en la PARTY».*

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="trophy" color="success" size="2xl"/>
    <title size="xl">Victoria cooperativa</title>
    <text color="secondary" size="sm">Arquero y trampero neutralizados</text>
  </box>
  <grid columns={3} gap={2}>
    {#each [{a:"2",b:"Enemigos"},{a:"5",b:"Participantes"},{a:"0",b:"Aliados caídos"}] as x}
      <grid-item>
        <box background="surface-secondary" padding={2} radius="lg" align="center" gap={1}>
          <title size="xl">{x.a}</title>
          <caption textAlign="center">{x.b}</caption>
        </box>
      </grid-item>
    {/each}
  </grid>
</box>

---

## 15:44:08 — ¡EXP independiente y compartida!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **EXPERIENCIA DE TAKE**

  | Enemigo | EXP |
  |---|---:|
  | Goblin arquero E | +70 |
  | Goblin trampero E | +80 |
  | **Total** | **+150** |

  <row justify="between">
    **EXP anterior**
    **4.369/4.700**
  </row>
  <row justify="between">
    **EXP actual**
    **4.519/4.700**
  </row>
  <row justify="between">
    **Faltan para Nv. 38**
    **181 EXP**
  </row>
  <divider/>
  **PROGRESO DE COMPAÑEROS**

  | Aventurero | EXP propia | Bono PARTY 40 % | Total |
  |---|---:|---:|---:|
  | Gareth | +45 | +60 | **+105** |
  | Megan | +60 | +60 | **+120** |
  | Rhys | +85 | +60 | **+145** |
  | Ana | +75 | +60 | **+135** |

  <caption>Take conserva el total de su EXP. El bono de los compañeros es adicional y no vuelve a multiplicarse por tres. Las misiones anteriores permanecen cobradas.</caption>
</box>

### ¡Acumulado pendiente de ascenso de los compañeros!

| Aventurero | Ganancias acumuladas registradas* |
|---|---:|
| Gareth · Nv. 18 | +905 |
| Megan · Nv. 16 | +934 |
| Rhys · Nv. 15 | +978 |
| Ana · Nv. 13 | +916 |

<caption>*Ganancias desde los cortes históricos utilizados; no equivalen a EXP absoluta restante dentro del nivel. Ana ya gastó el umbral de su ascenso a nivel 13. No se anuncian niveles nuevos hasta conciliar el saldo y el siguiente requisito.</caption>

---

## 15:44:12 — «¿Ven a lo que me refiero?»

Take mira el mecanismo de alarma que Megan ha logrado inmovilizar.

Después observa el arquero caído.

Finalmente, vuelve a mirar a sus compañeros.

Su expresión es seria.

**Take:** Chicos, ¿ven a lo que me refiero?

Gareth baja ligeramente el escudo.

**Take:** Ayer solamente encontramos un puesto de vigilancia. Hoy ya había otro sistema de alarma, un arquero escondido y un trampero protegiendo las entradas.

**Megan:** Es verdad. La defensa era bastante más compleja de lo que parecía.

**Take:** ¡Exactamente! Estos desgraciados aprenden. Se organizan, se adaptan y pueden hacerse mucho más mortíferos.

Take señala hacia el campamento.

**Take:** Si aprenden de sus pérdidas, mañana podrían ser peores. Podrían esconder las trampas de otra manera, preparar emboscadas y estudiar cómo luchamos.

**Rhys:** Es posible. Lo que acabamos de encontrar demuestra que tienen más de una forma de dar la alarma.

**Take:** ¡Y eso es justamente lo que me preocupa!

Take apoya la lanza en el suelo.

**Take:** ¿Y qué habríamos ganado llevando a esos dos prisioneros hasta Cernova?

**Gareth:** Información, tal vez. O una decisión del gremio sobre qué hacer con ellos.

**Take:** ¿Los meterían a juicio? ¿Los condenarían? ¿O simplemente los dejarían libres porque pensarían que son criaturas inferiores y poco peligrosas?

Nadie responde inmediatamente.

**Take:** Imaginen que los soltaran. Volverían al bosque, reunirían a otros goblins, formarían una manada más fuerte y ya conocerían el camino hacia Cernova.

Ana observa el sendero.

**Ana:** Eso sí sería peligroso para la gente que vive allí.

**Take:** ¡Exactamente! ¡La próxima vez no encontrarían solamente un puesto de guardia! ¡Podrían atacar viajeros, comerciantes o incluso intentar acercarse a la ciudad!

Gareth reflexiona unos segundos.

**Gareth:** Entiendo tu preocupación. Una patrulla que escapa puede comunicar lo que aprendió. Y ahora hemos comprobado que este campamento tiene defensas organizadas.

**Take:** ¡Eso es lo que intento explicarles!

**Gareth:** Pero hay una diferencia entre lo que sabemos y lo que suponemos. No conocemos el procedimiento del gremio para tratar prisioneros goblins. Tampoco sabemos si esos dos habrían regresado aquí o si otro grupo ya conoce nuestras tácticas.

Take lo mira.

Gareth continúa con su tono habitual, tranquilo.

**Gareth:** No digo que debamos dejarlos escapar. Digo que, si queremos proteger Cernova, necesitamos investigar el campamento completo. Matar a cuatro vigilantes no elimina por sí solo la amenaza.

Megan asiente.

**Megan:** Y hay otro detalle. Si estos goblins son capaces de aprender de sus errores, nosotros también tenemos que hacerlo. La alarma de cordel casi nos sorprende.

**Rhys:** Estoy de acuerdo. Pero tampoco quiero que cada combate termine convirtiéndose en una ejecución de enemigos capturados.

Ana se aproxima un poco a Take.

**Ana:** Yo quiero proteger Cernova. Y quiero ser fuerte cuando viajemos. Lo que me preocupó antes no fue que lucháramos contra ellos... Fue que estaban atados y ya no podían atacarnos en ese momento.

Take escucha sin interrumpirla.

**Ana:** Pero tampoco quiero que alguien muera porque cometamos un error al liberar a un enemigo peligroso.

**Take:** Lo entiendo, Anita.

Gareth interviene.

**Gareth:** Entonces hagamos algo útil con lo que acabamos de aprender.

**Take:** ¿Qué propones?

**Gareth:** No dejar que nos sorprendan otra vez. Identificar sus rutas, comprobar si tienen un jefe, descubrir cuántos son y terminar el contrato sin ponernos innecesariamente en peligro.

Megan sonríe ligeramente.

**Megan:** Y seguir trabajando como equipo.

**Rhys:** Porque hoy hemos demostrado que funciona.

Ana afirma su pequeña vara de entrenamiento.

**Ana:** ¡Y yo quiero seguir mejorando mi magia!

Take los observa.

Una sonrisa aparece en su rostro.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO ES LO QUE QUIERO!!! ¡¡¡QUE TODOS PIENSEN, DISCUTAN Y PELEEN COMO UN EQUIPO!!!

---

## Registro de la conversación

<box background="surface-secondary" radius="lg" padding={3} gap={2}>
  **PARTY — RELACIONES Y APRENDIZAJE**

  | Compañero | Afinidad | Reacción |
  |---|---:|---|
  | Gareth | 77/100 | Comprende el riesgo, exige información |
  | Megan | 69/100 | Prioriza adaptación y coordinación |
  | Rhys | 66/100 | Reconoce la amenaza, mantiene reservas éticas |
  | Ana | 99/100 | Quiere proteger al grupo sin abandonar su criterio |

  **Conclusión táctica compartida:** los goblins observados cuentan con vigilancia, armas a distancia y alarmas secundarias. Su capacidad para reorganizarse es una amenaza plausible; la existencia de un líder, sus planes futuros y el trato judicial de prisioneros en Cernova siguen sin comprobarse.

  <caption>La conversación refuerza la comprensión mutua, pero no modifica automáticamente los valores numéricos de afinidad.</caption>
</box>

---

## 15:47 — Algo más allá de los cobertizos

Mientras Take termina de hablar, Megan levanta una mano.

**Megan:** Un momento.

El grupo guarda silencio.

Desde la zona central del campamento llega un ruido metálico.

*¡CLAC!*

Después se oye una voz gutural, más grave que las anteriores.

Gareth se aproxima a la esquina del cobertizo.

**Gareth:** Hay alguien dando órdenes.

Rhys se coloca detrás de él.

**Rhys:** ¿Un jefe?

**THE GAMER:** *«Información insuficiente. Se ha detectado una voz diferente, pero todavía no se ha identificado su origen».*

Take observa que las dos rutas de entrada convergen hacia una estructura mayor, parcialmente oculta por troncos.

**Take (pensando):** *Papi, quizá acabamos de encontrar al verdadero responsable del campamento.*

**THE GAMER:** *«Posible. Pero el interior permanece sin reconocer y vuestra PARTY ha consumido parte de sus reservas mágicas».*

---

## Estado de partida — 17 de Solalto, 15:47

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {n:"EXP",v:"4.519/4.700"},
      {n:"HP último confirmado",v:"521/521"},
      {n:"Puntos libres",v:"2"},
      {n:"Sellos gacha",v:"16"},
      {n:"Disolución I",v:"60 %"},
      {n:"Nv. 38 en",v:"181 EXP"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" padding={2} radius="lg" gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Aventurero | Nivel | Estado |
  |---|---:|---|
  | Gareth | 18 | Operativo, fatiga leve |
  | Megan | 16 | Operativa, reserva mágica reducida |
  | Rhys | 15 | Operativo, concentración fatigada |
  | Ana | 13 | Operativa, reserva mágica parcial |

  **Situación del Fresno Oscuro**

  | Registro | Estado |
  |---|---|
  | Goblins derrotados en ambas expediciones | 11 |
  | Goblins derrotados en la presente jornada | 6 |
  | Dos alarmas del puesto | Neutralizadas |
  | Cuerpos elegibles pendientes de Disolución | 4 |
  | Botín de arquero y trampero | Sin inspeccionar |
  | Estructura central | Sin explorar |
  | Voz de posible mando | Detectada, no identificada |
  | Contrato D | En curso |

  <caption>Los 4 cuerpos pendientes son los dos prisioneros de antes y los dos enemigos del combate reciente. No se ha concedido otra EXP ni se han recogido objetos durante la conversación.</caption>
</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡INVESTIGAR LA VOZ DEL POSIBLE JEFE!",d:"Observe VI, Bestiario y reconocimiento cooperativo de la estructura central, sin iniciar un ataque todavía."},
    {n:"2",t:"¡RECUPERACIÓN Y PREPARACIÓN!",d:"Buscar cobertura, realizar meditación breve, comprobar las reservas mágicas y asegurar la retirada."},
    {n:"3",t:"¡BOTÍN Y DISOLUCIÓN!",d:"Inspeccionar el equipo del arquero y el trampero, procesar cuerpos elegibles y vigilar posibles refuerzos."},
    {n:"4",t:"¡INFILTRACIÓN COOPERATIVA!",d:"Aprovechar los accesos identificados para avanzar en formación, con Gareth, Megan, Rhys, Ana y Take participando."},
    {n:"5",t:"¡OPERACIÓN: CORAZÓN DEL FRESNO!",d:"Combinar recuperación prudente, reconocimiento de la voz y preparación para enfrentar a quienes controlen el campamento. Detenerse en el próximo QTE decisivo."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 15:47. Mantener Dragon Mode moderado, participación real de los cinco, EXP propia y bono PARTY, afinidades y consecuencias coherentes.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, tus compañeros han comprendido el riesgo que planteas, aunque no todos comparten tus conclusiones. Ahora habéis identificado indicios de una autoridad dentro del campamento. Puede que la amenaza del Fresno Oscuro sea mayor de lo que parecía».*

**Hora detenida: 15:47 del 17 de Solalto, Año 1.**

---

**User:**

3 y 1, luego investigar el lugar con observe dejar al equipo oculto usar supee salto e impulso para movernos e investigar k mas hay

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 288 · El corazón del Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>15:47 · Quebrada del Fresno Oscuro</badge>
  <badge color="success">Botín + Observe VI + Infiltración</badge>
</row>

## 15:47 — ¡Primero recogemos todo!

Take contempla los cuerpos de los goblins derrotados. Más allá de los cobertizos continúa escuchándose aquella voz grave.

**Take (pensando):** *Papi, primero quiero recuperar el botín y utilizar Disolución. Después investigaremos quién está dando órdenes. Pero esta vez voy a entrar solo, utilizando Súper Salto e Impulso.*

**THE GAMER:** *«Entendido. Salto Impulsado I y magia de viento permiten alcanzar posiciones elevadas. No garantizan invisibilidad ni ausencia de ruido».*

**Take:** *¡Por eso usaré Observe VI para comprobar cada punto de aterrizaje!*

Take reúne al grupo.

**Take:** Chicos, recuperaremos todo lo útil. Después quiero que se oculten en una posición segura. Voy a reconocer el campamento desde arriba.

**Gareth:** ¿Solo?

**Take:** No voy a atacar. Quiero averiguar cuántos enemigos quedan, dónde están sus trampas y quién los dirige.

**Megan:** Si descubren tu posición, podrías quedar aislado.

**Take:** Lo sé. Por eso necesito que ustedes mantengan despejada nuestra ruta de retirada.

**Ana:** ¡Entonces nosotros también tendremos una misión!

**Take:** ¡Exactamente!

---

## 15:49 — ¡Observe VI + Tasación V!

*¡TIN!*

Take inspecciona los objetos del arquero y del trampero antes de procesar sus restos.

<box border radius="xl" padding={3} gap={3}>
  **BOTÍN FÍSICO RECUPERADO — NUEVO**

  | Objeto | Cantidad | Clasificación |
  |---|---:|---|
  | Arco corto goblin | 1 | Común, usado |
  | Flechas aprovechables | 6 | Comunes |
  | Carcaj deteriorado | 1 | Calidad baja |
  | Bolsa de herramientas del trampero | 1 | Común |
  | Cordel resistente | 4 m | Material recuperable |
  | Ganchos metálicos | 3 | Calidad C |
  | Placas sonoras de alarma | 2 | Material de mecanismo |
  | Hoja corta del trampero | 1 | Calidad baja |

  <divider/>
  **INVENTORY IV**

  Objetos clasificados en Armamento, Materiales, Herramientas y Botín goblin.

  <caption>El cuerno de señales, las armas de los cuatro enemigos anteriores y los otros materiales ya recogidos no se suman de nuevo.</caption>
</box>

Rhys examina el arco.

**Rhys:** Podría servirnos para estudiar cómo disparan estos goblins.

**Megan:** Y los mecanismos son interesantes. Utilizan materiales simples, pero las alarmas funcionan.

**Take:** ¡Guardaremos muestras! ¡Después podremos investigar cómo detectarlas más rápido!

Gareth levanta la vista.

**Gareth:** No tardemos demasiado.

### ¡Botín por Disolución I!

Take se aproxima a los cuatro cuerpos que permanecían pendientes.

**Take:** ¡Papi, vamos con los cuatro intentos!

*¡FSSSH!*

El primero se transforma en partículas azuladas. Una pequeña piedra de esencia cae sobre la tierra.

El segundo intento falla: la energía se dispersa.

El tercero consigue condensar otro fragmento.

El cuarto produce una nube tenue, pero ningún objeto.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **BOTÍN POR DISOLUCIÓN I**
    <badge color="success">Progreso</badge>
  </row>
  <row justify="between">
    <text color="secondary" size="sm">Dominio</text>
    **60 % → 66 %**
  </row>
  <box background="surface-tertiary" height="9px" radius="full" clip>
    <box background="#6397c6" width="66%" height="100%" radius="full"/>
  </box>
  | Resultado | Cantidad |
  |---|---:|
  | Intentos | 4 |
  | Conversiones exitosas | 2 |
  | Conversiones fallidas | 2 |
  | Fragmento de Esencia Goblin C | +2 |
  | EXP de combate adicional | 0 |
  | Cuerpos elegibles restantes | 0 |

  **Esencias obtenidas durante la jornada:** 3 fragmentos C, contando el obtenido anteriormente.

  <caption>Los cuatro cuerpos han sido procesados. No quedan disponibles para otros intentos ni para volver a extraer objetos.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡SESENTA Y SEIS POR CIENTO!!! ¡¡¡VAMOS MEJORANDO!!!

**THE GAMER:** *«El rendimiento dependerá de la calidad de los objetivos y del dominio real. No todos los intentos garantizan material».*

---

## 15:52 — ¡La PARTY se oculta!

Take señala una pequeña depresión protegida por rocas y raíces, desde donde pueden observar el sendero sin quedar expuestos directamente.

**Take:** Gareth, tú diriges la defensa mientras esté fuera. Megan, vigila las rutas laterales. Rhys, quiero que estés atento a cualquier movimiento sobre las plataformas. Anita, conserva agua preparada, pero no gastes tu maná innecesariamente.

**Gareth:** Entendido. Y si te descubren, retrocede hacia nosotros. No persigas enemigos hacia el interior.

**Take:** ¡Hecho!

**Megan:** Podemos establecer señales sencillas. Un destello breve significa que todo está bien. Dos destellos, retirada.

**Rhys:** Puedo producirlos sin lanzar un proyectil ofensivo.

**Ana:** ¡Y si alguien se acerca a nuestro escondite, Gareth y yo podemos detenerlo mientras los demás se reposicionan!

**Take:** ¡Excelente! ¡Quiero que tomen sus propias decisiones si ocurre algo!

<box border radius="lg" padding={3} gap={2}>
  **P1 — ESCUADRA DE COBERTURA**

  | Aventurero | Responsabilidad |
  |---|---|
  | Gareth | Protección y retirada |
  | Megan | Detección de movimiento lateral |
  | Rhys | Señales y vigilancia elevada |
  | Ana | Contención y apoyo defensivo |

  **Take:** explorador avanzado.

  **Señales convenidas:** un destello breve, posición segura; dos destellos, retirada.

  <caption>Enlace Táctico I no se activa porque Take podría superar sus 12 m de alcance. Si sale del radio de 30 m, sus acciones individuales no proporcionarán el bono automático de Gamer's Party Growth a los compañeros ocultos.</caption>
</box>

Ana se aproxima a Take.

**Ana:** Ten cuidado.

**Take:** Tranquila, Anita. Solo vamos a mirar.

**Ana:** ¡Y si aparece algo demasiado fuerte, regresa!

Take sonríe.

**Take:** ¡Prometido!

---

## 15:54 — ¡¡¡SÚPER SALTO + IMPULSO EÓLICO!!!

Take contempla el terreno.

Entre los cobertizos y la estructura central se levantan varios árboles altos. Uno de ellos tiene ramas gruesas que sobresalen por encima de los tejados.

**Take (pensando):** *Papi, quiero alcanzar aquella rama. Salto Impulsado I, refuerzo de piernas y corrección con viento.*

**THE GAMER:** *«Trayectoria viable. Riesgo moderado de producir ruido al despegar o aterrizar. Observe VI identifica dos ramas suficientemente gruesas para soportar tu peso».*

Take flexiona las rodillas.

El maná comienza a circular por sus piernas.

**Take:** *Tres... dos... uno...*

### ¡Salto Impulsado!

*¡TUM!*

Take se impulsa verticalmente.

Su cuerpo asciende rápidamente por encima de la primera línea de arbustos.

Al aproximarse a las ramas, extiende la mano izquierda.

**Take:** ¡Impulso eólico!

Una corriente corta modifica su trayectoria.

En vez de aterrizar sobre el extremo más delgado, dirige el cuerpo hacia una rama gruesa.

*¡TAC!*

Una rodilla toca la madera.

La rama se flexiona, pero resiste.

Take distribuye su peso y se queda inmóvil.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — SALTO + IMPULSO**
    <badge color="success">A</badge>
  </row>
  | Parámetro | Resultado |
  |---|---|
  | Salto Impulsado I | Ejecutado |
  | Corrección eólica | Exitosa |
  | Aterrizaje | Rama estable |
  | Ruido | Leve |
  | Detección enemiga | No confirmada |
  | Posición | Elevada, sobre el acceso lateral |

  <caption>Se registra consumo de MP por ambas técnicas. El saldo actual exacto continúa pendiente de conciliación, por lo que Take evitará una secuencia prolongada de saltos sin comprobar reservas.</caption>
</box>

**Take (pensando):** *¡Perfecto! ¡Desde aquí puedo ver mucho más!*

Un pequeño recuadro aparece en Dragon Mode.

*«Ruta elevada descubierta».*

Nada más. El bosque sigue siendo el bosque.

---

## 15:55 — ¡¡¡OBSERVE VI: RECONOCIMIENTO DEL CAMPAMENTO!!!

Take se aferra discretamente al tronco.

Desde su nueva posición distingue lo que las construcciones exteriores ocultaban.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scan-eye" color="success" size="lg"/>
    <title size="lg">RECONOCIMIENTO AVANZADO — FRESNO OSCURO</title>
  </row>
  | Zona | Hallazgo |
  |---|---|
  | Puesto exterior | Neutralizado por la PARTY |
  | Cobertizos orientales | Equipos y suministros goblin |
  | Patio central | Zona de circulación y reunión |
  | Estructura mayor | Construcción reforzada |
  | Acceso posterior | Sendero estrecho hacia la quebrada |
  | Plataforma central | Segundo punto de vigilancia |
  | Área del arroyo | Posible ruta de escape |

  **Visibilidad:** parcial. Todavía existen espacios cubiertos y habitaciones cuyo interior no puede examinarse desde esta posición.
</box>

### ¡Los enemigos que permanecen!

Take concentra su mirada.

Primero identifica a un goblin que transporta un saco hacia el edificio central.

Luego observa a dos más junto a una pila de madera.

Finalmente aparece una figura considerablemente más grande.

Lleva una protección de cuero oscuro reforzada con piezas de hierro. Tiene un arma larga apoyada contra el hombro.

A diferencia de los vigilantes exteriores, no parece apresurado.

Está hablando con otros goblins.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **OBSERVE VI + BESTIARIO GOBLIN A**

  | Contacto | Clasificación estimada | Estado |
  |---|---|---|
  | Goblin porteador | E | Activo |
  | Goblin de guardia | E | Activo |
  | Goblin armado | E | Activo |
  | Goblin corpulento | D estimado | Activo |
  | Otros ocupantes interiores | Desconocido | Sin observar |

  <divider/>
  **CONTACTO DE MAYOR RIESGO**

  <row align="center" justify="between">
    **Goblin veterano — posible jefe**
    <badge color="warning">Amenaza elevada</badge>
  </row>
  | Característica | Observación |
  |---|---|
  | Complexión | Más grande que los goblins comunes |
  | Armadura | Cuero reforzado con hierro |
  | Arma | Arma larga, tipo por verificar |
  | Conducta | Da instrucciones a otros |
  | Nivel exacto | Desconocido |
  | HP | Estimación insuficiente |
  | Autoridad | Probable, no confirmada |

  <caption>Take ha visto al menos cuatro goblins activos en el interior. No es un censo completo del campamento.</caption>
</box>

**Take (pensando):** *¡Papi! ¡Ese es diferente!*

**THE GAMER:** *«Su equipo, tamaño y comportamiento son compatibles con un combatiente de rango superior. No se ha demostrado que sea el jefe definitivo del campamento».*

**Take:** *¡Pero es el que estaba dando órdenes!*

**THE GAMER:** *«Es muy probable».*

---

## 15:56 — Un descubrimiento inquietante

Take observa al goblin veterano.

El individuo señala una estructura de madera apoyada contra una pared.

Es una especie de tablero.

Sobre él hay varias marcas hechas con carbón.

Take ajusta Observe VI.

*¡TIN!*

Consigue distinguir una representación tosca de la quebrada.

Hay una línea que parece corresponder al arroyo.

Otra sigue el camino principal.

Y una tercera señala el puesto exterior.

Sobre esa última marca, el goblin ha trazado una cruz.

**Take (pensando):** *¡Papi! ¡Están señalando el puesto que acabamos de destruir!*

**THE GAMER:** *«Correspondencia probable. El tablero representa características reconocibles del terreno local».*

El veterano dirige unas palabras a los otros goblins.

Uno de ellos recoge un arco.

Otro comienza a mover una pequeña barricada.

Take observa cómo cambian la disposición de algunos materiales.

**Take (pensando):** *¡Lo sabía! ¡Están adaptando su defensa!*

**THE GAMER:** *«Se confirma una reorganización del campamento. No podemos establecer todavía si responde a las bajas actuales, a una rutina defensiva o a instrucciones anteriores».*

Take continúa observando.

El veterano coloca una piedra pequeña sobre una marca situada al extremo del camino.

Un goblin señala hacia el bosque.

Los demás parecen discutir brevemente.

**Take:** *¿Ese camino lleva a Cernova?*

**THE GAMER:** *«El trazado podría corresponder al Camino de los Carboneros, que conecta con rutas hacia Cernova. No se ha identificado una orden de atacar la ciudad».*

Take aprieta ligeramente la mandíbula.

*Esto merece investigarse.*

---

## 15:57 — ¡Hay algo más dentro de la estructura!

El goblin corpulento se aparta del tablero.

Camina hacia la construcción reforzada.

Antes de entrar, aparta una cortina de cuero.

Durante un instante, Take consigue observar parte del interior.

Hay un resplandor rojizo.

Varios recipientes.

Y un objeto metálico grande colocado sobre una mesa.

**THE GAMER:** *«Observe VI: objeto parcialmente visible. No identificado».*

Take intenta mejorar el ángulo.

Desplaza lentamente una mano hacia otra rama.

*¡CRRR...!*

La corteza se desprende un poco.

Take se inmoviliza.

Abajo, un goblin levanta la cabeza.

Mira hacia las ramas.

**Take (pensando):** *...*

El enemigo permanece inmóvil unos segundos.

Después vuelve a mirar hacia el patio.

**THE GAMER:** *«Atención enemiga momentánea. No hay confirmación de detección».*

Take exhala muy despacio.

---

## 15:58 — ¡Un nuevo peligro!

Desde el árbol puede distinguir algo que no había visto desde tierra.

Un cordel discurre entre dos postes sobre el sendero que conduce a la estructura central.

Conecta con un pequeño conjunto de campanillas metálicas.

Pero esta vez no está instalado junto a los cobertizos.

Se encuentra justo debajo de una zona que Take había considerado adecuada para aterrizar.

**Take (pensando):** *¡Por poco! ¡Si hubiese saltado directamente al patio, podría haber activado esa alarma!*

**THE GAMER:** *«Trampa identificada. El reconocimiento elevado ha evitado una entrada insegura».*

<box border radius="lg" padding={3} gap={2}>
  **NUEVA INFORMACIÓN TÁCTICA**

  | Hallazgo | Estado |
  |---|---|
  | Posible jefe goblin D | Identificado visualmente |
  | Tablero de rutas | Observado |
  | Reorganización de defensas | Confirmada |
  | Objeto metálico interior | Sin identificar |
  | Segunda plataforma central | Observada |
  | Alarma del acceso central | Detectada |
  | Posición de Take | Oculta, sobre árbol |
  | PARTY | Oculta en el perímetro exterior |

  <caption>No se ha iniciado otro combate. Take está suficientemente lejos de sus compañeros para que el bono de EXP de grupo no se aplique automáticamente a su reconocimiento individual.</caption>
</box>

---

## 15:59 — ¡EXP por infiltración!

*¡TIN!*

**THE GAMER:** *«Reconocimiento avanzado exitoso. Se han identificado un contacto de mayor amenaza, una trampa y elementos de organización enemigos sin iniciar combate».*

<box border radius="lg" padding={3} gap={2}>
  **EXPERIENCIA DE TAKE**

  | Actividad | EXP |
  |---|---:|
  | Infiltración elevada | +24 |
  | Reconocimiento de estructura central | +18 |
  | Identificación de alarma oculta | +12 |
  | **Total** | **+54** |

  <row justify="between">
    **EXP anterior**
    **4.519/4.700**
  </row>
  <row justify="between">
    **EXP actual**
    **4.573/4.700**
  </row>
  <row justify="between">
    **Faltan para Nv. 38**
    **127 EXP**
  </row>
  <caption>EXP de exploración ya liquidada, sin multiplicación adicional. Los compañeros están fuera del radio de Gamer's Party Growth y no reciben una bonificación por acciones que no ejecutaron.</caption>
</box>

---

## 16:00 — ¡La decisión del explorador!

Take continúa oculto entre las ramas.

Desde su posición tiene tres posibilidades evidentes.

Puede intentar acercarse a la construcción reforzada.

Puede permanecer donde está para observar mejor al veterano y escuchar sus órdenes.

O puede regresar con la PARTY para informarles antes de arriesgarse más.

Pero entonces ocurre algo inesperado.

El goblin corpulento vuelve a salir de la estructura.

Esta vez lleva en la mano una pieza metálica rectangular.

La coloca sobre el tablero de rutas.

Después señala hacia el sendero occidental.

Uno de los goblins recoge su arma y comienza a prepararse para salir.

**THE GAMER:** *«Movimiento de una posible patrulla. Se desconoce su destino».*

Take observa el sendero.

Ese camino se aproxima a la posición donde están ocultos Gareth, Megan, Rhys y Ana.

**Take (pensando):** *Papi... esto podría complicarse.*

---

## Estado de partida — 17 de Solalto, 16:00

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {n:"EXP",v:"4.573/4.700"},
      {n:"HP último confirmado",v:"521/521"},
      {n:"Puntos libres",v:"2"},
      {n:"Sellos gacha",v:"16"},
      {n:"Disolución I",v:"66 %"},
      {n:"Esencia Goblin C nueva",v:"×3"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" padding={2} radius="lg" gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Personaje | Nivel | Situación |
  |---|---:|---|
  | Gareth | 18 | Vigilancia defensiva |
  | Megan | 16 | Control de flancos |
  | Rhys | 15 | Señales luminosas |
  | Ana | 13 | Contención de reserva |

  **Recursos:** botín del puesto recuperado, sin nuevas recompensas de misión. Take ha gastado maná en movilidad; el saldo exacto está pendiente de conciliación.

  **Enemigos interiores:** cuatro visibles, cantidad total desconocida. Posible goblin veterano D identificado.

  <caption>La PARTY permanece oculta. No se ha dado ninguna orden de atacar ni de abandonar su posición.</caption>
</box>

## ¿Qué hace Take desde el árbol?

<box gap={2}>
  {#each [
    {n:"1",t:"¡OBSERVAR AL POSIBLE JEFE!",d:"Permanecer oculto, estudiar sus movimientos y tratar de comprender sus órdenes y el tablero de rutas."},
    {n:"2",t:"¡SÚPER SALTO HACIA LA ESTRUCTURA!",d:"Intentar aproximarse desde arriba al edificio reforzado, utilizando Observe VI para evitar la alarma central."},
    {n:"3",t:"¡REGRESAR CON LA PARTY!",d:"Usar Salto Impulsado e Impulso eólico para volver al grupo y transmitir todos los hallazgos."},
    {n:"4",t:"¡SEGUIR A LA PATRULLA!",d:"Mantener vigilancia sobre el goblin que se prepara para salir y comprobar si se dirige hacia la posición de nuestros compañeros."},
    {n:"5",t:"¡RECONOCIMIENTO PROFUNDO!",d:"Observar al veterano y el tablero, comprobar la patrulla y buscar una ruta elevada hacia la estructura sin iniciar combate. Detenerse ante el próximo QTE arriesgado."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:00. Take está solo y oculto en un árbol sobre Fresno Oscuro; Gareth, Megan, Rhys y Ana permanecen escondidos. Mantener Observe VI, Salto Impulsado, Impulso eólico, QTE y Dragon Mode moderado. No duplicar EXP ni botín.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, has obtenido información valiosa sin exponerte al combate. Pero el campamento parece estar reorganizándose, y una patrulla podría dirigirse hacia la posición de tus compañeros. Tu siguiente movimiento requiere especial cuidado».*

**Hora detenida: 16:00 del 17 de Solalto, Año 1.**

---

**User:**

Antes de hacer algo, party no tiene una funcion de chat para poder comunicarnos ademas de que pueden ver mi hud, y tmb observemos y aprendamoa del jefe, observe veamos k nivel es

---

**Assistant:**

Revisaré las reglas de PARTY, comunicación y HUD del Núcleo antes de activar nada. Después usaré Observe VI sobre el jefe desde el árbol, sin mover a Take ni adelantar la patrulla.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 289 · ¡Chat de PARTY y el verdadero nivel del jefe goblin!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:00 · Fresno Oscuro</badge>
  <badge color="success">Observe VI</badge>
</row>

## 16:00 — ¡¡¡PAPI, NOS FALTA ALGO FUNDAMENTAL!!!

Take permanece inmóvil sobre la rama del árbol.

Abajo, el goblin veterano continúa organizando a sus subordinados. Uno de ellos se prepara para dirigirse hacia el sendero donde está oculta la PARTY.

Take está a punto de desplazarse cuando se le ocurre algo.

**Take (pensando):** *¡Papi! ¡Un momento! ¿Cómo es posible que tengamos un sistema de PARTY, misiones compartidas, EXP de grupo y un HUD, pero no podamos comunicarnos mediante un chat?*

**THE GAMER:** *«Tenemos Enlace Táctico I».*

**Take:** *¡Sí, pero ese tiene un alcance muy pequeño! ¡Quiero comunicarme con ellos mientras estoy explorando!*

**THE GAMER:** *«Tienes razón. El Núcleo confirma dos capacidades diferentes, pero no un chat de larga distancia ya desbloqueado».*

<box border radius="xl" padding={3} gap={3}>
  **SISTEMA DE PARTY — FUNCIONES EXISTENTES**

  | Función | Estado | Limitación |
  |---|---|---|
  | EXP compartida | Activa | 30 m y participación |
  | Enlace Táctico I | Desbloqueado | 12 m, 8 MP, 5 min |
  | HUD táctico compartido | Disponible mediante Enlace | Solo información autorizada |
  | Visión RPG Compartida I | Demostrada con Ana | Una participante confirmada |
  | Chat grupal a distancia | No estaba desbloqueado | Requiere desarrollo |

  <text color="secondary" size="sm">Ninguno de estos vínculos transmite automáticamente el inventario, los puntos libres, los menús privados o la identidad de THE GAMER.</text>
</box>

**Take:** *¡Entonces desarrollemos el chat! ¡Es una de las funciones más útiles de cualquier juego de rol!*

**THE GAMER:** *«Podemos intentar una evolución de P1, utilizando la conexión ya demostrada con tus compañeros. Será un canal de mensajes, no una ampliación gratuita del HUD completo».*

**Take:** *¡Perfecto! ¡Hagámoslo!*

---

## 16:01 — ¡¡¡DESBLOQUEO: MENSAJERÍA DE PARTY I!!!

Take cierra los ojos durante unos segundos.

Su interfaz muestra los vínculos individuales de los compañeros.

Gareth.

Megan.

Rhys.

Ana.

Las cuatro conexiones comienzan a iluminarse.

**THE GAMER:** *«Sincronizando vínculos mágicos. Se utilizará un canal de mensajes cortos con alcance superior al del visor táctico».*

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" weight="medium" size="xs">NUEVA FUNCIÓN DE P1</text>
      <title size="xl">Mensajería de PARTY I</title>
    </box>
    <icon name="message-circle" color="success" size="2xl"/>
  </row>
  <badge color="success">Desbloqueada · Prueba inicial</badge>

  | Propiedad | Valor |
  |---|---|
  | Participantes | Take + 4 aventureros |
  | Alcance inicial | Hasta 100 m |
  | Activación | 3 MP |
  | Duración | 10 minutos |
  | Mensajes | Texto mental silencioso |
  | Consentimiento | Obligatorio |
  | HUD completo | No compartido |
  | EXP de combate | Sin bonificación propia |

  <divider/>
  **Limitaciones:** no permite leer pensamientos, localizar automáticamente a todos los integrantes ni transmitir imágenes completas de Observe. Una interferencia mágica o salir del alcance puede cortar la comunicación.
</box>

**Take (pensando):** *¡JAJAJA! ¡Ahora sí parece un verdadero MMORPG!*

**THE GAMER:** *«Envía una invitación».*

Take selecciona a los cuatro compañeros.

*¡TIN! ¡TIN! ¡TIN! ¡TIN!*

Las conexiones se aceptan.

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **<icon name="messages-square" inline/> CHAT — PARTY**
    <badge color="success">5 conectados</badge>
  </row>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¿Me escuchan? No hablen en voz alta. Respondan por aquí.
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Recibido. ¿Es tu magia?
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    ¡Esto es muy útil! No necesitamos hacer señales visibles.
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Puedo responder sin interrumpir mi concentración.
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡¡¡TAKE!!! ¡¡¡PUEDO ESCRIBIRTE SIN HABLAR!!! 
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¡Jajaja! Anita, también puedes escribir bajito.
  </box>
</box>

**THE GAMER:** *«La primera prueba ha funcionado. Los compañeros perciben los mensajes como texto mágico privado. No tienen acceso al panel de administrador de THE GAMER».*

### ¿Y el HUD que pueden ver?

**Take:** *Papi, ¿no deberían poder ver también mi HUD?*

**THE GAMER:** *«No completamente. Ana ya ha demostrado que puede participar en Visión RPG Compartida I, y el grupo dispone de Enlace Táctico I. Pero transmitir todo tu HUD expondría información que hasta ahora es privada».*

**Take:** *¿Podemos elegir qué compartir?*

**THE GAMER:** *«Sí. El nuevo chat admite informes escritos de salud, órdenes y observaciones. El visor de enemigos sigue requiriendo Enlace Táctico dentro de doce metros. Más adelante podremos investigar un HUD cooperativo de mayor alcance».*

Take comprende la diferencia.

No es necesario que Gareth vea sus tiradas de gacha para proteger a Ana. Pero sí necesita saber si se aproxima una patrulla.

---

## 16:02 — ¡¡¡OBSERVE VI: QUIERO SABER EL NIVEL DEL JEFE!!!

Take vuelve a mirar hacia la estructura central.

El goblin corpulento se encuentra junto al tablero de rutas.

Su armadura parece más resistente que la de los soldados comunes.

En una mano sostiene un arma larga de hierro oscuro.

**Take (pensando):** *¡Papi, Observe VI! No quiero solo saber que es fuerte. ¡Quiero ver su nivel!*

**THE GAMER:** *«Concentra la observación. El nivel individual puede identificarse separadamente del HP exacto, que continúa condicionado por el Bestiario».*

Take estudia al objetivo durante varios segundos.

Su forma de caminar.

El peso de la armadura.

La postura al levantar el arma.

Las reacciones de los otros goblins.

El veterano gira ligeramente hacia la luz.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">OBSERVE VI · OBJETIVO IDENTIFICADO</text>
      <title size="lg">Goblin Veterano del Fresno</title>
    </box>
    <badge color="warning">Élite</badge>
  </row>
  <box align="center" gap={1}>
    <text color="secondary" size="sm">NIVEL DEL ENEMIGO</text>
    <title size="2xl" color="default">29</title>
    <text color="secondary" size="xs">Lectura individual confirmada</text>
  </box>
  <divider/>
  | Característica | Lectura |
  |---|---|
  | Especie | Goblin |
  | Especialización | Combatiente veterano |
  | Nivel | **29** |
  | Amenaza estimada | Rango D |
  | HP actual | Estimación incompleta |
  | HP máximo exacto | Bloqueado por Bestiario A |
  | Arma | Lanza larga de hierro |
  | Protección | Cuero y placas de hierro |
  | FUE y VIT | Elevadas respecto a goblins comunes |
  | Técnica observada | Mando de formación |
  | Habilidades ocultas | ??? |

  <caption>Observe VI ha identificado el nivel de este individuo tras una lectura sostenida y despejada. Esto no convierte automáticamente el Bestiario Goblin en S ni revela el nivel de todos los miembros de su especie.</caption>
</box>

**Take (pensando):** *¡¡¡NIVEL VEINTINUEVE!!!*

**THE GAMER:** *«Ocho niveles por debajo de ti, pero considerablemente por encima de tus compañeros».*

**Take:** *¡Y si tiene habilidades de jefe, no debemos subestimarlo!*

---

## 16:03 — ¡Aprendamos cómo pelea!

Take mantiene la observación sin moverse de su rama.

El veterano se aproxima a uno de sus subordinados.

No lo golpea ni lo amenaza.

Simplemente le indica una posición.

El goblin obedece y desplaza una barricada hacia la entrada occidental.

Después, el veterano señala el tablero y mueve una piedra sobre la ruta de acceso.

**THE GAMER:** *«Conducta confirmada: reorganización defensiva y asignación de posiciones».*

Take observa algo más.

Cada vez que el veterano cambia de dirección, mantiene su lanza orientada hacia el espacio abierto.

No deja su costado completamente desprotegido.

**Take (pensando):** *Ese desgraciado sabe pelear. No es simplemente un goblin con más HP.*

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **OBSERVE VI — ANÁLISIS DE COMBATE**

  | Aspecto | Hallazgo |
  |---|---|
  | Guardia | Mantiene alcance con lanza |
  | Desplazamiento | Controlado |
  | Reacción | Vigila rutas de aproximación |
  | Mando | Organiza posiciones de subordinados |
  | Defensa | Protege el frente con arma larga |
  | Punto débil potencial | Flancos durante cambios de dirección |
  | Riesgo para la PARTY | Alto si lo enfrentan frontalmente sin coordinación |

  **Patrón identificado:** defensa de alcance y órdenes de formación.

  <caption>El punto débil es una hipótesis táctica basada en movimientos visibles; todavía no ha sido probado en combate.</caption>
</box>

**Take:** *Papi, comparémoslo conmigo.*

**THE GAMER:** *«Tu nivel es superior, pero eso no garantiza una victoria sin daño. Su lanza puede mantenerte a distancia y su ventaja principal podría ser el apoyo de otros goblins».*

**Take:** *Entonces necesitamos aislarlo de sus subordinados si decidimos enfrentarlo.*

**THE GAMER:** *«Esa sería una posibilidad táctica».*

---

## 16:04 — ¡Nuestro primer informe por chat!

Take abre el nuevo canal sin apartar la mirada del patio.

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **CHAT — PARTY**
    <badge color="success">Conectado</badge>
  </row>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Localicé un goblin veterano que parece dirigir las defensas. Es mucho más fuerte que los anteriores. No entren al campamento.
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Recibido. Mantendremos la posición.
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    También hay un goblin preparándose para recorrer el sendero occidental. Podría aproximarse a ustedes.
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Lo tendremos en cuenta. Estamos cubiertos por las rocas.
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡Ten cuidado, Take!
  </box>
  <box background="surface-secondary" radius="lg" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Todo bien por aquí. Continúo observando.
  </box>
</box>

**THE GAMER:** *«Mensajería funcionando. La PARTY ha recibido la advertencia sin necesidad de señales visuales».*

Take sonríe.

**Take (pensando):** *¡Papi, esto nos va a cambiar completamente la forma de hacer expediciones!*

---

## 16:04:30 — ¡El veterano revela algo más!

Take vuelve a observar la estructura central.

El goblin de nivel 29 entra brevemente en el edificio.

Sale con una pieza de metal rectangular.

La coloca sobre el tablero.

Uno de sus subordinados se aproxima.

El veterano señala dos veces hacia el sendero occidental.

El otro goblin asiente.

Después comienza a caminar con su arma preparada.

**THE GAMER:** *«Patrulla en movimiento. Dirección inicial: sendero occidental».*

Take compara la trayectoria con la posición de sus compañeros.

No puede asegurar que la patrulla vaya directamente hacia ellos.

Pero sí podría cruzar su zona de vigilancia.

La nueva función de chat acaba de volverse especialmente útil.

---

## Estado del sistema — 16:04:30

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Rango D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {n:"EXP",v:"4.573/4.700"},
      {n:"Puntos libres",v:"2"},
      {n:"Mensajería PARTY",v:"I · Activa"},
      {n:"Observe",v:"VI"},
      {n:"Enemigo principal",v:"Nv. 29"},
      {n:"EXP nueva",v:"0"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" radius="md" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **Comunicación**

  | Sistema | Estado |
  |---|---|
  | Chat PARTY I | 5/5 conectados |
  | Alcance | 100 m |
  | HUD táctico completo | No activo |
  | Visión RPG Compartida I | Disponible según vínculo |
  | Enlace Táctico I | No activo, requiere 12 m |

  **Observación del jefe:** goblin veterano Nv. 29, rango D estimado, lanza larga y conducta de mando.

  **PARTY:** Gareth Nv. 18 · Megan Nv. 16 · Rhys Nv. 15 · Ana Nv. 13. Todos ocultos en el perímetro exterior.

  <caption>Sin nuevo combate ni recompensas. La mensajería ha consumido 3 MP; Take conserva sus otros gastos de exploración pendientes de conciliación.</caption>
</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡OBSERVE VI: ESTUDIAR AL JEFE A FONDO!",d:"Investigar sus movimientos, armadura, arma, capacidades de mando y posibles técnicas especiales sin salir del árbol."},
    {n:"2",t:"¡SEGUIR LA PATRULLA POR CHAT!",d:"Vigilar al goblin que se dirige hacia el sendero occidental y coordinar con Gareth una posible retirada o intercepción."},
    {n:"3",t:"¡INVESTIGAR EL HUD COMPARTIDO!",d:"Explorar cómo mejorar el Enlace Táctico para transmitir información seleccionada a más de doce metros, sin revelar los menús privados."},
    {n:"4",t:"¡OBSERVAR EL TABLERO DE RUTAS!",d:"Intentar descifrar los movimientos enemigos y averiguar si existe un plan específico relacionado con Cernova."},
    {n:"5",t:"¡RECONOCIMIENTO TOTAL Y CHAT!",d:"Combinar Observe VI sobre el jefe, análisis del tablero y seguimiento de la patrulla, enviando información relevante a los cuatro compañeros."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:04:30. Take sigue oculto en el árbol. Chat PARTY I activo, jefe goblin Nv. 29, sin combate iniciado. Respetar alcances, MP, EXP y progresión individual.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, ahora puedes comunicarte silenciosamente con tu PARTY mientras exploras. Además, Observe VI ha confirmado que el posible jefe es un goblin de nivel 29. Su fuerza individual es considerable, pero su mayor peligro podría ser su capacidad para organizar a otros».*

**Hora detenida: 16:04:30 del 17 de Solalto, Año 1.**

---

**User:**

1 y 2 ( decirle a los demas por el chat: el jefe es nivel 29, yo soy nivel 37 masomenos, puedo con el pero ustedes no chicos, voy a observarlo, vamos a flanquearlo, usaremos el DIVIDE y VENCERAS)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 290 · ¡Divide y vencerás!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:04:30 · Fresno Oscuro</badge>
  <badge color="success">Observe VI + Chat PARTY</badge>
</row>

## 16:04:30 — ¡El plan de Take!

Take permanece agachado sobre la gruesa rama de un árbol. Desde allí observa al goblin veterano de nivel 29, que continúa reorganizando las defensas del campamento.

Más abajo, una patrulla se prepara para salir por el sendero occidental.

**Take (pensando):** *Papi, antes de actuar quiero observar al jefe y seguir los movimientos de esa patrulla. Pero primero necesito decirles algo a los muchachos.*

**THE GAMER:** *«Mensajería de PARTY I activa. Cinco integrantes conectados».*

Take abre el chat.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **<icon name="messages-square" inline/> CHAT DE PARTY**
    <badge color="success">5/5 conectados</badge>
  </row>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    <text size="xs" color="secondary">Take</text>
    Chicos, escúchenme. El jefe goblin es **nivel 29**. Yo soy **nivel 37**, así que creo que puedo enfrentarlo, pero ustedes todavía no están preparados para combatirlo individualmente.
  </box>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    <text size="xs" color="secondary">Take</text>
    Voy a seguir observándolo. Después lo flanquearemos. No quiero luchar contra él y todos sus subordinados al mismo tiempo. Usaremos una estrategia clásica: **¡DIVIDE Y VENCERÁS!**
  </box>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    <text size="xs" color="secondary">Gareth</text>
    Entendido. Pero recuerda que tener más nivel no significa que no pueda herirte. Nosotros podemos ocuparnos de sus guardias.
  </box>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    <text size="xs" color="secondary">Megan</text>
    Si logramos separar a los enemigos, puedo impedir que se reúnan mediante corrientes de viento.
  </box>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    <text size="xs" color="secondary">Rhys</text>
    Yo podría cubrir los caminos con proyectiles luminosos. No necesito acercarme al jefe para ayudar.
  </box>
  <box background="surface-secondary" radius="lg" padding={3} gap={1}>
    <text size="xs" color="secondary">Ana</text>
    ¡Y yo puedo utilizar agua para bloquear senderos! Pero ten cuidado, Take. No quiero que pelees solo si no es necesario.
  </box>
</box>

**Take (pensando):** *¡Exactamente, papi! ¡No quiero que mis compañeros se enfrenten a un enemigo demasiado fuerte, pero tampoco quiero que se queden mirando!*

**THE GAMER:** *«El nivel del objetivo es inferior al tuyo, pero sus defensas, equipamiento y apoyo pueden compensar parte de la diferencia. Separarlo de sus subordinados reduciría ese riesgo».*

---

## 16:05 — ¡OBSERVE VI: estudiar al jefe!

Take se acomoda silenciosamente contra el tronco.

**Take (pensando):** *Observe VI. Quiero estudiar cómo utiliza su lanza, cómo se mueve, cómo da órdenes y qué habilidades podría estar ocultando.*

*¡TIN!*

Su visión resalta los movimientos del veterano.

El goblin camina entre dos defensas de madera.

Un subordinado se acerca con una lanza corta.

El veterano le ordena atacarlo.

**Take (pensando):** *¿Está entrenando a sus soldados?*

El goblin menor lanza una estocada.

*¡CLANG!*

El veterano desvía la punta con el asta de su propia arma.

Sin detenerse, gira la lanza y coloca la punta junto al cuello de su subordinado.

El movimiento es rápido y controlado.

**THE GAMER:** *«Técnica marcial observada. No es un simple ataque de fuerza».*

### ¡La ficha del veterano!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">OBSERVE VI · ANÁLISIS INDIVIDUAL</text>
      <title size="lg">Goblin Veterano del Fresno</title>
    </box>
    <badge color="warning">Élite D</badge>
  </row>
  <grid columns={2} gap={2}>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" gap={1} align="center">
        <text color="secondary" size="xs">NIVEL</text>
        <title size="2xl" tabularNums>29</title>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" padding={3} radius="lg" gap={1} align="center">
        <text color="secondary" size="xs">HP</text>
        <title size="xl">Estimado</title>
        <text color="secondary" size="2xs">Bestiario Goblin A</text>
      </box>
    </grid-item>
  </grid>
  | Atributo o capacidad | Evaluación |
  |---|---|
  | Fuerza | Alta |
  | Vitalidad | Alta |
  | Agilidad | Moderada |
  | Percepción | Alta |
  | Inteligencia táctica | Superior a goblins comunes |
  | Arma principal | Lanza larga de hierro |
  | Protección | Cuero reforzado y placas |
  | Estilo de combate | Guardia, alcance y contraataque |

  <divider/>
  **Técnicas identificadas**

  | Técnica | Estado |
  |---|---|
  | Guardia de Lanza I | Observada |
  | Contraestocada I | Observada |
  | Mando de Formación I | Conducta compatible |
  | Habilidades especiales restantes | ??? |

  <caption>Las dos técnicas de lanza se han identificado por una demostración visible. Mando de Formación sigue siendo una identificación provisional hasta comprobar su efecto en combate.</caption>
</box>

**Take (pensando):** *¡Ese desgraciado conoce técnicas de lanza! ¡Esto se pone interesante!*

**THE GAMER:** *«Un duelo frontal podría permitirle aprovechar el alcance de su arma. Sus cambios de dirección son más lentos que sus contraestocadas».*

**Take:** *¿Podría utilizar Danza de las Tres Distancias?*

**THE GAMER:** *«Potencialmente. Esa técnica permite alternar distancia corta, media y larga, pero necesitarías provocar una apertura real».*

Take sonríe.

**Take (pensando):** *¡Entonces también puedo aprender de cómo pelea!*

---

## 16:06 — ¡El patrón del jefe!

El veterano termina su demostración.

Después reúne a los subordinados alrededor del tablero de rutas.

Take observa cuidadosamente.

El jefe señala el acceso occidental.

Uno de los goblins asiente y recoge su arma.

Otro se coloca cerca de una barricada.

El veterano levanta dos dedos y luego señala el edificio central.

**THE GAMER:** *«Patrón táctico identificado: el jefe permanece protegido mientras envía subordinados a posiciones exteriores».*

Take sigue mirando.

El veterano rara vez abandona el área situada entre la estructura central y las barricadas.

Cuando un subordinado se aleja, otro ocupa su posición.

**Take (pensando):** *¡No se queda desprotegido por accidente! ¡Tiene un sistema de relevos!*

<box border radius="lg" padding={3} gap={2}>
  **ANÁLISIS DE MANDO**

  | Elemento | Hallazgo |
  |---|---|
  | Posición habitual del jefe | Próxima al edificio central |
  | Cobertura | Barricadas y subordinados |
  | Defensa exterior | Patrullas y alarmas |
  | Relevos | Observados |
  | Punto vulnerable | Transición entre relevos |
  | Mejor oportunidad de aislamiento | Cuando las patrullas están alejadas |

  **Conclusión:** el jefe utiliza a los subordinados para mantener controlados los accesos. Combatir directamente en el patio central permitiría que varios enemigos lo apoyaran.
</box>

**Take (pensando):** *Papi, ahí está nuestra oportunidad. Debemos hacer que sus guardias se alejen, uno por uno.*

**THE GAMER:** *«Esa estrategia tiene fundamento. Sin embargo, el veterano podría reaccionar si sus patrullas dejan de regresar».*

---

## 16:07 — ¡Seguimiento de la patrulla occidental!

Take dirige su atención hacia el sendero.

Un goblin armado abandona el campamento.

Camina con cautela, examinando los árboles.

Lleva una lanza corta y una bolsa pequeña.

**THE GAMER:** *«Contacto en movimiento. Iniciando seguimiento visual».*

Take observa su recorrido desde la altura.

El goblin camina hasta una bifurcación y se detiene.

Mira hacia el puesto exterior destruido.

Después gira hacia la ruta occidental.

### ¡La ruta queda identificada!

<box border radius="xl" padding={3} gap={3}>
  **PATRULLA OCCIDENTAL — OBSERVE VI**

  | Parámetro | Resultado |
  |---|---|
  | Enemigos observados | 1 |
  | Clasificación | Goblin guardia E |
  | Nivel estimado | 13–17 |
  | Arma | Lanza corta |
  | Trayectoria | Sendero occidental |
  | Velocidad | Caminata cautelosa |
  | Destino | Desconocido |
  | Distancia a la PARTY | Disminuyendo |
  | Detección de Take | No confirmada |

  <text color="secondary" size="sm">La patrulla aún no ha encontrado a Gareth, Megan, Rhys ni Ana. El rango de nivel no es una lectura exacta como la del veterano.</text>
</box>

Take abre inmediatamente el chat.

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Atención. Un goblin armado está avanzando por el sendero occidental, cerca de su posición. No salgan de cobertura todavía.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Recibido. Estamos observando el sendero. Si nos descubre, lo interceptaré.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Hay una corriente de aire que viene desde el campamento. Intentaré evitar que nuestras voces o movimientos lo alerten.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Mantengo un proyectil preparado, sin lanzarlo.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    Hay agua cerca. Si Gareth necesita ayuda, podré intervenir.
  </box>
</box>

**Take (pensando):** *¡Muy bien! ¡Ahora sí podemos coordinar una emboscada aunque esté explorando lejos!*

**THE GAMER:** *«Recordatorio: Mensajería de PARTY I mantiene la comunicación, pero no comparte automáticamente las lecturas de Observe VI. Los compañeros actuarán según lo que les informes y lo que puedan observar».*

---

## 16:08 — ¡La oportunidad de dividirlos!

El guardia occidental continúa avanzando.

Desde la rama, Take puede ver algo que Gareth todavía no distingue.

Un segundo sendero conecta la zona del arroyo con el camino principal.

Si el goblin sigue avanzando, atravesará una pequeña depresión situada entre ambos senderos.

Una ubicación donde la vegetación limita su campo visual.

**Take (pensando):** *Papi, si logramos detenerlo allí, no tendrá apoyo inmediato del campamento.*

**THE GAMER:** *«La vegetación y la distancia podrían dificultar que otros goblins observen el encuentro. No garantizan que los gritos o golpes no sean escuchados».*

Take estudia al jefe una última vez.

El veterano continúa en el patio central.

No está siguiendo al guardia.

Todavía.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="git-branch" color="success" size="lg"/>
    **ESTRATEGIA: DIVIDE Y VENCERÁS**
  </row>
  <list marker="number" gap={2}>
    <list-item>**Separar la patrulla exterior:** evitar que regrese con información de la PARTY.</list-item>
    <list-item>**Impedir que se activen alarmas:** utilizar control de terreno y ataques coordinados.</list-item>
    <list-item>**Observar los relevos:** identificar cuándo el jefe pierde cobertura.</list-item>
    <list-item>**Reducir su apoyo:** afrontar por separado a los guardias, si las condiciones lo permiten.</list-item>
    <list-item>**Enfrentar al veterano:** solo después de conocer sus capacidades y asegurar una ruta de retirada.</list-item>
  </list>
  <divider/>
  **Situación actual**

  | Objetivo | Estado |
  |---|---|
  | Jefe Nv. 29 | Observado, todavía protegido |
  | Patrullero occidental | Separándose del campamento |
  | PARTY | Oculta y comunicada |
  | Take | En posición elevada |
  | Combate nuevo | No iniciado |
</box>

**Take (pensando):** *¡Exactamente! ¡No vamos a pelear contra todo el campamento junto!*

**THE GAMER:** *«La oportunidad existe. Pero tus compañeros llevan varios enfrentamientos consecutivos y sus reservas mágicas están reducidas. Una emboscada prolongada podría agotarlos».*

**Take:** *¡Por eso necesitamos ataques precisos y rápidos!*

---

## 16:09 — ¡El veterano hace algo inesperado!

Take observa de nuevo el patio.

El jefe goblin deja de señalar el tablero.

Se aproxima a una plataforma.

Levanta la cabeza.

Mira hacia los árboles que rodean el campamento.

Durante varios segundos permanece inmóvil.

Después se vuelve hacia un subordinado y señala el sendero occidental.

**Take (pensando):** *¿Está sospechando algo?*

**THE GAMER:** *«Observe VI: cambio de conducta confirmado. El veterano parece prestar mayor atención al perímetro».*

No es posible saber si ha detectado a Take.

Pero su actitud es distinta.

El jefe toma su lanza con ambas manos.

Un subordinado se dirige a la plataforma central.

*¡TIN!*

**THE GAMER:** *«La seguridad del campamento está aumentando. La ventana de oportunidad podría cerrarse».*

---

## 16:09:20 — ¡La patrulla se aproxima!

<box border radius="xl" padding={3} gap={3}>
  **CONTACTOS Y POSICIONES**

  | Objetivo | Posición | Situación |
  |---|---|---|
  | Veterano Nv. 29 | Patio central | Alerta creciente |
  | Guardia occidental | Sendero hacia la PARTY | Aislado visualmente |
  | Guardia del patio | Barricada central | Protegiendo al jefe |
  | Otro goblin | Cerca de suministros | Actividad desconocida |
  | Take | Árbol elevado | Oculto |
  | PARTY | Depresión rocosa | Oculta |

  <divider/>
  **EXP y recursos**

  | Registro | Estado |
  |---|---|
  | Take | Nv. 37 |
  | EXP | 4.573/4.700 |
  | Faltan para Nv. 38 | 127 EXP |
  | Mensajería PARTY I | Activa |
  | Enlace Táctico I | No activo |
  | EXP por nueva observación | Sin liquidar |
  | Combate | Pendiente |

  <caption>El jefe aún no ha atacado. La patrulla no ha descubierto al grupo. No se han gastado nuevos recursos ofensivos ni cobrado experiencia de combate.</caption>
</box>

## 16:09:20 — ¿Cuál es la siguiente orden?

Gareth envía un mensaje.

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Take, creo que escucho al guardia acercándose. Está siguiendo el sendero occidental. ¿Quieres que lo interceptemos o seguimos escondidos?
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    Podemos detenerlo entre todos si se acerca.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Estoy preparado.
  </box>
</box>

Take observa al veterano desde la rama.

El jefe continúa en el patio.

La patrulla exterior está aislada.

Es una oportunidad, pero también un riesgo.

<box gap={2}>
  {#each [
    {n:"1",t:"¡PARTY, EMBOSQUEN AL PATRULLERO!",d:"Gareth, Megan, Rhys y Ana interceptan al guardia mediante un QTE cooperativo. Take continúa observando al jefe."},
    {n:"2",t:"¡TAKE, INTERCEPCIÓN SILENCIOSA!",d:"Take utiliza Salto Impulsado y viento para intentar detener al patrullero antes de que alcance a sus compañeros."},
    {n:"3",t:"¡OBSERVE VI: ESTUDIAR AL JEFE MÁS A FONDO!",d:"Continuar investigando sus habilidades y reacciones, mientras la PARTY evita el contacto con la patrulla."},
    {n:"4",t:"¡REGRESAR Y PREPARAR LA EMBOSCADA!",d:"Take vuelve al grupo para coordinar personalmente las técnicas y preparar un enfrentamiento conjunto."},
    {n:"5",t:"¡DIVIDE Y VENCERÁS — FASE I!",d:"Coordinar por chat una emboscada de los cuatro compañeros contra el patrullero, mientras Take vigila al jefe y prepara una intervención si hace falta. Resolver mediante QTE."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:09:20. Mantener chat PARTY, jefe goblin Nv.29, Observe VI, Dragon Mode moderado, combate QTE, EXP individual y no duplicar recompensas.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, has identificado dos aspectos importantes: el veterano de nivel 29 utiliza técnicas de lanza y protege sus accesos mediante relevos. La patrulla occidental se ha separado temporalmente del campamento. Si quieres aplicar Divide y vencerás, este podría ser el primer momento adecuado».*

**Hora detenida: 16:09:20 del 17 de Solalto, Año 1.**

---

**User:**

1 y 3

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 291 · Divide y vencerás: primera presa</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:09:20 · Fresno Oscuro</badge>
  <badge color="warning">Operación simultánea</badge>
</row>

## 16:09:20 — ¡La PARTY ataca, Take observa!

Take permanece oculto entre las ramas. Desde su posición distingue al jefe goblin de nivel 29, todavía acompañado por sus subordinados.

Abre el chat silencioso.

<box border radius="lg" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Gareth, tienen autorización para emboscar al patrullero. Los cuatro deben participar. Quiero un ataque rápido y coordinado, sin darle oportunidad de avisar al campamento.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Yo continuaré estudiando al jefe. Si aparece algún peligro, me avisan inmediatamente. ¡Confío en ustedes!
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Entendido. Yo dirigiré la maniobra.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Preparada para bloquearle la retirada.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Esperaré una apertura clara.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡Yo controlaré sus piernas con agua!
  </box>
</box>

**THE GAMER:** *«Take, Gareth ha asumido el mando táctico de la escuadra. Sus decisiones y las de los demás serán independientes de las tuyas».*

**Take (pensando):** *¡Perfecto, papi! Quiero que aprendan a luchar sin depender de mí.*

---

## 16:09:35 — ¡La emboscada de Gareth!

El patrullero avanza por el sendero occidental.

No ha visto a los cuatro aventureros, ocultos entre las rocas.

Gareth aguarda detrás de un tronco.

Megan y Rhys permanecen a ambos lados del sendero. Ana observa una franja de barro húmedo.

El goblin se detiene.

Parece haber oído algo.

Gira la cabeza hacia Megan.

**Gareth (por chat):** *Ahora.*

Ana mueve los dedos.

**Ana:** *Corriente Acuática.*

Un pequeño impulso de agua golpea el barro bajo el pie adelantado del goblin.

El enemigo resbala.

**Megan:** *¡Ráfaga lateral!*

Una corriente breve lo desplaza hacia Gareth, en vez de permitirle retroceder.

*¡CLANG!*

Gareth sale de cobertura e intercepta su lanza con el escudo.

El goblin abre la boca.

¡Está a punto de gritar!

**Rhys:** ¡Proyectil Luminoso!

*¡FIIISH!*

Un disparo compacto impacta en el hombro armado del enemigo.

El goblin pierde la lanza, pero intenta sacar una hoja de su cinturón.

Gareth no espera.

Avanza con el escudo, derriba al enemigo y ejecuta el golpe final antes de que pueda incorporarse.

La lucha termina.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **QTE — EMBOSCADA DE LA PARTY**
    <badge color="success">Éxito A</badge>
  </row>
  | Aventurero | Acción | Resultado |
  |---|---|---|
  | Gareth | Intercepción y remate | Éxito |
  | Megan | Corte de retirada | Éxito |
  | Rhys | Proyectil al brazo armado | Impacto |
  | Ana | Pérdida de equilibrio | Éxito |

  <divider/>
  **Resultado del encuentro**

  | Indicador | Estado |
  |---|---|
  | Goblin patrullero | Derrotado |
  | Aviso al campamento | No consiguió emitirlo |
  | Heridos aliados | Ninguno visible |
  | Formación | Conservada |
  | Ruido | Breve golpe metálico |
  | Botín | Sin inspeccionar |

  <caption>Los cuatro actuaron por iniciativa propia siguiendo el plan general de Take. La emboscada salió bien, aunque el ruido no fue completamente silencioso.</caption>
</box>

### ¡La PARTY informa!

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Objetivo neutralizado. Nadie resultó herido.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Buen trabajo de Ana. El agua hizo que el goblin perdiera el apoyo justo donde necesitábamos.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Y Gareth consiguió terminarlo antes de que gritara.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡Take! ¡Pudimos hacerlo nosotros cuatro!
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¡Excelente trabajo, chicos! Mantengan la cobertura. No recojan nada si eso los expone.
  </box>
</box>

Take sonríe desde el árbol.

**Take (pensando):** *Eso era lo que quería, papi. ¡Que puedan ganar sus propias batallas!*

---

## 16:10 — ¡Observe VI: los secretos de la lanza del veterano!

Mientras sus compañeros reagrupan la formación, Take continúa observando al jefe de nivel 29.

El veterano realiza otra demostración con su arma.

Un goblin armado intenta rodearlo por la derecha.

El jefe retrocede medio paso, gira su lanza y dirige la punta hacia el nuevo ángulo de ataque.

Take presta atención.

**Take (pensando):** *No está retrocediendo para huir. Está obligando al otro a entrar en el alcance de su lanza.*

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **OBSERVE VI — ESTUDIO AVANZADO**
    <badge color="warning">Objetivo Nv. 29</badge>
  </row>
  **Goblin Veterano del Fresno**

  | Característica | Lectura |
  |---|---|
  | Nivel | **29 · Confirmado** |
  | Clase observada | Combatiente de lanza |
  | Rango de amenaza | D estimado |
  | Arma | Lanza larga de hierro |
  | HP exacto | No disponible · Bestiario A |
  | Defensa frontal | Alta |
  | Movilidad lateral | Moderada |
  | Coordinación con guardias | Alta |

  <divider/>
  **Técnicas observadas**

  | Técnica | Estado |
  |---|---|
  | Guardia de Lanza I | Confirmada |
  | Contraestocada I | Confirmada |
  | Paso de Retirada I | Identificada |
  | Mando de Formación I | Probable |
  | Técnica especial | ??? |

  <caption>La lectura distingue movimientos demostrados de capacidades todavía no utilizadas. Observe VI no revela automáticamente técnicas secretas que el enemigo no ha mostrado.</caption>
</box>

### Un detalle importante

El veterano ordena repetir el ejercicio.

Esta vez, su subordinado intenta atacarlo desde el costado izquierdo.

El jefe gira más lentamente.

Durante un instante, la punta de su lanza queda alejada del atacante.

Pero en vez de tratar de golpear, el veterano retrocede detrás de una barricada y obliga al otro a cambiar de dirección.

**Take (pensando):** *¡Ahí está! ¡Su punto débil no es simplemente el flanco! Usa el terreno para protegerlo.*

**THE GAMER:** *«Correcto. Su defensa resulta más eficaz cuando dispone de obstáculos y subordinados. En un espacio abierto, su capacidad para mantener varios ángulos cubiertos podría disminuir».*

**Take:** *Entonces no debemos atacarlo en su patio. Tenemos que sacarlo de allí.*

**THE GAMER:** *«Esa conclusión está respaldada por el patrón observado, aunque todavía no sabemos cómo reaccionará al perder sus defensas».*

---

## 16:10:25 — ¡Observe detecta una señal de mando!

El veterano golpea dos veces el suelo con el extremo de la lanza.

*¡TOC! ¡TOC!*

Dos goblins cambian inmediatamente de posición.

Uno se desplaza hacia la barricada oriental.

El otro protege la entrada de la estructura.

Take memoriza la secuencia.

**THE GAMER:** *«Señal de formación identificada: dos golpes consecutivos».*

Un momento después, el veterano realiza tres golpes rápidos.

*¡TOC! ¡TOC! ¡TOC!*

Los subordinados dejan de moverse y orientan sus armas hacia el exterior.

**Take (pensando):** *Interesante... Tiene señales distintas para sus soldados.*

<box border radius="lg" padding={3} gap={2}>
  **ESTUDIO DE MANDO GOBLIN**

  | Señal | Efecto observado |
  |---|---|
  | Dos golpes | Reorganización de posiciones |
  | Tres golpes rápidos | Preparación defensiva |
  | Grito breve + señal de mano | Orden no identificada |

  **Observación importante:** el jefe depende de señales para coordinar acciones visibles de sus subordinados.

  **Posible contramedida:** separar a los soldados, interrumpir la comunicación y obligarlos a decidir individualmente.

  <text color="secondary" size="sm">Las señales observadas no garantizan que siempre tengan el mismo significado en otras circunstancias.</text>
</box>

**Take (pensando):** *Papi, si lo aislamos de sus guardias, reduciremos buena parte de su ventaja.*

**THE GAMER:** *«Probablemente. Pero recuerda que sigue siendo un guerrero de nivel 29, armado y entrenado».*

---

## 16:10:40 — ¡EXP propia de los cuatro!

*¡TIN!*

**THE GAMER:** *«Encuentro de la patrulla occidental consolidado. Take no participó directamente y estaba fuera del alcance de Gamer's Party Growth I».*

<box border radius="xl" padding={3} gap={3}>
  **EXP — PATRULLA OCCIDENTAL**

  | Personaje | EXP propia | Bono PARTY | Total |
  |---|---:|---:|---:|
  | Gareth | +55 | 0 | **+55** |
  | Megan | +60 | 0 | **+60** |
  | Rhys | +70 | 0 | **+70** |
  | Ana | +65 | 0 | **+65** |
  | Take | 0 | — | **0** |

  <divider/>
  **Ganancias acumuladas registradas**

  | Compañero | Antes | Ahora |
  |---|---:|---:|
  | Gareth · Nv. 18 | +905 | **+960** |
  | Megan · Nv. 16 | +934 | **+994** |
  | Rhys · Nv. 15 | +978 | **+1.048** |
  | Ana · Nv. 13 | +916 | **+981** |

  <caption>Son acumulados desde los cortes individuales anteriores, no necesariamente saldos dentro del nivel actual. Sin ascensos nuevos hasta verificar sus umbrales. No se duplica EXP ni botín.</caption>
</box>

**Take (pensando):** *¡Muy bien! ¡Han ganado experiencia sin que yo tenga que rematar a todos los enemigos!*

**THE GAMER:** *«Y Gareth ha demostrado capacidad para dirigir al grupo durante una acción independiente».*

---

## 16:10:50 — ¡El jefe empieza a sospechar!

Take continúa observando.

El veterano dirige la mirada hacia el sendero occidental.

Su patrullero todavía no ha regresado.

El jefe parece esperar.

Después gira hacia un subordinado y pronuncia una orden breve.

El goblin se acerca al tablero de rutas.

Coloca una piedra sobre la salida occidental.

**Take (pensando):** *Papi, ¿ya se dio cuenta?*

**THE GAMER:** *«No hay confirmación de que conozca la emboscada. Pero ha comenzado a prestar atención a la ausencia del patrullero».*

El veterano se dirige hacia la entrada de la estructura central.

Allí recoge una pieza de equipo que Take no había distinguido antes.

Parece un brazal metálico ancho.

Lo ajusta sobre su antebrazo izquierdo.

*¡TIN!*

**THE GAMER:** *«Observe VI: protección adicional identificada. Función especial no determinada».*

Take enfoca el objeto.

Hay pequeñas marcas grabadas sobre el metal.

No parecen simples adornos.

**Take (pensando):** *¡Papi! ¡Eso podría ser un objeto encantado!*

**THE GAMER:** *«Posible. Tasación V requeriría una observación más próxima o un ángulo con mayor detalle».*

El veterano vuelve a tomar su lanza.

Esta vez deja de entrenar.

Parece prepararse para algo.

---

## Estado táctico — 16:10:55

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **OPERACIÓN DIVIDE Y VENCERÁS**
    <badge color="success">Fase I completada</badge>
  </row>
  | Objetivo | Estado |
  |---|---|
  | Patrullero occidental | Derrotado |
  | Gareth, Megan, Rhys y Ana | Ocultos, sin heridas visibles |
  | Take | Oculto en posición elevada |
  | Jefe goblin Nv. 29 | En alerta creciente |
  | Señales de mando | Parcialmente identificadas |
  | Brazal metálico del jefe | Posible equipo especial |
  | Campamento central | Todavía operativo |

  <divider/>
  <row justify="between">
    <text>Take · Nivel</text>
    **37**
  </row>
  <row justify="between">
    <text>EXP de Take</text>
    **4.573/4.700**
  </row>
  <row justify="between">
    <text>EXP para Nv. 38</text>
    **127**
  </row>
  <row justify="between">
    <text>Chat PARTY I</text>
    **Activo · próximo a expirar**
  </row>
  <row justify="between">
    <text>Enlace Táctico I</text>
    **Inactivo**
  </row>
</box>

### ¡Nuevo mensaje!

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Take, la patrulla está neutralizada. Seguimos ocultos. ¿Regresamos a una posición más segura o preparamos la siguiente maniobra?
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Excelente trabajo. El jefe sigue en el patio, pero comienza a sospechar. Tiene nivel 29, usa lanza larga y sabe dirigir formaciones. Nadie se acerque todavía.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Entendido. Podemos mantenernos ocultos un poco más.
  </box>
</box>

## ¿Cuál es la siguiente maniobra?

<box gap={2}>
  {#each [
    {n:"1",t:"¡TASACIÓN V DEL BRAZAL DEL JEFE!",d:"Take busca un mejor ángulo desde las ramas para identificar el equipo especial sin acercarse al patio."},
    {n:"2",t:"¡SEGUNDA FASE: DIVIDE Y VENCERÁS!",d:"Observar el siguiente relevo y preparar una separación de los guardias, sin enfrentarnos todavía al veterano."},
    {n:"3",t:"¡REAGRUPAR LA PARTY!",d:"Regresar mediante Salto Impulsado e Impulso eólico, intercambiar hallazgos y recuperar reservas antes de continuar."},
    {n:"4",t:"¡OBSERVE VI: BUSCAR TRAMPAS Y RUTAS ALTERNATIVAS!",d:"Examinar accesos posteriores, barricadas y posibilidades de atraer al jefe fuera del patio."},
    {n:"5",t:"¡PLAN PARA AISLAR AL JEFE!",d:"Combinar la tasación del brazal, la vigilancia de los relevos y un plan cooperativo para separar al veterano de sus subordinados. Detenerse antes de iniciar el enfrentamiento."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:10:55. Mantener Divide y vencerás, jefe Nv. 29, chat PARTY a punto de expirar, Dragon Mode moderado, EXP individual, QTE y continuidad de inventario.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, la primera fase de Divide y vencerás ha funcionado. Tus compañeros derrotaron al patrullero sin tu intervención directa, y tú identificaste nuevas técnicas del jefe. Pero el veterano empieza a vigilar la ruta occidental y acaba de equiparse un objeto desconocido. La ventaja de la sorpresa no durará indefinidamente».*

**Hora detenida: 16:10:55 del 17 de Solalto, Año 1.**

---

**User:**

1 2 4

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 292 · El brazal del comandante y la segunda fase de Divide y Vencerás</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:10:55 · Fresno Oscuro</badge>
  <badge color="warning">Infiltración activa</badge>
</row>

## 16:10:55 — ¡Papi, vamos a descubrir sus secretos!

Take permanece oculto en la copa del árbol.

Abajo, el veterano goblin de nivel 29 acaba de colocarse un extraño brazal metálico. Mientras tanto, sus subordinados reorganizan las barricadas.

**Take (pensando):** *Papi, quiero tres cosas: tasar ese brazal, localizar todas las trampas que podamos y preparar la segunda fase de Divide y Vencerás.*

**THE GAMER:** *«Combinación reconocida: Tasación V + Observe VI + análisis táctico. Se conservará la posición oculta mientras sea viable».*

**Take:** *Y nada de lanzarme todavía contra el jefe. Primero vamos a quitarle sus ventajas.*

*¡TIN!*

### ¡El chat está por expirar!

<box border radius="lg" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take · 16:10:57</text>
    Chicos, voy a investigar las trampas y preparar cómo separar a los guardias del jefe. Mantengan la posición. Si el chat se corta, seguimos usando las señales luminosas acordadas. ¡No entren todavía!
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth · 16:10:59</text>
    Recibido. Mantendremos vigilancia y conservaremos fuerzas.
  </box>

  <row align="center" gap={2}>
    <icon name="wifi-off" color="secondary"/>
    <text color="secondary" size="sm">16:11:00 — Finaliza la primera sesión de Mensajería de PARTY I.</text>
  </row>
</box>

**THE GAMER:** *«La sesión ha terminado tras diez minutos. Puedes reactivarla por 3 MP. Los compañeros siguen ocultos, pero ya no recibirán mensajes mentales hasta una nueva conexión».*

**Take:** *Por ahora no. Primero terminemos el reconocimiento.*

---

## 16:11 — ¡¡¡TASACIÓN V!!!

El veterano se detiene cerca de una antorcha.

La luz incide directamente sobre el brazal.

Take acerca su mirada mediante Observe VI y activa Tasación V.

*¡TIN!*

Las pequeñas marcas del metal comienzan a adquirir significado.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text size="xs" color="secondary">TASACIÓN V · EQUIPO ENEMIGO</text>
      <title size="lg">Brazal de Eco del Centinela</title>
    </box>
    <badge color="warning">C+ estimado</badge>
  </row>

  | Propiedad | Resultado |
  |---|---|
  | Tipo | Brazal mágico de antebrazo |
  | Material | Hierro, cuero y circuito rúnico |
  | Calidad | C+ estimada |
  | Afinidad | Resonancia / alerta |
  | Estado | Operativo |
  | Habilidad identificada | Eco de Alerta I |
  | Alcance exacto | No determinado |
  | Durabilidad | Lectura incompleta |
  | Efectos adicionales | ??? |

  <divider/>
  **Eco de Alerta I**

  Las runas parecen diseñadas para emitir una señal breve de maná cuando reciben una activación específica.

  <text color="secondary" size="sm">No está confirmado si esa señal alerta a otros brazales, a una instalación o únicamente al portador. Su efecto real exige observar una activación.</text>
</box>

**Take (pensando):** *¡Eso no es un simple brazal defensivo! ¡Podría ser parte de su sistema de alarmas!*

**THE GAMER:** *«Es una hipótesis razonable. No se ha confirmado ninguna conexión con otros objetos».*

Take observa cómo el veterano golpea dos veces el suelo con su lanza.

Dos subordinados cambian de posición.

Sin embargo, las runas del brazal no se iluminan.

**Take:** *Entonces sus órdenes normales son manuales. El brazal todavía no ha sido utilizado.*

**THE GAMER:** *«Correcto».*

Take memoriza el aspecto de las inscripciones.

**Take (pensando):** *Y si conseguimos ese objeto, podríamos estudiarlo con Encantamiento IV.*

---

## 16:12 — ¡Observe VI: todas las rutas posibles!

Take deja de concentrarse exclusivamente en el jefe.

Ahora estudia el terreno.

Las raíces, las plataformas, las zonas húmedas y las conexiones entre los cobertizos.

**Take:** *Papi, quiero entrar por donde ellos menos lo esperen. Revisemos el terreno antes de utilizar Súper Salto otra vez.*

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **RECONOCIMIENTO DEL CAMPAMENTO**

  <text color="secondary" size="sm">Esquema táctico orientativo, no a escala.</text>

  <svg viewBox="0 0 340 228" width="100%" xmlns="http://www.w3.org/2000/svg">
    <rect x="1" y="1" width="338" height="226" rx="12" fill="#193b32"/>
    {#each [[18,18],[45,28],[95,20],[260,20],[305,48],[18,155],[312,184],[286,208],[65,203]] as p}
      <g>
        <circle cx={p[0]} cy={p[1]} r="13" fill="#326b4d" stroke="#5d9570" strokeWidth="1.5"/>
        <circle cx={p[0]} cy={p[1]} r="7" fill="#40805b"/>
      </g>
    {/each}
    <path d="M0 192 Q70 175 110 197 T210 200 T340 175" fill="none" stroke="#5aa5cf" strokeWidth="16" opacity=".85"/>
    <path d="M0 192 Q70 175 110 197 T210 200 T340 175" fill="none" stroke="#b5d8eb" strokeWidth="2" opacity=".6"/>
    <path d="M40 95 L98 88 L152 102 L212 115 L276 100" fill="none" stroke="#bca579" strokeWidth="21" opacity=".5" strokeLinecap="round"/>
    <path d="M40 95 L98 88 L152 102 L212 115 L276 100" fill="none" stroke="#e1c69c" strokeWidth="2" strokeDasharray="4 5" opacity=".8"/>
    <rect x="134" y="42" width="93" height="48" rx="5" fill="#785d42" stroke="#d7b58b" strokeWidth="2"/>
    <path d="M126 42 L181 18 L235 42Z" fill="#9a7652" stroke="#d7b58b" strokeWidth="1.5"/>
    <text x="181" y="60" fontSize="10" fill="#fff1da" textAnchor="middle" fontWeight="bold">EDIFICIO</text>
    <text x="181" y="73" fontSize="9" fill="#fff1da" textAnchor="middle">CENTRAL</text>
    <rect x="235" y="115" width="53" height="35" rx="3" fill="#866b4e" stroke="#cba57a"/>
    <text x="261" y="128" fontSize="8" textAnchor="middle" fill="white">SUMIN.</text>
    <rect x="52" y="120" width="45" height="28" rx="3" fill="#806348" stroke="#cba57a"/>
    <text x="74" y="137" fontSize="8" textAnchor="middle" fill="white">PUESTO</text>
    <path d="M115 30 L118 150 L150 178" stroke="#90c8a4" strokeDasharray="5 4" strokeWidth="3" fill="none"/>
    <path d="M140 160 L212 112" stroke="#e6a75c" strokeDasharray="4 4" strokeWidth="3" fill="none"/>
    <path d="M215 100 L235 107" stroke="#f4cb73" strokeWidth="4" strokeDasharray="3 3"/>
    <circle cx="110" cy="36" r="12" fill="#cee9d0" stroke="#569a65" strokeWidth="2"/>
    <text x="110" y="40" textAnchor="middle" fontSize="13" fontWeight="bold" fill="#174a32">T</text>
    <circle cx="181" cy="107" r="12" fill="#f4b568" stroke="#8e5b31" strokeWidth="2"/>
    <text x="181" y="111" fontSize="13" fontWeight="bold" textAnchor="middle" fill="#51300f">J</text>
    <circle cx="37" cy="97" r="11" fill="#aed8ee" stroke="#407995" strokeWidth="2"/>
    <text x="37" y="101" fontSize="11" fontWeight="bold" textAnchor="middle" fill="#144257">P</text>
    <path d="M207 148 L230 165" stroke="#ed7777" strokeWidth="3" strokeDasharray="5 3"/>
    <text x="283" y="169" textAnchor="middle" fontSize="9" fill="#ffd6ce">Trampa</text>
    <text x="20" y="219" fontSize="9" fill="#d0f0f6">Arroyo</text>
    <text x="129" y="14" fontSize="8" fill="#e2f4e6">Ruta elevada</text>
    <text x="5" y="73" fontSize="8" fill="#e4eff5">PARTY</text>
    <text x="281" y="89" fontSize="8" fill="#ffe2b5">Patio</text>
  </svg>

  <row gap={3} wrap="wrap">
    <row align="center" gap={1}><box background="#cee9d0" size="10px" radius="full"/><text size="xs">T: Take</text></row>
    <row align="center" gap={1}><box background="#f4b568" size="10px" radius="full"/><text size="xs">J: jefe</text></row>
    <row align="center" gap={1}><box background="#aed8ee" size="10px" radius="full"/><text size="xs">P: PARTY</text></row>
  </row>
  <caption>Las posiciones son aproximadas según la información visual disponible; los interiores y algunos accesos permanecen desconocidos.</caption>
</box>

### ¡Tres accesos, tres peligros!

<box gap={3}>
  <row align="start" gap={3}>
    <box background="surface-secondary" radius="lg" padding={2}>
      <icon name="trees" size="xl"/>
    </box>
    <box flex="1" gap={1}>
      **Ruta A — Copas de los árboles**

      Take puede desplazarse por ramas gruesas hacia la parte posterior del edificio central. Hay huecos entre árboles que exigen Salto Impulsado o correcciones eólicas.

      <badge color="success">Sin trampas visibles en las ramas examinadas</badge>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <box background="surface-secondary" radius="lg" padding={2}>
      <icon name="waves" size="xl"/>
    </box>
    <box flex="1" gap={1}>
      **Ruta B — Arroyo y raíces**

      El cauce ofrece cobertura baja y terreno húmedo que Ana podría aprovechar. Pero Observe detecta una zona de tierra artificialmente removida junto al paso estrecho.

      <badge color="warning">Posible trampa de foso</badge>
    </box>
  </row>
  <divider color="subtle"/>
  <row align="start" gap={3}>
    <box background="surface-secondary" radius="lg" padding={2}>
      <icon name="route" size="xl"/>
    </box>
    <box flex="1" gap={1}>
      **Ruta C — Sendero de suministros**

      Conecta los cobertizos con la parte posterior del patio. Es transitable, pero está cruzado por un cordel unido a piezas metálicas.

      <badge color="warning">Alarma mecánica confirmada</badge>
    </box>
  </row>
</box>

**Take (pensando):** *Papi, entonces la ruta por los árboles es la mejor para mí, pero mis compañeros no podrían recorrerla con la misma facilidad.*

**THE GAMER:** *«Correcto. La ruta del arroyo podría servir a la PARTY después de examinar el posible foso. La ruta de suministros requiere neutralizar la alarma».*

---

## 16:13 — ¡Una cuarta trampa!

Take estudia el área situada detrás de la barricada oriental.

Entre las raíces observa una pequeña estaca inclinada.

Al principio parece madera abandonada.

Pero un hilo fino conecta la estaca con una rama flexionada.

*¡TIN!*

**THE GAMER:** *«Mecanismo tensado detectado. Posible trampa de impacto por liberación de rama».*

**Take:** *¡Vaya! ¡Estos goblins han preparado bien el terreno!*

<box border radius="lg" padding={3} gap={2}>
  **TRAMPAS Y PELIGROS IDENTIFICADOS**

  | Ubicación | Mecanismo | Confirmación |
  |---|---|---|
  | Acceso central | Campanillas con cordel | Confirmada |
  | Sendero de suministros | Alarma secundaria | Confirmada |
  | Paso del arroyo | Posible foso | Pendiente |
  | Barricada oriental | Rama tensada | Probable |
  | Ruta elevada | Sin trampas detectadas | Parcial |

  **Observe VI:** cuatro peligros localizados o sospechados. No se considera que el campamento esté completamente libre de trampas.
</box>

**Take:** *Papi, registra todo para que pueda enseñárselo después al equipo.*

**THE GAMER:** *«Información archivada en el registro táctico de la PARTY. No transmitida todavía: la mensajería está inactiva».*

---

## 16:14 — ¡¡¡DIVIDE Y VENCERÁS: FASE II!!!

El jefe goblin termina de revisar el brazal.

Observa el sendero occidental.

Su patrullero no ha regresado.

El veterano llama a dos subordinados.

Uno se aproxima desde la zona de suministros.

El otro abandona temporalmente la barricada central.

Take los observa con atención.

**Take (pensando):** *Papi, ese es el relevo que estábamos esperando.*

**THE GAMER:** *«Dos subordinados están modificando sus posiciones. La cobertura del patio disminuye temporalmente».*

Take sigue al primero con la mirada.

El goblin recoge su arma y camina hacia el acceso occidental.

El segundo permanece junto al jefe, aparentemente esperando instrucciones.

**Take:** *¡Perfecto! Si el primero sale, nuestros compañeros podrían interceptarlo. Después quedaría el guardia del patio.*

**THE GAMER:** *«Es una oportunidad posible. Pero la desaparición de otra patrulla podría hacer que el veterano suspenda los relevos y active medidas especiales».*

Take observa el brazal.

Las runas permanecen apagadas.

Todavía.

### ¡Análisis de separación!

<box border radius="xl" padding={3} gap={3}>
  **PLAN TÁCTICO — FASE II**

  | Objetivo | Posición | Posibilidad |
  |---|---|---|
  | Guardia de suministros | Camino hacia acceso oeste | Separarlo del patio |
  | Guardia central | Cerca del jefe | Distraerlo o desplazarlo |
  | Veterano Nv. 29 | Frente al edificio central | Aislarlo de sus apoyos |
  | Brazal de Eco | Equipado por el veterano | Riesgo de señal mágica |
  | PARTY | Cobertura exterior | Posible apoyo desde flanco |

  <divider/>
  **Ventaja buscada:** enfrentar al veterano sin varios guardias atacando simultáneamente.

  **Riesgo principal:** que el jefe descubra la desaparición de sus subordinados antes de que Take consiga aislarlo.

  **Condición de retirada:** si se activa el brazal, surge un número desconocido de refuerzos o la PARTY queda comprometida.
</box>

**Take (pensando):** *Papi, ¿y si en vez de esperar a que todos salgan, conseguimos atraer al jefe hacia un espacio más abierto?*

**THE GAMER:** *«Existe una pequeña explanada cerca del arroyo. Su lanza tendría espacio para operar, pero perdería parte de la protección que le proporcionan las barricadas. También podrían aprovecharla los enemigos que ataquen desde el bosque».*

**Take:** *¡Eso necesitaría coordinación con Gareth y los demás!*

**THE GAMER:** *«Así es».*

---

## 16:14:30 — ¡Una sorpresa en la observación!

El guardia de suministros comienza a caminar hacia el acceso occidental.

Pero el veterano lo detiene.

Levanta el brazo izquierdo.

El brazal emite un resplandor amarillo tenue.

*¡TIN!*

**THE GAMER:** *«¡Activación mágica detectada!»*

Take concentra su atención.

Las runas del brazal se iluminan sucesivamente.

El veterano señala hacia el sendero occidental.

El guardia responde levantando brevemente la mano.

Sobre el brazal aparece un pequeño símbolo.

**Take (pensando):** *¡¡¡PAPI, ESTÁ FUNCIONANDO!!!*

### ¡Tasación V: efecto confirmado!

<box border radius="xl" padding={3} gap={2}>
  <row justify="between" align="center">
    **BRAZAL DE ECO DEL CENTINELA**
    <badge color="warning">Activación observada</badge>
  </row>
  | Propiedad | Información |
  |---|---|
  | Técnica | Eco de Alerta I |
  | Activación | Gesto y pulso de maná |
  | Señal emitida | Confirmada |
  | Receptor | No identificado |
  | Alcance máximo | Desconocido |
  | Riesgo | Comunicación mágica de alerta |

  <text color="secondary" size="sm">La activación confirma que puede emitir una señal. No demuestra que todos los goblins la reciban ni que el brazal permita localizar a la PARTY.</text>
</box>

**Take:** *¡Maldita sea! ¡No solo tienen cuernos y trampas! ¡También tienen magia de comunicación!*

**THE GAMER:** *«Eso aumenta el riesgo de aislar guardias sin comprobar primero cómo funciona su sistema de avisos».*

Take mira hacia la ruta donde está escondido su equipo.

No puede contactar con ellos mientras el chat permanezca inactivo.

Y un goblin acaba de recibir instrucciones junto al acceso occidental.

---

## 16:15 — ¡Registro de progreso!

*¡TIN!*

El Sistema reconoce los hallazgos nuevos: el mecanismo mágico del brazal, la ruta elevada y la identificación de nuevos peligros.

<box border radius="lg" padding={3} gap={3}>
  **EXP DE EXPLORACIÓN**

  | Actividad | EXP |
  |---|---:|
  | Identificación funcional del brazal | +9 |
  | Reconocimiento de accesos alternativos | +9 |
  | Localización de peligros ocultos | +6 |
  | **Total** | **+24** |

  <row justify="between">
    **EXP anterior**
    **4.573/4.700**
  </row>
  <row justify="between">
    **EXP actual**
    **4.597/4.700**
  </row>
  <row justify="between">
    **Faltan para Nv. 38**
    **103 EXP**
  </row>

  <caption>Experiencia otorgada una sola vez por los nuevos descubrimientos. No se repiten recompensas por observar nuevamente al mismo jefe.</caption>
</box>

---

## Estado de la operación — 16:15

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {n:"EXP",v:"4.597/4.700"},
      {n:"HP último confirmado",v:"521/521"},
      {n:"Puntos libres",v:"2"},
      {n:"Disolución I",v:"66 %"},
      {n:"Chat PARTY I",v:"Inactivo"},
      {n:"Posición",v:"Árbol elevado"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **Enemigos y entorno**

  | Elemento | Estado |
  |---|---|
  | Veterano goblin Nv. 29 | Activo, cerca del edificio |
  | Guardia del patio | Protegiendo al veterano |
  | Guardia de suministros | Recibiendo instrucciones |
  | Brazal de Eco | Activado una vez |
  | Ruta elevada | Reconocida parcialmente |
  | Paso del arroyo | Posible foso |
  | Alarmas del campamento | Varias identificadas |

  **PARTY:** Gareth Nv. 18 · Megan Nv. 16 · Rhys Nv. 15 · Ana Nv. 13. Última posición confirmada: refugio rocoso exterior.

  <caption>Take continúa oculto. No se han iniciado nuevos combates, ni gastado MP ofensivo, ni obtenido botín adicional. Su saldo exacto de MP sigue pendiente de conciliación.</caption>
</box>

## ¡La siguiente decisión!

<box gap={2}>
  {#each [
    {n:"1",t:"¡REACTIVAR EL CHAT DE PARTY!",d:"Gastar 3 MP para informar sobre el brazal mágico, el relevo y las trampas antes de que los compañeros actúen."},
    {n:"2",t:"¡SEGUIR AL GUARDIA DE SUMINISTROS!",d:"Observar si realmente se separa del campamento y si lleva algún dispositivo de alerta. Mantener la posición elevada."},
    {n:"3",t:"¡SÚPER SALTO AL TEJADO POSTERIOR!",d:"Aproximarse al edificio central mediante la ruta elevada. QTE de movilidad y sigilo, con riesgo de detección."},
    {n:"4",t:"¡ANALIZAR EL BRAZAL Y SU RECEPTOR!",d:"Mantener Observe VI y Tasación V para averiguar qué recibió la señal y cómo impedir que el jefe alerte a sus refuerzos."},
    {n:"5",t:"¡FASE II — EMBOSCADA COOPERATIVA!",d:"Restablecer la comunicación, transmitir los riesgos y preparar una separación simultánea de guardias. Detener la acción ante el QTE decisivo, sin atacar todavía al jefe."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:15. Take sigue oculto en el árbol. Jefe Nv. 29 con Brazal de Eco, chat PARTY inactivo, EXP 4.597/4.700. Mantener Divide y Vencerás, QTE, participación real y continuidad.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, ya conoces parte de las técnicas del jefe, has identificado rutas alternativas y descubierto un brazal capaz de emitir señales mágicas. La segunda fase de Divide y Vencerás es viable, pero habrá que neutralizar su comunicación antes de asegurar que los guardias queden verdaderamente aislados».*

**Hora detenida: 16:15 del 17 de Solalto, Año 1.**

---

**User:**

1  y 4

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 293 · La red de señales del Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:15 · Campamento goblin</badge>
  <badge color="warning">Reconocimiento encubierto</badge>
</row>

## 16:15 — ¡Papi, restablezcamos las comunicaciones!

Take sigue oculto entre las ramas, con el edificio central a la vista.

Abajo, el veterano goblin de nivel 29 acaba de utilizar su extraño brazal mágico. Uno de sus subordinados aguarda junto al acceso occidental.

**Take (pensando):** *Papi, reactiva Mensajería de PARTY I. Tengo que advertirles del brazal. Después quiero descubrir quién recibe sus señales.*

**THE GAMER:** *«Entendido. Activación: 3 MP. Duración: diez minutos».*

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **MENSAJERÍA DE PARTY I**
    <badge color="success">Conectada</badge>
  </row>
  | Parámetro | Registro |
  |---|---|
  | Integrantes | 5/5 |
  | Alcance máximo | 100 m |
  | MP consumido | 3 |
  | Activación | 16:15 |
  | Expiración prevista | 16:25 |
  | HUD táctico compartido | Inactivo |

  <caption>El gasto de 3 MP queda anotado; el saldo total de Take continúa pendiente de conciliación.</caption>
</box>

Las cuatro conexiones responden.

<box border radius="xl" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Chicos, tenemos un problema nuevo. El jefe Nv. 29 lleva un brazal encantado capaz de emitir señales mágicas. Todavía no sabemos quién las recibe.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Entonces separar a los guardias no será suficiente si puede pedir refuerzos.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Quizá utiliza la magia para compensar la pérdida de sus vigilantes.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    ¿Su brazal está conectado con las alarmas que encontramos?
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Todavía no puedo confirmarlo. Voy a averiguarlo. ¡Nadie avance ni ataque hasta que sepamos cómo funciona!
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    Entendido. Seguiremos escondidos y vigilaremos el sendero.
  </box>
</box>

**Take (pensando):** *¡Bien! Ahora volvamos a Observe VI.*

---

## 16:16 — ¡Observe VI + Tasación V: rastrear el eco!

Take dirige su atención al brazal.

En su superficie permanecen unas marcas muy débiles, apenas perceptibles después de la activación anterior.

**Take:** *Papi, quiero estudiar el recorrido del maná. ¿Hay alguna manera de detectar hacia dónde se transmite la señal?*

**THE GAMER:** *«Observe VI puede reconocer fluctuaciones visibles. Tasación V permite comparar las runas con mecanismos ya identificados. Pero no puede seguir automáticamente una transmisión fuera de tu campo de percepción».*

**Take:** *Perfecto. Entonces revisemos las estructuras que puedo ver.*

Take inspecciona primero la barricada occidental.

Nada.

Después, el tejado del edificio central.

Una pequeña placa metálica sobresale de una viga.

Sus grabados parecen similares a los del brazal.

*¡TIN!*

**THE GAMER:** *«Posible componente compatible detectado».*

Take concentra la mirada.

<box border radius="lg" padding={3} gap={2}>
  **TASACIÓN V — OBJETO SOSPECHOSO**

  | Propiedad | Lectura |
  |---|---|
  | Objeto | Placa rúnica de resonancia |
  | Ubicación | Viga exterior del edificio central |
  | Material | Hierro con grabados conductores |
  | Compatibilidad con brazal | Probable |
  | Estado | Operativo |
  | Función exacta | Pendiente de confirmar |

  **Hipótesis:** receptor o repetidor de señales mágicas.

  <text color="secondary" size="sm">La similitud de las inscripciones no demuestra todavía que ambos objetos estén conectados.</text>
</box>

**Take (pensando):** *¡Papi, creo que encontramos algo!*

Pero Take no se conforma con la semejanza.

Continúa observando.

---

## 16:16:40 — ¡El jefe activa nuevamente el brazal!

El veterano vuelve a mirar hacia el sendero occidental.

Su guardia todavía no ha partido.

El jefe golpea el suelo con la lanza.

Después coloca dos dedos sobre el brazal.

Las runas comienzan a iluminarse.

**THE GAMER:** *«¡Activación detectada! Ventana de observación disponible».*

### QTE — Seguimiento de resonancia

Take debe mantener la atención sobre el brazal sin perder de vista la placa.

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **OBSERVE VI + TASACIÓN V**
    <badge color="success">QTE A</badge>
  </row>
  <list marker="number" gap={1}>
    <list-item>Identificar el pulso inicial del brazal.</list-item>
    <list-item>Comparar las marcas rúnicas del objeto y la placa.</list-item>
    <list-item>Observar la reacción de ambos mecanismos.</list-item>
  </list>
</box>

*¡VMMM!*

Un resplandor amarillo recorre el brazal.

Una fracción de segundo después, la placa sobre la viga responde.

*¡TIN!*

Sus grabados se iluminan brevemente.

Take observa un segundo fenómeno.

Una de las runas del brazal vuelve a encenderse después de que la placa responde.

**Take (pensando):** *¡Papi! ¡La placa recibió la señal y el brazal registró una respuesta!*

**THE GAMER:** *«Confirmado: existe un vínculo funcional entre ambos componentes».*

El veterano baja el brazo.

La placa vuelve a apagarse.

---

## ¡Se ha identificado un receptor!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="radio-tower" color="success" size="xl"/>
    <title size="lg">Red de Eco del Centinela</title>
  </row>
  <badge color="success">Vínculo local confirmado</badge>

  | Componente | Función observada |
  |---|---|
  | Brazal del veterano | Emite un pulso mágico |
  | Placa rúnica central | Recibe el pulso |
  | Retorno al brazal | Señal de respuesta |
  | Otros receptores | Desconocidos |
  | Alcance máximo | Desconocido |
  | Capacidad de transmitir mensajes | No confirmada |

  <divider/>
  **Hallazgo importante**

  La placa funciona al menos como receptor con respuesta. Podría formar parte de una red mayor, pero todavía no se ha observado una segunda conexión.

  **Riesgo táctico:** neutralizar al portador no garantiza que la placa deje de funcionar. Del mismo modo, destruir la placa podría provocar que el brazal deje de recibir respuesta y que el jefe advierta la avería.
</box>

**Take (pensando):** *¡Interesante! Entonces destruir el brazal a lo bruto podría ser un error.*

**THE GAMER:** *«Correcto. También desconoces si el dispositivo almacena señales o activa otra medida cuando pierde conexión».*

**Take:** *¡Entonces hay que comprenderlo antes de tocarlo!*

---

## 16:17 — ¡La PARTY analiza el descubrimiento!

Take transmite el resultado mediante el chat.

<box border radius="xl" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Confirmado: el brazal del jefe se comunica con una placa rúnica instalada en el edificio central. La placa responde a sus señales.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Entonces quizá debamos impedir que utilice el brazal, sin destruirlo de inmediato.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    ¿Mi magia luminosa podría afectar las runas?
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Es posible, pero todavía no conocemos sus resistencias. No quiero que activemos una alarma accidental.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    Si conseguimos acercarnos, puedo intentar inmovilizar su brazo. Ya lo hice con los portadores de alarmas.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Yo podría impedirle usar la lanza mientras Ana controla el brazal. Pero primero necesitamos separarlo de sus guardias.
  </box>
</box>

Take sonríe.

**Take (pensando):** *¡Papi, están pensando como un verdadero equipo!*

**THE GAMER:** *«Han propuesto contramedidas distintas y compatibles. Ninguna está probada contra este brazal».*

**Take:** *Lo sé. ¡Pero esa será nuestra ventaja!*

---

## 16:17:30 — ¡El jefe cambia sus órdenes!

El veterano se aproxima al tablero.

Coloca una piedra sobre el sendero occidental.

Después retira otra marca que representaba el puesto exterior.

Take observa cómo el jefe estudia las rutas.

**THE GAMER:** *«El veterano parece haber reconocido que sus posiciones exteriores ya no operan normalmente».*

Dos subordinados reciben instrucciones.

Uno permanece junto al edificio central.

El otro comienza a avanzar hacia la barricada occidental, pero se detiene al recibir una nueva orden.

El jefe señala hacia el bosque.

**Take (pensando):** *Está desconfiando. Y ahora tiene una red de señales que podría complicar nuestra emboscada.*

**THE GAMER:** *«La ventaja de Divide y Vencerás sigue existiendo, pero el jefe está reduciendo la separación entre sus guardias».*

Take observa que la placa rúnica continúa instalada en un punto elevado y relativamente expuesto.

Desde el árbol puede verla.

Pero alcanzarla requeriría acercarse más.

---

## 16:18 — Evaluación del plan

<box border radius="xl" padding={3} gap={3}>
  **OPERACIÓN DIVIDE Y VENCERÁS — FASE II**

  | Elemento | Estado |
  |---|---|
  | Jefe goblin Nv. 29 | Activo y alerta |
  | Brazal de Eco del Centinela | Funcional |
  | Receptor del edificio central | Identificado |
  | Otros receptores | Sin confirmar |
  | Guardia central | Próximo al jefe |
  | Guardia occidental | Reorganizando posición |
  | Take | Oculto en el árbol |
  | Gareth, Megan, Rhys y Ana | Ocultos, en comunicación |

  <divider/>
  **Posibles contramedidas**

  | Acción | Ventaja | Riesgo |
  |---|---|---|
  | Inmovilizar el brazo del jefe | Impedir activación manual | Requiere acercarse |
  | Interferir la placa | Interrumpir vínculo local | Puede revelar la interferencia |
  | Aislar primero a los guardias | Reduce apoyo al jefe | Puede elevar la alerta |
  | Capturar el brazal intacto tras derrotarlo | Permite estudiar su funcionamiento | Exige vencer al portador |

  **Prioridad táctica:** mantener la sorpresa mientras se determina cómo aislar al veterano sin provocar una alerta general.
</box>

*¡TIN!*

**THE GAMER:** *«Estudio exitoso de un vínculo rúnico no documentado. El mecanismo local ha quedado registrado».*

<box border radius="lg" padding={3} gap={2}>
  **EXP DE INVESTIGACIÓN**

  | Concepto | EXP |
  |---|---:|
  | Identificar receptor y respuesta del brazal | +12 |
  | Repetir lectura del jefe | 0 |
  | Reactivar Mensajería | 0 |
  | **Total nuevo** | **+12** |

  <row justify="between">
    **EXP anterior**
    **4.597/4.700**
  </row>
  <row justify="between">
    **EXP actual**
    **4.609/4.700**
  </row>
  <row justify="between">
    **Faltan para Nv. 38**
    **91 EXP**
  </row>
</box>

---

## 16:18:20 — ¡Una advertencia de Gareth!

Mientras Take sigue examinando la placa, aparece un nuevo mensaje.

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Take, escuchamos movimiento cerca del sendero occidental. No han descubierto nuestra posición, pero parece que están revisando el puesto exterior.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Creo que el jefe está enviando a sus guardias a comprobar qué pasó.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    Estamos preparados para retirarnos o defendernos.
  </box>
</box>

Take mira hacia el sendero occidental.

Desde su rama distingue a un goblin que avanza lentamente entre los cobertizos, examinando la dirección del puesto destruido.

No puede asegurar si va directamente hacia sus compañeros.

El veterano permanece junto al edificio central, con la lanza y el brazal preparados.

**THE GAMER:** *«Take, ahora conoces una parte de su sistema mágico, pero el enemigo está investigando las desapariciones de sus patrullas. Conviene decidir cómo utilizar esta información».*

---

## Estado de partida — 16:18:20

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Rango D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {n:"EXP",v:"4.609/4.700"},
      {n:"HP último confirmado",v:"521/521"},
      {n:"Puntos libres",v:"2"},
      {n:"Sellos gacha",v:"16"},
      {n:"Disolución I",v:"66 %"},
      {n:"Chat PARTY I",v:"Activo"}
    ] as s}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{s.n}</text>
          <text weight="medium" tabularNums>{s.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  | Recurso | Estado |
  |---|---|
  | Mensajería PARTY I | Activa hasta 16:25 |
  | MP de esta reactivación | −3 |
  | Enlace Táctico I | Inactivo |
  | Bestiario Goblin | A |
  | Brazal enemigo | Comunicación local confirmada |
  | Posición de Take | Oculta y elevada |
  | PARTY | Oculta, bajo dirección de Gareth |

  <caption>Take no ha iniciado combate. No se han modificado los niveles ni las EXP de los compañeros. El saldo total de MP continúa pendiente de conciliación.</caption>
</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡CONTINUAR OBSERVANDO LA RED!",d:"Buscar otros receptores e investigar si el brazal puede emitir una alerta general, sin mover a Take del árbol."},
    {n:"2",t:"¡EMBOSCADA DE LA SEGUNDA PATRULLA!",d:"Dar a Gareth la orden de preparar una intercepción cooperativa, mientras Take vigila la reacción del jefe."},
    {n:"3",t:"¡APROXIMACIÓN AL RECEPTOR!",d:"Utilizar Salto Impulsado e Impulso eólico para acercarse a la placa rúnica sin tocarla. Requiere QTE de sigilo."},
    {n:"4",t:"¡REAGRUPAR Y COMPARTIR EL PLAN!",d:"Regresar con la PARTY, explicar las trampas y la red mágica, y preparar técnicas específicas contra el jefe."},
    {n:"5",t:"¡DIVIDE Y VENCERÁS — FASE II COMPLETA!",d:"Coordinar por chat la vigilancia del patrullero, estudiar un posible aislamiento del jefe y preparar la neutralización del brazal. Detenerse antes del QTE de combate."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:18:20. Take oculto en árbol, jefe goblin Nv.29, brazal con receptor local confirmado, chat PARTY activo. Respetar HP/MP, EXP propia, QTE y Dragon Mode moderado.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, ya no estáis investigando a ciegas: el brazal se comunica con una placa del edificio central. Ahora el desafío será utilizar ese conocimiento sin provocar la alerta que precisamente queréis evitar».*

**Hora detenida: 16:18:20 del 17 de Solalto, Año 1.**

---

**User:**

1 2 3 combinados

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 294 · Operación Silencio: el eco del comandante</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:18:20 · Fresno Oscuro</badge>
  <badge color="warning">Operación simultánea</badge>
</row>

## 16:18:20 — Tres acciones, una estrategia

Take permanece agachado sobre la rama del árbol. A pocos metros, el edificio central del campamento goblin conserva una placa rúnica conectada al brazal del comandante de nivel 29.

**Take (pensando):** *Papi, vamos a combinar las tres opciones. Primero quiero estudiar la red de señales, después ordenar a mis compañeros que embosquen al segundo patrullero. Mientras ellos combaten, utilizaré Súper Salto e Impulso Eólico para acercarme al receptor.*

**THE GAMER:** *«Entendido. Tres acciones coordinadas, pero independientes. Tu intervención en la estructura central no debe comprometer la emboscada exterior».*

**Take:** *Y si algo sale mal, avisamos a todos por el chat.*

---

## 16:18:35 — ¡Observe VI: ¿existen más receptores?

Take mantiene la mirada sobre la placa del edificio.

La activación anterior ha dejado un tenue residuo mágico entre sus grabados.

**Take:** *Observe VI. Quiero averiguar si el receptor principal está conectado con otros mecanismos.*

*¡TIN!*

El sistema resalta tres conjuntos de runas.

Dos de ellos pertenecen a la placa que ya había identificado.

El tercero está conectado a una fina tira metálica que desciende por la viga.

Take sigue su trayectoria visual hasta un pequeño cilindro instalado bajo el alero.

**Take:** *¡Papi! ¡Eso no lo habíamos visto!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scan-eye" color="success" size="lg"/>
    **OBSERVE VI + TASACIÓN V**
  </row>
  **Red de Eco del Centinela**

  | Elemento | Función identificada |
  |---|---|
  | Brazal del comandante | Emisor |
  | Placa rúnica central | Receptor con respuesta |
  | Conductor metálico | Transmite energía dentro de la instalación |
  | Cilindro bajo el alero | Posible amplificador o señalizador |
  | Otros receptores externos | No confirmados |

  <divider/>
  **Nuevo hallazgo:** la placa no parece funcionar aisladamente. Alimenta otro componente instalado en el edificio.

  <text color="secondary" size="sm">Todavía no se ha observado qué hace el cilindro. No puede asegurarse que sea una alarma general ni que comunique con otros asentamientos.</text>
</box>

**Take (pensando):** *Entonces, aunque inutilizara la placa, podría haber otro mecanismo asociado.*

**THE GAMER:** *«Correcto. Y si el comandante advierte una pérdida de respuesta, podría investigar la instalación».*

Take decide no tocar nada todavía.

---

## 16:19 — ¡Orden para la PARTY!

<box border radius="lg" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT DE PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Gareth, tienen autorización para interceptar al segundo patrullero. Los cuatro deben trabajar juntos. Eviten que se retire o active una alarma. Yo investigaré el receptor del edificio central.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Entendido. Esta vez emplearemos el terreno a nuestro favor.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Prepararé una corriente lateral para impedir su retirada.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Yo atacaré cuando Gareth lo tenga ocupado.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡Yo vigilaré sus manos y el equipo de señales!
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Excelente. Recuerden: si aparecen más enemigos, se retiran. No necesitan demostrar nada arriesgándose.
  </box>
</box>

**THE GAMER:** *«El mando de la emboscada queda delegado en Gareth. Los compañeros conservarán su iniciativa».*

---

## 16:19:15 — ¡La segunda emboscada!

El nuevo guardia goblin se aproxima al sendero occidental.

Camina con su arma preparada.

A diferencia del patrullero anterior, inspecciona los árboles con mayor atención.

**Megan (por chat):** *Está desconfiando. No podremos sorprenderlo exactamente igual.*

**Gareth:** *Entonces cambiaremos la secuencia. Rhys, presiónalo primero. Yo cerraré su escape.*

El goblin atraviesa una zona de raíces.

Rhys apunta desde la cobertura.

**Rhys:** ¡Proyectil Luminoso!

*¡FIIISH!*

El disparo alcanza el suelo junto al goblin, que retrocede instintivamente.

**QTE inicial: B — Presión exitosa, impacto fallido.**

El enemigo levanta la lanza y busca al atacante.

Gareth sale de su escondite.

*¡CLANG!*

Ambas armas chocan.

El goblin consigue resistir el primer empuje.

**Gareth:** ¡Megan, ahora!

**Megan:** ¡Ráfaga lateral!

El viento desplaza el extremo de la lanza enemiga.

Ana aprovecha la apertura.

**Ana:** ¡Corriente Acuática!

El agua golpea la muñeca del goblin.

Su arma se inclina.

**Rhys:** ¡Tengo la línea!

Un segundo proyectil luminoso alcanza el costado del enemigo.

Gareth avanza y ejecuta un golpe con el escudo.

El goblin cae de rodillas.

Todavía intenta reincorporarse, pero Gareth lo derrota con un último ataque.

El grupo recupera inmediatamente la cobertura.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **QTE — SEGUNDA EMBOSCADA**
    <badge color="success">Éxito A</badge>
  </row>
  | Aventurero | Contribución |
  |---|---|
  | Gareth | Intercepción y ataque decisivo |
  | Megan | Desvío de la lanza |
  | Rhys | Presión y proyectil de impacto |
  | Ana | Interrupción de la mano armada |

  <divider/>
  | Resultado | Estado |
  |---|---|
  | Segundo patrullero | Derrotado |
  | Heridos de la PARTY | Ninguno visible |
  | Alarma activada | No |
  | Ruido generado | Choque metálico breve |
  | Botín | Pendiente de inspección |
  | Riesgo de nuevos refuerzos | Vigente |

  <caption>La primera descarga de Rhys falló. El equipo corrigió la situación sin depender de Take. El enfrentamiento tuvo consumo real de MP, pendiente de conciliación individual.</caption>
</box>

### ¡Experiencia de los cuatro!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **EXP INDIVIDUAL — SEGUNDO PATRULLERO**

  | Aventurero | EXP propia | Bono PARTY | Total |
  |---|---:|---:|---:|
  | Gareth | +55 | 0 | **+55** |
  | Megan | +50 | 0 | **+50** |
  | Rhys | +60 | 0 | **+60** |
  | Ana | +55 | 0 | **+55** |
  | Take | 0 | — | **0** |

  <divider/>
  **Ganancias acumuladas desde los cortes individuales**

  | Compañero | Acumulado anterior | Nuevo acumulado |
  |---|---:|---:|
  | Gareth · Nv. 18 | +960 | **+1.015** |
  | Megan · Nv. 16 | +994 | **+1.044** |
  | Rhys · Nv. 15 | +1.048 | **+1.108** |
  | Ana · Nv. 13 | +981 | **+1.036** |

  <caption>Take permanece fuera del radio de 30 m de Gamer's Party Growth I. No se añade el bono del 40 %. Los acumulados no sustituyen el saldo absoluto de cada nivel.</caption>
</box>

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Segundo patrullero derrotado. Seguimos sin heridas. Mantendremos la cobertura.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Fallé mi primer disparo, pero el segundo acertó. Gareth corrigió el plan.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¡Excelente! Eso es exactamente lo que quiero: que puedan adaptarse cuando algo falle.
  </box>
</box>

---

## 16:20 — ¡Súper Salto hacia el receptor!

Take estudia el espacio que separa su árbol del edificio central.

No necesita aterrizar en el centro del tejado.

Una viga exterior, situada junto a la placa rúnica, ofrece un punto de apoyo más discreto.

**Take (pensando):** *Papi, utilizaré Salto Impulsado I y una corrección eólica. Quiero llegar a la viga, mantenerme fuera de la vista del jefe y examinar el receptor de cerca.*

**THE GAMER:** *«Trayectoria posible. La distancia exige una aceleración inicial y una corrección de trayectoria. Riesgo de ruido al aterrizar».*

Take examina primero la madera.

**Observe VI:** no se detecta un cordel sobre la viga examinada, aunque parte de su superficie está oculta desde este ángulo.

**Take:** *Es suficiente para intentarlo.*

### QTE — Salto Impulsado I

Take flexiona las piernas.

El maná se concentra brevemente en sus músculos.

*¡TUM!*

Se impulsa desde el árbol.

El tronco se aleja rápidamente bajo sus pies.

Take alcanza la altura del tejado.

Extiende una mano.

**Take:** *¡Impulso eólico!*

*¡FUUUSH!*

Una corriente lateral reduce su velocidad y corrige la trayectoria.

Sus botas alcanzan la viga.

*¡TAC!*

La madera cruje.

*¡CRRRK!*

¡Una pequeña astilla se rompe!

Take se agacha inmediatamente.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — MOVILIDAD Y SIGILO**
    <badge color="warning">Éxito B</badge>
  </row>
  | Componente | Resultado |
  |---|---|
  | Salto Impulsado I | Exitoso |
  | Corrección eólica | Exitosa |
  | Aterrizaje | Viga alcanzada |
  | Ruido | Crujido audible a corta distancia |
  | Trampa activada | No |
  | Detección directa | No confirmada |
  | MP | Gasto registrado, saldo por conciliar |

  **Consecuencia:** Take ha alcanzado la estructura, pero un enemigo cercano podría investigar el ruido.
</box>

**Take (pensando):** *¡Uf! ¡Eso estuvo cerca!*

Abajo, el goblin que custodia el patio levanta la cabeza.

Mira hacia el tejado.

**Goblin:** ¿Grakh?

Take no se mueve.

El guardia camina unos pasos.

Vuelve a observar las ramas.

Después dirige la mirada hacia la estructura.

**THE GAMER:** *«Atención enemiga elevada. No se confirma identificación de Take».*

---

## 16:20:35 — ¡Frente a la placa rúnica!

Take se encuentra ahora lo bastante cerca del receptor para examinar sus grabados con detalle.

No lo toca.

Activa Observe VI y Tasación V.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text size="xs" color="secondary">OBSERVE VI + TASACIÓN V</text>
      <title size="lg">Nódulo de Eco del Centinela</title>
    </box>
    <badge color="warning">Equipo C+</badge>
  </row>
  | Propiedad | Lectura |
  |---|---|
  | Componente principal | Placa receptora |
  | Componente secundario | Cilindro resonante |
  | Alimentación | Circuito rúnico integrado |
  | Estado | Operativo |
  | Efecto confirmado | Recibir y responder a señales |
  | Función del cilindro | Amplificación probable |
  | Alerta por manipulación | No determinada |
  | Compatibilidad | Brazal de Eco del Centinela |

  <divider/>
  **Detalle adicional**

  Observe identifica una unión rúnica estrecha entre la placa y el cilindro.

  La unión presenta una oscilación periódica de maná.

  **Posible vulnerabilidad:** la conexión entre ambos componentes podría ser susceptible a una interferencia precisa.

  <text size="sm" color="secondary">Es una hipótesis técnica. No se ha probado ninguna interferencia y no se garantiza que el sistema permanezca silencioso si se altera.</text>
</box>

**Take (pensando):** *¡Papi, ese cilindro es parte del mecanismo!*

**THE GAMER:** *«La inspección cercana confirma que ambos componentes están integrados. La placa recibe y el cilindro parece reforzar o reproducir la señal».*

**Take:** *¿Puedo desconectarlo con Encantamiento IV?*

**THE GAMER:** *«Tu experiencia podría ayudarte a estudiar el circuito, pero alterar un objeto activo sin conocer su respuesta ante fallos es arriesgado. Una desconexión podría ser interpretada como una alarma».*

Take observa la unión.

Después mira hacia el patio.

El comandante de nivel 29 continúa junto al tablero.

Todavía no ha utilizado el brazal otra vez.

---

## 16:21 — ¡Problema! El guardia se aproxima

Abajo se oye el sonido de pasos.

*¡TAC! ¡TAC!*

El guardia que había mirado hacia el tejado se acerca a una pequeña escalerilla lateral.

Coloca una mano sobre el primer peldaño.

**THE GAMER:** *«Advertencia: movimiento hacia tu posición».*

Take se agacha detrás de la viga.

A su izquierda se encuentra la placa.

A su derecha, un tramo de tejado inclinado.

Detrás, el vacío entre el edificio y los árboles.

El guardia comienza a subir.

Y en el patio, el jefe veterano vuelve a levantar su brazo izquierdo.

Las runas del brazal producen un tenue resplandor.

**Take (pensando):** *¡Papi! ¡Ahora sí tenemos un problema! ¡Uno viene a revisar el techo y el comandante está por utilizar el brazal!*

**THE GAMER:** *«Dos eventos simultáneos. No se ha iniciado el combate. Debes decidir si mantener la ocultación, retirarte o intentar intervenir sobre el mecanismo».*

---

## Registro de partida — 16:21:05

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    <box gap={1}>
      <text size="xs" color="secondary">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 37</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {k:"EXP",v:"4.609/4.700"},
      {k:"Para Nv. 38",v:"91 EXP"},
      {k:"HP último confirmado",v:"521/521"},
      {k:"Puntos libres",v:"2"},
      {k:"Disolución I",v:"66 %"},
      {k:"Chat PARTY",v:"Activo"}
    ] as x}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{x.k}</text>
          <text weight="medium" tabularNums>{x.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **Posiciones actuales**

  | Participante | Ubicación |
  |---|---|
  | Take | Viga exterior del edificio central |
  | Gareth · Nv. 18 | Cobertura occidental |
  | Megan · Nv. 16 | Cobertura occidental |
  | Rhys · Nv. 15 | Cobertura occidental |
  | Ana · Nv. 13 | Cobertura occidental |
  | Jefe goblin · Nv. 29 | Patio central |
  | Guardia central | Subiendo hacia Take |

  **Resultados consolidados:** segundo patrullero derrotado; EXP propia abonada a los cuatro compañeros; botín sin recoger; comunicación con la PARTY activa. Take no recibe EXP de esa baja.

  <caption>El nuevo reconocimiento cercano todavía no ha generado recompensa de EXP. Los costes de movilidad se registran sin fabricar un saldo de MP actual.</caption>
</box>

## ¡QTE — El guardia y el brazal!

<box gap={2}>
  {#each [
    {n:"1",t:"¡OCULTACIÓN TOTAL!",d:"Take permanece inmóvil detrás de la viga, estudia la activación del brazal y deja que el guardia suba. Riesgo de ser descubierto a corta distancia."},
    {n:"2",t:"¡INMOVILIZAR AL GUARDIA!",d:"Intentar sorprenderlo al alcanzar la parte superior de la escalerilla, evitando hacer ruido que alerte al jefe."},
    {n:"3",t:"¡ENCANTAMIENTO IV: INTERFERENCIA!",d:"Intentar interferir la unión entre placa y cilindro durante la activación del brazal. Riesgo de disparar una respuesta desconocida."},
    {n:"4",t:"¡SALTO IMPULSADO: RETIRADA!",d:"Abandonar la estructura y regresar hacia los árboles antes de que el guardia alcance el tejado."},
    {n:"5",t:"¡COMBO DE SIGILO Y ANÁLISIS!",d:"Buscar cobertura ante el guardia mientras Observe VI estudia la activación. No tocar el circuito; intervenir solo si el guardia descubre a Take."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:21:05. Take está en la viga del edificio central; un guardia sube la escalerilla y el jefe Nv.29 está activando el brazal. Mantener QTE, comunicación PARTY, Dragon Mode moderado y continuidad de EXP y MP.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, la segunda emboscada de tus compañeros ha tenido éxito y has alcanzado el receptor sin activar ninguna trampa. Pero el guardia está investigando el tejado y el comandante vuelve a emitir una señal. Tu siguiente decisión puede determinar si conserváis la ventaja de Divide y Vencerás».*

**Hora detenida: 16:21:05 del 17 de Solalto, Año 1.**

---

**User:**

vamos a hjacer una eliminacion en sigilo, luego el cadaver lo lootearemos para no dejar rastro luego usaremos encantamiento IV para crear una interfenrica entre el cilindro si podemos hacer que se sobre calitente y queme el lugar seria genial... buscar opinion de los demas de la party

---

**Assistant:**

El guardia está subiendo hacia Take, así que resolveré primero el sigilo y la recuperación del botín. Después consultaré al equipo por el chat y probaré la interferencia rúnica, teniendo en cuenta el riesgo de alertar al jefe o extender un incendio al bosque.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 295 · El incendio del Fresno Oscuro</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:21:05 · Edificio central</badge>
  <badge color="warning">Sigilo + Encantamiento IV</badge>
</row>

## 16:21:05 — ¡Primero, eliminemos al centinela!

Take permanece agachado sobre la viga exterior del edificio central.

Debajo de él, un goblin está subiendo por la escalerilla. En el patio, el comandante de nivel 29 mantiene el brazo levantado, preparándose para activar su brazal mágico.

**Take (pensando):** *Papi, eliminaremos al guardia en silencio. Después recogeremos su equipo y usaremos Botín por Disolución para no dejar el cuerpo aquí.*

**THE GAMER:** *«Entendido. Eliminar al guardia no impedirá que el comandante advierta posteriormente su desaparición».*

**Take:** *Lo sé. ¡Pero al menos no encontrará un cadáver sobre el tejado!*

Take coloca una mano sobre el asta de su lanza.

Activa **Paso Silente I**, la habilidad de su chaleco B+.

El goblin alcanza el último peldaño.

Asoma la cabeza.

No llega a ver a Take.

Una breve estela de maná recorre la punta de la lanza.

*¡SHIK!*

Take ejecuta una estocada precisa desde las sombras.

El guardia cae antes de poder alertar al campamento.

Take lo sujeta para impedir que golpee la escalerilla.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — ELIMINACIÓN SIGILOSA**
    <badge color="success">Éxito S</badge>
  </row>
  | Parámetro | Resultado |
  |---|---|
  | Enemigo | Guardia central E |
  | Ataque | Estocada de lanza |
  | Paso Silente I | Utilizado |
  | Detección previa | No |
  | Grito de alarma | Evitado |
  | Guardia | Derrotado |
  | Posición de Take | No descubierta |

  **EXP de Take:** +70, ya con las bonificaciones de crecimiento aplicables.

  <text color="secondary" size="sm">El ataque fue silencioso, pero quedan señales menores del enfrentamiento y la ausencia del guardia podría investigarse.</text>
</box>

**Take (pensando):** *¡Perfecto! ¡Ahora looteamos!*

---

## 16:21:30 — ¡INVENTORY IV + Botín por Disolución!

Take traslada el cuerpo hasta la zona más oscura del tejado y utiliza Observe VI para revisar sus pertenencias.

<box border radius="lg" padding={3} gap={2}>
  **BOTÍN DEL GUARDIA CENTRAL**

  | Objeto | Cantidad | Calidad |
  |---|---:|---|
  | Lanza corta goblin | 1 | Común |
  | Cuchillo de hierro | 1 | Bajo |
  | Bolsa de cuero | 1 | Común |
  | Monedas de cobre | 3 | Moneda |
  | Ficha de guardia de madera | 1 | Objeto de interés |

  **Destino:** INVENTORY IV.

  <caption>Este botín pertenece exclusivamente al guardia del tejado; no se vuelve a recoger el de patrulleros anteriores.</caption>
</box>

Take examina la ficha de madera.

Contiene una marca similar a las señales utilizadas en el tablero de rutas.

**Take:** *Papi, guárdala. Podría servirnos para investigar su organización.*

Después extiende la mano hacia los restos del goblin.

**Take:** *¡Botín por Disolución!*

*¡FSSSH!*

La energía azulada envuelve el cuerpo.

Por un momento oscila, pero Take consigue estabilizar el proceso.

*¡TIN!*

<row align="center" gap={2}>
  <badge color="success">Conversión exitosa</badge>
  **Fragmento de Esencia Goblin C ×1**
</row>

<box border radius="lg" padding={3} gap={2}>
  **PROGRESO DE DISOLUCIÓN**

  <row justify="between">
    **Botín por Disolución I**
    **66 % → 68 %**
  </row>
  <box background="surface-tertiary" height="8px" radius="full" clip>
    <box background="#6696c6" height="100%" width="68%" radius="full"/>
  </box>

  | Registro | Resultado |
  |---|---|
  | Cuerpo procesado | 1 |
  | Esencia Goblin C nueva | +1 |
  | Esencias de esta jornada | 4 |
  | EXP adicional por Disolución | 0 |
</box>

El cuerpo desaparece.

Take comprueba la superficie de la viga y retira los objetos que podrían llamar la atención de otro guardia.

**THE GAMER:** *«El cuerpo y su equipo han sido retirados. Quedan marcas menores en la madera. No puede garantizarse ausencia absoluta de rastros».*

**Take:** *¡Suficiente! ¡Ahora viene lo interesante!*

---

## 16:22 — ¡Encantamiento IV contra el receptor mágico!

Take observa la placa y el cilindro rúnico.

Ambos están conectados mediante una unión encantada.

El comandante continúa usando el brazal para comprobar el funcionamiento del sistema.

**Take (pensando):** *Papi, quiero introducir una interferencia de maná que haga sobrecalentar el cilindro. Si conseguimos que el edificio comience a arder, podríamos obligar al jefe y sus guardias a abandonar sus posiciones.*

**THE GAMER:** *«La posibilidad existe, pero hay tres riesgos: que la red emita una señal de fallo, que el incendio se extienda al bosque y que tus compañeros queden atrapados entre enemigos que abandonen el edificio».*

**Take:** *Entonces consultaremos a todos antes de actuar.*

---

## 16:22:15 — ¡Consejo de guerra por chat!

<box border radius="xl" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Chicos, eliminé al guardia del tejado y recuperé su botín. Estoy junto al receptor mágico. Creo que puedo sobrecargarlo con Encantamiento IV y provocar un incendio en el edificio central. ¿Qué opinan?
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Podría sacar al jefe de sus defensas, pero no sabemos cómo reaccionarán los guardias. Si incendias la estructura, prepara primero tu retirada.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Me preocupa el bosque. Hay madera seca cerca del campamento. Un fuego descontrolado podría ser peor que los propios goblins. Puedo intentar desviar humo y chispas si se acercan a nosotros, pero no controlar un incendio entero.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Si el jefe sale, puedo presionar a sus guardias desde lejos. Aunque el fuego también hará que perdamos la sorpresa.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    Take, tengo una idea. Si el fuego comienza a extenderse hacia los árboles, puedo utilizar el agua del arroyo para contener una parte. Pero no estoy segura de poder apagar algo muy grande con mi maná actual.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Entonces intentaremos concentrar el efecto en la estructura, no en todo el bosque. Ustedes permanecerán ocultos, listos para retirarse si es necesario.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    De acuerdo. Te cubriremos, pero si se descontrola, abandonaremos la posición.
  </box>
</box>

**THE GAMER:** *«Opiniones recibidas. No todos consideran el incendio una opción segura, pero han establecido límites y una retirada. La decisión de intervenir corresponde a Take».*

Take examina nuevamente el cilindro.

**Take:** *Muy bien. ¡Vamos a intentarlo!*

---

## 16:22:50 — ¡¡¡ENCANTAMIENTO IV: INTERFERENCIA RESONANTE!!!

Take coloca una mano cerca de la placa.

No intenta arrancarla.

En cambio, utiliza sus conocimientos de Encantamiento IV para reconocer el ritmo del circuito.

*¡TIN!*

**THE GAMER:** *«Secuencia de interferencia rúnica iniciada. No se está creando un encantamiento permanente».*

Take siente pequeñas oscilaciones de maná.

La placa responde.

El cilindro comienza a emitir un zumbido.

*¡VMMMM!*

**Take (pensando):** *Papi, la resonancia está aumentando.*

**THE GAMER:** *«Temperatura mágica en ascenso. El circuito está perdiendo estabilidad».*

Take mantiene la concentración.

### QTE — Control de interferencia

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **ENCANTAMIENTO IV**
    <badge color="warning">QTE A · Alto riesgo</badge>
  </row>
  | Etapa | Resultado |
  |---|---|
  | Reconocer el circuito | Éxito |
  | Introducir interferencia mágica | Éxito |
  | Concentrar el efecto en el cilindro | Éxito parcial |
  | Evitar la respuesta del sistema | No confirmado |
  | Mantener la integridad de la placa | Fallo parcial |

  <caption>La habilidad permite alterar el circuito, pero no ofrece control perfecto sobre todos sus efectos.</caption>
</box>

*¡CRRRK!*

Una fina grieta aparece sobre la placa.

El cilindro brilla con un color anaranjado.

De pronto...

*¡PSSSSHHH!*

¡UNA PEQUEÑA LLAMA APARECE JUNTO AL ALERO!

**Take (pensando):** *¡Papi, funcionó!*

**THE GAMER:** *«Sobrecarga conseguida. Combustión localizada iniciada. La propagación no está bajo control automático».*

El fuego comienza a consumir una parte de la madera próxima al cilindro.

Un hilo de humo asciende sobre el tejado.

Pero entonces ocurre algo inesperado.

---

## 16:23:05 — ¡¡¡EL BRAZAL RESPONDE!!!

En el patio, el comandante goblin levanta bruscamente la cabeza.

Su brazal emite tres destellos amarillos.

*¡TIN!*

**THE GAMER:** *«Alerta: señal de anomalía detectada».*

El veterano mira hacia el edificio.

Ve el humo.

Después golpea el suelo con la lanza.

*¡TOC! ¡TOC! ¡TOC!*

Los guardias cercanos cambian de posición.

Uno corre hacia la entrada del edificio.

Otro se aparta de la barricada y busca el origen del humo.

**Take (pensando):** *¡Maldición! ¡Ha detectado que algo ocurre!*

**THE GAMER:** *«El circuito local ha sufrido una sobrecarga, pero la respuesta del brazal indica que el comandante percibió una anomalía. No se confirma una alerta transmitida fuera del campamento».*

El fuego continúa creciendo sobre el alero.

No se ha extendido al bosque.

Todavía.

---

## 16:23:15 — ¡El jefe abandona su posición!

El veterano se aproxima al edificio central.

Da una orden a sus guardias.

Dos de ellos se desplazan hacia el humo.

Durante unos segundos, la barricada que protegía el patio queda parcialmente desatendida.

**Take (pensando):** *Papi... ¡lo estamos consiguiendo! ¡Está saliendo de su posición defensiva!*

**THE GAMER:** *«El comandante se ha separado de su posición habitual. Sin embargo, está alerta y armado. Todavía no está aislado».*

Take abre el chat de inmediato.

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¡Equipo! La interferencia funcionó. El cilindro se sobrecalentó y parte del alero está ardiendo. El jefe ha abandonado la barricada, pero está alerta.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Recibido. No entraremos todavía. Confirma tu ruta de salida.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Veo una pequeña columna de humo. El viento podría llevar las chispas hacia los árboles del este si el fuego aumenta.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡Take, aléjate del tejado! ¡Si necesitas agua, puedo preparar una contención desde el arroyo!
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Ya veo movimiento entre los cobertizos. Están corriendo hacia el edificio.
  </box>
</box>

---

## 16:23:20 — ¡¡¡LEVEL UP!!!

*¡TIIIIIN!*

Mientras Take vigila al comandante, su interfaz registra el resultado del experimento.

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="sparkles" color="success" size="2xl"/>
    <text weight="medium" color="secondary">THE GAMER</text>
    <title size="2xl">¡NIVEL 38!</title>
    <text color="secondary" size="sm">El Lancero Arcano continúa creciendo</text>
  </box>
  <divider/>
  **Experiencia recibida**

  | Actividad | EXP |
  |---|---:|
  | Guardia central derrotado | +70 |
  | Interferencia rúnica real | +30 |
  | **EXP obtenida** | **+100** |

  | Estado | EXP |
  |---|---:|
  | Antes | 4.609/4.700 |
  | Umbral alcanzado | 4.700 |
  | Excedente conservado | 9 |
  | **Nuevo nivel** | **38** |

  <divider/>
  **Recompensas de ascenso**

  | Atributo | Cambio |
  |---|---:|
  | HP máximo | +11 |
  | MP máximo | +11 |
  | Puntos libres | +2 |
  | HP y MP consumidos | No se restauran automáticamente |

  **Puntos libres disponibles:** 4.

  <caption>El nuevo requisito de EXP queda sujeto a la curva vigente del sistema. Los atributos base finales y saldos consumibles se verificarán en la próxima conciliación, sin asignar puntos automáticamente.</caption>
</box>

**Take (pensando):** *¡¡¡JAJAJA!!! ¡¡¡NIVEL TREINTA Y OCHO!!!*

**THE GAMER:** *«Felicidades, Take. Pero sigues sobre un edificio que está comenzando a arder».*

**Take:** *¡Cierto! ¡Primero terminemos esto!*

También aparece una notificación secundaria.

<row align="center" gap={2}>
  <badge color="success">Encantamiento IV</badge>
  **Progreso mínimo registrado: 19 % → 22 %**
</row>

---

## 16:23:25 — ¡Una oportunidad peligrosa!

El comandante goblin se aproxima al edificio.

Su brazal continúa emitiendo destellos intermitentes.

El fuego ha alcanzado una segunda tabla del alero, pero todavía está concentrado en la estructura.

Take escucha pasos debajo de su posición.

El jefe se detiene.

Mira hacia arriba.

**Goblin veterano:** ¡¡¡GRRAAAKH!!!

Dos guardias se separan de él.

Uno intenta subir por la escalerilla.

El otro se dirige hacia un recipiente de agua situado junto al edificio.

**THE GAMER:** *«Situación crítica. El comandante ha abandonado su defensa habitual, pero ha movilizado subordinados para investigar y contener el fuego».*

Take observa el patio.

Hay una apertura.

Sin embargo, si se queda demasiado tiempo, el fuego podría cerrar su salida.

---

## Estado actual — 16:23:25

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 38</title>
    </box>
    <badge color="success">Ascenso confirmado</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {k:"EXP nuevo nivel",v:"9"},
      {k:"Puntos libres",v:"4"},
      {k:"HP máximo",v:"532"},
      {k:"MP máximo",v:"447"},
      {k:"Encantamiento IV",v:"22 %"},
      {k:"Disolución I",v:"68 %"}
    ] as x}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{x.k}</text>
          <text weight="medium" tabularNums>{x.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **Situación del campamento**

  | Elemento | Estado |
  |---|---|
  | Jefe goblin Nv. 29 | Alerta, fuera de su posición habitual |
  | Guardia del tejado | Eliminado y disuelto |
  | Red de Eco | Sobrecarga local |
  | Placa rúnica | Dañada |
  | Cilindro resonante | Sobrecalentado |
  | Incendio | Activo en alero central |
  | Propagación al bosque | No observada |
  | PARTY | Oculta, chat activo |
  | Ruta de retirada de Take | Todavía viable |

  **Botín nuevo:** lanza corta, cuchillo, bolsa, tres cobres, ficha de guardia y una esencia Goblin C.

  <caption>La PARTY no recibe EXP por la eliminación individual de Take fuera del alcance de Gamer's Party Growth. No se ha declarado el incendio controlado ni la misión completada.</caption>
</box>

## ¡La siguiente decisión de Take!

<box gap={2}>
  {#each [
    {n:"1",t:"¡SALTO IMPULSADO: SALIR DEL TEJADO!",d:"Retirarse hacia los árboles antes de que el jefe o las llamas cierren la salida."},
    {n:"2",t:"¡DIVIDE Y VENCERÁS: EMBOSCADA AL JEFE!",d:"Aprovechar que abandonó la barricada, coordinar al equipo por chat y preparar un ataque. Resolver mediante QTE."},
    {n:"3",t:"¡OBSERVE VI: ANALIZAR LA RESPUESTA DEL BRAZAL!",d:"Estudiar qué señales está emitiendo y si existen nuevos receptores, asumiendo el riesgo de permanecer cerca del fuego."},
    {n:"4",t:"¡CONTENER EL FUEGO Y CONSERVAR LA SORPRESA!",d:"Intentar limitar la propagación hacia el bosque, mientras el equipo vigila a los guardias y Take busca una salida."},
    {n:"5",t:"¡OPERACIÓN COMBINADA!",d:"Retirada de Take, control del riesgo de incendio por Ana y Megan desde una posición segura, y preparación cooperativa para interceptar al jefe cuando esté aislado."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:23:25. Take Nv.38 en el tejado incendiándose parcialmente, jefe goblin Nv.29 alerta, PARTY oculta, chat activo. Mantener combate QTE, consecuencias del fuego, MP por conciliar y EXP sin duplicar.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, has eliminado al centinela sin provocar una alarma directa y conseguido sobrecargar el receptor mágico. El jefe ha abandonado su posición defensiva, pero el fuego y la alerta del brazal han introducido nuevos peligros. La próxima decisión determinará si puedes aprovechar la apertura sin comprometer a tus compañeros ni al bosque».*

**Hora detenida: 16:23:25 del 17 de Solalto, Año 1.**

---

**User:**

mega puedes hacer con el viento hacer que el humo les llegue a los goblins???? eso haria que estos se ahogen por el humo y podamos atacarlos rapido en cobertura....? y 1

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 296 · ¡Cortina de humo y retirada aérea!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:23:25 · Fresno Oscuro</badge>
  <badge color="warning">Incendio localizado</badge>
</row>

## 16:23:25 — «¡Megan, tengo una idea!»

El fuego continúa consumiendo parte del alero del edificio central.

Debajo, el comandante goblin de nivel 29 ordena a sus guardias que investiguen la sobrecarga del receptor mágico.

Take permanece agachado sobre la viga.

**Take (pensando):** *Papi, antes de escapar quiero consultar algo.*

Abre el chat.

<box border radius="xl" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Megan, ¿puedes usar tu magia de viento para empujar el humo hacia los goblins? Si conseguimos que respiren humo, tosan y pierdan visibilidad, podríamos atacarlos rápidamente desde cobertura.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Podría intentarlo. El humo sigue las corrientes de aire y puedo modificar su dirección. Pero desde aquí no tengo suficiente alcance para controlar toda la columna.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¿Y si te acercas a los arbustos que están frente al patio?
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Desde allí podría dirigir una parte del humo hacia sus posiciones. Les irritaría los ojos, podrían toser y tendrían dificultades para apuntar. Pero no se asfixiarán instantáneamente. Y si aumento demasiado el viento, podría avivar el incendio.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡Yo iré con Megan! Si aparecen chispas cerca de los árboles, puedo utilizar el agua para detenerlas.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Yo cubriré a ambas. Rhys puede preparar su magia, pero no dispararemos hasta identificar claramente a los enemigos.
  </box>
</box>

**Take:** *¡Eso es! No necesitamos que el humo los deje inconscientes. Basta con que pierdan su formación durante unos segundos.*

**THE GAMER:** *«Estrategia viable. Una cortina de humo puede reducir la visibilidad y provocar tos, pero también puede ocultar enemigos y dificultar los ataques de la PARTY».*

**Take:** *¡Entonces lo usaremos para dividirlos, no para atacar a ciegas!*

---

## 16:23:35 — ¡¡¡SALTO IMPULSADO!!!

El guardia que investiga el incendio comienza a subir por la escalerilla.

Take observa una rama gruesa situada al otro lado del edificio.

**Take (pensando):** *Papi, opción uno. ¡Nos vamos del tejado!*

**THE GAMER:** *«Trayectoria disponible. La salida pasa cerca del borde del tejado y puede quedar expuesta ante el comandante».*

Take toma impulso.

*¡TUM!*

La madera cruje bajo sus botas.

Se eleva por encima del alero.

**Take:** ¡Impulso eólico!

Una corriente corta corrige su trayectoria.

Pero una pequeña chispa sale despedida detrás de él.

El guardia de la escalerilla levanta la cabeza.

**Goblin:** ¡¿GRRAK?!

Por un instante ve una silueta desplazándose entre los árboles.

No consigue identificarla.

### QTE — Retirada aérea

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **SALTO IMPULSADO I + VIENTO**
    <badge color="success">Éxito A</badge>
  </row>
  | Parámetro | Resultado |
  |---|---|
  | Despegue | Exitoso |
  | Corrección eólica | Exitosa |
  | Aterrizaje | Rama exterior estable |
  | Daño recibido | 0 |
  | Ruido | Moderado |
  | Identidad de Take | No confirmada |
  | Posición | Fuera del edificio incendiado |

  **Complicación:** el guardia observó un movimiento entre las ramas. La vigilancia sobre los árboles aumenta.

  <caption>Se registra consumo de MP de movilidad, sin establecer un saldo actual no conciliado.</caption>
</box>

*¡TAC!*

Take aterriza sobre una rama gruesa, flexiona las rodillas y se agacha tras el tronco.

Debajo, el comandante dirige la mirada hacia el lugar del salto.

**THE GAMER:** *«Retirada conseguida. Ya no estás sobre la estructura incendiada».*

**Take (pensando):** *¡Bien! ¡Ahora a trabajar en equipo!*

---

## 16:23:48 — ¡Megan se acerca a la zona de viento!

Megan, Gareth, Rhys y Ana avanzan desde el escondite exterior hasta una nueva cobertura entre arbustos y rocas.

No entran en el patio.

Gareth comprueba primero que no haya un enemigo en el sendero.

**Gareth:** Despejado. Megan, puedes avanzar hasta aquí.

Megan se agacha detrás de una roca.

Desde esa posición distingue la columna de humo que sale del edificio.

**Megan:** ¡Take, veo el humo! El viento natural lo está llevando hacia los árboles orientales.

**Take (por chat):** *Entonces tenemos que desviarlo antes de que llegue al bosque. ¿Puedes dirigir una parte hacia el patio?*

**Megan:** Puedo intentarlo. Pero necesitaré una corriente suave y sostenida, no una ráfaga violenta.

Ana extiende las manos hacia un pequeño tramo húmedo del terreno.

**Ana:** Prepararé agua por si las chispas caen cerca de nosotros.

**Rhys:** Yo vigilaré a los guardias. Si alguno se aproxima, avisaré.

**Gareth:** Y yo protegeré la posición.

---

## 16:24 — ¡¡¡CORRIENTE EÓLICA: CORTINA DE HUMO!!!

Megan cierra los ojos un instante.

Su magia comienza a mover las hojas próximas al suelo.

No crea un vendaval.

En cambio, intenta modificar gradualmente el flujo del aire que atraviesa el patio.

**Megan:** ¡Corriente eólica... desvío sostenido!

*¡FUUUUUSH!*

La columna de humo se inclina.

Primero pierde altura.

Después una parte comienza a cruzar el patio central.

El humo gris avanza entre las barricadas.

Dos goblins que transportaban recipientes de agua se detienen.

**Primer goblin:** ¡KRAKH! ¡KRAKH!

Uno empieza a toser.

El otro se cubre los ojos con el antebrazo.

El comandante retrocede varios pasos para recuperar una visión clara de la estructura.

Pero Megan siente que está forzando demasiado el flujo.

**Megan:** ¡Si aumento más la presión, las llamas crecerán!

**Take (por chat):** *¡No lo hagas! Mantén la corriente solo lo necesario para desordenarlos.*

Megan reduce la intensidad.

### QTE — Control eólico de precisión

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **MEGAN · MANIPULACIÓN DEL HUMO**
    <badge color="success">Éxito A</badge>
  </row>
  | Efecto | Resultado |
  |---|---|
  | Desvío del humo | Conseguido |
  | Área afectada | Sector del patio |
  | Visibilidad de dos guardias | Reducida |
  | Tos e irritación | Confirmadas |
  | Comandante Nv. 29 | Retrocede, sigue operativo |
  | Asfixia o pérdida de conciencia | No |
  | Propagación del incendio | No observada durante la maniobra |
  | Gasto mágico | Moderado, por conciliar |

  **Duración esperada:** breve y dependiente de la corriente natural y del fuego.

  <text color="secondary" size="sm">La cortina puede dispersarse o cambiar de dirección. El humo tampoco permite identificar con seguridad lo que ocurre dentro de él.</text>
</box>

**Megan:** ¡Take, conseguí desviar una parte del humo!

**Take:** *¡Excelente trabajo, Megan! ¡Ahora no te agotes intentando mantenerlo para siempre!*

**Megan:** ¡Entendido!

---

## 16:24:15 — ¡Los goblins pierden su formación!

Desde su posición elevada, Take observa las consecuencias.

Un guardia se retira hacia la barricada oriental.

El segundo se aproxima al edificio para ayudar a contener el incendio.

El comandante permanece en una zona relativamente despejada, con la lanza preparada.

Su brazal continúa emitiendo destellos intermitentes.

**Take (pensando):** *Papi, observa. El humo está separando a los guardias del jefe.*

**THE GAMER:** *«Confirmado: su formación habitual se ha fragmentado temporalmente».*

Take observa los movimientos.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **OBSERVE VI — DIVIDE Y VENCERÁS**

  | Enemigo | Posición | Condición |
  |---|---|---|
  | Comandante goblin Nv. 29 | Borde del patio | Operativo, alerta |
  | Guardia oriental | Barricada este | Visibilidad reducida |
  | Guardia próximo al edificio | Junto al incendio | Ocupado con el fuego |
  | Otros goblins | Sin identificar | Desconocido |

  <divider/>
  **Ventana táctica identificada**

  El jefe ya no tiene a sus dos guardias inmediatamente a su lado.

  Sin embargo, todavía puede pedirles apoyo mediante voz o señales, y su brazal conserva actividad parcial.

  **Oportunidad:** intervenir sobre un guardia separado o preparar una maniobra contra el comandante antes de que reorganice sus posiciones.
</box>

El comandante golpea el suelo con su lanza.

*¡TOC! ¡TOC! ¡TOC!*

Uno de los guardias intenta volver hacia él.

Pero la cortina de humo le impide encontrar rápidamente la ruta despejada.

**Take (pensando):** *¡Perfecto! ¡Eso era lo que necesitábamos!*

---

## 16:24:22 — ¡Ana detecta un problema!

Un pequeño fragmento encendido cae desde el alero.

El viento natural comienza a desplazarlo hacia unas ramas secas.

**Ana:** ¡Megan, una chispa!

Megan interrumpe momentáneamente su corriente.

Ana dirige una pequeña cantidad de agua hacia el fragmento.

*¡PSSSH!*

La chispa se apaga sobre el suelo húmedo.

**Ana:** ¡Listo!

**Gareth:** Buen trabajo. No podemos permitir que el bosque arda por culpa de nuestra maniobra.

**Megan:** La cortina de humo está perdiendo fuerza. No podré mantenerla indefinidamente.

**Rhys:** Entonces debemos decidir pronto.

---

## 16:24:30 — ¡El comandante prepara una respuesta!

El veterano goblin observa la zona por la que se dispersa el humo.

Levanta su brazal.

Esta vez no intenta activar la placa dañada.

En su lugar, golpea el suelo con el extremo de la lanza y grita una orden.

Su voz atraviesa el patio.

**THE GAMER:** *«El comandante está intentando restablecer la formación mediante órdenes verbales».*

Take analiza rápidamente la situación.

**Take (pensando):** *Papi, hemos conseguido separarlos. Pero si esperamos demasiado, volverán a reunirse.*

**THE GAMER:** *«Correcto. Además, Rhys, Megan y Ana han acumulado gasto mágico durante varios combates. Conviene priorizar acciones breves y coordinadas».*

Take abre el chat.

<box border radius="lg" padding={3} gap={2}>
  **CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¡Excelente trabajo, equipo! Estoy fuera del tejado. Megan ha conseguido dividir sus posiciones. El jefe está separado de dos guardias, pero sigue armado y alerta.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Podemos encargarnos del guardia oriental mientras tú vigilas al comandante.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Rhys</text>
    Tengo suficiente concentración para otro ataque, pero necesitaré descansar después.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    Yo puedo mantener agua preparada, pero prefiero no gastar demasiado más.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    El humo ya hizo su trabajo. Si queremos atacar, tendremos que hacerlo antes de que se disperse.
  </box>
</box>

---

## Estado de partida — 16:24:35

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 38</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {k:"EXP",v:"9 · Nv. 38"},
      {k:"HP máx.",v:"532"},
      {k:"MP máx.",v:"447"},
      {k:"Puntos libres",v:"4"},
      {k:"Disolución I",v:"68 %"},
      {k:"Chat PARTY",v:"Activo"}
    ] as x}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{x.k}</text>
          <text weight="medium" tabularNums>{x.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **PARTY**

  | Compañero | Nivel | Situación |
  |---|---:|---|
  | Gareth | 18 | Protegiendo cobertura |
  | Megan | 16 | Cortina de humo ejecutada; fatiga mágica |
  | Rhys | 15 | Preparado para un último ataque breve |
  | Ana | 13 | Agua de contención preparada |

  **Campamento**

  | Elemento | Estado |
  |---|---|
  | Jefe goblin Nv. 29 | Separado temporalmente de sus guardias |
  | Guardia oriental | Bajo cobertura, visibilidad reducida |
  | Guardia del edificio | Ocupado con el incendio |
  | Receptor de Eco | Dañado |
  | Incendio | Limitado al sector del alero, aún activo |
  | Cortina de humo | Parcial, dispersándose |
  | Take | Oculto en árbol exterior |

  <caption>Sin nuevas bajas ni EXP durante esta maniobra. MP individual pendiente de conciliación. Mensajería I vence a las 16:25 salvo renovación.</caption>
</box>

## ¡La siguiente orden!

<box gap={2}>
  {#each [
    {n:"1",t:"¡PARTY, NEUTRALICEN AL GUARDIA ORIENTAL!",d:"Gareth dirige una acción coordinada con Megan, Rhys y Ana mientras Take mantiene vigilado al jefe."},
    {n:"2",t:"¡TAKE, APROVECHA LA APERTURA!",d:"Utilizar Salto Impulsado y la lanza para atacar al comandante Nv. 29 mientras está separado. Combate con QTE y riesgo real."},
    {n:"3",t:"¡CONTENCIÓN DEL INCENDIO Y RETIRADA!",d:"Impedir que el fuego se extienda al bosque y reagrupar a los cinco antes de seguir combatiendo."},
    {n:"4",t:"¡OBSERVE VI: ESTUDIAR AL COMANDANTE!",d:"Observar su respuesta al humo y comprobar si revela otra técnica de lanza o una habilidad del brazal."},
    {n:"5",t:"¡DIVIDE Y VENCERÁS: ATAQUE COORDINADO!",d:"La PARTY intercepta al guardia oriental y Take presiona al comandante desde el flanco. Cada integrante recibe una función y el combate se resuelve con QTE."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:24:35. Take Nv.38 fuera del tejado; Megan desvió humo al patio y los guardias están separados temporalmente. Mantener equipo cooperativo, QTE, MP y EXP sin duplicaciones, y consecuencias del incendio.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, la idea de Megan ha funcionado como maniobra de control: parte del humo ha reducido la visibilidad de los guardias y ha roto temporalmente su formación. No los ha dejado inconscientes, pero habéis creado una apertura. Ahora tendréis que decidir cómo aprovecharla antes de que el comandante reorganice sus fuerzas».*

**Hora detenida: 16:24:35 del 17 de Solalto, Año 1.**

---

**User:**

1 2 (usaremos la lanza para clavarsela en todo el ojo para dejarlo cegado usando el golpe cometa o como se llame la habilidad no recuerdo) 5

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 297 · ¡Estocada Cometa: el ojo del comandante!</text>

<row align="center" gap={2} wrap="wrap">
  <text color="secondary" size="xs">17 de Solalto · Año 1</text>
  <text color="secondary" size="xs">16:24:35 · Fresno Oscuro</text>
  <badge color="warning">Combate contra élite</badge>
</row>

## 16:24:35 — ¡Divide y vencerás: ataque simultáneo!

Take permanece agachado sobre una rama, observando al comandante goblin de nivel 29.

La cortina de humo de Megan ha conseguido separar a dos de sus guardias. El oriental está desorientado cerca de una barricada; el otro intenta contener el incendio del edificio central.

**Take (pensando):** *¡Papi! Vamos con las tres opciones. Los cuatro atacarán al guardia oriental mientras yo voy por el jefe.*

**THE GAMER:** *«Objetivos separados. El comandante conserva su lanza, su brazal mágico y suficiente visibilidad para defenderse».*

**Take:** *Y utilizaré Estocada Cometa. Quiero apuntarle directamente al ojo para dejarlo ciego.*

**THE GAMER:** *«Técnica correcta: Estocada Cometa. La precisión sobre un objetivo pequeño y móvil incrementa la dificultad. Un impacto puede causar pérdida de visión, pero el resultado dependerá de la ejecución y la defensa enemiga».*

Take abre el chat por última vez antes del ataque.

<box border radius="lg" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    ¡Equipo, comenzamos! Gareth, dirige a los demás contra el guardia oriental. Megan, controla su retirada. Rhys, apoyo luminoso. Anita, utiliza tu agua para abrir oportunidades.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Take</text>
    Yo atacaré al comandante por el flanco. No se acerquen a él hasta que les avise.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Gareth</text>
    Entendido. Nosotros nos ocupamos del guardia. Cuida tu retaguardia.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Megan</text>
    Estoy preparada. Será una intervención corta; mis reservas ya están reducidas.
  </box>
  <box background="surface-secondary" radius="md" padding={2} gap={1}>
    <text color="secondary" size="xs">Ana</text>
    ¡Ten mucho cuidado, Take!
  </box>
</box>

---

## 16:24:40 — ¡La PARTY contra el guardia oriental!

El goblin oriental comienza a salir de la cortina de humo.

Tose, se frota los ojos y trata de recuperar contacto visual con el comandante.

Gareth hace una señal.

**Gareth:** ¡Ahora!

Megan libera una corriente breve.

*¡FUUUSH!*

El viento desvía el humo de su propia línea de ataque y empuja al goblin hacia una zona estrecha entre la barricada y un tronco.

**Megan:** ¡Ana, es tuyo!

**Ana:** ¡Corriente Acuática!

*¡SPLASH!*

El agua alcanza la pierna adelantada del guardia.

El enemigo tropieza, pero consigue apoyar su arma en el suelo para no caer.

**Rhys:** ¡Proyectil Luminoso!

*¡FIIISH!*

La esfera de luz impacta contra su hombro.

El goblin pierde el equilibrio.

Pero antes de que Gareth pueda alcanzarlo, levanta su hoja corta.

*¡CLANG!*

Gareth recibe el golpe con el escudo.

La fuerza del impacto lo hace retroceder un paso.

**Gareth:** ¡No tan rápido!

El defensor gira, aparta el arma enemiga y responde con una estocada.

El goblin cae junto a la barricada.

No vuelve a levantarse.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — ESCUADRA DE GARETH**
    <badge color="success">Éxito A</badge>
  </row>
  | Participante | Acción | Resultado |
  |---|---|---|
  | Gareth | Bloqueo y contraataque | Decisivo |
  | Megan | Control del viento | Exitoso |
  | Rhys | Proyectil Luminoso | Impacto |
  | Ana | Desequilibrio acuático | Exitoso |

  **Guardia oriental E:** derrotado.

  **Aliados heridos:** ninguno confirmado.

  **Estado:** los cuatro conservan la formación, aunque el esfuerzo mágico acumulado comienza a afectar su resistencia.

  <text color="secondary" size="sm">EXP individual y botín pendientes de liquidación al asegurar el área. No se duplican recompensas anteriores.</text>
</box>

**Rhys:** ¡Lo conseguimos!

**Gareth:** ¡No bajen la guardia! ¡Take está enfrentándose al comandante!

---

## 16:24:45 — ¡¡¡ESTOCADA COMETA!!!

Desde su rama, Take observa al comandante.

El veterano se ha separado de la barricada. El humo disminuye su campo de visión lateral, pero mantiene la lanza frente a él.

**Take (pensando):** *Papi, voy a utilizar Salto Impulsado para entrar desde arriba y atacar su ojo derecho con Estocada Cometa.*

**THE GAMER:** *«Combinación posible. El objetivo es preciso, pero el enemigo está alerta. No puedes contar con un golpe completamente indefendible».*

Take concentra maná en sus piernas.

La punta de su lanza comienza a emitir una tenue luz azul.

**Take:** ¡ESTOCADA COMETA!

*¡TUM!*

Se impulsa desde la rama.

Su cuerpo atraviesa el espacio entre los árboles y el patio.

El goblin veterano percibe el movimiento.

Levanta su lanza.

**Goblin veterano:** ¡¡¡GRRAAAKH!!!

¡EL COMANDANTE INTENTA INTERCEPTARLO!

*¡CLANG!*

Las dos armas chocan.

Durante un instante, la lanza de Take se desvía.

**THE GAMER:** *«¡QTE crítico! El objetivo está defendiendo la línea de ataque».*

Take gira la muñeca, modifica el ángulo y utiliza un impulso corto de viento para recuperar la trayectoria.

La punta de su arma pasa junto a la defensa enemiga.

**Take:** ¡¡¡TE TENGO!!!

*¡SHIIING!*

La estocada alcanza el ojo derecho del comandante.

El veterano retrocede bruscamente, soltando un grito.

Se lleva una mano al rostro.

Su visión derecha queda anulada.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **QTE — ESTOCADA COMETA**
    <badge color="success">Éxito S</badge>
  </row>
  <title size="lg">¡Golpe crítico localizado!</title>

  | Parámetro | Resultado |
  |---|---:|
  | Daño bruto de Estocada Cometa | 84 |
  | Bonificación por impacto crítico | +22 |
  | Reducción efectiva del objetivo | −16 |
  | **Daño final aplicado** | **90 HP** |

  <divider/>
  **Efectos sobre el comandante**

  | Efecto | Estado |
  |---|---|
  | Ojo derecho | Ceguera confirmada |
  | Ojo izquierdo | Visión conservada |
  | Dolor y desorientación | Importantes |
  | Defensa lateral derecha | Muy comprometida |
  | Capacidad de combate | Conservada |
  | Estado general | Herido grave, activo |

  <caption>Bestiario Goblin A permite registrar el daño aplicado y estimar el estado del objetivo, pero no mostrar todavía su HP máximo y restante con precisión de rango S.</caption>
</box>

**Take (pensando):** *¡Papi, le di!*

**THE GAMER:** *«Impacto confirmado. Ceguera del ojo derecho. Pero no está derrotado».*

---

## 16:24:49 — ¡El comandante contraataca!

El veterano retrocede.

Su respiración se acelera.

Pero no pierde completamente el control.

Afirma su lanza con ambas manos y gira para mantener el ojo izquierdo orientado hacia Take.

**THE GAMER:** *«Observación importante: el comandante está compensando la pérdida de visión mediante su experiencia marcial».*

**Take (pensando):** *¡Este desgraciado es duro!*

El goblin golpea el suelo con la lanza.

*¡TOC! ¡TOC! ¡TOC!*

**THE GAMER:** *«Mando de Formación I: activación confirmada».*

Sin embargo, el guardia oriental acaba de caer y el otro está ocupado junto al edificio incendiado.

Nadie llega inmediatamente para cubrir al veterano.

**Take:** ¡Tu formación ya no está aquí!

El comandante responde con una estocada horizontal.

Take inclina el cuerpo y esquiva por un margen estrecho.

*¡FSSSH!*

La punta enemiga pasa junto a su hombro.

**THE GAMER:** *«Esquiva A. Sin daño recibido».*

El comandante cambia de postura y vuelve a atacar.

Esta vez apunta a las piernas.

Take interpone el asta de su propia lanza.

*¡CLANG!*

La fuerza del choque lo obliga a retroceder.

**Take (pensando):** *¡Papi, todavía pelea bastante bien!*

**THE GAMER:** *«Su técnica sigue siendo peligrosa. La pérdida de un ojo no elimina su fuerza ni el alcance de su arma».*

---

## 16:24:54 — ¡Una nueva oportunidad!

Take comprende que puede aprovechar el ángulo muerto derecho del comandante.

Pero observa otra cosa.

El brazal izquierdo del goblin comienza a brillar.

El veterano está intentando activar **Eco de Alerta I**.

La placa del edificio continúa dañada.

No obstante, el brazal todavía conserva energía.

**THE GAMER:** *«Advertencia: posible señal mágica. Receptor local averiado. Destino de la transmisión incierto».*

Take aprieta su lanza.

El comandante está herido y aislado, pero sigue siendo capaz de realizar una acción peligrosa.

Desde el otro extremo del patio, Gareth y sus compañeros observan el enfrentamiento.

**Gareth:** ¡Take, el guardia oriental está derrotado! ¡Podemos ayudarte!

**Take:** ¡Mantengan la cobertura! ¡Todavía hay otro goblin junto al edificio!

**Ana:** ¡Take, su brazal está brillando!

**Take:** ¡Lo veo!

Justo entonces...

*¡TIN!*

<text color="secondary" size="sm">16:25:00 — Mensajería de PARTY I ha finalizado su duración. El chat se desconecta.</text>

Los compañeros siguen pudiendo observar el combate directamente, pero ya no pueden comunicarse mediante mensajes mentales.

---

## Estado del combate — 16:25:02

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **COMANDANTE GOBLIN DEL FRESNO**
    <badge color="warning">Élite · Nv. 29</badge>
  </row>

  <text weight="medium">Estado: herido grave · ceguera derecha · todavía combatiendo</text>

  | Característica | Estado |
  |---|---|
  | Daño recibido | 90 HP |
  | Visión derecha | Perdida |
  | Visión izquierda | Conservada |
  | Lanza | Operativa |
  | Brazal de Eco | Intentando activarse |
  | Apoyo inmediato | Ninguno |
  | Debilidad táctica | Flanco derecho |

  <divider/>
  **TAKE**

  | Parámetro | Estado |
  |---|---|
  | Nivel | 38 |
  | EXP antes de liquidar combate | 9 |
  | HP máximo de referencia | 532 |
  | Daño recibido en este intercambio | 0 |
  | MP | Gastos de movilidad pendientes |
  | Arma | Lanza normal de fresno e hierro |
  | Posición | Frente al comandante |

  <divider/>
  **PARTY**

  | Personaje | Nivel | Situación |
  |---|---:|---|
  | Gareth | 18 | Guardia oriental derrotado |
  | Megan | 16 | Fatiga mágica, cobertura |
  | Rhys | 15 | Fatiga mágica, cobertura |
  | Ana | 13 | Vigilancia y apoyo acuático |

  **Incendio:** todavía activo en el alero. Un guardia permanece ocupado junto al edificio.

  <caption>La EXP del guardia oriental y del comandante se liquidará al concluir sus respectivos encuentros. El comandante aún no ha sido derrotado.</caption>
</box>

## ¡QTE CRÍTICO — El brazal del comandante!

El veterano levanta su antebrazo izquierdo.

Las runas brillan.

Take se encuentra frente a él, con una apertura hacia su flanco derecho.

El brazal podría activar una señal en cualquier momento.

**THE GAMER:** *«Take, tienes la iniciativa, pero debes actuar antes de que el comandante recupere su posición».*

<box gap={2}>
  {#each [
    {n:"1",t:"¡ESTOCADA COMETA AL BRAZO DEL BRAZAL!",d:"Atacar el brazo izquierdo del comandante para interrumpir Eco de Alerta I. Riesgo de contraataque de lanza."},
    {n:"2",t:"¡DANZA DE LAS TRES DISTANCIAS!",d:"Aprovechar su pérdida de visión derecha, alternar posiciones y ejecutar una secuencia de golpes con la lanza."},
    {n:"3",t:"¡ESPIRAL DE MANÁ III!",d:"Atacar desde una distancia corta-media para impedir que el comandante recupere la guardia."},
    {n:"4",t:"¡REACTIVAR CHAT Y COORDINAR LA PARTY!",d:"Gastar 3 MP para reconectar al equipo y organizar un ataque conjunto, mientras Take mantiene la defensa."},
    {n:"5",t:"¡COMBO: BRAZAL + FLANCO DERECHO!",d:"Interrumpir el brazal, aprovechar la ceguera derecha y pedir a la PARTY que mantenga alejados a los demás goblins. QTE combinado con riesgo de respuesta enemiga."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:25:02. Comandante goblin Nv.29 herido con ceguera derecha tras Estocada Cometa, 90 HP de daño, brazal activándose, chat PARTY expirado. Mantener QTE, colaboración, incendio y recompensas sin duplicar.")}>
      <row justify="between" align="center">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text size="sm" color="secondary">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, Estocada Cometa ha conseguido el efecto que buscabas: el comandante ha perdido la visión de su ojo derecho. Sin embargo, continúa siendo un lancero veterano y está intentando activar su brazal. La próxima acción puede decidir el combate».*

**Hora detenida: 16:25:02 del 17 de Solalto, Año 1.**

---

**User:**

1 2 3 4 ( si llegan a derrotar al resto de goblins ayudenme con el grandote, lo debilatere para que ustedes puedan darle golpes de gracia)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 298 · ¡Divide y vencerás! La caída del comandante</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:25:02 · Fresno Oscuro</badge>
  <badge color="warning">Combate contra jefe Nv. 29</badge>
</row>

## 16:25:02 — ¡Papi, esta victoria será de todos!

El comandante goblin retrocede, herido por la Estocada Cometa que le arrebató la visión de su ojo derecho.

Pero todavía está de pie.

Su lanza sigue siendo peligrosa y el brazal mágico de su antebrazo izquierdo comienza a iluminarse.

**Take (pensando):** *¡Papi, combinaremos las cuatro acciones! Primero inutilizaré su brazal con Estocada Cometa, después usaré Danza de las Tres Distancias y Espiral de Maná III.*

**THE GAMER:** *«¿Tu objetivo es derrotarlo inmediatamente?»*

**Take:** *¡No! Quiero debilitarlo lo suficiente para que mis compañeros puedan participar en su derrota. ¡También necesitan EXP, experiencia real y confianza!*

**THE GAMER:** *«Entendido. Pero no reduzcas tanto tu ataque que permitas al comandante recuperarse. Sigue siendo un enemigo peligroso».*

**Take:** *¡Lo sé! Y reactiva nuestro chat.*

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **MENSAJERÍA DE PARTY I**
    <badge color="success">Reactivada</badge>
  </row>
  | Parámetro | Valor |
  |---|---|
  | Integrantes | 5/5 |
  | Coste | 3 MP |
  | Nueva vigencia | Hasta 16:35 |
  | HUD táctico | No activado |

</box>

<box border radius="lg" padding={3} gap={2}>
  **<icon name="messages-square" inline/> CHAT — PARTY**

  <box background="surface-secondary" padding={2} radius="md" gap={1}>
    <text size="xs" color="secondary">Take</text>
    ¡Chicos! Si consiguen derrotar al goblin que queda junto al edificio, vengan a ayudarme con el grandote. Lo debilitaré para que ustedes puedan ejecutar los últimos ataques.
  </box>
  <box background="surface-secondary" padding={2} radius="md" gap={1}>
    <text size="xs" color="secondary">Gareth</text>
    Entendido. Primero aseguramos nuestro flanco. Después iremos hacia ti.
  </box>
  <box background="surface-secondary" padding={2} radius="md" gap={1}>
    <text size="xs" color="secondary">Rhys</text>
    ¡Quiero intentar acertarle al jefe con mi propia magia!
  </box>
  <box background="surface-secondary" padding={2} radius="md" gap={1}>
    <text size="xs" color="secondary">Ana</text>
    ¡Y yo quiero ayudar! Pero no te arriesgues demasiado para dejarnos atacar.
  </box>
</box>

**Take:** *¡Eso es exactamente lo que quería escuchar!*

---

## 16:25:06 — ¡¡¡ESTOCADA COMETA: BRAZO IZQUIERDO!!!

El veterano levanta el brazal.

Sus runas comienzan a brillar.

Take se desplaza hacia su costado derecho, donde el goblin ha perdido la visión.

**THE GAMER:** *«Atención: el brazal está en el brazo opuesto. Necesitarás atravesar su línea de defensa para alcanzarlo».*

**Take:** ¡¡¡ESTOCADA COMETA!!!

*¡TUM!*

Take se impulsa y dirige la punta de su lanza hacia el antebrazo izquierdo del enemigo.

El comandante percibe el movimiento y gira su arma.

*¡CLANG!*

¡DESVÍA PARCIALMENTE LA ESTOCADA!

Pero Take aprovecha el choque para hacer girar su lanza.

*¡SHIIING!*

La punta alcanza la articulación del brazal.

**Goblin veterano:** ¡¡¡GRAAAKH!!!

El impacto hace que retire el brazo instintivamente.

Las runas parpadean.

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **QTE — ESTOCADA COMETA**
    <badge color="success">Éxito A</badge>
  </row>
  | Parámetro | Resultado |
  |---|---:|
  | Daño bruto de referencia | 84 |
  | Mitigación y desvío | −46 |
  | **Daño aplicado** | **38 HP** |

  **Efectos confirmados:** golpe al antebrazo izquierdo, interrupción de la activación y pérdida momentánea de estabilidad del brazal.

  **Brazal de Eco:** dañado, todavía equipado.

  <text size="sm" color="secondary">La señal que intentaba activar queda interrumpida. No se puede descartar una emisión parcial previa a la interrupción.</text>
</box>

**Take (pensando):** *¡Papi, ahora no podrá usarlo con tanta facilidad!*

**THE GAMER:** *«Has ganado una apertura, pero el comandante conserva su lanza».*

---

## 16:25:11 — ¡¡¡DANZA DE LAS TRES DISTANCIAS!!!

El veterano cambia su postura.

Retrocede y orienta el ojo izquierdo hacia Take.

Su lanza describe un arco amplio.

**THE GAMER:** *«Contraataque entrante».*

Take recuerda las sesiones de entrenamiento con su arma.

**Take:** ¡¡¡DANZA DE LAS TRES DISTANCIAS!!!

### Primera distancia: fuera de alcance

Take retrocede lo suficiente para que la punta enemiga pase delante de su pecho.

*¡FSSSH!*

El ataque falla.

### Segunda distancia: control del asta

Take vuelve a entrar.

Su lanza golpea lateralmente el arma enemiga.

*¡CLANG!*

La defensa del goblin se abre durante un instante.

Take ejecuta una estocada al costado.

*¡PAK!*

**Impacto confirmado.**

### Tercera distancia: ataque corto

Take intenta acercarse todavía más.

Pero el veterano recupera parcialmente su postura.

*¡THUD!*

¡EL EXTREMO DE SU LANZA GOLPEA EL BRAZO DE TAKE!

Take aprieta los dientes.

**Take:** ¡Tch!

El impacto no rompe su defensa, pero le provoca una contusión.

Aun así, consigue girar y devolver un segundo golpe antes de separarse.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **DANZA DE LAS TRES DISTANCIAS I**
    <badge color="warning">QTE B</badge>
  </row>

  | Acción | Resultado |
  |---|---:|
  | Primer movimiento | Esquiva |
  | Segundo movimiento | 24 HP de daño |
  | Tercer movimiento | 21 HP de daño |
  | **Daño total** | **45 HP** |
  | Contraataque del jefe | **−12 HP a Take** |

  <caption>El combo funcionó, pero el comandante reaccionó en la distancia corta. Take no salió ileso.</caption>
</box>

**THE GAMER:** *«Take, no subestimes su habilidad marcial. Aunque tiene un ojo incapacitado, continúa adaptando su defensa».*

**Take (pensando):** *¡Ese desgraciado sabe usar muy bien la lanza! ¡Me gustaría estudiar más de su técnica cuando esto termine!*

---

## 16:25:18 — ¡La PARTY termina con el otro guardia!

Mientras Take mantiene ocupado al comandante, Gareth conduce a Megan, Rhys y Ana hacia el último guardia visible del edificio.

Este goblin intenta retirarse hacia el acceso posterior.

**Gareth:** ¡No debemos permitir que vuelva con el jefe!

**Megan:** ¡Cortaré la retirada!

Una ráfaga breve desvía al goblin de la puerta.

Ana dirige agua al suelo delante de sus pies.

El enemigo pierde equilibrio, pero consigue levantar su arma.

**Rhys:** ¡Proyectil Luminoso!

*¡FIIISH!*

El disparo lo alcanza en el pecho.

Gareth avanza protegido por su escudo.

*¡CLANG!*

Rechaza el último ataque enemigo y lo derrota.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **ESCUADRA DE GARETH**
    <badge color="success">Victoria A</badge>
  </row>
  | Personaje | Contribución |
  |---|---|
  | Gareth | Bloqueo y golpe decisivo |
  | Megan | Interrupción de retirada |
  | Rhys | Proyectil Luminoso |
  | Ana | Control del terreno |

  **Resultado:** último guardia visible del edificio derrotado.

  **Heridos aliados:** ninguno nuevo.

  <text color="secondary" size="sm">La escuadra queda libre para ayudar a Take. No se afirma que todos los ocupantes desconocidos del edificio hayan sido eliminados.</text>
</box>

Gareth observa al comandante.

**Gareth:** ¡Equipo, con Take! ¡Ahora!

---

## 16:25:24 — ¡¡¡ESPIRAL DE MANÁ III!!!

El comandante intenta recuperar distancia.

Su brazal emite un destello débil.

La lanza del veterano sigue orientada hacia Take.

**Take (pensando):** *Papi, ahora necesito un ataque que lo debilite antes de que lleguen los muchachos.*

**THE GAMER:** *«Espiral de Maná III disponible, con un gasto adicional de MP. El saldo exacto aún no ha sido conciliado, pero no se ha detectado agotamiento mágico».*

Take extiende su mano izquierda.

La energía gira alrededor de su palma.

**Take:** ¡¡¡ESPIRAL DE MANÁ III!!!

*¡WHOOOM!*

Un proyectil de maná concentrado impacta contra el torso del comandante.

El goblin intenta protegerse con su lanza.

Pero el golpe lo desplaza varios pasos.

*¡CRASH!*

Su espalda choca contra una barricada.

<box border radius="lg" padding={3} gap={2}>
  <row justify="between" align="center">
    **ESPIRAL DE MANÁ III**
    <badge color="success">Impacto A</badge>
  </row>
  | Parámetro | Resultado |
  |---|---:|
  | Daño bruto de referencia | 59 |
  | Resistencia y mitigación | −12 |
  | **Daño aplicado** | **47 HP** |

  **Efecto:** desequilibrio severo y postura defensiva comprometida.

  <text color="secondary" size="sm">El comandante continúa consciente. Su resistencia es mayor que la de un goblin común, pero la acumulación de heridas está afectando su capacidad de respuesta.</text>
</box>

### ¡Daño acumulado de Take!

| Ataque | Daño |
|---|---:|
| Estocada Cometa al ojo, anterior | 90 |
| Estocada Cometa al brazal | 38 |
| Danza de las Tres Distancias | 45 |
| Espiral de Maná III | 47 |
| **Total aplicado** | **220 HP** |

**THE GAMER:** *«El enemigo está críticamente debilitado. No dispone de la postura necesaria para ejecutar una contraestocada completa en este instante».*

**Take (pensando):** *¡Perfecto! ¡Ahora les toca a ellos!*

---

## 16:25:29 — ¡¡¡LA PARTY LLEGA!!!

Gareth aparece entre las barricadas.

Megan avanza detrás de él.

Rhys y Ana llegan desde el sector oriental.

Los cuatro observan al comandante, herido y respirando con dificultad.

**Gareth:** ¡Take, estamos aquí!

**Take:** ¡Excelente! ¡Escuchen! ¡Voy a mantenerlo ocupado! ¡Ustedes aprovecharán la oportunidad!

**Rhys:** ¡Entendido!

**Ana:** ¡Vamos a trabajar juntos!

**Megan:** Pero debemos acabar rápido. Ya casi no puedo mantener hechizos continuos.

**Take:** ¡Nada de hechizos largos! ¡Un ataque preciso por persona!

Gareth se coloca frente al veterano.

Take adopta una posición lateral.

Ana y Megan permanecen detrás de la línea defensiva.

Rhys prepara su magia luminosa.

**THE GAMER:** *«P1 — Coordinación de cinco aventureros. Todos los participantes están dentro del alcance de Gamer's Party Growth I».*

---

## 16:25:33 — ¡¡¡COMBO FINAL: LOS CINCO CONTRA EL COMANDANTE!!!

El comandante intenta recuperar su lanza.

Take intercepta el asta con la suya.

*¡CLANG!*

**Take:** ¡¡¡GARETH, AHORA!!!

Gareth embiste con el escudo.

El goblin retrocede.

Pero intenta responder con un golpe de lanza desde su lado izquierdo.

**Megan:** ¡Ráfaga corta!

Una corriente desvía ligeramente el arma enemiga.

**Ana:** ¡Contención Acuática!

Ana dirige una pequeña corriente hacia los pies del comandante.

El agua se arremolina alrededor de sus tobillos.

No consigue inmovilizarlo por completo.

Sin embargo, impide que cambie rápidamente de posición.

**Take:** ¡¡¡RHYS!!!

**Rhys:** ¡¡¡PROYECTIL LUMINOSO!!!

*¡FIIISH!*

La esfera alcanza el pecho del comandante.

El veterano pierde la fuerza de su defensa.

Su lanza cae parcialmente hacia un costado.

**Gareth:** ¡¡¡ESTA ES NUESTRA OPORTUNIDAD!!!

Gareth se adelanta.

El comandante intenta levantar su arma una última vez.

Take bloquea el movimiento con su propia lanza.

*¡CLANG!*

**Take:** ¡¡¡AHORA, GARETH!!!

Gareth ejecuta una estocada precisa.

El golpe alcanza al enemigo.

El comandante cae junto a la barricada.

Su lanza resbala de sus manos.

El brazal deja de brillar.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="swords" size="2xl" color="success"/>
    <title size="xl">¡COMANDANTE DERROTADO!</title>
    <text color="secondary" size="sm">Goblin Veterano del Fresno · Nivel 29</text>
  </box>
  <divider/>
  <row align="center" justify="between">
    **QTE FINAL — PARTY COMPLETA**
    <badge color="success">Éxito S</badge>
  </row>
  | Aventurero | Acción decisiva |
  |---|---|
  | Take | Debilitó al jefe y bloqueó su lanza |
  | Gareth | Golpe de gracia |
  | Megan | Desvío de defensa |
  | Rhys | Proyectil Luminoso |
  | Ana | Contención de piernas |

  **Resultado:** comandante fuera de combate; derrota confirmada.

  **Daño a Take durante este intercambio:** 0 adicional.

  <text size="sm" color="secondary">Los cinco contribuyeron. Gareth ejecutó el golpe final, tal como Take quería: ofrecer a sus compañeros una oportunidad real de enfrentarse a un enemigo superior.</text>
</box>

---

## 16:25:45 — ¡¡¡LO CONSEGUIMOS!!!

Gareth permanece inmóvil unos segundos, respirando con dificultad.

Después baja su escudo.

**Gareth:** ¿Lo... conseguimos?

**THE GAMER:** *«El comandante ya no puede combatir».*

**Rhys:** ¡¡¡GARETH, LO DERROTASTE!!!

**Megan:** ¡Y ninguno de nosotros tuvo que enfrentarlo solo!

**Ana:** ¡¡¡TAKE!!! ¡¡¡TODOS PARTICIPAMOS!!!

Take apoya su lanza contra el suelo.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡EXACTAMENTE!!! ¡¡¡ESA ERA LA IDEA!!!

Gareth mira al comandante caído.

Después observa a Take.

**Gareth:** Sin tus ataques anteriores no habríamos podido hacerlo. Pero fue diferente a limitarnos a observarte.

**Take:** ¡Porque ustedes también tienen que crecer! ¡Algún día quiero que puedan enfrentarse a enemigos así sin depender de mí!

**Megan:** Entonces tendremos que seguir entrenando.

**Rhys:** ¡Y yo quiero perfeccionar el Doble Proyectil Luminoso!

**Ana:** ¡Y yo quiero conseguir que mi agua inmovilice por completo a enemigos más fuertes!

**Take:** ¡Esos serán nuestros próximos objetivos!

---

## 16:26 — ¡Recompensas del combate!

*¡TIIIIIN!*

<box border radius="xl" padding={3} gap={3}>
  **EXP DE TAKE**

  | Encuentro | EXP |
  |---|---:|
  | Comandante goblin Nv. 29 | +330 |
  | Guardia del edificio derrotado por la PARTY | 0 |
  | **Total Take** | **+330** |

  <row justify="between" align="center">
    **Antes**
    **9 EXP · Nivel 38**
  </row>
  <row justify="between" align="center">
    **Ahora**
    **339 EXP · Nivel 38**
  </row>
  <row justify="between" align="center">
    **Próximo umbral**
    **4.850 EXP**
  </row>
  <caption>La EXP del comandante reconoce la participación decisiva de Take, aunque Gareth ejecutó el golpe final. No se cobra por segunda vez el daño de los ataques anteriores.</caption>
</box>

### ¡EXP de la PARTY!

Los cuatro compañeros participaron en la derrota del guardia del edificio y, después, en el enfrentamiento final contra el comandante.

<box border radius="xl" padding={3} gap={3}>
  | Personaje | EXP propia (2 encuentros) | Bono PARTY | Total nuevo |
  |---|---:|---:|---:|
  | Gareth | +145 | +132 | **+277** |
  | Megan | +130 | +132 | **+262** |
  | Rhys | +175 | +132 | **+307** |
  | Ana | +150 | +132 | **+282** |

  <divider/>
  **Ganancias acumuladas registradas**

  | Aventurero | Antes | Ahora |
  |---|---:|---:|
  | Gareth · Nv. 18 | +1.015 | **+1.292** |
  | Megan · Nv. 16 | +1.044 | **+1.306** |
  | Rhys · Nv. 15 | +1.108 | **+1.415** |
  | Ana · Nv. 13 | +1.036 | **+1.318** |

  <caption>El bono de 132 EXP corresponde al 40 % de los 330 EXP de Take por el comandante, para cada compañero que participó dentro de 30 m. El guardia fue derrotado antes de que Take se reuniera con ellos, por lo que no genera ese bono.</caption>
</box>

**Take (pensando):** *Papi, quiero que revisemos los ascensos de todos. ¡Ya tienen bastante EXP acumulada!*

**THE GAMER:** *«Es necesario conciliar los saldos anteriores y los umbrales individuales. Las ganancias están registradas y no se perderán. No declararé ascensos ficticios ni descartaré excedentes».*

---

## 16:26:20 — ¡Pero la misión todavía no termina!

El comandante está derrotado.

Sin embargo, del edificio central continúa saliendo humo.

Ana observa el tejado.

**Ana:** Take, tenemos que apagar eso.

**Megan:** El fuego sigue concentrado en el alero, pero puede extenderse si lo abandonamos.

Gareth contempla la entrada del edificio.

**Gareth:** Y todavía no sabemos si quedan goblins dentro.

Rhys señala algo junto al comandante.

**Rhys:** ¡Take, su brazal! ¡Está intacto en parte!

Take se acerca lo suficiente para observarlo.

Las runas ya no brillan.

**THE GAMER:** *«Brazal de Eco del Centinela C+: dañado. Recuperable para estudio, sujeto a inspección de seguridad».*

**Take:** ¡Ese objeto puede servirnos para Encantamiento!

Entonces escucha un sonido procedente del interior del edificio.

*¡CLONK!*

Todos se detienen.

**Gareth:** Hay movimiento dentro.

**Take:** ¡Entonces nadie entre todavía!

La PARTY vuelve a formar un perímetro defensivo.

---

## Estado de partida — 16:26:30

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 38</title>
    </box>
    <badge>Gremio D</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {k:"EXP",v:"339/4.850"},
      {k:"HP",v:"509/532"},
      {k:"MP máximo",v:"447"},
      {k:"Puntos libres",v:"4"},
      {k:"Disolución I",v:"68 %"},
      {k:"Encantamiento IV",v:"22 %"}
    ] as x}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{x.k}</text>
          <text weight="medium" tabularNums>{x.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>

  <divider/>
  **PARTY**

  | Compañero | Nivel registrado | Estado |
  |---|---:|---|
  | Gareth | 18 | Fatiga física leve |
  | Megan | 16 | Fatiga mágica considerable |
  | Rhys | 15 | Reserva mágica baja |
  | Ana | 13 | Reserva mágica reducida |

  **Enemigos:** comandante Nv. 29 derrotado; guardia oriental y guardia del edificio derrotados. Otros posibles ocupantes sin confirmar.

  **Recursos pendientes:** botín del comandante y los dos guardias, inspección del brazal, Disolución de cuerpos elegibles, conciliación de EXP y MP de los compañeros.

  **Peligro activo:** incendio en el edificio central.

  <caption>El HP de Take parte de los 521 puntos confirmados antes del combate y descuenta 12 por el contraataque recibido. El ascenso anterior aumentó el HP máximo, pero no restauró automáticamente la salud.</caption>
</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡APAGAR EL INCENDIO!",d:"Organizar a Ana y Megan para controlar el fuego, mientras Gareth y Rhys vigilan la estructura."},
    {n:"2",t:"¡BOTÍN DEL JEFE Y TASACIÓN V!",d:"Inspeccionar la lanza, armadura, brazal y pertenencias del comandante antes de usar Disolución."},
    {n:"3",t:"¡AUDITORÍA COMPLETA DE LA PARTY!",d:"Revisar EXP, ascensos, atributos, puntos libres, HP y MP individuales, conciliando lo ganado durante la expedición."},
    {n:"4",t:"¡OBSERVE VI: INVESTIGAR EL EDIFICIO!",d:"Averiguar el origen del ruido interior y detectar amenazas antes de entrar."},
    {n:"5",t:"¡OPERACIÓN DE ASEGURAMIENTO!",d:"Combinar contención del incendio, inspección del botín, reconocimiento del interior y revisión del progreso de los cinco. Detenerse ante una nueva amenaza."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:26:30. Comandante Nv.29 derrotado con golpe final de Gareth, Take Nv.38 EXP 339/4850 HP 509/532, PARTY agotada, fuego activo. Conciliar EXP y MP, no duplicar botín.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, tu estrategia ha funcionado. Debilitaste al comandante y tus cuatro compañeros participaron en su derrota. Gareth consiguió el golpe final. Pero todavía queda asegurar el edificio, controlar el incendio y revisar la EXP acumulada de la PARTY».*

**Hora detenida: 16:26:30 del 17 de Solalto, Año 1.**

---

**User:**

4 5 ( OYE DEJA DE DARLES EXPERIENCIA DE ESA FORMA....... a take le das experiencia y sube de nivel, ya debieron de subir creo, deja de acumularles de esa forma la experiencia, define cuanto le faltan para 19, luego para 20, o los niveles k tengan YA NO LES ACUMULES DE ESA FORMA EXPERIENCIA)

---

**Assistant:**

Tienes razón: he estado acumulando EXP de los compañeros sin aplicar sus ascensos, y eso rompe la progresión del juego. Voy a corregir sus niveles con una escala explícita de EXP y conservar los excedentes. Después resolveré el reconocimiento del edificio y el aseguramiento del campamento, sin cobrar recompensas dos veces.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 299 · ¡La PARTY también sube de nivel!</text>

<row align="center" gap={2} wrap="wrap">
  <text color="secondary" size="xs">17 de Solalto · Año 1</text>
  <text color="secondary" size="xs">16:26:30 · Fresno Oscuro</text>
</row>

## ¡Papi, tenemos que corregir la EXP!

Mientras sus compañeros aseguran el perímetro del edificio incendiado, Take abre el registro de la PARTY.

**Take:** ¡¡¡PAPI!!! ¡¿Cómo es posible que todos estén peleando, cumpliendo misiones y ganando experiencia, pero sigan apareciendo con los mismos niveles?!

**THE GAMER:** *«Se detectó un error de contabilidad. Las recompensas individuales se estaban acumulando como incrementos históricos sin descontar los umbrales de ascenso».*

**Take:** ¡Pues corrígelo! ¡Quiero ver sus niveles reales, su EXP actual y cuánto les falta para el siguiente!

*¡TIIIIIN!*

## ¡Regularización de niveles!

Se establece una curva consistente para los compañeros, respetando el requisito histórico conocido de Ana: **700 EXP para pasar del nivel 12 al 13**.

\[
\text{EXP requerida}=100+50\times\text{nivel actual}
\]

Los saldos no documentados de Gareth, Megan y Rhys al último ascenso se toman provisionalmente como cero; sus ganancias registradas se aplican íntegramente. Esto permite reconocer todos los ascensos demostrables sin inventar EXP anterior.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="sparkles" color="success" size="xl"/>
    <title size="lg">¡ASCENSOS DE LA PARTY!</title>
  </row>

  | Personaje | Antes | Ahora | EXP actual | Faltan |
  |---|---|---|---|---:|
  | Gareth | Nv. 18 | **Nv. 19** | 292/1.050 | **758** para Nv. 20 |
  | Megan | Nv. 16 | **Nv. 17** | 406/950 | **544** para Nv. 18 |
  | Rhys | Nv. 15 | **Nv. 16** | 565/900 | **335** para Nv. 17 |
  | Ana | Nv. 12* | **Nv. 14** | 388/800 | **412** para Nv. 15 |

  <caption>*Ana ya había ascendido a nivel 13 durante la expedición. Su ascenso a nivel 14 estaba pendiente de aplicar. No se repite la recompensa del nivel 13.</caption>
</box>

### ¡Comprobación de EXP!

| Personaje | Cálculo | Resultado |
|---|---|---|
| Gareth | 1.292 − 1.000 | Nv. 19 · 292 EXP |
| Megan | 1.306 − 900 | Nv. 17 · 406 EXP |
| Rhys | 1.415 − 850 | Nv. 16 · 565 EXP |
| Ana | 520 + 1.318 − 700 − 750 | Nv. 14 · 388 EXP |

**THE GAMER:** *«Corrección aplicada al registro de esta partida. Los ascensos se produjeron al cruzar sus respectivos umbrales, aunque el panel no los hubiera mostrado».*

**Take:** ¡¡¡AHORA SÍ!!! ¡Así quiero que funcione de aquí en adelante!

## Recompensas de los ascensos pendientes

Se conserva la regla de crecimiento ya establecida: cada nivel otorga un punto a los siete atributos, un punto adicional al atributo rector, dos puntos libres y aumentos de HP y MP máximos.

| Mejora | Gareth | Megan | Rhys | Ana |
|---|---:|---:|---:|---:|
| Ascenso aplicado ahora | +1 | +1 | +1 | +1 |
| FUE, VIT, AGI, INT, PER, SUE y VOL | +1 c/u | +1 c/u | +1 c/u | +1 c/u |
| Atributo rector adicional | VIT +1 | INT +1 | INT +1 | INT +1 |
| HP máximo | +11 | +11 | +11 | +11 |
| MP máximo | +11 | +11 | +11 | +11 |
| Puntos libres nuevos | **2** | **2** | **2** | **2** |

Los puntos libres quedan sin asignar hasta que se decida su especialización. Los aumentos de HP/MP máximos no curan ni restauran automáticamente las reservas gastadas durante los combates.

**Regla definitiva de contabilidad:** a partir de ahora, cada compañero tendrá su panel `Nivel · EXP actual/EXP requerida · EXP faltante`. Cuando alcance un umbral, subirá inmediatamente, conservará el excedente y continuará acumulándolo hacia el nivel siguiente. No volveremos a sustituir ese registro por una suma histórica de ganancias.

---

## 16:27 — ¡No hemos terminado la misión!

Cuatro notificaciones de ascenso aparecen brevemente ante Take.

**Take:** ¡Gareth, nivel 19! ¡Megan, 17! ¡Rhys, 16! ¡Y Anita, nivel 14!

**Rhys:** ¿En serio? ¡Entonces mi entrenamiento sí está dando resultados!

**Megan:** ¡Claro que sí! ¿Acaso no recuerdas todas las veces que fallábamos al coordinar el viento y la luz?

Gareth sonríe mientras ajusta su escudo.

**Gareth:** Me alegra haber mejorado, pero ese edificio sigue ardiendo.

Ana mira a Take.

**Ana:** ¡Después quiero revisar mis nuevos puntos! Ahora debemos apagar el fuego.

**Take:** ¡Exactamente! ¡Nadie descansa hasta asegurar este lugar!

El humo continúa saliendo del alero. Desde el interior del edificio se oye otro golpe metálico.

*¡CLONK!*

**Take (pensando):** *Papi, Observe VI antes de entrar. Quiero saber qué está haciendo ese ruido.*

---

## 16:27:20 — ¡Observe VI: inspección del edificio!

Take se aproxima a una ventana lateral, manteniéndose por debajo de la línea de humo.

**Observe VI + Tasación V.**

El Sistema distingue las vigas calientes, los restos del circuito rúnico y varios objetos parcialmente ocultos tras unos estantes.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **INSPECCIÓN — EDIFICIO CENTRAL**

  | Elemento | Resultado |
  |---|---|
  | Incendio | Localizado en alero y dos vigas |
  | Estructura | Aún estable, con daños |
  | Placa receptora | Circuito fracturado |
  | Cilindro de Eco | Sobrecalentado, inactivo |
  | Almacén interior | Suministros y herramientas |
  | Compartimento bajo el suelo | Detectado |
  | Movimiento interior | Confirmado |
  | Número de ocupantes | Al menos uno |

  <divider/>
  **Contacto identificado parcialmente**

  <row align="center" justify="between">
    **Goblin operador rúnico**
    <badge color="warning">Nv. 18</badge>
  </row>

  | Característica | Estado |
  |---|---|
  | Equipo | Bolsa de herramientas y vara corta |
  | Posición | Interior, junto al suelo |
  | Conducta | Manipulando un compartimento |
  | HP | Sin lectura exacta |
  | Armamento adicional | Desconocido |

  <text color="secondary" size="sm">El operador todavía no ha detectado a Take. Su actividad podría estar relacionada con la red de señales, pero no está confirmado.</text>
</box>

**Take (pensando):** *¡Papi, hay otro goblin dentro!*

**THE GAMER:** *«Y está manipulando un compartimento oculto. No sabemos si contiene suministros, documentos o un mecanismo peligroso».*

Take se comunica con sus compañeros.

**Take:** ¡Equipo, hay un goblin de nivel 18 dentro! ¡No entren todavía! Primero controlaremos el incendio.

---

## 16:28 — ¡Operación contra el fuego!

Gareth toma dos recipientes grandes del almacén exterior y organiza el traslado de agua desde el arroyo.

Ana utiliza su magia para dirigir el agua hacia las vigas calientes.

Megan controla suavemente el movimiento del humo para mantener una salida de aire, evitando avivar las llamas.

Rhys vigila la entrada y la ventana por si el operador intenta escapar.

Take inspecciona las partes más dañadas de la estructura y señala dónde todavía quedan brasas.

**Gareth:** ¡Ana, la viga superior!

**Ana:** ¡La veo!

*¡SPLAAASH!*

El agua golpea la madera encendida.

**Megan:** ¡Voy a impedir que el humo regrese hacia ustedes!

**Rhys:** ¡Sin movimiento en la puerta! ¡Sigo vigilando!

Take comprueba la temperatura mágica residual del cilindro.

**Take:** ¡No toquen el mecanismo! ¡Todavía conserva calor!

Durante varios minutos trabajan juntos.

Finalmente...

*¡PSSSSHHH!*

La última llama visible se apaga.

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — CONTENCIÓN DEL INCENDIO**
    <badge color="success">Éxito A</badge>
  </row>

  | Resultado | Estado |
  |---|---|
  | Llamas visibles | Extinguidas |
  | Propagación al bosque | Evitada |
  | Vigas dañadas | Permanecen inestables |
  | Humo residual | Presente |
  | Cilindro rúnico | Inactivo, todavía caliente |
  | Heridas nuevas | Ninguna |

  **Consecuencia:** el edificio ya no se incendia activamente, pero el acceso sigue siendo peligroso por las vigas dañadas y el posible enemigo interior.
</box>

**Ana:** ¡Lo conseguimos!

**Megan:** ¡Y sin incendiar todo el bosque!

**Take:** ¡Buen trabajo! ¡Esa también es una victoria de la PARTY!

### ¡EXP por actividad independiente!

*¡TIN!*

| Compañero | EXP obtenida | EXP actual | Faltan para subir |
|---|---:|---:|---:|
| Gareth · Nv. 19 | +20 | 312/1.050 | **738** |
| Megan · Nv. 17 | +25 | 431/950 | **519** |
| Rhys · Nv. 16 | +10 | 575/900 | **325** |
| Ana · Nv. 14 | +30 | 418/800 | **382** |

**THE GAMER:** *«Experiencia propia por contención, vigilancia y coordinación. No es EXP adicional de combate ni se duplica el bono de PARTY».*

---

## 16:31 — ¡Inspección del botín del comandante!

Con el fuego extinguido, Take puede examinar con mayor seguridad al comandante derrotado.

**Take:** ¡Papi, Observe VI y Tasación V! ¡Quiero saber si su equipo es mejor que nuestra vieja lanza!

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **BOTÍN — COMANDANTE GOBLIN NV. 29**

  | Objeto | Calidad | Estado |
  |---|---|---|
  | Lanza larga de hierro del veterano | C+ | Recuperable |
  | Coraza de cuero y hierro | C | Dañada |
  | Brazal de Eco del Centinela | C+ | Circuito dañado |
  | Bolsa de monedas | Común | 18 cobres |
  | Tabla pequeña de rutas | Objeto de interés | Legible parcialmente |
  | Llave de hierro ennegrecido | Desconocida | Intacta |

  <divider/>
  **Comparación de armas**

  | Característica | Lanza de Take | Lanza del veterano |
  |---|---|---|
  | Calidad | Normal | C+ |
  | Alcance | Medio | Largo |
  | Peso | Ligero-medio | Elevado |
  | Familiaridad de Take | Alta | Sin entrenamiento específico |
  | Encantamiento | Ninguno | Ninguno confirmado |

  <text color="secondary" size="sm">La lanza recuperada podría ser útil para estudiar herrería o evaluar un futuro reemplazo. No se equipa automáticamente ni se le asigna un ATQ exacto sin una tasación física completa.</text>
</box>

**Take (pensando):** *¡Por fin encontramos una lanza distinta! ¡Quizá podamos aprovechar su hierro cuando fabriquemos la nuestra!*

**THE GAMER:** *«Es una posibilidad. Su calidad es superior a la de tu arma inicial, pero su alcance y equilibrio requieren adaptación».*

Take guarda los objetos en INVENTORY IV.

Después inspecciona a los dos guardias recientemente derrotados.

Recupera dos armas comunes, pequeños componentes de cuero y una bolsa con seis cobres.

Los cuerpos quedan pendientes de Disolución. Take no inicia el proceso todavía porque el operador rúnico sigue dentro del edificio.

**Take:** No quiero que ese goblin aproveche mientras estamos distraídos. Primero aseguraremos la estructura.

---

## 16:32 — ¡El secreto bajo el suelo!

*¡CLONK!*

El sonido vuelve a producirse.

Take se agacha junto a una ventana.

Dentro, el operador rúnico intenta levantar una tapa metálica instalada bajo las tablas.

Tiene una pequeña caja en una mano.

Y con la otra está manipulando un mecanismo.

**Observe VI.**

*¡TIN!*

<box border radius="xl" padding={3} gap={2}>
  **DESCUBRIMIENTO — COMPARTIMENTO OCULTO**

  | Elemento | Lectura |
  |---|---|
  | Tapa | Hierro reforzado |
  | Cerradura | Compatible en forma con llave recuperada, sin comprobar |
  | Mecanismo interior | Parcialmente visible |
  | Caja transportada | Contenido desconocido |
  | Operador rúnico | Nv. 18, ocupado |
  | Posible acceso inferior | No confirmado |

  **Advertencia:** una sección del suelo muestra marcas recientes de manipulación. No se puede descartar una trampa o una vía de escape.

</box>

**Take (pensando):** *Papi, ¿esa llave que recogimos del comandante podría abrir ese compartimento?*

**THE GAMER:** *«La forma parece compatible, pero la cerradura no ha sido examinada directamente. No se confirma que sea su llave».*

Take observa cómo el operador mira nerviosamente hacia la puerta.

Parece saber que el comandante ha sido derrotado.

**Take:** ¡Equipo, encontramos algo más!

Gareth se aproxima a la pared exterior.

**Gareth:** ¿Otro enemigo?

**Take:** Un operador rúnico de nivel 18. Está intentando abrir una trampilla bajo el suelo. Puede tener información sobre la red mágica.

**Rhys:** ¿Entramos todos?

**Take:** Todavía no. Las vigas están dañadas y no sabemos qué hay debajo.

Ana observa las tablas próximas a la entrada.

**Ana:** ¡Podemos cubrir sus posibles salidas!

**Megan:** Y si trata de escapar, puedo impedir que llegue al sendero.

Gareth asiente.

**Gareth:** Entonces necesitaremos una entrada ordenada. Nada de correr todos hacia una puerta estrecha.

**Take:** ¡Exactamente!

---

## Estado actualizado — 16:32:30

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 38</title>
    </box>
    <text weight="medium" color="secondary">339/4.850 EXP</text>
  </row>

  **PARTY — progresión corregida**

  | Aventurero | Nivel | EXP actual | Para subir |
  |---|---:|---:|---:|
  | Gareth | **19** | 312/1.050 | 738 |
  | Megan | **17** | 431/950 | 519 |
  | Rhys | **16** | 575/900 | 325 |
  | Ana | **14** | 418/800 | 382 |

  <divider/>
  **Situación de la misión**

  | Elemento | Estado |
  |---|---|
  | Comandante Nv. 29 | Derrotado |
  | Incendio | Extinguido |
  | Operador rúnico Nv. 18 | Activo |
  | Compartimento bajo el suelo | Sin abrir |
  | Lanza C+ del comandante | Recuperada |
  | Brazal de Eco C+ | Recuperado, dañado |
  | Llave ennegrecida | Recuperada |
  | Cuerpos pendientes de Disolución | 3 |
  | Otros ocupantes | Desconocidos |

  **MP:** las reservas de los cinco siguen disminuidas por la expedición; no se ha aplicado recuperación automática.

</box>

## ¡La siguiente decisión!

El operador rúnico vuelve a tirar de la tapa.

*¡CLONK!*

Esta vez consigue levantar uno de sus bordes.

Se oye un mecanismo moviéndose bajo el suelo.

Take sostiene su lanza.

**THE GAMER:** *«Posible vía de escape o instalación oculta. El operador está a punto de acceder al compartimento. Se requiere una decisión táctica».*

<box gap={2}>
  {#each [
    {n:"1",t:"¡ENTRADA COOPERATIVA!",d:"Gareth asegura la puerta, Megan cubre la retirada, Rhys vigila el operador, Ana controla el suelo y Take dirige la entrada. QTE."},
    {n:"2",t:"¡TAKE, INFILTRACIÓN POR LA VENTANA!",d:"Intentar acercarse al operador mediante Paso Silente I para impedir que abra la trampilla."},
    {n:"3",t:"¡OBSERVE VI SOBRE LA TRAMPILLA!",d:"Dedicar unos instantes a identificar el mecanismo inferior, aceptando el riesgo de que el operador consiga abrirlo."},
    {n:"4",t:"¡CERRAR TODAS LAS SALIDAS!",d:"Distribuir a los cinco para impedir una fuga y obligar al operador a revelar su siguiente movimiento."},
    {n:"5",t:"¡OPERACIÓN: EL SECRETO DEL FRESNO!",d:"Combinar inspección del mecanismo, cobertura de salidas e intervención cooperativa. Resolver el siguiente momento crítico con QTE."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:32:30. PARTY corregida: Gareth Nv19 EXP312/1050; Megan Nv17 EXP431/950; Rhys Nv16 EXP575/900; Ana Nv14 EXP418/800. Aplicar siempre umbrales y ascensos inmediatos, conservar excedentes, no acumular EXP histórica. Operador rúnico Nv18 junto a trampilla; incendio extinguido; combate QTE.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«La contabilidad de tus compañeros ha quedado corregida. Gareth es nivel 19, Megan 17, Rhys 16 y Ana 14. Sus próximas ganancias se aplicarán directamente a sus barras de EXP y producirán ascensos en cuanto alcancen los requisitos. Ahora queda resolver qué esconde el operador bajo el edificio».*

**Hora detenida: 16:32:30 del 17 de Solalto, Año 1.**

---

**User:**

3 y 4  ( no olvidar que al final LOOTEAREMOS TODOS LOS CUERPOS DE LOS GOBLINS asi que si hay mas vamos a por ellos)

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 300 · ¡El secreto bajo el campamento goblin!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:32:30 · Fresno Oscuro</badge>
  <badge color="warning">Reconocimiento y cerco</badge>
</row>

## 16:32:30 — ¡Nadie sale del edificio!

El fuego ha sido extinguido, pero parte del tejado continúa humeando.

A través de una ventana, Take observa al operador rúnico de nivel 18 intentando levantar una trampilla metálica.

*¡CLONK!*

**Take (pensando):** *Papi, antes de entrar quiero analizar el mecanismo con Observe VI. Mientras tanto, que nuestros compañeros cierren todas las salidas.*

**THE GAMER:** *«Entendido. Macro P1: reconocimiento, contención y vigilancia. Advertencia: no conocemos todavía las salidas subterráneas».*

Take se vuelve hacia sus compañeros.

**Take:** ¡Chicos, formación! No quiero que ninguno de esos goblins escape con información del campamento.

**Gareth:** Yo cubriré la puerta principal.

**Megan:** Revisaré la parte posterior. Si alguien sale corriendo, intentaré cortarle el paso.

**Rhys:** Vigilaré las ventanas y mantendré preparada mi magia luminosa.

**Ana:** ¡Yo puedo controlar el terreno húmedo cerca del arroyo!

**Take:** ¡Excelente! Y recuerden: si encontramos más goblins, los enfrentaremos juntos. ¡Pero primero revisamos trampas!

<box border radius="lg" padding={3} gap={2}>
  **FORMACIÓN DE CERCO — P1**

  | Personaje | Posición | Responsabilidad |
  |---|---|---|
  | Gareth · Nv. 19 | Entrada principal | Defensa y bloqueo |
  | Megan · Nv. 17 | Esquina posterior | Cortar retiradas |
  | Rhys · Nv. 16 | Ventana lateral | Vigilancia y apoyo |
  | Ana · Nv. 14 | Paso hacia el arroyo | Control acuático |
  | Take · Nv. 38 | Ventana próxima a la trampilla | Observe VI y coordinación |

  **Estado:** accesos exteriores conocidos cubiertos. Las rutas subterráneas todavía no están aseguradas.
</box>

---

## 16:33 — ¡¡¡OBSERVE VI: INSPECCIÓN SUBTERRÁNEA!!!

Take concentra su atención en la trampilla.

**Take:** *Papi, quiero saber si es una puerta, un almacén o una trampa. Usa Observe VI y Tasación V.*

*¡TIN!*

El Sistema comienza a identificar sus componentes.

Primero, las bisagras.

Después, la cerradura.

Finalmente, un pequeño cable que desciende bajo el suelo.

**Take (pensando):** *¡Ajá! ¡Hay un mecanismo conectado!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="scan-eye" color="success" size="lg"/>
    <title size="lg">OBSERVE VI — TRAMPILLA CENTRAL</title>
  </row>

  | Elemento | Resultado |
  |---|---|
  | Estructura | Tapa de hierro reforzado |
  | Estado | Operativo, con desgaste |
  | Cerradura | Mecánica |
  | Llave del comandante | Compatibilidad probable |
  | Cable oculto | Confirmado |
  | Función del cable | Acciona mecanismo inferior |
  | Escalera subterránea | Detectada |
  | Profundidad visible | Aproximadamente 3 m |
  | Conexiones posteriores | Desconocidas |

  <divider/>
  **Advertencia**

  La apertura forzada podría tensar el cable y activar un mecanismo inferior. No se confirma que sea una explosión o una trampa letal.

  **Observe VI:** hay indicios de un espacio transitable bajo el edificio.
</box>

**Take (pensando):** *¡Papi, entonces no es solamente un escondite! ¡Hay una estructura subterránea!*

**THE GAMER:** *«Correcto. No se conoce su extensión».*

Take observa cómo el operador introduce una herramienta en la cerradura.

**Take:** *¡Y ese goblin está intentando abrirla sin la llave!*

---

## 16:33:20 — ¡La llave del comandante!

Take saca de INVENTORY IV la llave de hierro ennegrecido recuperada del comandante.

La examina mediante Tasación V.

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **TASACIÓN V — LLAVE ENNEGRE CIDA**

  | Propiedad | Resultado |
  |---|---|
  | Material | Hierro |
  | Calidad | C |
  | Mecanismo compatible | Cerradura de la trampilla |
  | Compatibilidad visual | Alta |
  | Uso probado | No |
  | Copias existentes | Desconocidas |

</box>

**Take (pensando):** *¡Jajaja! ¡El comandante tenía la llave!*

**THE GAMER:** *«Es muy probable. Pero todavía no has probado la cerradura».*

Mientras tanto, el operador rúnico comienza a perder la paciencia.

Golpea la tapa con su herramienta.

*¡CLONK!*

**Goblin operador:** ¡Grakh! ¡Grakh!

Desde debajo del suelo...

*¡CLONK!*

Algo responde.

Take se queda inmóvil.

**Take (pensando):** *¿Papi...?*

**THE GAMER:** *«Movimiento adicional detectado bajo el suelo».*

---

## 16:34 — ¡Hay más goblins!

Take dirige Observe VI hacia la pequeña abertura que el operador acaba de conseguir levantar.

A través de ella distingue una escalera.

Más abajo, una antorcha.

Y dos siluetas moviéndose junto a varios sacos.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **RECONOCIMIENTO DEL SUBSUELO**

  | Contacto | Nivel | Estado |
  |---|---:|---|
  | Goblin operador rúnico | 18 | Activo, junto a la trampilla |
  | Goblin guardia del almacén | 14 | Activo, bajo el suelo |
  | Goblin transportista | 11 | Activo, moviendo sacos |
  | Otros ocupantes | ??? | Sin confirmar |

  <divider/>
  **Objetos observados**

  | Elemento | Evaluación |
  |---|---|
  | Sacos | Contenido no identificado |
  | Cajas de madera | Varias |
  | Antorcha | Encendida |
  | Estanterías | Presentes |
  | Pasillo posterior | Continúa fuera de la vista |
  | Mecanismo bajo la trampilla | Parcialmente visible |

  **Conclusión:** al menos tres goblins siguen activos en esta zona.

  <text color="secondary" size="sm">No se ha demostrado que el almacén sea el final del complejo. El pasillo posterior podría conectar con otra salida.</text>
</box>

**Take:** ¡Chicos, tres goblins confirmados! ¡Uno arriba y dos abajo!

**Gareth:** Entonces debemos impedir que atraviesen ese pasillo.

**Megan:** ¿Podemos bloquearlo sin entrar?

**Take:** Todavía estoy buscando cómo funciona.

**Rhys:** ¡Yo tengo una línea de visión hacia el operador!

**Ana:** ¡Y desde aquí puedo cubrir el exterior si intentan escapar!

---

## 16:34:15 — ¡La trampilla se abre!

El operador rúnico finalmente consigue desplazar la tapa unos centímetros más.

*¡CLAAANG!*

De repente, un pequeño contrapeso empieza a moverse bajo el suelo.

**THE GAMER:** *«¡Advertencia! El cable oculto está entrando en tensión».*

Take observa el mecanismo.

Una barra de madera comienza a subir lentamente.

Y junto a ella...

¡Un conjunto de campanillas metálicas!

**Take (pensando):** *¡Otra maldita alarma!*

**THE GAMER:** *«Confirmado: mecanismo acústico conectado a la apertura de la trampilla. Si continúa el movimiento, producirá ruido».*

**Take:** ¡¡¡GARETH, NO ENTRES TODAVÍA!!!

Gareth se detiene con el escudo levantado.

**Gareth:** ¡Recibido!

**Take:** ¡¡¡RHYS, MANTÉN AL OPERADOR A LA VISTA!!!

Rhys comienza a concentrar una esfera de luz.

Pero no dispara.

El goblin operador aún no ha visto a Take.

---

## 16:34:20 — ¡El plan para evitar que escapen!

**Take (pensando):** *Papi, si atacamos al operador y dejamos la trampilla abierta, los otros podrían correr por el pasillo. ¡Necesitamos cerrar las salidas!*

**THE GAMER:** *«La salida exterior está cubierta, pero la ruta subterránea posterior continúa desconocida. Puedes asegurar la abertura superior, aunque eso no impedirá una fuga por otro extremo del túnel».*

Take observa la distribución.

Gareth podría bloquear la escotilla.

Megan podría interceptar a quien saliera por la parte posterior.

Rhys tiene línea de tiro sobre el operador.

Ana podría dificultar una fuga hacia el arroyo.

Pero nadie ha inspeccionado todavía el pasillo posterior.

<box border radius="lg" padding={3} gap={2}>
  **CERCO DEL ALMACÉN — SITUACIÓN ACTUAL**

  | Objetivo | Estado |
  |---|---|
  | Entrada principal | Cubierta |
  | Ventanas | Vigiladas |
  | Camino al arroyo | Cubierto |
  | Trampilla | Abriéndose |
  | Alarma mecánica inferior | A punto de sonar |
  | Salida posterior del túnel | Desconocida |
  | Enemigos identificados | 3 |
  | Enemigos derrotados en esta fase | 0 |

  **Riesgo principal:** si se activa la alarma, los ocupantes del subsuelo podrían dispersarse antes de que la PARTY consiga cerrar la ruta posterior.
</box>

---

## ¡Y no olvidaremos el botín!

Take revisa brevemente el registro de cuerpos.

**Take (pensando):** *Papi, quiero dejar esto claro. Al terminar, vamos a revisar absolutamente todos los goblins derrotados. ¡Nada de abandonar armas, materiales o monedas!*

**THE GAMER:** *«Registrado. Se separará el botín físico antes de Botín por Disolución y no se procesarán dos veces los mismos restos».*

<box border radius="xl" padding={3} gap={2}>
  **REGISTRO DE BOTÍN PENDIENTE**

  | Ubicación | Cuerpos | Situación |
  |---|---:|---|
  | Patio y edificio central | 3 | Equipo recuperado parcialmente; pendientes de revisión final y Disolución |
  | Sendero occidental | 2 | Patrulleros derrotados; botín sin recuperar |
  | Subsuelo | 0 | Tres enemigos activos identificados |
  | **Total de cuerpos pendientes de revisión completa** | **5** | |

  <divider/>
  **Regla de recolección**

  1. Revisar objetos físicos, monedas y equipo.
  2. Aplicar Observe VI + Tasación V a objetos de interés.
  3. Guardar el botín en INVENTORY IV.
  4. Aplicar Botín por Disolución únicamente a cuerpos elegibles.
  5. Conciliar los resultados sin duplicaciones.

  <caption>El registro incluye los dos patrulleros occidentales, que habían quedado fuera del conteo resumido anterior. No se les concede nueva EXP: sus derrotas ya fueron contabilizadas.</caption>
</box>

---

## Estado de partida — 16:34:25

<box border radius="xl" padding={3} gap={3}>
  **PARTY — EXP POR NIVEL**

  | Aventurero | Nivel | EXP actual | Faltan |
  |---|---:|---:|---:|
  | Take | 38 | 339/4.850 | 4.511 |
  | Gareth | 19 | 312/1.050 | 738 |
  | Megan | 17 | 431/950 | 519 |
  | Rhys | 16 | 575/900 | 325 |
  | Ana | 14 | 418/800 | 382 |

  <divider/>
  **Situación táctica**

  | Elemento | Estado |
  |---|---|
  | Operador rúnico Nv. 18 | Junto a la trampilla |
  | Guardia de almacén Nv. 14 | Subsuelo |
  | Transportista Nv. 11 | Subsuelo |
  | Alarma de campanillas | Activación inminente |
  | Cerco exterior | Establecido |
  | Pasillo posterior | Sin reconocer |
  | Incendio | Extinguido |
  | Botín pendiente | Cinco cuerpos conocidos |

  <caption>No se han otorgado nuevos puntos de EXP por repetir observaciones ni se han iniciado nuevos combates. Se conservan los niveles corregidos de la PARTY.</caption>
</box>

## ¡QTE CRÍTICO — La alarma de la trampilla!

El operador vuelve a tirar de la tapa.

*¡CLONK!*

Las campanillas comienzan a elevarse.

Gareth espera junto a la puerta.

Rhys apunta.

Megan vigila el lateral.

Ana mantiene agua preparada.

Take tiene el mecanismo a la vista.

**THE GAMER:** *«Take, el cerco está preparado. Pero el operador está a segundos de activar la alarma. Debes decidir cómo impedirlo sin permitir que los otros goblins escapen».*

<box gap={2}>
  {#each [
    {n:"1",t:"¡TAKE, INUTILIZA LA ALARMA!",d:"Utilizar Observe VI y una intervención precisa sobre el mecanismo para detener las campanillas antes de que suenen."},
    {n:"2",t:"¡RHYS, ATACA AL OPERADOR!",d:"Proyectil Luminoso contra el goblin Nv. 18, con Gareth preparado para entrar y asegurar la trampilla."},
    {n:"3",t:"¡CERCO TOTAL Y ENTRADA!",d:"Gareth entra protegido, Megan mantiene la salida, Rhys cubre, Ana controla el terreno y Take asegura el mecanismo. QTE cooperativo."},
    {n:"4",t:"¡RECONOCER EL TÚNEL POSTERIOR!",d:"Priorizar Observe VI sobre el pasillo y la posible salida, arriesgándose a que las campanillas suenen."},
    {n:"5",t:"¡OPERACIÓN SUBSUELO!",d:"Combinar neutralización de alarma, intervención coordinada contra los tres goblins y bloqueo de rutas. Detener la acción si surge una trampa o una amenaza inesperada."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:34:25. PARTY: Take Nv38 339/4850; Gareth Nv19 312/1050; Megan Nv17 431/950; Rhys Nv16 575/900; Ana Nv14 418/800. Tres goblins activos en subsuelo, alarma inminente, cinco cuerpos pendientes de botín completo. Mantener EXP por nivel y ascensos inmediatos, QTE y no duplicar botín.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, el edificio oculta un almacén subterráneo, al menos tres goblins y un mecanismo de alarma asociado a la trampilla. Vuestra formación cubre los accesos exteriores conocidos. También he actualizado el registro de los cinco cuerpos cuyo botín queda pendiente. Ahora debéis impedir que la alarma comprometa el cerco».*

**Hora detenida: 16:34:25 del 17 de Solalto, Año 1.**

---

**User:**

5

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 301 · Operación Subsuelo: ¡Ningún goblin escapa!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:34:25 · Fresno Oscuro</badge>
  <badge color="warning">Incursión coordinada</badge>
</row>

## 16:34:25 — ¡¡¡PARTY, OPERACIÓN SUBSUELO!!!

El operador rúnico continúa levantando la trampilla.

Debajo, un cable comienza a tensarse, acercando una pequeña barra metálica a un conjunto de campanillas.

*¡CLINK!*

Todavía no ha sonado la alarma completa.

Take observa la situación desde la ventana.

**Take (pensando):** *Papi, activamos la operación completa. Primero anularemos la alarma. Después eliminaremos a esos tres goblins y revisaremos si quedan más.*

**THE GAMER:** *«Entendido. Los tres contactos conocidos son niveles 18, 14 y 11. El pasillo posterior permanece sin explorar».*

**Take:** *Y una cosa más: ¡todos los cuerpos se registrarán al terminar! Armas, dinero, materiales, todo. Luego aplicaremos Disolución.*

**THE GAMER:** *«Orden de recolección conservada. Ocho cuerpos estarán pendientes si los tres enemigos actuales son derrotados».*

Take levanta tres dedos hacia sus compañeros.

Gareth asiente.

Megan se desplaza hasta la esquina posterior.

Rhys apunta hacia el operador.

Ana prepara una pequeña corriente de agua sobre el suelo.

**Take:** ¡En marcha!

---

## 16:34:30 — QTE: ¡Silenciar las campanillas!

Take identifica el punto donde el cable acciona el mecanismo.

No necesita romper toda la estructura.

Solo impedir que la barra alcance las campanillas mientras Gareth controla al operador.

**Take:** ¡Paso Silente I!

Se desliza por la ventana.

El goblin está demasiado concentrado en la trampilla para advertirlo inmediatamente.

Take introduce la punta de su lanza bajo el pequeño brazo metálico.

*¡TIC!*

La barra deja de subir.

Pero el cable continúa tensándose.

**THE GAMER:** *«¡Advertencia! Si retiras la lanza bruscamente, la barra podría golpear las campanillas».*

Take mantiene la presión.

Con la mano libre desplaza lentamente un pequeño pasador hacia la posición de bloqueo.

*¡CLAC!*

El mecanismo queda inmovilizado.

<box border radius="xl" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — NEUTRALIZACIÓN MECÁNICA**
    <badge color="success">Éxito A</badge>
  </row>
  | Acción | Resultado |
  |---|---|
  | Identificar transmisión mecánica | Éxito |
  | Detener barra de alarma | Éxito |
  | Bloquear el mecanismo | Éxito |
  | Campanillas | No activadas |
  | Daño a la trampilla | Ninguno adicional |
  | Sigilo de Take | Conservado inicialmente |

  **Alarma superior neutralizada.**

  <caption>No se ha comprobado todavía si existen otros mecanismos de alarma en el subsuelo.</caption>
</box>

**Take (pensando):** *¡Excelente, papi! Ahora...*

El operador gira la cabeza.

Sus ojos se abren.

**Goblin operador:** ¡¿GRRAKH?!

**Take:** ¡Sorpresa!

---

## 16:34:40 — ¡¡¡PRIMER ENEMIGO: OPERADOR RÚNICO NV. 18!!!

El goblin intenta alcanzar una pequeña bolsa de herramientas.

Take observa que uno de sus dedos se aproxima a una pieza grabada con runas.

**Take:** ¡¡¡RHYS, SU MANO!!!

Desde la ventana...

**Rhys:** ¡Proyectil Luminoso!

*¡FIIISH!*

El disparo alcanza el antebrazo del operador.

La pieza rúnica cae al suelo.

*¡CLINK!*

El goblin intenta incorporarse.

Pero Gareth entra por la puerta, protegido por su escudo.

**Gareth:** ¡Aléjate del mecanismo!

*¡CLANG!*

El operador golpea el escudo con su vara corta.

Gareth absorbe el impacto, aunque su brazo retrocede por la fuerza.

**Megan:** ¡Ráfaga lateral!

Una corriente breve desequilibra al goblin.

Ana aprovecha para inmovilizar momentáneamente su tobillo con agua.

**Take:** ¡Gareth, ahora!

Gareth ejecuta una estocada.

El operador cae junto a la trampilla.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — OPERADOR RÚNICO**
    <badge color="success">Victoria A</badge>
  </row>

  | Participante | Acción |
  |---|---|
  | Take | Neutralización del mecanismo y coordinación |
  | Gareth | Bloqueo y golpe decisivo |
  | Megan | Desequilibrio |
  | Rhys | Interrupción del objeto rúnico |
  | Ana | Control de movilidad |

  **Goblin operador Nv. 18: derrotado.**

  La pieza rúnica que intentaba utilizar queda en el suelo, todavía sin identificar.
</box>

**Rhys:** ¡Funcionó!

**Take:** ¡Bien! Pero todavía quedan dos abajo.

---

## 16:35 — ¡¡¡DESCENSO AL ALMACÉN!!!

La trampilla ha quedado entreabierta.

Take examina la escalera.

**Observe VI.**

No detecta un mecanismo activo en los peldaños visibles.

Gareth desciende primero, escudo al frente.

Take lo sigue con la lanza.

Rhys y Ana bajan detrás.

Megan conserva la vigilancia del acceso superior.

La sala subterránea huele a madera húmeda y tierra.

Hay varios sacos apilados.

Una antorcha ilumina las paredes.

Y junto a una estantería...

**¡UN GOBLIN ARMADO!**

<row align="center" justify="between">
  **Goblin guardia del almacén**
  <badge color="warning">Nv. 14</badge>
</row>

El enemigo intenta embestir a Gareth.

*¡CLANG!*

La punta de su arma golpea el escudo.

**Gareth:** ¡Lo tengo!

Pero la segunda estocada alcanza el costado de Gareth antes de que consiga recuperar completamente su postura.

**Gareth:** ¡Argh!

**THE GAMER:** *«Impacto confirmado. Gareth recibe daño leve».*

Take levanta su lanza.

**Take:** ¡¡¡ANA, CONTROLA SU RETIRADA!!!

Ana extiende ambas manos.

**Ana:** ¡Corriente Acuática!

El agua cruza el suelo y reduce el equilibrio del enemigo.

Take ejecuta un golpe corto contra su arma.

*¡CLANG!*

La defensa del goblin se abre.

Gareth recupera su postura y responde con una estocada.

El guardia cae.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — GUARDIA DEL ALMACÉN**
    <badge color="warning">Victoria B</badge>
  </row>
  | Resultado | Estado |
  |---|---|
  | Goblin Nv. 14 | Derrotado |
  | Gareth | −7 HP |
  | Take | Sin daño |
  | Ana | Contribución acuática |
  | Trampas activadas | Ninguna detectada |

  <caption>La victoria no fue perfecta. Gareth recibió un golpe real y no recupera automáticamente esos puntos de vida.</caption>
</box>

**Take:** ¡Gareth! ¿Puedes continuar?

**Gareth:** Es un golpe leve. Puedo seguir, pero agradecería no recibir otro.

**Take:** ¡Jajaja! ¡Eso también está en mis planes!

---

## 16:35:25 — ¡¡¡TERCER ENEMIGO: EL TRANSPORTISTA!!!

Detrás de los sacos se escucha un ruido.

*¡TAC! ¡TAC!*

Un goblin más pequeño corre hacia el pasillo posterior llevando una bolsa.

**THE GAMER:** *«Goblin transportista Nv. 11. Intento de fuga».*

**Take:** ¡¡¡NO DEJEN QUE ESCAPE!!!

Megan escucha el grito desde la escalera.

**Megan:** ¡Voy bajando!

El transportista intenta atravesar el pasillo.

Pero Take lo alcanza utilizando un desplazamiento impulsado.

*¡FUUUSH!*

Se coloca entre el goblin y la salida.

**Take:** ¡Por aquí no!

El enemigo gira desesperadamente.

Intenta pasar junto a una estantería.

Rhys lo intercepta con un proyectil luminoso de baja amplitud.

*¡FIIISH!*

El impacto lo desequilibra.

Megan llega desde la escalera.

**Megan:** ¡Ráfaga corta!

El goblin retrocede hacia Gareth.

**Gareth:** ¡Se acabó!

Una estocada termina el enfrentamiento.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **QTE — TRANSPORTISTA**
    <badge color="success">Victoria A</badge>
  </row>
  | Resultado | Estado |
  |---|---|
  | Goblin Nv. 11 | Derrotado |
  | Fuga por pasillo | Impedida |
  | Bolsa transportada | Pendiente de inspección |
  | Nuevas heridas | Ninguna |
  | Ruta posterior | Aún sin asegurar |

</box>

**Rhys:** ¡Tres de tres!

**Ana:** ¡Y todos participamos!

**Take:** ¡¡¡ASÍ SE HACE, EQUIPO!!!

Pero Take no guarda la lanza.

**Take:** Todavía falta comprobar el pasillo.

---

## 16:36 — ¡EXP aplicada correctamente!

*¡TIN!*

**THE GAMER:** *«Combates del almacén finalizados. Experiencia consolidada y aplicada directamente a cada barra de nivel».*

<box border radius="xl" padding={3} gap={3}>
  **EXP DE TAKE**

  | Registro | EXP |
  |---|---:|
  | Participación en los tres encuentros | +105 |
  | EXP anterior | 339 |
  | **EXP actual** | **444/4.850** |
  | Para Nv. 39 | **4.406** |

  <divider/>
  **EXP DE LA PARTY**

  | Personaje | EXP anterior | Ganancia total | Nueva EXP |
  |---|---:|---:|---:|
  | Gareth · Nv. 19 | 312 | +142 | **454/1.050** |
  | Megan · Nv. 17 | 431 | +117 | **548/950** |
  | Rhys · Nv. 16 | 575 | +132 | **707/900** |
  | Ana · Nv. 14 | 418 | +122 | **540/800** |

  <divider/>
  **Distancia hasta el siguiente ascenso**

  <box gap={3}>
    {#each [
      {n:"Gareth",l:19,c:454,m:1050},
      {n:"Megan",l:17,c:548,m:950},
      {n:"Rhys",l:16,c:707,m:900},
      {n:"Ana",l:14,c:540,m:800}
    ] as x}
      <box gap={1}>
        <row align="center" justify="between">
          <text weight="medium">{x.n} · Nv. {x.l}</text>
          <text color="secondary" size="xs" tabularNums>{x.m-x.c} EXP restantes</text>
        </row>
        <box background="surface-tertiary" height="8px" radius="full" clip>
          <box background="#5285b6" width={`${100*x.c/x.m}%`} height="100%" radius="full"/>
        </box>
        <caption>{x.c}/{x.m} EXP</caption>
      </box>
    {/each}
  </box>
  <caption>Las ganancias totales incluyen la EXP propia de los encuentros y, cuando corresponde, el bono PARTY del 40 % de la EXP de combate de Take. Ningún personaje ha alcanzado todavía su próximo umbral; sus niveles permanecen iguales.</caption>
</box>

**Rhys:** ¡Me faltan menos de doscientas EXP para el nivel 17!

**Take:** ¡¡¡EXACTAMENTE!!! ¡Y esta vez el Sistema te avisará apenas lo consigas!

**Ana:** ¡Yo también estoy cerca del quince!

**Gareth:** Antes habrá que salir vivos de este lugar.

**Take:** Buen punto.

---

## 16:36:15 — ¡El pasillo guarda algo más!

Take dirige Observe VI hacia el fondo.

Una estrecha galería continúa unos metros más allá del almacén.

Hay marcas de herramientas sobre la roca.

Y en el suelo...

Una pequeña losa rectangular.

Tiene un borde ligeramente levantado.

**THE GAMER:** *«Posible placa de presión».*

Take ordena detenerse.

**Take:** ¡¡¡NADIE AVANCE!!!

Gareth levanta el escudo.

Megan retrocede un paso.

Rhys se coloca junto a Ana.

Take examina la losa desde una posición segura.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **OBSERVE VI — AMENAZA INESPERADA**

  | Elemento | Resultado |
  |---|---|
  | Ubicación | Pasillo posterior del almacén |
  | Dispositivo | Placa de presión probable |
  | Activación | Peso sobre la losa |
  | Mecanismo asociado | No visible |
  | Pasillo más allá | Continúa |
  | Presencia enemiga | No descartada |

  <divider/>
  **Nuevo sonido detectado**

  Desde el fondo de la galería llega una sucesión de golpes.

  *¡TAC... TAC... TAC!*

  No parecen proceder del mecanismo de la trampilla.

  **Observe VI:** movimiento fuera de la línea visual. Identidad desconocida.
</box>

**Take (pensando):** *¡Papi, sabía que no debíamos dar la misión por terminada!*

**THE GAMER:** *«Correcto. Hay una posible trampa y una presencia todavía sin identificar. La operación de aseguramiento queda detenida en este punto crítico».*

---

## ¡Inventario: no olvidamos los cuerpos!

<box border radius="xl" padding={3} gap={3}>
  **REGISTRO DE RECOLECCIÓN — FRESNO OSCURO**

  | Sector | Cuerpos pendientes |
  |---|---:|
  | Dos patrulleros occidentales | 2 |
  | Comandante y guardias centrales | 3 |
  | Operador rúnico | 1 |
  | Guardia del almacén | 1 |
  | Transportista | 1 |
  | **Total pendiente** | **8** |

  **Plan confirmado:** inspección física completa, Tasación V sobre objetos de interés, ingreso al INVENTORY IV y Botín por Disolución sobre restos elegibles.

  <text color="secondary" size="sm">Parte del equipo del comandante ya fue recuperado; no se recogerá otra vez. La pieza rúnica del operador, su bolsa de herramientas y la bolsa del transportista siguen pendientes de inspección.</text>
</box>

**Take:** ¡Papi, no me hagas olvidar ni uno! Si descubrimos más enemigos, incrementamos el registro y después hacemos una recolección completa.

**THE GAMER:** *«Entendido. No se declarará el campamento completamente asegurado mientras queden sectores sin explorar».*

---

## Estado de la PARTY — 16:36:20

<box border radius="lg" padding={3} gap={3}>
  | Personaje | Nivel | EXP actual | Estado |
  |---|---:|---:|---|
  | Take | 38 | 444/4.850 | HP 509/532 |
  | Gareth | 19 | 454/1.050 | Herida leve, −7 HP |
  | Megan | 17 | 548/950 | Fatiga mágica |
  | Rhys | 16 | 707/900 | MP bajo |
  | Ana | 14 | 540/800 | Fatiga mágica |

  **Ubicación:** almacén subterráneo, frente al pasillo posterior.

  **Enemigos de esta fase:** tres derrotados.

  **Peligros:** posible placa de presión, movimiento desconocido en la galería y estructura dañada sobre el almacén.

  **Mensajería de PARTY I:** expirada a las 16:35. La coordinación continúa mediante voz y señales directas.
</box>

## ¿Qué hacemos ahora?

<box gap={2}>
  {#each [
    {n:"1",t:"¡OBSERVE VI + TASACIÓN V SOBRE LA TRAMPA!",d:"Examinar cómo funciona la placa y buscar un mecanismo de desactivación antes de avanzar."},
    {n:"2",t:"¡TAKE, RECONOCIMIENTO SILENCIOSO!",d:"Utilizar Paso Silente I para explorar un tramo de la galería sin pisar la losa sospechosa."},
    {n:"3",t:"¡GARETH, FORMACIÓN DEFENSIVA!",d:"Conservar al equipo junto al almacén, tratar la herida de Gareth y prepararse para cualquier enemigo que aparezca."},
    {n:"4",t:"¡REVISAR EL BOTÍN DEL SUBSUELO!",d:"Registrar inmediatamente a los tres goblins y examinar la pieza rúnica y la bolsa del transportista antes de seguir."},
    {n:"5",t:"¡MACRO DE EXPLORACIÓN TOTAL!",d:"Combinar desactivación de trampas, reconocimiento de la galería y avance táctico. Detenerse si aparece un enemigo o una nueva decisión crítica."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:36:20. Subsuelo: tres goblins derrotados, posible placa de presión, movimiento desconocido al fondo. Take Nv38 444/4850; Gareth Nv19 454/1050; Megan Nv17 548/950; Rhys Nv16 707/900; Ana Nv14 540/800. Ocho cuerpos pendientes de revisión completa y Disolución, sin doble loot. QTE y ascensos inmediatos.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, habéis derrotado a los tres goblins identificados y neutralizado la alarma superior. Pero el pasillo posterior esconde una posible trampa y una presencia desconocida. La operación continúa, y los ocho cuerpos permanecen registrados para el saqueo completo al asegurar el área».*

**Hora detenida: 16:36:20 del 17 de Solalto, Año 1.**

---

**User:**

5 ( darle a los chicos pociones de MANA si es que las tengo en inventory, si ellos tiene que empiezen a consumirlas)

---

**Assistant:**

Continuaré la exploración desde la trampa del pasillo y comprobaré primero si Take o sus compañeros llevan pociones de maná. Solo descontaré las que estén realmente disponibles; después resolveré el avance con Observe, Tasación y sigilo.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 302 · ¡Reabastecimiento y exploración del túnel!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:36:20 · Almacén subterráneo</badge>
  <badge color="warning">Macro de exploración total</badge>
</row>

## 16:36:20 — ¡Papi, revisa nuestras pociones de maná!

La PARTY se encuentra frente a una galería oscura. Gareth acaba de recibir una herida leve; Megan, Rhys y Ana han gastado bastante maná durante los combates.

Take levanta una mano.

**Take:** ¡Un momento, chicos! ¡Antes de seguir, vamos a recuperar nuestras reservas mágicas!

**Megan:** ¿Con meditación? Aquí no parece el mejor sitio.

**Take:** ¡No! ¡Papi, abre INVENTORY IV y busca nuestras pociones de maná!

*¡TIN!*

**THE GAMER:** *«Consultando el inventario de Alquimia y los movimientos históricos».*

### ¡Sí tenemos pociones!

El registro anterior confirma cinco pociones menores históricas que permanecían intactas. También confirma tres pociones adicionales obtenidas posteriormente mediante gacha. La poción de calidad A fabricada por Take ya fue consumida por Megan durante un entrenamiento, por lo que no se cuenta otra vez.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text size="xs" color="secondary">INVENTORY IV · ALQUIMIA</text>
      <title size="lg">Reserva de recuperación mágica</title>
    </box>
    <badge color="success">8 registradas</badge>
  </row>
  | Tipo | Unidades |
  |---|---:|
  | Pociones de maná menores históricas | 5 |
  | Pociones MP de calidad B · gacha | 2 |
  | Poción MP menor · gacha | 1 |
  | Poción MP de calidad A fabricada | 0, ya consumida |
  | **Total disponible según movimientos conocidos** | **8** |

  <caption>Se recuperó este registro de fabricación y gacha; no hay consumos posteriores documentados en la continuidad disponible. No se recrean unidades antiguas ni se cuenta dos veces la poción A.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡PAPI, TENÍAMOS OCHO!!! ¡¿Por qué nuestros magos estaban peleando casi sin maná?!

**THE GAMER:** *«Se omitió consultar la categoría de Alquimia durante los combates. El suministro existía en el registro».*

**Take:** ¡Eso no vuelve a pasar! ¡Desde ahora revisaremos los consumibles antes de cada expedición y cuando la PARTY esté agotada!

---

## ¡Distribución de pociones!

Take extrae cuatro frascos. Antes de entregarlos, comprueba sus sellos mediante Tasación V.

**Take:** ¡Megan y Rhys, las dos de calidad B son para ustedes! ¡Ana, una menor! ¡Gareth, tú también recibirás una para recuperar el maná gastado con las técnicas defensivas!

**Gareth:** Puedo seguir luchando con el escudo, pero recuperar mi reserva mágica será útil si encontramos otro enemigo fuerte.

**Megan:** ¡Por fin! Ya estaba limitándome a ráfagas pequeñas.

**Rhys:** ¡Ahora podré volver a utilizar más magia luminosa!

**Ana:** ¡Gracias, Take!

Los cuatro consumen sus pociones tras comprobar que están selladas y en buen estado.

*¡TIN! ¡TIN! ¡TIN! ¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **RECUPERACIÓN DE MP**
    <badge color="success">4 consumidas</badge>
  </row>
  | Personaje | Poción consumida | Resultado |
  |---|---|---|
  | Gareth · Nv. 19 | Menor histórica ×1 | Recuperación parcial |
  | Megan · Nv. 17 | Calidad B ×1 | Recuperación parcial |
  | Rhys · Nv. 16 | Calidad B ×1 | Recuperación parcial |
  | Ana · Nv. 14 | Menor de gacha ×1 | Recuperación parcial |

  **Las pociones han surtido efecto.** Sus cantidades exactas de MP recuperado quedan pendientes de medición individual; no se les atribuye una restauración completa sin comprobarla.

  <divider/>
  **INVENTORY IV · Saldo posterior**

  | Tipo | Restantes |
  |---|---:|
  | Pociones de maná menores históricas | 4 |
  | Pociones MP calidad B | 0 |
  | Poción MP menor de gacha | 0 |
  | **Total** | **4** |
</box>

**THE GAMER:** *«Las reservas de maná han aumentado. Las cuatro pociones consumidas se descontaron una sola vez».*

**Take:** ¡Perfecto! ¡Ahora sí podemos explorar con más tranquilidad!

**Gareth:** Con tranquilidad, sí. Sin bajar la guardia.

**Take:** ¡Jajaja! ¡Siempre tan serio, Gareth!

---

## 16:38 — ¡Macro de exploración total!

**Take:** ¡Papi, activamos Observe VI, Tasación V y nuestras macros de exploración! ¡Primero la trampa, después el túnel!

*¡TIN!*

El grupo vuelve a formar una línea defensiva.

Gareth se sitúa delante, con el escudo preparado. Take examina la losa sospechosa desde un lateral, sin pisarla.

### ¡Observe VI descubre el mecanismo!

Bajo la placa de presión hay una pequeña palanca conectada con una cuerda.

La cuerda entra en la pared izquierda.

Take sigue el recorrido hasta encontrar tres orificios disimulados entre las piedras.

**Take:** ¡Papi, son lanzadores!

**THE GAMER:** *«Confirmado: mecanismo de proyectiles por presión».*

<box border radius="xl" padding={3} gap={2}>
  **TASACIÓN V — TRAMPA SUBTERRÁNEA**

  | Característica | Lectura |
  |---|---|
  | Tipo | Placa de presión |
  | Calidad | C |
  | Disparador | Peso sobre losa |
  | Efecto | Tres proyectiles desde muro lateral |
  | Estado | Armada |
  | Rearme | Manual |
  | Desactivación | Posible |
  | Mecanismos secundarios | No confirmados |

</box>

**Rhys:** ¡Menos mal que no avanzamos!

**Gareth:** Tres proyectiles en ese pasillo habrían sido muy peligrosos.

**Take:** ¡Pues no les daremos el gusto!

### QTE — Desactivar sin disparar

Take utiliza el cuchillo de hierro recuperado del guardia del tejado como herramienta provisional.

Introduce cuidadosamente la hoja por una abertura lateral y estabiliza el brazo del mecanismo.

*¡TIC!*

La placa se desplaza ligeramente.

**THE GAMER:** *«Resistencia inesperada. La cuerda sigue tensada».*

**Take:** ¡Gareth, mantén tu escudo frente a los orificios, por si acaso!

**Gareth:** ¡Listo!

Take vuelve a ajustar la posición del cuchillo.

*¡CLAC!*

La palanca queda bloqueada.

Después desconecta la cuerda de transmisión.

*¡TIN!*

<row align="center" justify="between">
  **QTE DE DESACTIVACIÓN**
  <badge color="success">Éxito A</badge>
</row>

La trampa queda inutilizada. Take recupera el cuchillo y verifica que la placa ya no acciona los lanzadores.

**THE GAMER:** *«Desactivación completada. EXP de Take: +12 por neutralización efectiva de una trampa nueva».*

<box border radius="lg" padding={3} gap={2}>
  **TAKE · Nivel 38**

  <row justify="between">
    <text>EXP anterior</text>
    **444/4.850**
  </row>
  <row justify="between">
    <text>EXP actual</text>
    **456/4.850**
  </row>
  <row justify="between">
    <text>Para Nv. 39</text>
    **4.394**
  </row>
</box>

---

## 16:39 — ¡Reconocimiento silencioso del pasillo!

Take señala el túnel.

**Take:** ¡Gareth, cubre nuestra retaguardia! Rhys, vigila la pared izquierda. Megan y Ana, prepárense para bloquear cualquier salida.

**Gareth:** Entendido.

**THE GAMER:** *«Paso Silente I disponible».*

Take se adelanta.

La galería desciende suavemente y gira hacia la derecha. Observa varias marcas de herramientas recientes sobre las paredes.

Al fondo aparecen dos elementos interesantes: una pequeña puerta de madera reforzada y un corredor que parece continuar en dirección al arroyo.

*¡TAC! ¡TAC! ¡TAC!*

Vuelve a escuchar el ruido misterioso.

Pero esta vez distingue su origen.

¡Alguien está golpeando una reja metálica!

Take se acerca a una esquina.

Mira con cuidado.

Y descubre...

**¡OTRO GOBLIN!**

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **OBSERVE VI — NUEVO CONTACTO**
    <badge color="warning">Nv. 17</badge>
  </row>
  **Goblin explorador de túneles**

  | Característica | Estado |
  |---|---|
  | Nivel | 17 |
  | Arma | Ballesta corta |
  | Equipo | Cuchillo, bolsa de mensajero |
  | Actividad | Intentando abrir una reja |
  | Posición | Extremo posterior de la galería |
  | Estado de alerta | Nervioso |
  | ¿Ha detectado a Take? | No |
  | HP exacto | No disponible |

  <divider/>
  **Descubrimiento:** la reja parece proteger una posible salida secundaria hacia el exterior.

  El goblin está intentando forzarla desde el interior.
</box>

**Take (pensando):** *¡Papi! ¡Ahí está el que escuchábamos! ¡Quiere escapar!*

**THE GAMER:** *«Es probable. Lleva una bolsa y está intentando abrir una salida. No se ha confirmado todavía su contenido ni su destino».*

Take observa la reja.

Una cadena con candado impide abrirla completamente.

El goblin tira de ella.

*¡CLONK!*

Después mira hacia el corredor por el que ha llegado Take.

**Take (pensando):** *¡Tenemos que interceptarlo antes de que descubra nuestra presencia!*

---

## 16:39:20 — ¡La PARTY se prepara!

Take regresa unos pasos sin hacer ruido y comunica su descubrimiento en voz baja.

**Take:** Tenemos otro goblin, nivel 17. Lleva una ballesta y una bolsa. Está intentando abrir una salida secundaria.

**Gareth:** ¿Está solo?

**Take:** Solo he confirmado uno. Todavía no sabemos qué hay tras la puerta lateral.

**Megan:** Si consigue abrir la reja, podría escapar.

**Rhys:** Y si nos detecta, puede disparar por el pasillo estrecho.

**Ana:** ¿Podemos impedir que llegue a la reja sin darle tiempo de levantar la ballesta?

**Take:** ¡Eso mismo estaba pensando!

Gareth se agacha y dibuja rápidamente una pequeña línea sobre la tierra.

**Gareth:** Yo puedo avanzar con el escudo al frente. Pero si la ballesta está cargada, necesito saber desde qué ángulo va a disparar.

**Megan:** Puedo desviar su arma durante un instante.

**Rhys:** Puedo atacar desde detrás de Gareth.

**Ana:** ¡Y yo puedo bloquearle los pies!

Take sonríe.

**Take:** ¡Excelente! ¡Lo más importante es que ustedes mismos están diseñando las maniobras!

---

## Estado de la expedición

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **PARTY · FRESNO OSCURO**
    <badge color="warning">Contacto activo</badge>
  </row>

  | Aventurero | Nivel | EXP actual | Faltan |
  |---|---:|---:|---:|
  | Take | 38 | 456/4.850 | 4.394 |
  | Gareth | 19 | 454/1.050 | 596 |
  | Megan | 17 | 548/950 | 402 |
  | Rhys | 16 | 707/900 | 193 |
  | Ana | 14 | 540/800 | 260 |

  <divider/>
  **Consumibles de maná**

  | Registro | Cantidad |
  |---|---:|
  | Antes de repartir | 8 |
  | Consumidas por la PARTY | 4 |
  | **Restantes en INVENTORY IV** | **4** |

  **Botín pendiente:** ocho cuerpos registrados para inspección completa y Disolución, además del equipo de cualquier nuevo enemigo derrotado.

  **Amenazas restantes:** explorador goblin Nv. 17, puerta lateral sin inspeccionar y posible salida secundaria por reja.

  **Trampa anterior:** desactivada.

</box>

## ¡QTE — El goblin de la reja!

El explorador vuelve a tirar del candado.

La cadena cede ligeramente.

La salida todavía no está abierta, pero podría conseguirlo.

**THE GAMER:** *«Take, estáis a corta distancia. Todavía conserváis la sorpresa».*

<box gap={2}>
  {#each [
    {n:"1",t:"¡EMBOSCADA SILENCIOSA DE LOS CINCO!",d:"Gareth intercepta la ballesta, Megan desvía el disparo, Ana controla la retirada, Rhys ataca y Take cubre el flanco."},
    {n:"2",t:"¡TAKE, ESTOCADA COMETA!",d:"Intentar inutilizar el arma del explorador con una estocada precisa antes de que pueda disparar."},
    {n:"3",t:"¡CAPTURAR AL MENSAJERO!",d:"Intentar reducirlo con vida para averiguar si transporta información sobre otros goblins. Riesgo de fuga o resistencia."},
    {n:"4",t:"¡INSPECCIONAR LA PUERTA LATERAL!",d:"Estudiar primero la puerta reforzada, dejando a Gareth vigilando al explorador."},
    {n:"5",t:"¡CERCO Y ELIMINACIÓN COORDINADA!",d:"Cerrar la retirada, desarmar al explorador y derrotarlo mediante QTE cooperativo; después inspeccionar la reja, la puerta y su bolsa."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 16:39:20. Take Nv38 EXP456/4850; Gareth Nv19 454/1050; Megan Nv17 548/950; Rhys Nv16 707/900; Ana Nv14 540/800. Cuatro pociones MP restantes; explorador Nv17 intentando abrir reja. Ocho cuerpos pendientes de loot, mantener QTE, ascensos inmediatos y ningún botín duplicado.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, los cuatro compañeros han recuperado parte de sus reservas de maná gracias a las pociones que ya poseías. Habéis desactivado la trampa de proyectiles y encontrado a un explorador que intenta abandonar el campamento por una salida oculta. La prioridad inmediata es impedir su fuga sin descuidar la puerta lateral ni el botín pendiente».*

**Hora detenida: 16:39:20 del 17 de Solalto, Año 1.**

---

**User:**

THE GAMER: Elijo 5 — ¡CERCO Y ELIMINACIÓN COORDINADA!. Continuar desde 17 de Solalto Año 1, 16:39:20. Take Nv38 EXP456/4850; Gareth Nv19 454/1050; Megan Nv17 548/950; Rhys Nv16 707/900; Ana Nv14 540/800. Cuatro pociones MP restantes; explorador Nv17 intentando abrir reja. Ocho cuerpos pendientes de loot, mantener QTE, ascensos inmediatos y ningún botín duplicado.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 303 · ¡El último mensajero del Fresno Oscuro!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:39:20 · Galería subterránea</badge>
  <badge color="warning">Dragon Mode · Combate táctico</badge>
</row>

## 16:39:20 — ¡¡¡CERCO Y ELIMINACIÓN COORDINADA!!!

El explorador goblin de nivel 17 continúa forcejeando con la reja.

*¡CLONK! ¡CLONK!*

A su espalda, el grupo de cinco aventureros permanece oculto tras una curva del túnel.

**Take (pensando):** *Papi, ¡este será un combate de equipo! Quiero que Gareth dirija la formación y que Rhys tenga la oportunidad de realizar el ataque decisivo.*

**THE GAMER:** *«Objetivo confirmado: goblin explorador, nivel 17. Armamento: ballesta corta cargada. Riesgo de disparo en un pasillo estrecho».*

**Take:** *¡Y nadie va a escapar antes de que recuperemos todo nuestro botín!*

Take se inclina hacia Gareth.

**Take (susurrando):** Gareth, tú al frente. Yo cubriré tu costado y bloquearé su salida. Megan, desvía la ballesta. Ana, controla sus piernas. Rhys, espera hasta tener un disparo limpio.

**Gareth:** Entendido. ¡A mi señal!

---

## 16:39:25 — ¡El explorador descubre al equipo!

Gareth avanza con el escudo levantado.

Su bota pisa una piedra suelta.

*¡CRAC!*

El goblin se gira.

**Goblin explorador:** ¡¡¡GRAAAKH!!!

¡LEVANTA LA BALLESTA!

**Gareth:** ¡¡¡ESCUDOS!!!

*¡THUNK!*

El virote golpea el borde del escudo.

La fuerza hace retroceder ligeramente el brazo de Gareth.

**THE GAMER:** *«Ataque bloqueado. Sin pérdida de HP».*

El goblin intenta alcanzar un segundo virote.

**Take:** ¡¡¡MEGAN, AHORA!!!

**Megan:** ¡¡¡RÁFAGA CORTA!!!

*¡FUUUSH!*

Una corriente lateral golpea la ballesta.

El arma se inclina.

El explorador pierde el virote que intentaba cargar.

**Ana:** ¡¡¡CORRIENTE ACUÁTICA!!!

El agua se extiende alrededor de sus tobillos.

El enemigo intenta retroceder hacia la reja, pero resbala y golpea la pared.

**Take:** ¡¡¡RHYS, ES TU MOMENTO!!!

Rhys levanta ambas manos.

La luz comienza a concentrarse entre sus dedos.

**Rhys:** ¡¡¡PROYECTIL LUMINOSO!!!

*¡FIIISH!*

El disparo alcanza al explorador en el hombro.

El goblin cae de rodillas.

Sin embargo, todavía tiene su cuchillo.

¡SE LANZA CONTRA RHYS!

**THE GAMER:** *«¡Contraataque inesperado!»*

Take intercepta el brazo enemigo con el asta de su lanza.

*¡CLANG!*

**Take:** ¡¡¡NO TAN RÁPIDO!!!

Gareth se adelanta y golpea al goblin con el escudo.

El enemigo queda desequilibrado.

**Gareth:** ¡Rhys, termina esto!

Rhys prepara una segunda descarga.

Esta vez concentra el hechizo con ambas manos para evitar dispersar la energía.

**Rhys:** ¡¡¡PROYECTIL LUMINOSO: DISPARO CONCENTRADO!!!

*¡SHIIING!*

El proyectil impacta directamente.

El explorador cae al suelo.

Su ballesta se desliza sobre las piedras.

No vuelve a levantarse.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **QTE — EMBOSCADA DE LOS CINCO**
    <badge color="success">Victoria S</badge>
  </row>
  | Participante | Contribución |
  |---|---|
  | Gareth | Bloqueo y desestabilización |
  | Megan | Interrupción de ballesta |
  | Ana | Control del movimiento |
  | Take | Bloqueo del contraataque |
  | Rhys | Golpe de gracia |

  <divider/>
  **Resultado del combate**

  | Indicador | Estado |
  |---|---|
  | Explorador goblin Nv. 17 | Derrotado |
  | Fuga | Impedida |
  | Heridos nuevos | Ninguno |
  | Ballesta | Recuperable |
  | Bolsa del mensajero | Intacta |
  | Reja | Continúa cerrada |

</box>

**Rhys:** ¡¡¡LO CONSEGUÍ!!!

**Ana:** ¡¡¡RHYS, FUISTE TÚ!!!

**Megan:** Muy buen disparo. Esta vez mantuviste la concentración incluso después del primer impacto.

Gareth baja el escudo.

**Gareth:** Y no disparaste hasta que tuviste un ángulo seguro. Bien hecho.

Rhys sonríe, todavía respirando con dificultad.

**Rhys:** ¡Take! ¡Cada vez me resulta más fácil mantener la luz concentrada!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESA ES LA IDEA, BROTHER!!!

---

## 16:40 — ¡¡¡LEVEL UP DE RHYS!!!

*¡TIIIIIIIIIN!*

Una notificación aparece ante Take.

<box border radius="xl" padding={3} gap={3}>
  <box align="center" gap={1}>
    <icon name="sparkles" color="success" size="2xl"/>
    <text color="secondary" weight="medium">THE GAMER · PARTY GROWTH</text>
    <title size="2xl">¡RHYS, NIVEL 17!</title>
    <text color="secondary" size="sm">Especialización: magia luminosa</text>
  </box>
  <divider/>
  **Liquidación de EXP**

  | Concepto | EXP |
  |---|---:|
  | EXP propia de Rhys por combate decisivo | +136 |
  | Bono Gamer's Party Growth I | +60 |
  | **Ganancia total Rhys** | **+196** |

  | Progresión | EXP |
  |---|---:|
  | Antes · Nv. 16 | 707/900 |
  | Umbral Nv. 17 | 900 |
  | Excedente conservado | 3 |
  | **Ahora · Nv. 17** | **3/950** |

  <divider/>
  **Recompensas de nivel**

  | Mejora | Ganancia |
  |---|---:|
  | Todos los atributos base | +1 |
  | INT adicional | +1 |
  | HP máximo | +11 |
  | MP máximo | +11 |
  | Puntos libres | +2 |

  <caption>El excedente de 3 EXP pasa al siguiente nivel. No se restaura automáticamente el MP gastado durante el combate.</caption>
</box>

**Take (pensando):** *¡¡¡PAPI!!! ¡¡¡AHORA SÍ!!! ¡¡¡LOS CHICOS ESTÁN LEVEANDO!!!*

**THE GAMER:** *«Rhys ha alcanzado el nivel 17 mediante experiencia propia y el bono de crecimiento compartido. Ascenso aplicado inmediatamente».*

### EXP actual de toda la PARTY

La experiencia de Take por este combate es de **150 EXP**, incluida la bonificación de crecimiento correspondiente. Los cuatro compañeros reciben el bono compartido de 60 EXP por participar dentro del alcance permitido.

| Personaje | EXP ganada | Nivel actual | EXP actual | Faltan |
|---|---:|---:|---:|---:|
| Take | +150 | 38 | 606/4.850 | 4.244 |
| Gareth | +155 | 19 | 609/1.050 | 441 |
| Megan | +145 | 17 | 693/950 | 257 |
| Rhys | +196 | **17** | 3/950 | 947 |
| Ana | +160 | 14 | 700/800 | 100 |

**Take:** ¡Ana, te faltan solamente cien EXP para el nivel quince!

**Ana:** ¡¡¡QUÉ EMOCIÓN!!! ¡Yo también quiero aprender técnicas nuevas!

**Gareth:** Y Rhys ya nos ha alcanzado en nivel, Megan.

**Megan:** Lo sé. Eso significa que tendremos que esforzarnos más.

**Rhys:** ¡Jajaja! ¡Ahora estoy al mismo nivel que tú!

**Megan:** No confundas nivel con experiencia usando magia, Rhys.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO, COMPETENCIA SANA!!!

---

## 16:41 — ¡Loot del mensajero!

Take se arrodilla junto al explorador.

**Take:** Papi, Observe VI + Tasación V. ¡No quiero que se nos escape nada!

*¡TIN!*

<box border radius="lg" padding={3} gap={2}>
  **BOTÍN — EXPLORADOR NV. 17**

  | Objeto | Cantidad | Calidad |
  |---|---:|---|
  | Ballesta corta | 1 | C |
  | Virotes intactos | 7 | C |
  | Cuchillo de hierro | 1 | Común |
  | Bolsa de mensajero | 1 | C |
  | Monedas de cobre | 8 | Común |
  | Frasco de tinta oscura | 1 | C |
  | Documento doblado | 1 | Por identificar |

  **Estado:** objetos físicos recuperados y clasificados en INVENTORY IV.

  **Cuerpo:** pendiente de Botín por Disolución.
</box>

Take despliega el documento.

Las palabras goblin están escritas apresuradamente. Observe VI y los conocimientos lingüísticos disponibles permiten identificar algunas marcas, aunque no traducirlo todo.

El papel contiene un croquis del Fresno Oscuro y una ruta marcada hacia el noreste.

Junto a esa línea aparece un símbolo de tres lanzas cruzadas.

**Take:** *Papi... ¿otra patrulla?*

**THE GAMER:** *«La marca parece indicar un punto de encuentro. No se ha confirmado si corresponde a otro campamento, un puesto de vigilancia o un destino comercial».*

**Gareth:** ¿Qué encontraste?

**Take:** Una ruta y un símbolo militar. Puede que el comandante no trabajara completamente solo.

**Megan:** Entonces deberíamos conservar el documento para el gremio.

**Take:** ¡Y copiarlo para nuestro mapa!

---

## 16:42 — ¡La reja y la salida oculta!

Take examina la reja que el mensajero intentaba abrir.

**Observe VI.**

La cadena está deteriorada.

El candado parece relativamente reciente.

A través de los barrotes puede distinguir un túnel más estrecho que asciende hacia la superficie.

Una corriente de aire fresco entra por él.

<box border radius="lg" padding={3} gap={2}>
  **RECONOCIMIENTO — SALIDA SECUNDARIA**

  | Elemento | Resultado |
  |---|---|
  | Reja metálica | Calidad C |
  | Candado | Cerrado |
  | Cadena | Desgastada |
  | Galería posterior | Ascendente |
  | Corriente de aire | Confirmada |
  | Salida al exterior | Muy probable |
  | Enemigos visibles | Ninguno |
  | Exploración completa | Pendiente |

</box>

**Take:** ¡Entonces esta era su ruta de escape!

**THE GAMER:** *«Es la interpretación más probable. Pero no has comprobado dónde termina».*

Gareth examina el candado.

**Gareth:** Podemos asegurar esta reja y evitar que alguien más utilice el túnel.

**Take:** Sí. Por ahora no la abriremos. Primero quiero examinar esa puerta lateral que dejamos atrás.

Gareth coloca un pequeño testigo de hilo entre la cadena y un barrote, para advertir si alguien manipula la reja después.

No altera el candado.

---

## 16:43 — ¡La puerta lateral!

El grupo retrocede hasta la puerta reforzada que Take había identificado anteriormente.

Está cerrada.

Tiene una pequeña placa de bronce cubierta de tierra.

Take utiliza Tasación V.

*¡TIN!*

**THE GAMER:** *«Objeto identificado: puerta de depósito reforzada, calidad C».*

Take limpia cuidadosamente la placa.

Aparece un símbolo parecido al que figura en el documento del mensajero.

**Tres lanzas cruzadas.**

**Take:** ¡Papi, es el mismo símbolo!

Ana observa el documento junto a él.

**Ana:** ¡Sí! ¡Y aquí hay un dibujo parecido a una caja!

Take vuelve a examinar la puerta.

<box border radius="xl" padding={3} gap={3}>
  **OBSERVE VI + TASACIÓN V — DEPÓSITO OCULTO**

  | Elemento | Información |
  |---|---|
  | Puerta | Reforzada, calidad C |
  | Cerradura | Mecánica |
  | Símbolo | Tres lanzas cruzadas |
  | Correspondencia con documento | Confirmada |
  | Trampa visible | No detectada |
  | Espacio interior | Existe |
  | Ocupantes | Sin confirmar |
  | Sonidos | Golpe tenue e irregular |
  | Contenido | Desconocido |

  <divider/>
  **Hallazgo adicional**

  Una pequeña ranura situada junto a la cerradura tiene unas dimensiones semejantes a la llave ennegrecida recuperada del comandante.

  **Compatibilidad probable. Uso no comprobado.**
</box>

**Take:** ¡Otra vez la llave del comandante!

**Rhys:** ¿Y si dentro están las armas que utilizaban los goblins?

**Megan:** O los documentos de sus rutas.

**Ana:** O algún prisionero...

Gareth se aproxima y escucha junto a la puerta.

*¡TAC... TAC...!*

Después silencio.

**Gareth:** Hay algo dentro. No sé si es una persona o algún mecanismo.

Take retrocede un paso.

**Take:** ¡Entonces no vamos a abrirla sin preparar antes la formación!

---

## 16:43:30 — ¡Registro de recolección!

**THE GAMER:** *«La exploración de esta sección ha revelado un nuevo enemigo, una salida secundaria y un depósito oculto. La misión todavía no puede declararse completada».*

<box border radius="xl" padding={3} gap={3}>
  **CUERPOS PENDIENTES DE DISOLUCIÓN**

  | Sector | Cantidad |
  |---|---:|
  | Patrulleros occidentales | 2 |
  | Comandante y guardias centrales | 3 |
  | Operador y goblins del almacén | 3 |
  | Explorador de la reja | 1 |
  | **Total** | **9** |

  <divider/>
  **Recolección pendiente**

  | Actividad | Estado |
  |---|---|
  | Equipo del comandante | Recuperado |
  | Bolsa del mensajero | Recuperada |
  | Otros cuerpos | Revisión completa pendiente |
  | Botín por Disolución | 9 cuerpos por procesar |
  | Depósito lateral | Cerrado |
  | Ruta exterior secundaria | Sin explorar |

  <caption>Los objetos ya recuperados no se obtendrán nuevamente al revisar los cuerpos.</caption>
</box>

**Take (pensando):** *¡Papi, recuerda el botín de los nueve cuerpos! Al terminar quiero aplicar nuestra macro completa de saqueo.*

**THE GAMER:** *«Registrado. La recolección total queda pendiente hasta asegurar las zonas desconocidas».*

---

## Estado de partida — 16:43:30

<box border radius="xl" padding={3} gap={3}>
  **PARTY — NIVELES Y EXPERIENCIA**

  | Personaje | Nivel | EXP | Para subir |
  |---|---:|---:|---:|
  | Take | 38 | 606/4.850 | 4.244 |
  | Gareth | 19 | 609/1.050 | 441 |
  | Megan | 17 | 693/950 | 257 |
  | Rhys | **17** | 3/950 | 947 |
  | Ana | 14 | 700/800 | 100 |

  <divider/>
  **Suministros y estado**

  | Elemento | Situación |
  |---|---|
  | HP de Take | 509/532 |
  | Gareth | Herida leve anterior |
  | Megan, Rhys y Ana | MP recuperado parcialmente, con nuevo gasto |
  | Pociones MP restantes | 4 |
  | Enemigos visibles activos | Ninguno |
  | Puerta lateral | Cerrada, contenido desconocido |
  | Reja exterior | Cerrada |
  | Incendio del edificio | Extinguido |
  | Botín por Disolución I | 68 % |

</box>

## ¡Una última puerta!

Take sostiene la llave ennegrecida.

Del otro lado vuelve a escucharse un golpe.

*¡TAC!*

Ana mira a Take.

**Ana:** ¿Vamos a abrirla?

**Take:** ¡Primero quiero saber qué hay detrás!

<box gap={2}>
  {#each [
    {n:"1",t:"¡ABRIR CON LA LLAVE DEL COMANDANTE!",d:"Probar la llave ennegrecida y abrir la puerta con Gareth cubriendo el acceso. QTE de seguridad."},
    {n:"2",t:"¡OBSERVE VI: INSPECCIÓN PROFUNDA!",d:"Analizar la puerta, el símbolo y los sonidos antes de intentar abrirla."},
    {n:"3",t:"¡REVISAR LA SALIDA SECUNDARIA!",d:"Explorar cuidadosamente el túnel ascendente antes de entrar al depósito."},
    {n:"4",t:"¡LOOT TOTAL DE LOS NUEVE CUERPOS!",d:"Regresar a las zonas aseguradas y ejecutar la macro de recolección y Disolución, manteniendo vigilancia sobre la puerta."},
    {n:"5",t:"¡OPERACIÓN FINAL DEL CAMPAMENTO!",d:"Combinar reconocimiento del depósito, apertura vigilada, exploración de la salida y, una vez despejada el área, recuperación completa del botín de los nueve cuerpos."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año1, 16:43:30. Take Nv38 606/4850, Gareth Nv19 609/1050, Megan Nv17 693/950, Rhys Nv17 3/950, Ana Nv14 700/800. Cuatro pociones MP restantes. Nueve cuerpos pendientes de Disolución. Puerta lateral con símbolo de tres lanzas y posible llave del comandante. Mantener QTE, botín sin duplicar y ascensos inmediatos.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, el explorador ha sido derrotado y Rhys ha ascendido al nivel 17. Habéis descubierto una salida secundaria y un depósito relacionado con el símbolo de las tres lanzas. El campamento parece cada vez más organizado de lo que indicaban sus puestos exteriores. La exploración continúa».*

**Hora detenida: 16:43:30 del 17 de Solalto, Año 1.**

---

**User:**

1 2 3 4

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 304 · ¡Las tres lanzas cruzadas y el gran saqueo!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>16:43:30 · Fresno Oscuro</badge>
  <badge color="success">Exploración combinada</badge>
</row>

## 16:43:30 — ¡Papi, vamos a terminar de limpiar este campamento!

Take sostiene la llave ennegrecida del comandante goblin.

Frente a él está la puerta reforzada con el símbolo de las tres lanzas cruzadas.

A su espalda aguardan Gareth, Megan, Rhys y Ana.

**Take:** ¡Chicos, haremos las cuatro cosas! Primero inspeccionaremos la puerta. Después comprobaremos la salida secundaria, abriremos el depósito y, finalmente, ¡saquearemos absolutamente todos los goblins que hemos derrotado!

**Rhys:** ¡¿Todos?!

**Take:** ¡TODOS! ¡Armas, monedas, herramientas, materiales, documentos y cualquier cosa útil!

**Megan:** Espero que INVENTORY tenga espacio.

**Take:** ¡JAJAJA! ¡Para eso tenemos INVENTORY IV!

*¡TIN!*

**THE GAMER:** *«Macro combinada activada: Observe VI + Tasación V + Reconocimiento + Loot + Botín por Disolución I. Cada objeto tendrá un único registro de ingreso».*

---

## 16:44 — ¡Observe VI: el secreto de la puerta!

Take examina la cerradura.

La puerta presenta varias marcas de golpes, pero no parece haber sido forzada recientemente.

**Take:** Observe VI. ¡Inspección profunda!

Unas líneas azules recorren las bisagras y el marco.

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **OBSERVE VI + TASACIÓN V**

  <row align="center" justify="between">
    **Depósito de las Tres Lanzas**
    <badge>Calidad C</badge>
  </row>

  | Característica | Resultado |
  |---|---|
  | Material | Madera endurecida y hierro |
  | Cerradura | Mecánica reforzada |
  | Llave del comandante | Compatible |
  | Alarma de apertura | No detectada |
  | Trampa en bisagras | No detectada |
  | Personas en el interior | Una presencia probable |
  | Objetos | Varias cajas y un arcón |
  | Sonido metálico | Procede del interior |

  **Conclusión:** abrir con la llave parece menos arriesgado que forzar la puerta.

  <text color="secondary" size="sm">La inspección no permite descartar por completo mecanismos ocultos dentro de la habitación.</text>
</box>

**Ana:** ¡Entonces sí hay alguien detrás!

**Gareth:** Prepararé el escudo por si nos recibe con un arma.

**Take:** ¡Bien! Pero primero revisemos la otra salida. No quiero que alguien nos sorprenda por detrás.

---

## 16:45 — ¡Exploración de la salida secundaria!

El equipo regresa hasta la reja donde había sido derrotado el explorador.

Take observa el candado.

**Take:** Papi, ¿podemos averiguar adónde conduce sin abrirlo?

**THE GAMER:** *«La galería asciende hasta una abertura iluminada por luz natural. La observación desde aquí es parcial».*

Megan dirige una corriente suave a través de los barrotes.

El aire regresa cargado de olor a vegetación húmeda.

**Megan:** Hay una salida real. No parece desembocar en otra cámara cerrada.

Take observa la inclinación del túnel y compara su orientación con el mapa del campamento.

*¡TIN!*

### ¡Cartografía de la ruta de escape!

<box border radius="lg" padding={3} gap={2}>
  **RUTA SUBTERRÁNEA POSTERIOR**

  | Elemento | Resultado |
  |---|---|
  | Dirección | Noreste |
  | Tipo de galería | Túnel excavado |
  | Destino | Abertura exterior confirmada visualmente |
  | Conexión | Quebrada secundaria |
  | Reja | Cerrada |
  | Trampas visibles | Ninguna en el tramo observado |
  | Otros goblins | No detectados |

</box>

Take pide a Gareth y Rhys que mantengan vigilada la reja mientras él vuelve brevemente a la superficie por el acceso principal, utilizando el mapa y las referencias del terreno para localizar la abertura.

Tras unos minutos de reconocimiento entre los árboles, encuentra una salida estrecha cubierta por raíces.

No hay guardias visibles.

Un pequeño montón de pisadas antiguas y recientes confirma que el lugar fue utilizado.

**Take (pensando):** *¡Papi, es una vía de evacuación!*

**THE GAMER:** *«Ruta exterior identificada. No se detectan enemigos en el entorno inmediato. La exploración no garantiza que no existan patrullas más alejadas».*

Take marca discretamente la ubicación para su cartografía.

**Take:** ¡Perfecto! ¡Ya sabemos por dónde intentaban escapar!

---

## 16:48 — ¡La llave del comandante!

Los cinco vuelven a reunirse frente a la puerta reforzada.

Gareth adopta una posición defensiva.

Megan prepara una corriente de viento.

Rhys sostiene una pequeña esfera luminosa.

Ana mantiene las manos cerca del suelo.

Take introduce la llave.

*¡CLIC!*

Gira lentamente.

*¡CLONK!*

La cerradura se abre.

**Take:** ¡Funciona!

### QTE — Apertura vigilada

Gareth empuja la puerta con el escudo, sin colocarse directamente frente a la abertura.

*¡CRRRR!*

La madera se desplaza.

En el interior hay un pequeño depósito con cajas, un arcón y varios estantes.

Pero también...

**¡UNA PERSONA ENCADENADA!**

Un hombre adulto, con ropa de viajero y el rostro cansado, permanece sentado junto a una pared.

Al escuchar la puerta, levanta las manos instintivamente.

**Desconocido:** ¡Esperen! ¡No soy uno de ellos!

Ana abre los ojos.

**Ana:** ¡Take! ¡Hay un prisionero!

**Take:** Tranquilo. Somos aventureros. Hemos derrotado a los goblins del campamento.

El hombre mira a Gareth.

Después observa a los demás.

**Desconocido:** ¿De verdad... han derrotado al comandante?

**Gareth:** Sí. Pero necesitamos saber si hay otros enemigos aquí.

**Desconocido:** No he visto ninguno más entrar en esta habitación. Los demás estaban en el almacén y el túnel.

Take mantiene Observe VI activo.

<box border radius="lg" padding={3} gap={2}>
  <row align="center" justify="between">
    **OBSERVE VI — DESCONOCIDO**
    <badge color="success">No hostil</badge>
  </row>

  | Característica | Lectura |
  |---|---|
  | Especie | Humano |
  | Edad aparente | Adulto |
  | Condición | Cansancio y heridas leves |
  | Restricción | Cadena con candado |
  | Arma visible | Ninguna |
  | Conducta | Cooperativa |
  | Identidad | Desconocida |

</box>

Take utiliza la llave del comandante para examinar el candado de la cadena.

No encaja.

Sin embargo, Gareth encuentra una llave pequeña colgada de un gancho junto a los estantes.

*¡CLIC!*

Las cadenas se abren.

**Desconocido:** Gracias... Pensé que nunca saldría de aquí.

**Take:** ¿Cómo te llamas?

**Desconocido:** Mi nombre es **Tomas Veln**. Transportaba mercancías entre aldeas. Me capturaron cuando intenté cruzar el Fresno Oscuro.

**Take:** ¿Y por qué te tenían encerrado?

Tomas mira hacia el arcón.

**Tomas:** Creo que querían obligarme a revelar qué comerciantes utilizan los caminos del norte.

Gareth intercambia una mirada con Take.

**Gareth:** Entonces estaban investigando las rutas comerciales.

**Tomas:** Sí. Y escuché varias veces mencionar algo que llamaban *Las Tres Lanzas*.

**Take:** ¡Justamente encontramos ese símbolo!

**Tomas:** No sé qué significa. Pero el comandante recibía instrucciones y enviaba mensajeros hacia el noreste.

**THE GAMER:** *«Información testimonial. La existencia de una organización mayor todavía requiere verificación».*

Take ayuda a Tomas a ponerse de pie.

**Take:** Quédate cerca de nosotros. Terminaremos de revisar el lugar y después saldremos.

---

## 16:51 — ¡El arcón de las Tres Lanzas!

Take inspecciona el resto del depósito.

Hay un arcón reforzado y varias cajas de suministros.

**Observe VI + Tasación V.**

*¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **DEPÓSITO DEL CAMPAMENTO**

  | Objeto | Cantidad | Calidad |
  |---|---:|---|
  | Arcón de madera reforzada | 1 | C |
  | Hierro en barras cortas | 4 | C |
  | Cuero curtido | 3 piezas | C |
  | Cuerda resistente | 2 rollos | C |
  | Herramientas de reparación | 1 conjunto | C |
  | Sacos de alimentos | 3 | Estado por revisar |
  | Documentos de rutas | 2 | Información |
  | Placa rúnica de repuesto | 1 | C+ |

  <divider/>
  **Contenido del arcón**

  Tras revisar y abrir su cerradura sencilla:

  | Recompensa | Cantidad |
  |---|---:|
  | Monedas de cobre | 86 |
  | Monedas de plata | 2 |
  | Núcleo rúnico menor | 1 |
  | Fragmentos de hierro refinado | 6 |

  **Estado:** botín recuperado y clasificado en INVENTORY IV, salvo los alimentos, cuya conservación debe verificarse antes de guardarlos como consumibles.
</box>

**Take (pensando):** *¡Papi, hierro refinado! ¡Eso podría servirnos para fabricar nuestra propia lanza!*

**THE GAMER:** *«Material compatible con futuras prácticas de herrería. No es suficiente por sí solo para garantizar un arma superior».*

**Take:** ¡Pero ya estamos reuniendo materiales! ¡Eso es lo importante!

Ana examina los documentos.

**Ana:** Aquí hay un listado de mercancías.

**Tomas:** Algunas parecen corresponder a caravanas desaparecidas.

**Take:** Entonces guardaremos las pruebas para el gremio.

---

## 16:54 — ¡¡¡EL GRAN SAQUEO DE LOS NUEVE GOBLINS!!!

Take reúne a sus compañeros en el almacén, ahora sin enemigos visibles.

**Take:** ¡Chicos, comenzó la mejor parte de nuestras expediciones!

**Rhys:** ¿La celebración?

**Take:** ¡¡¡EL LOOT!!!

Megan se lleva una mano a la frente.

**Megan:** Debí imaginarlo.

**Gareth:** Mientras no olvides que debemos regresar antes de que anochezca.

**Take:** ¡Trato hecho!

### ¡Macro LOOT TOTAL!

Los cinco recorren sistemáticamente los sectores del campamento.

Take inspecciona cada cuerpo mediante Observe VI y Tasación V.

Gareth recoge las armas.

Rhys clasifica los proyectiles.

Megan recupera herramientas y componentes.

Ana revisa bolsas, monedas y pequeños materiales.

El Sistema evita registrar dos veces los objetos previamente guardados.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **RECOLECCIÓN DE LOS NUEVE CUERPOS**
    <badge color="success">9/9 revisados</badge>
  </row>

  | Sector | Cuerpos | Resultado |
  |---|---:|---|
  | Sendero occidental | 2 | Revisión completa |
  | Patio central | 3 | Revisión final completada |
  | Almacén subterráneo | 3 | Revisión completa |
  | Explorador de la reja | 1 | Revisión final completada |
  | **Total** | **9** | **Completado** |

  <divider/>
  **Botín nuevo de los cuerpos, sin duplicar lo anterior**

  | Material u objeto | Cantidad |
  |---|---:|
  | Lanzas goblin comunes | 4 |
  | Cuchillos y hojas cortas | 3 |
  | Ballesta adicional deteriorada | 1 |
  | Virotes recuperables | 11 |
  | Cuero y correas reutilizables | 5 piezas |
  | Componentes de trampas | 6 |
  | Monedas de cobre | 37 |
  | Herramientas menores | 3 |
  | Fichas de patrulla | 2 |

  <caption>La lanza C+ del comandante, el brazal, las monedas ya recuperadas, la primera ballesta del mensajero y los objetos obtenidos durante los combates no se contabilizan otra vez.</caption>
</box>

**Take:** ¡¡¡JAJAJA!!! ¡¡¡NUEVE DE NUEVE!!! ¡¡¡ESO ES SAQUEAR BIEN!!!

**THE GAMER:** *«Inspección física completada. Procede Botín por Disolución».*

---

## 17:03 — ¡Botín por Disolución I!

Take reúne los restos elegibles en una zona discreta, lejos de Tomas y del depósito.

Activa la habilidad.

*¡FSSSH!*

El primer cuerpo se descompone en partículas de energía.

El segundo también.

En el tercer intento, Take debe corregir la circulación del maná para estabilizar la conversión.

La secuencia continúa.

*¡TIN! ¡TIN! ¡TIN!*

<box border radius="xl" padding={3} gap={3}>
  **BOTÍN POR DISOLUCIÓN I**

  | Indicador | Resultado |
  |---|---:|
  | Cuerpos procesados | 9/9 |
  | Conversiones completadas | 9 |
  | Esencias Goblin C adicionales | 4 |
  | Residuos materiales menores | 3 |
  | Conversiones sin producto útil | 2 |
  | Cuerpos pendientes | **0** |

  <divider/>
  <row justify="between" align="center">
    **Progreso de habilidad**
    **68 % → 76 %**
  </row>
  <box background="surface-tertiary" height="8px" radius="full" clip>
    <box background="#6594c5" height="100%" width="76%" radius="full"/>
  </box>
  <caption>Las nueve conversiones retiraron los restos. La repetición sobre la misma especie produjo progreso decreciente y no garantizó una esencia por cuerpo.</caption>
</box>

**Take (pensando):** *¡Papi, ya estamos en 76 %! ¡Cada vez más cerca de evolucionar Disolución!*

**THE GAMER:** *«Correcto. La habilidad conserva su nivel I hasta alcanzar el requisito de evolución».*

---

## 17:08 — ¡Recuento general de la expedición!

El equipo vuelve a reunirse frente al edificio central.

Tomas permanece sentado sobre una caja, descansando.

Take abre el registro de INVENTORY.

<box border radius="xl" padding={3} gap={3}>
  **BOTÍN RELEVANTE DEL CAMPAMENTO**

  <row align="center" justify="between">
    **<icon name="coins" inline/> Monedas obtenidas en esta fase**
    **2 platas · 131 cobres**
  </row>

  <divider/>
  **Equipo y materiales destacados**

  | Objeto | Estado |
  |---|---|
  | Lanza larga del comandante C+ | Recuperada |
  | Brazal de Eco C+ | Recuperado, dañado |
  | Placa rúnica de repuesto C+ | Recuperada |
  | Núcleo rúnico menor | Recuperado |
  | Barras cortas de hierro C | ×4 |
  | Fragmentos de hierro refinado | ×6 |
  | Cuero curtido C | ×3 |
  | Esencias Goblin C nuevas | ×4 |
  | Documentos de las Tres Lanzas | Conservados |

  **Inventario:** nuevos materiales clasificados para Herrería, Encantamiento, Alquimia, Supervivencia y Botín.

  <text color="secondary" size="sm">Las cantidades de esta tabla corresponden al depósito y a los nueve cuerpos revisados, sin incluir otra vez el botín de encuentros anteriores.</text>
</box>

**Take:** ¡Papi, tenemos material para comenzar a investigar una lanza propia!

**THE GAMER:** *«Y también componentes suficientes para estudiar la tecnología rúnica de los goblins. La fabricación de un arma requerirá herramientas, práctica y una receta viable».*

**Take:** ¡Perfecto! ¡Lo haremos cuando regresemos a Cernova!

---

## 17:09 — ¡Un último descubrimiento!

Tomas se aproxima a Take.

**Tomas:** Hay algo más que deberías saber.

**Take:** ¿Qué cosa?

**Tomas:** Los goblins hablaban de un lugar al noreste. No entendí su nombre, pero decían que los mensajeros debían llegar antes de que cambiara la guardia.

Gareth frunce el ceño.

**Gareth:** ¿Entonces este campamento no era el principal?

**Tomas:** No puedo asegurarlo. Solo sé que recibían órdenes y enviaban informes.

Take recuerda el documento recuperado del explorador.

**Las tres lanzas cruzadas.**

**THE GAMER:** *«Nueva línea de investigación: posible red de puestos goblins. La información no confirma cuántos campamentos existen ni quién los dirige».*

**Take (pensando):** *Papi... ¡creo que acabamos de descubrir algo bastante más grande que un simple campamento!*

---

## ¡Experiencia de exploración!

*¡TIN!*

La investigación del depósito, la apertura del acceso y la identificación de la ruta exterior producen progreso por descubrimientos nuevos.

<box border radius="lg" padding={3} gap={2}>
  **EXP NUEVA**

  | Personaje | Ganancia | EXP actual |
  |---|---:|---:|
  | Take · Nv. 38 | +36 | **642/4.850** |
  | Gareth · Nv. 19 | +15 | **624/1.050** |
  | Megan · Nv. 17 | +18 | **711/950** |
  | Rhys · Nv. 17 | +14 | **17/950** |
  | Ana · Nv. 14 | +20 | **720/800** |

  <divider/>
  **Para el siguiente nivel**

  | Personaje | EXP faltante |
  |---|---:|
  | Gareth → Nv. 20 | 426 |
  | Megan → Nv. 18 | 239 |
  | Rhys → Nv. 18 | 933 |
  | Ana → Nv. 15 | **80** |

  <caption>Estas ganancias corresponden a tareas nuevas de exploración y aseguramiento, no a enemigos ya contabilizados. Ningún ascenso nuevo en esta fase.</caption>
</box>

---

## Estado de partida — 17:10

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 38</title>
    </box>
    <badge color="success">Campamento asegurado</badge>
  </row>

  | Parámetro | Estado |
  |---|---|
  | EXP | 642/4.850 |
  | HP | 509/532 |
  | MP | Saldo pendiente de conciliación |
  | Puntos libres | 4 |
  | INVENTORY | IV |
  | Botín por Disolución I | 76 % |
  | Pociones MP restantes | 4 |

  <divider/>
  **PARTY**

  | Compañero | Nivel | Situación |
  |---|---:|---|
  | Gareth | 19 | Herida leve, operativo |
  | Megan | 17 | Recuperación parcial de MP |
  | Rhys | 17 | Recuperación parcial de MP |
  | Ana | 14 | Recuperación parcial de MP |

  **Resultados del campamento:** comandante derrotado; sectores conocidos inspeccionados; nueve cuerpos revisados y procesados; incendio extinguido; salida secundaria localizada; prisionero liberado.

  **Nueva pista:** organización de las Tres Lanzas, posible puesto adicional al noreste.

  <caption>No hay enemigos activos detectados dentro del perímetro inspeccionado. Las zonas boscosas alejadas y la supuesta red de puestos no están despejadas.</caption>
</box>

## ¿Qué hacemos después?

<box gap={2}>
  {#each [
    {n:"1",t:"¡REGRESAR A CERNOVA Y COBRAR LA MISIÓN!",d:"Escoltar a Tomas, entregar pruebas al gremio, cobrar recompensas verificadas y revisar nuevas misiones."},
    {n:"2",t:"¡SEGUIR EL RASTRO DE LAS TRES LANZAS!",d:"Analizar documentos y explorar la ruta noreste sin atacar todavía un posible segundo campamento."},
    {n:"3",t:"¡HERRERÍA: NUESTRA PROPIA LANZA!",d:"Regresar para evaluar los materiales recuperados y diseñar un primer proyecto de lanza del Lancero Arcano."},
    {n:"4",t:"¡AUDITORÍA TOTAL DE LA PARTY!",d:"Conciliar HP, MP, atributos, puntos libres, inventario y misiones de los cinco después de la expedición."},
    {n:"5",t:"¡REGRESO COMPLETO Y PROGRESIÓN!",d:"Escoltar a Tomas hasta Cernova, entregar misión y documentos, revisar recompensas, descansar y planificar la nueva lanza y el entrenamiento de la PARTY."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 17:10. Take Nv38 EXP642/4850; Gareth Nv19 624/1050; Megan Nv17 711/950; Rhys Nv17 17/950; Ana Nv14 720/800. Campamento asegurado, nueve cuerpos procesados, Tomas Veln liberado, botín registrado, 4 pociones MP. Mantener continuidad, EXP por nivel, misiones y QTE.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, habéis asegurado el campamento, recuperado el botín de los nueve goblins pendientes, liberado a un prisionero y descubierto indicios de una organización mayor. Tus compañeros han progresado y conservan toda su EXP correctamente. Ahora podéis regresar a Cernova o continuar investigando las Tres Lanzas».*

**Hora detenida: 17:10 del 17 de Solalto, Año 1.**

---

**User:**

1 ( hicimos loot de disolucion del comandante goblin no??? debemos llevar una prueba de ke estaba aqui, la cabeza???, tambien, esta mision fue FUERTE..... Ana podra volverse aventurera con buen rango?? los demas podran subir de rango??? es algo que debemoss de averiguar, tambien debemos ver de infromar lo de las 3 lanzas al gremio, y repartir el loot entre todos, o venderlo todo y la ganacian total la dividimos)

---

**Assistant:**

La cabeza del comandante ya no puede recuperarse: su cuerpo fue procesado por Disolución. Usaré como pruebas su equipo, los documentos del campamento y el testimonio de Tomas, pero dejaré que el gremio determine cuáles acepta. También consultaré los requisitos de rango de los cinco antes de cerrar el reparto del botín.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 305 · ¡Regreso triunfal a Cernova! El futuro de los cinco aventureros</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>17:10 · Quebrada del Fresno Oscuro</badge>
  <badge color="success">Regreso al gremio</badge>
</row>

## 17:10 — ¡Papi, tenemos un problema con la cabeza del comandante!

Take contempla por última vez el campamento goblin.

A su lado, Gareth comprueba su escudo. Megan, Rhys y Ana preparan el equipaje, mientras Tomas Veln, el comerciante rescatado, descansa junto a una roca.

**Take:** ¡Papi! ¡¡¡ESPERA!!! ¿No necesitábamos llevar la cabeza del comandante como prueba de que lo derrotamos?

*¡TIN!*

**THE GAMER:** *«Revisando el registro de Botín por Disolución».*

<box border radius="lg" padding={3} gap={2}>
  **REGISTRO — COMANDANTE GOBLIN NV. 29**

  | Elemento | Estado |
  |---|---|
  | Comandante | Derrotado |
  | Cuerpo | Procesado mediante Disolución |
  | Cabeza | No conservada |
  | Lanza larga C+ | Recuperada |
  | Brazal de Eco C+ | Recuperado |
  | Documentos del campamento | Recuperados |
  | Fichas y emblemas | Recuperados |
  | Testigo presencial | Tomas Veln |
  | Registro del combate | Conservado por THE GAMER, privado |

</box>

**THE GAMER:** *«No puedes recuperar la cabeza: el cuerpo ya fue disuelto. Tampoco puedes presentar tu HUD privado como una prueba que los funcionarios puedan consultar».*

**Take:** ¡¡¡MALDICIÓN!!! ¡Nos olvidamos de reservar una prueba anatómica!

**Gareth:** Tenemos su lanza, su brazal y documentos que identifican el puesto de mando.

**Megan:** Y un testigo que estuvo encerrado allí.

**Tomas:** Yo puedo declarar ante el gremio. Vi al comandante muchas veces. Reconocería sus pertenencias.

**Take:** ¡Bien! Entonces llevaremos todo eso y preguntaremos si es suficiente.

**THE GAMER:** *«Recomendación para futuras cacerías: comprobar los requisitos de prueba antes de utilizar Disolución. Un objeto de mando o un testimonio pueden servir, pero no sustituyen automáticamente una prueba anatómica cuando el contrato la exige».*

**Take:** ¡Anotado, papi! ¡Nueva regla de loot!

---

## 17:20 — ¡Tenemos que hablar del futuro de Ana!

Mientras el grupo emprende el regreso hacia Cernova, Take camina junto a Ana.

**Take:** Anita, ¿te gustó nuestra expedición?

**Ana:** ¡Muchísimo! Aunque hubo momentos en los que pensé que nos descubrirían y tendríamos que escapar.

**Take:** Pero peleaste contra goblins, ayudaste a derrotar al comandante y apagaste el incendio. ¡Has mejorado bastante!

Ana sonríe.

**Ana:** Antes apenas podía controlar pequeñas corrientes de agua. Ahora puedo ayudar a todo el grupo.

**Take:** Justamente por eso quería preguntarte algo. ¿Te gustaría convertirte oficialmente en aventurera? No solo acompañarnos, sino conseguir tu propio rango y ascender.

Ana se detiene unos segundos.

**Ana:** Sí, Take. ¡Quiero viajar y conocer otros lugares! Pero también quiero seguir aprendiendo magia.

**Take:** ¡Una cosa no impide la otra!

**Ana:** ¿Y tú crees que podría llegar a ser una aventurera de rango alto?

**Take:** ¡Claro que podrías intentarlo! No será inmediato, pero ya has demostrado que puedes trabajar con un equipo.

**Gareth:** Tiene buen control del terreno y aprende deprisa. Necesita más experiencia defendiendo su posición si un enemigo supera nuestras líneas.

**Megan:** Y aumentar sus reservas de maná. Controlar agua durante varios combates es agotador.

**Rhys:** ¡Pero yo recuerdo cuando tampoco podía mantener dos proyectiles seguidos!

**Ana:** ¡Entonces entrenaremos juntos!

Take sonríe.

**Take (pensando):** *Papi, debemos preguntarle al gremio cómo se asciende de E a D, después a C y a rangos superiores. ¡No quiero que los chicos se queden estancados!*

---

## 18:35 — ¡¡¡GREMIO DE AVENTUREROS DE CERNOVA!!!

Las puertas del gremio están abiertas.

Algunos aventureros conversan alrededor de las mesas. Otros revisan los tablones de encargos.

La aparición de cinco aventureros cubiertos de polvo, acompañados por un comerciante rescatado, atrae varias miradas.

Take se dirige al mostrador.

**Take:** ¡¡¡GWEN!!! ¡¡¡HEMOS REGRESADO!!!

Gwen levanta la cabeza de sus documentos.

**Gwen:** ¿Take? ¿Qué ocurrió en el Fresno Oscuro?

**Take:** ¡Encontramos un campamento fortificado, derrotamos a su comandante y descubrimos una red subterránea!

Gwen deja la pluma.

**Gwen:** ¿Un campamento fortificado?

**Gareth:** Con vigilancia exterior, trampas, posiciones defensivas y un comandante armado.

**Megan:** También tenía un sistema de señales mágicas.

**Rhys:** ¡Y una salida de emergencia subterránea!

**Ana:** Rescatamos a Tomas. Lo tenían prisionero.

Tomas se adelanta.

**Tomas:** Todo eso es cierto. Me tenían encerrado en uno de los depósitos.

Gwen observa sus rostros y llama a otro empleado.

**Gwen:** Trae el registro de incidentes de los Carboneros. Esto requiere un informe formal.

---

## 18:40 — ¡Las pruebas del comandante!

Take coloca cuidadosamente varios objetos sobre el mostrador.

Primero, la lanza del veterano.

Después, el brazal de Eco.

Finalmente, el mapa, las fichas de guardia y los documentos con las tres lanzas cruzadas.

**Gwen:** ¿Dónde está el cuerpo del comandante?

**Take:** Fue procesado mediante una habilidad de recuperación de materiales. Conservamos sus pertenencias, pero no la cabeza.

Gwen frunce el ceño.

**Gwen:** Eso complica la acreditación de una recompensa que exija restos físicos. Sin embargo, las armas, documentos y el testimonio pueden demostrar la existencia del campamento.

**Take:** ¿Y la derrota del comandante?

**Gwen:** Quedará registrada como una eliminación declarada por vuestra escuadra, pendiente de validación. No voy a certificar algo que todavía no he comprobado.

Tomas señala el brazal.

**Tomas:** Ese objeto lo llevaba el jefe. Lo utilizaba cuando enviaba órdenes. Puedo identificarlo.

**Gwen:** Bien. Tu declaración será útil.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **GREMIO DE CERNOVA — INFORME DEL FRESNO OSCURO**
    <badge color="success">Informe recibido</badge>
  </row>

  | Elemento informado | Evaluación del gremio |
  |---|---|
  | Existencia de campamento fortificado | Respaldada por pruebas |
  | Comandante goblin Nv. 29 | Eliminación declarada; validación pendiente |
  | Trampas y defensas | Documentadas |
  | Red de Eco | Equipo presentado para inspección |
  | Túneles y salida secundaria | Incorporados al croquis |
  | Rescate de Tomas Veln | Testimonio recibido |
  | Símbolo de las Tres Lanzas | Investigación abierta |

  <divider/>
  **Estado de la recompensa**

  La entrega del informe queda aceptada. La liquidación monetaria del encargo y cualquier recompensa específica por el comandante requieren cotejar las condiciones originales y validar las pruebas.

  <text color="secondary" size="sm">No se genera un pago arbitrario ni se aplica una bonificación fija de EXP mientras no esté confirmada la ficha del encargo.</text>
</box>

**Take:** ¡Perfecto! ¡Prefiero que quede registrado correctamente!

---

## 18:45 — ¡¡¡LAS TRES LANZAS!!!

Gwen extiende el documento del mensajero sobre su escritorio.

Observa el símbolo.

Tres lanzas cruzadas dentro de un círculo.

Después lo compara con el croquis que Take elaboró durante la exploración.

**Gwen:** Esta marca merece atención.

**Take:** ¿La conoces?

**Gwen:** No puedo identificar todavía una organización concreta a partir de un solo símbolo. Pero coincide con las referencias a rutas y puestos que aparecen en vuestro informe.

**Gareth:** Encontramos indicios de comunicación con otro lugar hacia el noreste.

**Gwen:** Entonces debemos investigar esa ruta antes de autorizar nuevas expediciones por la zona.

**Take:** ¡Podemos encargarnos!

**Gwen:** Primero revisaremos la documentación. Habéis combatido durante horas y algunos de vosotros estáis agotados.

**Megan:** No voy a discutir eso.

Gwen ordena conservar copias del mapa y del mensaje del explorador. Los originales quedan inventariados como pruebas, sin venderlos ni destruirlos.

<box border radius="lg" padding={3} gap={2}>
  **NUEVA INVESTIGACIÓN DEL GREMIO**

  **Las Tres Lanzas — Posible red de puestos goblins**

  | Cuestión | Estado |
  |---|---|
  | Símbolo común | Confirmado en documentos |
  | Ruta al noreste | Identificada parcialmente |
  | Segundo campamento | No confirmado |
  | Organización superior | Hipótesis |
  | Próximo paso | Revisar rutas, testimonios y antecedentes |

  <text color="secondary" size="sm">Gwen no ha declarado una ciudad goblin, una invasión ni un jefe superior. Todavía faltan pruebas.</text>
</box>

---

## 18:55 — ¡¡¡GWEN, QUIERO QUE MIS COMPAÑEROS ASCIENDAN!!!

Take apoya ambas manos sobre el mostrador.

**Take:** Gwen, tengo otra pregunta. ¡Esta expedición ha sido durísima! Los chicos lucharon contra enemigos de mucho nivel, derrotaron a varios por su cuenta y me ayudaron contra el comandante.

**Gwen:** ¿Quieres solicitar una evaluación de rango?

**Take:** ¡Exactamente! ¡Y quiero saber si Ana puede convertirse oficialmente en aventurera y algún día alcanzar un rango alto!

Gwen abre el registro del gremio.

**Gwen:** Antes de nada, Take, una cosa importante: el nivel de combate y el rango gremial son diferentes. Un aventurero puede ser muy competente y continuar en un rango inferior si no ha completado las evaluaciones correspondientes.

**Take:** ¡Eso lo entiendo! ¡Pero quiero que tengan oportunidades de ascender!

### Evaluación preliminar del gremio

<box border radius="xl" padding={3} gap={3}>
  **REGISTRO DE AVENTUREROS — CERNOVA**

  | Aventurero | Rango gremial | Próximo objetivo |
  |---|---|---|
  | Take | D | Evaluación para C |
  | Gareth | E | Solicitar ascenso a D |
  | Megan | E | Solicitar ascenso a D |
  | Rhys | E | Solicitar ascenso a D |
  | Ana | Sin rango oficial | Inscripción y evaluación inicial E |

  <divider/>
  **Criterios que revisará Gwen**

  | Criterio | Evaluación |
  |---|---|
  | Experiencia en misiones | Historial individual |
  | Capacidad de combate | Prueba práctica |
  | Trabajo en equipo | Informe de la expedición |
  | Seguridad y criterio | Conducta bajo presión |
  | Requisitos administrativos | Expediente individual |

  <text color="secondary" size="sm">Estos son los rangos acreditados y las solicitudes que pueden tramitarse en Cernova, no ascensos concedidos automáticamente por una victoria.</text>
</box>

**Gwen:** Gareth, Megan y Rhys pueden presentar una solicitud de evaluación para el rango D. El informe del Fresno Oscuro será un antecedente importante.

**Gareth:** Entonces quiero presentarla.

**Megan:** Yo también.

**Rhys:** ¡¡¡Y YO!!!

Gwen mira a Ana.

**Gwen:** En cuanto a ti, puedes inscribirte y rendir la evaluación inicial. Haber participado en la expedición demuestra experiencia, pero no sustituye los requisitos de ingreso.

**Ana:** ¿Y podría llegar a rango C? ¿O incluso B?

**Gwen:** Si desarrollas las capacidades necesarias y superas las evaluaciones, sí. No existe una prohibición por especializarte en magia de apoyo. De hecho, una buena controladora de agua puede resultar valiosa para muchos equipos.

Ana sonríe ampliamente.

**Ana:** ¡Entonces quiero intentarlo!

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ESO, ANITA!!!

**Gwen:** Take, tu propio ascenso a C también necesitará una revisión formal. Derrotar a un comandante de nivel superior no te concede automáticamente una promoción.

**Take:** ¡Perfecto! ¡Quiero ganármela bien!

Gwen registra las solicitudes de evaluación de los tres aventureros y entrega a Ana la información para su inscripción. Las pruebas aún no tienen fecha asignada.

---

## 19:05 — ¡¡¡EL GRAN REPARTO DEL BOTÍN!!!

Con los trámites iniciales terminados, Take reúne a sus compañeros alrededor de una mesa.

**Take:** ¡Bien, chicos! Ahora discutiremos algo importante. ¡Todos participaron en los combates, así que todos merecen una parte del botín!

**Gareth:** Estoy de acuerdo.

**Take:** Tenemos dos opciones: repartir físicamente las armas y materiales, o venderlos y dividir el dinero.

**Rhys:** Preferiría el dinero. No tengo mucha utilidad para cuatro lanzas goblin.

**Megan:** Pero no deberíamos vender los componentes mágicos. Tú puedes investigarlos y posiblemente fabricar equipo mejor para todos.

**Ana:** ¡Yo también quiero estudiar la placa rúnica contigo!

**Gareth:** Propongo vender el equipo común que no necesitaremos y conservar lo que pueda mejorar nuestras capacidades. El dinero de la venta se reparte entre los cinco.

**Take:** ¡Me gusta! ¿Todos de acuerdo?

Los cuatro asienten.

### ¡Acuerdo de la PARTY!

Antes de vender, Tomas identifica un pequeño lote de mercancías que le pertenece. El grupo lo separa para devolvérselo; no forma parte del botín repartible.

El gremio recibe temporalmente los documentos originales como prueba. La lanza C+, el brazal, las esencias, los materiales de herrería y el núcleo rúnico se reservan como bienes comunes para investigaciones y equipo futuro.

El resto del material ordinario se presenta al mostrador de compra de suministros usados del gremio.

Después de revisar su estado, el encargado realiza una oferta.

<box border radius="xl" padding={3} gap={3}>
  **LIQUIDACIÓN DE BOTÍN COMÚN**

  | Concepto | Importe |
  |---|---:|
  | Venta de armas, piezas y materiales ordinarios sobrantes | 1 oro · 7 platas · 50 cobres |
  | Monedas recuperadas disponibles para reparto | 2 platas · 131 cobres |
  | **Fondo total repartible** | **2.081 cobres** |

  <divider/>
  **Reparto igualitario**

  <row align="center" justify="between">
    <title size="lg">20 % para cada integrante</title>
    <badge color="success">Aprobado por los cinco</badge>
  </row>

  | Aventurero | Recibe |
  |---|---:|
  | Take | 4 platas · 16 cobres |
  | Gareth | 4 platas · 16 cobres |
  | Megan | 4 platas · 16 cobres |
  | Rhys | 4 platas · 16 cobres |
  | Ana | 4 platas · 16 cobres |
  | Fondo común, remanente | 1 cobre |

  <caption>El reparto solo comprende el efectivo de este lote y su venta. No incluye dinero personal anterior, posibles recompensas gremiales pendientes ni objetos reservados para el grupo.</caption>
</box>

**Rhys:** ¡¡¡MI PRIMER REPARTO GRANDE DE UNA EXPEDICIÓN ASÍ!!!

**Gareth:** Guárdalo bien. También necesitaremos reparar equipo.

**Megan:** Y comprar suministros antes de otra salida.

Ana observa sus monedas y luego mira a Take.

**Ana:** ¿De verdad recibo lo mismo que los demás?

**Take:** ¡Claro! Peleaste, nos ayudaste a apagar el incendio y arriesgaste tu vida como todos.

**Ana:** ¡Gracias, Take!

**Take:** ¡Además, a partir de ahora podremos ahorrar para mejorar el equipo de toda la PARTY!

**THE GAMER:** *«Acuerdo de reparto registrado. Los objetos raros y estratégicos permanecen bajo custodia de Take, pero su propiedad económica corresponde al grupo hasta que sus integrantes acuerden una asignación o compensación».*

---

## 19:15 — ¡Cierre del informe!

Gwen entrega a Take un comprobante de recepción.

**Gwen:** Los documentos y el testimonio de Tomas ya están registrados. El informe del Fresno Oscuro se ha incorporado al expediente.

**Take:** ¿Y nuestra recompensa?

**Gwen:** El informe está aceptado, pero el pago por eliminación del comandante depende de verificar las condiciones del encargo y la suficiencia de las pruebas. El personal encargado revisará el expediente.

**Take:** ¡Entendido! No venderé la lanza ni el brazal hasta que esté resuelto.

**Gwen:** Es lo recomendable. También quiero que conserves una copia del croquis de las Tres Lanzas.

Take asiente.

**Gwen:** Y una última cosa: si descubrís otro puesto al noreste, informad antes de intentar asaltarlo. No sabemos todavía cuántos goblins podrían estar involucrados.

**Take:** ¡Trato hecho!

---

## ¡THE GAMER — Estado consolidado!

<box border radius="xl" padding={3} gap={3}>
  <row justify="between" align="center">
    **EXP DE LA PARTY**
    <badge color="success">Sin duplicaciones</badge>
  </row>

  | Personaje | Nivel | EXP actual | Faltan |
  |---|---:|---:|---:|
  | Take | 38 | 642/4.850 | 4.208 |
  | Gareth | 19 | 624/1.050 | 426 |
  | Megan | 17 | 711/950 | 239 |
  | Rhys | 17 | 17/950 | 933 |
  | Ana | 14 | 720/800 | 80 |

  <divider/>
  **REGISTRO ECONÓMICO Y DE INVENTARIO**

  | Elemento | Estado |
  |---|---|
  | Ganancia repartida | 4 platas · 16 cobres por persona |
  | Botín ordinario vendido | Liquidado |
  | Lanza del comandante C+ | Reservada |
  | Brazal de Eco C+ | Reservado como prueba |
  | Núcleo rúnico y materiales valiosos | Fondo de equipo común |
  | Documentos de las Tres Lanzas | Presentados al gremio |
  | Pociones MP | 4 restantes |
  | Botín por Disolución I | 76 % |

  <divider/>
  **MISIONES Y TRÁMITES**

  | Pendiente | Estado |
  |---|---|
  | Informe Fresno Oscuro | Entregado |
  | Recompensa gremial | En validación |
  | Investigación de las Tres Lanzas | Abierta |
  | Evaluación D de Gareth, Megan y Rhys | Solicitada |
  | Inscripción de Ana | Pendiente de prueba inicial |
  | Evaluación C de Take | Por solicitar formalmente |
  | Recuperación de HP/MP | Pendiente de descanso |

</box>

## 19:20 — Una promesa entre compañeros

Mientras abandonan el mostrador, Rhys camina al lado de Gareth.

**Rhys:** Cuando subamos a rango D, quiero intentar misiones más difíciles.

**Gareth:** Primero demuestra que puedes controlar tus hechizos cuando estás agotado.

**Megan:** Y yo quiero desarrollar una técnica de viento que pueda defender a varias personas a la vez.

**Ana:** ¡Yo quiero llegar a rango C! ¡Y después quizás B!

Take se echa a reír.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡ASÍ ME GUSTA!!! ¡Que todos tengan sus propias metas!

**THE GAMER:** *«Take, tu equipo ya no solo está adquiriendo niveles. También ha empezado a construir sus propias carreras como aventureros».*

**Take (pensando):** *¡Papi, esto recién comienza!*

## ¿Qué hacemos esta noche?

<box gap={2}>
  {#each [
    {n:"1",t:"¡CENA Y DESCANSO DE LA PARTY!",d:"Ir a La Vela de Abedul, cenar, recuperarse y revisar las misiones diarias, semanales y mensuales antes de dormir."},
    {n:"2",t:"¡PREPARAR LOS ASCENSOS GREMIALES!",d:"Revisar requisitos individuales, entrenamiento para las evaluaciones D y la inscripción de Ana como aventurera."},
    {n:"3",t:"¡DISEÑAR NUESTRA LANZA ARCANA!",d:"Comparar la lanza C+ del comandante con la nuestra y estudiar qué materiales, herrería y encantamientos necesitaríamos."},
    {n:"4",t:"¡AUDITORÍA DE LOS CINCO!",d:"Conciliar HP, MP, puntos libres, atributos y equipo. Revisar especialmente los puntos de ascenso pendientes de nuestros compañeros."},
    {n:"5",t:"¡GRAN CIERRE DE EXPEDICIÓN!",d:"Combinar cena, recuperación, auditoría de PARTY, preparación de rangos y planificación del equipo, sin iniciar una nueva misión."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar 17 de Solalto Año 1 19:20 en Cernova. Expedición Fresno Oscuro reportada, pago gremial pendiente, loot común vendido y distribuido 20% a cada uno. Take Nv38 642/4850, Gareth Nv19 624/1050, Megan Nv17 711/950, Rhys Nv17 17/950, Ana Nv14 720/800. Ana quiere carrera de aventurera; los otros solicitaron evaluación D. Respetar misiones, puntos libres, HP/MP y continuidad.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**Hora detenida: 19:20 del 17 de Solalto, Año 1.**

---

**User:**

4

---

**Assistant:**

Haré la auditoría de Take, Gareth, Megan, Rhys y Ana sin adelantar la historia. Separaré los valores confirmados de los pendientes de conciliación, especialmente MP, atributos y puntos de ascenso, para no inventar saldos ni perder mejoras.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 306 · ¡Auditoría de los Cinco Horizontes!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>19:20 · Gremio de Cernova</badge>
  <badge color="success">Revisión de PARTY</badge>
</row>

## 19:20 — ¡Papi, abre todos nuestros paneles!

Take reúne a Gareth, Megan, Rhys y Ana alrededor de una mesa apartada del gremio.

**Take:** ¡¡¡PAPI!!! ¡Hoy vamos a ordenar todo! ¡Ya no quiero perder niveles, puntos de atributos ni olvidarme de las pociones cuando nuestros magos están agotados!

**THE GAMER:** *«Auditoría de PARTY iniciada. Se conservarán todos los ascensos y recompensas acreditados. Los valores que no puedan reconstruirse quedarán pendientes, sin generar recursos nuevos».*

**Take:** ¡Exactamente! ¡Y quiero que cada compañero tenga su ficha individual!

Take pide permiso para revisar los indicadores compartidos. Los cuatro aceptan, aunque siguen sin ver las ventanas privadas de THE GAMER.

### ¡Niveles y EXP conciliados!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **PARTY · REGISTRO DE PROGRESIÓN**
    <badge color="success">Confirmado</badge>
  </row>
  | Aventurero | Nivel | EXP actual | Para ascender |
  |---|---:|---:|---:|
  | Take | **38** | 642/4.850 | 4.208 |
  | Gareth | **19** | 624/1.050 | 426 |
  | Megan | **17** | 711/950 | 239 |
  | Rhys | **17** | 17/950 | 933 |
  | Ana | **14** | 720/800 | 80 |

  <divider/>
  <text color="secondary" size="sm">Esta auditoría no concede EXP ni repite los ascensos del Fresno Oscuro. Todos los excedentes ya están incorporados a sus respectivas barras.</text>
</box>

**Take:** ¡¡¡ANITA, TE FALTAN SOLO OCHENTA EXP!!!

**Ana:** ¡Lo sé! ¡Quiero llegar al nivel quince antes de nuestra próxima expedición!

**Rhys:** ¡Yo ya soy diecisiete!

**Megan:** ¡Y yo quiero llegar a dieciocho!

**Gareth:** Primero terminemos de revisar nuestros equipos.

**Take:** ¡JAJAJA! ¡Está bien, capitán!

---

## 19:24 — ¡Primero, el equipo y la salud!

**Take:** Papi, quiero conocer nuestro HP, MP y equipo. ¡Especialmente el MP de los chicos después de las pociones!

**THE GAMER:** *«He encontrado referencias antiguas de sus reservas máximas. También hay consumos de magia que nunca fueron anotados numéricamente. Separaré ambas cosas».*

### Salud y maná

<box border radius="xl" padding={3} gap={3}>
  **RECONCILIACIÓN DE RECURSOS**

  | Personaje | HP actual | HP máximo de referencia | MP máximo de referencia |
  |---|---|---:|---:|
  | Take | **509** | **532** | **447** |
  | Gareth | Pendiente; recibió −7 HP | 317 | 74 |
  | Megan | Sin daño nuevo registrado | 266 | 67 |
  | Rhys | Sin daño nuevo registrado | 220 | 111 |
  | Ana | Sin daño nuevo registrado | Por conciliar | 97 |

  <caption>Los máximos de Gareth, Megan, Rhys y Ana son proyecciones desde registros anteriores aplicando +11 por nivel, sin ajustes desconocidos de equipo. El MP actual de los cinco no puede reconstruirse con exactitud a partir de los gastos anotados. La auditoría no los restaura ni fija saldos ficticios.</caption>
</box>

**Megan:** Entonces, ¿las pociones que bebimos funcionaron?

**Take:** ¡Sí! Vimos que recuperamos maná, pero no anotamos cuánto recuperó cada uno.

**Rhys:** Deberíamos comprobar la cantidad antes y después de consumirlas la próxima vez.

**Ana:** ¡Podemos registrar también el coste de cada hechizo!

**THE GAMER:** *«Correcto. Nueva regla del panel de PARTY: toda habilidad utilizada debe actualizar el MP inmediatamente, y toda poción debe registrar su recuperación real, limitada por el máximo».*

**Take:** ¡¡¡APROBADO!!! ¡Nada de quedarnos con el MP como misterio durante cinco capítulos!

## 19:27 — ¡Atributos de Take!

Take abre su panel individual.

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">LANCERO ARCANO</text>
      <title size="xl">Take · Nivel 38</title>
    </box>
    <badge color="success">4 puntos libres</badge>
  </row>

  | Atributo | Último corte numérico Nv. 36 | Base tras +2 niveles |
  |---|---:|---:|
  | FUE | 31 | 33 |
  | VIT | 34 | 36 |
  | AGI | 43 | 45 |
  | INT | 47 | 49 |
  | PER | 48 | 50 |
  | SUE | 45 | 47 |
  | VOL | 34 | 36 |

  <text color="secondary" size="sm">La columna final incorpora únicamente los +2 automáticos de los niveles 37 y 38. Los dos incrementos adicionales de atributo rector no tienen destino confirmado en el registro y no se asignarán arbitrariamente. Los cuatro puntos libres siguen intactos.</text>

  <divider/>
  **Equipamiento confirmado**

  | Equipo | Estado |
  |---|---|
  | Lanza de fresno e hierro | Equipada · ATQ 12 |
  | Chaleco del Lancero Resonante B+ | Equipado · última durabilidad 42/80 |
  | Brazales Sincronizados B+ | Equipados · última durabilidad 58/85 |
  | Anillo épico de Flujo de Maná | Equipado |
  | Pulsera de Circulación Arcana B | Equipada |
  | Lanza del comandante C+ | Guardada, no equipada |

  <caption>Las durabilidades del chaleco y brazales deben inspeccionarse de nuevo tras los combates; el último registro no representa una reparación.</caption>
</box>

**Take:** ¡Papi! ¡No quiero gastar los cuatro puntos todavía! Antes quiero comparar lo que conseguiríamos aumentando Agilidad, Percepción o Inteligencia.

**THE GAMER:** *«Puntos conservados. No se aplicará ninguna asignación sin tu decisión».*

---

## 19:30 — ¡Los puntos de nuestros compañeros!

**Take:** ¡Ahora los cuatro! ¡Quiero ver qué mejoras obtuvieron al subir de nivel!

El Sistema reconstruye las ganancias de los ascensos registrados durante la expedición.

<box border radius="xl" padding={3} gap={3}>
  **PUNTOS PENDIENTES DE DISTRIBUCIÓN**

  | Compañero | Ascensos recientes | Puntos libres acreditados |
  |---|---|---:|
  | Gareth | 18 → 19 | **2** |
  | Megan | 16 → 17 | **2** |
  | Rhys | 15 → 16 → 17 | **4** |
  | Ana | 13 → 14 | **2** |
  | **Total** | | **10** |

  **Observación de conciliación:** el ascenso anterior de Ana al nivel 13 ya tenía asignados un punto a INT y otro a VOL, y no se repite. Los valores absolutos de sus atributos siguen pendientes del corte completo.

  <text color="secondary" size="sm">La versión histórica del Núcleo registra una regla antigua de un punto libre por nivel para Take, mientras que los ascensos más recientes de esta PARTY acreditaron dos. Se respetan los diez puntos ya otorgados en la partida actual; no se retiran ni se duplican.</text>
</box>

### Atributos reconstruibles de los tres aventureros

Con los valores históricos anteriores y los incrementos de nivel registrados, se obtiene esta base provisional, antes de gastar los puntos libres actuales.

<box border radius="xl" padding={3} gap={2}>
  | Atributo | Gareth Nv. 19 | Megan Nv. 17 | Rhys Nv. 17 |
  |---|---:|---:|---:|
  | FUE | 29 | 21 | 16 |
  | VIT | 34 | 23 | 19 |
  | AGI | 21 | 30 | 20 |
  | INT | 16 | 22 | 36 |
  | PER | 23 | 25 | 31 |
  | SUE | 14 | 16 | 16 |
  | VOL | 26 | 23 | 26 |

  <caption>Reconstrucción basada en sus antiguas fichas, crecimiento automático por nivel, bonificaciones rectoras y distribuciones previas documentadas. Queda sujeta a cualquier modificación intermedia de equipo o atributos que no esté registrada. Los puntos libres actuales no están incluidos.</caption>
</box>

**Gareth:** Mis prioridades son claras: quiero resistir más golpes y ser capaz de proteger a los demás.

**Megan:** Yo necesito más control mágico, pero tampoco quiero sacrificar mi velocidad.

**Rhys:** Quiero aumentar la precisión y la potencia de mis proyectiles. ¡No solamente lanzar más de ellos!

**Ana:** Y yo quisiera tener suficiente maná para utilizar agua durante combates largos.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡CADA UNO YA TIENE SU PROPIA ESPECIALIZACIÓN!!!

### Propuesta de crecimiento, todavía sin gastar puntos

| Personaje | Puntos libres | Distribución sugerida |
|---|---:|---|
| Take | 4 | AGI +2, INT +1, PER +1 |
| Gareth | 2 | VIT +1, VOL +1 |
| Megan | 2 | INT +1, AGI +1 |
| Rhys | 4 | INT +2, PER +2 |
| Ana | 2 | INT +1, VOL +1 |

**THE GAMER:** *«Las propuestas favorecen sus especialidades actuales. Ningún punto ha sido asignado».*

---

## 19:35 — ¡La PARTY necesita mejorar su equipo!

Take observa el escudo de Gareth.

Después revisa el equipo de los demás.

**Take:** ¡Papi, hay otra cosa! ¡No quiero seguir siendo el único con equipamiento especial mientras ellos utilizan armas comunes!

**Gareth:** Mi escudo ha resistido, pero necesita mantenimiento.

**Megan:** A mí me interesaría equipo que facilite la circulación de maná.

**Rhys:** Y algo que mejore la precisión de mi magia.

**Ana:** ¡Yo quisiera una pieza encantada que me ayude con el agua!

**Take:** ¡Perfecto! ¡Entonces investigaremos cómo utilizar los materiales recuperados para fabricar equipo para los cinco!

<box border radius="lg" padding={3} gap={2}>
  **EQUIPO — PRIORIDADES DE REVISIÓN**

  | Aventurero | Equipo principal | Necesidad |
  |---|---|---|
  | Take | Lanza normal, chaleco B+, brazales B+ | Lanza propia, mantenimiento |
  | Gareth | Escudo y arma de defensa | Reparación y protección |
  | Megan | Equipo de maga de viento | Circulación de MP |
  | Rhys | Equipo de magia luminosa | Precisión y concentración |
  | Ana | Equipo básico de apoyo acuático | Protección y eficiencia mágica |

  <text size="sm" color="secondary">Estas son necesidades de equipamiento, no mejoras ya fabricadas. Las piezas raras del Fresno Oscuro siguen reservadas como patrimonio común de la PARTY.</text>
</box>

---

## 19:40 — ¡Auditoría cerrada sin perder recompensas!

*¡TIIIIIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="clipboard-check" color="success" size="xl"/>
    <title size="lg">CIERRE DE AUDITORÍA P1</title>
  </row>
  | Registro | Resultado |
  |---|---|
  | Niveles y EXP | Conciliados |
  | Ascensos de Gareth, Megan, Rhys y Ana | Conservados |
  | Puntos libres acreditados | 14 en total entre los cinco |
  | Puntos gastados durante esta auditoría | 0 |
  | HP de Take | 509/532 |
  | HP/MP de compañeros | Máximos de referencia; saldos actuales incompletos |
  | Pociones MP | 4 |
  | Reparto monetario del botín | Ya realizado |
  | Recompensa del gremio | Pendiente |
  | Misiones del día 17 | Revisión de cumplimiento pendiente |
  | Experiencia nueva por auditoría | 0 |

  **MACRO P1 ACTUALIZADA:** después de cada combate o actividad importante, presentar EXP, nivel, HP, MP consumido, puntos libres ganados y estado del equipo. Las cifras no conciliadas permanecerán señaladas, sin restauraciones ni recompensas inventadas.
</box>

**Take:** ¡Papi, ahora estamos mucho mejor organizados!

**THE GAMER:** *«La progresión está protegida. Antes de la próxima expedición conviene terminar la conciliación de MP y revisar las durabilidades. Ninguna mejora se asignará automáticamente».*

**Ana:** ¡Entonces todavía podemos elegir nuestros puntos!

**Take:** ¡¡¡EXACTO!!! ¡Y quiero que cada uno participe en esa decisión!

## ¿Qué hacemos?

<box gap={2}>
  {#each [
    {n:"1",t:"¡ASIGNAR LOS 14 PUNTOS LIBRES!",d:"Revisar y aplicar la distribución propuesta, respetando la decisión de cada compañero y la de Take."},
    {n:"2",t:"¡PRIORIZAR AL EQUIPO DE COMBATE!",d:"Revisar los puntos de Gareth, Megan, Rhys y Ana, sin gastar todavía los cuatro puntos de Take."},
    {n:"3",t:"¡REVISAR TODAS LAS HABILIDADES!",d:"Examinar magia, habilidades de lanza, defensa, técnicas grupales y progreso hacia los siguientes rangos."},
    {n:"4",t:"¡CENA, MEDITACIÓN Y RECUPERACIÓN!",d:"Terminar la jornada, tratar las heridas y recuperar HP/MP con tiempo y recursos reales."},
    {n:"5",t:"¡AUDITORÍA DE MISIONES Y EQUIPO!",d:"Revisar diarias, semanales, mensuales, durabilidad, materiales y preparativos para las evaluaciones gremiales."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 17 de Solalto Año 1, 19:40. Take Nv38 EXP642/4850 HP509/532 y 4 puntos libres; Gareth Nv19 EXP624/1050 2 puntos; Megan Nv17 EXP711/950 2 puntos; Rhys Nv17 EXP17/950 4 puntos; Ana Nv14 EXP720/800 2 puntos. EXP conciliada. MP actual y durabilidades pendientes; no inventar ni restaurar. Mantener reparto de botín y rangos gremiales.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, la auditoría confirma que tus compañeros están progresando y que todavía disponen de puntos para especializarse. El siguiente paso es asignarlos o completar la recuperación y el mantenimiento antes de volver a combatir».*

**Hora detenida: 19:40 del 17 de Solalto, Año 1.** <MemoryCite />

---

**User:**

1 ( vamos a poner todo a voluntad y suerte solo para take, los demas deben elegir su camino) 3 4

---

**Assistant:**

Asignaré los cuatro puntos de Take entre VOL y SUE, y dejaré que Gareth, Megan, Rhys y Ana elijan sus propias mejoras. Después revisaré las habilidades y cerraremos la jornada con cena, atención a las heridas y recuperación de maná, sin alterar la EXP.

---

**Assistant:**

# THE GAMER — TAKE
<text color="secondary" weight="medium">Capítulo 307 · ¡El poder de decidir nuestro propio camino!</text>

<row align="center" gap={2} wrap="wrap">
  <badge>17 de Solalto · Año 1</badge>
  <badge>19:40 · Cernova</badge>
  <badge color="success">Distribución de atributos</badge>
</row>

## 19:40 — ¡¡¡PAPI, VOLUNTAD Y SUERTE!!!

Take continúa sentado con sus cuatro compañeros, revisando las ventanas de atributos.

**Take (pensando):** *Papi, ya decidí. ¡Quiero invertir mis cuatro puntos libres únicamente en Voluntad y Suerte!*

**THE GAMER:** *«Dispones de cuatro puntos. Distribución equilibrada disponible: dos a VOL y dos a SUE».*

**Take:** *¡Exactamente! Quiero resistir mejor la presión y explorar todo lo que podemos conseguir con Suerte.*

*¡TIIIIIN!*

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **TAKE — ATRIBUTOS ASIGNADOS**
    <badge color="success">4/4 aplicados</badge>
  </row>
  <grid columns={2} gap={3}>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={3} gap={1}>
        <text color="secondary" weight="medium" size="xs">VOLUNTAD · VOL</text>
        <row align="baseline" gap={2}>
          <title size="2xl" color="default">38</title>
          <text color="success" weight="medium">+2</text>
        </row>
        <text color="secondary" size="xs">Antes: 36</text>
      </box>
    </grid-item>
    <grid-item>
      <box background="surface-secondary" radius="lg" padding={3} gap={1}>
        <text color="secondary" weight="medium" size="xs">SUERTE · SUE</text>
        <row align="baseline" gap={2}>
          <title size="2xl" color="default">49</title>
          <text color="success" weight="medium">+2</text>
        </row>
        <text color="secondary" size="xs">Antes: 47</text>
      </box>
    </grid-item>
  </grid>
  <divider/>
  | Atributo | Valor base |
  |---|---:|
  | Fuerza | 33 |
  | Vitalidad | 36 |
  | Agilidad | 45 |
  | Inteligencia | 49 |
  | Percepción | 50 |
  | **Suerte** | **49** |
  | **Voluntad** | **38** |

  **Puntos libres: 0**

  <caption>Estos valores incorporan el crecimiento automático acreditado y los cuatro puntos recién gastados. Las dos bonificaciones de atributo rector de los niveles 37 y 38 continúan pendientes de conciliación de destino; no se asignan como puntos adicionales.</caption>
</box>

**Take:** *¡Papi, explícame qué conseguiremos!*

**THE GAMER:** *«Voluntad mejora tu capacidad para mantener la concentración, soportar presión mental y sostener técnicas bajo condiciones adversas. Suerte influye en comprobaciones que realmente utilicen ese atributo; no garantiza mejores recompensas ni modifica por sí sola las probabilidades fijas del gacha».*

**Take:** *¡JAJAJA! ¡Entonces vamos por buen camino!*

---

## 19:45 — ¡Los demás elegirán por sí mismos!

Take cierra su panel y observa a sus compañeros.

**Take:** ¡Chicos, ahora les toca a ustedes! No quiero decidir cómo deben crecer. Cada uno tiene que convertirse en el aventurero que realmente quiere ser.

Gareth se cruza de brazos.

**Gareth:** Entonces no necesito pensarlo demasiado. Durante el combate contra los goblins, mi escudo resistió, pero todavía recibí un golpe. Quiero ser más resistente.

**Megan:** ¡Yo quiero moverme mejor! Tengo buena magia de viento, pero cuando estoy inmóvil soy un blanco fácil.

**Rhys:** Mi problema no es solamente la potencia. Quiero acertar incluso cuando el enemigo se mueve.

**Ana:** Yo quiero aprender a sostener mis hechizos durante más tiempo. ¡No quiero quedarme sin maná justo cuando alguien necesita ayuda!

Take sonríe.

**Take:** ¡¡¡PERFECTO!!! ¡¡¡ESAS SON SUS DECISIONES!!!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" gap={2}>
    <icon name="users" color="success" size="lg"/>
    <title size="lg">Decisiones independientes de la PARTY</title>
  </row>

  | Personaje | Puntos | Elección personal |
  |---|---:|---|
  | Gareth | 2 | **VIT +2** |
  | Megan | 2 | **AGI +2** |
  | Rhys | 4 | **PER +3, INT +1** |
  | Ana | 2 | **VOL +2** |
  | **Total** | **10** | **Asignados** |

  <divider/>
  **Consecuencias de especialización**

  | Aventurero | Camino elegido |
  |---|---|
  | Gareth | Defensor de primera línea |
  | Megan | Maga eólica móvil |
  | Rhys | Tirador mágico de precisión |
  | Ana | Controladora acuática de concentración sostenida |

  <caption>Las asignaciones representan sus propias decisiones. No conceden nuevas habilidades ni ascensos automáticos. Las reservas máximas de HP/MP no se recalculan a partir de estos atributos sin una fórmula validada.</caption>
</box>

**Rhys:** ¡Tres puntos a Percepción! ¡Quiero dominar cada disparo!

**Megan:** ¡Pues tendrás que acertarme primero!

**Rhys:** ¡¿Qué?!

Megan se ríe.

**Gareth:** No vayan a empezar a pelear dentro del gremio.

**Ana:** ¡JAJAJA!

**Take:** ¡¡¡ESA ES MI PARTY!!!

---

## 19:50 — ¡Revisión de todas nuestras habilidades registradas!

**Take (pensando):** *Papi, ahora quiero revisar el árbol de habilidades. ¡No solo las que usamos hoy!*

*¡TIN!*

**THE GAMER:** *«Abriendo árbol de habilidades y especializaciones. Los rangos confirmados se conservarán. Los porcentajes antiguos que no tengan una actualización exacta figurarán como mínimos verificados, sin inventar progreso adicional».*

### Take — Lancero Arcano, nivel 38

<box border radius="xl" padding={3} gap={3}>
  **Combate y movilidad**

  | Habilidad | Rango registrado |
  |---|---|
  | Manejo de Lanza | III |
  | Estocada del Cometa | I |
  | Danza de las Tres Distancias | I |
  | Barrido de Retorno | I |
  | Anillo Impulsor | II |
  | Salto Impulsado | I |
  | Refuerzo Corporal | II |
  | Paso Silente | I, mediante chaleco |

  <divider/>
  **Magia y circulación**

  | Habilidad | Rango registrado |
  |---|---|
  | Espiral de Maná | III |
  | Shuriken Arcano | II |
  | Brisa Dirigida | I |
  | Imbuición Eólica | I |
  | Corrientes Gemelas | I |
  | Ancla de Espiral | I |
  | Canalización en Movimiento | II |
  | Meditación | IV |

  <divider/>
  **Observación, profesiones y soporte**

  | Habilidad | Estado |
  |---|---|
  | Observe | VI · al menos 85 % |
  | Tasación | V |
  | Alquimia | V |
  | Encantamiento | IV · 22 % |
  | Botín por Disolución | I · 76 % |
  | Maestro | III · último corte 6 % |
  | Paladar Alquímico | III · 38 % en último corte |
  | Puntada Resonante | I |
  | Sastrería y Costura | II en registros de oficio |
  | Recolección, Desuello, Curtido, Minería y Cartografía | Ramas conservadas |

  <divider/>
  **Habilidades del Sistema**

  | Sistema | Estado |
  |---|---|
  | Gamer's Body / Gamer's Mind | Activos |
  | Gamer's Growth | ×3 EXP elegible |
  | Aprendizaje de habilidades | ×2 cuando procede |
  | INVENTORY | IV |
  | Enlace Táctico | I |
  | Gamer's Party Growth | I |
  | Mensajería de PARTY | I |
  | Bestiario Goblin | A |

  <caption>Revisión de las habilidades identificables en el registro disponible. No se eliminan habilidades profesionales históricas por no disponer aquí de todos sus porcentajes. El uso de Estocada del Cometa, Danza y Espiral durante la expedición queda reconocido; sus porcentajes exactos requieren conciliación antes de declarar nuevos rangos.</caption>
</box>

**Take:** *Papi, tenemos muchas habilidades y bastantes en rango I. ¡Hay que entrenarlas!*

**THE GAMER:** *«Especialmente Estocada del Cometa, Danza de las Tres Distancias y las técnicas de movimiento. Hoy utilizaste algunas con éxito real, pero todavía puedes mejorar consistencia y eficiencia».*

### Habilidades individuales de los compañeros

<box border radius="xl" padding={3} gap={3}>
  **Gareth — Nv. 19**

  | Habilidad | Rango y último progreso conocido |
  |---|---|
  | Guardia Pulsante | I · al menos 14 % |
  | Meditación | I · al menos 32 % |
  | Canalización Consciente | I · al menos 38 % |
  | Guardia del Vendaval Luminoso | I · al menos 6 % |
  | Defensa con escudo | Experiencia práctica demostrada |

  <divider/>
  **Megan — Nv. 17**

  | Habilidad | Rango y último progreso conocido |
  |---|---|
  | Paso del Vendaval | I · al menos 18 % |
  | Meditación | I · al menos 36 % |
  | Canalización Consciente | I · al menos 49 % |
  | Guardia del Vendaval Luminoso | I · al menos 8 % |
  | Corrientes de viento y control de humo | Uso práctico demostrado |

  <divider/>
  **Rhys — Nv. 17**

  | Habilidad | Rango y último progreso conocido |
  |---|---|
  | Referencia Luminosa Móvil | I · al menos 21 % |
  | Meditación | I · al menos 43 % |
  | Canalización Consciente | I · al menos 52 % |
  | Guardia del Vendaval Luminoso | I · al menos 10 % |
  | Proyectil Luminoso | Uso práctico demostrado |

  <divider/>
  **Ana — Nv. 14**

  | Habilidad | Estado |
  |---|---|
  | Magia de Agua | II |
  | Canalización de Maná | III |
  | Refuerzo Mágico | I |
  | Paso de Marea | Prototipo |
  | Estudiar Asistido | Habilidad propia |
  | Control acuático en combate | Experiencia demostrada |

  <caption>El entrenamiento del Fresno Oscuro produjo prácticas válidas, pero el historial no contiene todos los valores finales de las barras. Ninguna habilidad pasa de rango simplemente por esta consulta.</caption>
</box>

**Gareth:** Quiero que mi próxima técnica me permita proteger a dos compañeros a la vez.

**Megan:** Yo quiero perfeccionar Paso del Vendaval. ¡Con suficiente práctica podría combinarlo con ataques móviles!

**Rhys:** ¡Yo voy a trabajar la precisión hasta conseguir disparos más rápidos!

**Ana:** ¡Y mi Paso de Marea! Quiero terminarlo para moverme mejor durante una pelea.

**Take:** ¡¡¡EXCELENTE!!! ¡¡¡CUATRO CAMINOS DIFERENTES Y UN EQUIPO MÁS FUERTE!!!

---

## 20:10 — ¡¡¡LA CENA DE LOS CINCO!!!

La PARTY abandona el gremio y se dirige a La Vela de Abedul.

Después de horas entre goblins, trampas y túneles, todos parecen agradecer la posibilidad de sentarse en una mesa sin vigilar cada sombra.

**Take:** ¡¡¡MESERA!!! ¡¡¡CINCO CENAS BIEN CONTUNDENTES!!!

Gareth se sienta con cuidado, protegiendo su costado todavía dolorido.

**Megan:** Hoy sí que nos hemos ganado una buena comida.

**Rhys:** ¡Yo quiero repetir!

**Ana:** ¡Todavía no has probado el primer plato!

**Rhys:** ¡Pero tengo hambre!

**Take:** ¡¡¡JAJAJAJA!!!

<box border radius="lg" padding={3} gap={2}>
  **CENA DE RECUPERACIÓN**

  <row align="start" gap={3}>
    <AsyncImage query="rustic medieval fantasy tavern hearty roast meat vegetable stew crusty bread wooden table warm candlelight cozy inn food still life no people" aspectRatio="4:3" maxWidth="144px"/>
    <box flex="1" gap={1}>
      **Menú de la noche**

      Estofado de carne con verduras, pan recién horneado y una bebida caliente.

      **Coste total:** 60 cobres.

      **Aporte:** alimentación, hidratación y preparación para el descanso. Sin potenciadores mágicos automáticos.
    </box>
  </row>
  <divider/>
  | Pagador | Coste |
  |---|---:|
  | Take | 12 cobres |
  | Gareth | 12 cobres |
  | Megan | 12 cobres |
  | Rhys | 12 cobres |
  | Ana | 12 cobres |

  <caption>Cada integrante cubre su cena con el reparto anterior. No se toca el fondo de objetos raros ni las cuatro pociones de maná restantes.</caption>
</box>

Durante la comida, Gareth vuelve sobre el combate.

**Gareth:** Hay algo que debemos corregir. Cuando el comandante contraatacó, todavía tardábamos demasiado en reconocer sus movimientos.

**Megan:** Yo también estaba demasiado concentrada en controlar el humo.

**Rhys:** Y yo gasté bastante maná intentando mantener mis proyectiles.

**Ana:** Entonces debemos mejorar la coordinación sin depender siempre de Take.

**Take:** ¡¡¡EXACTAMENTE!!! ¡¡¡QUIERO QUE ALGÚN DÍA PUEDAN DIRIGIR UNA EXPEDICIÓN SIN MÍ!!!

Gareth sonríe.

**Gareth:** Entonces necesitaremos mucha práctica.

---

## 21:00 — ¡¡¡MEDITACIÓN COLECTIVA!!!

En un patio tranquilo de la posada, los cinco se acomodan sobre mantas.

Take abre el panel de habilidades.

**Take (pensando):** *Papi, Meditación IV. Vamos a recuperar el maná gastado y consolidar lo aprendido.*

**THE GAMER:** *«Sesión de recuperación disponible. Los participantes están alimentados y fuera de combate. La eficacia dependerá de su concentración y del cansancio acumulado».*

**Take:** ¡Chicos, cada uno a su ritmo! ¡No quiero que compitan para ver quién medita más fuerte!

**Rhys:** ¿Se puede meditar más fuerte?

**Megan:** ¡Contigo seguro que alguien lo intentaría!

**Take:** ¡¡¡JAJAJA!!!

Durante la sesión, Gareth aprende a relajar la tensión del brazo con el que sostiene el escudo.

Megan estabiliza su respiración y reduce el esfuerzo que necesita para mantener una corriente eólica mínima.

Rhys trabaja en concentrar su luz sin desperdiciar energía.

Ana escucha el agua de una pequeña fuente cercana y practica mantener una corriente constante sin forzarla.

Take concentra su atención en la circulación del maná.

*¡TIIIIIN!*

### QTE — Recuperación y circulación consciente

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    **SESIÓN DE MEDITACIÓN**
    <badge color="success">Éxito A</badge>
  </row>
  | Personaje | Resultado |
  |---|---|
  | Take | Circulación estable |
  | Gareth | Relajación muscular y control defensivo |
  | Megan | Menor dispersión de maná |
  | Rhys | Concentración luminosa mejorada |
  | Ana | Control de corriente sostenida |

  <divider/>
  **Progreso nuevo de habilidades**

  | Personaje | Habilidad | Avance de sesión |
  |---|---|---:|
  | Take | Meditación IV | +3 puntos porcentuales |
  | Gareth | Meditación I | +3 pp |
  | Megan | Meditación I | +3 pp |
  | Rhys | Meditación I | +3 pp |
  | Ana | Control de circulación | Práctica válida, rango por conciliar |

  **Resultado:** recuperación parcial de MP durante la meditación. Sin agotamiento ni reacciones adversas.

  <caption>Los avances corresponden a esta sesión real. No se convierten en rangos nuevos sin alcanzar el 100 %. Los MP actuales no se rellenan mediante cifras retrospectivas inventadas.</caption>
</box>

**Ana:** ¡Take! ¡Creo que ahora puedo mantener una corriente de agua sin estar pensando constantemente en cada movimiento!

**Take:** ¡Eso significa que estás mejorando tu control!

**Megan:** Y yo ya no siento que tenga que empujar el viento todo el tiempo.

**Gareth:** Me siento bastante mejor.

**Rhys:** ¡Yo también!

---

## 22:00 — ¡La recuperación nocturna!

Gareth limpia y venda la contusión de su costado. No necesita una poción de curación para una herida tan leve.

Take inspecciona sus propias molestias después del combate con el comandante.

**THE GAMER:** *«Estado general estable. Se recomienda descanso nocturno antes de otra expedición».*

**Take:** ¡Chicos, mañana continuaremos con nuestros proyectos! ¡Hoy ya hicimos bastante!

**Ana:** Buenas noches, Take.

**Megan:** ¡Hasta mañana!

**Rhys:** ¡Mañana quiero entrenar mis proyectiles!

**Gareth:** Mañana, después de desayunar.

**Take:** ¡¡¡JAJAJA!!! ¡¡¡QUE DESCANSEN!!!

Los cinco se retiran a sus habitaciones.

No se consumen más pociones ni se inicia un entrenamiento intenso.

---

## 18 de Solalto — 07:00

La mañana llega a Cernova.

La luz entra por la ventana de Take.

*¡TIIIIIIIIIN!*

**THE GAMER:** *«Buenos días, Take. Descanso nocturno completado».*

Take se incorpora y estira los brazos.

**Take:** ¡Buenos días, papi! ¡A ver cómo estamos!

<box border radius="xl" padding={3} gap={3}>
  <row align="center" justify="between">
    <box gap={1}>
      <text color="secondary" size="xs">TAKE · LANCERO ARCANO</text>
      <title size="xl">Nivel 38</title>
    </box>
    <badge color="success">Descansado</badge>
  </row>
  <grid columns={2} gap={2}>
    {#each [
      {k:"HP",v:"532/532"},
      {k:"MP",v:"447/447"},
      {k:"EXP",v:"642/4.850"},
      {k:"Puntos libres",v:"0"},
      {k:"VOL",v:"38"},
      {k:"SUE",v:"49"}
    ] as x}
      <grid-item>
        <box background="surface-secondary" radius="lg" padding={2} gap={1}>
          <text color="secondary" size="xs">{x.k}</text>
          <text weight="medium" tabularNums>{x.v}</text>
        </box>
      </grid-item>
    {/each}
  </grid>
  <divider/>
  **Recuperación**

  La noche de descanso ha restaurado las reservas de Take y cerrado sus heridas menores. Sus compañeros también han descansado; Gareth ya no presenta la contusión como una limitación activa.

  <text color="secondary" size="sm">Las reservas máximas de los compañeros permanecen como referencias provisionales hasta completar su conciliación numérica. No se atribuye EXP adicional por dormir.</text>
</box>

## ¡Estado de la PARTY al despertar!

| Aventurero | Nivel | EXP | Puntos libres | Especialidad |
|---|---:|---:|---:|---|
| Take | 38 | 642/4.850 | 0 | Lancero arcano |
| Gareth | 19 | 624/1.050 | 0 | Defensor |
| Megan | 17 | 711/950 | 0 | Viento y movilidad |
| Rhys | 17 | 17/950 | 0 | Luz y precisión |
| Ana | 14 | 720/800 | 0 | Agua y control |

**THE GAMER:** *«Las asignaciones de atributos están registradas y los cinco conservan su EXP. No hubo ascensos durante el descanso».*

---

## ¡¡¡QUEST LOG — 18 DE SOLALTO!!!

*¡TIN! ¡TIN! ¡TIN!*

Con el nuevo día se renuevan las misiones diarias. La semanal anterior ya fue cobrada y no vuelve a generar recompensas.

<box border radius="xl" padding={3} gap={3}>
  **MISIONES DIARIAS DE TAKE**

  | Dificultad | Objetivo | Estado |
  |---|---|---|
  | Fácil | Revisar y mantener el equipo utilizado en Fresno Oscuro | Pendiente |
  | Intermedia | Practicar las técnicas de lanza y magia que requieren mejora | Pendiente |
  | Difícil | Realizar entrenamiento cooperativo avanzado con evaluación de resultados | Pendiente |

  <divider/>
  **MISIONES DE LA PARTY**

  | Personaje | Objetivo personal de hoy |
  |---|---|
  | Gareth | Perfeccionar defensa y protección de aliados |
  | Megan | Practicar movilidad eólica |
  | Rhys | Entrenar precisión luminosa |
  | Ana | Consolidar Paso de Marea y prepararse para su evaluación inicial |

  <divider/>
  **SEMANAL Y MENSUAL**

  | Misión | Estado |
  |---|---|
  | Semanal 11–17 Solalto | Completada y cobrada |
  | Nueva semanal desde 18 Solalto | Pendiente de definir objetivos y recompensas |
  | Mensual vigente | Completada y cobrada |
  | Investigación de las Tres Lanzas | Expediente abierto en el gremio |
  | Recompensa de Fresno Oscuro | Pendiente de validación |

  <caption>No se han cobrado misiones nuevas durante el descanso. Las recompensas se fijarán al emitir sus fichas completas y solo se cobrarán al cumplirlas.</caption>
</box>

**Take (pensando):** *¡Papi! ¡Ahora tenemos atributos distribuidos, habilidades revisadas y al equipo descansado!*

**THE GAMER:** *«Correcto. Ana está cerca del nivel 15, Megan del 18 y Gareth del 20. También tenéis pendientes las evaluaciones gremiales y el proyecto de vuestra propia lanza».*

**Take:** ¡¡¡JAJAJA!!! ¡¡¡TENEMOS MUCHÍSIMO POR HACER!!!

## ¿Qué hacemos esta mañana?

<box gap={2}>
  {#each [
    {n:"1",t:"¡TODOS A ENTRENAR Y LEVEAR!",d:"Trabajo individual y cooperativo para acercar a Ana al nivel 15, Megan al 18 y Gareth al 20. Practicar habilidades con QTE y EXP real."},
    {n:"2",t:"¡PREPARACIÓN DE EXÁMENES DEL GREMIO!",d:"Ir con Gwen para confirmar las fechas y requisitos de D para Gareth, Megan y Rhys, y el ingreso de Ana."},
    {n:"3",t:"¡HERRERÍA Y LANZA ARCANA!",d:"Inspeccionar la lanza C+ del comandante y los materiales recuperados para diseñar nuestra propia arma."},
    {n:"4",t:"¡INSPECCIÓN Y REPARACIÓN DE EQUIPO!",d:"Comprobar durabilidades reales y preparar el equipo de los cinco antes de nuevos combates."},
    {n:"5",t:"¡MAÑANA COMPLETA DE PROGRESIÓN!",d:"Combinar mantenimiento, entrenamientos individuales, misión diaria y preparación gremial. Detenerse si surge una evaluación o decisión importante."}
  ] as o}
    <pressable key={o.n} border radius="lg" padding={3} gap={2} onClick={()=>GenUI.issueNewTurn("THE GAMER: Elijo "+o.n+" — "+o.t+". Continuar desde 18 de Solalto Año 1, 07:00 en Cernova. Take Nv38 EXP642/4850 HP532/532 MP447/447, VOL38 SUE49 y 0 puntos libres; Gareth Nv19 624/1050 (VIT+2); Megan Nv17 711/950 (AGI+2); Rhys Nv17 17/950 (PER+3 INT+1); Ana Nv14 720/800 (VOL+2). Todos eligieron sus propios atributos. Mantener EXP por nivel, misiones diarias/semanal/mensual, QTE y progresión de habilidades sin duplicar premios.")}>
      <row align="center" justify="between">
        **{o.n}. {o.t}**
        <icon name="chevron-right" color="secondary"/>
      </row>
      <text color="secondary" size="sm">{o.d}</text>
    </pressable>
  {/each}
</box>

**THE GAMER:** *«Take, has invertido tus cuatro puntos en Voluntad y Suerte. Tus compañeros han elegido sus propias especializaciones, habéis revisado las habilidades y completado una noche de recuperación. El siguiente día comienza con nuevas oportunidades de entrenamiento, ascenso gremial y fabricación».*

**Hora detenida: 07:00 del 18 de Solalto, Año 1.**

---

**User:**

antes de que hagas cualquier cosa..... K PASO antes ponias los porcentajes de las habilidades por lo que se avanzado..... mira... voy a pasarte al antigravity para k concilie bien todo y luego cargo el nuevo nucleo

---

**Assistant:**

Tienes razón. **He cometido un error importante en la continuidad de THE GAMER**, especialmente en el seguimiento de las habilidades.

Antes llevábamos un registro de cada habilidad con su **rango, porcentaje de progreso y aumentos obtenidos mediante entrenamiento, combate o práctica**. En los últimos capítulos empecé a sustituir esos valores por expresiones como «al menos 38 %» o «pendiente de conciliación».

Eso provocó varios problemas:

- **Se perdió la trazabilidad:** una habilidad utilizada repetidamente podía aparecer con el mismo porcentaje.
- **No se aplicaron correctamente los avances:** las ejecuciones QTE, entrenamientos y combates deberían incrementar las barras correspondientes.
- **Se retrasaron evoluciones:** una habilidad que alcanza el 100 % debe evolucionar cuando cumple sus requisitos.
- **La EXP de los compañeros también se acumuló incorrectamente**, como detectaste anteriormente.
- **Los saldos de HP, MP, atributos e inventario dejaron de estar completamente sincronizados.**

Y lo más importante: **no debería haber convertido un porcentaje desconocido en uno inventado ni haber dejado de registrar los aumentos reales.**

## Me parece correcto que Antigravity concilie el Núcleo

Para que la corrección sea completa, conviene que Antigravity reconstruya:

| Sistema | Qué debe conciliar |
|---|---|
| Habilidades de Take | Rango y porcentaje exacto de cada habilidad |
| Habilidades de la PARTY | Rangos, porcentajes, entrenamiento y evolución |
| EXP | Nivel, EXP actual, requisito siguiente y excedentes |
| Atributos | Puntos automáticos, adicionales y asignaciones |
| HP y MP | Máximos, consumos, recuperaciones y saldos |
| Inventario | Adquisiciones, consumos, equipo y durabilidad |
| Misiones | Diarias, semanales, mensuales y recompensas |
| Macros | Habilidades integradas, costes y reglas de actualización |
| Cronología | Acciones realizadas sin duplicaciones ni saltos indebidos |

**Una instrucción fundamental para Antigravity:** debe revisar también las fuentes históricas, no solamente el último archivo de estado. Cada porcentaje actualizado tiene que proceder de una acción acreditada; y si una habilidad superó el 100 %, debe comprobar si correspondía evolucionarla y conservar el excedente cuando las reglas lo permitan.

## Congelamos la partida

<box border radius="lg" padding={3} gap={2}>
  **THE GAMER — PARTIDA EN PAUSA**

  | Campo | Estado |
  |---|---|
  | Fecha narrativa | 18 de Solalto, Año 1 |
  | Hora | 07:00 |
  | Ubicación | Cernova |
  | Último capítulo | 307 |
  | Próxima acción | Ninguna |
  | Estado del Núcleo | Pendiente de conciliación externa |

  <text color="secondary" size="sm">Este punto de continuación queda provisional hasta contrastarlo con el Núcleo corregido.</text>
</box>

Cuando cargues el nuevo Núcleo, **lo utilizaré como fuente rectora**, verificaré los estados y las reglas actualizadas y retomaremos desde el punto que establezca.

No avanzaremos la historia, no gastaremos recursos y no asignaremos nuevos porcentajes hasta entonces.

Y quiero conservar una regla permanente: **cada vez que Take o sus compañeros utilicen una habilidad con éxito, se debe evaluar y registrar su progreso porcentual, aunque no suban de rango en ese momento.** Esa es una parte esencial de THE GAMER y no debimos perderla.

---

**User:**

evalua todo lo que hemos jugado, encuentra tus errores, y dame un promp para decirle a antigravity k debe de corregir, ademas, por ejemplo dejaste de mostrar afinidad....

---

**Assistant:**

Voy a auditar la continuidad desde el Núcleo histórico hasta los últimos capítulos, no solo las habilidades. Revisaré afinidades, EXP, atributos, inventario, misiones, macros, economía, combates y cronología. Luego te entregaré un prompt para Antigravity que

---

*This file was created with GPTAha Free. [Upgrade to remove this notice →](https://www.gptaha.com/pricing?utm_source=export_watermark)*
