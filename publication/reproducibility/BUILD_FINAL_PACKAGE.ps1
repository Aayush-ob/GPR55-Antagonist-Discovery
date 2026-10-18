$ErrorActionPreference = 'Stop'
$analysisPython = 'C:\Users\ayush\AppData\Local\Programs\Python\Python312\python.exe'
$documentPython = 'C:\Users\ayush\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
& $analysisPython (Join-Path $scriptRoot 'build_final_figures.py')
if ($LASTEXITCODE -ne 0) { throw 'Figure build failed' }
& $documentPython (Join-Path $scriptRoot 'build_final_package.py')
if ($LASTEXITCODE -ne 0) { throw 'Document build failed' }
& (Join-Path $scriptRoot 'render_final_documents.ps1')
& $documentPython (Join-Path $scriptRoot 'render_packaged_adapter.py')
if ($LASTEXITCODE -ne 0) { throw 'Document rendering failed' }
& $documentPython (Join-Path $scriptRoot 'validate_final_package.py')
if ($LASTEXITCODE -ne 0) { throw 'Package validation failed' }
Write-Output 'Build complete. Inspect the rendered page images before distributing the Word files.'
