param([switch]$Refresh)
$ErrorActionPreference = 'Stop'
# Corte vigente: 28 de Ventisca, Año 1 · 17:54; transferencia jugable V7.3; las fuentes anteriores son históricas.
& python (Join-Path $PSScriptRoot 'GENERAR_CHATGPT_ACTUAL.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
