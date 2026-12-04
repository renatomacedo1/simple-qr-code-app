#!/usr/bin/env bash
# Builds the standalone executable for the current OS (Linux or macOS).
# Always creates a fresh build venv so no stale/broken environment leaks in.
set -euo pipefail
cd "$(dirname "$0")"

OS="$(uname -s)"
VENV_DIR=".build-venv"

echo "Creating a clean build environment ..."
rm -rf "$VENV_DIR"
python3 -m venv "$VENV_DIR"

if ! "$VENV_DIR/bin/python3" -c "import tkinter" >/dev/null 2>&1; then
    echo "ERROR: tkinter is not available for this Python install." >&2
    if [ "$OS" = "Linux" ]; then
        echo "Install it first, e.g.: sudo apt install python3-tk" >&2
    else
        echo "Reinstall Python from python.org with Tcl/Tk support." >&2
    fi
    rm -rf "$VENV_DIR"
    exit 1
fi

echo "Installing dependencies ..."
"$VENV_DIR/bin/pip" install --upgrade pip >/dev/null
"$VENV_DIR/bin/pip" install -r requirements.txt pyinstaller

echo "Cleaning previous build artifacts ..."
rm -rf build dist

echo "Building with PyInstaller ..."
"$VENV_DIR/bin/pyinstaller" --clean --noconfirm qr-code-app.spec

case "$OS" in
    Linux)
        mv dist/qr-code-app dist/qr-code-app_Linux
        echo
        echo "Build complete: dist/qr-code-app_Linux"
        ;;
    Darwin)
        echo
        echo "Zipping app bundle for transfer ..."
        (cd dist && zip -r -q "QR-Code-App_macOS.zip" "QR Code App.app")
        echo "Build complete: dist/QR Code App.app (also zipped as dist/QR-Code-App_macOS.zip)"
        ;;
    *)
        echo "Unsupported OS: $OS" >&2
        rm -rf "$VENV_DIR"
        exit 1
        ;;
esac

rm -rf "$VENV_DIR"
