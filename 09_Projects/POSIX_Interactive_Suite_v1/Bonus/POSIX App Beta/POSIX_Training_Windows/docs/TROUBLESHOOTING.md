# POSIX Training - Windows Installation Troubleshooting Guide

## Common Installation Issues and Solutions

### Issue 1: "Python not found" Error

**Symptoms:**
- Installer cannot find Python
- "python is not recognized as internal or external command"

**Solutions:**

#### Solution A: Install from Microsoft Store (Easiest)
1. Open Microsoft Store
2. Search "Python 3.11"
3. Click Install
4. Rerun installer

#### Solution B: Install from python.org
1. Go to https://www.python.org/downloads/
2. Download latest Python 3.x
3. Run installer
4. **CRITICAL**: Check "Add Python to PATH"
5. Complete installation
6. Restart PowerShell/Command Prompt
7. Rerun installer

#### Solution C: Use winget
```powershell
winget install Python.Python.3.11
```

#### Solution D: Manual PATH configuration
1. Find Python installation directory (usually `C:\Users\[Username]\AppData\Local\Programs\Python\Python3xx`)
2. Press Windows + R
3. Type `sysdm.cpl` and press Enter
4. Click "Environment Variables"
5. Under "User variables", find "Path"
6. Click "Edit"
7. Click "New"
8. Add Python directory path
9. Add Scripts directory path (e.g., `C:\Users\[Username]\AppData\Local\Programs\Python\Python3xx\Scripts`)
10. Click OK on all dialogs
11. Restart PowerShell
12. Rerun installer

---

### Issue 2: "pip not found" or get-pip.py Syntax Error

**Symptoms:**
- "pip is not recognized"
- SyntaxError when running get-pip.py
- "leading zeros in decimal integer literals"

**Root Cause:**
The error occurs when accidentally downloading an HTML directory listing instead of the actual get-pip.py file.

**Solutions:**

#### Solution A: Use ensurepip (Recommended)
```powershell
python -m ensurepip --default-pip
python -m pip install --upgrade pip
```

#### Solution B: Download get-pip.py correctly
```powershell
# Remove incorrect file
Remove-Item get-pip.py -ErrorAction SilentlyContinue

# Download correctly using PowerShell
Invoke-WebRequest -Uri "https://bootstrap.pypa.io/get-pip.py" -OutFile "get-pip.py" -UseBasicParsing

# Verify it's a Python file (should show Python code)
Get-Content get-pip.py -Head 5

# Install pip
python get-pip.py
```

#### Solution C: Use curl (Windows 10+)
```cmd
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python get-pip.py
```

#### Solution D: Reinstall Python with pip
1. Uninstall current Python
2. Download from python.org
3. During installation, ensure "pip" is selected
4. Complete installation

---

### Issue 3: "WSL2 requires Windows 10 version 1903 or higher"

**Symptoms:**
- WSL installation fails
- Error about Windows version

**Solutions:**

#### Solution A: Update Windows
1. Press Windows + I
2. Go to "Update & Security"
3. Click "Check for updates"
4. Install all updates
5. Restart computer
6. Rerun installer

#### Solution B: Check Windows version
```powershell
winver
```
If version is below 1903 (Build 18362), you MUST update Windows.

#### Solution C: Use Docker instead
If you cannot update Windows:
1. Download Docker Desktop
2. Install Docker Desktop
3. Rerun installer (it will use Docker as backend)

---

### Issue 4: "Alpine Linux not found in WSL"

**Symptoms:**
- WSL2 installed but no Alpine
- Cannot find Alpine distribution

**Solutions:**

#### Solution A: Install from Microsoft Store
1. Open Microsoft Store
2. Search "Alpine WSL"
3. Install "Alpine WSL"
4. Wait for installation to complete
5. Open PowerShell and run:
   ```powershell
   wsl -d Alpine
   ```
6. Set up username and password when prompted
7. Exit Alpine (type `exit`)
8. Rerun installer

#### Solution B: Manual WSL distribution setup
```powershell
# List available distributions
wsl --list --online

# Install Ubuntu as alternative
wsl --install -d Ubuntu

# Update installer to use Ubuntu instead
# Edit posix_training_windows.py and change 'Alpine' to 'Ubuntu'
```

#### Solution C: Use existing WSL distribution
If you have another WSL distribution:
1. List your distributions:
   ```powershell
   wsl --list
   ```
2. Modify `posix_training_windows.py`
3. Replace all occurrences of `Alpine` with your distribution name
4. Ensure it has GCC installed:
   ```bash
   wsl -d [YourDistro] --exec sudo apt-get install gcc make
   ```

---

### Issue 5: "Docker not starting" or "Docker daemon not running"

**Symptoms:**
- Docker installed but not working
- "Cannot connect to Docker daemon"

**Solutions:**

#### Solution A: Start Docker Desktop
1. Search for "Docker Desktop" in Start menu
2. Click to start it
3. Wait for Docker to fully start (whale icon in system tray)
4. Rerun installer

#### Solution B: Restart Docker service
```powershell
# As Administrator
Restart-Service docker
```

#### Solution C: Enable WSL2 backend in Docker
1. Open Docker Desktop
2. Go to Settings
3. Click "General"
4. Enable "Use WSL 2 based engine"
5. Click "Apply & Restart"

#### Solution D: Reinstall Docker Desktop
1. Uninstall Docker Desktop
2. Download latest from https://docker.com
3. Install with default settings
4. Restart computer
5. Rerun installer

---

### Issue 6: "Permission denied" or "Access denied" Errors

**Symptoms:**
- Installation fails with permission errors
- Cannot create files or shortcuts

**Solutions:**

#### Solution A: Run as Administrator
1. Right-click `install_windows_robust.bat` or `Install-POSIXTraining.ps1`
2. Select "Run as administrator"
3. Click Yes on UAC prompt

#### Solution B: Check antivirus
1. Temporarily disable antivirus
2. Rerun installer
3. Re-enable antivirus
4. Add installation folder to antivirus exclusions

#### Solution C: Install to different directory
1. Extract ZIP to `C:\POSIX_Training`
2. Ensure you have write permissions
3. Rerun installer

---

### Issue 7: "tkinter not found" Error

**Symptoms:**
- Application won't start
- ImportError: No module named 'tkinter'

**Solutions:**

#### Solution A: Reinstall Python with tcl/tk
1. Uninstall Python
2. Download from python.org
3. Run installer
4. Click "Customize installation"
5. Ensure "tcl/tk and IDLE" is checked
6. Complete installation

#### Solution B: Install tkinter separately (if using package manager)
```powershell
# For Chocolatey Python
choco install python --params "/InstallDir:C:\Python311 /AddToPath"

# Then manually verify tkinter
python -c "import tkinter; print('tkinter OK')"
```

---

### Issue 8: Slow or Hanging Installation

**Symptoms:**
- Installer hangs at package installation
- Very slow download speeds

**Solutions:**

#### Solution A: Check internet connection
1. Ensure stable internet connection
2. Try different network (e.g., switch from WiFi to Ethernet)

#### Solution B: Use offline installation
```powershell
# Download packages manually
pip download pillow setuptools wheel

# Install from local files
pip install --no-index --find-links . pillow setuptools wheel
```

#### Solution C: Increase timeout
Edit the installer script and add:
```powershell
pip install --timeout 300 [package]
```

---

### Issue 9: "Backend not ready" when launching app

**Symptoms:**
- App starts but shows "Backend not ready"
- Cannot execute code

**Solutions:**

#### Solution A: Verify WSL is running
```powershell
wsl --status
wsl -d Alpine --exec echo "test"
```

#### Solution B: Restart WSL
```powershell
wsl --shutdown
wsl -d Alpine
exit
```

#### Solution C: Reinstall Alpine packages
```powershell
wsl -d Alpine
apk update
apk add gcc musl-dev make binutils
exit
```

#### Solution D: Restart Docker container
```powershell
docker restart posix_training_alpine
docker exec posix_training_alpine apk add gcc musl-dev
```

---

### Issue 10: Code won't execute or compile

**Symptoms:**
- "Compilation failed"
- "Execution timeout"
- No output appears

**Solutions:**

#### Solution A: Check backend status
Look for green "Backend: WSL2" or "Backend: DOCKER" indicator in app header

#### Solution B: Test manually
```powershell
# For WSL2
wsl -d Alpine --exec gcc --version

# For Docker
docker exec posix_training_alpine gcc --version
```

#### Solution C: Reinstall GCC
```powershell
# WSL2
wsl -d Alpine --exec apk add --force gcc musl-dev

# Docker
docker exec posix_training_alpine apk add --force gcc musl-dev
```

#### Solution D: Check code syntax
- Ensure no syntax errors in your code
- Verify proper #include statements for C
- Check shebang (#!/bin/sh) for shell scripts

---

## Advanced Troubleshooting

### Reset Everything

If all else fails, completely reset:

```powershell
# Remove Python packages
pip uninstall -y pillow setuptools wheel

# Reset WSL
wsl --unregister Alpine

# Remove Docker container
docker stop posix_training_alpine
docker rm posix_training_alpine

# Delete config
Remove-Item .posix_config

# Rerun installer
.\install_windows_robust.bat
```

### Enable Verbose Logging

Add to top of installer:
```powershell
$VerbosePreference = "Continue"
$DebugPreference = "Continue"
```

### Check System Compatibility

```powershell
# Windows version
winver

# Architecture (must be 64-bit)
$env:PROCESSOR_ARCHITECTURE

# Virtualization enabled
systeminfo | findstr /C:"Hyper-V"

# WSL version
wsl --version
```

---

## Getting Additional Help

### Collect Diagnostic Information

Run this script and send output when requesting help:

```powershell
Write-Host "=== DIAGNOSTIC INFORMATION ===" -ForegroundColor Cyan
Write-Host ""

Write-Host "Windows Version:"
Get-ComputerInfo | Select-Object WindowsVersion, OsArchitecture

Write-Host "`nPython:"
python --version 2>&1

Write-Host "`npip:"
pip --version 2>&1

Write-Host "`nWSL:"
wsl --status 2>&1
wsl --list --verbose 2>&1

Write-Host "`nDocker:"
docker --version 2>&1
docker ps 2>&1

Write-Host "`nPath:"
$env:PATH -split ';' | Where-Object { $_ -like '*Python*' }
```

### Contact Support

When reporting issues, include:
1. Diagnostic information (above)
2. Error message (exact text)
3. Steps you've already tried
4. Screenshots if applicable

---

## Prevention Tips

### Before Installing

1. ✅ Update Windows completely
2. ✅ Ensure 64-bit Windows
3. ✅ Have stable internet connection
4. ✅ Disable antivirus temporarily
5. ✅ Run installer as Administrator
6. ✅ Close other programs

### After Installing

1. ✅ Keep Python updated
2. ✅ Keep WSL/Docker updated
3. ✅ Don't modify .posix_config
4. ✅ Use provided launchers
5. ✅ Save work frequently

---

**Still having issues? Check the full documentation in WINDOWS_INSTALLATION_GUIDE.md**
