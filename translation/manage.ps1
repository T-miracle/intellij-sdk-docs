$ErrorActionPreference = 'Stop'
$runtime = Join-Path $env:USERPROFILE '.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$scriptPath = Join-Path $PSScriptRoot 'manage.py'
if (Test-Path -LiteralPath $runtime) {
    & $runtime -X utf8 $scriptPath @args
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 -X utf8 $scriptPath @args
} else {
    & python -X utf8 $scriptPath @args
}
exit $LASTEXITCODE
