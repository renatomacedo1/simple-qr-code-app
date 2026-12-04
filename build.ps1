# Builds the standalone .exe for Windows.
# Always creates a fresh build venv so no stale/broken environment leaks in.
$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

$VenvDir = ".build-venv"

Write-Host "Creating a clean build environment ..."
if (Test-Path $VenvDir) { Remove-Item -Recurse -Force $VenvDir }
python -m venv $VenvDir

$PyExe          = Join-Path $VenvDir "Scripts\python.exe"
$PipExe         = Join-Path $VenvDir "Scripts\pip.exe"
$PyInstallerExe = Join-Path $VenvDir "Scripts\pyinstaller.exe"

& $PyExe -c "import tkinter" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Error "tkinter is not available in this Python install. Reinstall Python from python.org with the 'tcl/tk' option enabled."
    Remove-Item -Recurse -Force $VenvDir
    exit 1
}

Write-Host "Installing dependencies ..."
& $PipExe install --upgrade pip | Out-Null
& $PipExe install -r requirements.txt pyinstaller

Write-Host "Cleaning previous build artifacts ..."
Remove-Item -Recurse -Force build, dist -ErrorAction SilentlyContinue

Write-Host "Building with PyInstaller ..."
& $PyInstallerExe --clean --noconfirm qr-code-app.spec

Move-Item -Force "dist\qr-code-app.exe" "dist\qr-code-app_Windows.exe"
Write-Host ""
Write-Host "Build complete: dist\qr-code-app_Windows.exe"

Remove-Item -Recurse -Force $VenvDir
