# CtrlControl

[Polski](README.md) | **English**

A small "Copied!" popup in the bottom-right corner of the screen whenever the clipboard changes (Ctrl+C).
Python + PySide6, works on Wayland (KDE) - the clipboard is watched by `wl-paste --watch`, the window goes through XWayland.

## Screenshots

![Toast](docs/screenshot.png)

## Running

```bash
python3 -m venv .venv && .venv/bin/pip install PySide6
./ctrlcontrol.sh
```

Requires `wl-paste` (the `wl-clipboard` package; the script looks for it in `.wlc/root/usr/bin/`).
