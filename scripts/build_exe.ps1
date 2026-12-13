# Build standalone Windows .exe installer using PyInstaller
pip install --quiet pyinstaller
python -m PyInstaller --onefile --windowed `
  --name "DevicesTycoon_MegaMod_Installer" `
  --add-data "src/panel/cheat_panel.html;src/panel" `
  main.py
Write-Host "Built dist/DevicesTycoon_MegaMod_Installer.exe" -ForegroundColor Green
