<p align="center">
  <img src="assets/banner.svg" alt="Cursorify banner" width="100%"/>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-7cf5ff?style=for-the-badge"/></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white"/>
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img alt="PySide6" src="https://img.shields.io/badge/GUI-PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white"/>
  <img alt="Status" src="https://img.shields.io/badge/status-v0.1%20alpha-ff7cf0?style=for-the-badge"/>
</p>

<p align="center">
  <a href="https://readme-typing-svg.demolab.com">
    <img alt="Typing animation" src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&duration=3000&pause=1000&color=7CF5FF&center=true&vCenter=true&width=700&lines=Give+your+mouse+a+new+personality;Midnight%2C+Neon%2C+Pixel%2C+Bangladesh+Edition;One-click+apply+%E2%80%A2+One-click+restore"/>
  </a>
</p>

---

## ✨ Overview

**Cursorify** is a lightweight, beginner-friendly Windows app for customizing your mouse cursors. Browse themes, preview every cursor state, apply a theme in one click, and go back to your original cursors whenever you want.

It is built with Python and PySide6. It only changes the per-user cursor settings, backs up your original setup before the first change, and never downloads anything.

## 🎨 Themes

| Theme | Style | Fill | Outline |
|---|---|---|---|
| **Midnight** | Elegant dark | `#181824` | `#E6E6FF` |
| **Minimal White** | Clean and crisp | `#FFFFFF` | `#282828` |
| **Neon** | Bright and futuristic | `#00FFC8` | `#FF00C8` |
| **Pixel** | Retro arcade | `#FFDC00` | `#000000` |
| **Bangladesh Edition** | Red-and-green inspired | `#006A4E` | `#F42A41` |

Each theme covers all 17 Windows cursor roles: Normal Select, Help, Working in Background, Busy, Precision, Text Select, Handwriting, Unavailable, Vertical / Horizontal / Diagonal Resize, Move, Alternate Select, Link, Location, and Person Select.

## 🚀 Features

- 🖼️ **Live preview**: browse themes without touching your Windows settings
- ⚡ **One-click apply**: your original cursors are backed up first
- ↩️ **One-click restore**: returns to your backup, or to Windows defaults if the backup is missing or corrupt
- 🛡️ **Safe by design**: only `HKCU\Control Panel\Cursors` is changed, so no administrator rights are needed
- 🔒 **Nothing downloaded**: cursor files are generated and validated on your machine
- 🌗 **Dark / light mode** toggle in the app
- 🪶 **Lightweight**: one small Python package with a single GUI dependency

## 📸 Screenshots

> Screenshots will be added to [`docs/screenshots/`](docs/screenshots). To add yours, take a screenshot of the app and save it there as `dashboard.png`, `preview.png`, and `dark-mode.png`. Then reference them in this section with:
>
> `![Dashboard](docs/screenshots/dashboard.png)`

## 🛠️ Requirements

- Windows 10 or Windows 11
- Python 3.10 or newer (only if you run from source)

## 📦 Installation

### Run from source

```powershell
git clone https://github.com/Muhtasim-Masum-Hasnayen/cursorify.git
cd cursorify
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
python -m cursorify.app
```

> **PowerShell error?** If you see *"running scripts is disabled on this system"*, use `.venv\Scripts\activate.bat` from Command Prompt (`cmd`), or run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once in PowerShell.

### Portable EXE

```powershell
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name Cursorify cursorify/app.py
```

The file is written to `dist\Cursorify.exe`. Cursor files are generated at runtime, so no extra assets need bundling.

## 📖 Usage

1. Open Cursorify.
2. Pick a theme from the list. The preview updates immediately.
3. Click **Apply theme**. Your original cursors are backed up the first time.
4. To go back, click **Restore default** and confirm.

## 🗂️ Where things are stored

| Item | Location |
|---|---|
| Original cursor backup | `%APPDATA%\Cursorify\backup.json` |
| Generated theme files | `%APPDATA%\Cursorify\themes\` |
| Log file | `%APPDATA%\Cursorify\cursorify.log` |

## 🧹 Uninstalling

1. Open Cursorify and click **Restore default**. This step matters, because otherwise your custom cursors stay active after the app is gone.
2. Delete the app or the source folder.
3. Optionally delete `%APPDATA%\Cursorify` to remove the backup, themes, and log.

## 🩺 Troubleshooting

<details>
<summary><b>Cursors did not change</b></summary>

Some apps and full-screen games ignore system cursors. Sign out and back in if the change still does not appear.
</details>

<details>
<summary><b>"No usable backup found"</b></summary>

The backup was missing or corrupt, so Windows default cursors were applied. A damaged file is kept as `backup.json.corrupt` so nothing is lost silently.
</details>

<details>
<summary><b>PowerShell says scripts are disabled</b></summary>

Use `.venv\Scripts\activate.bat` from Command Prompt, or set the execution policy as shown in the Installation section.
</details>

<details>
<summary><b>Apply does nothing on Linux or macOS</b></summary>

Applying themes only works on Windows. Previews still work on other systems.
</details>

## 🗺️ Roadmap

- [x] Five themes with generated `.cur` files
- [x] Backup, apply, and restore
- [x] Dark / light mode
- [ ] Distinct artwork for hand, text, and resize cursors
- [ ] Animated `.ani` cursor support
- [ ] Settings page (start minimized, default theme)
- [ ] Inno Setup installer (`Cursorify-Setup.exe`)
- [ ] GitHub Actions workflow that builds the EXE on every release

## 🤝 Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for details. Please keep changes to the registry logic small and tested on Windows.

## 👤 Author

**Muhtasim Masum Hasnayen**
Computer Science & Engineering graduate, United International University
Trainee STQA Engineer, Center for Development of IT Professionals (CDIP)

- 🐙 GitHub: [Muhtasim Masum Hasnayen](https://github.com/Muhtasim-Masum-Hasnayen)
- 🌐 Portfolio: [PORTFOLIO](https://my-portfolio-iota-taupe-53.vercel.app/)
- 💼 LinkedIn: [Muhtasim Masum Hasnayen](https://www.linkedin.com/in/muhtasim-masum-hasnayen-048517273/)
- ✉️ Email: hasnayenmasum@gmail.com

## 📄 License

Released under the [MIT License](LICENSE).

---

<p align="center">If you like Cursorify, please give it a ⭐ on GitHub.</p>
