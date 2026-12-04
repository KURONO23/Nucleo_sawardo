$ErrorActionPreference = 'Stop'
# Compatibilidad: el consolidado antiguo de 11 de Bruma ya no es operativo.
# Redirigir siempre al generador único del corte 22 de Floris.
& python (Join-Path $PSScriptRoot 'GENERAR_CHATGPT_ACTUAL.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
exit 0

# Código histórico conservado debajo; no se ejecuta.
$root = $PSScriptRoot
$dest = Join-Path $root 'CHATGPT_CONSOLIDADO_11_BRUMA_A1'
if (Test-Path -LiteralPath $dest) { throw 'El destino ya existe; conservar versión previa.' }
New-Item -ItemType Directory -Path $dest | Out-Null
function Bundle($name, $paths) {
    $parts = foreach ($p in $paths) {
        $body = Get-Content -Raw -LiteralPath (Join-Path $root $p)
        "<!-- Procedencia: $p -->`n$body"
    }
    $parts -join "`n`n---`n`n" | Set-Content -LiteralPath (Join-Path $dest $name) -Encoding utf8
}
Bundle '00_MOTOR_RP_TAKE_CHATGPT.md' @('CHATGPT/00_MOTOR_RP_TAKE_CHATGPT.md')
Bundle '01_PRESENTE_Y_CONTINUIDAD.md' @('05_CONTINUIDAD/CURRENT_STATE_TAKE.md')
Bundle '02_VOZ_PERSONALIDAD_Y_COMPETENCIAS.md' @('CHATGPT/02_VOZ_PERSONALIDAD_Y_COMPETENCIAS.md','03_PERSONAJES/TAKE_GAMER.md')
Bundle '03_THE_GAMER_MECANICAS_E_INTERFAZ.md' @('04_SISTEMAS/SISTEMA_THE_GAMER.md','04_SISTEMAS/JUEGOS_DE_MESA_Y_MACROS.md','04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md','04_SISTEMAS/DOCTRINA_DE_CRECIMIENTO_ORGANICO_TAKE.md')
Bundle '04_MUNDO_ECONOMIA_Y_CORTAFUEGOS.md' @('01_CANON/CANON_Y_CORTAFUEGOS.md','01_CANON/FILTRO_TEMPORAL_Y_DERIVACION.md','02_MUNDO/MUNDO_COMPARTIDO_AÑO1.md','02_MUNDO/MOLDAVIA_Y_CERNOVA.md','02_MUNDO/VALGRAD_Y_RUTAS_AÑO1.md','02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md','02_MUNDO/GASTRONOMIA_E_INGREDIENTES_AÑO1.md','02_MUNDO/FAUNA_MONSTRUOS_Y_RECURSOS_AÑO1.md','05_CONTINUIDAD/PROTOCOLO_CONVERGENCIA_MAX_TAKE.md')
Bundle '05_MEMORIA_CIERRE_Y_VALIDACION.md' @('CHATGPT/05_MEMORIA_CIERRE_Y_VALIDACION.md')
Bundle '06_HISTORIA_Y_CONCILIACION.md' @('05_CONTINUIDAD/CRONOLOGIA_MAESTRA_TAKE_AÑO1.md','05_CONTINUIDAD/RAMAS_Y_CONTRADICCIONES_TAKE_AÑO1.md','05_CONTINUIDAD/LEDGER_ESTADISTICAS_TAKE_AÑO1.md','05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md','05_CONTINUIDAD/INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md')
$people = Get-ChildItem -LiteralPath (Join-Path $root '03_PERSONAJES') -Filter '*.md' | Where-Object { $_.Name -notin @('TAKE_GAMER.md','INDEX.md') } | Sort-Object Name | ForEach-Object { '03_PERSONAJES/' + $_.Name }
Bundle '07_PERSONAJES_Y_RELACIONES.md' (@($people) + @('05_CONTINUIDAD/RELACIONES_Y_VIDA_AUTONOMA_TAKE.md'))
New-Item -ItemType Directory -Path (Join-Path $dest 'FUENTES') | Out-Null
Copy-Item -LiteralPath (Join-Path $root '00_FUENTES/AÑO_1') -Destination (Join-Path $dest 'FUENTES/AÑO_1') -Recurse
Write-Output "Paquete generado: $dest"
