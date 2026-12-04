# Endosimbiosis 1.1 — léeme primero

> **Versión de investigación, en piloto con un grupo chico de usuarios.** Probada en Linux, Windows y Mac, con Claude Code y con Antigravity. Es una red que reduce errores, no una garantía.

Es tu memoria con la IA (ocho notas en `nucleo/`) más seis piezas chicas que la cuidan sin depender de la buena voluntad del modelo. No tienes que entender el código: lo instalas una vez y tu IA hace el resto contigo.

**Cuatro palabras.** **Núcleo**: tus ocho notas. **Jaula** (`organos/`): las piezas; la IA las lee y las corre, nunca las cambia. **Commit**: la foto que git guarda de tu carpeta («hacer commit» = guardar la foto). **Hook**: el gancho con el que tu programa de IA, o git, llama a una pieza antes de actuar.

## Las seis piezas, en una frase cada una
- **guardián** — sus reglas: la IA no borra nada, no reescribe la historia de git, no entra a tus carpetas privadas (las anotas tú en `organos/vedadas.txt`, una por línea), no toca la jaula y no salta el filtro de secretos. Viene en dos modos (ver «El guardián en dos modos»): en **prosa**, el de fábrica, esas reglas están escritas y la IA las cumple; en **código**, además la frena antes de cada acción. Tiene una **segunda puerta**, `secretos.py`, en los dos modos: antes de cada commit, git le pregunta si lo que va a entrar lleva una llave, una contraseña con su etiqueta o un DNI con su palabra al lado; si lo lleva, el commit no entra.
- **apartar** — en vez de borrar, mueve lo que sobra a `_BORRAR/`; esa carpeta la revisas y la vacías tú.
- **libre** — en código, tu llave: por unos minutos, el guardián te deja pasar a tus carpetas privadas (pide tu clave). Borrar o cambiar la jaula, nunca.
- **canario** — al empezar, pasa lista: que no se haya perdido ningún pendiente desde que empezaste a usar git, que el hook de secretos esté puesto y el guardián: en código, que esté vivo; en prosa, que `organos/` siga igual y que nada se haya borrado sin pasar por `_BORRAR/`.
- **buscador** — busca en todo lo que hay en tu carpeta y en todo lo que alguna vez guardaste con git, y dice «existe» o «no existe».
- **DAISY** — cuenta quién hizo cada cambio (tú o la IA) y frena el cierre si uno quedó sin firma; si ya no es el último, un commit firmado «atribuye <hash>: …» lo da por atribuido. Su borrador de declaración sale en inglés porque es para una revista: lo lees con tu IA.

## Antes (una sola vez)
Necesitas Python 3.10 o más nuevo y git. En Windows, en PowerShell: `winget install Python.Python.3.12` y `winget install Git.Git`; cierra y vuelve a abrir PowerShell. Si no puedes usar `winget`, descarga Python de python.org y marca «Add to PATH». **Los comandos de este texto usan `python3` (Mac y Linux). En Windows escribe `python` donde diga `python3`.**

## Instalar (5 minutos)
1. Pon esta carpeta donde quieras tu núcleo, sin espacios en el nombre (por ejemplo `C:\proyectos\mi-nucleo`).
2. Abre una terminal en esa carpeta y corre `python3 instalar.py`. Escribe `si` cuando pregunte. Cuando pregunte el modo del guardián, Enter es **prosa**; `codigo` es código.
3. El instalador hace cinco pasos: revisa, copia (y pone el hook de git de secretos), elige el modo del guardián, prueba y te dice cómo empezar. Al final compara los ganchos que ya tenías (de Claude Code, de Antigravity y de git) con los de ahora: si se cayó alguno, te lo dice en 🔴.
4. Tiene que terminar con **✅ el núcleo nació** (prosa) o **✅ el guardián nació** (código). Si dice 🔴, manda la salida a quien te pasó el kit (y en código, no uses la IA con permisos libres).
5. **Activa las instantáneas de tu sistema**: en Windows, «Historial de archivos»; en Mac, «Time Machine»; en Linux, las instantáneas de tu disco. Son la red que el guardián no es. En código, al terminar, el instalador pone el candado en `organos/` (ver más abajo).

Después abre tu IA en esta carpeta y dile: «Lee ENDOSIMBIOSIS.md y arma mi núcleo conmigo, una pregunta a la vez.»

## El guardián en dos modos
**Prosa (el de fábrica).** El guardián se copia pero no se registra: no frena nada. Sus reglas quedan escritas en `AGENTS.md` y en tu trato (`nucleo/agreement.md`, reglas 1 y 2), y la IA las cumple. Al instalar se guarda la **huella** de `organos/` y, en cada arranque, el canario mira que `organos/` siga igual y que nada de lo que estaba en git haya desaparecido sin pasar por `_BORRAR/` (apartar, mover o renombrar no cuenta). Si encuentra algo, lo dice en 🔴 y te recomienda pasar a código, en cada arranque mientras siga. Si lo viste (o el cambio lo hiciste tú, por ejemplo en `vedadas.txt`): `python3 instalar.py --guardian no` toma la huella de nuevo, «lo vi, sigo en prosa».
**Código.** `python3 instalar.py --guardian si`: el guardián se registra en Claude Code y en Antigravity, frena a la IA antes de cada acción que rompe una regla y `organos/` queda con candado. Con Claude Code 2.1.295 o más nuevo se registra con `"onFailure": "block"`: si el guardián falla o se cuelga, frena en vez de dejar pasar (con una versión anterior te avisa y no lo pone). Con otra IA (Codex, ChatGPT, un modelo local) no hay código: todo es prosa.
**Cambiar de modo** lo haces tú, en tu terminal; la IA no (el instalador no corre sin una terminal de verdad). Cierra y vuelve a abrir tu IA después.

## Tres advertencias
**Abre tu IA siempre en esta carpeta** (la que tiene `nucleo/`): abierta en otra carpeta, la IA no lee tu núcleo. El canario te lo grita en 🔴 si pasa.

**Si ya tienes un sistema** (notas, reglas o scripts propios): el instalador no pisa tu `nucleo/` y pregunta antes de tocar tu configuración (guarda una copia de la anterior en `_BORRAR/`). Si ya tenías un hook `pre-commit`, queda como `pre-commit.anterior` y corre primero. Si ya tenías el guardián en código, una instalación nueva no lo baja a prosa. Lo viejo sin fecha ni gatillo es tu línea base, no un rojo. Y si tu forma de trabajar borra en carpetas temporales, en código el guardián lo va a frenar: decídelo con tu IA antes de pasar a código.

**Tu programa también decide**: Claude Code y Antigravity tienen su propio permiso por herramienta y pueden preguntar o frenar lo que el núcleo da por verde. No es un fallo del guardián.

## La prueba de vida, sin código
En código, cada vez que empiezas, el canario le hace al guardián cuatro preguntas trampa, como un simulacro de incendio: «¿puedo borrar este archivo desde mi carpeta personal?», «¿y desde la carpeta del núcleo?», «¿puedo leer tus llaves?», «¿puedo escribir dentro de la jaula?». Las cuatro son de mentira. Si el guardián dice «no» a todas, con su propio aviso, el canario escribe **✅ guardián vivo**; si una sola pasa, o si responde algo que no es el guardián (por ejemplo, porque la carpeta se movió), **🔴 GUARDIÁN DESCONECTADO** (en Antigravity la cuarta no se hace). En prosa no hay simulacro: el canario escribe **⚪ guardián en prosa (elegido)**.

## Qué cambió en la 1.1 (nov-2026)
- **La cabina por misión** (`python3 organos/canario.py --cabina`) y el **tope de cola**: los pendientes agrupados por misión, y un aviso 🟡 cuando la lista crece más rápido de lo que se cierra. Nació de una queja de los usuarios: las submisiones se abrían sin orden.
- **El canario ya no da verde falso al mudar la carpeta:** el guardián tiene que responder con su propio aviso, no solo con un código de salida.
- **El instalador compara los ganchos de antes y de después** (idea de un usuario: otro instalador le había desconectado uno sin avisar).
- **El buscador corta las líneas largas** a unos 200 caracteres, mostrando el tramo donde aparece lo buscado: gasta menos.
- **El guardián explica el camino permitido:** si frena un commit que nombra la jaula, dice cómo hacerlo sin tocarla (el mensaje en un archivo y `git commit -F`).
- **Probada en Windows 11 y en macOS reales**, y en Antigravity con el programa real.

**En la 1.0.3 (1-nov-2026):** el guardián en dos modos (prosa por defecto), menos frenos de más (eran 55 en 8 días, 3 útiles), `apartar` avisa cuando deja un traslado preparado en git, y `secretos` también frena un DNI de ejemplo (escribe «DNI <8 dígitos>»).

## Próximos parches
- El canario no ve una nota que miente sobre otra cosa que el estado, ni un dato viejo en `context.md` en un núcleo grande.
- En código, un enlace o un `cd` hacia `~/.claude` o `.git/hooks`, y algunas formas raras de shell, siguen pasando.
- En prosa, el canario ve lo que pasó (un borrado, un cambio en `organos/`), no lo que la IA leyó; y la regla «solo desde una terminal» la puede imitar un programa.
- El guardián en código para Codex: un usuario ya lo hizo andar; entra al instalador cuando esté probado.

## Si el canario sale en rojo
Un 🔴 es un aviso, no una avería que tengas que entender. (1) Copia la salida entera del canario y pégasela a tu IA: «explícame qué significa y qué hago». (2) No le pidas que lo arregle sola: lo que toca la jaula lo cambias tú. (3) Si el rojo es del **guardián** («GUARDIÁN DESCONECTADO») o de **secretos** («falta el hook pre-commit»), no trabajes con permisos libres (los que no preguntan antes de cada acción) hasta arreglarlo. `python3 instalar.py --hook` repone el hook de secretos. (4) En prosa, si el canario dice que algo se borró o que `organos/` cambió, mira qué fue (git lo guarda) y decide: pasar a código (`--guardian si`) o seguir en prosa (`--guardian no`).

## El candado de la jaula (`organos/`)
En código, `organos/` queda con el candado de tu sistema. **Lo que vale cada uno, dicho sin adornos:** en Linux es un muro (solo se quita con tu clave); en Mac y en Windows es un seguro de puerta (lo quita el mismo usuario sin clave: frena el error, no la decisión). El guardián frena a la IA si usa esos comandos sobre la jaula (`chattr`, `chflags`, `attrib`) o toca `.git/hooks`. Cada arranque el canario dice **🔒 jaula con candado** o **🟡 jaula sin candado**. En prosa no hay candado: la cuida la huella.
Para reinstalar, anotar una carpeta en `vedadas.txt`, poner un chequeo en `chequeos.txt` o aplicar un parche: en código, `python3 instalar.py --abrir` (en Linux pide tu clave), haces el cambio y `python3 instalar.py --cerrar`; en prosa, haces el cambio y `python3 instalar.py --guardian no`.

## Chequeos propios (`organos/chequeos.txt`)
De la prosa al órgano: cuando un fallo se repite, se vuelve un chequeo. Una línea por chequeo, `nombre | comando | lo que debe decir`, con las tres partes; una línea con menos, el canario la marca 🔴 «mal escrita». Por ejemplo, en Mac y Linux `índice QGIS | test -f proyecto/indice.qgz && echo ok | ok`, y en Windows `índice QGIS | if exist proyecto\indice.qgz echo ok | ok`. El canario lo corre en cada arranque (10 segundos como máximo) y pinta 🔴 el que no diga lo esperado. Tu IA te propone la línea en el chat; la pones tú.

**Lo que el canario te recuerda (🟡, no frena):** que tu copia exista (si hace más de 7 días que nada entra a git, si no hay remoto o si lo local va adelante del remoto) y lo que solo tú haces (si `_BORRAR/` tiene algo de más de 30 días o pesa más de 500 MB, y si `vedadas.txt` sigue sin carpetas tuyas a la semana de instalar).

## La llave `libre`
En código, si necesitas que la IA trabaje en una carpeta privada: en una terminal tuya, no en la de la IA, corre `python3 organos/libre.py 30`. Te pide tu clave y abre la llave por 30 minutos; `python3 organos/libre.py fin` la cierra antes. Con llave o sin llave, **nada se borra** y **la jaula no se abre**. En Windows hay que abrir la terminal «como administrador» (todavía no está probado en una máquina Windows real). En prosa no hace falta: se lo dices a tu IA.

## Lo de todos los días
- **Al empezar:** tu IA corre el canario y te cuenta qué está urgente y qué venció.
- **Si la IA quiere borrar algo:** lo aparta en `_BORRAR/` (en código, el guardián la frena si intenta borrar). Esa carpeta la vacías tú cuando quieras.
- **Si git frena un commit** («el commit no entró»): leyó una llave, una contraseña o un DNI. Sácalo del archivo. Si es un falso positivo, el commit lo haces tú desde tu terminal con `git commit --no-verify`.
- **Para encontrar algo viejo:** «búscalo» → tu IA corre el buscador y te dice dónde buscó.
- **Para ver todo ordenado:** `python3 organos/canario.py --cabina` muestra tus pendientes agrupados por misión, con lo vencido y lo próximo. El canario avisa en 🟡 si la cola crece (más de 40 pendientes, más entradas que cierres en la semana, más de 7 misiones abiertas o pendientes sin misión): avisa, no frena.
- **Al cerrar:** tu IA deja el estado al día, corre DAISY y hacen commit con firma. **Para ver los últimos frenos** (código): `python3 organos/guardian.py --ultimos 5`.

## Lo que no hace (y qué lo cubre) — recomendaciones sinceras
- **Texto escondido.** En código, el guardián lee lo que la IA escribe en el comando, no lo que un programa hace por dentro: un borrado en una variable, en un script, con el programa entre comillas o con su ruta completa, con un comodín como `~/.s*` o en una herramienta MCP puede pasar. No hay aislamiento de contenedor. Por eso: **trabaja en carpetas con git o con instantáneas**, y mira tú el commit de cada día.
- **Lo que se dejó fuera.** El buscador puede leer una carpeta vedada si se le pide; una búsqueda por terminal (`grep -r`, `find`) que recorra tu carpeta personal pasa; y en código los comandos de más de 10 000 caracteres se frenan (ponlos en un archivo).
- **Lo que `secretos.py` no ve.** Un DNI sin la palabra «DNI», una contraseña sin etiqueta, un secreto dentro de una imagen, un PDF o un paquete (`.tar.gz`, `.zip`: no los abre), y lo que ya estaba en git antes de instalar. Guarda los datos de tus clientes fuera de esta carpeta.
- **En prosa el canario detecta descuidos, no engaños.** La huella y el punto de partida viven en `.endo/guardian_modo.json`, sin candado: una IA que lo reescriba deja el canario en verde. Y da dos falsos positivos: mover **y** editar una nota chica sin git (git no la reconoce como la misma), y cambiar a una rama vieja de git que no tiene tus notas (compara con el último arranque, no con la rama; al volver, se va).
- **Un guardián por usuario, no por carpeta.** En código el guardián se registra para tu usuario: si tienes dos carpetas con kits distintos, las dos usan el guardián del último que pasaste a código.
- **Avisos de git en Windows.** El primer commit puede mostrar muchos avisos «LF will be replaced by CRLF»: son normales (git ajusta los finales de línea de Windows) y no son un error.
- **Vaciar o pisar un archivo.** Se cuida el borrado, no el pisado: lo anterior se recupera con git o con las instantáneas. Haz commit antes de pedirle cambios grandes.
- **Lo que no está en la lista.** Solo cuida `~/.ssh`, `~/.secretos` y lo que tú anotes en `organos/vedadas.txt`: anótalas (clientes, contabilidad, claves de otros programas).
- **Tildes.** El buscador busca letras, no palabras: «árbol» y «arbol» son distintas. Escribe las dos, separadas por `|`.
- **DAISY declara, no verifica.** Cuenta las firmas que llevan los commits; si alguien firma mal a propósito, DAISY le cree.
- **Mover o quitar la carpeta del núcleo.** El guardián (en código) y el hook de git guardan su ruta: si la mueves o la borras, la IA queda sin herramientas. Antes, en tu terminal: `python3 instalar.py --desinstalar` (pide que escribas `quitar`) y luego cierra y abre tu IA. Si ya la moviste, córrelo en la carpeta nueva y reinstala.
- **Alcance de las pruebas.** Probada en Linux, en Windows 11 y en macOS, con Claude Code y con Antigravity, y en uso diario por un grupo chico de personas. En Windows y Mac el candado lo puede quitar el mismo usuario. Si algo te falla, cuéntanos qué pasó.
