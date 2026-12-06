"""Cursorify desktop GUI (PySide6)."""
import logging
import os
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QListWidget,
                               QListWidgetItem, QMainWindow, QMessageBox,
                               QPushButton, QVBoxLayout, QWidget)

from . import cursor_engine as engine
from . import themes

DARK_STYLE = """
QWidget { background:#1b1d26; color:#e8e8f0; font-size:14px; }
QListWidget { background:#232635; border-radius:10px; padding:6px; }
QPushButton { background:#3b6cf6; color:white; border:none; border-radius:8px; padding:8px 14px; }
QPushButton:hover { background:#5483ff; }
QPushButton#secondary { background:#343848; }
"""


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cursorify")
        self.resize(640, 420)
        self.dark = False

        root = QWidget()
        self.setCentralWidget(root)
        layout = QHBoxLayout(root)

        self.theme_list = QListWidget()
        for name in themes.theme_names():
            self.theme_list.addItem(QListWidgetItem(name))
        layout.addWidget(self.theme_list, 1)

        side = QVBoxLayout()
        title = QLabel("Cursorify")
        title.setStyleSheet("font-size:22px; font-weight:600;")
        self.preview = QLabel()
        self.preview.setFixedSize(128, 128)
        self.preview.setAlignment(Qt.AlignCenter)
        self.status = QLabel("Choose a theme to preview it.")
        self.status.setWordWrap(True)

        apply_btn = QPushButton("Apply theme")
        apply_btn.clicked.connect(self._apply)
        restore_btn = QPushButton("Restore default")
        restore_btn.setObjectName("secondary")
        restore_btn.clicked.connect(self._restore)
        mode_btn = QPushButton("Toggle dark / light")
        mode_btn.setObjectName("secondary")
        mode_btn.clicked.connect(self._toggle_dark)

        for w in (title, self.preview, self.status, apply_btn, restore_btn, mode_btn):
            side.addWidget(w)
        side.addStretch(1)
        layout.addLayout(side, 1)

        self.theme_list.currentRowChanged.connect(self._show_preview)
        self.theme_list.setCurrentRow(0)

    def _show_preview(self, row):
        if row < 0:
            return
        name = self.theme_list.item(row).text()
        rgba = themes.preview_rgba(name)
        image = QImage(rgba, themes.SIZE, themes.SIZE, themes.SIZE * 4,
                       QImage.Format.Format_RGBA8888).copy()
        pixmap = QPixmap.fromImage(image).scaled(
            128, 128, Qt.KeepAspectRatio, Qt.FastTransformation)
        self.preview.setPixmap(pixmap)

    def _selected(self):
        item = self.theme_list.currentItem()
        return item.text() if item else None

    def _apply(self):
        name = self._selected()
        if not name:
            return
        try:
            engine.apply_theme(name)
        except engine.CursorError as e:
            self._error(str(e))
            return
        except Exception as e:
            logging.exception("Apply failed")
            self._error(f"Could not apply the theme: {e}")
            return
        self.status.setText(f"Applied {name}. Your original cursors are backed up.")

    def _restore(self):
        answer = QMessageBox.question(
            self, "Restore default cursors",
            "This restores the cursor settings saved before Cursorify made its "
            "first change. If no usable backup exists, Windows default cursors "
            "are used instead. Continue?")
        if answer != QMessageBox.Yes:
            return
        try:
            source = engine.restore_default()
        except engine.CursorError as e:
            self._error(str(e))
            return
        except Exception as e:
            logging.exception("Restore failed")
            self._error(f"Could not restore cursors: {e}")
            return
        if source == "backup":
            self.status.setText("Original cursors restored from backup.")
        else:
            self.status.setText("No usable backup found; Windows default cursors restored.")

    def _toggle_dark(self):
        self.dark = not self.dark
        QApplication.instance().setStyleSheet(DARK_STYLE if self.dark else "")

    def _error(self, message):
        self.status.setText(message)
        QMessageBox.warning(self, "Cursorify", message)


def main():
    os.makedirs(engine.APPDATA, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        filename=os.path.join(engine.APPDATA, "cursorify.log"),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
