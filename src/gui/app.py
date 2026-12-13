"""Tkinter GUI installer for Devices Tycoon MegaMod v5 (RU / EN)."""

import tkinter as tk
from tkinter import filedialog, messagebox

from src.patcher.c3ab import auto_find_game, install_mod, uninstall_mod

GUI_TEXTS = {
    "ru": {
        "title": "Devices Tycoon — MegaMod v5 (Material 3) Installer",
        "sub": "Material Design 3 чит-панель • 10/10 звёзд • Компоненты 2008+ • RU/EN",
        "folder": "Папка с игрой (где лежит Devices Tycoon.exe):",
        "browse": "Обзор...",
        "browse_title": "Выберите папку с игрой Devices Tycoon",
        "ready": "Готов к установке. Перед патчем создаётся автоматический бэкап.",
        "install": "Установить MegaMod v5",
        "uninstall": "Удалить мод (откат)",
        "done_status": "Успешно установлено! Откройте игру и нажмите F2.",
        "done_title": "Готово",
        "restored_status": "Оригинал восстановлен.",
        "restored_title": "Откат выполнен",
        "err_title": "Ошибка",
        "lang_btn": "EN",
    },
    "en": {
        "title": "Devices Tycoon — MegaMod v5 (Material 3) Installer",
        "sub": "Material Design 3 Cheat Panel • 10/10 Stars • 2008+ Unlocker • RU/EN",
        "folder": "Game folder (where Devices Tycoon.exe is located):",
        "browse": "Browse...",
        "browse_title": "Select Devices Tycoon game folder",
        "ready": "Ready to install. An automatic backup is created before patching.",
        "install": "Install MegaMod v5",
        "uninstall": "Uninstall Mod (Restore)",
        "done_status": "Installed successfully! Launch the game and press F2.",
        "done_title": "Success",
        "restored_status": "Original game files restored.",
        "restored_title": "Restored",
        "err_title": "Error",
        "lang_btn": "RU",
    },
}


def run_gui() -> None:
    lang = ["ru"]
    root = tk.Tk()
    root.geometry("560x300")
    root.configure(bg="#111318")
    root.resizable(False, False)

    top_bar = tk.Frame(root, bg="#111318")
    top_bar.pack(fill="x", padx=18, pady=(14, 0))
    tk.Label(
        top_bar,
        text="Devices Tycoon — MegaMod v5",
        font=("Segoe UI", 15, "bold"),
        fg="#a8c7fa",
        bg="#111318",
    ).pack(side="left")
    lang_btn = tk.Button(
        top_bar,
        text="EN",
        font=("Segoe UI", 9, "bold"),
        bg="#232730",
        fg="#a8c7fa",
        relief="flat",
        padx=10,
        pady=3,
        cursor="hand2",
    )
    lang_btn.pack(side="right")

    sub_lbl = tk.Label(root, font=("Segoe UI", 9), fg="#9da4b4", bg="#111318")
    sub_lbl.pack(pady=(4, 14))

    frm = tk.Frame(root, bg="#191c22", padx=12, pady=12)
    frm.pack(fill="x", padx=20)
    folder_lbl = tk.Label(frm, font=("Segoe UI", 10), fg="#e3e2e6", bg="#191c22")
    folder_lbl.pack(anchor="w")

    path_var = tk.StringVar(value=auto_find_game())
    row = tk.Frame(frm, bg="#191c22")
    row.pack(fill="x", pady=(6, 0))
    tk.Entry(
        row,
        textvariable=path_var,
        font=("Segoe UI", 10),
        bg="#232730",
        fg="#e3e2e6",
        insertbackground="#a8c7fa",
        relief="flat",
    ).pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 8))

    def browse():
        d = filedialog.askdirectory(title=GUI_TEXTS[lang[0]]["browse_title"])
        if d:
            path_var.set(d)

    browse_btn = tk.Button(
        row, command=browse, bg="#2c313c", fg="#e3e2e6", relief="flat", padx=12, pady=4, cursor="hand2"
    )
    browse_btn.pack(side="right")

    status_var = tk.StringVar()
    tk.Label(
        root, textvariable=status_var, font=("Segoe UI", 9), fg="#9da4b4", bg="#111318", wraplength=510
    ).pack(pady=(12, 8))

    btns = tk.Frame(root, bg="#111318")
    btns.pack(pady=4)

    def do_install():
        t = GUI_TEXTS[lang[0]]
        try:
            msg = install_mod(path_var.get().strip(), lang[0])
            status_var.set(t["done_status"])
            messagebox.showinfo(t["done_title"], msg)
        except Exception as e:
            messagebox.showerror(t["err_title"], str(e))

    def do_uninstall():
        t = GUI_TEXTS[lang[0]]
        try:
            msg = uninstall_mod(path_var.get().strip(), lang[0])
            status_var.set(t["restored_status"])
            messagebox.showinfo(t["restored_title"], msg)
        except Exception as e:
            messagebox.showerror(t["err_title"], str(e))

    inst_btn = tk.Button(
        btns,
        command=do_install,
        font=("Segoe UI", 10, "bold"),
        bg="#0842a0",
        fg="#d3e3fd",
        relief="flat",
        padx=18,
        pady=8,
        cursor="hand2",
    )
    inst_btn.pack(side="left", padx=8)
    uninst_btn = tk.Button(
        btns,
        command=do_uninstall,
        font=("Segoe UI", 10),
        bg="#232730",
        fg="#e3e2e6",
        relief="flat",
        padx=14,
        pady=8,
        cursor="hand2",
    )
    uninst_btn.pack(side="left", padx=8)

    def apply_gui_lang():
        t = GUI_TEXTS[lang[0]]
        root.title(t["title"])
        sub_lbl.config(text=t["sub"])
        folder_lbl.config(text=t["folder"])
        browse_btn.config(text=t["browse"])
        status_var.set(t["ready"])
        inst_btn.config(text=t["install"])
        uninst_btn.config(text=t["uninstall"])
        lang_btn.config(text=t["lang_btn"])

    def toggle_lang():
        lang[0] = "en" if lang[0] == "ru" else "ru"
        apply_gui_lang()

    lang_btn.config(command=toggle_lang)
    apply_gui_lang()
    root.mainloop()
