# POSIX: Zero to Hero - Windows Edition
## Interactive Training with Embedded Linux Backend

**Guillaume Lessard, iD01t Productions, 2026**

---

## Overview

This Windows edition runs a full POSIX environment by embedding Alpine Linux in the background, allowing you to learn authentic POSIX programming on Windows without dual-booting or complex VM setups.

## System Requirements

### Minimum Requirements
- **OS**: Windows 10 version 1903 or higher (for WSL2) OR Windows 10/11 (for Docker)
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **Processor**: 64-bit processor with virtualization support

### Software Requirements
- **Python 3.8+** (included in installer)
- **One of the following backends**:
  - **WSL2** (Recommended) - Native Linux kernel in Windows
  - **Docker Desktop** - Container-based Linux

---

## Installation Guide

### Quick Install (Recommended Path)

#### Step 1: Install WSL2

Open **PowerShell as Administrator** and run:

```powershell
wsl --install
```

Restart your computer when prompted.

After restart, open Microsoft Store and install:
- **Alpine WSL** (search for "Alpine")

#### Step 2: Install Python

Download and install Python from:
https://www.python.org/downloads/

✅ **IMPORTANT**: Check "Add Python to PATH" during installation

#### Step 3: Install POSIX Training App

1. Extract the POSIX Training ZIP file
2. Double-click `install_windows.bat`
3. Follow the installation prompts

#### Step 4: Run the Application

Navigate to the `dist` folder and double-click:
```
POSIX_Training.exe
```

---

## Alternative Installation Methods

### Method 1: WSL2 Manual Setup

If automatic installation fails:

```powershell
# Enable WSL2
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart

# Restart computer

# Set WSL2 as default
wsl --set-default-version 2

# Install Alpine
# Download from Microsoft Store or:
wsl --install -d Alpine
```

### Method 2: Docker Desktop Setup

1. Download Docker Desktop:
   https://www.docker.com/products/docker-desktop

2. Install Docker Desktop

3. Enable WSL2 backend in Docker settings (recommended)

4. Restart Docker Desktop

5. Run POSIX Training installer

---

## How It Works

### Architecture

```
┌─────────────────────────────────────────┐
│   POSIX Training App (Windows GUI)      │
│        Python + Tkinter                  │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│      Backend Manager Layer              │
│   (Auto-detects WSL2 or Docker)         │
└──────────────┬──────────────────────────┘
               │
        ┌──────┴──────┐
        ▼             ▼
┌─────────────┐  ┌─────────────┐
│  WSL2       │  │  Docker     │
│  Alpine     │  │  Alpine     │
│  Linux      │  │  Container  │
└─────────────┘  └─────────────┘
```

### Backend Selection

The app automatically detects and uses the best available backend:

1. **WSL2** (Preferred)
   - Native Linux kernel
   - Fastest execution
   - Better integration
   - Lower resource usage

2. **Docker** (Fallback)
   - Container-based
   - Cross-platform
   - Slightly slower
   - Requires Docker Desktop

---

## Usage Guide

### First Launch

1. **Double-click** `POSIX_Training.exe`

2. **Setup Wizard** appears:
   ```
   Detecting system...
   Found: WSL2
   Setting up Alpine Linux...
   Installing GCC...
   ✓ Ready!
   ```

3. Click **Continue** when setup completes

### Main Interface

#### Left Sidebar: Chapter Navigation
- 18 chapters organized by parts
- ○ = Incomplete
- ✓ = Completed
- Click to load chapter

#### Tabs:
1. **📚 Theory** - Chapter content
2. **💻 Exercise** - Coding practice
3. **📖 Reference** - Quick lookup
4. **🎯 Quiz** - Knowledge test

### Running Code

1. Write or modify code in the editor
2. Click **▶ Run Code**
3. Code executes in embedded Linux
4. Output appears in terminal window

**Supported Languages:**
- ✅ POSIX shell scripts
- ✅ C programs (auto-compiled)

### Exercise Workflow

```
Read Exercise → Write Code → Run → Check → Next
     ↓              ↓         ↓       ↓
  Theory         Editor   Terminal  Score
```

---

## Troubleshooting

### "No backend found" Error

**Solution 1: Enable WSL2**
```powershell
# As Administrator
wsl --install
# Restart computer
```

**Solution 2: Install Docker**
- Download Docker Desktop
- Enable WSL2 backend
- Restart Docker

### "Python not found" Error

**Solution:**
1. Download Python from python.org
2. Run installer
3. ✅ Check "Add Python to PATH"
4. Restart installer

### "WSL2 requires Windows 10 version 1903+"

**Check version:**
```
winver
```

**Update Windows:**
- Settings → Update & Security → Check for updates

### Code Won't Execute

**Check:**
1. Backend is running (green indicator)
2. No syntax errors in code
3. Firewall not blocking WSL/Docker

**Reset backend:**
```powershell
# WSL2
wsl --shutdown

# Docker
# Restart Docker Desktop
```

### Compilation Errors (C Code)

**Common Issues:**
1. Missing semicolons
2. Undefined variables
3. Wrong header includes

**Check:**
- Code compiles in editor
- Using POSIX-compliant syntax
- Proper error handling

---

## Advanced Configuration

### WSL2 Resource Limits

Create `.wslconfig` in `%USERPROFILE%`:

```ini
[wsl2]
memory=4GB
processors=2
swap=2GB
```

### Docker Resource Limits

Docker Desktop → Settings → Resources:
- Memory: 4GB recommended
- CPU: 2 cores minimum
- Swap: 2GB

### Custom Alpine Packages

For WSL2:
```bash
wsl -d Alpine
apk add <package>
```

For Docker:
```bash
docker exec posix_training_alpine apk add <package>
```

---

## Performance Tips

### Optimize WSL2
```powershell
# Compact WSL2 disk
wsl --shutdown
diskpart
# select vdisk file="C:\Users\<user>\AppData\Local\Packages\...\ext4.vhdx"
# compact vdisk
```

### Optimize Docker
- Enable WSL2 backend
- Allocate sufficient resources
- Prune unused containers:
  ```bash
  docker system prune
  ```

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| **F5** | Run code |
| **F1** | Show hint |
| **Ctrl+S** | Save code |
| **Ctrl+O** | Load code |
| **Ctrl+W** | Close tab |
| **Ctrl+Q** | Quit app |

---

## Updating

### Update Application
1. Download new version
2. Run `install_windows.bat`
3. Existing progress preserved

### Update Alpine Backend

**WSL2:**
```bash
wsl -d Alpine
apk update && apk upgrade
```

**Docker:**
```bash
docker pull alpine:latest
# Recreate container in app
```

---

## Uninstallation

### Remove Application
1. Delete installation folder
2. Delete progress file: `%USERPROFILE%\.posix_training_progress.json`

### Remove WSL2 Alpine
```powershell
wsl --unregister Alpine
```

### Remove Docker Container
```bash
docker stop posix_training_alpine
docker rm posix_training_alpine
```

---

## FAQ

### Q: Does this work offline?
**A:** Yes, after initial setup. Backend runs locally.

### Q: Can I use my own Linux distro?
**A:** Yes, modify `backend.py` to point to your distro.

### Q: Does it support Windows 11?
**A:** Yes, fully compatible.

### Q: Can I run multiple instances?
**A:** No, backend is shared. One instance at a time.

### Q: Is my code sandboxed?
**A:** Yes, runs in isolated WSL/Docker environment.

### Q: Can I access Windows files from code?
**A:** Yes, WSL can access Windows drives via `/mnt/c/`

---

## Technical Details

### File Locations

| Item | Location |
|------|----------|
| Application | `.\dist\POSIX_Training.exe` |
| Progress | `%USERPROFILE%\.posix_training_progress.json` |
| WSL Alpine | `%LOCALAPPDATA%\Packages\...` |
| Docker Data | `%PROGRAMDATA%\Docker` |

### Embedded Linux Specs

- **Distribution**: Alpine Linux (latest)
- **Packages**: gcc, musl-dev, make, binutils
- **Shell**: ash (POSIX compliant)
- **Compiler**: GCC with C99 support

### Security

- ✅ Code runs in isolated environment
- ✅ No access to Windows system files (unless explicitly granted)
- ✅ Network access controlled
- ✅ Resource limits enforced

---

## Support

### Getting Help

1. Check this documentation
2. Review error messages
3. Check system requirements
4. Try alternative backend

### Reporting Issues

Include:
- Windows version
- Backend type (WSL2/Docker)
- Python version
- Error message
- Steps to reproduce

---

## Credits

**Author:** Guillaume Lessard  
**Organization:** iD01t Productions  
**Year:** 2026  
**Book:** POSIX: Zero to Hero, Version 3.0

---

## License

Proprietary software - iD01t Productions, 2026

---

## Additional Resources

- **POSIX Standard**: https://pubs.opengroup.org/
- **WSL Documentation**: https://docs.microsoft.com/en-us/windows/wsl/
- **Docker Documentation**: https://docs.docker.com/
- **Alpine Linux**: https://alpinelinux.org/

---

**Happy Learning! Master POSIX on Windows!** 🚀
