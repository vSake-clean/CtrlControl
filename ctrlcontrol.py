#!/usr/bin/env python3
"""Pokazuje małe okienko "Skopiowane!" w prawym dolnym rogu, gdy zmieni się schowek."""
import os
import sys

# Na Waylandzie okno nie może samo ustawić swojej pozycji, więc działamy przez XWayland
os.environ.setdefault("QT_QPA_PLATFORM", "xcb")

from PySide6.QtCore import QProcess, QPropertyAnimation, Qt, QTimer
from PySide6.QtGui import QColor, QFont, QPainter
from PySide6.QtWidgets import QApplication, QWidget

TEXT = "Skopiowane!"
SHOW_MS = 1200
FADE_MS = 250
MARGIN = 24


class Toast(QWidget):
    def __init__(self):
        super().__init__(None, Qt.ToolTip | Qt.FramelessWindowHint
                         | Qt.WindowStaysOnTopHint | Qt.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)

        font = QFont()
        font.setPointSize(11)
        font.setBold(True)
        self.setFont(font)
        w = self.fontMetrics().horizontalAdvance(TEXT) + 36
        self.setFixedSize(w, 40)

        self.hide_timer = QTimer(self, singleShot=True, timeout=self.fade_out)
        self.anim = QPropertyAnimation(self, b"windowOpacity", self)
        self.anim.finished.connect(self._anim_done)

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(30, 30, 30, 230))
        p.drawRoundedRect(self.rect(), 10, 10)
        p.setPen(QColor(255, 255, 255))
        p.drawText(self.rect(), Qt.AlignCenter, TEXT)

    def popup(self):
        geo = QApplication.primaryScreen().availableGeometry()
        self.move(geo.right() - self.width() - MARGIN, geo.bottom() - self.height() - MARGIN)
        self.anim.stop()
        self.setWindowOpacity(1.0)
        self.show()
        self.raise_()
        self.hide_timer.start(SHOW_MS)

    def fade_out(self):
        self.anim.setDuration(FADE_MS)
        self.anim.setStartValue(1.0)
        self.anim.setEndValue(0.0)
        self.anim.start()

    def _anim_done(self):
        if self.windowOpacity() == 0.0:
            self.hide()


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    toast = Toast()

    # Jedno kopiowanie potrafi wywołać kilka sygnałów naraz, więc je sklejamy
    debounce = QTimer(singleShot=True, interval=150, timeout=toast.popup)

    # Na Waylandzie aplikacja w tle nie widzi zmian schowka, więc pilnuje go wl-paste.
    # Patrzy tylko na schowek (Ctrl+C), a nie na zaznaczenie myszką.
    wl_paste = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".wlc/root/usr/bin/wl-paste")
    watcher = QProcess(app)
    ready = False  # wl-paste --watch zgłasza też obecną zawartość przy starcie

    def on_output():
        watcher.readAllStandardOutput()
        if ready:
            debounce.start()

    def set_ready():
        nonlocal ready
        ready = True

    watcher.readyReadStandardOutput.connect(on_output)
    watcher.start(wl_paste, ["--watch", "echo"])
    QTimer.singleShot(500, set_ready)
    app.aboutToQuit.connect(watcher.kill)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
