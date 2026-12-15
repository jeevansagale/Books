# POSIX Training PowerShell Launcher
$ErrorActionPreference = "Stop"

Write-Host "POSIX: Zero to Hero - Interactive Training" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python not found!" -ForegroundColor Red
    Write-Host "Please install Python from https://www.python.org/" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Launch app
Write-Host "Launching application..." -ForegroundColor Green
python posix_training_windows.py

Read-Host "Press Enter to exit"
