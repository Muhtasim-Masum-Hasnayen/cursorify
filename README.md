# Cursorify

Customize your Windows mouse cursors with curated themes: Midnight, Minimal White, Neon, Pixel, and Bangladesh Edition.

## Features
- Browse and preview cursor themes without touching Windows settings
- One-click apply, with the original cursors backed up first
- One-click restore of the original cursors (or Windows defaults if no backup exists)
- Only per-user cursor registry values (`HKCU\Control Panel\Cursors`) are changed; no administrator rights needed
- Cursor files are generated and validated locally; nothing is downloaded

## Requirements
- Windows 10 or Windows 11
- Python 3.10+ (only if running from source)

## Run from source
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m cursorify.app
```

## Build a portable EXE
```
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name Cursorify cursorify/app.py
```
The output is `dist\Cursorify.exe`. Cursor files are generated at runtime, so no extra assets need bundling.

## Where things are stored
- Backup: `%APPDATA%\Cursorify\backup.json`
- Generated themes: `%APPDATA%\Cursorify\themes\`
- Log: `%APPDATA%\Cursorify\cursorify.log`

## Uninstalling
Remove the app, then delete `%APPDATA%\Cursorify`. Restore default cursors from the app before deleting the backup, otherwise your custom cursors stay active.

## Troubleshooting
- **Cursors did not change:** some apps and full-screen games ignore system cursors. Sign out and back in if the change does not appear.
- **"No usable backup found":** the backup was missing or corrupt. Windows defaults are applied instead, and the bad file is kept as `backup.json.corrupt`.
- **Preview works but Apply fails on Linux or macOS:** Apply only works on Windows.

## Current limitations
- All 17 cursor roles currently use the same arrow shape, colored per theme. Distinct artwork for hand, text, and resize shapes is planned.
- No installer or GitHub Actions build yet.

## Contributing
Pull requests are welcome. Please keep changes to the registry logic small and tested.

## License
MIT
