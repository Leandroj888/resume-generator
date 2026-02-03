param (
    [string]$ProjectRoot,
    [string]$LocalesDir
)

if (-not $ProjectRoot) {
    $ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
}

if (-not $LocalesDir) {
    $LocalesDir = Join-Path $ProjectRoot "i18n/locales"
}

Write-Host "Compiling translations in '$LocalesDir'..."

if (-not (Test-Path $LocalesDir)) {
    Write-Error "Locales directory not found: $LocalesDir"
    exit 1
}

pybabel compile -d $LocalesDir

if ($LASTEXITCODE -ne 0) {
    Write-Error "pybabel compilation failed"
    exit 1
}

Write-Host "Translations compiled successfully."