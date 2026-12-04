$ErrorActionPreference = 'Stop'

$fuentesRoot = Join-Path $PSScriptRoot '00_FUENTES'
$salidaRoot = Join-Path $fuentesRoot 'AÑO_1'
$fuenteDia1 = Join-Path $fuentesRoot 'Dia 1 de Albor-Año 1.md'
$fuenteAnual = Join-Path $fuentesRoot 'ISEKAI THE GAME AÑO 1.md'

foreach ($ruta in @($fuenteDia1, $fuenteAnual)) {
    if (-not (Test-Path -LiteralPath $ruta -PathType Leaf)) {
        throw "No se encontró la fuente requerida: $ruta"
    }
}

$lineasDia1 = [System.IO.File]::ReadAllLines($fuenteDia1)
$lineasAnual = [System.IO.File]::ReadAllLines($fuenteAnual)

if ($lineasDia1.Length -ne 16389) {
    throw "La fuente del Día 1 cambió: se esperaban 16389 líneas y hay $($lineasDia1.Length). Auditar antes de regenerar."
}

if ($lineasAnual.Length -ne 160834) {
    throw "La fuente anual cambió: se esperaban 160834 líneas y hay $($lineasAnual.Length). Auditar antes de regenerar."
}

$marcadores = @(
    @{ Linea = 63481; Texto = '## Del 29 de Albor al 5 de Bruma' },
    @{ Linea = 68481; Texto = '| **43, día actual** | **13 de Bruma, Año 1** |' },
    @{ Linea = 115734; Texto = '## 1 de Albor, Año 1' },
    @{ Linea = 136588; Texto = '## 1 de Bruma, Año 1' }
)

foreach ($marcador in $marcadores) {
    $real = $lineasAnual[$marcador.Linea - 1]
    if (-not $real.StartsWith($marcador.Texto, [System.StringComparison]::Ordinal)) {
        throw "Frontera inesperada en la línea $($marcador.Linea): '$real'"
    }
}

$hashDia1 = (Get-FileHash -Algorithm SHA256 -LiteralPath $fuenteDia1).Hash
$hashAnual = (Get-FileHash -Algorithm SHA256 -LiteralPath $fuenteAnual).Hash
$utf8 = [System.Text.UTF8Encoding]::new($false)

function Write-Segmento {
    param(
        [Parameter(Mandatory)] [string] $Destino,
        [Parameter(Mandatory)] [string] $Titulo,
        [Parameter(Mandatory)] [string] $FuenteNombre,
        [Parameter(Mandatory)] [string] $FuenteHash,
        [Parameter(Mandatory)] [string] $Mes,
        [Parameter(Mandatory)] [string] $Rama,
        [Parameter(Mandatory)] [string] $Estado,
        [Parameter(Mandatory)] [string] $Nota,
        [Parameter(Mandatory)] [AllowEmptyString()] [AllowEmptyCollection()] [string[]] $Lineas,
        [Parameter(Mandatory)] [int] $Desde,
        [Parameter(Mandatory)] [int] $Hasta
    )

    $directorio = Split-Path -Parent $Destino
    [System.IO.Directory]::CreateDirectory($directorio) | Out-Null

    $cabecera = @(
        "# $Titulo",
        '',
        '> Fuente derivada de consulta. El original permanece intacto y conserva la autoridad de procedencia.',
        '',
        "- Año: 1",
        "- Mes: $Mes",
        "- Rama: $Rama",
        "- Estado: $Estado",
        "- Fuente original: ``$FuenteNombre``",
        "- SHA-256 del original: ``$FuenteHash``",
        "- Rango original: líneas $Desde–$Hasta",
        "- Nota: $Nota",
        '',
        '<!-- INICIO_CONTENIDO_ORIGINAL -->'
    )

    $cuerpo = if ($Desde -eq 1 -and $Hasta -eq $Lineas.Length) {
        $Lineas
    }
    else {
        $Lineas[($Desde - 1)..($Hasta - 1)]
    }

    $salida = [System.Collections.Generic.List[string]]::new()
    $salida.AddRange([string[]]$cabecera)
    $salida.AddRange([string[]]$cuerpo)
    $salida.Add('<!-- FIN_CONTENIDO_ORIGINAL -->')
    [System.IO.File]::WriteAllLines($Destino, $salida, $utf8)
}

$alborDir = Join-Path $salidaRoot '01_ALBOR'
$brumaDir = Join-Path $salidaRoot '02_BRUMA'
$ramasDir = Join-Path $salidaRoot '90_TRANSICIONES_Y_RAMAS'

Write-Segmento `
    -Destino (Join-Path $alborDir '01_DIA_1_Y_ENLACE_DIA_2.md') `
    -Titulo 'Take — Año 1 — Albor — Día 1 y enlace al Día 2' `
    -FuenteNombre 'Dia 1 de Albor-Año 1.md' `
    -FuenteHash $hashDia1 `
    -Mes 'Albor' `
    -Rama 'BASE_INICIAL' `
    -Estado 'FUENTE_HISTORICA_COMPLETA; ECONOMIA_PENDIENTE_DE_RECONCILIACION' `
    -Nota 'Incluye la sesión inicial, metacomentarios y preparación del Día 2. No sumar dos veces acontecimientos repetidos en la fuente anual.' `
    -Lineas $lineasDia1 -Desde 1 -Hasta $lineasDia1.Length

Write-Segmento `
    -Destino (Join-Path $alborDir '02_RAMA_A_ALBOR_HASTA_DIA_28.md') `
    -Titulo 'Take — Año 1 — Albor — Rama A hasta el Día 28' `
    -FuenteNombre 'ISEKAI THE GAME AÑO 1.md' `
    -FuenteHash $hashAnual `
    -Mes 'Albor' `
    -Rama 'A_PRIMER_RECORRIDO' `
    -Estado 'RAMA_HISTORICA_PENDIENTE_DE_RECONCILIACION' `
    -Nota 'Contiene el preámbulo de la exportación y la progresión temprana. Termina antes del bloque mixto 29 de Albor–5 de Bruma.' `
    -Lineas $lineasAnual -Desde 1 -Hasta 63480

Write-Segmento `
    -Destino (Join-Path $ramasDir '01_TRANSICION_RAMA_A_ALBOR_A_BRUMA.md') `
    -Titulo 'Take — Año 1 — Transición problemática de Albor a Bruma — Rama A' `
    -FuenteNombre 'ISEKAI THE GAME AÑO 1.md' `
    -FuenteHash $hashAnual `
    -Mes 'Albor / Bruma' `
    -Rama 'A_TRANSICION_MIXTA' `
    -Estado 'CONFLICTO_CALENDARIO; RAMA_SUPERPUESTA' `
    -Nota 'Incluye 29 de Albor–12 de Bruma y la corrección errónea que trata Albor como un mes de 30 días. El calendario rector conserva 31 días para Albor.' `
    -Lineas $lineasAnual -Desde 63481 -Hasta 68480

Write-Segmento `
    -Destino (Join-Path $brumaDir '01_RAMA_A_BRUMA_DIAS_13_A_31.md') `
    -Titulo 'Take — Año 1 — Bruma — Rama A, días 13 a 31 declarados' `
    -FuenteNombre 'ISEKAI THE GAME AÑO 1.md' `
    -FuenteHash $hashAnual `
    -Mes 'Bruma' `
    -Rama 'A_PRIMER_RECORRIDO' `
    -Estado 'RAMA_HISTORICA_INCOMPATIBLE_CON_CALENDARIO_RECTOR' `
    -Nota 'La fuente llega a declarar 31 de Bruma aunque el calendario rector fija 28 días. Se conserva para auditoría y no gobierna el presente.' `
    -Lineas $lineasAnual -Desde 68481 -Hasta 115733

Write-Segmento `
    -Destino (Join-Path $alborDir '03_RAMA_B_ALBOR_RECONSTRUIDO_Y_CIERRE.md') `
    -Titulo 'Take — Año 1 — Albor — Rama B reconstruida y cierre mensual' `
    -FuenteNombre 'ISEKAI THE GAME AÑO 1.md' `
    -FuenteHash $hashAnual `
    -Mes 'Albor' `
    -Rama 'B_RECONSTRUCCION_POSTERIOR' `
    -Estado 'CIERRE_NARRATIVO_CANDIDATO; MECANICAS_PENDIENTES_DE_RECONCILIACION' `
    -Nota 'Reinicia Albor después de una rama que ya había alcanzado Bruma. Contiene el cierre candidato del 31 de Albor y el punto 22:02.' `
    -Lineas $lineasAnual -Desde 115734 -Hasta 136587

Write-Segmento `
    -Destino (Join-Path $brumaDir '02_RAMA_B_BRUMA_DIAS_1_A_11.md') `
    -Titulo 'Take — Año 1 — Bruma — Rama B, días 1 a 11' `
    -FuenteNombre 'ISEKAI THE GAME AÑO 1.md' `
    -FuenteHash $hashAnual `
    -Mes 'Bruma' `
    -Rama 'B_CONTINUIDAD_CANDIDATA' `
    -Estado 'CONTINUIDAD_CANDIDATA; CORTE_FINAL_PENDIENTE_DE_RECONCILIACION' `
    -Nota 'Termina el 11 de Bruma a las 00:20 durante la mano contra Soren. La EXP 737/1100 frente a 740/1100 permanece abierta.' `
    -Lineas $lineasAnual -Desde 136588 -Hasta $lineasAnual.Length

$indice = @"
# Índice de fuentes mensuales de Take — Año 1

## Autoridad y alcance

Los archivos de esta carpeta son copias derivadas para consulta por mes y rama. Los originales permanecen intactos en ``00_FUENTES/``. Una copia derivada facilita la lectura, pero no convierte automáticamente su contenido en canon.

## Economía de referencia

- 1 cobre = S/ 0,08.
- 100 cobres = 1 plata = S/ 8.
- 10 platas = 1 oro = 1.000 cobres = S/ 80.
- Las fichas de casino se registran separadas del dinero corriente.

## Mapa de archivos

| ID | Mes | Rama | Fuente y líneas | Archivo derivado | Estado |
|---|---|---|---|---|---|
| SRC-A1-001 | Albor | Base inicial | ``Dia 1 de Albor-Año 1.md`` L1–L16389 | ``01_ALBOR/01_DIA_1_Y_ENLACE_DIA_2.md`` | Histórica; economía pendiente |
| SRC-A1-002 | Albor | A | ``ISEKAI THE GAME AÑO 1.md`` L1–L63480 | ``01_ALBOR/02_RAMA_A_ALBOR_HASTA_DIA_28.md`` | Rama histórica |
| SRC-A1-003 | Albor/Bruma | A | ``ISEKAI THE GAME AÑO 1.md`` L63481–L68480 | ``90_TRANSICIONES_Y_RAMAS/01_TRANSICION_RAMA_A_ALBOR_A_BRUMA.md`` | Conflicto de calendario |
| SRC-A1-004 | Bruma | A | ``ISEKAI THE GAME AÑO 1.md`` L68481–L115733 | ``02_BRUMA/01_RAMA_A_BRUMA_DIAS_13_A_31.md`` | Incompatible con calendario rector |
| SRC-A1-005 | Albor | B | ``ISEKAI THE GAME AÑO 1.md`` L115734–L136587 | ``01_ALBOR/03_RAMA_B_ALBOR_RECONSTRUIDO_Y_CIERRE.md`` | Cierre mensual candidato |
| SRC-A1-006 | Bruma | B | ``ISEKAI THE GAME AÑO 1.md`` L136588–L160834 | ``02_BRUMA/02_RAMA_B_BRUMA_DIAS_1_A_11.md`` | Continuidad candidata |

## Cobertura verificable

- La fuente del Día 1 se reproduce completa en ``SRC-A1-001``.
- Las líneas 1–160834 de la fuente anual se reparten una sola vez entre ``SRC-A1-002`` a ``SRC-A1-006``.
- No existen huecos ni solapamientos entre esos cinco tramos.
- SHA-256 de ``Dia 1 de Albor-Año 1.md``: ``$hashDia1``.
- SHA-256 de ``ISEKAI THE GAME AÑO 1.md``: ``$hashAnual``.

## Cómo leerlas

1. Para el inicio de Take, consultar ``SRC-A1-001``.
2. Para estudiar la primera progresión extensa, consultar la Rama A sin asumir que gobierna el presente.
3. Para el cierre candidato de Albor, consultar ``SRC-A1-005``.
4. Para la continuación candidata de Bruma, consultar ``SRC-A1-006``.
5. Ante cualquier discrepancia, regresar al rango y SHA indicados.

## Regla de decisión

- Mensaje explícito del usuario: ``DECISION_USUARIO``.
- Narración posterior coherente: ``CONSECUENCIA_JUGADA``.
- Alternativa o botón sin elección posterior: ``PROPUESTA_NO_ELEGIDA``.
- Panel incompatible con otro estado: ``PENDIENTE_DE_RECONCILIACION``.
- HTML, ``MemoryCite`` y afirmaciones de guardado: artefactos de exportación, no evidencia de persistencia.

## Pendientes rectores

- Resolver la economía contradictoria del Día 1.
- Confirmar qué rama representa la partida vigente.
- Reconciliar nivel, EXP, HP/MP, inventario, misiones y recompensas.
- Mantener el cierre de Albor como provisional hasta concluir la conciliación.
- Mantener el turno de póker del 11 de Bruma sin resultado inventado.
"@

[System.IO.Directory]::CreateDirectory($salidaRoot) | Out-Null
[System.IO.File]::WriteAllText((Join-Path $salidaRoot '00_INDICE_AÑO_1.md'), $indice, $utf8)

Write-Output 'FUENTES TAKE SEPARADAS POR AÑO, MES Y RAMA'
Write-Output "Día 1: $($lineasDia1.Length) líneas"
Write-Output "Fuente anual: $($lineasAnual.Length) líneas distribuidas sin solapamientos"
Write-Output "Salida: $salidaRoot"
