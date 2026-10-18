$ErrorActionPreference = 'Stop'
$taskRoot = 'E:\Thesis\_PUBLICATION_PACKAGE\submission'
$taskProject = 'G:\My Drive\Major Project'
& rclone copy (Join-Path $taskProject 'Analysis_Results') (Join-Path $taskRoot 'analysis_inputs') --files-from (Join-Path $taskRoot 'required_analysis_files.txt') --transfers 2 --checkers 2 --size-only --stats 30s --log-file (Join-Path $taskRoot 'rclone_transfer.log') --log-level INFO
if ($LASTEXITCODE -ne 0) { throw 'Reduced-input copy failed.' }
& rclone copy (Join-Path $taskProject 'MD_Ligands_SDF') (Join-Path $taskRoot 'ligand_inputs') --include '*.sdf' --max-depth 1 --transfers 2 --stats 30s --log-file (Join-Path $taskRoot 'rclone_transfer.log') --log-level INFO
if ($LASTEXITCODE -ne 0) { throw 'Ligand-input copy failed.' }
