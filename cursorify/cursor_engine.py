"""Windows integration: back up, apply, and restore cursor settings.

Uses only the per-user registry hive (HKCU), so no administrator rights
are required, and only the cursor values listed below are touched.
"""
import json
import logging
import os
import sys

from . import themes

log = logging.getLogger("cursorify.engine")

APPDATA = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "Cursorify")
BACKUP_FILE = os.path.join(APPDATA, "backup.json")
THEMES_DIR = os.path.join(APPDATA, "themes")
REG_PATH = r"Control Panel\Cursors"
SCHEME_VALUES = ["Arrow", "Help", "AppStarting", "Wait", "Crosshair", "IBeam",
                 "NWPen", "No", "SizeNS", "SizeWE", "SizeNWSE", "SizeNESW",
                 "SizeAll", "UpArrow", "Hand", "Pin", "Person"]

SPI_SETCURSORS = 0x0057
SPIF_UPDATEINIFILE = 0x01
SPIF_SENDCHANGE = 0x02


class CursorError(Exception):
    """A user-facing error with a message safe to display."""


def _require_windows():
    if sys.platform != "win32":
        raise CursorError("Cursorify can only change cursors on Windows.")


def _atomic_write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp, path)


def _read_current():
    import winreg
    values = {}
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, REG_PATH, 0, winreg.KEY_READ) as key:
        for name in SCHEME_VALUES:
            try:
                values[name] = str(winreg.QueryValueEx(key, name)[0])
            except FileNotFoundError:
                values[name] = ""
    return values


def _write_values(values):
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, REG_PATH, 0, winreg.KEY_SET_VALUE) as key:
        for name in SCHEME_VALUES:
            path = values.get(name, "")
            if path:
                winreg.SetValueEx(key, name, 0, winreg.REG_SZ, path)
            else:
                try:
                    winreg.DeleteValue(key, name)  # empty = Windows default
                except FileNotFoundError:
                    pass


def _refresh():
    import ctypes
    ok = ctypes.windll.user32.SystemParametersInfoW(
        SPI_SETCURSORS, 0, None, SPIF_UPDATEINIFILE | SPIF_SENDCHANGE)
    if not ok:
        raise CursorError("Windows did not accept the cursor refresh request.")


def ensure_backup():
    """Save the original cursor configuration once. Never overwrites it."""
    if os.path.exists(BACKUP_FILE):
        return
    data = {"values": _read_current()}
    _atomic_write_json(BACKUP_FILE, data)
    log.info("Original cursor settings backed up to %s", BACKUP_FILE)


def apply_theme(theme_name):
    _require_windows()
    if theme_name not in themes.THEMES:
        raise CursorError(f"Unknown theme: {theme_name}")
    ensure_backup()
    folder = os.path.join(THEMES_DIR, theme_name.replace(" ", "_"))
    paths = themes.write_theme(theme_name, folder)  # validates every file
    previous = _read_current()
    try:
        _write_values(paths)
        _refresh()
    except Exception:
        log.exception("Applying %s failed; rolling back", theme_name)
        _write_values(previous)
        _refresh()
        raise
    log.info("Applied theme %s", theme_name)


def restore_default():
    """Restore the backed-up cursors, or Windows defaults if the backup is unusable."""
    _require_windows()
    source = "defaults"
    values = None
    if os.path.exists(BACKUP_FILE):
        try:
            with open(BACKUP_FILE, encoding="utf-8") as f:
                data = json.load(f)
            values = data["values"]
            if not isinstance(values, dict):
                raise ValueError("backup values are not a mapping")
            source = "backup"
        except (OSError, ValueError, KeyError) as e:
            log.warning("Backup unreadable (%s); moving it aside", e)
            try:
                os.replace(BACKUP_FILE, BACKUP_FILE + ".corrupt")
            except OSError:
                pass
            values = None
    if values is None:
        values = {}
    clean = {name: str(values.get(name, "")) for name in SCHEME_VALUES}
    _write_values(clean)
    _refresh()
    log.info("Cursors restored from %s", source)
    return source
