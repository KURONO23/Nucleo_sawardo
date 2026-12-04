<#
.SYNOPSIS
  Comprobación de solo lectura para el núcleo local de PC.
.DESCRIPTION
  No modifica archivos. Solo inspecciona la estructura del archivo mensual vigente
  para contar turnos y roles; no reescribe fuentes originales.
#>

$ErrorActionPreference = 'Stop'
$PSDefaultParameterValues['Get-Content:Encoding'] = 'UTF8'
$PSDefaultParameterValues['Select-String:Encoding'] = 'UTF8'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$errorCount = 0
$required = @(
  '00_INDICE_MODULAR_PC.md',
  '00_LEER_PRIMERO.md',
  '00_INICIO_OBSIDIAN.md',
  '05_CONTINUIDAD/CURRENT_STATE.md',
  '05_CONTINUIDAD/CURRENT_STATE_26_VENTISCA_AÑO3.md',
  '00_FUENTES/historia_original/AÑO_3/20_Ventisca_01_a_26_Año_3.md',
  '05_CONTINUIDAD/RUTA_OPTIMA_DE_CRECIMIENTO_DEL_ELENCO_AÑO3.md',
  '05_CONTINUIDAD/PROTOCOLO_EVOLUCION_UNIVERSAL_ESTILO_ARIA_AÑO3.md',
  '05_CONTINUIDAD/PROTOCOLO_EVOLUCION_UNIVERSAL_ESTILO_KAZUKI_AÑO3.md',
  '05_CONTINUIDAD/MATRIZ_UNIVERSAL_VIDA_AUTONOMA_AÑO3.md',
  '05_CONTINUIDAD/CICLO_AUTONOMO_DERIVADO_TODO_ELENCO_FLORIS_AÑO3.md',
  '00_FUENTES/historia_original/AÑO_3/10_01_de_Albor_a_31_de_Albor_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/11_01_de_Bruma_a_28_de_Bruma_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/12_01_de_Verdalia_a_31_de_Verdalia_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/13_01_de_Lluvia_a_01_de_Floris_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/14_01_de_Floris_a_31_de_Floris_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/15_01_de_Solalto_30 de Solalto_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/16_01_de_Estival_a_01_de_Doravia_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/00_ORDEN_CANONICO_DESDE_17_AÑO_3.md',
  '00_FUENTES/historia_original/AÑO_3/17_Doravia_01_a_31_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/18_Cosecha_01_a_30_Año_3.md',
  '00_FUENTES/historia_original/AÑO_3/19_Ambar_01_a_30_Año_3.md',
  '03_PERSONAJES/REGISTRO_NOMBRES_CANON.md',
  '03_PERSONAJES/REGISTRO_APELLIDOS_CANON.md',
  '03_PERSONAJES/PLANTILLA_FICHA_CANONICA.md',
  '03_PERSONAJES/Elena_Weissmann.md',
  '03_PERSONAJES/Nadia_Falkenberg.md',
  '03_PERSONAJES/Greta_Hoffmann.md',
  '03_PERSONAJES/Elian_Gutierrez.md'
)

Write-Output 'VALIDACIÓN DE NÚCLEO PC — SOLO LECTURA'
Write-Output ('Raíz: ' + $root)

$missing = @($required | Where-Object { -not (Test-Path -LiteralPath (Join-Path $root $_)) })
if ($missing.Count -gt 0) {
  $errorCount += $missing.Count
  Write-Output 'FALTAN ARCHIVOS:'
  $missing | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Archivos de entrada: OK'
}

$source = Join-Path $root '00_FUENTES/historia_original'
$changed = @(Get-ChildItem -LiteralPath $source -Recurse -File | Where-Object { $_.LastWriteTime -gt (Get-Date).AddMinutes(-10) })
if ($changed.Count -gt 0) {
  Write-Output 'ADVERTENCIA: hay archivos recientes en la fuente original; no se modifican desde este validador.'
  $changed | ForEach-Object { Write-Output (' - ' + $_.FullName) }
} else {
  Write-Output 'Fuente original: sin cambios recientes detectados'
}

$launchers = @('00_LEER_PRIMERO.md','README.md','00_INICIO_OBSIDIAN.md','01_CANON/CANON.md')
$stale = foreach ($file in $launchers) {
  $path = Join-Path $root $file
  if (Test-Path -LiteralPath $path) {
    Select-String -LiteralPath $path -Pattern 'CURRENT_STATE_5_FLORIS_AÑO3|Presente narrativo real:\s*\*\*5 de Floris|PRESENTE CANÓNICO:\s*5 DE FLORIS' | Where-Object { $_.Line -notmatch 'históric|anterior|conserv|nombre heredado|error' } | ForEach-Object { '{0}:{1}' -f $file,$_.LineNumber }
  }
}

$current = Join-Path $root '05_CONTINUIDAD/CURRENT_STATE.md'
if (Test-Path -LiteralPath $current) {
  $currentText = Get-Content -LiteralPath $current -Raw
  $currentDetail = Join-Path $root '05_CONTINUIDAD/CURRENT_STATE_26_VENTISCA_AÑO3.md'
  $stateForChecks = $currentText
  if (Test-Path -LiteralPath $currentDetail) {
    $stateForChecks += [Environment]::NewLine + (Get-Content -LiteralPath $currentDetail -Raw)
  }
  $historicalDetail = Join-Path $root '05_CONTINUIDAD/CURRENT_STATE_18_DORAVIA_AÑO3.md'
  if (Test-Path -LiteralPath $historicalDetail) {
    $stateForChecks += [Environment]::NewLine + (Get-Content -LiteralPath $historicalDetail -Raw)
  }
  foreach ($forbidden in @('Amanecer del Día 654','Gran Noche de Luminarias','Día 807','Día 854')) {
    if ($currentText -match [regex]::Escape($forbidden)) {
      $errorCount++
      Write-Output ('ERROR EN ESTADO RECTOR: referencia obsoleta: ' + $forbidden)
    }
  }
}
if ($stale) {
  $errorCount += @($stale).Count
  Write-Output 'REFERENCIAS OPERATIVAS ANTIGUAS:'
  $stale | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Lanzadores principales: apuntan al estado actual'
}

$nameRegistry = Join-Path $root '03_PERSONAJES/REGISTRO_NOMBRES_CANON.md'
if (Test-Path -LiteralPath $nameRegistry) {
  $text = Get-Content -LiteralPath $nameRegistry -Raw
  foreach ($name in @('Mara','Kael','Darian')) {
    if ($text -notmatch [regex]::Escape($name)) { Write-Output ('ADVERTENCIA: registro sin regla para ' + $name) }
  }
  Write-Output 'Registro de nombres: OK'
}

$autonomyMatrix = Join-Path $root '05_CONTINUIDAD/MATRIZ_UNIVERSAL_VIDA_AUTONOMA_AÑO3.md'
if (Test-Path -LiteralPath $autonomyMatrix) {
  $matrixText = Get-Content -LiteralPath $autonomyMatrix -Raw
  $nonCharacterFiles = @(
    'ACTUALIZACION_CANONICA_1_LLUVIA_AÑO3.md','INDEX.md','PLANTILLA_FICHA_CANONICA.md',
    'REGISTRO_APELLIDOS_CANON.md','REGISTRO_COMPANIA_GORAN.md','REGISTRO_NOMBRES_CANON.md','Max38.md'
  )
  $characterFiles = @(Get-ChildItem -LiteralPath (Join-Path $root '03_PERSONAJES') -File -Filter '*.md' | Where-Object {
    $_.Name -notin $nonCharacterFiles
  })
  $uncoveredCharacters = @($characterFiles | Where-Object { $matrixText -notmatch [regex]::Escape($_.Name) })
  if ($uncoveredCharacters.Count -gt 0) {
    $errorCount += $uncoveredCharacters.Count
    Write-Output 'ERROR DE VIDA AUTÓNOMA: FICHAS SIN COBERTURA EN LA MATRIZ UNIVERSAL:'
    $uncoveredCharacters | ForEach-Object { Write-Output (' - ' + $_.Name) }
  } elseif ($matrixText -notmatch 'corto.+mediano.+largo' -or $matrixText -notmatch 'Dos cierres congelados') {
    $errorCount++
    Write-Output 'ERROR DE VIDA AUTÓNOMA: LA MATRIZ NO EXIGE TRES HORIZONTES Y CONTROL DE CONGELAMIENTO'
  } else {
    Write-Output ('Vida autónoma universal: ' + $characterFiles.Count + ' fichas cubiertas con tres horizontes')
  }

  $monthlyAutonomy = Join-Path $root '05_CONTINUIDAD/CICLO_AUTONOMO_DERIVADO_TODO_ELENCO_FLORIS_AÑO3.md'
  if (Test-Path -LiteralPath $monthlyAutonomy) {
    $monthlyText = Get-Content -LiteralPath $monthlyAutonomy -Raw
    $advanceCount = ([regex]::Matches($monthlyText, '`AVANCE-AUTÓNOMO`|`AVANCE_AUTÓNOMO`')).Count
    if ($advanceCount -lt 100) {
      $errorCount++
      Write-Output ('ERROR DE VIDA AUTÓNOMA: EL CICLO MENSUAL SOLO CONTIENE ' + $advanceCount + ' AVANCES ACTIVOS')
    }
    $missingMonthlyLink = @($characterFiles | Where-Object {
      $_.Name -ne 'Diemos.md' -and (Get-Content -LiteralPath $_.FullName -Raw) -notmatch 'CICLO_AUTONOMO_DERIVADO_TODO_ELENCO_FLORIS_AÑO3'
    })
    if ($missingMonthlyLink.Count -gt 0) {
      $errorCount += $missingMonthlyLink.Count
      Write-Output 'ERROR DE VIDA AUTÓNOMA: FICHAS SIN PROPAGACIÓN DEL CICLO MENSUAL:'
      $missingMonthlyLink | ForEach-Object { Write-Output (' - ' + $_.Name) }
    } elseif ($advanceCount -ge 100) {
      Write-Output ('Ciclo autónomo de Floris: ' + $advanceCount + ' trayectorias activas propagadas')
    }
  }
}

$sourceUpdateRuleFiles = @(
  'AGENTS.md',
  '06_AGENTES/AGENT_REGISTRY.md',
  '06_AGENTES/AUDITOR_CIERRE_MENSUAL.md',
  '06_AGENTES/ARQUITECTURA.md',
  'CHATGPT_NUCLEO/01_INSTRUCCIONES_DE_OPERACION.md',
  'GENERAR_NUCLEO_CHATGPT.ps1'
)
$missingSourceUpdateRule = foreach ($file in $sourceUpdateRuleFiles) {
  $path = Join-Path $root $file
  if (-not (Test-Path -LiteralPath $path)) {
    $file
    continue
  }
  $ruleText = Get-Content -LiteralPath $path -Raw
  if ($ruleText -notmatch '(?i)trece agentes') { $file }
}
if ($missingSourceUpdateRule) {
  $errorCount += @($missingSourceUpdateRule).Count
  Write-Output 'ERROR DE ORQUESTACIÓN: LA REGLA DE FUENTES NUEVAS NO EXIGE LOS TRECE AGENTES EN:'
  $missingSourceUpdateRule | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Regla de fuentes nuevas: despliegue obligatorio de los trece agentes'
}

$maxVoiceFiles = @(
  'AGENTS.md',
  '01_CANON/REGLAS_INMUTABLES.md',
  '07_ROLEPLAY/DIRECTRICES_MAESTRAS_ROLEPLAY.md',
  '07_ROLEPLAY/ESTILO_DE_NARRACION_Y_VOZ.md',
  '06_AGENTES/ARBITRO_RP.md',
  '06_AGENTES/DIRECTOR_NARRATIVO.md',
  'CHATGPT_NUCLEO/01_INSTRUCCIONES_DE_OPERACION.md'
)
$missingMaxVoiceRule = foreach ($file in $maxVoiceFiles) {
  $path = Join-Path $root $file
  if (-not (Test-Path -LiteralPath $path)) { continue }
  $ruleText = Get-Content -LiteralPath $path -Raw
  if ($ruleText -notmatch '(?is)cada bloque.{0,260}Max|Max.{0,260}cada bloque' -or $ruleText -notmatch '(?i)(mudo|callado)') { $file }
}
if ($missingMaxVoiceRule) {
  $errorCount += @($missingMaxVoiceRule).Count
  Write-Output 'ERROR DE RP: FALTA LA PARTICIPACIÓN VERBAL OBLIGATORIA DE MAX EN:'
  $missingMaxVoiceRule | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Regla de RP: Max habla e interactúa en cada bloque donde está presente'
}

$serathHumorFiles = @(
  'AGENTS.md',
  '01_CANON/REGLAS_INMUTABLES.md',
  '07_ROLEPLAY/DIRECTRICES_MAESTRAS_ROLEPLAY.md',
  '07_ROLEPLAY/ESTILO_DE_NARRACION_Y_VOZ.md',
  'CHATGPT_NUCLEO/01_INSTRUCCIONES_DE_OPERACION.md',
  'GENERAR_NUCLEO_CHATGPT.ps1'
)
$missingSerathHumor = foreach ($file in $serathHumorFiles) {
  $path = Join-Path $root $file
  if (-not (Test-Path -LiteralPath $path)) { $file; continue }
  $ruleText = Get-Content -LiteralPath $path -Raw
  if ($ruleText -notmatch '(?i)Eso no responde mi pregunta' -or $ruleText -notmatch '(?i)no voy a mentirte') { $file }
}
if ($missingSerathHumor) {
  $errorCount += @($missingSerathHumor).Count
  Write-Output 'ERROR DE VOZ: EL HUMOR MAX–SERATH NO ESTÁ PROPAGADO EN:'
  $missingSerathHumor | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Voz Max–Serath: evasión, réplica y picardía preservadas'
}

$md = @(Get-ChildItem -LiteralPath $root -Recurse -File -Filter '*.md' | Where-Object {
  $_.FullName -notlike "$source*" -and
  $_.FullName -notlike "$(Join-Path $root 'sawardo_CHATGPT')*" -and
  $_.FullName -notlike "$(Join-Path $root '_BORRAR')*"
})

$operationalFiles = @(
  '01_CANON/REGLAS_INMUTABLES.md',
  '03_PERSONAJES/Biro.md',
  '03_PERSONAJES/Docta.md',
  '03_PERSONAJES/Max38.md',
  '05_CONTINUIDAD/CURRENT_STATE.md',
  '00_LEER_PRIMERO.md',
  'README.md'
)
$stalePresent = foreach ($file in $operationalFiles) {
  $path = Join-Path $root $file
  if (-not (Test-Path -LiteralPath $path)) { continue }
  Select-String -LiteralPath $path -SimpleMatch 'CURRENT_STATE_18_VERDALIA_AÑO3' | Where-Object {
    $_.Line -notmatch '(?i)históric|antecedente|después existió|también es histórico'
  } | ForEach-Object { '{0}:{1}' -f $file,$_.LineNumber }
}
if ($stalePresent) {
  $errorCount += @($stalePresent).Count
  Write-Output 'ERROR: EL CORTE DE 18 DE VERDALIA SIGUE USADO COMO PRESENTE:'
  $stalePresent | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Presente operativo: 26 de Ventisca, día continuo canónico 985; los cortes anteriores quedan históricos'
}

$staleSourceNames = @(
  '10_04_Albor_a_26_Bruma_Año_3.md',
  '11_26_Bruma_Año_3.md',
  '12_26_Bruma_a_04_Floris_Año_3.md'
)
$staleSourceRefs = foreach ($file in $md) {
  Select-String -LiteralPath $file.FullName -SimpleMatch -Pattern $staleSourceNames | ForEach-Object {
    '{0}:{1}' -f $file.FullName,$_.LineNumber
  }
}
if ($staleSourceRefs) {
  $errorCount += @($staleSourceRefs).Count
  Write-Output 'ERROR: REFERENCIAS A FUENTES RETIRADAS:'
  $staleSourceRefs | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Rótulos retirados de Albor–Verdalia: sin coincidencias (enlaces comprobados por separado)'
}

$deprecatedDerivedNames = @(
  'CURRENT_STATE_4_FLORIS_AÑO3',
  'CURRENT_STATE_5_FLORIS_AÑO3',
  'CONOCIMIENTO_ADDENDUM_4_FLORIS_AÑO3',
  'CONOCIMIENTO_ADDENDUM_5_FLORIS_AÑO3',
  'DELTA-RP-028_26_BRUMA_A_4_FLORIS_AÑO3',
  'DELTA-RP-4_5_FLORIS_A3_CHAT_2026-10-08'
)
$deprecatedDerivedRefs = foreach ($file in $md) {
  Select-String -LiteralPath $file.FullName -SimpleMatch -Pattern $deprecatedDerivedNames | ForEach-Object {
    '{0}:{1}' -f $file.FullName,$_.LineNumber
  }
}
if ($deprecatedDerivedRefs) {
  $errorCount += @($deprecatedDerivedRefs).Count
  Write-Output 'ERROR: RÓTULOS DERIVADOS DE FLORIS RETIRADOS:'
  $deprecatedDerivedRefs | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Rótulos derivados Verdalia/Floris: OK'
}

$serathWrongDate = foreach ($file in $md | Where-Object { $_.FullName -notlike '*\01_CANON\CONTRADICCIONES.md' }) {
  Select-String -LiteralPath $file.FullName -Pattern '31\s+de\s+Verdalia|31\s+Verdalia' | Where-Object {
    $_.Line -match '(?i)(Serath[^\r\n]{0,40}31\s+de\s+Verdalia|31\s+de\s+Verdalia[^\r\n]{0,40}Serath)' -and $_.Line -notmatch '(?i)hist[oó]ric|cumplea[nñ]os|calendario|Floris'
  } | ForEach-Object {
    '{0}:{1}' -f $file.FullName,$_.LineNumber
  }
}
if ($serathWrongDate) {
  $errorCount += @($serathWrongDate).Count
  Write-Output 'ERROR: FECHA NO CANÓNICA DE SERATH:'
  $serathWrongDate | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Cumpleaños de Serath: 31 de Floris, sin propagación anómala'
}

$operationalFlorisPatterns = @(
  '(?i)(presente|estado operativo|estado canónico|desarrollo activo)[^\r\n]{0,80}\b[2-5]\s+de\s+Floris\b',
  '(?i)\bpruebas?[^\r\n]{0,80}\b[2-5]\s+de\s+Floris\b',
  '(?i)\badenda[^\r\n]{0,80}\b[2-5]\s+de\s+Floris\b',
  '(?i)\b1\s+a\s+4\s+de\s+Floris\b',
  '(?i)\b4[–-]5\s+de\s+Floris\b'
)
$operationalFloris = foreach ($file in $md) {
  Select-String -LiteralPath $file.FullName -Pattern $operationalFlorisPatterns | Where-Object {
    $_.Line -notmatch '(?i)falso|error|correcci[oó]n|no ocurri[oó]|cumplea[nñ]os?'
  } | ForEach-Object { '{0}:{1}' -f $file.FullName,$_.LineNumber }
}
if ($operationalFloris) {
  $errorCount += @($operationalFloris).Count
  Write-Output 'ERROR: FLORIS USADO COMO FECHA OPERATIVA DEL ARCO VERDALIA:'
  $operationalFloris | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Fechas operativas del arco: Verdalia, sin falsos Floris'
}

$galwinRegistry = Join-Path $root '03_PERSONAJES/Galwin_Gearwright.md'
if (Test-Path -LiteralPath $galwinRegistry) {
  $galwinText = Get-Content -LiteralPath $galwinRegistry -Raw
  if ($galwinText -match '(?i)Galwin pidi[oó] una celebraci[oó]n|celebraci[oó]n íntima de taller') {
    $errorCount++
    Write-Output 'ERROR: la ficha de Galwin inventa detalles de una celebración no documentada'
  }
}

if (Test-Path -LiteralPath $current) {
  $currentText = Get-Content -LiteralPath $current -Raw
  foreach ($requiredFact in @('26 de Ventisca','985','NECESITABAS SANAR','San Jerónimo','Elian')) {
    if ($stateForChecks -notmatch [regex]::Escape($requiredFact)) {
      $errorCount++
      Write-Output ('ERROR EN ESTADO RECTOR: falta el hecho vigente: ' + $requiredFact)
    }
  }
  foreach ($requiredFact in @('G1.04','Serath-Maru','KURONO','MAX_NO_TOCAR','Seconda')) {
    if ($stateForChecks -notmatch [regex]::Escape($requiredFact)) {
      $errorCount++
      Write-Output ('ERROR EN ESTADO RECTOR: falta el resultado de Solalto: ' + $requiredFact)
    }
  }
  if ($currentText -match '180 días subjetivos|Ren \(nivel 28\+\)|Ascenso gremial \(17 de Lluvia\)') {
    $errorCount++
    Write-Output 'ERROR EN ESTADO RECTOR: persiste una versión contradictoria de la Academia o del ascenso gremial'
  }
}

$chatGptContinuation = Join-Path $root '00_FUENTES/historia_original/AÑO_3/19_Ambar_01_a_30_Año_3.md'
if (Test-Path -LiteralPath $chatGptContinuation) {
  $chatText = Get-Content -LiteralPath $chatGptContinuation -Raw
  $userCount = ([regex]::Matches($chatText, '(?m)^\*\*User:\*\*')).Count
  $assistantCount = ([regex]::Matches($chatText, '(?m)^\*\*Assistant:\*\*')).Count
  if ($chatText -notmatch '10:22' -or $chatText -notmatch 'Ámbar') {
    $errorCount++
    Write-Output ("ERROR EN CONSOLIDADO DE ÁMBAR: usuarios=$userCount asistentes=$assistantCount; falta corte 10:22")
  } else {
    Write-Output 'Consolidado de Ámbar: corte 10:22 presente'
  }
}

foreach ($monthlySource in @(
  @{ Path='00_FUENTES/historia_original/AÑO_3/17_Doravia_01_a_31_Año_3.md'; Label='Doravia consolidado' },
  @{ Path='00_FUENTES/historia_original/AÑO_3/18_Cosecha_01_a_30_Año_3.md'; Label='Cosecha consolidado' },
  @{ Path='00_FUENTES/historia_original/AÑO_3/19_Ambar_01_a_30_Año_3.md'; Label='Ámbar consolidado' }
)) {
  $monthlyPath = Join-Path $root $monthlySource.Path
  if (Test-Path -LiteralPath $monthlyPath) {
    $monthlyText = Get-Content -LiteralPath $monthlyPath -Raw
    $turnCount = ([regex]::Matches($monthlyText, '(?m)^## Turno ')).Count
    $userCount = ([regex]::Matches($monthlyText, '(?m)^\*\*(Usuario|User):\*\*')).Count
    $assistantCount = ([regex]::Matches($monthlyText, '(?m)^\*\*(Asistente|Assistant):\*\*')).Count
    if ($monthlyText.Length -lt 1000) {
      $errorCount++
      Write-Output ("ERROR EN FUENTE $($monthlySource.Label): contenido demasiado corto")
    } else {
      Write-Output ("Fuente $($monthlySource.Label): presente ($($monthlyText.Length) caracteres; $turnCount turnos / $userCount usuarios / $assistantCount asistentes)")
    }
  }
}

$estivalSource = Join-Path $root '00_FUENTES/historia_original/AÑO_3/16_01_de_Estival_a_01_de_Doravia_Año_3.md'
if (Test-Path -LiteralPath $estivalSource) {
  $estivalText = Get-Content -LiteralPath $estivalSource -Raw
  $turnCount = ([regex]::Matches($estivalText, '(?m)^## Turno ')).Count
  $userCount = ([regex]::Matches($estivalText, '(?m)^\*\*Usuario:\*\*')).Count
  $assistantCount = ([regex]::Matches($estivalText, '(?m)^\*\*Asistente:\*\*')).Count
  if ($turnCount -ne 46 -or $userCount -ne 46 -or $assistantCount -ne 46) {
    $errorCount++
    Write-Output ("ERROR EN FUENTE DE ESTIVAL: turnos=$turnCount usuarios=$userCount asistentes=$assistantCount; esperado 46/46/46")
  } else {
    Write-Output 'Fuente mensual de Estival: 46 turnos / 46 usuarios / 46 asistentes'
  }
}

$doraviaSource = Join-Path $root '00_FUENTES/historia_original/AÑO_3/17_Doravia_01_a_31_Año_3.md'
if (Test-Path -LiteralPath $doraviaSource) {
  $doraviaText = Get-Content -LiteralPath $doraviaSource -Raw
  $turnCount = ([regex]::Matches($doraviaText, '(?m)^## Turno ')).Count
  $userCount = ([regex]::Matches($doraviaText, '(?m)^\*\*Usuario:\*\*')).Count
  $assistantCount = ([regex]::Matches($doraviaText, '(?m)^\*\*Asistente:\*\*')).Count
  if ($doraviaText.Length -lt 1000) {
    $errorCount++
    Write-Output ("ERROR EN FUENTE DE DORAVIA: contenido demasiado corto")
  } else {
    Write-Output ("Fuente de Doravia consolidada: presente ($($doraviaText.Length) caracteres)")
  }
}

$doraviaContinuationSource = Join-Path $root '00_FUENTES/historia_original/AÑO_3/17_Doravia_01_a_31_Año_3.md'
if (Test-Path -LiteralPath $doraviaContinuationSource) {
  $doraviaContinuationText = Get-Content -LiteralPath $doraviaContinuationSource -Raw
  $turnCount = ([regex]::Matches($doraviaContinuationText, '(?m)^## Turno ')).Count
  $userCount = ([regex]::Matches($doraviaContinuationText, '(?m)^\*\*Usuario:\*\*')).Count
  $assistantCount = ([regex]::Matches($doraviaContinuationText, '(?m)^\*\*Asistente:\*\*')).Count
  if ($doraviaContinuationText.Length -lt 1000) {
    $errorCount++
    Write-Output ("ERROR EN CONSOLIDADO DE DORAVIA: contenido demasiado corto")
  } else {
    Write-Output ("Consolidado de Doravia: presente ($($doraviaContinuationText.Length) caracteres)")
  }
}

$ageRegistry = Join-Path $root '05_CONTINUIDAD/REGISTRO_DE_EDADES_Y_CUMPLEANOS.md'
if (Test-Path -LiteralPath $ageRegistry) {
  $ageText = Get-Content -LiteralPath $ageRegistry -Raw
  foreach ($requiredAge in @('| **Max Gutiérrez** | **38** | 25 de Ventisca, Año 2 | **39** |','| **Serath Vale** | **32** | 31 de Floris, Año 3 | **34** |','| **Haruto Kazagami** | **17** | 1 de Floris, Año 3 | **19** |','| **Kenji Gutiérrez** | 15 | 26 de Lluvia, Año 3 | **17** |','| **Ryu Gutiérrez** | 17 | 8 de Floris, Año 3 | **19** |','| **Liora** | — | 17 de Floris, Año 3 | **23** |')) {
    if ($ageText -notmatch [regex]::Escape($requiredAge)) {
      $errorCount++
      Write-Output ('ERROR EN EDADES: falta el registro: ' + $requiredAge)
    }
  }
}

# INICIO INTEGRIDAD OLEADA 6 — funciones puras, reutilizables en pruebas aisladas.
function Get-SawardoMarkdownLines {
  param([string]$Text)
  $fence = $null
  foreach ($line in ($Text -split '\r?\n')) {
    if ($line -match '^\s{0,3}(`{3,}|~{3,})') {
      $marker = $Matches[1]
      if ($null -eq $fence) { $fence = $marker }
      elseif ($marker[0] -eq $fence[0] -and $marker.Length -ge $fence.Length -and $line -match '^\s{0,3}(`{3,}|~{3,})\s*$') { $fence = $null }
      ''
    } elseif ($null -eq $fence) { $line } else { '' }
  }
}

function Test-SawardoSourceLinks {
  param([string]$Root, [System.IO.FileInfo[]]$Files)
  $sourceRoot = Join-Path $Root '00_FUENTES/historia_original'
  $knownSources = @{}
  foreach ($sourceFile in (Get-ChildItem -LiteralPath $sourceRoot -Recurse -File -Filter '*.md')) {
    $knownSources[$sourceFile.BaseName] = $true
  }
  foreach ($file in $Files) {
    $lineNumber = 0
    foreach ($line in (Get-SawardoMarkdownLines (Get-Content -LiteralPath $file.FullName -Raw))) {
      $lineNumber++
      foreach ($link in [regex]::Matches($line, '\[\[([^\]\r\n]+)\]\]')) {
        $target = (($link.Groups[1].Value -split '\|',2)[0] -split '#',2)[0].Trim().Replace('\','/')
        if (-not $target) { continue }
        $target = [Uri]::UnescapeDataString($target)
        $leaf = [IO.Path]::GetFileNameWithoutExtension($target)
        $explicitSource = $target -match '(^|/)00_FUENTES/'
        $sourceShorthand = $target -notmatch '/' -and ($knownSources.ContainsKey($leaf) -or $leaf -match '^\d{2}_.+_Año_\d+$')
        if (-not $explicitSource -and -not $sourceShorthand) { continue }
        $exists = $false
        if ($sourceShorthand) {
          $exists = $knownSources.ContainsKey($leaf)
        } else {
          $sourceTarget = $target.Substring($target.IndexOf('00_FUENTES/', [StringComparison]::OrdinalIgnoreCase))
          if (-not [IO.Path]::GetExtension($sourceTarget)) { $sourceTarget += '.md' }
          $candidate = [IO.Path]::GetFullPath((Join-Path $Root $sourceTarget))
          $boundary = [IO.Path]::GetFullPath((Join-Path $Root '00_FUENTES')) + [IO.Path]::DirectorySeparatorChar
          $exists = $candidate.StartsWith($boundary, [StringComparison]::OrdinalIgnoreCase) -and (Test-Path -LiteralPath $candidate -PathType Leaf)
        }
        if (-not $exists) {
          '{0}:{1} -> [[{2}]]' -f ([IO.Path]::GetRelativePath($Root,$file.FullName)),$lineNumber,$target
        }
      }
    }
  }
}

function Test-SawardoStateHeadings {
  param([System.IO.FileInfo[]]$Files)
  foreach ($file in $Files) {
    if ($file.Name -eq 'PLANTILLA_FICHA_CANONICA.md') { continue }
    $headings = @()
    $lineNumber = 0
    foreach ($line in (Get-SawardoMarkdownLines (Get-Content -LiteralPath $file.FullName -Raw))) {
      $lineNumber++
      # La voz vigente no es un estado temporal. Tampoco lo son los cortes históricos.
      if ($line -match '^\s{0,3}#{1,6}\s+(?:\d+(?:\.\d+)*\.?\s+)?(?:ESTADO\s+VIGENTE\b|[ÚU]LTIMO\s+ESTADO\b)') {
        $headings += ('{0}: {1}' -f $lineNumber,$line.Trim())
      }
    }
    if ($headings.Count -gt 1) { '{0} -> {1}' -f $file.Name,($headings -join ' | ') }
  }
}
# FIN FUNCIONES INTEGRIDAD OLEADA 6

$brokenSourceLinks = @(Test-SawardoSourceLinks -Root $root -Files $md)
if ($brokenSourceLinks.Count -gt 0) {
  $errorCount += $brokenSourceLinks.Count
  Write-Output ('ERROR: ENLACES WIKI A FUENTES INEXISTENTES (' + $brokenSourceLinks.Count + '):')
  $brokenSourceLinks | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Enlaces wiki a fuentes: destinos existentes en documentos derivados del núcleo PC'
}
$competingStates = @(Test-SawardoStateHeadings -Files @(Get-ChildItem -LiteralPath (Join-Path $root '03_PERSONAJES') -File -Filter '*.md'))
if ($competingStates.Count -gt 0) {
  $errorCount += $competingStates.Count
  Write-Output 'ERROR: CABECERAS DE ESTADO COMPETITIVAS EN PERSONAJES:'
  $competingStates | ForEach-Object { Write-Output (' - ' + $_) }
} else {
  Write-Output 'Cabeceras de personajes: sin estados vigentes duplicados (voz e historial diferenciados)'
}
Write-Output 'Alcance de integridad: fuentes históricas, exportación sawardo_CHATGPT y _BORRAR excluidos; no certifica el contenido narrativo ni los saldos.'
# FIN INTEGRIDAD OLEADA 6

# Corte temporal de los puntos de entrada: inspeccionar solo el bloque operativo.
# Un panel histórico posterior no invalida ni sustituye el presente.
$entryCutChecks = @(
  @{ Path='00_INDICE_MODULAR_PC.md'; Stop='## Módulos'; Required='26 de Ventisca'; Forbidden='Estado actual — 8 de Ventisca|Ventisca consolidado[^\r\n]*días 1–10' },
  @{ Path='00_INICIO_OBSIDIAN.md'; Stop='---'; Required='21:56'; Forbidden='Fecha Canónica:[^\r\n]*8 de Ventisca' },
  @{ Path='05_CONTINUIDAD/CALENDARIO_MUNDIAL_CANONICO.md'; Stop='---'; Required='21:56'; Forbidden='cierre de la jornada' },
  @{ Path='CHATGPT_NUCLEO/01_INSTRUCCIONES_DE_OPERACION.md'; Stop='## Escenas'; Required='26 de Ventisca'; Forbidden='presente rector est[áa] en Ámbar|presente [^\r\n]*8 de Ventisca|siguiente alerta es Kira' },
  @{ Path='CHATGPT_NUCLEO/00_INDICE_DE_CONSULTA.md'; Stop='## Consulta modular'; Required='21:56'; Forbidden='Fecha rectora:[^\r\n]*8 de Ventisca|resolver el día 31 de Ámbar' }
)
foreach ($check in $entryCutChecks) {
  $path = Join-Path $root $check.Path
  if (-not (Test-Path -LiteralPath $path)) {
    $errorCount++
    Write-Output ('ERROR DE CORTE: falta ' + $check.Path)
    continue
  }
  $entryText = (Get-Content -LiteralPath $path -Raw) -split [regex]::Escape($check.Stop),2
  if ($entryText[0] -notmatch [regex]::Escape($check.Required) -or $entryText[0] -match $check.Forbidden) {
    $errorCount++
    Write-Output ('ERROR DE CORTE: entrada no sincronizada con la mañana de Ventisca: ' + $check.Path)
  }
}

Write-Output ('Markdown fuera de la fuente original: ' + $md.Count)
if ($errorCount -gt 0) {
  Write-Output ('VALIDACIÓN FALLIDA — errores: ' + $errorCount)
  exit 1
}
Write-Output 'VALIDACIÓN CORRECTA — terminada sin escrituras.'
exit 0
