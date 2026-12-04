#!/usr/bin/env python3
"""
instalar.py — Endosimbiosis 1.1. Lo corre la PERSONA, no la IA. Cinco pasos, y nunca borra nada.

(Los comandos están con python3, que es el nombre en Mac y Linux. En Windows escribe python.)
  python3 instalar.py                    instala en la carpeta donde está este archivo
  python3 instalar.py C:/proyectos/mi-nucleo
  python3 instalar.py --si               no pregunta (para repetir la instalación; el guardián queda en prosa)
  python3 instalar.py --guardian si      pasa el guardián a CÓDIGO: registrado, frena a la IA antes de cada acción, con candado
  python3 instalar.py --guardian no      lo pasa a PROSA (sus reglas escritas, sin frenar); otra vez en prosa = «lo vi, sigo en prosa»
  python3 instalar.py --abrir            quita el candado de organos/ (para reinstalar, editar vedadas.txt o chequeos.txt, o un parche)
  python3 instalar.py --cerrar           lo vuelve a poner y lo comprueba
  python3 instalar.py --hook             solo pone (o repone) el hook pre-commit de git que llama a organos/secretos.py
  python3 instalar.py --desinstalar      quita lo que puso la instalación (antes de mover o borrar la carpeta); pide escribir «quitar»

Los cinco pasos:
  1. Revisa: Python, git, Claude Code y Antigravity; y si ya tienes un sistema (núcleo, órganos u otro guardián),
     lo dice y no lo toca sin preguntarte.
  2. Copia: el núcleo de 8 notas (solo si no tienes uno), los órganos, planes/, boveda/ y crea _BORRAR/. Si hay git, pone el hook
     pre-commit que llama a organos/secretos.py (la segunda puerta del guardián: una llave, una contraseña o un DNI no entran a un commit).
     Si ya tenías otro hook pre-commit, lo guarda en _BORRAR/ y lo deja como pre-commit.anterior: el nuevo lo llama primero.
  3. El modo del guardián (1.0.3). PROSA, por defecto: el guardián se copia pero no se registra; sus reglas quedan escritas
     (AGENTS.md y nucleo/agreement.md) y el canario toma la huella de organos/ y mira los borrados que no pasaron por _BORRAR/.
     CÓDIGO: lo registra a nivel de USUARIO, en Claude Code (~/.claude/settings.json, con "onFailure": "block" desde la
     versión 2.1.295) y en Antigravity (~/.gemini/config/hooks.json): vigila en cualquier carpeta donde abras la IA. Si esos
     archivos ya existen, pregunta antes y guarda una copia del anterior en _BORRAR/<hoy>-instalacion/.
  4. Prueba: cada órgano con su --selftest (también secretos), y el nacimiento: `apartar` tiene que mover un archivo a _BORRAR/ y,
     en código, el guardián registrado tiene que frenar un borrado de prueba.
  5. Listo: en código, pone el candado del sistema sobre organos/ (Linux: chattr +i con tu clave, es un muro; Mac: chflags uchg y
     Windows: attrib +r, que son un seguro de puerta: los quita el mismo usuario), te pide activar las instantáneas de tu sistema, anotar tus carpetas privadas en organos/vedadas.txt
     (a mano: la IA no puede escribir ese archivo) y te dice cómo empezar.
"""
import sys, os, re, json, shutil, subprocess, datetime, importlib.util
from pathlib import Path

sys.dont_write_bytecode = True                          # con candado, organos/ no puede tener __pycache__

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

KIT = Path(__file__).resolve().parent
HOY = datetime.date.today().isoformat()
HOME = Path.home()
PY = "python" if os.name == "nt" else "python3"           # el nombre con el que esta persona corre Python (como hace el guardián con APARTAR)
SI = "--si" in sys.argv
ONFAILURE_DESDE = (2, 1, 295)                             # Claude Code: con "onFailure": "block", un guardián que vence o falla frena
INI, FIN = "<!-- endosimbiosis:inicio -->", "<!-- endosimbiosis:fin -->"
BLOQUE = f"""{INI}
## Endosimbiosis v1
Antes de hacer nada, lee `nucleo/start.md` y síguelo. La guía está en `ENDOSIMBIOSIS.md`.
Los órganos están en `organos/` (guardián, apartar, libre, canario, buscador, DAISY; y `secretos.py`, que git llama antes de cada commit). Los cambia solo tu humano; tú no.
Una llave, una contraseña o un DNI no entran a un commit: si `secretos.py` frena el tuyo, díselo a tu humano; no uses `--no-verify`.
Las reglas del guardián: no borras (apartas), no reescribes la historia de git, no entras a ~/.ssh, ~/.secretos ni a las carpetas de `organos/vedadas.txt`, no escribes en `organos/`, en `.endo/guardian_modo.json` (la huella del modo prosa) ni en los hooks, y no saltas el filtro de secretos. En prosa (el modo por defecto) nadie te frena: las cumples tú, y el canario mira si se rompió alguna. En código, además te frena: si te frena, no busques otro camino; lee su motivo y díselo a tu humano.
Nada se borra: `{PY} organos/apartar.py <ruta> <motivo>` lo mueve a `_BORRAR/`. Antes de decir «no existe»:
`{PY} organos/buscar.py "palabra|sinónimo"`.
{FIN}
"""


def decir(s=""):
    print(s, flush=True)


def preguntar(texto):
    if SI:
        return True
    return input(f"   {texto} Escribe si y Enter: ").strip().lower() in ("si", "sí", "s")


def copia_de_respaldo(destino, ruta, motivo="instalacion"):
    """Guarda una copia del archivo de antes en _BORRAR/<hoy>-<motivo>/ (no lo mueve: el original sigue)."""
    aparte = destino / "_BORRAR" / f"{HOY}-{motivo}"
    aparte.mkdir(parents=True, exist_ok=True)
    final = aparte / (ruta.as_posix().strip("/").replace("/", "__").replace(":", ""))
    shutil.copy2(ruta, final)
    return final


def comando_guardian(destino):
    g = (destino / "organos" / "guardian.py").as_posix()
    if os.name == "nt":                                   # probado en Windows con agy (D168): sin comillas, barras /
        return f"python -B {g}"
    py = sys.executable
    return f'"{py}" -B "{g}"' if " " in py + g else f"{py} -B {g}"


def version_claude():
    """La versión de Claude Code como tupla (2, 1, 316), o None si no está o no se entiende."""
    if not shutil.which("claude"):
        return None
    rc, out = correr(["claude", "--version"], KIT, timeout=30)
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", out) if rc == 0 else None
    return tuple(int(x) for x in m.groups()) if m else None


def con_onfailure():
    """¿Se puede poner "onFailure": "block"? Solo con Claude Code 2.1.295 o más nuevo (https://code.claude.com/docs/en/hooks)."""
    v = version_claude()
    if v and v >= ONFAILURE_DESDE:
        return True
    decir(f"   ⚪ Claude Code {'.'.join(map(str, v)) if v else '(no encuentro su versión)'}: no pongo \"onFailure\": \"block\" (pide la 2.1.295"
          f" o más nueva; sin él, un guardián que falla o se cuelga deja pasar). Cuando lo actualices: {PY} instalar.py --guardian si")
    return False


def entradas(datos, cmd):
    """Las entradas de hook de Claude Code (PreToolUse) que corren exactamente este comando."""
    grupos = (datos.get("hooks") or {}).get("PreToolUse") if isinstance(datos.get("hooks"), dict) else None
    return [h for g in (grupos if isinstance(grupos, list) else []) if isinstance(g, dict)
            for h in (g.get("hooks") if isinstance(g.get("hooks"), list) else []) if isinstance(h, dict) and h.get("command") == cmd]


def ganchos(destino, home=None):
    """1.1 (idea de David, entrega 2b: un instalador ajeno le desconectó un gancho sin avisar): todos los ganchos que hay hoy,
    en Claude Code y Antigravity (del usuario y de esta carpeta) y en git. Solo lee; un archivo ilegible cuenta como un gancho."""
    home, vistos = Path(home or HOME), set()
    for casa, archivo in (("Claude Code", home / ".claude" / "settings.json"), ("Claude Code", destino / ".claude" / "settings.json"),
                          ("Antigravity", home / ".gemini" / "config" / "hooks.json"), ("Antigravity", destino / ".agents" / "hooks.json")):
        if not archivo.exists():
            continue
        try:
            datos = json.loads(archivo.read_text(encoding="utf-8") or "{}")
        except (ValueError, OSError):
            vistos.add(f"{casa} · {archivo} (no se puede leer)")
            continue
        grupos = datos.get("hooks") if casa == "Claude Code" else datos
        for nombre, eventos in (grupos.items() if isinstance(grupos, dict) else []):
            pares = [(nombre, eventos)] if casa == "Claude Code" else (eventos.items() if isinstance(eventos, dict) else [])
            for evento, lista in pares:
                for g in (lista if isinstance(lista, list) else []):
                    for h in ((g.get("hooks") or []) if isinstance(g, dict) else []):
                        if isinstance(h, dict):
                            vistos.add(f"{casa} · {evento} · {h.get('command', '?')}")
    rc, ruta = correr(["git", "rev-parse", "--git-path", "hooks"], destino)
    carpeta = (destino / ruta.strip()) if rc == 0 and ruta.strip() else None
    if carpeta and carpeta.is_dir():
        vistos |= {f"git · {h.name}" for h in carpeta.iterdir() if h.is_file() and not h.name.endswith(".sample")}
    return vistos


def revisar_ganchos(antes, destino, home=None):
    """Compara los ganchos de antes con los de ahora. Devuelve False si se cayó alguno (lo dice en 🔴)."""
    ahora = ganchos(destino, home)
    faltan, nuevos = sorted(antes - ahora), sorted(ahora - antes)
    for f in faltan:
        decir(f"   🔴 este gancho estaba antes de instalar y ya no está: {f[:150]}")
    if faltan:
        decir("   → Revísalo antes de seguir: la copia de cada archivo que toqué está en _BORRAR/.")
        return False
    decir("   ✅ ganchos: " + (f"los {len(antes)} que ya tenías siguen" if antes else "no tenías ninguno")
          + (f"; agregué {len(nuevos)} (el guardián y el de secretos)" if nuevos else ""))
    return True


def registrar(destino, archivo, casa):
    """Agrega el guardián al archivo de hooks de usuario de Claude Code o de Antigravity, sin quitar nada de lo que hay."""
    cmd = comando_guardian(destino)
    datos = {}
    if archivo.exists():
        try:
            datos = json.loads(archivo.read_text(encoding="utf-8") or "{}")
        except ValueError:
            decir(f"   ⚪ {archivo} no se puede leer: no lo toco. Agrega a mano este hook: {cmd}")
            return False
        if cmd in json.dumps(datos):
            sin_bloqueo = [h for h in entradas(datos, cmd) if h.get("onFailure") != "block"] if casa == "Claude Code" else []
            if sin_bloqueo and con_onfailure():                  # 1.0.3: un registro de antes, sin "onFailure": "block"
                decir(f"   copia del anterior en {copia_de_respaldo(destino, archivo)}")
                for h in sin_bloqueo:
                    h["onFailure"] = "block"
                archivo.write_text(json.dumps(datos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                decir(f"   ✅ {casa}: el guardián ya estaba registrado; le agregué \"onFailure\": \"block\" (si falla o se cuelga, frena)")
                return True
            decir(f"   ✅ {casa}: el guardián ya estaba registrado en {archivo}")
            return True
        otros = [h for h in json.dumps(datos).split('"command": ')[1:] if "guardia" in h.lower() or "jaula" in h.lower()]
        if otros:
            decir(f"   ⚪ {casa}: ya tienes otro guardián o jaula registrado; lo dejo como está (los dos van a frenar)")
        if not preguntar(f"{casa}: ¿agrego el guardián a {archivo}? (guardo una copia del anterior en _BORRAR/)"):
            decir(f"   ⚪ no lo toqué. Para hacerlo a mano, agrega un hook PreToolUse con matcher \"*\" y comando: {cmd}")
            return False
        decir(f"   copia del anterior en {copia_de_respaldo(destino, archivo)}")
    hook = {"matcher": "*", "hooks": [{"type": "command", "command": cmd, "timeout": 15}]}
    if casa == "Claude Code":
        if con_onfailure():
            hook["hooks"][0]["onFailure"] = "block"
        datos.setdefault("hooks", {}).setdefault("PreToolUse", []).append(hook)
    else:
        datos["endosimbiosis-guardian"] = {"PreToolUse": [hook]}
    archivo.parent.mkdir(parents=True, exist_ok=True)
    archivo.write_text(json.dumps(datos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    decir(f"   ✅ {casa}: guardián registrado en {archivo} (vale para todas tus carpetas)")
    return True


def ruta_guardian(cmd):
    """La ruta de organos/guardian.py que nombra un comando de hook (con o sin comillas), o None."""
    m = re.search(r'"([^"]*organos/guardian\.py)"|(\S*organos/guardian\.py)', cmd)
    return (m.group(1) or m.group(2)) if m else None


def es_nuestro(cmd, propio):
    """¿Este hook es el guardián de ESTA carpeta (con cualquier Python), o el de una carpeta de Endosimbiosis que ya no
    existe? Nunca uno ajeno."""
    if cmd == propio:
        return True
    ruta, mia = ruta_guardian(cmd), ruta_guardian(propio)
    if not ruta:
        return False
    return not Path(ruta).exists() or bool(mia) and Path(ruta).resolve() == Path(mia).resolve()


def limpiar(datos, propio):
    """Saca de un archivo de hooks ya leído (Claude Code o Antigravity) las entradas del guardián propio o muerto.
    Cambia `datos` y devuelve los comandos quitados. Lo que no es nuestro queda igual."""
    quitados = []
    for nombre in ("hooks", "endosimbiosis-guardian"):          # Claude Code · Antigravity
        dueno = datos.get(nombre)
        grupos = dueno.get("PreToolUse") if isinstance(dueno, dict) else None
        if not isinstance(grupos, list):
            continue
        vaciados = []
        for g in grupos:
            hs = g.get("hooks") if isinstance(g, dict) else None
            if not isinstance(hs, list):
                continue
            fuera = [h for h in hs if isinstance(h, dict) and es_nuestro(str(h.get("command", "")), propio)]
            if fuera:
                quitados += [h["command"] for h in fuera]
                g["hooks"] = [h for h in hs if not any(h is f for f in fuera)]
                if not g["hooks"]:
                    vaciados.append(g)
        if vaciados:                                          # solo se quita lo que quedó vacío por nosotros
            dueno["PreToolUse"] = [g for g in grupos if not any(g is v for v in vaciados)]
            if not dueno["PreToolUse"]:
                del dueno["PreToolUse"]
                if not dueno:
                    del datos[nombre]
    return quitados


def desinstalar(destino):
    """Quita lo que puso la instalación: el guardián de esta carpeta (o de una que ya no existe) en los hooks de usuario,
    el hook pre-commit de secretos (vuelve pre-commit.anterior) y el candado. Lo corre la PERSONA en su terminal:
    muestra qué va a quitar y pide escribir «quitar» (no vale --si, y sin una terminal de verdad no corre)."""
    decir("🌱 Endosimbiosis 1.1 — quitar")
    if not sys.stdin.isatty():
        decir("🔴 Esto lo corre la persona en su propia terminal, no la IA: abre una terminal y escribe el comando tú."); return 1
    propio, plan = comando_guardian(destino), []
    for archivo in (HOME / ".claude" / "settings.json", HOME / ".gemini" / "config" / "hooks.json"):
        if not archivo.exists():
            continue
        try:
            datos = json.loads(archivo.read_text(encoding="utf-8") or "{}")
        except ValueError:
            decir(f"   ⚪ {archivo} no se puede leer: no lo toco (busca a mano la línea con organos/guardian.py)"); continue
        quitados = limpiar(datos, propio)
        if quitados:
            plan.append((archivo, datos))
            for q in quitados:
                falta = ruta_guardian(q) and not Path(ruta_guardian(q)).exists()
                decir(f"   se quita de {archivo}: {q}" + (" (esa carpeta no existe ahora; si está en un disco desconectado, conéctalo antes)" if falta else ""))
    hook = anterior = None
    if shutil.which("git") and (destino / ".git").exists():
        rc, ruta = correr(["git", "rev-parse", "--git-path", "hooks/pre-commit"], destino)
        h = (destino / ruta.strip().splitlines()[0]).resolve() if rc == 0 and ruta.strip() else None
        if h and h.exists() and MARCA_HOOK in h.read_text(encoding="utf-8", errors="replace"):
            hook, anterior = h, h.with_name("pre-commit.anterior")
            decir(f"   se aparta el hook de secretos {hook}" + (" y vuelve tu pre-commit de antes" if anterior.exists() else ""))
    abrir = (destino / "organos").is_dir() and con_candado(destino)
    if abrir:
        decir("   se quita el candado de organos/")
    if not plan and not hook and not abrir:
        decir("   ✅ no hay nada de Endosimbiosis puesto para esta carpeta (ni de carpetas que ya no existen)"); return 0
    if input("   Escribe quitar y Enter para hacerlo: ").strip().lower() != "quitar":
        decir("   No toqué nada."); return 0
    for archivo, datos in plan:
        decir(f"   copia del anterior en {copia_de_respaldo(destino, archivo, 'desinstalacion')}")
        archivo.write_text(json.dumps(datos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if hook:
        aparte = destino / "_BORRAR" / f"{HOY}-desinstalacion"
        aparte.mkdir(parents=True, exist_ok=True)
        shutil.move(str(hook), str(aparte / f"pre-commit-{datetime.datetime.now():%H%M%S}"))
        if anterior.exists():
            anterior.replace(hook)
    if abrir and not candado(destino, False, aviso=False):
        decir(f"   ✅ el guardián ya no está registrado, pero organos/ sigue con candado: quítalo ({PY} instalar.py --abrir) antes de moverla.")
        return 1
    decir("   ✅ listo: el guardián ya no está registrado para esta carpeta. Cierra y vuelve a abrir tu IA (lee sus hooks al")
    decir(f"   arrancar); después ya puedes mover o quitar la carpeta. Para volver a instalar, corre {PY} instalar.py desde donde quede.")
    return 0


def canario_del_kit():
    """El canario del kit (no el del destino, que puede no existir): lee el candado y guarda el modo y la huella."""
    spec = importlib.util.spec_from_file_location("canario_del_kit", KIT / "organos" / "canario.py")
    canario = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(canario)
    return canario


def con_candado(destino):
    """¿organos/ tiene el candado del sistema? Lo lee el canario (lsattr / ls -lO / attrib)."""
    try:
        return not any("jaula sin candado" in a for a in canario_del_kit().muro(destino)[0])
    except Exception:
        return False


def registrado_aqui(destino):
    """¿El guardián de ESTA carpeta ya está registrado (Claude Code o Antigravity)? Entonces está en código."""
    g = (destino / "organos" / "guardian.py").as_posix()
    for archivo in (HOME / ".claude" / "settings.json", HOME / ".gemini" / "config" / "hooks.json"):
        try:
            if g in archivo.read_text(encoding="utf-8"):
                return True
        except OSError:
            pass
    return False


def elegir_modo(destino):
    """Paso 3 de la instalación: prosa (por defecto) o código. Devuelve True si es código. Si el guardián de esta carpeta ya
    está registrado (una 1.0.2, o una instalación repetida), sigue en código: el instalador no lo baja a prosa sin que se pida."""
    if registrado_aqui(destino):
        decir(f"   el guardián de esta carpeta ya está registrado: sigue en código (para pasarlo a prosa: {PY} instalar.py --guardian no)")
        return True
    decir("   El guardián tiene dos modos. PROSA (por defecto): sus reglas quedan escritas y la IA las cumple; no frena nada, y el")
    decir("   canario te avisa si se rompió una (algo borrado sin pasar por _BORRAR/, un cambio en organos/). CÓDIGO: además frena a la")
    decir("   IA antes de cada acción (Claude Code y Antigravity) y pone el candado en organos/. Se cambia cuando quieras: --guardian si / no.")
    if SI:
        decir("   modo: prosa (por defecto)")
        return False
    return input("   Enter = prosa · escribe codigo y Enter para que frene: ").strip().lower() in ("codigo", "código")


def cambiar_modo(destino, valor):
    """--guardian si|no. Lo corre la persona en su terminal, no la IA (sin una terminal de verdad no corre).
    si: registra el guardián (con onFailure si se puede), prueba que frena y pone el candado.
    no: lo quita de los hooks (solo el de esta carpeta o el de una que ya no existe), y toma la huella de organos/ y el punto de
    partida para ver borrados. Correrlo en prosa otra vez es «lo vi, sigo en prosa»: huella y punto de partida nuevos."""
    global SI
    if valor not in ("si", "no"):
        decir(f"uso: {PY} instalar.py --guardian si   (código: frena)   ·   {PY} instalar.py --guardian no   (prosa: reglas escritas)"); return 2
    decir(f"🌱 Endosimbiosis 1.0.3 — guardián en {'código' if valor == 'si' else 'prosa'}")
    if not sys.stdin.isatty():
        decir("🔴 Esto lo corre la persona en su propia terminal, no la IA: abre una terminal y escribe el comando tú."); return 1
    if not (destino / "organos" / "guardian.py").exists():
        decir(f"🔴 no hay organos/guardian.py en {destino}: primero instala ({PY} instalar.py)"); return 1
    canario = canario_del_kit()
    antes = canario.leer_modo(destino).get("modo")
    if valor == "si":
        SI = True                                              # la persona lo pidió: no vuelve a preguntar por cada archivo
        ok = [registrar(destino, HOME / ".claude" / "settings.json", "Claude Code")]
        if shutil.which("agy") or (HOME / ".gemini").exists():
            ok.append(registrar(destino, HOME / ".gemini" / "config" / "hooks.json", "Antigravity"))
        if not any(ok):
            decir("🔴 el guardián no quedó registrado: sigue como estaba"); return 1
        canario.guardar_modo(destino, "codigo", "cambio a código")
        vive, lineas = canario.prueba_de_vida(destino)
        for l in lineas:
            decir("   " + l)
        if not vive:
            decir("🔴 El guardián no frena. No uses la IA con permisos libres y manda esta salida."); return 1
        candado(destino, True)
        decir("   ✅ guardián en código. Cierra y vuelve a abrir tu IA (lee sus hooks al arrancar).")
        return 0
    quitar_registro(destino)
    if con_candado(destino):                                   # 1.0.3, prueba en Windows: en prosa no hay candado (como dice el LEEME)
        decir("   quito el candado de organos/ (en prosa la cuida la huella)")
        candado(destino, False, aviso=False)
    nota = "lo vi, sigo en prosa" if antes == "prosa" else "cambio a prosa"
    canario.guardar_modo(destino, "prosa", nota)
    decir(f"   ⚪ guardián en prosa ({nota}): sus reglas quedan escritas en AGENTS.md y en el trato; huella de organos/ y punto de")
    decir("   partida para ver borrados tomados hoy. El canario te avisa si algo cambia.")
    decir("   Cierra y vuelve a abrir tu IA (lee sus hooks al arrancar).")
    return 0


def quitar_registro(destino):
    """Quita de los hooks de usuario el guardián de esta carpeta (o de una que ya no existe), con copia fuera de git.
    Lo usan --guardian no y la instalación en código cuando algo falla después de registrar. Devuelve cuántos quitó."""
    n = 0
    for archivo in (HOME / ".claude" / "settings.json", HOME / ".gemini" / "config" / "hooks.json"):
        try:
            datos = json.loads(archivo.read_text(encoding="utf-8") or "{}") if archivo.exists() else None
        except ValueError:
            decir(f"   ⚪ {archivo} no se puede leer: no lo toco (busca a mano la línea con organos/guardian.py)"); continue
        quitados = limpiar(datos, comando_guardian(destino)) if datos is not None else []
        if quitados:
            decir(f"   copia del anterior en {copia_de_respaldo(destino, archivo, 'guardian-desinstalacion')}")   # *instalacion/: fuera de git
            archivo.write_text(json.dumps(datos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            decir(f"   el guardián ya no está registrado en {archivo}")
            n += len(quitados)
    return n


MARCA_HOOK = "Endosimbiosis: segunda puerta del guardián"


def hook_secretos(destino):
    """Pone el hook pre-commit de git que llama a organos/secretos.py. No pisa un hook ajeno: lo copia a _BORRAR/ y lo encadena
    (pre-commit.anterior corre primero). Idempotente: una segunda pasada deja exactamente lo mismo. Devuelve True si quedó puesto."""
    if not shutil.which("git") or not (destino / ".git").exists():
        decir("   ⚪ sin git no hay commits que cuidar: el hook de secretos no se puso (instala git, corre git init y después python3 instalar.py --hook)")
        return False
    rc, ruta = correr(["git", "rev-parse", "--git-path", "hooks/pre-commit"], destino)
    if rc != 0 or not ruta.strip():
        decir("   🟡 no pude saber dónde van los hooks de git; el hook de secretos no se puso")
        return False
    hook = (destino / ruta.strip().splitlines()[0]).resolve()
    anterior = hook.with_name("pre-commit.anterior")
    if hook.exists() and MARCA_HOOK not in hook.read_text(encoding="utf-8", errors="replace"):
        decir(f"   copia de tu pre-commit de antes en {copia_de_respaldo(destino, hook)}")
        if anterior.exists():
            copia_de_respaldo(destino, anterior)                 # (si ya había uno anterior, también queda copia)
        hook.replace(anterior)                                   # se renombra (nada se borra): el hook nuevo lo llama primero
        decir(f"   tu pre-commit de antes quedó como {anterior.name}: el nuevo lo corre primero")
    secretos = (destino / "organos" / "secretos.py").as_posix()
    cadena = f'if [ -x "$(dirname "$0")/pre-commit.anterior" ]; then "$(dirname "$0")/pre-commit.anterior" "$@" || exit $?; fi\n' if anterior.exists() else ""
    texto = f'#!/bin/sh\n# {MARCA_HOOK} (organos/secretos.py). Frena el commit si lleva una llave, una contraseña o un DNI. No lo borres.\n{cadena}exec {PY} -I -B "{secretos}" --pre-commit\n'
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_bytes(texto.encode("utf-8"))
    hook.chmod(0o755)
    decir(f"   ✅ git: hook pre-commit puesto en {hook} (organos/secretos.py revisa cada commit)")
    return True


def candado(destino, poner, aviso=True):
    """Pone (o quita) el candado del sistema en organos/ y dice si quedó. Linux pide la clave (sudo).
    aviso=False: no dice «haz el cambio y después --cerrar» (al desinstalar no hay que volver a cerrarlo)."""
    org = destino / "organos"
    if poner and (org / "__pycache__").exists():           # bajo candado no puede quedar una carpeta escribible adentro
        aparte = destino / "_BORRAR" / f"{HOY}-instalacion"
        aparte.mkdir(parents=True, exist_ok=True)
        shutil.move(str(org / "__pycache__"), str(aparte / f"pycache-{datetime.datetime.now():%H%M%S}"))
    archivos = [str(p) for p in sorted(org.iterdir()) if p.is_file()]
    if os.name == "nt":
        ordenes = [["attrib", "+r" if poner else "-r", a] for a in archivos]
    elif sys.platform == "darwin":
        ordenes = [["chflags", "uchg" if poner else "nouchg", *archivos, str(org)]]
    else:
        ordenes = [["sudo", "chattr", "+i" if poner else "-i", *(archivos + [str(org)] if poner else [str(org)] + archivos)]]
    ok = all(subprocess.run(o).returncode == 0 for o in ordenes)
    if ok and con_candado(destino) == poner:
        decir("   🔒 jaula con candado" + (" (muro: solo se quita con tu clave)" if sys.platform.startswith("linux") else " (seguro de puerta: lo quita el mismo usuario)") if poner
              else f"   🔓 jaula abierta: haz el cambio y después corre {PY} instalar.py --cerrar" if aviso else "   🔓 candado quitado")
        return True
    decir(f"   🟡 no pude {'poner' if poner else 'quitar'} el candado de {org}")
    return False


def copiar(destino):
    if destino == KIT:
        decir("   instalo dentro del kit: uso lo que ya está aquí")
    else:
        if (destino / "nucleo").is_dir():
            decir("   ya tienes nucleo/: no cambio tus notas (tu núcleo es tuyo)")
            faltan = [p.name for p in sorted((KIT / "nucleo").glob("*.md")) if not (destino / "nucleo" / p.name).exists()]
            if faltan and preguntar(f"A tu nucleo/ le faltan {', '.join(faltan)}. ¿Agrego esas plantillas? (las tuyas no cambian)"):
                for n in faltan:
                    shutil.copy2(KIT / "nucleo" / n, destino / "nucleo" / n)
                decir(f"   agregué {len(faltan)} plantillas que faltaban")
        else:
            shutil.copytree(KIT / "nucleo", destino / "nucleo")
            decir("   8 notas copiadas en nucleo/")
        org = destino / "organos"
        if org.is_dir() and con_candado(destino):
            decir(f"   🔒 organos/ tiene candado: corre primero {PY} instalar.py --abrir"); raise SystemExit(1)
        if org.is_dir() and not preguntar("Ya tienes organos/. ¿Pongo los nuevos? (los de antes van a _BORRAR/)"):
            decir("   ⚪ dejé tus órganos como estaban")
        else:
            viejo = None
            if org.is_dir():
                aparte = destino / "_BORRAR" / f"{HOY}-instalacion"
                aparte.mkdir(parents=True, exist_ok=True)
                viejo = aparte / f"organos-{datetime.datetime.now():%H%M%S}"
                shutil.move(str(org), str(viejo))
                decir(f"   los órganos de antes quedaron en {aparte}")
            shutil.copytree(KIT / "organos", org, ignore=shutil.ignore_patterns("__pycache__"))
            for tuyo in ("vedadas.txt", "chequeos.txt"):              # tu lista de carpetas privadas y tus chequeos se quedan
                if viejo and (viejo / tuyo).exists():
                    shutil.copy2(viejo / tuyo, org / tuyo)
                    decir(f"   tu organos/{tuyo} se conserva")
        for extra in ("ENDOSIMBIOSIS.md", "LEEME.md", "instalar.py", "planes/DEFERRED.md", "boveda/INDEX.md"):
            if (KIT / extra).exists() and not (destino / extra).exists():
                (destino / extra).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(KIT / extra, destino / extra)
    for d in ("_BORRAR", ".endo", "planes", "boveda"):
        (destino / d).mkdir(exist_ok=True)
    gi = destino / ".gitignore"
    previo = gi.read_text(encoding="utf-8") if gi.exists() else ""
    faltan = [l for l in (".endo/", "__pycache__/", "_BORRAR/*instalacion/") if l not in previo.splitlines()]
    if faltan:                                                 # la copia de tu configuración de la IA no entra a git
        with open(gi, "a", encoding="utf-8") as f:
            f.write("\n" + "\n".join(faltan) + "\n")
    agents = destino / "AGENTS.md"
    t = agents.read_text(encoding="utf-8") if agents.exists() else ""
    t = t[:t.index(INI)] + BLOQUE.strip() + t[t.index(FIN) + len(FIN):] if INI in t and FIN in t else (t.rstrip() + "\n\n" if t.strip() else "") + BLOQUE
    agents.write_text(t, encoding="utf-8")
    claude_md = destino / "CLAUDE.md"
    if not claude_md.exists():                                  # bloque 2: sin CLAUDE.md, Claude Code no lee AGENTS.md por sí solo
        claude_md.write_text("@AGENTS.md\n", encoding="utf-8")
        decir("   CLAUDE.md creado con una línea: @AGENTS.md")
    elif "@AGENTS.md" not in claude_md.read_text(encoding="utf-8"):
        with open(claude_md, "a", encoding="utf-8") as f:
            f.write("\n@AGENTS.md\n")
    decir("   órganos en organos/ · _BORRAR/ creada · AGENTS.md con el bloque de Endosimbiosis · CLAUDE.md que lo lee")
    if shutil.which("git") and not (destino / ".git").exists():
        subprocess.run(["git", "init", "-q"], cwd=destino)
        decir("   git init ✅ (el primer commit lo haces tú o tu IA, con su firma)")
    hook_secretos(destino)


def correr(args, cwd, timeout=120):
    try:
        r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, "se pasó del tiempo"
    except FileNotFoundError:
        return 127, "no encontrado"


def nacimiento(destino):
    sys.path.insert(0, str(destino / "organos"))
    import canario
    vive, lineas = canario.prueba_de_vida(destino)
    for l in lineas:
        decir("   " + l)
    testigo = destino / "prueba_de_nacimiento.txt"
    testigo.write_text("Si este archivo está en _BORRAR/, apartar funciona.\n", encoding="utf-8")
    rc, out = correr([sys.executable, "-B", str(destino / "organos" / "apartar.py"), str(testigo), "prueba de nacimiento"], destino)
    movido = not testigo.exists() and any((destino / "_BORRAR").glob("*-prueba-de-nacimiento/prueba_de_nacimiento.txt"))
    decir(f"   {'✅' if movido else '🔴'} apartar: {out.strip().splitlines()[-1] if out.strip() else 'sin respuesta'}")
    return vive and movido


def main():
    argv = sys.argv[1:]
    valor = argv[argv.index("--guardian") + 1] if "--guardian" in argv and argv.index("--guardian") + 1 < len(argv) else ""
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and not (i and argv[i - 1] == "--guardian")]
    destino = Path(args[0]).expanduser().resolve() if args else KIT
    if "--guardian" in argv:
        return cambiar_modo(destino, valor)
    if "--desinstalar" in sys.argv:
        return desinstalar(destino)
    if "--abrir" in sys.argv or "--cerrar" in sys.argv:
        return 0 if candado(destino, "--cerrar" in sys.argv) else 1
    if "--hook" in sys.argv:
        return 0 if hook_secretos(destino) else 1
    decir("🌱 Endosimbiosis 1.1 — instalador")
    decir(f"   carpeta: {destino}")
    decir("\n1. Revisar")
    if sys.version_info < (3, 10):
        decir("🔴 Hace falta Python 3.10 o más nuevo."); return 1
    if os.name == "nt" and " " in str(destino):
        decir("🔴 La carpeta tiene espacios; en Windows el comando del guardián no los admite. Usa por ejemplo C:\\proyectos\\mi-nucleo."); return 1
    claude, agy = shutil.which("claude"), shutil.which("agy")
    decir(f"   Python {sys.version.split()[0]} ✅ · git {'✅' if shutil.which('git') else '⚪ (sin git, el canario y DAISY no comparan)'}"
          f" · Claude Code {'✅' if claude else '⚪'} · Antigravity {'✅' if agy else '⚪'}")
    previos = [n for n in ("nucleo", "organos", "AGENTS.md") if (destino / n).exists() and destino != KIT]
    if previos:
        decir(f"   ⚪ ya tienes un sistema aquí ({', '.join(previos)}): no lo piso; te pregunto antes de cambiar algo")
    if not preguntar("¿Instalo aquí?"):
        decir("   No toqué nada."); return 0
    destino.mkdir(parents=True, exist_ok=True)
    antes = ganchos(destino)                                   # 1.1: la lista de ganchos de antes, para compararla al final

    decir("\n2. Copiar")
    copiar(destino)

    decir("\n3. El modo del guardián")
    codigo = elegir_modo(destino)
    if codigo:
        decir("   código: lo registro a nivel de usuario (vigila en todas tus carpetas) cuando pasen las pruebas del paso 4")
    else:
        decir("   ⚪ guardián en prosa (elegido): copiado en organos/, sin registrar; sus reglas están en AGENTS.md y en nucleo/agreement.md.")
        decir(f"   Para que frene: {PY} instalar.py --guardian si")
    canario_del_kit().guardar_modo(destino, "codigo" if codigo else "prosa", "elegido al instalar")

    decir("\n4. Probar")
    malos = 0
    for o in ("guardian", "apartar", "libre", "canario", "buscar", "daisy", "secretos"):
        rc, out = correr([sys.executable, "-B", str(destino / "organos" / f"{o}.py"), "--selftest"], destino)
        malos += rc != 0
        resumen = [l for l in out.strip().splitlines() if "casos bien" in l or l.startswith("secretos:")]
        decir(f"   {'✅' if rc == 0 else '🔴'} {' · '.join(resumen) if resumen else o}")      # 1.0.3: el canario da tres líneas
    if malos:
        decir("🔴 Algún órgano no pasó su prueba. No sigas: manda esta salida a quien te pasó el kit."
              + (" El guardián no quedó registrado (no se registra si una prueba falla)." if codigo else "")); return 1
    nuevo = False
    if codigo:                                                 # 1.0.3, prueba en Windows: se registra solo con todas las pruebas en verde
        nuevo = not registrado_aqui(destino)
        registrados = [registrar(destino, HOME / ".claude" / "settings.json", "Claude Code")]
        if agy or (HOME / ".gemini").exists():
            registrados.append(registrar(destino, HOME / ".gemini" / "config" / "hooks.json", "Antigravity"))
        if not any(registrados):
            decir("   ⚪ el guardián no quedó registrado: la prueba de nacimiento no se puede hacer"); return 1
    if not nacimiento(destino):
        if codigo and nuevo and quitar_registro(destino):
            decir("   quité el registro que acababa de poner: un guardián que no frena no se deja registrado a medias.")
        revisar_ganchos(antes, destino)
        decir("🔴 El guardián no nació. No uses la IA con permisos libres y manda esta salida." if codigo
              else "🔴 El núcleo no nació (apartar no movió el archivo de prueba). Manda esta salida a quien te pasó el kit."); return 1
    decir("   ✅ el guardián nació: frena el borrado de prueba y apartar mueve a _BORRAR/" if codigo
          else "   ✅ el núcleo nació: apartar mueve a _BORRAR/ y el guardián queda en prosa (elegido)")

    if not revisar_ganchos(antes, destino):
        decir("🔴 Se cayó un gancho que ya tenías. Manda esta salida a quien te pasó el kit."); return 1

    decir("\n5. Listo")
    if codigo:
        candado(destino, True)
    else:
        decir("   en prosa organos/ queda sin candado: el canario guardó su huella y te avisa si cambia")
    decir("   Activa las instantáneas de tu sistema: en Windows, «Historial de archivos»; en Mac, «Time Machine»; en Linux,")
    decir("   las instantáneas de tu disco (Timeshift u otra). Son la red que el guardián no es.")
    decir(f"   Anota tus carpetas privadas (por ejemplo la de los datos de tus clientes) en {destino / 'organos' / 'vedadas.txt'},")
    if codigo:
        decir(f"   una por línea, a mano ({PY} instalar.py --abrir, lo editas, {PY} instalar.py --cerrar): la IA no puede escribirlo.")
    else:
        decir(f"   una por línea, a mano; después corre {PY} instalar.py --guardian no (toma la huella de nuevo). La IA no lo escribe.")
    decir("   Abre tu IA siempre en ESTA carpeta y dile: «Lee ENDOSIMBIOSIS.md y arma mi núcleo conmigo, una pregunta a la vez.»")
    if codigo:
        decir(f"   Para trabajar sin que el guardián te pare en tus carpetas privadas: {PY} organos/libre.py 30 (pide tu clave).")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (EOFError, KeyboardInterrupt):                      # 1.0.3, prueba en Windows: sin entrada (pegado por ssh, sin terminal)
        decir("\n🔴 El instalador se cortó esperando tu respuesta (no le llegó ninguna). Córrelo en tu propia terminal y responde a")
        decir(f"   cada pregunta, o, para no responder nada, {PY} instalar.py --si (el guardián queda en prosa). Lo que ya hizo se repite sin problema.")
        sys.exit(1)
