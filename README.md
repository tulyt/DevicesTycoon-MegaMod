<p align="center">
  <img src="docs/banner.svg" alt="Devices Tycoon MegaMod v5 Banner" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/tulyt/DevicesTycoon-MegaMod/releases"><img src="https://img.shields.io/github/v/release/tulyt/DevicesTycoon-MegaMod?style=for-the-badge&color=0842a0&label=Release" alt="Release" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-6dd58c?style=for-the-badge" alt="License" /></a>
  <img src="https://img.shields.io/badge/UI-Material%20Design%203-d0bcff?style=for-the-badge" alt="Material Design 3" />
  <img src="https://img.shields.io/badge/Languages-RU%20%7C%20EN-ffb77c?style=for-the-badge" alt="Languages" />
  <img src="https://img.shields.io/badge/Game-Devices%20Tycoon%20PC-3b82f6?style=for-the-badge" alt="Devices Tycoon PC" />
</p>

<p align="center">
  <b>Material Design 3 (Material You)</b> in-game mod menu, 2008+ component unlocker, guaranteed 10/10 critic rating patch, and <b>477 Real Company Names</b> for <b>Devices Tycoon</b> (PC / Steam WebView2).
</p>

---

> [!NOTE]
> This repository contains **zero original game files or assets**. The installer patches your own local `www/assets.dat` and automatically creates a `_mod_backup` folder for one-click uninstall.

## Features / Возможности

| Tab / Вкладка | What's Inside / Что внутри |
| :--- | :--- |
| **Home (`Главная`)** | One-click presets (**Market God**, **Easy Start**), Budget (+freeze), Research Points (+infinite), Fans, Clear Bank Loan, Zero Taxes & Salaries |
| **Development (`Разработка`)** | Instant development (manual + auto), guaranteed **10/10 critic stars**, **Editor Unlocker (2008–2030+ components from day one)**, `$0` unit cost, bubble reducer |
| **My Devices (`Мои девайсы`)** | Live editor for every released smartphone, tablet, laptop, console, TV, watch, CPU/GPU (`+1M sales`, `10★ + 100 hype`, or boost all at once) |
| **Research (`Исследования`)** | Unlock all **506** researches to max level, set all research costs to `$0 / 0 RP`, or selectively upgrade with live names |
| **Market (`Рынок`)** | Free shops & upgrades, `$0` stocks, R&D income boost, **Competitors Control** (Top-20 view, weaken rivals `÷10`, crush rivals to `1`) |
| **Social / OS (`Соцсети/ОС`)** | Viral social boost, `MyOSRating = 100`, presentation popularity & fans, free marketing (`100%` off), live company dashboard |
| **Office / World (`Офис/Мир`)** | Unlock all **40** company perks, max skills (`100`), `+20` staff, all offices, game speed (`x1–x20`), date travel (`±1 yr`, `+1 mo`) |
| **Variables (`Переменные`)** | Live `globalVars` search and real-time editor |

### Material Design 3 & UX
- **5 Material You accent palettes** (Blue, Violet, Emerald, Amber, Rose) + **Dark / Light mode**
- **Expressive animations:** Material Ripple waves, staggered card reveal, spring switches, pop counters, animated FAB & Snackbar toasts
- **RU / EN switcher** in both the in-game panel and the `.exe` installer
- **Global search** across all cards + **auto-save** (`localStorage`)

---

## Quick Start / Установка

### 1. Standalone `.exe` Installer (Recommended)
1. Download `DevicesTycoon_MegaMod_Installer.exe` and `real_companies.txt` from **[Releases](https://github.com/tulyt/DevicesTycoon-MegaMod/releases)**.
2. Run `DevicesTycoon_MegaMod_Installer.exe`, select your **Devices Tycoon** folder, and click **Install MegaMod v5**.
3. Launch the game and press **`F2`** (or **`Insert`**) to toggle the panel.
4. To restore the original game anytime, run the installer and click **Uninstall Mod (Restore)**.

### 2. Real Company Names (477 Brands)
1. In the game's main menu, open **Company Editor** (`Редактор компаний`).
2. Click **Load from file** (`Загрузить из файла`) and choose `data/real_companies.txt` (or the file from Releases).
3. Click **Apply** (`Применить`).

<details>
<summary><b>Run from source / Build .exe yourself</b></summary>

```powershell
# Run GUI installer from source
python main.py

# Or install via CLI
python main.py --install "C:\Path\To\Devices Tycoon"

# Build standalone .exe
.\scripts\build_exe.ps1
```

</details>

---

## Project Structure

```text
DevicesTycoon-MegaMod/
├── main.py                     # CLI & GUI entry point
├── src/
│   ├── gui/
│   │   └── app.py              # Tkinter installer GUI (RU / EN)
│   ├── patcher/
│   │   └── c3ab.py             # Construct 3 c3ab binary patcher & backup
│   └── panel/
│       └── cheat_panel.html    # Material Design 3 in-game mod menu (HTML/CSS/JS)
├── data/
│   └── real_companies.txt      # 477 real company names for Company Editor
├── scripts/
│   └── build_exe.ps1           # PyInstaller one-file build script
├── docs/
│   └── banner.svg              # Repository header banner
├── CHANGELOG.md
└── LICENSE
```

---

## License
Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.
