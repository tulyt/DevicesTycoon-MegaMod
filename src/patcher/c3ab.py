"""Construct 3 Asset Bundle (c3ab) patcher & backup manager for Devices Tycoon."""

import os
import re
import struct
import sys


def _resource_path(rel_path: str) -> str:
    base = getattr(sys, "_MEIPASS", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    return os.path.join(base, rel_path)


def load_panel_payload() -> str:
    panel_path = _resource_path(os.path.join("src", "panel", "cheat_panel.html"))
    with open(panel_path, "r", encoding="utf-8") as f:
        return "\n" + f.read()


def auto_find_game() -> str:
    candidates = [
        os.getcwd(),
        os.path.dirname(os.path.abspath(sys.argv[0])),
        r"C:\Program Files (x86)\Steam\steamapps\common\Devices Tycoon",
        r"C:\Program Files\Steam\steamapps\common\Devices Tycoon",
        r"D:\SteamLibrary\steamapps\common\Devices Tycoon",
    ]
    for c in candidates:
        if os.path.isfile(os.path.join(c, "www", "assets.dat")):
            return c
    return ""


def install_mod(game_dir: str, lang: str = "ru") -> str:
    dat_path = os.path.join(game_dir, "www", "assets.dat")
    if not os.path.isfile(dat_path):
        raise FileNotFoundError(
            f"Файл www\\assets.dat не найден в:\n{game_dir}"
            if lang == "ru"
            else f"File www\\assets.dat not found in:\n{game_dir}"
        )

    bkp_dir = os.path.join(game_dir, "_mod_backup")
    hdr_bkp = os.path.join(bkp_dir, "assets_header_fdir.bin")
    size_bkp = os.path.join(bkp_dir, "orig_size.txt")
    os.makedirs(bkp_dir, exist_ok=True)

    if not (os.path.isfile(hdr_bkp) and os.path.isfile(size_bkp)):
        with open(dat_path, "rb") as f:
            f.seek(16)
            _, fdir_size, _ = struct.unpack(">4sQI", f.read(16))
            data_start = 16 + 12 + fdir_size + 12
            f.seek(0)
            hdr = f.read(data_start)
            f.seek(0, 2)
            orig_size = f.tell()
        with open(hdr_bkp, "wb") as bf:
            bf.write(hdr)
        with open(size_bkp, "w", encoding="utf-8") as sf:
            sf.write(str(orig_size))

    with open(hdr_bkp, "rb") as bf:
        clean_hdr = bf.read()
    with open(size_bkp, "r", encoding="utf-8") as sf:
        orig_size = int(sf.read().strip())

    panel_payload = load_panel_payload()

    with open(dat_path, "r+b") as f:
        f.seek(0)
        f.write(clean_hdr)
        f.truncate(orig_size)

        f.seek(16)
        _, fdir_size, count = struct.unpack(">4sQI", f.read(16))
        data_start = 16 + 12 + fdir_size + 12

        targets = {}
        for _ in range(count):
            entry_pos = f.tell()
            _, off, s1, s2, _, nlen = struct.unpack(">QQQQIB", f.read(37))
            name = f.read(nlen).decode("utf-8", errors="replace")
            if name in ("index.html", "scripts/c3main.js"):
                targets[name] = (entry_pos, off, s1)

        if "index.html" not in targets or "scripts/c3main.js" not in targets:
            raise RuntimeError("index.html or scripts/c3main.js not found in assets.dat")

        _, idx_off, idx_s1 = targets["index.html"]
        f.seek(data_start + idx_off)
        orig_html = f.read(idx_s1).decode("utf-8")
        if "</body>" not in orig_html:
            raise RuntimeError("</body> tag not found in index.html")
        html_bytes = orig_html.replace("</body>", panel_payload, 1).encode("utf-8")

        _, c3_off, c3_s1 = targets["scripts/c3main.js"]
        f.seek(data_start + c3_off)
        c3_js = f.read(c3_s1).decode("utf-8")

        needle_rev = "function _readReviewRating(e){"
        if needle_rev in c3_js:
            c3_js = c3_js.replace(
                needle_rev,
                "function _readReviewRating(e){if(globalThis.__dtForceTenStars)return 10;",
                1,
            )

        c3_js, yr_count = re.subn(
            r'o=_getNum(\d*)\("DayTotal",0\)',
            r'o=globalThis.__dtUnlockAllYear?999999:_getNum\1("DayTotal",0)',
            c3_js,
        )
        c3_bytes = c3_js.encode("utf-8")

        cur_pos = orig_size
        for name, data in (("index.html", html_bytes), ("scripts/c3main.js", c3_bytes)):
            entry_pos = targets[name][0]
            new_off = cur_pos - data_start
            new_len = len(data)
            f.seek(cur_pos)
            f.write(data)
            f.seek(entry_pos + 8)
            f.write(struct.pack(">QQQ", new_off, new_len, new_len))
            cur_pos += new_len

        new_blob_size = cur_pos - data_start
        f.seek(16 + 12 + fdir_size + 4)
        f.write(struct.pack(">Q", new_blob_size))

    if lang == "en":
        return f"MegaMod v5 (Material 3) installed!\nYear filter patches: {yr_count}\nassets.dat size: {cur_pos:,} bytes"
    return f"Установлен MegaMod v5 (Material 3)!\nПатчей фильтра года: {yr_count}\nРазмер assets.dat: {cur_pos:,} байт"


def uninstall_mod(game_dir: str, lang: str = "ru") -> str:
    dat_path = os.path.join(game_dir, "www", "assets.dat")
    bkp_dir = os.path.join(game_dir, "_mod_backup")
    hdr_bkp = os.path.join(bkp_dir, "assets_header_fdir.bin")
    size_bkp = os.path.join(bkp_dir, "orig_size.txt")
    if not (os.path.isfile(hdr_bkp) and os.path.isfile(size_bkp)):
        raise FileNotFoundError(
            "Бэкап _mod_backup не найден — возможно, мод не установлен."
            if lang == "ru"
            else "Backup _mod_backup not found — mod may not be installed."
        )
    with open(hdr_bkp, "rb") as bf:
        hdr = bf.read()
    with open(size_bkp, "r", encoding="utf-8") as sf:
        orig_size = int(sf.read().strip())
    with open(dat_path, "r+b") as f:
        f.seek(0)
        f.write(hdr)
        f.truncate(orig_size)
    if lang == "en":
        return f"Original game restored ({orig_size:,} bytes)."
    return f"Игра восстановлена до оригинала ({orig_size:,} байт)."
