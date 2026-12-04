# CONTEXT — el territorio: qué puede hacer cada uno y dónde

> Navegar: [[start]] · [[canary]] · [[state]] · [[profile]] · [[context]] · [[agreement]] · [[course]] · [[decisions]] · [[DEFERRED|diferidos]] · [[boveda/INDEX|bóveda]]

> Las herramientas, las máquinas y quién hace qué. Si una medición dice otra cosa, manda la medición.

## HERRAMIENTAS
- IA principal: Codex en la aplicación de escritorio.
- Otras IA para segundas opiniones: no confirmadas por Max.
- Programas del oficio: Obsidian para navegar el vault; Git para historial y recuperación; Python y PowerShell para órganos y validadores.

## MAPA DE MEMORIA — UNA COSA, UN LUGAR
- **Arranque único y memoria corta:** [[start]] y las ocho notas de `nucleo/`.
- **Mapa físico de carpetas:** [[00_MAPA_DE_CARPETAS]]; indica dónde buscar sin duplicar contenido.
- **Presente narrativo rector:** [[05_CONTINUIDAD/CURRENT_STATE]]; el detalle vigente está enlazado desde esa nota.
- **Carga modular:** [[00_INDICE_MODULAR_PC]]; decide qué módulos abrir según la escena.
- **Canon y contradicciones:** [[01_CANON/CANON]] y [[01_CANON/CONTRADICCIONES]].
- **Cronología, relaciones, conocimiento e hilos:** `05_CONTINUIDAD/`; no se duplican dentro de `nucleo/`.
- **Personajes:** `03_PERSONAJES/`; las fichas conservan historia, estado vigente y fuentes.
- **Fuentes originales:** `00_FUENTES/historia_original/`, solo lectura y consulta puntual.
- **Reglas de trabajo del proyecto:** [[AGENTS]]; Endosimbiosis añade el trato operativo de [[agreement]].
- **Histórico de trabajo cerrado:** [[boveda/INDEX|bóveda de Endosimbiosis]], que enlaza la memoria histórica sin copiarla.
- **Reportes de mantenimiento:** [[09_REPORTES/INDEX]]; evidencias y comparaciones, nunca canon narrativo.

## REGLA DE PRECEDENCIA

**Flujo confirmado por Max (2026-12-03):** el prompt `NUCLEO_TAKE/07_ROLEPLAY/PROMPT_V7_3.md` manda en el chat de juego. El PC consolida fuentes y genera el prompt transferible; Drive es archivo de consulta opcional. Las reglas siguientes gobiernan la consolidación del archivo, sin exigir su carga completa para jugar. El corte actual de Take está en `NUCLEO_TAKE/05_CONTINUIDAD/CURRENT_STATE_TAKE.md` (28 Ventisca, Año 1, 17:54); el CURRENT_STATE de la raíz pertenece a Sawardo pausado.
1. La fuente original y las correcciones autorales fijan los hechos.
2. `05_CONTINUIDAD/CURRENT_STATE.md` fija el presente narrativo.
3. `nucleo/state.md` fija el trabajo vivo de la sesión, no el canon narrativo.
4. Los índices orientan; nunca sustituyen a la fuente ni al estado rector.

## ESTADO DE PROYECTOS
- **Activo:** `NUCLEO_TAKE/`, continuidad `TAKE_GAMER_A1`; arranque en [[NUCLEO_TAKE/00_LEER_PRIMERO_TAKE]].
- **Pausado voluntariamente:** Núcleo Sawardo principal, preservado en 26 de Ventisca, Año 3, 21:56, día 985. Solo se reactiva cuando Max lo pida.
- **Cortafuegos:** el estado de Take no actualiza Sawardo ni provoca una convergencia entre protagonistas sin instrucción expresa de Max.

## ÓRGANOS (en `organos/`, los cambia solo la persona; los seis órganos y su segunda puerta, `secretos.py`)
- **guardián** — las reglas 1 y 2 del trato. Dos modos: prosa (por defecto: escritas, sin frenar; el canario mira la huella de `organos/` y los borrados) o código (`python3 instalar.py --guardian si`: además frena). Vive si: el canario dice «✅ guardián vivo» (código) o «⚪ guardián en prosa» sin 🔴 (prosa); en código, `python3 organos/guardian.py --ultimos 5` muestra sus frenos.
- **apartar** — en vez de borrar, mueve a `_BORRAR/<fecha>-<motivo>/`: `python3 organos/apartar.py <ruta> <motivo>`. Vive si: `python3 organos/apartar.py --selftest` termina sin falla.
- **libre** — tu llave: `python3 organos/libre.py 30` abre las carpetas vedadas por 30 minutos (pide tu clave); la jaula y la regla 1, nunca. Vive si: su `--selftest` termina sin falla.
- **canario** — pasa lista al empezar (pendientes, diferidos, carpeta correcta, prueba de vida del guardián, tus chequeos de `organos/chequeos.txt`, el candado de la jaula, la copia en git y lo que solo tú vacías). Vive si: su `--selftest` termina sin falla (y, en 🔴, avisa si falta el hook de secretos).
- **buscador** — busca en lo vivo y en todo el historial de git, y termina con un veredicto citable. Vive si: su `--selftest` termina sin falla.
- **DAISY** — quién hizo qué según git; frena el cierre si un commit quedó sin firma. Vive si: su `--selftest` termina sin falla. Si un commit quedó sin firma y ya no es el último, un commit firmado «atribuye <hash>: …» lo da por atribuido.
- **secretos** — la segunda puerta del guardián: git la llama antes de cada commit y lo frena si lleva una llave, una contraseña etiquetada o un DNI. Vive si: su `--selftest` termina sin falla y el canario no dice 🔴 por el hook de `pre-commit`.

## CARPETAS VEDADAS
> La lista NO vive aquí: vive en `organos/vedadas.txt`, en la jaula, para que la IA no pueda quitarle una carpeta. La escribe la persona a mano, una carpeta por línea (`~/.ssh` y `~/.secretos` ya vienen de fábrica). La IA la puede leer para saber dónde no entra.
