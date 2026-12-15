param([Parameter(Mandatory)][string]$Solution,[Parameter(Mandatory)][string]$DevUrl)
$ErrorActionPreference = 'Stop'
if ($Solution -notmatch '^[A-Za-z][A-Za-z0-9_]*$') { throw 'Use the solution unique name' }
$zip = Join-Path $PWD "$Solution-managed.zip"
if (Test-Path $zip) { throw 'Archive the existing artifact before exporting' }
pac solution export --environment $DevUrl --name $Solution --path $zip --managed
if ($LASTEXITCODE -ne 0) { throw 'Export failed' }
Get-FileHash $zip -Algorithm SHA256
