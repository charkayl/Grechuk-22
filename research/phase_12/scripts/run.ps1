param([int]$T=36,[int]$Threads=3)
$ErrorActionPreference="Stop"
Add-Type -Path (Join-Path $PSScriptRoot Search.cs) -CompilerOptions '/optimize'
[GrechXII]::Run($T,$Threads,(Join-Path $PSScriptRoot "../checks/T$T"))
