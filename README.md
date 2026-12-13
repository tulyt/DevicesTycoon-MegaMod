# Devices Tycoon — MegaMod v5 (Material Design 3)

A feature-rich **Material Design 3 (Material You)** in-game mod menu & unlocker for **Devices Tycoon** (PC / Steam WebView2 build), plus a complete **477 Real Company Names** pack.

> **Disclaimer:** This repository contains **zero original game files or assets**. The installer patches the user's own `www/assets.dat` locally and creates an automatic backup (`_mod_backup`) for one-click uninstall.

---

## Features / Возможности

### Material Design 3 UI
- **5 Material You accent themes** (Blue, Violet, Emerald, Amber, Rose) + **Dark / Light mode**
- **RU / EN language switcher** inside both the in-game panel and the installer
- **Expressive animations:** Material Ripple on click, staggered card transitions, spring switches, value pop animations, animated FAB & Snackbar toasts
- **Global search** across all cheat cards + **auto-save** of all toggles, theme, speed, and window position (`localStorage`)

### Gameplay Modules (8 Tabs)
- **Home (`Главная`):** One-click presets (**Market God** / **Easy Start**), Budget (+freeze), Research Points (+infinite), Fans, Clear Bank Loan, Zero Taxes & Salaries
- **Development (`Разработка`):**
  - Instant Development (manual button + auto toggle)
  - **10/10 Critic Rating** for any device (patches `_readReviewRating` directly)
  - **Editor Unlocker (2008+):** Unlock all future components (2008–2030+) from day one, Zero unit cost (`$0`), unlock editor styles/colors
  - Subtract remaining development bubbles (`-50 / -500 / = 0`)
- **My Devices (`Мои девайсы`):** Live editor for every released smartphone, tablet, laptop, console, TV, watch, CPU/GPU (`+1M sales`, `10★ + 100 hype`, or boost all devices at once)
- **Research (`Исследования`):** Unlock all **506** researches to max level, make all researches cost `$0 / 0 RP`, or upgrade individual items with live localized names
- **Market (`Рынок`):** Free shops & upgrades, `$0` stocks, R&D income boost, **Competitors Control** (view Top-20, weaken rivals `÷10`, crush rivals to `1`)
- **Social / OS (`Соцсети/ОС`):** Viral social boost, `MyOSRating = 100`, presentation popularity & fans, free marketing (`100%` discount), live company stats
- **Office / World (`Офис/Мир`):** Unlock all **40** company perks, max skills (`100`), `+20` staff, all offices, game speed (`x1–x20`), date travel (`±1 year`, `+1 month`)
- **Variables (`Переменные`):** Live `globalVars` search & editor

---

## Installation / Установка

### Option 1: Standalone `.exe` Installer (Recommended)
1. Download `DevicesTycoon_MegaMod_Installer.exe` and `real_companies.txt` from **[Releases](../../releases)**.
2. Run `DevicesTycoon_MegaMod_Installer.exe`, select your game folder (where `Devices Tycoon.exe` is located), and click **Install MegaMod v5**.
3. Launch the game and press **`F2`** (or **`Insert`**) to open the panel.
4. To uninstall, run the installer again and click **Uninstall Mod (Restore)**.

### Option 2: Run from Python source
```bash
python installer_v5.py
```

### Real Company Names (477 Brands)
1. Open the in-game **Company Editor** (`Редактор компаний`).
2. Click **Load from file** (`Загрузить из файла`) and select `real_companies.txt`.
3. Click **Apply** (`Применить`).

---

## Building the `.exe`
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "DevicesTycoon_MegaMod_Installer" installer_v5.py
```

## License
MIT License.
