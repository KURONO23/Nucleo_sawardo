$ErrorActionPreference = 'Stop'
# Corte vigente: 28 de Ventisca, Año 1 · 17:54; las fuentes anteriores son históricas.
& python (Join-Path $PSScriptRoot 'VALIDAR_CORTE_ACTUAL.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
