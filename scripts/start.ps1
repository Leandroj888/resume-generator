# ===============================
# Bootstrap project for Python
# ===============================

$ErrorActionPreference = "Stop"

$VenvPath = ".venv"
$PythonExe = "python"
$VenvPython = "$VenvPath\Scripts\python.exe"
$VenvPip = "$VenvPath\Scripts\pip.exe"
$VenvStreamlit = "$VenvPath\Scripts\streamlit.exe"

$RequirementsCore = "requirements.txt"
$RequirementsUI = "requirements-ui.txt"
$ScriptRoot = $PSScriptRoot

# -------------------------------
# Functions
# -------------------------------

function Test-PythonInstalled {
    try {
        & $PythonExe --version | Out-Null
        return $true
    } catch {
        return $false
    }
}

function Install-Python {
    Write-Host "Python not found. Installing via Winget..."
    winget install --id Python.Python.3 --source winget
}

function Create-Venv {
    Write-Host "Creating a virtual environment..."
    & $PythonExe -m venv $VenvPath
}

function Install-Requirements {
    param (
        [bool]$InstallUI
    )

    Write-Host "Installing basic dependencies...."
    & $VenvPip install -r $RequirementsCore

    if ($InstallUI -and (Test-Path $RequirementsUI)) {
        Write-Host "Installing graphical interface dependencies..."
        & $VenvPip install -r $RequirementsUI
    }
}

function Run-Generator {
    Write-Host "Running generator..."
    & $VenvPython (Join-Path $ScriptRoot "..\infrastructure\start.py")
}

function Run-UI {
    Write-Host "Running graphical interface..."
    & $VenvStreamlit run (Join-Path $ScriptRoot "..\presentation\app.py")
}

# -------------------------------
# Fluxo principal
# -------------------------------

if (-not (Test-PythonInstalled)) {
    Install-Python
}

if (-not (Test-Path $VenvPath)) {
    Create-Venv

    Write-Host "First execution detected."
    Write-Host "Do you want to run:"
    Write-Host "1 - Graphical interface"
    Write-Host "2 - Generator only"
    $choice = Read-Host "Choose (1 or 2):"

    if ($choice -eq "1") {
        Install-Requirements -InstallUI $true
        Run-UI
    } else {
        Install-Requirements -InstallUI $false
        Run-Generator
    }

} else {
    Write-Host "Existing virtual environment."

    if (Test-Path $VenvStreamlit) {
        Run-UI
    } else {
        Run-Generator
    }
}
