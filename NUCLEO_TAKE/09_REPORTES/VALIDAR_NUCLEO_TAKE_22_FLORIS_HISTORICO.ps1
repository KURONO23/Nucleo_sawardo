$ErrorActionPreference = 'Stop'

$root = $PSScriptRoot
$required = @(
    '00_LEER_PRIMERO_TAKE.md',
    '00_FUENTES/AÑO_1/00_INDICE_AÑO_1.md',
    '00_FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_30_AÑO_1.md',
    '00_FUENTES/AÑO_1/05_FLORIS/FLORIS_01_A_22_AÑO_1.md',
    '01_CANON/CANON_Y_CORTAFUEGOS.md',
    '02_MUNDO/MUNDO_COMPARTIDO_AÑO1.md',
    '02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md',
    '03_PERSONAJES/TAKE_GAMER.md',
    '03_PERSONAJES/RADA_MIRESCU.md',
    '03_PERSONAJES/SABINA.md',
    '04_SISTEMAS/SISTEMA_THE_GAMER.md',
    '04_SISTEMAS/MACROS_CANONICOS_TAKE.md',
    '04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md',
    '05_CONTINUIDAD/CURRENT_STATE_TAKE.md',
    '05_CONTINUIDAD/CONCILIACION_22_FLORIS_A1.md',
    '07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md',
    'CHATGPT/LEEME.md',
    'CHATGPT_FINAL_A1_22_FLORIS/LEEME.md'
)

$errors = [System.Collections.Generic.List[string]]::new()

foreach ($relative in $required) {
    $path = Join-Path $root $relative
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        $errors.Add("Falta archivo requerido: $relative")
    }
}

$statePath = Join-Path $root '05_CONTINUIDAD/CURRENT_STATE_TAKE.md'
if (Test-Path -LiteralPath $statePath) {
    $state = Get-Content -Raw -LiteralPath $statePath
    foreach ($marker in @('22 de Floris, Año 1, 22:15', 'Nivel 25', '385 / 2.900', '350/361', '202/255', '5.334', 'Gamer''s Growth', '2/5')) {
        if ($state -notmatch [regex]::Escape($marker)) { $errors.Add("Estado rector sin marcador: $marker") }
    }
}

$operational = @(
    '01_CANON/CANON_Y_CORTAFUEGOS.md',
    '02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md',
    '04_SISTEMAS/SISTEMA_THE_GAMER.md',
    '04_SISTEMAS/MACROS_CANONICOS_TAKE.md',
    '07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md',
    'CHATGPT/00_MOTOR_RP_TAKE_CHATGPT.md',
    'CHATGPT/03_THE_GAMER_MECANICAS_E_INTERFAZ.md',
    'CHATGPT/04_MUNDO_ECONOMIA_Y_CORTAFUEGOS.md',
    'CHATGPT/09_CONCILIACION_MACROS_ORIGINALES.md',
    'CHATGPT_FINAL_A1_22_FLORIS/00_MOTOR_RP_TAKE_CHATGPT.md',
    'CHATGPT_FINAL_A1_22_FLORIS/03_THE_GAMER_MECANICAS_E_INTERFAZ.md',
    'CHATGPT_FINAL_A1_22_FLORIS/04_MUNDO_ECONOMIA_Y_CORTAFUEGOS.md',
    'CHATGPT_FINAL_A1_22_FLORIS/09_CONCILIACION_MACROS_ORIGINALES.md'
)
$stale = @('Lluvia 1–28 jugado', 'INVENTORY II · 11/100 PI', 'INVENTORY II: 11/100 PI', '11 de Bruma, 00:20, Las Cuatro Llaves', 'Corte rector: 28 de Lluvia, 22:35, Vălgrad')
foreach ($relative in $operational) {
    $path = Join-Path $root $relative
    if (Test-Path -LiteralPath $path -PathType Leaf) {
        $content = Get-Content -Raw -LiteralPath $path
        foreach ($bad in $stale) {
            if ($content.Contains($bad)) { $errors.Add("Marcador operativo obsoleto en ${relative}: $bad") }
        }
    }
}

foreach ($dest in @('CHATGPT', 'CHATGPT_FINAL_A1_22_FLORIS')) {
    $dir = Join-Path $root $dest
    if (Test-Path -LiteralPath $dir -PathType Container) {
        $modules = @(Get-ChildItem -LiteralPath $dir -Filter '*.md' -File | Where-Object { $_.Name -match '^\d{2}_' } | Select-Object -ExpandProperty Name)
        foreach ($n in 0..9) {
            $prefix = '{0:D2}_' -f $n
            if (-not ($modules -match "^$([regex]::Escape($prefix))")) { $errors.Add("Falta módulo $prefix en $dest") }
        }
    }
}

$portableFiles = Get-ChildItem -LiteralPath $root -Recurse -File -Filter '*.md'

if ($errors.Count -gt 0) {
    Write-Output 'NUCLEO TAKE: NO VALIDADO'
    $errors | ForEach-Object { Write-Output "- $_" }
    exit 1
}

Write-Output 'NUCLEO TAKE: VALIDADO'
Write-Output "Archivos Markdown comprobados: $($portableFiles.Count)"
Write-Output 'Fuentes mensuales, núcleo principal y paquetes ChatGPT: OK'
