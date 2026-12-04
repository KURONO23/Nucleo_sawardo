$ErrorActionPreference = 'Stop'
# Comprobaciones estructurales y de corte vigentes en el validador actual.
python (Join-Path $PSScriptRoot 'VALIDAR_CORTE_ACTUAL.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
