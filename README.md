# Simple QR Code App

A lightweight, offline QR code generator and reader built with Python and Tkinter.  
Works on Windows, macOS, and Linux.

## Quick Start

```bash
git clone https://github.com/youruser/simple-qr-code-app.git
cd simple-qr-code-app
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python qr-code-app.py
```

## End‑User Guide

- **Generate a QR Code** – Type text or a URL, click **Generate QR Code**.  
  The image appears below; click **Save QR Code** to export as PNG.
- **Read from Camera** – Click **Read QR Code from Camera** and point the webcam at a QR code.  
  The decoded data pops up; press **q** to stop the camera.

## Developer Guide

### Project layout

```
qr-code-app.py          # Main application
requirements.txt        # Python dependencies
```

### Dependencies

```text
opencv-python
pillow
qrcode[pil]
```

> `tkinter` is bundled with Python on Windows/macOS.  
> On Linux you may need `python3-tk`.

### Building a standalone executable

Use the build script for your OS — it creates a disposable venv, installs
pinned dependencies, and runs PyInstaller against `qr-code-app.spec` (never
`pyinstaller --onefile qr-code-app.py` directly: that skips the hidden
imports and the macOS camera permission declared in the spec, producing a
binary that crashes when generating a QR code and/or can't access the
camera on macOS).

**Linux / macOS**

```bash
chmod +x build.sh   # first time only
./build.sh
```

**Windows** (PowerShell)

```powershell
powershell -ExecutionPolicy Bypass -File build.ps1
```

PyInstaller does not cross-compile — run the matching script **on each
target OS** to get that OS's executable:

| OS | Output |
|---|---|
| Linux | `dist/qr-code-app_Linux` |
| macOS | `dist/QR Code App.app` (+ `dist/QR-Code-App_macOS.zip`) |
| Windows | `dist\qr-code-app_Windows.exe` |

### Running the built executable

- **Linux**: `chmod +x qr-code-app_Linux && ./qr-code-app_Linux` (the `+x`
  bit is often lost when copying over USB/SMB).
- **macOS**: double-click `QR Code App.app`. Since the app isn't
  notarized/signed, Gatekeeper will block it the first time — right-click
  (or Control-click) → **Open** → **Open** to confirm once; after that it
  launches normally. If the camera doesn't prompt for permission the first
  time, check **System Settings → Privacy & Security → Camera**.
- **Windows**: double-click `qr-code-app_Windows.exe`. Being unsigned,
  SmartScreen may show "Windows protected your PC" — click **More info** →
  **Run anyway**.

## Air-gapped / offline deployment

The app itself makes no network calls, and the PyInstaller onefile build
already embeds the Python interpreter, Tk/Tcl runtime, and all third-party
dependencies (OpenCV, Pillow, qrcode) into a single executable. The target
machine does **not** need Python, `python3-tk`, or any system OpenCV/Qt
libraries installed — only internet access on the **build** machine is
required (to `pip install` dependencies), not on the machine that will
actually run the app.

To ship to an air-gapped device:

1. On a machine with internet access, matching the target OS, run
   `./build.sh` (Linux/macOS) or `build.ps1` (Windows) — see above.
   - Linux: build on the oldest glibc version you need to support (e.g. an
     Ubuntu 22.04 VM/container), since PyInstaller binaries aren't
     forward-compatible with older glibc than the build machine's.
   - Windows/macOS: build natively on that OS.
2. Copy the resulting file/bundle from `dist/` to the target device via USB
   or other offline media — no installer is required, it's a single
   executable (on macOS, the `.app` bundle from the spec).
3. Before mass deployment, test the binary on a clean machine of the same OS
   that has no dev tools installed, to confirm nothing was missed.

## Contributing

1. Fork the repository.  
2. Create a topic branch: `git checkout -b feat/…`.  
3. Run the app and any tests you add.  
4. Open a pull request.

## License

MIT © 2026 Simple QR Code App