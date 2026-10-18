$ErrorActionPreference = 'Stop'
$package = 'C:\Users\ayush\Documents\Codex\2026-10-17\e-thesis-publication-package-02-prompt\outputs\GPR55_Publication_Package_Repository'
$qaRoot = 'C:\Users\ayush\Documents\Codex\2026-10-17\e-thesis-publication-package-02-prompt\work\repository_revision\word_render'
New-Item -ItemType Directory -Path $qaRoot -Force | Out-Null
$wordApp = New-Object -ComObject Word.Application
$wordApp.Visible = $false
$wordApp.DisplayAlerts = 0
$results = @()
try {
    foreach ($file in Get-ChildItem -LiteralPath $package -Filter *.docx) {
        $doc = $null
        try {
            $doc = $wordApp.Documents.Open($file.FullName, $false, $true)
            $doc.Fields.Update() | Out-Null
            $pdfPath = Join-Path $qaRoot ($file.BaseName + '.pdf')
            $doc.ExportAsFixedFormat($pdfPath, 17)
            $pages = $doc.ComputeStatistics(2)
            $results += [pscustomobject]@{name=$file.Name;pages=$pages;pdf=$pdfPath;status='exported'}
            Write-Output ($file.Name + ' pages=' + $pages)
        } finally {
            if ($null -ne $doc) { $doc.Close(0); [System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null }
        }
    }
} finally {
    $wordApp.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($wordApp) | Out-Null
}
$results | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $qaRoot 'export_results.json') -Encoding utf8


