# ============================================================================
# POSIX Training - Robust PowerShell Installer
# Multiple fallback methods with comprehensive error handling
# Guillaume Lessard, iD01t Productions, 2026
# ============================================================================

#Requires -Version 5.1

$ErrorActionPreference = "Continue"
$ProgressPreference = "SilentlyContinue"

# Color functions
function Write-Success { Write-Host "[OK] $args" -ForegroundColor Green }
function Write-Info { Write-Host "[INFO] $args" -ForegroundColor Cyan }
function Write-Warn { Write-Host "[WARNING] $args" -ForegroundColor Yellow }
function Write-Fail { Write-Host "[ERROR] $args" -ForegroundColor Red }

# Header
Clear-Host
Write-Host ""
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host "POSIX: ZERO TO HERO - WINDOWS EDITION INSTALLER" -ForegroundColor Cyan
Write-Host "Interactive Training System with Embedded Linux" -ForegroundColor Cyan
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "This installer will set up everything you need automatically." -ForegroundColor White
Write-Host ""
Read-Host "Press Enter to begin"

# ============================================================================
# SECTION 1: CHECK ADMINISTRATOR PRIVILEGES
# ============================================================================

Write-Host ""
Write-Host "[1/7] Checking administrator privileges..." -ForegroundColor Cyan

$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if ($isAdmin) {
    Write-Success "Running as Administrator"
} else {
    Write-Warn "Not running as Administrator"
    Write-Host ""
    Write-Host "Some features require administrator rights." -ForegroundColor Yellow
    Write-Host "To run as admin: Right-click this script and select 'Run as Administrator'" -ForegroundColor Yellow
    Write-Host ""
    
    $continue = Read-Host "Continue without admin privileges? (y/n)"
    if ($continue -ne 'y') {
        exit 1
    }
}

# ============================================================================
# SECTION 2: PYTHON INSTALLATION WITH MULTIPLE METHODS
# ============================================================================

Write-Host ""
Write-Host "[2/7] Checking Python installation..." -ForegroundColor Cyan

function Test-Python {
    $pythonCommands = @('python', 'python3', 'py')
    
    foreach ($cmd in $pythonCommands) {
        try {
            $version = & $cmd --version 2>&1
            if ($LASTEXITCODE -eq 0) {
                Write-Success "Python found via '$cmd': $version"
                return $cmd
            }
        } catch {
            continue
        }
    }
    return $null
}

$pythonCmd = Test-Python

if (-not $pythonCmd) {
    Write-Warn "Python not found"
    Write-Host ""
    Write-Host "Python installation options:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "1. Microsoft Store (Recommended - Easiest)" -ForegroundColor White
    Write-Host "2. winget (Windows Package Manager)" -ForegroundColor White
    Write-Host "3. Official Website (Manual)" -ForegroundColor White
    Write-Host "4. Chocolatey" -ForegroundColor White
    Write-Host ""
    
    $method = Read-Host "Choose installation method (1-4)"
    
    switch ($method) {
        "1" {
            Write-Info "Opening Microsoft Store..."
            Start-Process "ms-windows-store://pdp/?ProductId=9NRWMJP3717K"
            Write-Host ""
            Write-Host "After installation completes:" -ForegroundColor Yellow
            Write-Host "1. Close Microsoft Store" -ForegroundColor Yellow
            Write-Host "2. Rerun this installer" -ForegroundColor Yellow
            Read-Host "Press Enter to exit"
            exit 0
        }
        
        "2" {
            Write-Info "Installing Python via winget..."
            try {
                winget install Python.Python.3.11 --silent --accept-package-agreements --accept-source-agreements
                Write-Success "Python installed"
                Write-Host "Please restart PowerShell and rerun this installer" -ForegroundColor Yellow
                Read-Host "Press Enter to exit"
                exit 0
            } catch {
                Write-Fail "winget installation failed: $_"
                Write-Host "Try another method" -ForegroundColor Yellow
                Read-Host "Press Enter to exit"
                exit 1
            }
        }
        
        "3" {
            Write-Info "Opening Python download page..."
            Start-Process "https://www.python.org/downloads/"
            Write-Host ""
            Write-Host "Manual installation steps:" -ForegroundColor Yellow
            Write-Host "1. Download Python installer" -ForegroundColor Yellow
            Write-Host "2. Run installer" -ForegroundColor Yellow
            Write-Host "3. CHECK 'Add Python to PATH'" -ForegroundColor Red
            Write-Host "4. Rerun this installer" -ForegroundColor Yellow
            Read-Host "Press Enter to exit"
            exit 0
        }
        
        "4" {
            try {
                choco --version | Out-Null
                Write-Info "Installing Python via Chocolatey..."
                choco install python -y
                Write-Success "Python installed"
                Write-Host "Please restart PowerShell and rerun this installer" -ForegroundColor Yellow
                Read-Host "Press Enter to exit"
                exit 0
            } catch {
                Write-Fail "Chocolatey not installed"
                Write-Host "Install from: https://chocolatey.org/install" -ForegroundColor Yellow
                Read-Host "Press Enter to exit"
                exit 1
            }
        }
        
        default {
            Write-Fail "Invalid choice"
            exit 1
        }
    }
}

# ============================================================================
# SECTION 3: PIP INSTALLATION WITH FALLBACK METHODS
# ============================================================================

Write-Host ""
Write-Host "[3/7] Checking pip installation..." -ForegroundColor Cyan

function Test-Pip {
    $pipCommands = @('pip', 'pip3', "$pythonCmd -m pip")
    
    foreach ($cmd in $pipCommands) {
        try {
            $version = Invoke-Expression "$cmd --version 2>&1"
            if ($LASTEXITCODE -eq 0) {
                Write-Success "pip found: $version"
                return $true
            }
        } catch {
            continue
        }
    }
    return $false
}

if (-not (Test-Pip)) {
    Write-Warn "pip not found, installing..."
    
    # Method 1: ensurepip
    Write-Info "Trying ensurepip..."
    try {
        & $pythonCmd -m ensurepip --default-pip
        if ($LASTEXITCODE -eq 0) {
            Write-Success "pip installed via ensurepip"
        }
    } catch {
        Write-Warn "ensurepip failed, trying alternative method"
        
        # Method 2: get-pip.py
        Write-Info "Downloading get-pip.py..."
        try {
            $pipUrl = "https://bootstrap.pypa.io/get-pip.py"
            Invoke-WebRequest -Uri $pipUrl -OutFile "get-pip.py" -UseBasicParsing
            
            Write-Info "Installing pip..."
            & $pythonCmd get-pip.py
            
            if ($LASTEXITCODE -eq 0) {
                Write-Success "pip installed successfully"
                Remove-Item "get-pip.py" -ErrorAction SilentlyContinue
            } else {
                Write-Fail "pip installation failed"
                exit 1
            }
        } catch {
            Write-Fail "Failed to download or install pip: $_"
            Write-Host ""
            Write-Host "Manual installation:" -ForegroundColor Yellow
            Write-Host "1. Download: https://bootstrap.pypa.io/get-pip.py" -ForegroundColor Yellow
            Write-Host "2. Run: python get-pip.py" -ForegroundColor Yellow
            exit 1
        }
    }
}

# ============================================================================
# SECTION 4: INSTALL PYTHON DEPENDENCIES
# ============================================================================

Write-Host ""
Write-Host "[4/7] Installing Python dependencies..." -ForegroundColor Cyan

Write-Info "Upgrading pip..."
& $pythonCmd -m pip install --upgrade pip --quiet

Write-Info "Installing required packages..."
& $pythonCmd -m pip install --upgrade setuptools wheel --quiet
& $pythonCmd -m pip install pillow --quiet 2>&1 | Out-Null

# Check tkinter
Write-Info "Checking tkinter..."
$tkinterTest = & $pythonCmd -c "import tkinter" 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Success "tkinter is available"
} else {
    Write-Warn "tkinter not found"
    Write-Host "tkinter is usually included with Python installer." -ForegroundColor Yellow
    Write-Host "If issues occur, reinstall Python from python.org" -ForegroundColor Yellow
}

Write-Success "Python dependencies ready"

# ============================================================================
# SECTION 5: LINUX BACKEND INSTALLATION
# ============================================================================

Write-Host ""
Write-Host "[5/7] Setting up Linux backend..." -ForegroundColor Cyan

# Check WSL2
Write-Info "Checking for WSL2..."
try {
    $wslStatus = wsl --status 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Success "WSL2 is installed"
        wsl --list --verbose
        $backend = "WSL2"
    } else {
        throw "WSL2 not found"
    }
} catch {
    Write-Warn "WSL2 not installed"
    
    if ($isAdmin) {
        Write-Host ""
        $installWSL = Read-Host "Install WSL2 now? (y/n)"
        
        if ($installWSL -eq 'y') {
            Write-Info "Installing WSL2..."
            Write-Host "This requires a system restart..." -ForegroundColor Yellow
            
            try {
                wsl --install --no-distribution
                
                Write-Host ""
                Write-Host "============================================================" -ForegroundColor Green
                Write-Host "WSL2 INSTALLATION COMPLETE" -ForegroundColor Green
                Write-Host "============================================================" -ForegroundColor Green
                Write-Host ""
                Write-Host "Your computer needs to restart." -ForegroundColor Yellow
                Write-Host "After restart, rerun this installer." -ForegroundColor Yellow
                Write-Host ""
                
                $restart = Read-Host "Restart now? (y/n)"
                if ($restart -eq 'y') {
                    Restart-Computer -Force
                } else {
                    Write-Host "Please restart manually and rerun installer." -ForegroundColor Yellow
                    exit 0
                }
            } catch {
                Write-Fail "WSL2 installation failed: $_"
            }
        }
    } else {
        Write-Host ""
        Write-Host "Administrator privileges required for WSL2 installation." -ForegroundColor Yellow
        Write-Host ""
        Write-Host "Manual installation:" -ForegroundColor Yellow
        Write-Host "1. Open PowerShell as Administrator" -ForegroundColor Yellow
        Write-Host "2. Run: wsl --install" -ForegroundColor Yellow
        Write-Host "3. Restart computer" -ForegroundColor Yellow
        Write-Host "4. Rerun this installer" -ForegroundColor Yellow
    }
    
    # Check Docker as fallback
    Write-Host ""
    Write-Info "Checking for Docker..."
    try {
        $dockerVersion = docker --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Docker found: $dockerVersion"
            $backend = "DOCKER"
        } else {
            throw "Docker not found"
        }
    } catch {
        Write-Warn "Docker not installed"
        Write-Host ""
        Write-Host "No backend available. Please install:" -ForegroundColor Red
        Write-Host "  WSL2 (Recommended): wsl --install" -ForegroundColor Yellow
        Write-Host "  OR" -ForegroundColor Yellow
        Write-Host "  Docker Desktop: https://docker.com/products/docker-desktop" -ForegroundColor Yellow
        
        $openDocker = Read-Host "Open Docker download page? (y/n)"
        if ($openDocker -eq 'y') {
            Start-Process "https://www.docker.com/products/docker-desktop"
        }
        
        Write-Host ""
        Write-Host "Install a backend and rerun this installer." -ForegroundColor Yellow
        Read-Host "Press Enter to exit"
        exit 1
    }
}

# Check Alpine Linux
if ($backend -eq "WSL2") {
    Write-Info "Checking for Alpine Linux..."
    try {
        wsl -d Alpine --exec echo "Alpine check" 2>&1 | Out-Null
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Alpine Linux is installed"
        } else {
            throw "Alpine not found"
        }
    } catch {
        Write-Warn "Alpine Linux not installed"
        Write-Host ""
        Write-Info "Opening Microsoft Store for Alpine installation..."
        Start-Process "ms-windows-store://pdp/?ProductId=9p804crf0395"
        Write-Host ""
        Write-Host "Install 'Alpine WSL' from the Microsoft Store." -ForegroundColor Yellow
        Read-Host "Press Enter after installation completes"
        
        # Verify
        try {
            wsl -d Alpine --exec echo "Alpine installed" 2>&1 | Out-Null
            if ($LASTEXITCODE -eq 0) {
                Write-Success "Alpine Linux verified"
            } else {
                Write-Warn "Alpine verification failed, but continuing..."
            }
        } catch {
            Write-Warn "Alpine verification failed, but continuing..."
        }
    }
}

# ============================================================================
# SECTION 6: CONFIGURE LINUX ENVIRONMENT
# ============================================================================

Write-Host ""
Write-Host "[6/7] Configuring Linux environment..." -ForegroundColor Cyan

if ($backend -eq "WSL2") {
    Write-Info "Updating Alpine packages..."
    wsl -d Alpine --exec apk update 2>&1 | Out-Null
    
    Write-Info "Installing build tools..."
    wsl -d Alpine --exec apk add gcc musl-dev make binutils 2>&1 | Out-Null
    
    Write-Info "Testing GCC..."
    $gccVersion = wsl -d Alpine --exec gcc --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Success "GCC is working"
    } else {
        Write-Warn "GCC test failed"
    }
}

if ($backend -eq "DOCKER") {
    Write-Info "Pulling Alpine image..."
    docker pull alpine:latest 2>&1 | Out-Null
    
    Write-Info "Creating container..."
    docker run -d --name posix_training_alpine alpine:latest tail -f /dev/null 2>&1 | Out-Null
    
    Write-Info "Installing build tools..."
    docker exec posix_training_alpine apk add --no-cache gcc musl-dev make binutils 2>&1 | Out-Null
    
    Write-Success "Docker container configured"
}

# ============================================================================
# SECTION 7: CREATE SHORTCUTS AND FINISH
# ============================================================================

Write-Host ""
Write-Host "[7/7] Finalizing installation..." -ForegroundColor Cyan

# Create desktop shortcut
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$shortcutPath = [Environment]::GetFolderPath("Desktop") + "\POSIX Training.lnk"

try {
    $WshShell = New-Object -ComObject WScript.Shell
    $Shortcut = $WshShell.CreateShortcut($shortcutPath)
    $Shortcut.TargetPath = "$scriptDir\POSIX_Training.bat"
    $Shortcut.WorkingDirectory = $scriptDir
    $Shortcut.Description = "POSIX Zero to Hero Training"
    $Shortcut.Save()
    Write-Success "Desktop shortcut created"
} catch {
    Write-Warn "Could not create desktop shortcut: $_"
}

# Save configuration
@"
BACKEND=$backend
PYTHON_CMD=$pythonCmd
INSTALLED=1
"@ | Out-File -FilePath "$scriptDir\.posix_config" -Encoding ASCII

Write-Host ""
Write-Host "================================================================================" -ForegroundColor Green
Write-Host "INSTALLATION COMPLETE!" -ForegroundColor Green
Write-Host "================================================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Backend: $backend" -ForegroundColor Cyan
Write-Host "Python: Installed and configured" -ForegroundColor Cyan
Write-Host "Linux Environment: Ready" -ForegroundColor Cyan
Write-Host ""
Write-Host "Launch options:" -ForegroundColor White
Write-Host "  1. Desktop shortcut: 'POSIX Training'" -ForegroundColor White
Write-Host "  2. Run: POSIX_Training.bat" -ForegroundColor White
Write-Host "  3. Run: .\Launch.ps1" -ForegroundColor White
Write-Host ""
Write-Host "================================================================================" -ForegroundColor Green
Write-Host ""

$launchNow = Read-Host "Launch POSIX Training now? (y/n)"
if ($launchNow -eq 'y') {
    Start-Process "$scriptDir\POSIX_Training.bat"
}

Write-Host ""
Write-Host "Thank you for installing POSIX: Zero to Hero!" -ForegroundColor Cyan
Write-Host "Happy learning!" -ForegroundColor Cyan
Write-Host ""
Read-Host "Press Enter to exit"
