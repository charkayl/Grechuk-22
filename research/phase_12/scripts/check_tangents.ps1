# Recompile the finite check from source. Use a weaker necessary condition in
# the last step as an independent guard against errors in squarefree stripping.
$ErrorActionPreference='Stop'
$base=(Get-Item (Join-Path $PSScriptRoot '..')).FullName
$src=Get-Content -Raw -Encoding utf8 (Join-Path $base 'agent_lit/Tangent.cs')
if (!$src.Contains('return k==-1&&sf(W)<=2;')) {throw 'Unexpected source version'}
$src=$src.Replace('return k==-1&&sf(W)<=2;', 'return k==-1;')
$compiler=Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
$folder=[IO.Directory]::CreateTempSubdirectory('grechuk-tangent-').FullName
try {
$code=Join-Path $folder 'DegreeOnly.cs'
$exe=Join-Path $folder 'DegreeOnly.exe'
Set-Content -Encoding utf8 -LiteralPath $code -Value $src
& $compiler /nologo /optimize+ "/out:$exe" $code
if ($LASTEXITCODE -ne 0){throw 'Failed to compile'}
$lines=foreach ($m in 0..3) {
 & $exe 13 $m
 if ($LASTEXITCODE -ne 0){throw 'Failed in finite check'}
}
$expected=Get-Content -Encoding utf8 (Join-Path $base 'checks/degree_only.expected.txt')
if (($lines -join "|") -cne ($expected -join "|")) {throw 'Unexpected mod 13 results'}
$lines
} finally {
 foreach ($file in @($exe,$code)) {
  if (Test-Path -LiteralPath $file) {Remove-Item -LiteralPath $file}
 }
 [IO.Directory]::Delete($folder)
}
