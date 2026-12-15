@echo off
REM POSIX Training Quick Launcher
cd /d "%~dp0"
python posix_training_windows.py
if errorlevel 1 (
    echo.
    echo ERROR: Failed to launch application
    echo Please run install.bat first
    pause
)
