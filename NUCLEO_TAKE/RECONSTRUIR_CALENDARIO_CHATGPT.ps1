$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$dest = Join-Path $root 'CHATGPT/FUENTES/AÑO_1'
$initialPath = 'E:/descargas/isekai take.md'
$annualPath = 'E:/descargas/ISEKAI THE GAME AÑO 1.md'
$finalPath = 'E:/descargas/ISEKAI THE GAMER -11 de BRUMA AÑO 1.md'
$initial = [IO.File]::ReadAllLines($initialPath)
$annual = [IO.File]::ReadAllLines($annualPath)
$final = [IO.File]::ReadAllLines($finalPath)
if ($annual.Length -ne 160532 -or $final.Length -ne 61753) { throw 'Cambió la fuente: revisar fronteras antes de generar.' }
function Slice([string[]]$lines, [int]$first, [int]$last) {
    return ($lines[($first - 1)..($last - 1)] -join "`n")
}
function SaveMonth([string]$relative, [string]$header, [string[]]$sections) {
    $path = Join-Path $dest $relative
    if (Test-Path -LiteralPath $path) { throw "El destino ya existe: $relative" }
    $dir = Split-Path -Parent $path
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    $body = $header + "`n`n" + ($sections -join "`n`n---`n`n") + "`n"
    [IO.File]::WriteAllText($path, $body, [Text.UTF8Encoding]::new($false))
    Write-Output "$relative : $((Get-Item -LiteralPath $path).Length) bytes"
}
SaveMonth '01_ALBOR/ALBOR_01_A_31_AÑO_1.md' @'
# Albor — días 1 a 31, Año 1

Lectura cronológica continua. La primera transcripción termina el 2 de Albor a las 11:27; la transcripción anual vuelve a describir ese punto como empalme documental. No duplicar acciones ni saldos. Los originales están en E:/descargas y el núcleo principal.

La numeración «Día 29–31» al final de este mes equivale a 29–31 de Albor. El texto de la fuente se conserva literal; este encabezado manda sobre etiquetas contradictorias de la exportación.
'@ @(
    "## Fuente inicial — 1 al 2 de Albor`n`n" + ($initial -join "`n"),
    "## Fuente anual — desde el empalme del 2 hasta el 31 de Albor`n`n" + (Slice $annual 1 64201)
)
SaveMonth '02_BRUMA/BRUMA_01_A_28_AÑO_1.md' @'
# Bruma — días 1 a 28, Año 1

Continuación inmediata de Albor. La fuente llama «Día 32–42 de Albor» a Bruma 1–11. Después ChatGPT asumió erróneamente que Albor tenía 30 días: por eso sus etiquetas «13–29 de Bruma» corresponden a Bruma 12–28. Esta equivalencia es la fecha rectora; las escenas se conservan literales.
'@ @(
    "## Días 1–11 de Bruma — llamados Día 32–42 en la fuente`n`n" + (Slice $annual 64202 68480),
    "## Días 12–28 de Bruma — llamados 13–29 de Bruma en la fuente`n`n" + (Slice $annual 68481 111729)
)
SaveMonth '03_VERDALIA/VERDALIA_01_A_31_AÑO_1.md' @'
# Verdalia — días 1 a 31, Año 1

Continuación inmediata de Bruma. Las etiquetas «30–31 de Bruma» son Verdalia 1–2; el siguiente «1–29 de Albor» es Verdalia 3–31. El estado de Take (nivel 9, 269/600 EXP) continúa en el empalme: no hubo reinicio del personaje. Las escenas se conservan literales y esta equivalencia es la fecha rectora.
'@ @(
    "## Verdalia 1–2 — llamados 30–31 de Bruma`n`n" + (Slice $annual 111730 115733),
    "## Verdalia 3–31 — llamados 1–29 de Albor`n`n" + (Slice $annual 115734 135505)
)
SaveMonth '04_LLUVIA/LLUVIA_01_A_27_AÑO_1.md' @'
# Lluvia — días 1 a 27, Año 1

Continuación inmediata de Verdalia. «30–31 de Albor» equivalen a Lluvia 1–2; «1–11 de Bruma» equivalen a Lluvia 3–13; el chat posterior «11–25 de Bruma» equivale a Lluvia 13–27. El estado de la mano de Soren a las 00:20 del día 13 se repite como empalme, sin duplicar consecuencias. Último corte: 27 de Lluvia, 06:45. Las escenas se conservan literales; esta equivalencia es la fecha rectora.
'@ @(
    "## Lluvia 1–2 — llamados 30–31 de Albor`n`n" + (Slice $annual 135506 136587),
    "## Lluvia 3–13 — llamados 1–11 de Bruma`n`n" + (Slice $annual 136588 160532),
    "## Lluvia 13–27 — llamados 11–25 de Bruma`n`n" + ($final -join "`n")
)
