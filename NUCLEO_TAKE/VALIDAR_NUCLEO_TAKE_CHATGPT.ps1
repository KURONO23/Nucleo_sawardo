$ErrorActionPreference = 'Stop'
# Corte vigente28 Lluvia; el paquete recibido27 se conserva intacto.
& python (Join-Path $PSScriptRoot 'VALIDAR_CORTE_ACTUAL.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
