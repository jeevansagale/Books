@echo off
REM ============================================================================
REM POSIX Training - Robust Windows Installer
REM Handles all edge cases including get-pip.py download issue
REM Guillaume Lessard, iD01t Productions, 2026
REM ============================================================================

setlocal EnableDelayedExpansion
cls

echo.
echo ============================================================================
echo POSIX: Zero to Hero - Windows Edition Installer
echo Interactive Training System with Embedded Linux
echo ============================================================================
echo.

REM ============================================================================
REM PHASE 1: PYTHON INSTALLATION
REM ============================================================================

echo [1/5] Checking Python...
echo.

REM Try to find Python
python --version >nul 2>&1
if %errorlevel% == 0 goto :python_found

python3 --version >nul 2>&1  
if %errorlevel% == 0 (
    doskey python=python3 $*
    goto :python_found
)

py --version >nul 2>&1
if %errorlevel% == 0 (
    doskey python=py $*
    goto :python_found
)

REM Python not found, install it
echo Python not found. Installing...
echo.

REM Method 1: winget (Windows 10 1809+)
winget --version >nul 2>&1
if %errorlevel% == 0 (
    echo Installing via Windows Package Manager...
    winget install -e --id Python.Python.3.12 --silent --accept-package-agreements >nul 2>&1
    if %errorlevel% == 0 (
        echo Python installed. Please restart this script.
        pause
        exit /b 0
    )
)

REM Method 2: Direct download
echo Downloading Python installer...
set PYTHON_URL=https://www.python.org/ftp/python/3.12.1/python-3.12.1-amd64.exe
set INSTALLER=%TEMP%\python_installer.exe

powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; (New-Object Net.WebClient).DownloadFile('%PYTHON_URL%', '%INSTALLER%')"

if exist "%INSTALLER%" (
    echo Installing Python...
    "%INSTALLER%" /quiet InstallAllUsers=1 PrependPath=1
    del "%INSTALLER%"
    echo.
    echo Python installed. Please restart this script.
    pause
    exit /b 0
)

echo.
echo ERROR: Could not install Python automatically.
echo Please install manually from: https://www.python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation!
echo.
pause
exit /b 1

:python_found
python --version
echo [OK] Python found
echo.

REM ============================================================================
REM PHASE 2: PIP INSTALLATION (FIXING THE get-pip.py ISSUE)
REM ============================================================================

echo [2/5] Checking pip...
echo.

REM Check if pip already works
python -m pip --version >nul 2>&1
if %errorlevel% == 0 (
    echo [OK] pip found
    goto :upgrade_pip
)

echo pip not found. Installing...
echo.

REM Method 1: ensurepip (most reliable)
echo Trying ensurepip method...
python -m ensurepip --default-pip >nul 2>&1
if %errorlevel% == 0 (
    echo [OK] pip installed via ensurepip
    goto :upgrade_pip
)

REM Method 2: get-pip.py (FIXED VERSION)
echo Trying get-pip.py method...
set GETPIP=%TEMP%\get-pip-fixed.py

REM Use PowerShell with proper error handling to download
powershell -Command "$ErrorActionPreference='Stop'; [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; try { Invoke-WebRequest -Uri 'https://bootstrap.pypa.io/get-pip.py' -OutFile '%GETPIP%' -UseBasicParsing -ErrorAction Stop; exit 0 } catch { Write-Host 'Download failed'; exit 1 }"

if exist "%GETPIP%" (
    REM Verify it's actually a Python file
    findstr /C:"import" "%GETPIP%" >nul 2>&1
    if %errorlevel% == 0 (
        echo Downloaded get-pip.py successfully
        python "%GETPIP%"
        if %errorlevel% == 0 (
            echo [OK] pip installed via get-pip.py
            del "%GETPIP%"
            goto :upgrade_pip
        )
    ) else (
        echo ERROR: Downloaded HTML instead of Python script
        del "%GETPIP%"
    )
)

REM Method 3: Alternative download using curl
echo Trying curl download method...
curl -sS https://bootstrap.pypa.io/get-pip.py -o "%GETPIP%"
if exist "%GETPIP%" (
    findstr /C:"import" "%GETPIP%" >nul 2>&1
    if %errorlevel% == 0 (
        python "%GETPIP%"
        if %errorlevel% == 0 (
            echo [OK] pip installed
            del "%GETPIP%"
            goto :upgrade_pip
        )
    )
    del "%GETPIP%"
)

echo.
echo ERROR: Could not install pip
echo Please try reinstalling Python with pip included
pause
exit /b 1

:upgrade_pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip --quiet --disable-pip-version-check
echo [OK] pip ready
echo.

REM ============================================================================
REM PHASE 3: INSTALL DEPENDENCIES
REM ============================================================================

echo [3/5] Installing dependencies...
echo.

REM Check tkinter
python -c "import tkinter" >nul 2>&1
if %errorlevel% == 0 (
    echo [OK] tkinter available
) else (
    echo [WARNING] tkinter not available
    echo You may need to reinstall Python with tkinter support
)

echo.

REM ============================================================================
REM PHASE 4: BACKEND SETUP
REM ============================================================================

echo [4/5] Checking Linux backend...
echo.

set BACKEND=NONE

REM Check WSL2
wsl --status >nul 2>&1
if %errorlevel% == 0 (
    echo [OK] WSL2 detected
    set BACKEND=WSL2
    
    REM Check Alpine
    wsl -l -v | findstr /i "Alpine" >nul 2>&1
    if %errorlevel% == 0 (
        echo [OK] Alpine Linux detected
        
        REM Install GCC if needed
        wsl -d Alpine -e gcc --version >nul 2>&1
        if not %errorlevel% == 0 (
            echo Installing development tools in Alpine...
            wsl -d Alpine -e apk add gcc musl-dev make binutils >nul 2>&1
        )
    ) else (
        echo.
        echo Alpine Linux not found.
        echo.
        echo ACTION REQUIRED:
        echo 1. Open Microsoft Store
        echo 2. Search for "Alpine WSL"
        echo 3. Install it
        echo 4. Run this installer again
        echo.
        choice /C YN /M "Open Microsoft Store now"
        if !errorlevel! == 1 (
            start ms-windows-store://search/?query=alpine+wsl
        )
        pause
        exit /b 1
    )
)

REM Check Docker
docker --version >nul 2>&1
if %errorlevel% == 0 (
    if "%BACKEND%"=="NONE" (
        echo [OK] Docker detected
        set BACKEND=DOCKER
        
        REM Check if running
        docker ps >nul 2>&1
        if not %errorlevel% == 0 (
            echo.
            echo Docker is installed but not running
            echo Please start Docker Desktop
            pause
        )
    )
)

if "%BACKEND%"=="NONE" (
    echo.
    echo No Linux backend found!
    echo.
    echo Install one of these:
    echo   1. WSL2: Run "wsl --install" as Administrator
    echo   2. Docker Desktop from docker.com
    echo.
    pause
    exit /b 1
)

echo.
echo Backend: %BACKEND%
echo.

REM ============================================================================
REM PHASE 5: FINALIZE
REM ============================================================================

echo [5/5] Finalizing installation...
echo.

REM Save configuration
echo BACKEND=%BACKEND%> .posix_config
echo PYTHON=python>> .posix_config

REM Create desktop shortcut
set DESKTOP=%USERPROFILE%\Desktop
set VBS=%TEMP%\shortcut.vbs

echo Set oWS = WScript.CreateObject("WScript.Shell") > "%VBS%"
echo sLinkFile = "%DESKTOP%\POSIX Training.lnk" >> "%VBS%"
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> "%VBS%"
echo oLink.TargetPath = "%CD%\POSIX_Training.bat" >> "%VBS%"
echo oLink.WorkingDirectory = "%CD%" >> "%VBS%"
echo oLink.Save >> "%VBS%"

cscript //nologo "%VBS%" >nul 2>&1
del "%VBS%" 2>nul

if exist "%DESKTOP%\POSIX Training.lnk" (
    echo [OK] Desktop shortcut created
)

echo.
echo ============================================================================
echo INSTALLATION COMPLETE!
echo ============================================================================
echo.
echo Backend: %BACKEND%
echo.
echo Launch the application:
echo   - Double-click: POSIX_Training.bat
echo   - Or desktop shortcut
echo.

choice /C YN /M "Launch now"
if !errorlevel! == 1 (
    start "" "%CD%\POSIX_Training.bat"
)

echo.
pause
