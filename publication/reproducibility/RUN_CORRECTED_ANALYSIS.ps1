param([switch]$Recompute)
$ErrorActionPreference = 'Stop'
$taskRoot = 'E:\Thesis\_PUBLICATION_PACKAGE\submission'
$taskPython = 'C:\Users\ayush\AppData\Local\Programs\Python\Python312\python.exe'
$taskRunArgs = @()
if ($Recompute) { $taskRunArgs += '--recompute' }
& $taskPython -u (Join-Path $taskRoot 'recalculate_interactions.py') @taskRunArgs
if ($LASTEXITCODE -ne 0) { throw 'Corrected trajectory analysis failed.' }
& $taskPython -u (Join-Path $taskRoot 'refresh_hydrogen_bond_typing.py')
if ($LASTEXITCODE -ne 0) { throw 'Hydrogen-bond definition check failed.' }
& $taskPython -u (Join-Path $taskRoot 'validate_corrected_analysis.py')
if ($LASTEXITCODE -ne 0) { throw 'Independent numerical validation failed.' }
& $taskPython -u (Join-Path $taskRoot 'plot_corrected_analysis.py')
if ($LASTEXITCODE -ne 0) { throw 'Figure generation failed.' }

& $taskPython -u (Join-Path $taskRoot 'build_corrected_report.py')
if ($LASTEXITCODE -ne 0) { throw 'Corrected report generation failed.' }


& $taskPython -u (Join-Path $taskRoot 'build_updated_changes.py')
if ($LASTEXITCODE -ne 0) { throw 'Updated change proposals failed.' }
