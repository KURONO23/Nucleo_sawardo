$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
python (Join-Path $root 'VALIDAR_CORTE_ACTUAL.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Output 'NUCLEO TAKE: corte 28 de Ventisca validado'
