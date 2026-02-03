param (
    [string]$Path = ".",
    [string[]]$ExcludeDirs = @("venv", "__pycache__", ".git", ".vscode", ".idea", "node_modules", "dist", "build", ".pytest_cache", ".mypy_cache", "tests", ".venv")
)

function Show-Tree {
    param (
        [string]$CurrentPath,
        [string]$Indent = ""
    )

    Get-ChildItem -LiteralPath $CurrentPath -Force |
    Where-Object {
        -not ($_.PSIsContainer -and $ExcludeDirs -contains $_.Name)
    } |
    Sort-Object PSIsContainer, Name |
    ForEach-Object {
        Write-Output "$Indent|-- $($_.Name)"

        if ($_.PSIsContainer) {
            Show-Tree -CurrentPath $_.FullName -Indent "$Indent|   "
        }
    }
}

Show-Tree -CurrentPath (Resolve-Path $Path)
