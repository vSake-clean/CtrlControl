# CtrlControl

**Polski** | [English](README.en.md)

Małe okienko „Skopiowane!” w prawym dolnym rogu ekranu, gdy zmieni się schowek (Ctrl+C).
Python + PySide6, działa na Waylandzie (KDE) - schowek pilnuje `wl-paste --watch`, okno idzie przez XWayland.

## Zrzuty ekranu

![Toast](docs/screenshot.png)

## Uruchomienie

```bash
python3 -m venv .venv && .venv/bin/pip install PySide6
./ctrlcontrol.sh
```

Wymaga `wl-paste` (pakiet `wl-clipboard`; skrypt szuka go w `.wlc/root/usr/bin/`).
