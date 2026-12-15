@echo off
echo Checking for Linux backend...
echo.

wsl --status >nul 2>&1
if not errorlevel 1 (
    echo [OK] WSL2 is installed
    wsl --list --verbose
    goto end
)

docker --version >nul 2>&1
if not errorlevel 1 (
    echo [OK] Docker is installed
    docker --version
    goto end
)

echo [WARNING] No backend found!
echo.
echo Install WSL2: wsl --install
echo OR
echo Install Docker Desktop from docker.com

:end
pause
