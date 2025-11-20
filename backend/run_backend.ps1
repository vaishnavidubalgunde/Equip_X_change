# EquipXchange Backend Startup Script
# This script activates the virtual environment and starts the Django development server

$ErrorActionPreference = "Continue"

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  EquipXchange Backend Startup Script  " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Change to backend directory
$backendDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $backendDir
Write-Host "[INFO] Working directory: $backendDir" -ForegroundColor Gray

# Check Python
Write-Host "[1/5] Checking Python..." -ForegroundColor Cyan
try {
    $null = python --version 2>&1
    Write-Host "       Python found!" -ForegroundColor Green
} catch {
    Write-Host "       ERROR: Python not found!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Setup virtual environment
Write-Host "[2/5] Setting up virtual environment..." -ForegroundColor Cyan
$venvPath = Join-Path $backendDir ".venv"
if (-not (Test-Path $venvPath)) {
    Write-Host "       Creating virtual environment..." -ForegroundColor Yellow
    python -m venv .venv
}

# Activate virtual environment
$activateScript = Join-Path $venvPath "Scripts\Activate.ps1"
if (Test-Path $activateScript) {
    & $activateScript
    Write-Host "       Virtual environment activated!" -ForegroundColor Green
} else {
    Write-Host "       ERROR: Cannot activate virtual environment!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Install dependencies
Write-Host "[3/5] Installing dependencies..." -ForegroundColor Cyan
if (Test-Path "requirements.txt") {
    pip install -q -r requirements.txt
    if ($LASTEXITCODE -eq 0) {
        Write-Host "       Dependencies installed!" -ForegroundColor Green
    } else {
        Write-Host "       WARNING: Some dependencies may have failed to install" -ForegroundColor Yellow
    }
} else {
    Write-Host "       WARNING: requirements.txt not found!" -ForegroundColor Yellow
}

# Run migrations
Write-Host "[4/5] Running database migrations..." -ForegroundColor Cyan
python manage.py migrate --noinput
if ($LASTEXITCODE -eq 0) {
    Write-Host "       Migrations completed!" -ForegroundColor Green
} else {
    Write-Host "       WARNING: Migrations may have issues" -ForegroundColor Yellow
}

# Start server
Write-Host "[5/5] Starting Django server..." -ForegroundColor Cyan
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Server Starting...                   " -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Available at:" -ForegroundColor White
Write-Host "  • http://localhost:8000" -ForegroundColor Cyan
Write-Host "  • http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "  • http://10.183.67.16:8000" -ForegroundColor Cyan
Write-Host ""
Write-Host "API Endpoints:" -ForegroundColor White
Write-Host "  • Health: http://localhost:8000/api/health/" -ForegroundColor Gray
Write-Host "  • Admin:  http://localhost:8000/admin/" -ForegroundColor Gray
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start the server (this will block)
python manage.py runserver 0.0.0.0:8000
