# Reporte de verificación de DAISY para Marco

**Fecha de verificación:** 6 de noviembre de 2026  
**Repositorio:** `Nucleo_sawardo`  
**Alcance:** funcionamiento de `organos/daisy.py`, atribución del historial reciente y presencia del órgano en Git.

## Conclusión ejecutiva

DAISY está funcionando correctamente dentro del alcance comprobado. Su prueba propia terminó con `3/3 casos bien`, detectó la falla negativa sembrada y devolvió código de salida `0`. La ejecución sobre el repositorio también terminó con código `0` y no encontró commits sin atribución en su ventana vigente.

La atribución sí queda marcada en Git mediante el tráiler `Co-Authored-By`. El commit más reciente, `cfd00e5`, contiene una coautoría de Codex que Git reconoce como tráiler.

Hay una diferencia importante: el resultado de atribución está visible en Git, pero el archivo de DAISY todavía **no está incorporado al historial**. `git status --short -- organos/daisy.py` devuelve `?? organos/daisy.py`, `git ls-files` no devuelve una entrada y `git log --all --follow -- organos/daisy.py` no muestra historial. Por tanto, DAISY opera localmente, pero su código aún no está respaldado por este repositorio.

## Evidencia reproducible

### 1. Ejecución real

Comando:

```powershell
python organos/daisy.py --persona Marco
```

Resultado observado:

```text
🌼 DAISY desde 2026-11-05 · 1 commits · IA coautora 100% · decisión humana citada 0% · revisión no-autor 0% · [humano] 0 · sin atribución 0
   lo que git no puede mostrar: cuánto criterio humano entró en cada commit → sin medir
   🟢 todo atribuido desde 2026-11-05
```

Código de salida: `0`.

Interpretación:

- La ventana automática comenzó el 5 de noviembre de 2026, fecha del cierre más reciente registrado.
- Encontró un commit en esa ventana.
- El commit lleva coautoría de IA.
- No encontró commits sin atribución, por lo que no frena el cierre.
- No se registró una cita textual atribuida a Marco ni una revisión de un modelo no autor en ese commit. Esto no es un fallo: son campos medidos por DAISY, no requisitos universales de validez.

### 2. Prueba propia del órgano

Comando:

```powershell
python organos/daisy.py --selftest
```

Resultado observado:

```text
daisy: 3/3 casos bien
  falla sembrada (no ve los sin atribución): ✅ atrapada
```

Código de salida: `0`.

La prueba cubre tres comportamientos relevantes:

1. distingue commits con coautoría de IA, commits `[humano]` y automatizaciones admitidas;
2. detecta un commit sin atribución;
3. acepta una corrección posterior firmada del tipo `atribuye <hash>`, pero rechaza una corrección sin firma y evita que una sola corrección cubra varios hashes.

### 3. Marca de atribución en Git

El commit más reciente medido es:

```text
cfd00e55dbcf8dadfb48e76ac209168dddba2e69
Documentar y automatizar consolidación de Take al 28 de Lluvia
Co-Authored-By: Codex <noreply@openai.com>
```

Git extrajo el valor del tráiler como:

```text
Codex <noreply@openai.com>
```

Esto confirma que no es solo texto visual en el mensaje: está en el formato de tráiler que consulta DAISY.

### 4. Estado del propio DAISY en Git

```text
git status --short -- organos/daisy.py
?? organos/daisy.py
```

Comprobaciones adicionales:

- `git ls-files --stage -- organos/daisy.py`: sin resultado;
- `git log --all --follow --oneline -- organos/daisy.py`: sin resultado;
- `git check-ignore -v organos/daisy.py`: sin regla de exclusión aplicable.

Conclusión: el archivo no está ignorado; simplemente todavía no fue agregado a Git.

## Estado general y límites

- El repositorio local está un commit por delante de `origin/main`.
- El árbol de trabajo contiene muchos cambios previos, incluidos archivos modificados, eliminados y no rastreados. Este reporte no los atribuye ni valida.
- DAISY solo mide commits. Todo cambio que siga fuera de Git queda fuera de su visibilidad y no puede recibir atribución hasta que sea confirmado.
- El hook `pre-commit` de Endosimbiosis existe y llama a `organos/secretos.py`; no se realizó un commit durante esta revisión.
- La identidad de Marco se pasó explícitamente mediante `--persona Marco`. El perfil local identifica a Max como la persona del núcleo; usar `Marco` solo cambia la búsqueda de citas humanas, no la autoría de Git.

## Evaluación final

| Criterio | Resultado |
|---|---|
| DAISY ejecuta sin error | **CORRECTO** |
| Prueba propia | **CORRECTO — 3/3** |
| Detecta su falla sembrada | **CORRECTO** |
| Historial reciente completamente atribuido | **CORRECTO — 0 sin atribución** |
| Coautoría visible y reconocida por Git | **CORRECTO** |
| Código de DAISY rastreado por Git | **PENDIENTE — archivo `??`** |
| Cambios actuales del árbol atribuibles por DAISY | **AÚN NO — no son commits** |

**Veredicto:** DAISY funciona correctamente como auditor de atribución de commits. La marca de coautoría sí aparece en Git. Para que el propio órgano quede versionado y recuperable, Max debe decidir cuándo incorporar `organos/daisy.py` junto con el resto de Endosimbiosis en un commit deliberado; esta revisión no lo hace porque `organos/` es una jaula que solo modifica el humano y el árbol contiene numerosos cambios ajenos a este reporte.
