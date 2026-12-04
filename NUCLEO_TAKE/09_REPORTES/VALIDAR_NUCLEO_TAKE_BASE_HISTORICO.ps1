$ErrorActionPreference = 'Stop'

$root = $PSScriptRoot
$required = @(
    '00_LEER_PRIMERO_TAKE.md',
    '01_CANON/CANON_Y_CORTAFUEGOS.md',
    '01_CANON/FILTRO_TEMPORAL_Y_DERIVACION.md',
    '02_MUNDO/MOLDAVIA_Y_CERNOVA.md',
    '02_MUNDO/MUNDO_COMPARTIDO_AÑO1.md',
    '02_MUNDO/GASTRONOMIA_E_INGREDIENTES_AÑO1.md',
    '02_MUNDO/FAUNA_MONSTRUOS_Y_RECURSOS_AÑO1.md',
    '02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md',
    '02_MUNDO/VALGRAD_Y_RUTAS_AÑO1.md',
    '03_PERSONAJES/TAKE_GAMER.md',
    '03_PERSONAJES/INDEX.md',
    '03_PERSONAJES/ILINCA_RUSU.md',
    '03_PERSONAJES/ANA.md',
    '03_PERSONAJES/DORU.md',
    '03_PERSONAJES/SOREN_VALEK.md',
    '03_PERSONAJES/RADA_MIRESCU.md',
    '04_SISTEMAS/SISTEMA_THE_GAMER.md',
    '04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md',
    '04_SISTEMAS/JUEGOS_DE_MESA_Y_MACROS.md',
    '04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md',
    '04_SISTEMAS/DOCTRINA_DE_CRECIMIENTO_ORGANICO_TAKE.md',
    '05_CONTINUIDAD/CURRENT_STATE_TAKE.md',
    '05_CONTINUIDAD/CRONOLOGIA_MAESTRA_TAKE_AÑO1.md',
    '05_CONTINUIDAD/RAMAS_Y_CONTRADICCIONES_TAKE_AÑO1.md',
    '05_CONTINUIDAD/LEDGER_ESTADISTICAS_TAKE_AÑO1.md',
    '05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md',
    '05_CONTINUIDAD/INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md',
    '05_CONTINUIDAD/RELACIONES_Y_VIDA_AUTONOMA_TAKE.md',
    '05_CONTINUIDAD/PROTOCOLO_CONVERGENCIA_MAX_TAKE.md',
    '05_CONTINUIDAD/PROTOCOLO_INTEGRACION_DE_SESIONES.md',
    '07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md'
)

$errors = [System.Collections.Generic.List[string]]::new()
foreach ($relative in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $root $relative) -PathType Leaf)) {
        $errors.Add("Falta archivo rector: $relative")
    }
}

$content = ($required | ForEach-Object {
    $path = Join-Path $root $_
    if (Test-Path -LiteralPath $path) { Get-Content -Raw -LiteralPath $path }
}) -join "`n"

foreach ($marker in @(
    'TAKE_GAMER_A1', 'BASE_MUNDIAL_AÑO1', 'FUTURO_NO_DISPONIBLE',
    'EXTENSION_MOLDAVIA', 'DESARROLLO_PARALELO_TAKE',
    'PUNTO_DE_CONVERGENCIA_PENDIENTE', 'TRAYECTORIAS_SEPARADAS',
    '365 días', '4.854 cobres', '740/1100', 'The Gamer',
    '11 de Bruma', 'Las Cuatro Llaves', 'MACRO MESA VIVA',
    'crecer como protagonista completo', 'Cierre del primer mes',
    'Un hecho que solo permanezca en un resumen se considera `NO_PROPAGADO`'
)) {
    if ($content -notmatch [regex]::Escape($marker)) {
        $errors.Add("Falta marcador rector: $marker")
    }
}

if ($errors.Count -gt 0) {
    Write-Output 'NUCLEO TAKE BASE: NO VALIDADO'
    $errors | ForEach-Object { Write-Output "- $_" }
    exit 1
}

Write-Output 'NUCLEO TAKE BASE: VALIDADO'
Write-Output "Archivos rectores comprobados: $($required.Count)"
Write-Output 'Canon, mundo Año 1, crecimiento y convergencia: OK'
