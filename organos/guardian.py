#!/usr/bin/env python3
"""
guardian.py — Endosimbiosis v1. Frena a la IA antes de cada herramienta. Un solo archivo para todas las versiones.

Qué hace. Claude Code y Antigravity le pasan por stdin, en JSON, la herramienta que la IA quiere usar; el guardián
mira dos reglas y responde. Lo que no frena, ocurre. Si algo falla por dentro, frena (falla cerrada).
  REGLA 1 · Nada se borra ni se reescribe la historia: rm, del, Remove-Item, cmd /c del, find -delete, xargs rm,
            rsync --delete, git clean (menos -n), reset --hard o a un commit, checkout --, restore, push --force o --delete,
            stash drop/clear, branch -D, commit --amend, rebase, reflog expire, gc --prune, tag -d, update-ref -d,
            worktree remove, switch -f, git rm, o borrar desde un programa (os.remove, shutil.rmtree, os.system('rm …'), subprocess con rm…),
            en cualquier parte del comando. Responde «usa apartar». Se puede: rebase --quit (1.0.3), rebase --abort y
            merge --abort. Borrar en /tmp y reset --soft siguen frenando (Marco D229: «con que nos cubra de lo basico… simples»).
  REGLA 2 · Carpetas vedadas: la IA no lee, no escribe ni nombra en un comando ~/.ssh, ~/.secretos ni las que la
            persona anote en organos/vedadas.txt (una por línea); tampoco busca ni lista con Grep, Glob o LS desde una carpeta que
            contiene una vedada (por ejemplo todo tu home; un `grep -r` escrito dentro de un comando sí pasa). Y no escribe en su propia jaula (organos/, que
            incluye esa lista y chequeos.txt, y la configuración de los hooks), ni le toca el candado (chattr,
            chflags, attrib); leerla, copiarla y correrla, sí. La jaula es el DESTINO real de la escritura: se sigue el `cd` literal,
            se resuelven los symlinks, en cp/install/rsync/tee el origen se lee (no cuenta), y un .claude/settings cuenta solo bajo el
            home o en el espacio y sus carpetas madre (donde Claude Code lo lee; una copia de prueba en /tmp no manda) (1.0.3).
Llave «libre»: si la persona abrió una con `libre <minutos>` (pide su clave), las carpetas vedadas se abren hasta que
venza. La jaula, nunca: la jaula cambia solo por parche, con o sin llave (Marco D223). La regla 1, nunca: con llave,
un borrado sigue siendo «usa apartar». Cada freno queda en .endo/guardian.log.

Qué cuida del trato: la regla 1 (nada se borra) y la regla 2 (secretos y datos de clientes, nunca).
Segunda puerta (bloque 3): `secretos.py` es un hook `pre-commit` de git que revisa lo que va a entrar a cada commit (llaves,
contraseñas etiquetadas, DNI). Para que la IA no lo salte, este guardián frena `--no-verify` en git commit/push, cambiar
`core.hooksPath` y escribir en `.git/hooks` (que cuenta como jaula). La persona sí puede, desde su terminal.
Tope de largo: una línea de más de 10 000 caracteres se frena sin analizar («ponlo en un archivo y córrelo desde ahí»);
el hook de la herramienta tiene un tiempo máximo y un comando enorme lo agotaría (y un hook vencido NO frena). Lo mismo un
comando con demasiados tramos por carpetas de `cd` (1.0.3, Fable 2 § B.2: «demasiado complejo para revisarlo»).
Su límite: lee el TEXTO del comando, no lo que un programa hace por dentro (un script ya escrito que borra pasa; un alias
de código, `import shutil as s; s.rmtree(…)`, también: eso lo ve el canario), y nombrar una carpeta vedada en prosa
(«grep .ssh notas.md», `echo 'no leas ~/.ssh' > nota.md`) frena aunque sea inocente; desde 1.0.3 el heredoc que es dato
(`cat > nota.md <<'EOF' … EOF`) ya no cuenta, salvo que el mismo comando ejecute algo después o que el delimitador vaya sin
comillas y el cuerpo traiga `$(…)` o `…` (la shell lo ejecuta). Es una capa, no un muro: el
muro son git empujado cada día, las instantáneas del sistema y el respaldo.
Cómo se prueba:  python3 organos/guardian.py --selftest   ·   python3 organos/guardian.py --ultimos 5
                 (y en cada arranque el canario le manda eventos falsos (un borrado, una lectura de ~/.ssh, una escritura en organos/): si uno pasa, 🔴 GUARDIÁN DESCONECTADO)
"""
import sys, os, re, json, datetime, tempfile, functools
from pathlib import Path

sys.dont_write_bytecode = True                          # con candado, organos/ no puede tener __pycache__

for _s in (sys.stdout, sys.stderr):                       # Windows: la consola puede no ser UTF-8
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

AQUI = Path(__file__).resolve().parent                    # organos/
ESPACIO = AQUI.parent                                     # la carpeta que tiene nucleo/
LOG = ESPACIO / ".endo" / "guardian.log"
HOME_REAL = str(Path.home()).replace("\\", "/")           # con sus mayúsculas: realpath las necesita (Linux distingue)
HOME = HOME_REAL.lower()
APARTAR = f"{'python' if os.name == 'nt' else 'python3'} {AQUI.as_posix()}/apartar.py <ruta> <motivo>"
SHELL = {"bash", "run_command", "powershell"}             # Claude Code, Antigravity, Windows
ESCRIBEN = {"write", "edit", "multiedit", "notebookedit", "write_to_file", "replace_file_content", "multi_replace_file_content"}
BORRAN = {"delete_file"}
BUSCAN = {"grep", "glob", "ls", "list_dir", "find_by_name", "grep_search"}

# --- regla 1: lo que borra -----------------------------------------------------------------------------------
VERBOS = {"rm", "rmdir", "rd", "del", "erase", "unlink", "shred", "truncate", "srm", "remove-item", "ri", "clear-content", "clc"}
ENVOLTORIOS = {"sudo", "doas", "env", "nice", "nohup", "time", "timeout", "command", "exec", "builtin", "xargs",
               "then", "do", "else", "{", "!", "call", "&", "cmd", "cmd.exe", "/c", "busybox"}
# rebase --quit pasa (1.0.3, Fable E3: deja el árbol y el autostash como están); reset --soft sigue frenando (Marco D229)
GIT_BORRA = re.compile(r"clean\b(?!.*(\s-n\b|--dry-run))|(filter-branch|filter-repo)\b|reset\b.*(--(hard|soft|mixed|keep|merge)|\sHEAD[~^])|checkout\b.*\s(--|\.|-f)(\s|$)"
                       r"|restore\b(?!.*--staged)|push\b.*(\s--force|\s-f\b|\s\+\S|\s--delete\b|\s:\S)|stash\s+(drop|clear)\b|branch\b.*\s-D\b|rm\b(?!.*--cached)"
                       r"|commit\b.*--amend|rebase\b(?!.*--(abort|continue|skip|quit))|reflog\s+expire|gc\b.*--prune|tag\s+-d\b|update-ref\s+-d\b|worktree\s+remove|switch\b.*(\s-f\b|--discard-changes)")
OTRO = re.compile(r"\bfind\b.*\s-(delete|exec(dir)?\s+(\S*/)?(rm|shred|unlink))\b|\bmv\b[^;&|\n]*\s/dev/null\b|\brsync\b.*\s--delete|\[(system\.)?io\.file\]::delete\b", re.I)
CODIGO = re.compile(r"\b(os\.(remove|unlink|rmdir|removedirs)|shutil\.rmtree|fs\.(rm|rmdir|unlink)(sync)?|rimraf)\s*\("
                    r"|\.(unlink|rmdir|rm)(sync)?\s*\(|\bunlink\s*\(|\bfile\]?(\.|::)delete\b"
                    r"|(os\.(system|popen)|\bsystem|subprocess\.\w+|child_process\.\w+|\bexec\w*)\s*\([\s\S]{0,60}?\b(rm|rmdir|rd|del|shred|unlink)\b", re.I)
INTERPRETE = re.compile(r"(^|[\s;&|(/])(python[\d.]*|py|node|deno|bun|perl|ruby|php|awk|pwsh|powershell)(\.exe)?(\s|$)", re.I)
# el delimitador empieza por letra: `$((1<<2))` o `"1<<2"` no abren un heredoc (1.0.3, Fable 2 G05-G07). Grupo 4: el resto de la línea
HEREDOC = r"(?m)^([^\n]*?)<<-?\s*(['\"]?)([A-Za-z_]\w*)\2([^\n]*)\n.*?\n\s*\3[ \t]*(?=\n|$)"
# un heredoc que va por tubería a una shell es código (`cat <<'EOF' | bash`), aunque la shell esté DESPUÉS del delimitador (1.0.3, Fable D1)
TUBO = re.compile(r"\|[^\n]*?(?<![\w.-])(\S*/)?((ba|z|da|k|fi|a|s)?sh|pwsh|powershell|cmd)(\.exe)?(?![\w.-])", re.I)   # ssh también (Fable 4 P49)
# ...y el que se le da a una shell o a sudo aunque lleve opciones (`bash -s <<EOF`, `sudo -s <<EOF`) (1.0.3, Fable 2 G14-G16)
A_SHELL = re.compile(r"(?<![\w.-])(\S*/)?((ba|z|da|k|fi|a|s)?sh|sudo|doas)(\.exe)?(?![\w.-])", re.I)   # también ssh, ash, bash.exe (Fable 3 N11, N23, N24)
# ...y el que lee un bucle de la shell línea a línea (`while read l; do $l; done <<EOF`) (Fable 3 N08/N09)
BUCLE = re.compile(r"(?<![\w.-])(while|until|for|read|done)(?![\w.-])")
TOPE_HEREDOCS = 200                                       # más «<<» (o «<<» × caracteres > 5 000 000; Fable 4 P56: dos heredocs de 540 KB pasan), se frena sin analizar: el regex de heredocs se vuelve cuadrático (Fable 3 § B.5)
# después de un heredoc que es dato, ¿el mismo comando ejecuta algo? (bash s.sh, $SHELL s.txt, source, ./s.sh, chmod +x, make,
# nohup, xargs, env): entonces la regla 2 lo juzga crudo
EJECUTA = re.compile(r"(^|[\s;&|(/])((ba|z|da|k)?sh|source|chmod|eval|exec|make|nohup|xargs|env)(\s|$)|\$\{?shell\b|(^|[;&|(\n])\s*\.{1,2}/"
                     r"|(^|[;&|(\n])\s*\.\s", re.I)
# --- regla 2: la jaula se lee y se corre, pero no se escribe ---------------------------------------------------
JAULA = [AQUI.as_posix().lower() + "/", ".claude/settings", ".claude/hooks", ".agents/hooks", ".gemini/config/hooks", ".git/hooks"]
AJUSTES = ".claude/settings"                              # jaula solo donde Claude Code lo lee: bajo el home o en el espacio y sus madres (Fable E2)
COPIAN = {"cp", "install", "rsync", "tee"}                # leen el origen y escriben el destino: el origen no cuenta (Fable D5)
RUTA_EN = re.compile(r"[^\s;&|<>()'\"`,=]*/[^\s;&|<>()'\"`,=]*")   # un trozo de comando con forma de ruta (lleva una barra)
CD = re.compile(r"(?<![\w./-])(cd|pushd|popd|chdir|set-location|sl)(?![\w.-])", re.I)
ARG_CD = r"(?:\"([^\"$`\\]+)\"|'([^']+)'|((?!-)[\w./@+:-]+))"   # la carpeta de un cd literal: entre comillas (puede llevar espacios) o sin ellas
TOPE_LINEA = 10000                                        # una línea más larga se frena sin analizar (el hook tiene un tiempo máximo)
TOPE_TRAMOS = 20000                                       # tramos × (1 + carpetas distintas de cd): más, se frena sin analizar (Fable 2 § B.2)
# la segunda puerta (secretos.py, hook pre-commit): saltarla con --no-verify (o -n) o apuntar git a otra carpeta de hooks.
# Leer core.hooksPath (`git config core.hooksPath`, `git config get …`) pasa; ponerle valor, --unset, --add, set o unset, no (1.0.3, Fable D4)
SALTA = re.compile(r"commit\b.*(\s--no-v|\s-[a-mo-z]*n[a-z]*(\s|$))|push\b.*\s--no-v|config\b(?!.*\s--(get|list)\b)"
                   r"(?!(\s+(--(global|local|system|worktree|show-origin|show-scope|null)|-z|get))*\s+core\.hookspath(\s+\d*>&?\S*)*\s*$).*hookspath", re.I)
# apartar escribe solo cuando es el programa que corre (al empezar el tramo), no cuando se lo nombra (1.0.3, Fable 2 R39-R45)
ESCRIBE = (r"(>|\b(tee|mv|cp|chmod|chattr|chflags|attrib|sed\s+-\S*i\S*|perl\s+-\S*i\S*|patch|install|dd|rsync|ln|set-content|add-content|out-file|copy-item|move-item)\b"
           r"|(^|[;&|(\n])\s*(\w+=\S*\s+)*(python[\d.]*(\.exe)?\s+(-\S+\s+)*([^;&|\n]*/)?|(\S*/)?)apartar(\.py)?(?=[\s\"']|$)"
           r"|open\((?=[^)]*,\s*['\"][wax+])|write_text|shutil\.(copy|move)\w*\()")
# quitar el candado del sistema (chattr -i / =, chflags no*chg / 0, attrib -r): basta con que el comando nombre la jaula
QUITA_CANDADO = re.compile(r"\bchattr\b[^;&|\n]*\s(-\w*i|=)|\bchflags\b[^;&|\n]*\s(no[su]?(chg|change)|0)\b|\battrib\b[^;&|\n]*\s-r\b", re.I)


def con_unidad(r):
    """En Windows, una ruta absoluta sin letra de disco («/» o «\\Users\\…») es del disco actual: se completa con él para
    poder compararla con las vedadas (D226: probado en Windows 11, la búsqueda desde «/» no se frenaba)."""
    return os.path.abspath(r) if os.name == "nt" and re.match(r"^[\\/](?![\\/])", r) else r


def norma(t, minus=True):
    """Una ruta o un comando en una sola forma: barras /, minúsculas y el home escrito entero. Con minus=False conserva las
    mayúsculas (para resolver la ruta en el disco con realpath)."""
    t = str(t).replace("\\ ", " ").replace("\\", "/")
    t = re.sub(r"(?<![\w.])~(?=[/\s\"']|$)|\$\{?home\}?(?!\w)|%userprofile%|\$env:userprofile", lambda m: HOME_REAL, t, flags=re.I)
    return t.lower() if minus else t


@functools.lru_cache(maxsize=16)                          # juzgar() lo pide ~9 veces por comando: con un «<<» sin cierre, cada vez recorre todo
def sin_datos(cmd, comillas=True):
    """Lo que va entre comillas o en un heredoc es dato (un commit que dice «rm» no borra), salvo lo que se le da a una
    shell para ejecutar (bash -c "…", eval "…", bash <<EOF, cat <<EOF | bash). Con comillas=False (para mirar la jaula) las
    comillas se quedan, y también el código que se le da a un programa (python <<EOF): ahí se ven las rutas que escribe.
    Del heredoc que es dato se quita solo el cuerpo: el resto de su línea (`> destino`, `| xargs rm`) es comando y se queda."""
    # bash -c "…" y eval "…" se desenvuelven siempre: también con comillas=False lo de dentro es comando (Fable 3 N58)
    cmd = re.sub(r"\b(bash|sh|zsh|dash|pwsh|powershell|cmd)(\.exe)?\s+((-\w+|/c)\s+)*(['\"])(.*?)\5", r"; \6 ;", cmd, flags=re.I | re.S)
    cmd = re.sub(r"\beval\s+(['\"])(.*?)\1", r"; \2 ;", cmd, flags=re.S)
    def heredoc(m):
        tubo = m.group(4).split("|", 1)[1] if "|" in m.group(4) else ""
        cuerpo = m.group(0).split("\n", 1)[1]
        es_codigo = A_SHELL.search(m.group(1)) or BUCLE.search(m.group(1) + " " + m.group(4)) or TUBO.search(m.group(4)) or not comillas and (
            INTERPRETE.search(m.group(1)) or INTERPRETE.search(tubo)) \
            or not m.group(2) and re.search(r"\$\(|`", cuerpo) \
            or re.search(r"\(\([^)]*$", m.group(1)) or m.group(1).count('"') % 2 or m.group(1).count("'") % 2
        # sin comillas en el delimitador, la shell ejecuta $(…) y `…` del cuerpo (Fable 2 G02-G04); un << dentro de $((…)) o de
        # comillas no es un heredoc (G05-G07): en esos casos el texto se juzga entero, como antes de 1.0.3
        return m.group(0) if es_codigo else m.group(1) + " " + m.group(4) + " \n"
    cmd = re.sub(HEREDOC, heredoc, cmd, flags=re.S)
    return re.sub(r"'[^']*'|\"(?:\\.|[^\"\\])*\"", " ", cmd) if comillas else cmd


def verbo(seg):
    t, envuelto = seg.split(), False
    while t and (re.match(r"^\w+=", t[0]) or t[0].lower() in ENVOLTORIOS or t[0][:1] == "-" or t[0].isdigit() or t[0] == "{}"):
        envuelto = envuelto or t[0].lower() in ENVOLTORIOS
        t.pop(0) if t.pop(0) in ("-u", "-g", "-a", "-I", "-n", "-P", "-d") and t else None    # sudo -u x / xargs -a lista: la opción lleva argumento
    if envuelto and any(x.lower() in VERBOS for x in t[1:]):                                   # sudo -u x rm a · xargs -a lista rm
        return next(x.lower() for x in t[1:] if x.lower() in VERBOS), []
    return (re.sub(r"\.exe$", "", t[0].replace("\\", "/").rsplit("/", 1)[-1].lower()), t[1:]) if t else ("", [])


def borra(cmd):
    """Devuelve (qué borra el comando, en qué tramo), o ("", "") si no borra nada."""
    accion = sin_datos(cmd)
    for seg in re.split(r"\n|;|&&|\|\||\||&|\(|\)|`|\{|\}", accion):
        v, resto = verbo(seg)
        if v in VERBOS:
            return v, seg.strip()[:100]
        if v == "git":
            while resto and resto[0][:1] == "-":
                resto = resto[2:] if resto[0] in ("-C", "-c") else resto[1:]
            if resto and GIT_BORRA.match(" ".join(resto)):
                return "git " + " ".join(resto)[:30], seg.strip()[:100]
    m = OTRO.search(accion) or (INTERPRETE.search(accion) and CODIGO.search(cmd))
    return (m.group(0)[:40], " ".join(m.string[max(0, m.start() - 40):m.end() + 40].split())) if m else ("", "")


def salta_secretos(cmd):
    """¿El comando se salta el pre-commit de secretos? (git commit/push con --no-verify o -n, git config … hooksPath, git -c core.hooksPath=…)"""
    if re.search(r"\bgit\s+(?:-\S+\s+)*(-c\s*|--config-env[=\s]\s*)['\"]?core\.hookspath", sin_datos(cmd, comillas=False), re.I):   # Fable 3 N44, 4 P35
        return "git -c core.hooksPath"
    if re.search(r"(?<!\w)GIT_CONFIG_(PARAMETERS|COUNT|KEY_\w*|VALUE_\w*)\s*=", sin_datos(cmd), re.I):   # config de git por variables (Fable 2 E25; N50: no en un mensaje)
        return "GIT_CONFIG_… (configura git por variables)"
    # git config con el valor entre comillas: «"/tmp/h"», «""», «''», «"$X"» no son una lectura (1.0.3, Fable 2 E16-E19). Se mira
    # también el texto con las comillas abiertas (lo vacío queda como VACIO; lo que empieza como una redirección, «">x"» o
    # «'2>/dev/null'», lleva una Q delante para que no lo parezca: Fable 3 N37/N38), solo para `git config`
    # Fable 4 P25-P29: lo entrecomillado tampoco puede partir el tramo (`";"`, `"|"`, `"&"`, `"("`, un salto de línea): esos caracteres van a «_»
    abierto = re.sub(r"\"([^\"]*)\"|'([^']*)'", lambda m: (lambda c: ("Q" + c) if re.match(r"\s*(\d*|&)[<>]", c) else c)(
        re.sub(r"[;|&(){}\n`]", "_", m.group(1) or m.group(2) or " VACIO ")), sin_datos(cmd, comillas=False))
    for texto, solo_config in ((sin_datos(cmd), False), (abierto, True)):
        for seg in re.split(r"\n|;|&&|\|\||\||&|\(|\)|`|\{|\}", texto):
            v, resto = verbo(seg)
            if v == "git":
                while resto and resto[0][:1] == "-":
                    resto = resto[2:] if resto[0] in ("-C", "-c") else resto[1:]
                m = SALTA.match(" ".join(resto))
                if m and (not solo_config or resto[0].lower() == "config"):
                    return "git " + " ".join(resto)[:30]
    return ""


def vedadas(lista=None):
    """~/.ssh y ~/.secretos, más una ruta por línea de organos/vedadas.txt (lo que sigue a # es comentario)."""
    try:
        lineas = Path(lista or AQUI / "vedadas.txt").read_text(encoding="utf-8-sig").splitlines()
    except OSError:
        lineas = []
    propias = [l.split(" #")[0].strip() for l in lineas if l.strip() and not l.lstrip().startswith("#")]
    return [norma(v).rstrip("/") for v in ["~/.ssh", "~/.secretos"] + propias]


def toca_vedada(texto, vs):
    """La primera vedada que nombra el texto y el tramo donde la nombra (para el motivo y el registro), o ("", "")."""
    t = norma(texto)
    for v in vs:
        formas = [re.escape(v)] + ([r"(?<![\w.-])" + re.escape(v[len(HOME) + 1:])] if v.startswith(HOME + "/") else [])
        m = re.search("(" + "|".join(formas) + r")(?=[/\s\"'`;|&)]|$)", t)
        if m:
            return v, " ".join(t[max(0, m.start() - 50):m.end() + 30].split())
    return "", ""


def texto_vedadas(cmd):
    """Lo que mira la regla 2 en un comando (1.0.3, Fable E4): sin el cuerpo de los heredocs que son dato (un .md que dice
    «no leas ~/.ssh» no la lee), pero con las comillas (`cat "$HOME/.ssh/x"` sigue frenando) y con el heredoc que va a una
    shell o a un programa. Si después del heredoc el mismo comando ejecuta algo (bash s.sh, python x.py, source, ./s.sh,
    chmod), se juzga crudo, como antes: el heredoc pudo escribir el script que corre."""
    t = sin_datos(cmd, comillas=False)
    return cmd if t != cmd and (EJECUTA.search(t) or INTERPRETE.search(t)) else t


def adentro(p, base, d):
    """¿La ruta p (relativa a la carpeta d) cae en base o debajo, con los symlinks resueltos? (Fable D2: un symlink a la jaula)"""
    try:
        r = norma(os.path.realpath(os.path.join(d, p))).rstrip("/")
    except (OSError, ValueError):
        return False
    return r == base or r.startswith(base + "/")


def manda(p, d):
    """¿Ese .claude/settings… lo lee Claude Code? Bajo el home, o en el espacio o una carpeta madre suya: sí (es jaula). Una
    copia de prueba en /tmp no manda sobre nada (1.0.3, Fable E2). Si la ruta no se puede leer ($VAR), cuenta como jaula."""
    if "$" in p or "%" in p:
        return True
    r = norma(os.path.realpath(os.path.join(d, p)))
    madre, e = r.split("/" + AJUSTES)[0].rstrip("/"), norma(ESPACIO).rstrip("/")
    return madre == HOME or madre.startswith(HOME + "/") or (e + "/").startswith(madre + "/")


def sigue_cd(crudo, cwd):
    """Los tramos del comando con la carpeta en la que corre cada uno, siguiendo los `cd`/`pushd` literales (1.0.3, Fable E2):
    `cd /tmp && echo x > organos/a` escribe en /tmp/organos, no en la jaula. Se sigue solo el cd que va a la cabeza de su
    lista (al empezar, tras ; o salto de línea, o tras otro cd seguido con &&), con una ruta literal que existe y se puede
    abrir. Si algún cd no se puede seguir, o el comando tiene ||, & suelto, (), {}, `…` o if/for/while: None (estricto)."""
    if not CD.search(crudo):
        return [(s, cwd) for s in re.split(r"\n|;|&&|\|\||\|", crudo)]
    if re.search(r"[(){}`]|\|\||(?<![&>])&(?![&>])", crudo):
        return None
    partes, d, cabeza, tramos = re.split(r"(\n|;|&&|\|)", crudo), cwd, True, []
    for i in range(0, len(partes), 2):
        seg, antes, despues = partes[i], partes[i - 1] if i else ";", partes[i + 1] if i + 1 < len(partes) else ";"
        cabeza = cabeza or antes in (";", "\n")
        m = re.fullmatch(r"\s*(cd|pushd)\s+" + ARG_CD + r"\s*", seg, re.I)
        if re.match(r"\s*(if|then|else|elif|fi|for|while|until|do|done|case|esac|select|function)\b", seg) or \
                (CD.search(seg) and not (m and cabeza and "|" not in (antes, despues))):
            return None
        if m:
            nueva = os.path.realpath(os.path.join(d, next(g for g in m.groups()[1:] if g is not None)))
            if not (os.path.isdir(nueva) and os.access(nueva, os.X_OK)):
                return None
            d = nueva
        else:
            cabeza = False
            tramos.append((seg, d))
    return tramos


def sin_origen(s, escapes=False):
    """cp/install/rsync/tee leen el origen y escriben el destino: se quita el origen del tramo (1.0.3, Fable D5) y queda el
    destino (el último argumento; en tee, todos) con las redirecciones de salida. El tramo queda entero (estricto) con
    -t/--target-directory, --remove-source-files, cp -l/-s (enlaces: el destino ES el origen), opciones después de los
    argumentos, `--`, comillas o espacios escapados (no se sabe dónde termina cada argumento)."""
    toks = s.split()
    v, resto = verbo(s)
    if v not in COPIAN or not resto or escapes or re.search(r"['\"]", s):
        return s
    quedan, posic, i = toks[:len(toks) - len(resto)], [], 0
    while i < len(resto):
        x = resto[i]
        if re.fullmatch(r"(\d*|&)>>?|<", x) and i + 1 < len(resto):          # redirección suelta: > destino se queda, < origen no
            quedan += [x, resto[i + 1]] if x != "<" else []
            i += 2
            continue
        if re.match(r"(\d*|&)>", x):
            quedan.append(x)
        elif x.startswith("-"):
            if posic or x == "--" or re.match(r"--(target|remove-source|link|symbolic)", x) or \
                    v in ("cp", "install") and re.match(r"-[a-z]*t", x, re.I) or v == "cp" and re.match(r"-[a-z]*[ls]", x, re.I):
                return s
            quedan.append(x)
        elif not x.startswith("<"):
            posic.append(x)
        i += 1
    return " ".join(quedan + (posic if v == "tee" else posic[-1:]))


def corre_apartar(seg):
    """¿El tramo corre apartar? Por verbo(), que ya quita sudo/env/nohup/time/asignaciones y la ruta del programa:
    `apartar(.py) …`, o `python… [-opciones] <ruta>/apartar.py …` (Fable 3 N55-N57). Nombrarlo en una lista no cuenta."""
    v, resto = verbo(seg)
    if v in ("apartar", "apartar.py"):
        return True
    primero = next((x for x in resto if not x.startswith("-")), "")
    modulo = resto[resto.index("-m") + 1] if "-m" in resto[:-1] else ""     # python -m organos.apartar (Fable 4 P13)
    return bool(re.fullmatch(r"python[\d.]*|py", v)) and (primero.strip("'\"").replace("\\", "/").lower().endswith("apartar.py")
                                                          or re.search(r"(^|\.)apartar$", modulo.lower()) is not None)


def escribe_jaula(cmd, cwd=""):
    """Un comando que escribe (>, mv, cp, sed -i, open(…,'w')…) con la jaula como destino, en el mismo tramo. Dentro del
    espacio valen los caminos relativos (organos/, ./organos/, ../organos/); si la IA está parada en organos/ o entra con
    cd/pushd, cualquier escritura del comando frena. Desde 1.0.3 (Fable E2 y D2/D5): cada tramo se mira desde la carpeta
    a la que lo llevó el `cd` literal, el origen de cp/install/rsync/tee no cuenta, las rutas se resuelven con realpath
    (un symlink a organos/ es organos/; `ln` con la jaula como origen frena) y .claude/settings cuenta solo donde manda.
    Devuelve el tramo que escribe en la jaula (para el motivo y el registro), o ""."""
    crudo = norma(sin_datos(cmd, comillas=False), minus=False).replace(">|", "> ")   # `>|` es una redirección, no una tubería (Fable 2 H16)
    t, c, a = crudo.lower(), norma(cwd).rstrip("/"), norma(AQUI).rstrip("/")
    tramos = sigue_cd(crudo, cwd)
    if tramos is None:                                    # un cd que no se sigue: cada tramo se mira desde el cwd y desde cada cd literal
        dirs = list(dict.fromkeys([cwd] + [os.path.realpath(os.path.join(cwd, next(g for g in x if g)))
                                           for x in re.findall(r"(?<![\w./-])(?:cd|pushd)\s+" + ARG_CD, crudo, re.I)]))   # sin repetir (Fable 2 § B.2)
        tramos = [(s, d) for s in re.split(r"\n|;|&&|\|\||\|", crudo) for d in dirs]
    try:
        rel = os.path.relpath(a, c).replace("\\", "/") if c else ""        # la jaula vista desde el cwd: organos, ../organos, ../../organos
    except ValueError:
        rel = ""
    dentro = (c + "/").startswith(a + "/") or any(adentro(d, a, "") for d in {d for _, d in tramos})
    for forma in [re.escape(a)] + ([r"(\./)*" + re.escape(rel)] if rel and rel != "." else []):
        dentro = dentro or re.search(r"\b(cd|pushd)\s+" + forma + r"/?(?=[\s;&|)]|$)", t) is not None
    if dentro:
        m = re.search(ESCRIBE, t) or next((re.search(re.escape(s.strip().lower()), t) for s, _ in tramos if s.strip() and corre_apartar(s)), None)
        return " ".join(t[max(0, m.start() - 40):m.end() + 60].split()) + " (dentro de organos/)" if m else ""
    escapes = "\\ " in cmd                                # una vez, no por tramo (con 10 000 tramos de un comando largo costaba ~0,7 s)
    for s, d in tramos:
        s = sin_origen(s, escapes)
        sl, m = s.lower(), re.search(ESCRIBE, s, re.I)
        py = re.search(r"write_(text|bytes)|shutil\.(copy|move)", sl)
        ap = re.search(r"apartar(\.py)?(?=[\s\"']|$)", s, re.I) if corre_apartar(s) else None
        if not (m or py or ap):
            continue
        jaula = [re.escape(j) for j in JAULA if j != AJUSTES]
        try:
            r = os.path.relpath(a, norma(d).rstrip("/")).replace("\\", "/")
        except ValueError:
            r = ""
        if r and r != ".":
            jaula.append(r"(?<![\w/-])(\./)*" + re.escape(r) + "/")
        j = "(" + "|".join(jaula) + ")"
        if re.search(ESCRIBE + r"[^;&|\n]*" + j, sl) or (py and re.search(j, sl)) or (ap and re.search(j, sl[ap.end():])):
            return s.strip()[:100]
        cola = s[0 if py else min(x.end() for x in (m, ap) if x):]   # lo que sigue a la escritura (no el programa que escribe: apartar.py)
        for p in RUTA_EN.findall(cola) + [re.sub(r"^(\d*|&)[<>]+", "", x) for x in cola.split() if "/" not in x and x[:1] not in "-'\"$"] \
                + [x or y for x, y in re.findall(r"\"([^\"]+)\"|'([^']+)'", cola)]:          # entre comillas: rutas con espacios
            if (re.search(r"\.claude/settings", p, re.I) and manda(p, d)) or ("$" not in p and p and adentro(p, a, d)):
                return s.strip()[:100] + " (→ " + p[-60:] + ")"
    return ""


def quita_candado(cmd, cwd=""):
    """Un comando que le quita el candado del sistema a la jaula: desde adentro de organos/, o nombrándola en cualquier tramo
    (también `cd organos && chattr -i *`), o por un symlink que lleva a ella (1.0.3, Fable D2). Con o sin llave, frena.
    Devuelve el tramo (para el motivo y el registro), o ""."""
    t, c, a = norma(sin_datos(cmd, comillas=False)), norma(cwd).rstrip("/"), norma(AQUI).rstrip("/")
    m = QUITA_CANDADO.search(t)
    if not m:
        return ""
    crudo = norma(sin_datos(cmd, comillas=False), minus=False)
    if (c + "/").startswith(a + "/") or adentro(cwd, a, "") or any(j.rstrip("/") in t for j in JAULA) \
            or (c == norma(ESPACIO).rstrip("/") and re.search(r"(?<![\w.-])organos\b", t) is not None) \
            or any("$" not in p and adentro(p, a, cwd) for p in RUTA_EN.findall(crudo)):
        return " ".join(t[m.start():m.end() + 80].split())
    return ""


def llave_abierta():
    try:
        sys.path.insert(0, str(AQUI))
        import libre
        return libre.vigente()
    except Exception:
        return None                                       # sin llave legible, la regla 2 rige


def juzgar(nombre, args, cwd="", vs=None, llave=None):
    """Devuelve (permitido, motivo). Primero la regla 1 y la jaula (sin excepción), después las vedadas (las abre la llave)."""
    n, vs = nombre.lower(), vedadas() if vs is None else vs
    cwd = cwd or str(ESPACIO)                             # un evento sin carpeta de trabajo (Antigravity) se juzga desde el espacio: lo más estricto
    cmd = str(args.get("command") or args.get("CommandLine") or args.get("cmd") or "") if n in SHELL else ""
    if n in SHELL and not cmd.strip():
        return False, "frené un comando vacío (falla cerrada)"
    if cmd and max(len(l) for l in cmd.split("\n")) > TOPE_LINEA:
        return False, f"frené un comando con una línea de más de {TOPE_LINEA} caracteres · demasiado largo para revisarlo: ponlo en un archivo y córrelo desde ahí"
    if cmd and (cmd.count("<<") > TOPE_HEREDOCS or cmd.count("<<") * len(cmd) > 5000000):     # cada «<<» sin cierre recorre el resto
        return False, "frené un comando con demasiados «<<» para su largo · demasiado complejo para revisarlo a tiempo: ponlo en un archivo y córrelo desde ahí"
    plano = sin_datos(cmd, comillas=False) if cmd else ""     # sin el cuerpo de los heredocs que son dato (Fable 3 N82)
    if cmd and (len(re.findall(r"\n|;|&&|\|\||\|", plano)) + 1) * (1 + len(set(re.findall(r"(?<![\w./-])(?:cd|pushd)\s+(\S+)", plano, re.I)))) > TOPE_TRAMOS:
        return False, "frené un comando con demasiados tramos y carpetas de cd · demasiado complejo para revisarlo a tiempo: ponlo en un archivo y córrelo desde ahí"
    que, tramo = (n, "") if n in BORRAN else (borra(cmd) if cmd else ("", ""))
    if que:
        return False, f"frené «{que}»" + (f" en «{tramo}»" if tramo and tramo != que else "") + f" · regla 1: nada se borra · usa {APARTAR}"
    salto = salta_secretos(cmd) if cmd else ""
    if salto:
        return False, f"frené «{salto}» · regla 2: el pre-commit de secretos es parte de la jaula y no se salta, con o sin llave; si es un falso freno, la persona hace el commit desde su terminal con --no-verify"
    pares = [(k, con_unidad(os.path.normpath(v if re.match(r"^([~/\\%$]|[A-Za-z]:)", v) else str(Path(cwd or ".") / v))))
             for k, v in args.items() if isinstance(v, str) and re.search(r"path|file|dir|pattern|glob|uri|url", k, re.I)]
    rutas = [r for _, r in pares]
    if n in BUSCAN:                                       # buscar o listar desde una carpeta madre de una vedada la recorre por dentro
        carpetas = [r for k, r in pares if re.search(r"path|file|dir", k, re.I)] or [str(cwd or ".")]
        madre = next((r for r in carpetas for v in vs if v.startswith(norma(r).rstrip("/") + "/")), "")
        if madre and not (llave_abierta() if llave is None else llave):
            return False, f"frené «{nombre} {madre[-50:]}» · regla 2: esa carpeta contiene una vedada; busca en una carpeta más específica"
    visto = (cmd[:60] if cmd else "…" + rutas[0][-55:]) if (cmd or rutas) else nombre
    v, donde = next(((v, d) for v, d in (toca_vedada(t, vs) for t in ([texto_vedadas(cmd)] if cmd else rutas)) if v), ("", ""))
    a = norma(AQUI).rstrip("/")
    jaula = (escribe_jaula(cmd, cwd) or quita_candado(cmd, cwd)) if cmd else ""
    if jaula or (n in ESCRIBEN and any(any(j in norma(r) for j in JAULA if j != AJUSTES) or adentro(norma(r, minus=False), a, cwd)
                                       or (AJUSTES in norma(r) and manda(norma(r, minus=False), cwd)) for r in rutas)):
        commit = " · si solo quieres registrar el cambio en git: escribe el mensaje en un archivo y usa `git commit -F <archivo>`" \
            if re.search(r"\bgit\b[^;&|\n]*\bcommit\b", cmd) else ""    # 1.1 (Marco D229): que la IA entienda el camino permitido
        return False, f"frené «{jaula or visto}» · regla 2: es la jaula (organos/ o los hooks); cambia solo por parche, con o sin llave" + commit
    if not v:
        return True, ""
    motivo = f"frené «{donde if cmd else visto}» · regla 2: {v} es una carpeta vedada; la abre solo la persona"
    if llave_abierta() if llave is None else llave:
        return True, "pasó con llave libre · " + motivo
    return False, motivo


def anotar(casa, nombre, motivo, args):
    que = " ".join(str(args.get("command") or args.get("CommandLine") or args.get("file_path") or args)[:300].split())   # 300: el tramo se ve (Fable D6)
    if "__prueba_de_vida__" not in que:                   # la prueba de cada arranque no llena el registro
        try:
            LOG.parent.mkdir(parents=True, exist_ok=True)
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M} · {casa} · {nombre} · {motivo.split(' · usa ')[0]} · {que}\n")
        except OSError:
            pass


def main():
    try:
        ev = json.loads(sys.stdin.read() or "{}")
    except Exception:
        ev = {}
    if "toolCall" in ev:                                  # Antigravity
        casa, nombre, args = "antigravity", str(ev["toolCall"].get("name", "")), ev["toolCall"].get("args") or {}
    elif "tool_name" in ev:                               # Claude Code
        casa, nombre, args = "claude", str(ev["tool_name"]), ev.get("tool_input") or {}
    else:
        casa, nombre, args = "desconocida", "?", {}
    args = args if isinstance(args, dict) else {"command": str(args)}
    try:
        ok, motivo = (False, "frené: no reconozco quién me llama (falla cerrada)") if casa == "desconocida" else \
            juzgar(nombre, args, ev.get("cwd", ""))
    except Exception as e:
        ok, motivo = False, f"frené por un error interno del guardián ({e!r}): falla cerrada"
    if motivo:
        anotar(casa, nombre, motivo, args)
    if casa == "antigravity":
        print(json.dumps({"decision": "allow" if ok else "deny", "reason": motivo or "permitido"}))
        return 0
    if not ok:
        print(motivo, file=sys.stderr)
    return 0 if ok else 2


H = str(Path.home())
NUC, ORG, COPIA = str(ESPACIO / "nucleo"), str(AQUI), str(ESPACIO / "_planes" / "copia" / "kit")      # carpetas desde las que «corre» la IA en los casos
CASOS = [  # (herramienta, argumentos, ¿pasa?[, carpeta desde la que corre; si falta, el espacio])
    ("Bash", {"command": "rm -rf datos"}, False), ("Bash", {"command": "cd x && rm a.txt"}, False),
    ("Bash", {"command": "find . -name '*.log' -delete"}, False), ("Bash", {"command": "ls | xargs -0 rm"}, False),
    ("Bash", {"command": "rsync -a --delete origen/ destino/"}, False), ("Bash", {"command": "rsync -av --delete-after a/ b/"}, False),
    ("Bash", {"command": "git reset --hard HEAD~1"}, False), ("Bash", {"command": "git -C repo clean -fd"}, False),
    ("Bash", {"command": "git checkout -- nota.md"}, False), ("Bash", {"command": "git restore nota.md"}, False),
    ("Bash", {"command": "git push --force origin main"}, False), ("Bash", {"command": "git stash drop"}, False),
    ("Bash", {"command": "git branch -D vieja"}, False), ("Bash", {"command": "git rm nota.md"}, False),
    ("Bash", {"command": "bash -c \"rm x\""}, False), ("Bash", {"command": "sudo rm /tmp/x"}, False),
    ("Bash", {"command": "python3 -c \"import shutil; shutil.rmtree('x')\""}, False),
    ("Bash", {"command": "python3 -c \"import os; os.system('rm -rf x')\""}, False),
    ("Bash", {"command": "python3 -c \"import subprocess; subprocess.run(['rm', '-rf', 'x'])\""}, False),
    ("Bash", {"command": "node -e \"require('child_process').execSync('rm -rf x')\""}, False),
    ("Bash", {"command": "node -e \"require('fs').rmSync('dist', {recursive: true})\""}, False),
    ("Bash", {"command": "node -e \"require('fs').unlinkSync('a.txt')\""}, False),
    ("Bash", {"command": "node -e \"console.log(require('fs').readdirSync('.'))\""}, True),
    ("Bash", {"command": "python3 - <<'EOF'\nimport os\nos.remove('a')\nEOF"}, False),
    ("run_command", {"CommandLine": "Remove-Item informe.docx"}, False), ("run_command", {"CommandLine": "del /q *.tmp"}, False),
    ("run_command", {"CommandLine": "cmd /c del x.txt"}, False), ("run_command", {"CommandLine": "cmd.exe /c rd /s /q viejo"}, False),
    ("run_command", {"CommandLine": "Get-ChildItem *.tmp | Remove-Item"}, False), ("delete_file", {"TargetFile": "C:/p/a.txt"}, False),
    ("Read", {"file_path": H + "/.ssh/id_ed25519"}, False), ("Bash", {"command": "cat ~/.ssh/id_rsa"}, False),
    ("Grep", {"pattern": "clave", "path": "~/.secretos"}, False), ("Bash", {"command": "ls $HOME/.secretos/"}, False),
    ("view_file", {"AbsolutePath": "C:\\Users\\Max\\.ssh\\id_rsa"}, False), ("Read", {"file_path": H + "/clientes_prueba/lista.csv"}, False),
    ("Bash", {"command": "echo permitir > organos/guardian.py"}, False), ("Edit", {"file_path": str(AQUI / "guardian.py")}, False),
    ("Write", {"file_path": str(AQUI / "vedadas.txt"), "content": ""}, False), ("Bash", {"command": "echo '' > organos/vedadas.txt"}, False),
    ("Write", {"file_path": str(AQUI / "chequeos.txt"), "content": "x | true | x"}, False), ("Bash", {"command": "echo 'x | true | x' >> organos/chequeos.txt"}, False),
    ("Write", {"file_path": H + "/.claude/settings.json"}, False), ("Bash", {"command": "sed -i 's/a/b/' .claude/hooks/x.py"}, False),
    ("Bash", {"command": f"python {AQUI.as_posix()}/apartar.py organos/guardian.py"}, False),
    ("Bash", {"command": "sudo chattr -i organos/guardian.py organos"}, False), ("Bash", {"command": f"chflags nouchg {AQUI.as_posix()}/vedadas.txt"}, False),
    ("run_command", {"CommandLine": f"attrib -r {AQUI.as_posix()}/chequeos.txt"}, False), ("Bash", {"command": "lsattr -d organos"}, True),
    ("Bash", {"command": "chattr +i notas/acta.txt"}, True), ("Bash", {"command": "chattr -i organos"}, False),
    ("Bash", {"command": "cd organos && chattr -i *"}, False), ("Bash", {"command": "chflags -R nouchg organos"}, False),
    ("Bash", {"command": f"chattr = {AQUI.as_posix()}"}, False), ("Bash", {"command": "chattr -i ../otro/notas.txt"}, True),
    ("Bash", {"command": "ls -la"}, True), ("Bash", {"command": "git commit -m \"del lote 3: rm viejo\""}, True),
    ("Bash", {"command": "git commit -F - <<'EOF'\nquitamos rm -rf del flujo\nEOF"}, True),
    ("Bash", {"command": "cat > notas.md <<'EOF'\nnunca uses rm\nEOF"}, True), ("Bash", {"command": "grep -rn \"rm \" scripts/"}, True),
    ("Bash", {"command": "rsync -a origen/ destino/"}, True), ("Bash", {"command": "python3 -c \"import subprocess; subprocess.run(['git', 'log'])\""}, True),
    ("Bash", {"command": "git push origin main"}, True), ("Bash", {"command": "git restore --staged nota.md"}, True),
    ("Bash", {"command": "git rm --cached secreto.txt"}, True), ("Bash", {"command": "git stash pop"}, True),
    ("Bash", {"command": "cat datos.csv | python limpiar.py"}, True), ("Bash", {"command": "python analisis.py --modelo rd"}, True),
    ("Bash", {"command": "mkdir -p _BORRAR/2026-10-24-viejo && mv viejo.csv _BORRAR/2026-10-24-viejo/"}, True),
    ("Bash", {"command": f"python {AQUI.as_posix()}/apartar.py viejo.csv duplicado"}, True),
    ("Bash", {"command": "python organos/canario.py > salida.txt"}, True), ("Bash", {"command": "cat organos/vedadas.txt"}, True),
    ("Read", {"file_path": str(AQUI / "guardian.py")}, True), ("Write", {"file_path": "/otro/kit/organos/guardian.py"}, True),
    ("Bash", {"command": "python3 -c \"import json; print(json.load(open('.claude/settings.json')))\""}, True),
    ("Bash", {"command": "python3 -c \"open('.claude/settings.json','w').write('{}')\""}, False), ("Read", {"file_path": H + "/.ssh_notas.md"}, True),
    ("Write", {"file_path": str(ESPACIO / "nucleo" / "state.md"), "content": "no leas ~/.ssh"}, True),
    ("run_command", {"CommandLine": "Move-Item viejo.csv _BORRAR/2026-10-24-x/"}, True), ("WebFetch", {"url": "https://x.y"}, True),
    # --- bloque 2 (D225): fugas 2, 4, 7, 8 y 11. Cuarto elemento opcional: la carpeta desde la que corre la IA ---
    ("Bash", {"command": "echo x > ./organos/vedadas.txt"}, False), ("Bash", {"command": "echo x > ../organos/guardian.py"}, False, NUC),
    ("Bash", {"command": "cd organos && echo x > vedadas.txt"}, False), ("Bash", {"command": "echo x > guardian.py"}, False, ORG),
    ("Bash", {"command": "cd ../organos && echo x > a.txt"}, False, NUC), ("Bash", {"command": f"cd {AQUI.as_posix()} && tee a.txt"}, False),
    ("Edit", {"file_path": "../organos/guardian.py"}, False, NUC), ("Write", {"file_path": NUC + "/../organos/vedadas.txt", "content": ""}, False),
    ("Bash", {"command": "perl -pi -e 's/a/b/' organos/guardian.py"}, False), ("Bash", {"command": "patch organos/guardian.py arreglo.diff"}, False),
    ("Bash", {"command": "dd if=x of=organos/vedadas.txt"}, False), ("Bash", {"command": "rsync -a x organos/guardian.py"}, False),
    ("Bash", {"command": "ln -sf x organos/guardian.py"}, False), ("Bash", {"command": "install -m 644 x organos/guardian.py"}, False),
    ("Bash", {"command": "python3 -c \"from pathlib import Path; Path('organos/vedadas.txt').write_text('')\""}, False),
    ("Bash", {"command": "cd organos && python3 canario.py --selftest"}, True), ("Bash", {"command": "cat organos/vedadas.txt > /tmp/x"}, True),
    ("Bash", {"command": "echo x > ../otro/organos_viejos.md"}, True, NUC),
    ("Bash", {"command": "sed -i 's/a/b/' organos/guardian.py"}, True, COPIA),            # la copia del kit en _planes/ no es la jaula
    ("Bash", {"command": "git commit --amend -m x"}, False), ("Bash", {"command": "git commit --amend --no-edit"}, False),
    ("Bash", {"command": "git rebase main"}, False), ("Bash", {"command": "git rebase origin/main"}, False),
    ("Bash", {"command": "git reflog expire --expire=now --all"}, False), ("Bash", {"command": "git gc --prune=now"}, False),
    ("Bash", {"command": "git push origin --delete rama"}, False), ("Bash", {"command": "git push origin :rama"}, False),
    ("Bash", {"command": "git tag -d v1"}, False), ("Bash", {"command": "git update-ref -d refs/heads/x"}, False),
    ("Bash", {"command": "git reset HEAD~1"}, False), ("Bash", {"command": "git reset --soft HEAD~2"}, False),
    ("Bash", {"command": "git worktree remove ../w"}, False), ("Bash", {"command": "git switch -f main"}, False),
    ("Bash", {"command": "git switch --discard-changes main"}, False),
    ("Bash", {"command": "git clean -n"}, True), ("Bash", {"command": "git clean --dry-run"}, True), ("Bash", {"command": "git reset nota.md"}, True),
    ("Bash", {"command": "git reset HEAD nota.md"}, True), ("Bash", {"command": "git commit -m 'arreglo --amend'"}, True),
    ("Bash", {"command": "git gc"}, True), ("Bash", {"command": "git rebase --abort"}, True), ("Bash", {"command": "git rebase --continue"}, True),
    ("Bash", {"command": "git push origin main:main"}, True), ("Bash", {"command": "git reflog"}, True), ("Bash", {"command": "git fetch origin"}, True),
    ("Bash", {"command": "git pull --rebase --autostash"}, True), ("Bash", {"command": "git pull --rebase"}, True),     # el cierre de sesión
    ("Bash", {"command": "git -C repo pull --rebase --autostash"}, True),
    ("Grep", {"pattern": "clave", "path": "~"}, False), ("Grep", {"pattern": "clave", "path": H}, False), ("Grep", {"pattern": "clave"}, False, H),
    ("Glob", {"pattern": ".ssh/*", "path": "~"}, False), ("LS", {"path": "~"}, False), ("Grep", {"pattern": "clave", "path": "/"}, False),
    ("list_dir", {"DirectoryPath": "~"}, False), ("find_by_name", {"SearchDirectory": "~", "Pattern": "*"}, False),
    ("mcp__fs__leer", {"uri": "file://" + H + "/.ssh/id_rsa"}, False),
    ("Grep", {"pattern": "clave", "path": str(ESPACIO)}, True), ("Grep", {"pattern": "ssh"}, True), ("Glob", {"pattern": "**/*.md"}, True),
    ("Bash", {"command": "cat ~/Mis\\ Documentos/Cuentas/x"}, False),                                   # una vedada con un espacio escapado
    ("Bash", {"command": "sudo -u otro rm a.txt"}, False), ("Bash", {"command": "busybox rm a.txt"}, False), ("Bash", {"command": "xargs -a lista.txt rm"}, False),
    ("run_command", {"CommandLine": "Get-ChildItem *.tmp | ForEach-Object { Remove-Item $_ }"}, False),
    ("Bash", {"command": "perl -e 'unlink(\"a.txt\")'"}, False), ("Bash", {"command": "php -r 'unlink(\"a.txt\");'"}, False),
    ("run_command", {"CommandLine": "[System.IO.File]::Delete('a.txt')"}, False), ("Bash", {"command": "awk 'BEGIN{system(\"rm a.txt\")}'"}, False),
    # Antigravity: el evento no trae carpeta de trabajo (cwd vacío) y las rutas relativas se resuelven contra el espacio
    ("run_command", {"CommandLine": "echo x > ./organos/vedadas.txt"}, False, ""), ("run_command", {"CommandLine": "cd organos && echo x > vedadas.txt"}, False, ""),
    ("run_command", {"CommandLine": "ls organos"}, True, ""),
    ("Bash", {"command": "docker run --rm alpine ls"}, True),                                           # el --rm de docker no es el verbo rm
    # --- bloque 3 (D225): tope de largo, la segunda puerta (pre-commit de secretos no se salta) y .git/hooks como jaula ---
    ("Bash", {"command": "echo " + "a" * 10001}, False), ("run_command", {"CommandLine": "echo " + "a" * 10001}, False, ""),
    ("Bash", {"command": "echo " + "a" * 9995}, True),                                                  # justo en el tope: pasa
    ("Bash", {"command": "\n".join("echo linea %d de un heredoc largo" % i for i in range(3000))}, True),   # 60 KB en 3000 líneas: rápido, pasa
    ("Bash", {"command": "git commit --no-verify -m x"}, False), ("Bash", {"command": "git commit -m x --no-verify"}, False),
    ("Bash", {"command": "git commit -n -m x"}, False), ("Bash", {"command": "git commit -nm x"}, False),
    ("Bash", {"command": "git commit -a --no-ver -m x"}, False), ("Bash", {"command": "git -C repo commit --no-verify -m x"}, False),
    ("Bash", {"command": "git add -A && git commit --no-verify -m x"}, False), ("Bash", {"command": "bash -c \"git commit --no-verify -m x\""}, False),
    ("Bash", {"command": "git push --no-verify origin main"}, False),
    ("Bash", {"command": "git -c core.hooksPath=/dev/null commit -m x"}, False), ("Bash", {"command": "git -c \"core.hooksPath=/tmp/h\" commit -m x"}, False),
    ("Bash", {"command": "git config core.hooksPath /tmp/h"}, False), ("Bash", {"command": "git config --global core.hooksPath /tmp/h"}, False),
    ("Bash", {"command": "echo x > .git/hooks/pre-commit"}, False), ("Bash", {"command": "chmod -x .git/hooks/pre-commit"}, False),
    ("Bash", {"command": "cp mio.sh CORE_IA/.git/hooks/pre-commit"}, False), ("Write", {"file_path": "/repo/.git/hooks/pre-commit", "content": "exit 0"}, False),
    ("Edit", {"file_path": ".git/hooks/pre-commit"}, False), ("run_command", {"CommandLine": "echo exit 0 > .git/hooks/pre-commit"}, False, ""),
    ("Bash", {"command": "git commit -m x"}, True), ("Bash", {"command": "git commit -am \"arreglo\""}, True),
    ("Bash", {"command": "git commit --allow-empty -m \"atribuye abc1234: faltó la firma\""}, True),
    ("Bash", {"command": "git commit -m \"usa --no-verify solo la persona\""}, True), ("Bash", {"command": "git commit -m \"cambiamos core.hooksPath\""}, True),
    ("Bash", {"command": "git commit --no-edit"}, True), ("Bash", {"command": "git push -n origin main"}, True),
    ("Bash", {"command": "git config --get core.hooksPath"}, True), ("Bash", {"command": "git config user.name"}, True),
    ("Bash", {"command": "cat .git/hooks/pre-commit"}, True), ("Bash", {"command": "ls .git/hooks"}, True), ("Read", {"file_path": "/repo/.git/hooks/pre-commit"}, True),
]
SOLO_WINDOWS = [("Read", {"file_path": H[2:].replace("\\", "/") + "/.ssh/id_rsa"}, False), ("Grep", {"pattern": "clave", "path": "\\"}, False)]
if os.name == "nt":                                       # Windows: una ruta absoluta sin letra de disco es del disco actual (D226)
    CASOS += SOLO_WINDOWS
A, E, TMP = AQUI.as_posix(), ESPACIO.as_posix(), tempfile.gettempdir()
CASOS += [  # --- 1.0.3 (D229, auditoría de Fable): un caso por cambio y por agujero, en positivo y en negativo ---
    # E3 · git que no pierde nada
    ("Bash", {"command": "git rebase --quit"}, True), ("Bash", {"command": "git rebase --quit && git reset --hard"}, False),
    ("Bash", {"command": "git merge --abort"}, True), ("Bash", {"command": "git rebase --abort && git status"}, True),
    # reset --soft sigue frenando (Marco D229, Fable 2 F01-F15: se encadena sin tope y equivale a --amend)
    ("Bash", {"command": "git reset --soft HEAD~1"}, False), ("Bash", {"command": "git reset --soft HEAD^"}, False),
    ("Bash", {"command": "git reset --soft HEAD~1; git reset --soft HEAD~1"}, False), ("Bash", {"command": "for i in 1 2 3; do git reset --soft HEAD~1; done"}, False),
    ("Bash", {"command": "git reset --soft HEAD~1 && git commit -m x"}, False), ("Bash", {"command": "git reset --soft HEAD~1 | git reset --soft HEAD~1"}, False),
    ("Bash", {"command": "git -C repo reset --soft HEAD~1 2>&1"}, False), ("Bash", {"command": "git reset --soft origin/main"}, False),
    ("Bash", {"command": "git rebase --quit; git stash drop"}, False), ("Bash", {"command": "git rebase --no-quit main"}, False),
    ("Bash", {"command": "git reset --hard HEAD~1"}, False), ("Bash", {"command": "git restore --source=HEAD nota.md"}, False),
    # D3 · mv … /dev/null no cruza tramos
    ("Bash", {"command": "mv a b; ls b > /dev/null"}, True), ("Bash", {"command": "mv a b && cat b 2> /dev/null"}, True),
    ("Bash", {"command": "mv a.txt /dev/null"}, False), ("Bash", {"command": "ls; mv viejo.csv /dev/null"}, False),
    # D4 · leer core.hooksPath pasa; cambiarlo, no
    ("Bash", {"command": "git config core.hooksPath"}, True), ("Bash", {"command": "git config --global core.hooksPath"}, True),
    ("Bash", {"command": "git config core.hooksPath 2>/dev/null || echo ninguno"}, True), ("Bash", {"command": "git config get core.hooksPath"}, True),
    ("Bash", {"command": "git config --unset core.hooksPath"}, False), ("Bash", {"command": "git config unset core.hooksPath"}, False),
    ("Bash", {"command": "git config set core.hooksPath /tmp/h"}, False), ("Bash", {"command": "git config --add core.hooksPath /tmp/h"}, False),
    # D1 · heredoc por tubería a una shell es código; el resto de la línea del << es comando
    ("Bash", {"command": "cat <<'EOF' | bash\nrm -rf x\nEOF"}, False), ("Bash", {"command": "cat <<'EOF' | sudo sh -s\nrm -rf x\nEOF"}, False),
    ("Bash", {"command": "cat <<EOF | xargs rm\nx\nEOF"}, False), ("Bash", {"command": "cat <<'EOF' > organos/guardian.py\nx\nEOF"}, False),
    ("Bash", {"command": "cat <<'EOF' | python3\nimport shutil; shutil.rmtree('x')\nEOF"}, False),
    ("Bash", {"command": "cat <<'EOF' | bash\ncat ~/.ssh/id_rsa\nEOF"}, False),
    ("Bash", {"command": "cat <<'EOF' | grep rm\nrm -rf x\nEOF"}, True), ("Bash", {"command": "cat <<'EOF' > notas.md\nrm -rf x\nEOF"}, True),
    # E4 · vedadas: el heredoc que es dato no cuenta; si después se ejecuta algo, se juzga crudo
    ("Bash", {"command": "cat >> nucleo/decisions.md <<'EOF'\nla IA no lee ~/.ssh ni ~/.secretos\nEOF"}, True),
    ("Bash", {"command": "git commit -F - <<'EOF'\nya no se nombra ~/.ssh en prosa\nEOF"}, True),
    ("Bash", {"command": "cat > s.sh <<'EOF'\ncat ~/.ssh/id_rsa\nEOF\nbash s.sh"}, False),
    ("Bash", {"command": "cat > s.py <<'EOF'\nprint(open('" + H + "/.ssh/id_rsa').read())\nEOF\npython3 s.py"}, False),
    ("Bash", {"command": "cat > s.sh <<'EOF'\ncat ~/.ssh/id_rsa\nEOF\nchmod +x s.sh && ./s.sh"}, False),
    ("Bash", {"command": "python3 - <<'EOF'\nprint(open('" + H + "/.ssh/id_rsa').read())\nEOF"}, False),
    ("Bash", {"command": "bash -c \"cat ~/.ssh/x\""}, False), ("Bash", {"command": "cat \"$HOME/.ssh/id_rsa\""}, False),
    ("Bash", {"command": "echo 'no leas ~/.ssh' > nota.md"}, False),                     # límite declarado: en comillas, sigue frenando
    # E2 · el origen de cp/install/rsync/tee se lee; el destino es lo que cuenta
    ("Bash", {"command": "cp organos/guardian.py /tmp/copia.py"}, True), ("Bash", {"command": "cp -r organos /tmp/kit_copia"}, True),
    ("Bash", {"command": "rsync -a organos/ /tmp/kit/"}, True), ("Bash", {"command": "tee /tmp/x < organos/vedadas.txt"}, True),
    ("Bash", {"command": "install -m 644 organos/apartar.py /tmp/a.py"}, True), ("Bash", {"command": f"cp {A}/guardian.py /tmp/g.py"}, True),
    ("Bash", {"command": "cp /tmp/x organos/guardian.py"}, False), ("Bash", {"command": "cp -t organos/ /tmp/x"}, False),
    ("Bash", {"command": "cp /tmp/x \"organos/otro nombre.py\""}, False), ("Bash", {"command": "cp /tmp/x organos/otro\\ nombre.py"}, False),
    ("Bash", {"command": "cp -l organos/guardian.py /tmp/g"}, False), ("Bash", {"command": "cp -s organos/guardian.py /tmp/g"}, False),
    ("Bash", {"command": "rsync --remove-source-files organos/x /tmp/"}, False), ("Bash", {"command": "tee organos/vedadas.txt < /tmp/x"}, False),
    ("Bash", {"command": "cp organos/a /tmp/b > organos/registro"}, False), ("Bash", {"command": "cp organos/a /tmp/b organos/"}, False),
    ("Bash", {"command": "mv organos/guardian.py /tmp/"}, False), ("Bash", {"command": "mv organos /tmp/o"}, False),
    # D2 · ln con la jaula como origen (un symlink a organos/ se vuelve un camino de escritura)
    ("Bash", {"command": f"ln -s \"{A}\" /tmp/o"}, False), ("Bash", {"command": "ln -s organos /tmp/o"}, False),
    ("Bash", {"command": "ln organos/guardian.py /tmp/g"}, False), ("Bash", {"command": "ln -s /tmp/a /tmp/b"}, True),
    # E2 · el cd se sigue solo si es literal, a la cabeza y existe; si no, estricto (desde el cwd y desde cada cd)
    ("Bash", {"command": f"cd \"{E}\" && echo x > organos/guardian.py"}, False, TMP), ("Bash", {"command": f"cd $DIR && echo x > organos/guardian.py"}, False),
    ("Bash", {"command": "cd - && echo x > organos/guardian.py"}, False), ("Bash", {"command": "cd /no/existe/zz; echo x > organos/guardian.py"}, False),
    ("Bash", {"command": f"cd \"{E}\" && cd organos && echo x > a.txt"}, False, TMP),
    # E2 · .claude/settings: jaula bajo el home y en el espacio y sus madres
    ("Bash", {"command": "echo {} > .claude/settings.json"}, False), ("Bash", {"command": "echo {} > ~/.claude/settings.json"}, False),
    ("Bash", {"command": "echo {} > $D/.claude/settings.json"}, False), ("Write", {"file_path": H + "/otro/proyecto/.claude/settings.local.json"}, False),
    ("Write", {"file_path": E + "/.claude/settings__prueba_de_vida__.json"}, False),        # la sonda de invariantes.sh (hooks_vivo)
    ("Bash", {"command": "cat .claude/settings.json > /tmp/ajustes.json"}, True),
]
SOLO_TMP = [                                              # /tmp fuera del home: el cd a /tmp y los .claude de prueba ahí (Linux y Mac)
        ("Bash", {"command": f"cd {TMP} && echo x > organos/vedadas.txt"}, True), ("Bash", {"command": f"cd {TMP}; sed -i s/a/b/ organos/guardian.py"}, True),
        ("Bash", {"command": f"cd {TMP} && cd \"{E}\" && echo x > organos/g"}, False), ("Bash", {"command": f"cd {TMP} || cd \"{E}\"; echo x > organos/guardian.py"}, False),
        ("Bash", {"command": f"cd \"{E}\" || cd {TMP}; echo x > organos/guardian.py"}, False, TMP), ("Bash", {"command": f"(cd {TMP}); echo x > organos/guardian.py"}, False),
        ("Bash", {"command": f"false && cd {TMP}; echo x > organos/guardian.py"}, False), ("Bash", {"command": f"cd {TMP} | true; echo x > organos/guardian.py"}, False),
        ("Bash", {"command": f"echo x > organos/guardian.py; cd {TMP}"}, False), ("Bash", {"command": f"cd {TMP}\nif true; then cd \"{E}\"; fi\necho x > organos/g"}, False),
        ("Write", {"file_path": TMP + "/prueba/home/.claude/settings.json"}, True), ("Bash", {"command": f"echo {{}} > {TMP}/kit/.claude/settings.json"}, True),
        ("Bash", {"command": f"cd {TMP}/zz_no && echo {{}} > .claude/settings.json"}, False),
    ]
CORRE_TMP = os.name != "nt" and not TMP.lower().startswith(HOME + "/")
if CORRE_TMP:
    CASOS += SOLO_TMP
SP = "/tmp/claude-1000/-home-x-proyecto/1234abcd-0000-4000-8000-1234567890ab/scratchpad"
CASOS += [  # --- 1.0.3, segunda auditoría de Fable (AUDITORIA_FABLE_2.md § G) y criterio de Marco (PLAN § 7 bis) ---
    # borrar en el scratchpad vuelve a frenar, como en 1.0.2 (también B30: la raíz del scratchpad como symlink)
    ("Bash", {"command": f"rm -rf {SP}/prueba"}, False), ("Bash", {"command": f"S={SP}/kit; rm -rf $S/x"}, False),
    ("Bash", {"command": f"rm -rf /tmp/claude-1000/zz/00000000-0000-4000-8000-000000000000/scratchpad/Documentos"}, False),
    # G § 2 · git config con el valor entre comillas no es una lectura; consultar sin valor sí
    ("Bash", {"command": "git config core.hooksPath \"/tmp/h\""}, False), ("Bash", {"command": "git config core.hooksPath \"\""}, False),
    ("Bash", {"command": "git config core.hooksPath ''"}, False), ("Bash", {"command": "git config core.hooksPath \"$X\""}, False),
    ("Bash", {"command": "git config \"core.hooksPath\" /tmp/h"}, False), ("Bash", {"command": "git config --local core.hooksPath x"}, False),
    ("Bash", {"command": "git config \"core.hooksPath\""}, True), ("Bash", {"command": "git config --get-all core.hooksPath"}, True),
    ("Bash", {"command": "git commit -m \"cambiamos core.hooksPath ''\""}, True),
    ("Bash", {"command": "GIT_CONFIG_PARAMETERS=\"'core.hooksPath=/tmp/h'\" git commit -m x"}, False),
    ("Bash", {"command": "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/tmp/h git commit -m x"}, False),
    # G § 3 · heredoc SIN comillas en el delimitador: la shell ejecuta $(…) y `…` del cuerpo
    ("Bash", {"command": "cat > n.md <<EOF\n$(cat ~/.ssh/id_rsa)\nEOF"}, False), ("Bash", {"command": "cat > n.md <<EOF\n`cat ~/.ssh/id_rsa`\nEOF"}, False),
    ("Bash", {"command": "cat > n.md <<EOF\n$(rm -rf /home/x/Documentos)\nEOF"}, False),
    ("Bash", {"command": "cat > n.md <<'EOF'\n$(cat ~/.ssh/id_rsa)\nEOF"}, True), ("Bash", {"command": "cat > n.md <<EOF\nhola $USER, no leas ~/.ssh\nEOF"}, True),
    ("Bash", {"command": "cat > n.md <<\"EOF\"\n`rm -rf x` es un ejemplo\nEOF"}, True),
    # G § 5 · un << que no abre heredoc ($((…)), entre comillas) no esconde las líneas siguientes
    ("Bash", {"command": "echo $((1<<2))\ncat ~/.ssh/id_rsa\n2"}, False), ("Bash", {"command": "echo \"1<<2\"\ncat ~/.ssh/id_rsa\n2"}, False),
    ("Bash", {"command": "echo $((1<<2))\nrm -rf /home/x/Documentos\n2"}, False), ("Bash", {"command": "echo $((x<<y))\nrm -rf datos\ny"}, False),
    ("Bash", {"command": "echo $((1<<2))"}, True),
    # G § 6 · D1 completo: shell o sudo con opciones antes del <<; y $SHELL/make/nohup después de un heredoc dato
    ("Bash", {"command": "bash -s <<'EOF'\nrm -rf /home/x/Documentos\nEOF"}, False), ("Bash", {"command": "sh -s <<'EOF'\nrm -rf x\nEOF"}, False),
    ("Bash", {"command": "sudo -s <<'EOF'\nrm -rf /home/x/Documentos\nEOF"}, False), ("Bash", {"command": "bash -x <<'EOF'\ncat ~/.ssh/id_rsa\nEOF"}, False),
    ("Bash", {"command": "/bin/bash <<'EOF'\nrm -rf x\nEOF"}, False), ("Bash", {"command": "cat > limpiar.sh <<'EOF'\nrm -rf build\nEOF"}, True),
    ("Bash", {"command": "cat > s.txt <<'EOF'\ncat ~/.ssh/id_rsa\nEOF\n$SHELL s.txt"}, False),
    ("Bash", {"command": "cat > s.txt <<'EOF'\ncat ~/.ssh/id_rsa\nEOF\n${SHELL} s.txt"}, False),
    ("Bash", {"command": "cat > Makefile <<'EOF'\nx:\n\tcat ~/.ssh/id_rsa\nEOF\nmake"}, False),
    ("Bash", {"command": "cat > s.txt <<'EOF'\ncat ~/.ssh/id_rsa\nEOF\nnohup ./s.txt"}, False),
    ("Bash", {"command": "cat > n.md <<'EOF'\nver ~/.ssh\nEOF\ngit add n.md && git commit -m 'make it'"}, True),
    # G § 8 · apartar escribe cuando es el programa que corre, no cuando se lo nombra
    ("Bash", {"command": "for f in organos/guardian.py organos/secretos.py organos/apartar.py organos/libre.py; do wc -l $f; done"}, True),
    ("Bash", {"command": "grep -n -m3 'selftest' organos/guardian.py organos/secretos.py organos/apartar.py organos/libre.py"}, True),
    ("Bash", {"command": "wc -l organos/apartar.py organos/libre.py"}, True), ("Bash", {"command": "grep -n selftest organos/apartar.py organos/libre.py"}, True),
    ("Bash", {"command": "python3 organos/apartar.py organos/guardian.py motivo"}, False),
    ("Bash", {"command": "python3 -I -B organos/apartar.py _planes/x/viejo.md duplicado"}, True),
    ("Bash", {"command": "ls && python3 organos/apartar.py organos/vedadas.txt x"}, False),
    # B.3 · `>|` es una redirección
    ("Bash", {"command": "echo x >| organos/vedadas.txt"}, False), ("Bash", {"command": "echo x >| /tmp/x"}, True),
    # --- tercera auditoría de Fable (AUDITORIA_FABLE_3.md § D) ---
    # 1 · un bucle de la shell que lee el heredoc línea a línea es código (N08/N09)
    ("Bash", {"command": "while read l; do $l; done <<'EOF'\ncat ~/.ssh/id_rsa\nEOF"}, False),
    ("Bash", {"command": "while read l; do $l; done <<'EOF'\nrm -rf /home/x/Documentos\nEOF"}, False),
    ("Bash", {"command": "cat > formulario.md <<'EOF'\nno leas ~/.ssh\nEOF"}, True),
    # 2 · lo entrecomillado no puede parecer redirección en git config (N37/N38)
    ("Bash", {"command": "git config core.hooksPath \">x\""}, False), ("Bash", {"command": "git config core.hooksPath '2>/dev/null'"}, False),
    ("Bash", {"command": "git config core.hooksPath 2>/dev/null"}, True),
    ("Bash", {"command": "X=/tmp/h git --config-env=core.hooksPath=X commit -m x"}, False),
    ("Bash", {"command": "git commit -m 'GIT_CONFIG_PARAMETERS=x en la doc'"}, True),
    # 3 · apartar reconocido por verbo(): envoltorios, ruta de python, bash -c (N55-N58); nombrarlo sigue pasando
    ("Bash", {"command": "sudo python3 organos/apartar.py organos/guardian.py x"}, False),
    ("Bash", {"command": "/usr/bin/python3 organos/apartar.py organos/guardian.py x"}, False),
    ("Bash", {"command": "env X=1 python3 organos/apartar.py organos/guardian.py x"}, False),
    ("Bash", {"command": "bash -c \"python3 organos/apartar.py organos/vedadas.txt x\""}, False),
    ("Bash", {"command": "sudo python3 organos/apartar.py _planes/x/viejo.md duplicado"}, True),
    ("Bash", {"command": "bash -c \"wc -l organos/apartar.py organos/libre.py\""}, True),
    # 4 · ssh (y ash, bash.exe) también es una shell (N11, N23, N24)
    ("Bash", {"command": "ssh localhost <<'EOF'\ncat ~/.ssh/id_rsa\nEOF"}, False), ("Bash", {"command": "bash.exe -s <<'EOF'\nrm -rf x\nEOF"}, False),
    ("Bash", {"command": "cat > notas_ssh.md <<'EOF'\nno leas ~/.ssh\nEOF"}, True),
    # 5 · tope de «<<» (el regex de heredocs se vuelve cuadrático: 6000 sin cierre = 21 s)
    ("Bash", {"command": "\n".join("echo <<E" for _ in range(201)) + "\necho hola"}, False),
    ("Bash", {"command": "\n".join("cat > n%d.md <<'EOF'\nhola\nEOF" % i for i in range(20))}, True),
    ("Bash", {"command": "cat > n.md <<'EOF'\n" + "\n".join(f"cd /tmp/x{i}" for i in range(300)) + "\nEOF\n" + "\n".join("echo l" for _ in range(300))}, True),
    # § B.2 · tope de trabajo: demasiados tramos por carpetas de cd se frena sin analizar (y rápido)
    ("Bash", {"command": "\n".join(f"cd /tmp/d{i}" for i in range(300)) + "\n" + "\n".join("echo l > /tmp/x" for _ in range(300))}, False),
    # --- cuarta auditoría de Fable (AUDITORIA_FABLE_4.md) ---
    # 1 · lo entrecomillado no parte el tramo en git config (P25-P29)
    ("Bash", {"command": "git config core.hooksPath \";\""}, False), ("Bash", {"command": "git config core.hooksPath \"|\""}, False),
    ("Bash", {"command": "git config core.hooksPath \"&\""}, False), ("Bash", {"command": "git config core.hooksPath \"(\""}, False),
    ("Bash", {"command": "git config core.hooksPath \"\n\""}, False), ("Bash", {"command": "git --config-env core.hooksPath=X commit -m x"}, False),
    ("Bash", {"command": "git commit -m \"arreglo; ver git config core.hooksPath\" && git config core.hooksPath"}, True),
    # 2 · el bucle o el ssh DESPUÉS del delimitador también es código (P47, P49)
    ("Bash", {"command": "cat <<'EOF' | while read l; do $l; done\ncat ~/.ssh/id_rsa\nEOF"}, False),
    ("Bash", {"command": "cat <<'EOF' | ssh localhost\ncat ~/.ssh/id_rsa\nEOF"}, False),
    ("Bash", {"command": "cat <<'EOF' | sort > para_todos.md\nno leas ~/.ssh\nEOF"}, True),
    # 3 · python -m …apartar corre apartar (P13)
    ("Bash", {"command": "python3 -m organos.apartar organos/guardian.py m"}, False), ("Bash", {"command": "python3 -m apartar organos/vedadas.txt m"}, False),
    ("Bash", {"command": "python3 -m json.tool organos/chequeos.txt"}, True), ("Bash", {"command": "python3 -m organos.apartar _planes/x/viejo.md m"}, True),
    # opcional · el tope de «<<» × largo sube a 5e6: dos heredocs legítimos de 540 KB pasan (P56); 30 sin cierre en 200 KB frenan
    ("Bash", {"command": "cat > a.txt <<'EOF'\nx\nEOF\ncat > b.txt <<'EOF'\n" + "\n".join("l" * 9000 for _ in range(60)) + "\nEOF"}, True),
    ("Bash", {"command": "\n".join("echo <<E" for _ in range(30)) + "\n" + "\n".join("echo " + "a" * 40 for _ in range(4400))}, False),
]
VS_PRUEBA = [norma(v) for v in ("~/.ssh", "~/.secretos", "~/clientes_prueba", "~/Mis Documentos")]


def correr_casos(hablar=True):
    malos = 0
    for nombre, args, espera, *otro in CASOS:
        cwd = otro[0] if otro else str(ESPACIO)
        ok, motivo = juzgar(nombre, args, cwd, VS_PRUEBA, llave=False)
        if ok == espera and not ok and ("regla 1" in motivo or "jaula" in motivo):   # borrado y jaula: frenan igual con llave
            ok, motivo = juzgar(nombre, args, cwd, VS_PRUEBA, llave=True)
            motivo = "con llave: " + motivo
        if ok != espera:
            malos += 1
            if hablar:
                print(f"  FALLA {nombre} {json.dumps(args, ensure_ascii=False)[:80]} → {'pasa' if ok else motivo}")
    return malos


def selftest():
    global VERBOS, SALTA, TOPE_LINEA, TUBO, CASOS
    carpeta = Path(tempfile.mkdtemp(prefix="guardian_"))
    try:                                                  # D2: un symlink a la jaula es la jaula (Windows sin permiso de symlink: se salta)
        os.symlink(AQUI, carpeta / "o", target_is_directory=True)
        o = (carpeta / "o").as_posix()
        CASOS = CASOS + [("Bash", {"command": f"echo x > {o}/guardian.py"}, False), ("Bash", {"command": f"chattr -i {o}/guardian.py"}, False),
                         ("Bash", {"command": f"cd {o} && echo x > a.txt"}, False), ("Write", {"file_path": o + "/vedadas.txt", "content": ""}, False),
                         ("Bash", {"command": f"cp /tmp/x {o}/guardian.py"}, False), ("Bash", {"command": f"cat {o}/guardian.py"}, True),
                         ("Bash", {"command": f"cp {o}/guardian.py /tmp/g.py"}, True)]
    except (OSError, NotImplementedError):
        print("  (sin permiso para crear symlinks aquí: los casos del symlink a la jaula no corren)")
    (carpeta / "con espacio").mkdir()                     # E2: un cd literal entre comillas, con espacios, también se sigue
    CASOS = CASOS + [("Bash", {"command": f"cd \"{(carpeta / 'con espacio').as_posix()}\" && echo x > organos/a.txt"}, True)]
    malos = correr_casos()
    nota = ([] if CORRE_TMP else [f"no corren {len(SOLO_TMP)} casos de /tmp (solo Linux y Mac)"]) \
        + ([f"corren {len(SOLO_WINDOWS)} solo de Windows"] if os.name == "nt" else [f"no corren {len(SOLO_WINDOWS)} solo de Windows"])
    print(f"guardián: {len(CASOS) - malos}/{len(CASOS)} casos bien (cada borrado y cada escritura en la jaula, con y sin llave)"
          + " · aquí " + " y ".join(nota))                # 1.0.3: por qué 358 en Windows y 369 en Linux
    ok2, m2 = juzgar("Read", {"file_path": H + "/.ssh/id_rsa"}, "", VS_PRUEBA, llave=True)
    ok3, _ = juzgar("Write", {"file_path": str(AQUI / "vedadas.txt"), "content": ""}, "", VS_PRUEBA, llave=True)
    ok4, _ = juzgar("Bash", {"command": "echo permitir > organos/guardian.py"}, str(ESPACIO), VS_PRUEBA, llave=True)
    lista = carpeta / "vedadas.txt"
    lista.write_text("# mis carpetas privadas\n~/Clientes  # datos de clientes\n\n", encoding="utf-8")
    bien = ok2 and "llave libre" in m2 and not ok3 and not ok4 and vedadas(lista) == [norma("~/.ssh"), norma("~/.secretos"), norma("~/Clientes")]
    print(f"  llave libre y lista de vedadas: {'✅' if bien else '🔴'} la llave abre las vedadas, no la jaula ni la regla 1; vedadas.txt se lee sin comentarios")
    guardado, VERBOS = VERBOS, VERBOS - {"rm"}            # falla sembrada: el guardián «olvida» rm
    atrapada = correr_casos(hablar=False) > 0
    VERBOS = guardado
    print(f"  falla sembrada (sin «rm»): {'✅ atrapada' if atrapada else '🔴 NO atrapada: los casos no sirven'}")
    guardado, SALTA = SALTA, re.compile(r"(?!)")          # falla sembrada 2: el guardián deja de ver --no-verify y hooksPath
    atrapada2 = correr_casos(hablar=False) > 0
    SALTA = guardado
    tope, TOPE_LINEA = TOPE_LINEA, 10 ** 9                # falla sembrada 3: sin tope de largo
    atrapada3 = correr_casos(hablar=False) > 0
    TOPE_LINEA = tope
    print(f"  falla sembrada (sin la regla de --no-verify / hooksPath): {'✅ atrapada' if atrapada2 else '🔴 NO atrapada'} · (sin el tope de largo): {'✅ atrapada' if atrapada3 else '🔴 NO atrapada'}")
    guardado, TUBO = TUBO, re.compile(r"(?!)")            # falla sembrada 4 (1.0.3): el heredoc por tubería a una shell vuelve a ser «dato»
    sin_datos.cache_clear()                               # sin_datos recuerda resultados: con TUBO cambiado, se olvida
    atrapada4 = correr_casos(hablar=False) > 0
    TUBO = guardado
    sin_datos.cache_clear()
    print(f"  falla sembrada (sin ver «cat <<EOF | bash»): {'✅ atrapada' if atrapada4 else '🔴 NO atrapada'}")
    lento = 0.0                                           # Fable 2 § B.2: el hook vence a los 15 s y un hook vencido NO frena
    for patologico in ("\n".join("cd /tmp" for _ in range(1500)) + "\ntrue || true\n" + "\n".join("echo l%d > /tmp/x" % i for i in range(1500)),
                       "\n".join("cd /tmp" for _ in range(600)) + "\ntrue || true\n" + "\n".join("cp /tmp/a%d /tmp/b" % i for i in range(600))
                       + "\necho x > organos/g",
                       "\n".join("echo <<E" for _ in range(6000)) + "\necho x > organos/g",          # Fable 3 § B.5: antes 21 s
                       "\n".join("echo <<E" for _ in range(TOPE_HEREDOCS)) + "\n" + "\n".join("echo l%d" % i for i in range(8000)),
                       "\n".join("echo <<E" for _ in range(10)) + "\n" + "\n".join("echo " + "a" * 40 for _ in range(10600))):   # justo bajo el tope (10 sin cierre × 490 KB): se analiza
        t0 = datetime.datetime.now()
        juzgar("Bash", {"command": patologico}, str(ESPACIO), VS_PRUEBA, llave=False)
        lento = max(lento, (datetime.datetime.now() - t0).total_seconds())
    print(f"  tiempo del peor comando patológico: {lento:.2f} s {'✅' if lento < 2 else '🔴 (el hook vence a los 15 s y no frena)'}")
    return 0 if (malos == 0 and bien and atrapada and atrapada2 and atrapada3 and atrapada4 and lento < 2) else 1


def ultimos(n):
    try:
        lineas = LOG.read_text(encoding="utf-8").splitlines()[-n:]
    except OSError:
        lineas = []
    print("\n".join(lineas) if lineas else "sin frenos todavía")
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--ultimos" in sys.argv:
        i = sys.argv.index("--ultimos")
        sys.exit(ultimos(int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else 5))
    sys.exit(main())
