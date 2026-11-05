param([switch]$Refresh)
$ErrorActionPreference = 'Stop'
# Corte vigente28 Lluvia; el paquete recibido27 se conserva intacto.
& python (Join-Path $PSScriptRoot 'GENERAR_CHATGPT_ACTUAL.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
