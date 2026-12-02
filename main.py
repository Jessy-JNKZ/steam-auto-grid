"""
Steam Auto-Grid — Non-Steam Shortcut & Artwork Injector
Développé par Jessy JONKISZ (https://github.com/Jessy-JNKZ | https://x.com/JNKZJessy)
"""

import os
import re
import sys
import json
import time
import zlib
import locale
import ctypes
import struct
import shutil
import winreg
import tempfile
import webbrowser
import threading
import subprocess
from io import BytesIO
from pathlib import Path

import requests
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image

# Version et dépôt GitHub pour l'auto-updater
APP_VERSION = "1.1.9"
GITHUB_REPO = "Jessy-JNKZ/steam-auto-grid"
GITHUB_API_LATEST = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
GITHUB_RELEASES_URL = f"https://github.com/{GITHUB_REPO}/releases"

# Configuration globale de l'interface (Dark Mode)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Palette alignée sur la direction artistique de icon.png / icon.ico
BG_DARK = "#090B0E"
CARD_BG = "#11151C"
CARD_BORDER = "#1E2430"
PREVIEW_BG = "#0C0F14"

ACCENT_BLUE = "#00A8FF"     # Engrenage Steam & Carré 1
ACCENT_GREEN = "#00FF38"    # Flèches d'automatisation & Carré 2
ACCENT_GREEN_HOVER = "#00CC2D"
ACCENT_ORANGE = "#FF8C00"   # Carré 3
ACCENT_PURPLE = "#A820FF"   # Carré 4
TEXT_MUTED = "#8A94A6"

GENERIC_SUBFOLDERS = {
    "win64",
    "win32",
    "binaries",
    "shipping",
    "x64",
    "x86",
    "release",
    "retail",
    "bin",
    "game",
    "build",
    "windowsnoeditor",
}

SYSTEM_COLLECTIONS_IGNORE = {
    "favorite",
    "favorites",
    "favoris",
    "hidden",
    "masqués",
    "masques",
}

STRINGS = {
    "fr": {
        "window_title": f"Steam Auto-Grid v{APP_VERSION} — Non-Steam Shortcut & Artwork Injector | par Jessy JONKISZ",
        "subtitle": "Injection automatique de jeux non-Steam, SteamVR & 4 jaquettes officielles",
        "steam_ok": "● Steam détecté",
        "steam_missing": "● Steam introuvable",
        "card1_title": "1. Dossier du jeu & Exécutable",
        "dir_placeholder": "Sélectionnez le dossier racine du jeu...",
        "browse": "Parcourir...",
        "browse_dialog": "Sélectionner le dossier racine du jeu",
        "exe_label": "Exécutable (.exe) :",
        "no_folder": "Aucun dossier sélectionné",
        "no_exe": "Aucun exécutable trouvé",
        "card2_title": "2. Configuration, Lancement & Recherche d'ID Steam",
        "name_label": "Nom dans Steam :",
        "name_placeholder": "Tapez un nom (Entrée = rechercher, Tab = autocompléter)...",
        "search_btn": "Rechercher ID",
        "appid_label": "Steam AppID :",
        "appid_placeholder": "Ex: 620980",
        "results_placeholder": "Résultats de recherche Steam...",
        "no_results": "Aucun résultat trouvé",
        "launch_label": "Options lancement :",
        "launch_placeholder": "Optionnel (ex: -vr -dx11 -fullscreen)",
        "tags_label": "Collections :",
        "tags_placeholder": "Cliquez ou tapez pour choisir ou créer une collection (Tab = valider)...",
        "vr_checkbox": "Inclure dans SteamVR (OpenVR + Manifeste VR)",
        "vr_local_badge": "🥽 Jeu VR détecté",
        "vr_store_badge": "🥽 Compatible VR (Steam)",
        "cloud_fix_checkbox": "Neutraliser steam_appid.txt (.bak) après injection (évite doublon « Acheter » & erreur Steam Cloud)",
        "card3_title": "3. Aperçu des 4 visuels (cliquez sur un cadre pour remplacer par une image locale)",
        "preview_btn": "Recharger Steam",
        "grid_cover": "Couverture (600x900)",
        "grid_hero": "Arrière-plan (Hero)",
        "grid_logo": "Logo (PNG)",
        "grid_header": "Grande couverture",
        "no_preview": "Aucun aperçu\n(Cliquer pour choisir)",
        "loading_preview": "Chargement...",
        "not_available": "Non disponible\n(Cliquer pour choisir)",
        "local_custom_tag": " [Local]",
        "select_img_dialog": "Choisir une image personnalisée",
        "status_ready": "Prêt.",
        "inject_btn": "AJOUTER À STEAM & INJECTER LES IMAGES",
        "credits": "Développé par Jessy JONKISZ  •  GitHub : Jessy-JNKZ  •  X : @JNKZJessy",
        "checking_updates": "Vérif...",
        "searching_updates": "Recherche de mises à jour sur GitHub...",
        "update_check_failed": "Échec vérification MAJ : {err}",
        "up_to_date_status": f"Vous utilisez déjà la dernière version (v{APP_VERSION}).",
        "up_to_date_title": "Mise à jour",
        "up_to_date_msg": f"Steam Auto-Grid v{APP_VERSION} est déjà à jour !",
        "update_avail_status": "Nouvelle version disponible : {tag}",
        "update_avail_title": "Mise à jour disponible",
        "update_avail_auto_msg": (
            "Une nouvelle version ({tag}) de Steam Auto-Grid est disponible sur GitHub !\n\n"
            "Version actuelle : v{cur}\n"
            "Nouvelle version : {tag}\n\n"
            "Voulez-vous la télécharger et redémarrer automatiquement maintenant ?"
        ),
        "update_avail_web_msg": (
            "Une nouvelle version ({tag}) est disponible sur GitHub !\n\n"
            "Voulez-vous ouvrir la page de téléchargement ?"
        ),
        "downloading_update": "Téléchargement de {tag} ({pct}%)...",
        "update_restarting": "Mise à jour téléchargée ! Redémarrage...",
        "update_err_status": "Erreur mise à jour : {err}",
        "update_err_title": "Erreur de mise à jour",
        "update_err_msg": "Impossible d'installer la mise à jour automatiquement :\n{err}",
        "local_id_found": "AppID détecté localement ({file}) : {id}",
        "identified_status": "Identifié : {name} (AppID: {id})",
        "searching_steam": "Recherche de '{query}' sur Steam...",
        "search_err": "Erreur recherche : {err}",
        "no_match_status": "Aucun jeu trouvé automatiquement. Saisissez l'AppID manuellement.",
        "match_found_status": "Correspondance trouvée : {name} ({id})",
        "err_title": "Erreur",
        "warn_title": "Attention",
        "err_no_steam": "Installation Steam ou profil utilisateur introuvable.",
        "warn_no_exe": "Veuillez sélectionner un dossier de jeu valide contenant un .exe.",
        "warn_invalid_fields": "Veuillez renseigner le nom du jeu et un Steam AppID numérique valide.",
        "status_closing_steam": "Fermeture obligatoire de Steam / SteamVR en cours...",
        "status_injecting_shortcut": "Injection du raccourci, options, collections & Jeux récents...",
        "status_registering_vr": "Enregistrement du manifeste OpenVR & Jeux récents SteamVR...",
        "status_generating_icon": "Extraction / téléchargement de l'icône haute résolution...",
        "status_downloading_art": "Injection des 4 jaquettes dans la grille Steam...",
        "status_restarting_steam": "Relancement automatique de Steam...",
        "done_status": "Terminé ! '{name}' ajouté (ID: {id}){vr} — {ok}/4 visuels.",
        "done_title": "Opération terminée",
        "done_msg": "'{name}' a été ajouté à votre bibliothèque Steam{vr} avec {ok}/4 visuels.\n\nSteam vient d'être relancé automatiquement.",
        "inject_err_title": "Erreur lors de l'injection",
    },
    "en": {
        "window_title": f"Steam Auto-Grid v{APP_VERSION} — Non-Steam Shortcut & Artwork Injector | by Jessy JONKISZ",
        "subtitle": "Automatic Non-Steam game injection, SteamVR manifest & 4 official artworks",
        "steam_ok": "● Steam detected",
        "steam_missing": "● Steam not found",
        "card1_title": "1. Game Folder & Executable",
        "dir_placeholder": "Select the root folder of your game...",
        "browse": "Browse...",
        "browse_dialog": "Select the root folder of the game",
        "exe_label": "Executable (.exe):",
        "no_folder": "No folder selected",
        "no_exe": "No executable found",
        "card2_title": "2. Configuration, Launch Options & Steam ID Search",
        "name_label": "Steam Name:",
        "name_placeholder": "Type game name (Enter = search, Tab = autocomplete)...",
        "search_btn": "Search ID",
        "appid_label": "Steam AppID:",
        "appid_placeholder": "e.g. 620980",
        "results_placeholder": "Steam Store search results...",
        "no_results": "No results found",
        "launch_label": "Launch Options:",
        "launch_placeholder": "Optional (e.g. -vr -dx11 -fullscreen)",
        "tags_label": "Collections:",
        "tags_placeholder": "Click or type to pick or create a collection (Tab = select)...",
        "vr_checkbox": "Include in SteamVR Library (OpenVR + VR Manifest)",
        "vr_local_badge": "🥽 VR Game Detected",
        "vr_store_badge": "🥽 VR Supported (Steam)",
        "cloud_fix_checkbox": "Neutralize steam_appid.txt (.bak) after injection (prevents duplicate 'Purchase' entry & Steam Cloud error)",
        "card3_title": "3. 4 Official Artworks Preview (click any frame to pick a local image)",
        "preview_btn": "Reload Steam",
        "grid_cover": "Cover (600x900)",
        "grid_hero": "Background (Hero)",
        "grid_logo": "Logo (PNG)",
        "grid_header": "Header Capsule",
        "no_preview": "No preview\n(Click to pick file)",
        "loading_preview": "Loading...",
        "not_available": "Unavailable\n(Click to pick file)",
        "local_custom_tag": " [Local]",
        "select_img_dialog": "Select a custom artwork image",
        "status_ready": "Ready.",
        "inject_btn": "ADD TO STEAM & INJECT ARTWORKS",
        "credits": "Developed by Jessy JONKISZ  •  GitHub: Jessy-JNKZ  •  X: @JNKZJessy",
        "checking_updates": "Checking...",
        "searching_updates": "Checking GitHub for updates...",
        "update_check_failed": "Update check failed: {err}",
        "up_to_date_status": f"You are already using the latest version (v{APP_VERSION}).",
        "up_to_date_title": "Up to date",
        "up_to_date_msg": f"Steam Auto-Grid v{APP_VERSION} is already up to date!",
        "update_avail_status": "New version available: {tag}",
        "update_avail_title": "Update Available",
        "update_avail_auto_msg": (
            "A new version ({tag}) of Steam Auto-Grid is available on GitHub!\n\n"
            "Current version: v{cur}\n"
            "New version: {tag}\n\n"
            "Would you like to download and restart automatically now?"
        ),
        "update_avail_web_msg": (
            "A new version ({tag}) is available on GitHub!\n\n"
            "Would you like to open the download page?"
        ),
        "downloading_update": "Downloading {tag} ({pct}%)...",
        "update_restarting": "Update downloaded! Restarting...",
        "update_err_status": "Update error: {err}",
        "update_err_title": "Update Error",
        "update_err_msg": "Unable to install the update automatically:\n{err}",
        "local_id_found": "Local AppID detected ({file}): {id}",
        "identified_status": "Identified: {name} (AppID: {id})",
        "searching_steam": "Searching Steam for '{query}'...",
        "search_err": "Search error: {err}",
        "no_match_status": "No automatic match found. Enter the Steam AppID manually.",
        "match_found_status": "Match found: {name} ({id})",
        "err_title": "Error",
        "warn_title": "Warning",
        "err_no_steam": "Steam installation or active user profile not found.",
        "warn_no_exe": "Please select a valid game folder containing an .exe file.",
        "warn_invalid_fields": "Please enter a game name and a valid numeric Steam AppID.",
        "status_closing_steam": "Closing Steam / SteamVR safely...",
        "status_injecting_shortcut": "Injecting shortcut, launch options, collections & Recent Games...",
        "status_registering_vr": "Registering OpenVR manifest & SteamVR Recent Games...",
        "status_generating_icon": "Extracting / downloading high-resolution square icon...",
        "status_downloading_art": "Injecting the 4 artworks into Steam grid...",
        "status_restarting_steam": "Relaunching Steam automatically...",
        "done_status": "Done! '{name}' added (ID: {id}){vr} — {ok}/4 artworks.",
        "done_title": "Operation Complete",
        "done_msg": "'{name}' has been added to your Steam library{vr} with {ok}/4 artworks.\n\nSteam has been relaunched automatically.",
        "inject_err_title": "Injection Error",
    },
}


def detect_system_language() -> str:
    """Détecte automatiquement la langue de Windows ('fr' si francophone, sinon 'en')."""
    try:
        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
        if (lang_id & 0x3FF) == 0x0C:
            return "fr"
    except Exception:
        pass

    try:
        loc = locale.getlocale()[0] or ""
        if loc.lower().startswith("fr"):
            return "fr"
    except Exception:
        pass
    return "en"


def get_resource_path(filename: str) -> Path:
    """Résout le chemin d'une ressource locale ou embarquée via PyInstaller (_MEIPASS)."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        candidate = Path(sys._MEIPASS) / filename
        if candidate.exists():
            return candidate
    return Path(__file__).resolve().parent / filename


class AutoUpdater:
    """Gère la vérification et l'installation automatique des mises à jour via GitHub Releases."""

    @staticmethod
    def parse_version(tag: str) -> tuple[int, ...]:
        cleaned = tag.strip().lstrip("vV")
        nums = [int(x) for x in re.findall(r"\d+", cleaned)]
        return tuple(nums) if nums else (0,)

    @staticmethod
    def check_latest_release() -> dict | None:
        resp = requests.get(
            GITHUB_API_LATEST,
            headers={"Accept": "application/vnd.github+json", "User-Agent": "Steam-Auto-Grid-Updater"},
            timeout=8,
        )
        resp.raise_for_status()
        data = resp.json()

        tag_name = data.get("tag_name", "")
        remote_ver = AutoUpdater.parse_version(tag_name)
        local_ver = AutoUpdater.parse_version(APP_VERSION)

        if remote_ver > local_ver:
            exe_url = None
            for asset in data.get("assets", []):
                if asset.get("name", "").lower().endswith(".exe"):
                    exe_url = asset.get("browser_download_url")
                    break
            return {
                "tag": tag_name,
                "name": data.get("name") or tag_name,
                "body": data.get("body", ""),
                "html_url": data.get("html_url", GITHUB_RELEASES_URL),
                "exe_url": exe_url,
            }
        return None

    @staticmethod
    def download_and_replace_exe(exe_url: str, progress_callback=None):
        current_exe = Path(sys.executable).resolve()
        current_pid = os.getpid()
        temp_dir = Path(tempfile.gettempdir())
        new_exe = temp_dir / f"Steam-Auto-Grid-update-{int(time.time())}.exe"

        with requests.get(exe_url, stream=True, timeout=30) as r:
            r.raise_for_status()
            total = int(r.headers.get("content-length", 0))
            downloaded = 0
            with open(new_exe, "wb") as f:
                for chunk in r.iter_content(chunk_size=65536):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if progress_callback and total > 0:
                            progress_callback(int(downloaded * 100 / total))

        clean_env = os.environ.copy()
        for key in list(clean_env.keys()):
            if key.upper().startswith("_MEI") or key.upper() in {
                "_PYI_ARCHIVE_FILE",
                "_PYI_PARENT_PROCESS_LEVEL",
                "_PYI_SPLASH_IPC",
            }:
                clean_env.pop(key, None)

        bat_path = temp_dir / f"steam_auto_grid_updater_{current_pid}.bat"
        bat_content = f"""@echo off
set "_MEIPASS="
set "_MEIPASS2="
set "_PYI_ARCHIVE_FILE="
set "_PYI_PARENT_PROCESS_LEVEL="
taskkill /F /PID {current_pid} > nul 2>&1
set /a tries=0
:loop
set /a tries+=1
if %tries% GTR 15 goto fail
ping 127.0.0.1 -n 2 > nul
copy /Y "{new_exe}" "{current_exe}" > nul 2>&1
if errorlevel 1 goto loop
del /F /Q "{new_exe}" > nul 2>&1
start "" "{current_exe}"
del "%~f0"
exit /b 0
:fail
start "" "{new_exe}"
del "%~f0"
exit /b 1
"""
        bat_path.write_text(bat_content, encoding="ascii", errors="ignore")
        subprocess.Popen(
            ["cmd.exe", "/c", str(bat_path)],
            env=clean_env,
            creationflags=subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS,
        )


class SteamBackend:
    """Gère la détection Steam, le cycle de vie du processus, l'icône HD, VR, collections, récents & API."""

    @staticmethod
    def get_steam_path() -> Path | None:
        keys = [
            (winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam", "SteamPath"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath"),
        ]
        for hive, subkey, val_name in keys:
            try:
                with winreg.OpenKey(hive, subkey) as key:
                    val, _ = winreg.QueryValueEx(key, val_name)
                    path = Path(val.replace("/", "\\"))
                    if (path / "userdata").exists():
                        return path
            except OSError:
                continue
        return None

    @staticmethod
    def get_active_userdata(steam_path: Path) -> Path | None:
        userdata = steam_path / "userdata"
        if not userdata.exists():
            return None
        configs = sorted(
            [p for p in userdata.glob("*/config") if p.is_dir()],
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        return configs[0].parent if configs else None

    @staticmethod
    def is_steam_running() -> bool:
        try:
            res = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "if (Get-Process -Name 'steam','vrmonitor' -ErrorAction SilentlyContinue) { 'RUNNING' }",
                ],
                capture_output=True,
                text=True,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
            return "RUNNING" in res.stdout
        except Exception:
            return False

    @staticmethod
    def force_close_steam(steam_path: Path):
        if not SteamBackend.is_steam_running():
            return

        subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Stop-Process -Name 'vrmonitor','vrserver','vrwebhelper','vrcompositor' -Force -ErrorAction SilentlyContinue",
            ],
            creationflags=subprocess.CREATE_NO_WINDOW,
        )

        steam_exe = steam_path / "steam.exe"
        if steam_exe.exists():
            subprocess.Popen([str(steam_exe), "-shutdown"], creationflags=subprocess.CREATE_NO_WINDOW)

        for _ in range(6):
            time.sleep(1)
            if not SteamBackend.is_steam_running():
                time.sleep(1)
                return

        subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Stop-Process -Name 'steam','steamwebhelper','vrmonitor','vrserver','vrwebhelper' -Force -ErrorAction SilentlyContinue",
            ],
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        time.sleep(2)

        if not SteamBackend.is_steam_running():
            return

        ctypes.windll.shell32.ShellExecuteW(
            None,
            "runas",
            "taskkill.exe",
            "/F /T /IM steam.exe /IM steamwebhelper.exe /IM vrmonitor.exe /IM vrserver.exe",
            None,
            0,
        )

        for _ in range(8):
            time.sleep(1)
            if not SteamBackend.is_steam_running():
                time.sleep(1)
                return

        raise RuntimeError("Steam / SteamVR is still running. Please close it manually and try again.")

    @staticmethod
    def launch_steam(steam_path: Path):
        steam_exe = steam_path / "steam.exe"
        if steam_exe.exists():
            subprocess.Popen([str(steam_exe)], creationflags=subprocess.CREATE_NO_WINDOW)

    @staticmethod
    def get_existing_collections(user_dir: Path) -> list[str]:
        """Récupère les collections utilisateur actives dans cloud-storage-namespace-1.json."""
        found: dict[str, str] = {}

        def register_name(raw_name: str):
            cleaned = raw_name.strip()
            if not cleaned or len(cleaned) > 80:
                return
            key = cleaned.lower()
            if key in SYSTEM_COLLECTIONS_IGNORE:
                return
            if key not in found:
                found[key] = cleaned

        cloud_file = user_dir / "config" / "cloudstorage" / "cloud-storage-namespace-1.json"
        if cloud_file.exists():
            try:
                data = json.loads(cloud_file.read_text(encoding="utf-8", errors="ignore"))
                entries = data if isinstance(data, list) else [data]
                for entry in entries:
                    if not isinstance(entry, list) or len(entry) < 2:
                        continue
                    key_name = str(entry[0])
                    payload = entry[1]
                    if key_name.startswith("user-collections.") and isinstance(payload, dict):
                        if payload.get("is_deleted") is True:
                            continue
                        val_str = payload.get("value")
                        if isinstance(val_str, str):
                            try:
                                parsed_val = json.loads(val_str)
                                if isinstance(parsed_val, dict):
                                    if parsed_val.get("deleted") is True or parsed_val.get("is_deleted") is True:
                                        continue
                                    name_val = parsed_val.get("name")
                                    if isinstance(name_val, str):
                                        register_name(name_val)
                            except Exception:
                                pass
            except Exception:
                pass

        return sorted(found.values(), key=lambda s: s.lower())

    @staticmethod
    def apply_collections_in_cloudstorage(user_dir: Path, collection_names: list[str], non_steam_id: int | None = None):
        """Crée la collection si absente et y ajoute l'ID du jeu dans 'added'."""
        cleaned_list = [c.strip() for c in collection_names if c.strip()]
        if not cleaned_list:
            return

        cloud_dir = user_dir / "config" / "cloudstorage"
        cloud_file = cloud_dir / "cloud-storage-namespace-1.json"
        if not cloud_file.exists():
            return

        app_ids_to_add: list[int] = []
        if non_steam_id is not None:
            unsigned_id = int(non_steam_id & 0xFFFFFFFF)
            signed_id = struct.unpack("<i", struct.pack("<I", unsigned_id))[0]
            app_ids_to_add = [unsigned_id, signed_id]

        try:
            data = json.loads(cloud_file.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                return

            shutil.copy2(cloud_file, cloud_dir / "cloud-storage-namespace-1.json.bak")
            now_ts = int(time.time())
            max_suffix = 0

            col_index_by_lower: dict[str, int] = {}
            for idx, entry in enumerate(data):
                if not isinstance(entry, list) or len(entry) < 2:
                    continue
                k = str(entry[0])
                if k.startswith("user-collections."):
                    m = re.search(r"(\d+)$", k)
                    if m:
                        max_suffix = max(max_suffix, int(m.group(1)))
                    payload = entry[1]
                    if isinstance(payload, dict) and isinstance(payload.get("value"), str):
                        try:
                            parsed = json.loads(payload["value"])
                            if isinstance(parsed, dict):
                                cname = str(parsed.get("name", "")).strip()
                                if cname:
                                    col_index_by_lower[cname.lower()] = idx
                        except Exception:
                            pass

            for cname in cleaned_list:
                ckey = cname.lower()
                if ckey in col_index_by_lower:
                    entry = data[col_index_by_lower[ckey]]
                    payload = entry[1]
                    if isinstance(payload, dict) and isinstance(payload.get("value"), str):
                        parsed = json.loads(payload["value"])
                        added = parsed.get("added")
                        if not isinstance(added, list):
                            added = []
                        removed = parsed.get("removed")
                        if not isinstance(removed, list):
                            removed = []

                        for aid in app_ids_to_add:
                            if aid not in added:
                                added.append(aid)
                            if aid in removed:
                                removed.remove(aid)

                        parsed["added"] = added
                        parsed["removed"] = removed
                        payload["is_deleted"] = False
                        payload["timestamp"] = now_ts
                        payload["value"] = json.dumps(parsed, ensure_ascii=False)
                        payload["version"] = int(payload.get("version", 0)) + 1
                else:
                    max_suffix += 1
                    new_id = f"sag-{now_ts}-{max_suffix}"
                    col_obj = {
                        "id": new_id,
                        "name": cname,
                        "added": list(app_ids_to_add),
                        "removed": [],
                    }
                    data.append(
                        [
                            f"user-collections.{new_id}",
                            {
                                "key": f"user-collections.{new_id}",
                                "timestamp": now_ts,
                                "value": json.dumps(col_obj, ensure_ascii=False),
                                "version": 1,
                            },
                        ]
                    )
                    col_index_by_lower[ckey] = len(data) - 1

            cloud_file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        except Exception:
            pass

    @staticmethod
    def update_last_played_in_localconfig(user_dir: Path, non_steam_id: int, timestamp: int | None = None):
        """Met à jour LastPlayed dans localconfig.vdf pour faire remonter l'entrée en tête de 'Jeux récents'."""
        localconfig_file = user_dir / "config" / "localconfig.vdf"
        if not localconfig_file.exists():
            return

        ts = int(timestamp if timestamp is not None else time.time())
        signed_id = struct.unpack("<i", struct.pack("<I", non_steam_id & 0xFFFFFFFF))[0]
        candidate_ids = [str(signed_id), str(non_steam_id & 0xFFFFFFFF)]

        try:
            shutil.copy2(localconfig_file, user_dir / "config" / "localconfig.vdf.bak")
            text = localconfig_file.read_text(encoding="utf-8", errors="ignore")

            for app_id_str in candidate_ids:
                pattern = re.compile(
                    rf'(\"{re.escape(app_id_str)}\"\s*\n?\s*\{{)(.*?)(\n\s*\}})',
                    re.DOTALL,
                )
                match = pattern.search(text)
                if match:
                    block_head, block_body, block_tail = match.group(1), match.group(2), match.group(3)
                    if re.search(r'\"LastPlayed\"\s*\"[^\"]*\"', block_body):
                        new_body = re.sub(
                            r'(\"{1}LastPlayed\"{1}\s*\"{1})[^\"]*(\"{1})',
                            rf"\g<1>{ts}\g<2>",
                            block_body,
                            count=1,
                        )
                    else:
                        new_body = block_body + f'\n\t\t\t\t\t\t"LastPlayed"\t\t"{ts}"'
                    text = text[: match.start()] + block_head + new_body + block_tail + text[match.end() :]
                    localconfig_file.write_text(text, encoding="utf-8")
                    return

            apps_pattern = re.compile(r'(\"\Apps\"\s*\n?\s*\{)', re.DOTALL)
            apps_match = apps_pattern.search(text)
            if apps_match:
                insert_pos = apps_match.end()
                new_app_block = (
                    f'\n\t\t\t\t\t"{candidate_ids[0]}"\n'
                    f'\t\t\t\t\t{{\n'
                    f'\t\t\t\t\t\t"LastPlayed"\t\t"{ts}"\n'
                    f'\t\t\t\t\t}}'
                )
                text = text[:insert_pos] + new_app_block + text[insert_pos:]
                localconfig_file.write_text(text, encoding="utf-8")
        except Exception:
            pass

    @staticmethod
    def infer_game_name(folder: Path) -> str:
        parts = list(folder.parts)
        if parts and len(parts[0]) <= 3 and ":" in parts[0]:
            parts = parts[1:]

        if not parts:
            return folder.name

        lower_parts = [p.lower() for p in parts]
        if "binaries" in lower_parts:
            bin_idx = lower_parts.index("binaries")
            if bin_idx >= 2:
                return parts[bin_idx - 2]
            if bin_idx >= 1:
                return parts[bin_idx - 1]

        for part in reversed(parts):
            if part.lower() not in GENERIC_SUBFOLDERS:
                return part

        return folder.name

    @staticmethod
    def scan_executables(game_dir: Path) -> list[Path]:
        ignore = re.compile(
            r"(unins|setup|redist|crash|unity|dxweb|vc_redist|ueprereq|easyanticheat|battleye)",
            re.IGNORECASE,
        )
        direct = [p for p in game_dir.glob("*.exe") if not ignore.search(p.name)]
        if direct:
            return direct

        found: list[Path] = []
        for root, dirs, files in os.walk(game_dir):
            depth = Path(root).relative_to(game_dir).parts
            if len(depth) > 3:
                dirs[:] = []
                continue
            for f in files:
                if f.lower().endswith(".exe") and not ignore.search(f):
                    found.append(Path(root) / f)

        found.sort(key=lambda p: (0 if "shipping" in p.name.lower() or p.parent.name.lower() == "win64" else 1, len(p.parts)))
        return found

    @staticmethod
    def detect_local_vr(game_dir: Path) -> bool:
        if re.search(r"\bvr\b", SteamBackend.infer_game_name(game_dir), re.IGNORECASE):
            return True

        vr_markers = {"openvr_api.dll", "openxr_loader.dll", "ovrplugin.dll", "libovr64_1.dll"}
        for root, dirs, files in os.walk(game_dir):
            depth = Path(root).relative_to(game_dir).parts
            if len(depth) > 3:
                dirs[:] = []
                continue
            for d in dirs:
                if d.lower() in {"openvr", "openxr", "oculus"}:
                    return True
            for f in files:
                if f.lower() in vr_markers:
                    return True
        return False

    @staticmethod
    def fetch_steam_app_details(appid: str, lang: str = "fr") -> dict:
        if not appid.isdigit():
            return {}
        api_lang = "french" if lang == "fr" else "english"
        try:
            url = f"https://store.steampowered.com/api/appdetails?appids={appid}&l={api_lang}"
            resp = requests.get(url, timeout=6)
            resp.raise_for_status()
            data = resp.json()
            app_entry = data.get(str(appid), {})
            if app_entry.get("success"):
                app_data = app_entry.get("data", {})
                official_name = app_data.get("name", "").strip()
                clienticon = app_data.get("clienticon", "").strip()
                categories = app_data.get("categories", [])
                vr_cat_ids = {53, 54, 402}
                is_vr = any(
                    cat.get("id") in vr_cat_ids or "vr" in cat.get("description", "").lower()
                    for cat in categories
                )
                return {"name": official_name, "is_vr": is_vr, "clienticon": clienticon}
        except Exception:
            pass
        return {}

    @staticmethod
    def detect_local_appid(game_dir: Path) -> tuple[str | None, str | None]:
        targets = {
            "steam_appid.txt",
            "steam_appid.txt.bak",
            "steam_emu.ini",
            "ali213.ini",
            "codex.ini",
            "flt.ini",
            "tenoke.ini",
            "rune.ini",
        }
        for root, dirs, files in os.walk(game_dir):
            depth = Path(root).relative_to(game_dir).parts
            if len(depth) > 3:
                dirs[:] = []
                continue
            for file in files:
                if file.lower() in targets:
                    fpath = Path(root) / file
                    try:
                        content = fpath.read_text(encoding="utf-8", errors="ignore")
                        if file.lower() in {"steam_appid.txt", "steam_appid.txt.bak"}:
                            m = re.search(r"^\s*(\d{3,10})\s*$", content)
                            if m:
                                return m.group(1), file
                        else:
                            m = re.search(r"(?im)^\s*AppId\s*=\s*(\d{3,10})", content)
                            if m:
                                return m.group(1), file
                    except OSError:
                        pass
        return None, None

    @staticmethod
    def get_game_root_for_cleanup(game_dir: Path) -> Path:
        """Remonte à la racine réelle du jeu si l'utilisateur a choisi Binaries/Win64."""
        parts = list(game_dir.parts)
        lower_parts = [p.lower() for p in parts]
        if "binaries" in lower_parts:
            bin_idx = lower_parts.index("binaries")
            if bin_idx >= 2:
                return Path(*parts[:bin_idx - 1])
            if bin_idx >= 1:
                return Path(*parts[:bin_idx])
        return game_dir

    @staticmethod
    def neutralize_steam_appid_txt(game_dir: Path) -> int:
        """Renomme tous les steam_appid.txt en .bak depuis la racine du jeu pour éviter l'entrée 'Acheter' en doublon."""
        renamed = 0
        search_root = SteamBackend.get_game_root_for_cleanup(game_dir)
        for root, dirs, files in os.walk(search_root):
            depth = Path(root).relative_to(search_root).parts
            if len(depth) > 5:
                dirs[:] = []
                continue
            for file in files:
                if file.lower() == "steam_appid.txt":
                    src = Path(root) / file
                    dst = Path(root) / "steam_appid.txt.bak"
                    try:
                        if dst.exists():
                            dst.unlink()
                        src.rename(dst)
                        renamed += 1
                    except OSError:
                        pass
        return renamed

    @staticmethod
    def search_steam_store(query: str, lang: str = "fr") -> list[dict]:
        clean = re.sub(r"\[.*?\]|\(.*?\)|\b(vr|repack|portable|goty|edition|v\d+(\.\d+)*)\b", "", query, flags=re.I).strip()
        if not clean:
            clean = query
        api_lang = "french" if lang == "fr" else "english"
        cc = "FR" if lang == "fr" else "US"
        url = "https://store.steampowered.com/api/storesearch/"
        resp = requests.get(url, params={"term": clean, "l": api_lang, "cc": cc}, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        return data.get("items", [])[:6]

    @staticmethod
    def resolve_hashed_steam_assets(appid: str) -> dict[str, str]:
        """Résout les URLs hashées (600x900, hero, logo, header) via SteamCMD PICS API + Steam Store."""
        resolved: dict[str, str] = {}
        base_cdn = f"https://shared.cloudflare.steamstatic.com/store_item_assets/steam/apps/{appid}"

        try:
            r = requests.get(f"https://api.steamcmd.net/v1/info/{appid}", timeout=6)
            if r.status_code == 200:
                app_info = r.json().get("data", {}).get(str(appid), {})
                common = app_info.get("common", {})
                assets_full = common.get("library_assets_full", {})

                mapping = {
                    "library_capsule": "library_600x900.jpg",
                    "library_hero": "library_hero.jpg",
                    "library_logo": "logo.png",
                    "library_header": "header.jpg",
                }
                for pics_key, target_fname in mapping.items():
                    asset_block = assets_full.get(pics_key, {})
                    if not isinstance(asset_block, dict):
                        continue
                    img_dict = asset_block.get("image", {})
                    if isinstance(img_dict, dict):
                        rel_path = (
                            img_dict.get("french")
                            or img_dict.get("english")
                            or next(iter(img_dict.values()), "")
                        )
                        if rel_path:
                            resolved[target_fname] = f"{base_cdn}/{rel_path.lstrip('/')}"
        except Exception:
            pass

        if "header.jpg" not in resolved:
            try:
                r = requests.get(f"https://store.steampowered.com/api/appdetails?appids={appid}", timeout=6)
                if r.status_code == 200:
                    entry = r.json().get(str(appid), {})
                    if entry.get("success"):
                        header_url = entry.get("data", {}).get("header_image", "")
                        if header_url:
                            resolved["header.jpg"] = header_url.split("?")[0]
            except Exception:
                pass

        return resolved

    @staticmethod
    def download_steam_artwork_bytes(
        appid: str,
        filename: str,
        resolved_map: dict[str, str] | None = None,
    ) -> bytes | None:
        """Tente le téléchargement via URL hashée résolue puis sur les deux CDN classiques Steam."""
        urls: list[str] = []
        if resolved_map and filename in resolved_map:
            urls.append(resolved_map[filename])

        urls.extend([
            f"https://shared.cloudflare.steamstatic.com/store_item_assets/steam/apps/{appid}/{filename}",
            f"https://cdn.cloudflare.steamstatic.com/steam/apps/{appid}/{filename}",
        ])

        if filename == "library_600x900.jpg":
            urls.append(f"https://shared.cloudflare.steamstatic.com/store_item_assets/steam/apps/{appid}/library_capsule.jpg")

        for url in urls:
            try:
                r = requests.get(url, timeout=6)
                if r.status_code == 200 and r.content:
                    return r.content
            except Exception:
                continue
        return None

    @staticmethod
    def extract_exe_icon_image(exe_path: Path, size: int = 256) -> Image.Image | None:
        try:
            user32 = ctypes.windll.user32
            gdi32 = ctypes.windll.gdi32

            hicon = ctypes.c_void_p()
            icon_id = ctypes.c_uint()
            extracted = user32.PrivateExtractIconsW(
                str(exe_path),
                0,
                size,
                size,
                ctypes.byref(hicon),
                ctypes.byref(icon_id),
                1,
                0,
            )
            if extracted <= 0 or not hicon.value:
                return None

            try:
                hdc = user32.GetDC(None)
                memdc = gdi32.CreateCompatibleDC(hdc)

                class BITMAPINFOHEADER(ctypes.Structure):
                    _fields_ = [
                        ("biSize", ctypes.c_uint32),
                        ("biWidth", ctypes.c_int32),
                        ("biHeight", ctypes.c_int32),
                        ("biPlanes", ctypes.c_uint16),
                        ("biBitCount", ctypes.c_uint16),
                        ("biCompression", ctypes.c_uint32),
                        ("biSizeImage", ctypes.c_uint32),
                        ("biXPelsPerMeter", ctypes.c_int32),
                        ("biYPelsPerMeter", ctypes.c_int32),
                        ("biClrUsed", ctypes.c_uint32),
                        ("biClrImportant", ctypes.c_uint32),
                    ]

                bmi = BITMAPINFOHEADER()
                bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
                bmi.biWidth = size
                bmi.biHeight = -size
                bmi.biPlanes = 1
                bmi.biBitCount = 32
                bmi.biCompression = 0

                bits = ctypes.c_void_p()
                hbmp = gdi32.CreateDIBSection(memdc, ctypes.byref(bmi), 0, ctypes.byref(bits), None, 0)
                old_bmp = gdi32.SelectObject(memdc, hbmp)

                user32.DrawIconEx(memdc, 0, 0, hicon, size, size, 0, None, 0x0003)

                buf_size = size * size * 4
                raw_buf = (ctypes.c_ubyte * buf_size).from_address(bits.value)
                img = Image.frombuffer("RGBA", (size, size), bytes(raw_buf), "raw", "BGRA", 0, 1).copy()

                gdi32.SelectObject(memdc, old_bmp)
                gdi32.DeleteObject(hbmp)
                gdi32.DeleteDC(memdc)
                user32.ReleaseDC(None, hdc)
                return img
            finally:
                user32.DestroyIcon(hicon)
        except Exception:
            return None

    @staticmethod
    def build_square_icon(
        grid_dir: Path,
        non_steam_id: int,
        appid: str,
        exe_path: Path,
        clienticon_hash: str = "",
        custom_cover_path: Path | None = None,
    ) -> Path:
        ico_target = grid_dir / f"{non_steam_id}_icon.ico"
        jpg_target = grid_dir / f"{non_steam_id}_icon.jpg"
        pil_icon: Image.Image | None = None

        if clienticon_hash and appid.isdigit():
            url = f"https://cdn.cloudflare.steamstatic.com/steamcommunity/public/images/apps/{appid}/{clienticon_hash}.ico"
            try:
                r = requests.get(url, timeout=6)
                r.raise_for_status()
                pil_icon = Image.open(BytesIO(r.content)).convert("RGBA")
            except Exception:
                pil_icon = None

        if pil_icon is None:
            pil_icon = SteamBackend.extract_exe_icon_image(exe_path, 256)

        if pil_icon is None and custom_cover_path and custom_cover_path.exists():
            try:
                src = Image.open(custom_cover_path).convert("RGBA")
                side = min(src.size)
                left = (src.width - side) // 2
                top = (src.height - side) // 2
                pil_icon = src.crop((left, top, left + side, top + side))
            except Exception:
                pil_icon = None

        if pil_icon is not None:
            try:
                pil_icon.save(
                    ico_target,
                    format="ICO",
                    sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
                )
                sq_jpg = pil_icon.resize((256, 256), Image.Resampling.LANCZOS).convert("RGB")
                sq_jpg.save(jpg_target, format="JPEG", quality=92)
                return ico_target
            except Exception:
                pass

        return exe_path

    @staticmethod
    def compute_valve_shortcut_id(exe_path: Path, app_name: str) -> int:
        payload = (f'"{exe_path}"' + app_name).encode("utf-8")
        return (zlib.crc32(payload) | 0x80000000) & 0xFFFFFFFF

    @staticmethod
    def inject_shortcut(
        user_dir: Path,
        app_name: str,
        exe_path: Path,
        is_vr: bool = False,
        launch_options: str = "",
        tags: list[str] | None = None,
        icon_path: Path | None = None,
    ) -> int:
        config_dir = user_dir / "config"
        config_dir.mkdir(parents=True, exist_ok=True)
        shortcuts_file = config_dir / "shortcuts.vdf"
        now_ts = int(time.time())

        if shortcuts_file.exists():
            shutil.copy2(shortcuts_file, config_dir / "shortcuts.vdf.bak")
            raw = shortcuts_file.read_bytes()
        else:
            raw = b"\x00shortcuts\x00\x08\x08"

        text_latin = raw.decode("latin-1")
        target_esc = re.escape(str(exe_path))
        for chunk in text_latin.split("\x02appid\x00")[1:]:
            if len(chunk) >= 4 and re.search(target_esc, chunk, re.IGNORECASE):
                existing_id = struct.unpack("<I", chunk[:4].encode("latin-1"))[0]
                SteamBackend.update_last_played_in_localconfig(user_dir, existing_id, now_ts)
                return existing_id

        next_idx = len(re.findall(b"\x02appid\x00", raw))
        non_steam_id = SteamBackend.compute_valve_shortcut_id(exe_path, app_name)
        resolved_icon = str(icon_path) if icon_path and icon_path.exists() else str(exe_path)

        def vdf_str(k: str, v: str) -> bytes:
            return b"\x01" + k.encode("utf-8") + b"\x00" + v.encode("utf-8") + b"\x00"

        def vdf_int(k: str, v: int) -> bytes:
            return b"\x02" + k.encode("utf-8") + b"\x00" + struct.pack("<I", v)

        entry = bytearray()
        entry += b"\x00" + str(next_idx).encode("utf-8") + b"\x00"
        entry += vdf_int("appid", non_steam_id)
        entry += vdf_str("AppName", app_name)
        entry += vdf_str("Exe", f'"{exe_path}"')
        entry += vdf_str("StartDir", f'"{exe_path.parent}"')
        entry += vdf_str("icon", resolved_icon)
        entry += vdf_str("ShortcutPath", "")
        entry += vdf_str("LaunchOptions", launch_options.strip())
        entry += vdf_int("IsHidden", 0)
        entry += vdf_int("AllowDesktopConfig", 1)
        entry += vdf_int("AllowOverlay", 1)
        entry += vdf_int("OpenVR", 1 if is_vr else 0)
        entry += vdf_int("Devkit", 0)
        entry += vdf_str("DevkitGameID", "")
        entry += vdf_int("DevkitOverrideAppID", 0)
        entry += vdf_int("LastPlayTime", now_ts)
        entry += vdf_str("FlatpakAppID", "")

        entry += b"\x00tags\x00"
        clean_tags = [t.strip() for t in (tags or []) if t.strip()]
        for idx, tag_val in enumerate(clean_tags):
            entry += vdf_str(str(idx), tag_val)
        entry += b"\x08"
        entry += b"\x08"

        if not raw.endswith(b"\x08\x08"):
            raise ValueError("Invalid shortcuts.vdf binary structure.")

        final_data = raw[:-2] + bytes(entry) + b"\x08\x08"
        shortcuts_file.write_bytes(final_data)
        SteamBackend.update_last_played_in_localconfig(user_dir, non_steam_id, now_ts)
        return non_steam_id

    @staticmethod
    def find_vrpathreg(steam_path: Path) -> Path | None:
        """Recherche vrpathreg.exe dans les emplacements standards SteamVR."""
        candidates = [
            steam_path / "steamapps" / "common" / "SteamVR" / "bin" / "win64" / "vrpathreg.exe",
            steam_path / "steamapps" / "common" / "SteamVR" / "bin" / "vrpathreg.exe",
        ]
        lib_vdf = steam_path / "steamapps" / "libraryfolders.vdf"
        if lib_vdf.exists():
            try:
                content = lib_vdf.read_text(encoding="utf-8", errors="ignore")
                for m in re.finditer(r'"path"\s+"([^"]+)"', content):
                    lib_path = Path(m.group(1).replace("\\\\", "\\"))
                    candidates.append(lib_path / "steamapps" / "common" / "SteamVR" / "bin" / "win64" / "vrpathreg.exe")
                    candidates.append(lib_path / "steamapps" / "common" / "SteamVR" / "bin" / "vrpathreg.exe")
            except OSError:
                pass

        for c in candidates:
            if c.exists():
                return c
        return None

    @staticmethod
    def register_steamvr_app(steam_path: Path, non_steam_id: int, app_name: str, exe_path: Path):
        """Enregistre le manifeste OpenVR et met à jour l'horodatage pour remonter dans les jeux récents SteamVR."""
        steam_config_dir = steam_path / "config"
        vrappconfig_dir = steam_config_dir / "vrappconfig"
        vrappconfig_dir.mkdir(parents=True, exist_ok=True)

        now_ts = str(int(time.time()))
        app_key = f"steam.app.{non_steam_id}"
        manifest_file = vrappconfig_dir / f"{app_key}.vrmanifest"

        manifest_data = {
            "source": "builtin",
            "applications": [
                {
                    "app_key": app_key,
                    "launch_type": "binary",
                    "binary_path_windows": str(exe_path),
                    "working_directory": str(exe_path.parent),
                    "is_dashboard_overlay": False,
                    "strings": {
                        "en_us": {
                            "name": app_name,
                            "description": f"{app_name} (Added via Steam Auto-Grid)",
                        },
                        "fr_fr": {
                            "name": app_name,
                            "description": f"{app_name} (Ajouté via Steam Auto-Grid)",
                        },
                    },
                }
            ],
        }
        manifest_file.write_text(json.dumps(manifest_data, indent=4, ensure_ascii=False), encoding="utf-8")

        vrapp_cfg_file = vrappconfig_dir / f"{app_key}.vrappconfig"
        vrapp_cfg_data = {
            "autolaunch": False,
            "last_launch_time": now_ts,
        }
        vrapp_cfg_file.write_text(json.dumps(vrapp_cfg_data, indent=4), encoding="utf-8")

        manifest_str = str(manifest_file.resolve())

        appconfig_file = steam_config_dir / "appconfig.json"
        if appconfig_file.exists():
            try:
                appconfig = json.loads(appconfig_file.read_text(encoding="utf-8"))
            except Exception:
                appconfig = {}
        else:
            appconfig = {}

        manifest_paths = appconfig.get("manifest_paths", [])
        if not isinstance(manifest_paths, list):
            manifest_paths = []

        target_norm = manifest_str.lower()
        filtered_paths = [
            p for p in manifest_paths
            if isinstance(p, str) and str(Path(p).resolve()).lower() != target_norm
        ]
        appconfig["manifest_paths"] = [manifest_str, *filtered_paths]
        appconfig_file.write_text(json.dumps(appconfig, indent=4, ensure_ascii=False), encoding="utf-8")

        vrpathreg = SteamBackend.find_vrpathreg(steam_path)
        if vrpathreg:
            try:
                subprocess.run(
                    [str(vrpathreg), "addappmanifest", manifest_str],
                    capture_output=True,
                    text=True,
                    timeout=8,
                    creationflags=subprocess.CREATE_NO_WINDOW,
                )
            except Exception:
                pass


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.lang = detect_system_language()
        self.geometry("900x850")
        self.minsize(850, 810)
        self.configure(fg_color=BG_DARK)

        self._apply_window_icon()

        blank_pil = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
        self._empty_img = ctk.CTkImage(light_image=blank_pil, dark_image=blank_pil, size=(1, 1))

        self.steam_path = SteamBackend.get_steam_path()
        self.user_dir = SteamBackend.get_active_userdata(self.steam_path) if self.steam_path else None
        self.existing_collections: list[str] = (
            SteamBackend.get_existing_collections(self.user_dir) if self.user_dir else []
        )

        self.game_dir: Path | None = None
        self.exe_list: list[Path] = []
        self.search_results: list[dict] = []
        self.preview_refs = [None, None, None, None]
        self.custom_artworks: list[Path | None] = [None, None, None, None]
        self.cached_clienticon_hash: str = ""
        self.logo_img_ref = None

        self.vr_var = ctk.BooleanVar(value=False)
        self.cloud_fix_var = ctk.BooleanVar(value=True)
        self.vr_badge_mode: str | None = None

        self._autocomplete_after_id = None
        self._appid_after_id = None
        self._autocomplete_popup: ctk.CTkToplevel | None = None
        self._collections_popup: ctk.CTkToplevel | None = None
        self._preview_request_id: int = 0
        self._last_loaded_appid: str = ""
        self._programmatic_appid_update: bool = False

        self._build_ui()
        self._apply_language()
        self._check_initial_context()
        self.after(1500, lambda: self._check_updates(silent=True))

        self.bind("<Button-1>", self._on_global_click)
        self.bind("<Configure>", lambda e: self._close_popups())

    def t(self, key: str, **kwargs) -> str:
        text = STRINGS.get(self.lang, STRINGS["en"]).get(key, key)
        return text.format(**kwargs) if kwargs else text

    def _set_appid_programmatically(self, new_appid: str):
        """Met à jour le champ Steam AppID sans redéclencher les événements KeyRelease/FocusOut."""
        self._programmatic_appid_update = True
        if self._appid_after_id:
            self.after_cancel(self._appid_after_id)
            self._appid_after_id = None
        try:
            self.appid_entry.delete(0, "end")
            self.appid_entry.insert(0, new_appid)
            self._last_loaded_appid = new_appid
        finally:
            self.after(50, lambda: setattr(self, "_programmatic_appid_update", False))

    def _apply_window_icon(self):
        for name in ("icon_win.ico", "icon.ico"):
            ico_path = get_resource_path(name)
            if ico_path.exists():
                try:
                    self.iconbitmap(default=str(ico_path))
                    break
                except Exception:
                    continue

    def _load_brand_logo(self, size: tuple[int, int] = (48, 48)) -> ctk.CTkImage | None:
        for candidate in ("icon.png", "icon.ico", "icon_win.ico"):
            img_path = get_resource_path(candidate)
            if img_path.exists():
                try:
                    pil_img = Image.open(img_path).convert("RGBA")
                    return ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=size)
                except Exception:
                    continue
        return None

    def _build_ui(self):
        # --- En-tête avec icône de marque & sélecteur FR | EN ---
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=24, pady=(14, 6))

        self.logo_img_ref = self._load_brand_logo((48, 48))
        if self.logo_img_ref:
            logo_lbl = ctk.CTkLabel(header, image=self.logo_img_ref, text="")
            logo_lbl.pack(side="left", padx=(0, 12))

        title_box = ctk.CTkFrame(header, fg_color="transparent")
        title_box.pack(side="left")

        title_row = ctk.CTkFrame(title_box, fg_color="transparent")
        title_row.pack(anchor="w")

        ctk.CTkLabel(
            title_row,
            text="STEAM ",
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            text_color=ACCENT_BLUE,
        ).pack(side="left")

        ctk.CTkLabel(
            title_row,
            text="AUTO-GRID",
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            text_color="white",
        ).pack(side="left")

        self.subtitle_lbl = ctk.CTkLabel(
            title_box,
            text="",
            font=ctk.CTkFont(size=12),
            text_color=TEXT_MUTED,
        )
        self.subtitle_lbl.pack(anchor="w")

        self.lang_switch = ctk.CTkSegmentedButton(
            header,
            values=["FR", "EN"],
            width=74,
            height=28,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#161B24",
            selected_color=ACCENT_BLUE,
            selected_hover_color="#008AD1",
            unselected_color="#161B24",
            unselected_hover_color="#222A38",
            text_color="white",
            command=self._on_language_switch,
        )
        self.lang_switch.set(self.lang.upper())
        self.lang_switch.pack(side="right", padx=(10, 0))

        self.btn_update = ctk.CTkButton(
            header,
            text=f"↻ v{APP_VERSION}",
            width=82,
            height=28,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#161B24",
            hover_color="#222A38",
            border_width=1,
            border_color=CARD_BORDER,
            text_color="#D0D7E2",
            command=lambda: self._check_updates(silent=False),
        )
        self.btn_update.pack(side="right", padx=(10, 0))

        self.steam_badge = ctk.CTkLabel(
            header,
            text="",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=ACCENT_GREEN if self.user_dir else "#FF5252",
        )
        self.steam_badge.pack(side="right")

        # --- Carte 1 : Dossier & Exécutable ---
        card_folder = ctk.CTkFrame(self, fg_color=CARD_BG, corner_radius=12, border_width=1, border_color=CARD_BORDER)
        card_folder.pack(fill="x", padx=24, pady=6)

        self.card1_lbl = ctk.CTkLabel(
            card_folder, text="", font=ctk.CTkFont(size=14, weight="bold"), text_color="white"
        )
        self.card1_lbl.pack(anchor="w", padx=16, pady=(10, 6))

        row_dir = ctk.CTkFrame(card_folder, fg_color="transparent")
        row_dir.pack(fill="x", padx=16, pady=(0, 8))

        self.dir_entry = ctk.CTkEntry(
            row_dir,
            height=35,
            fg_color=PREVIEW_BG,
            border_color=CARD_BORDER,
        )
        self.dir_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.btn_browse = ctk.CTkButton(
            row_dir,
            text="",
            width=120,
            height=35,
            font=ctk.CTkFont(weight="bold"),
            fg_color=ACCENT_BLUE,
            hover_color="#008AD1",
            text_color="#06080B",
            command=self._browse_folder,
        )
        self.btn_browse.pack(side="right")

        row_exe = ctk.CTkFrame(card_folder, fg_color="transparent")
        row_exe.pack(fill="x", padx=16, pady=(0, 12))

        self.exe_lbl = ctk.CTkLabel(row_exe, text="", text_color=TEXT_MUTED, width=135, anchor="w")
        self.exe_lbl.pack(side="left")
        self.exe_combo = ctk.CTkComboBox(
            row_exe,
            values=[""],
            height=32,
            state="readonly",
            fg_color=PREVIEW_BG,
            border_color=CARD_BORDER,
        )
        self.exe_combo.pack(side="left", fill="x", expand=True)

        # --- Carte 2 : Identification Steam, Lancement, Collections, VR & Cloud ---
        card_id = ctk.CTkFrame(self, fg_color=CARD_BG, corner_radius=12, border_width=1, border_color=CARD_BORDER)
        card_id.pack(fill="x", padx=24, pady=6)

        self.card2_lbl = ctk.CTkLabel(
            card_id, text="", font=ctk.CTkFont(size=14, weight="bold"), text_color="white"
        )
        self.card2_lbl.pack(anchor="w", padx=16, pady=(10, 6))

        row_name = ctk.CTkFrame(card_id, fg_color="transparent")
        row_name.pack(fill="x", padx=16, pady=(0, 8))

        self.name_lbl = ctk.CTkLabel(row_name, text="", text_color=TEXT_MUTED, width=135, anchor="w")
        self.name_lbl.pack(side="left")
        self.name_entry = ctk.CTkEntry(
            row_name,
            height=34,
            fg_color=PREVIEW_BG,
            border_color=CARD_BORDER,
        )
        self.name_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.name_entry.bind("<KeyRelease>", self._on_name_key_release)
        self.name_entry.bind("<Return>", self._on_search_enter_key)
        self.name_entry.bind("<Tab>", self._on_name_tab_key)

        self.btn_search = ctk.CTkButton(
            row_name,
            text="",
            width=120,
            height=34,
            fg_color="#1D2432",
            hover_color="#2A3447",
            border_width=1,
            border_color=CARD_BORDER,
            command=self._trigger_search,
        )
        self.btn_search.pack(side="right")

        row_appid = ctk.CTkFrame(card_id, fg_color="transparent")
        row_appid.pack(fill="x", padx=16, pady=(0, 8))

        self.appid_lbl = ctk.CTkLabel(row_appid, text="", text_color=TEXT_MUTED, width=135, anchor="w")
        self.appid_lbl.pack(side="left")
        self.appid_entry = ctk.CTkEntry(
            row_appid,
            width=130,
            height=34,
            fg_color=PREVIEW_BG,
            border_color=CARD_BORDER,
        )
        self.appid_entry.pack(side="left", padx=(0, 10))
        self.appid_entry.bind("<KeyRelease>", self._on_appid_key_release)
        self.appid_entry.bind("<FocusOut>", self._on_appid_commit)
        self.appid_entry.bind("<Return>", self._on_appid_enter_key)

        self.results_combo = ctk.CTkComboBox(
            row_appid,
            values=[""],
            height=34,
            state="readonly",
            fg_color=PREVIEW_BG,
            border_color=CARD_BORDER,
            command=self._on_result_selected,
        )
        self.results_combo.pack(side="left", fill="x", expand=True)

        row_extra = ctk.CTkFrame(card_id, fg_color="transparent")
        row_extra.pack(fill="x", padx=16, pady=(0, 8))

        self.launch_lbl = ctk.CTkLabel(row_extra, text="", text_color=TEXT_MUTED, width=135, anchor="w")
        self.launch_lbl.pack(side="left")
        self.launch_entry = ctk.CTkEntry(
            row_extra,
            height=32,
            fg_color=PREVIEW_BG,
            border_color=CARD_BORDER,
        )
        self.launch_entry.pack(side="left", fill="x", expand=True, padx=(0, 12))

        self.tags_lbl = ctk.CTkLabel(row_extra, text="", text_color=TEXT_MUTED, width=85, anchor="w")
        self.tags_lbl.pack(side="left")
        self.tags_entry = ctk.CTkEntry(
            row_extra,
            width=250,
            height=32,
            fg_color=PREVIEW_BG,
            border_color=CARD_BORDER,
        )
        self.tags_entry.pack(side="left")
        self.tags_entry.bind("<FocusIn>", lambda e: self._show_collections_popup())
        self.tags_entry.bind("<KeyRelease>", self._on_collections_key_release)
        self.tags_entry.bind("<Tab>", self._on_collections_tab_key)

        row_vr = ctk.CTkFrame(card_id, fg_color="transparent")
        row_vr.pack(fill="x", padx=16, pady=(0, 6))

        self.vr_checkbox = ctk.CTkCheckBox(
            row_vr,
            text="",
            variable=self.vr_var,
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#E0E6ED",
            fg_color=ACCENT_BLUE,
            hover_color="#008AD1",
        )
        self.vr_checkbox.pack(side="left")

        self.vr_badge = ctk.CTkLabel(
            row_vr,
            text="",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=ACCENT_GREEN,
        )
        self.vr_badge.pack(side="right")

        row_cloud = ctk.CTkFrame(card_id, fg_color="transparent")
        row_cloud.pack(fill="x", padx=16, pady=(0, 12))

        self.cloud_fix_checkbox = ctk.CTkCheckBox(
            row_cloud,
            text="",
            variable=self.cloud_fix_var,
            font=ctk.CTkFont(size=12),
            text_color="#B8C2D0",
            fg_color=ACCENT_ORANGE,
            hover_color="#D97700",
        )
        self.cloud_fix_checkbox.pack(side="left")

        # --- Carte 3 : Aperçu des 4 visuels (cliquables pour image locale) ---
        card_prev = ctk.CTkFrame(self, fg_color=CARD_BG, corner_radius=12, border_width=1, border_color=CARD_BORDER)
        card_prev.pack(fill="both", expand=True, padx=24, pady=6)

        prev_header = ctk.CTkFrame(card_prev, fg_color="transparent")
        prev_header.pack(fill="x", padx=16, pady=(10, 4))

        self.card3_lbl = ctk.CTkLabel(
            prev_header, text="", font=ctk.CTkFont(size=14, weight="bold"), text_color="white"
        )
        self.card3_lbl.pack(side="left")

        self.btn_preview = ctk.CTkButton(
            prev_header,
            text="",
            width=125,
            height=28,
            fg_color="#1D2432",
            hover_color="#2A3447",
            border_width=1,
            border_color=CARD_BORDER,
            command=self._reset_and_load_previews,
        )
        self.btn_preview.pack(side="right")

        self.preview_box = ctk.CTkFrame(card_prev, fg_color=PREVIEW_BG, corner_radius=8)
        self.preview_box.pack(fill="both", expand=True, padx=16, pady=(4, 12))

        self.preview_labels = []
        self.preview_caption_labels = []
        self.grid_colors = [ACCENT_BLUE, ACCENT_GREEN, ACCENT_ORANGE, ACCENT_PURPLE]
        self.grid_sizes = [(82, 122), (155, 50), (135, 72), (145, 68)]

        for idx, border_col in enumerate(self.grid_colors):
            col = ctk.CTkFrame(
                self.preview_box,
                fg_color="#10141C",
                corner_radius=8,
                border_width=2,
                border_color=border_col,
                cursor="hand2",
            )
            col.pack(side="left", fill="both", expand=True, padx=6, pady=8)

            lbl_img = ctk.CTkLabel(col, image=self._empty_img, text="", text_color=TEXT_MUTED, height=116, cursor="hand2")
            lbl_img.pack(expand=True, padx=4, pady=(6, 2))

            lbl_cap = ctk.CTkLabel(
                col,
                text="",
                font=ctk.CTkFont(size=11, weight="bold"),
                text_color=border_col,
                cursor="hand2",
            )
            lbl_cap.pack(pady=(0, 6))

            for widget in (col, lbl_img, lbl_cap):
                widget.bind("<Button-1>", lambda e, i=idx: self._pick_custom_artwork(i))

            self.preview_labels.append(lbl_img)
            self.preview_caption_labels.append(lbl_cap)

        # --- Barre d'action inférieure ---
        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=24, pady=(6, 4))

        self.status_lbl = ctk.CTkLabel(footer, text="", font=ctk.CTkFont(size=12), text_color=TEXT_MUTED)
        self.status_lbl.pack(side="left")

        self.btn_inject = ctk.CTkButton(
            footer,
            text="",
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color=ACCENT_GREEN,
            hover_color=ACCENT_GREEN_HOVER,
            text_color="#050806",
            height=42,
            width=330,
            command=self._start_injection,
        )
        self.btn_inject.pack(side="right")

        # --- Crédits développeur ---
        credits_bar = ctk.CTkFrame(self, fg_color="transparent")
        credits_bar.pack(fill="x", padx=24, pady=(2, 14))

        self.dev_lbl = ctk.CTkLabel(
            credits_bar,
            text="",
            font=ctk.CTkFont(size=12),
            text_color=TEXT_MUTED,
            cursor="hand2",
        )
        self.dev_lbl.pack(side="right")
        self.dev_lbl.bind("<Button-1>", lambda e: webbrowser.open("https://github.com/Jessy-JNKZ"))

    # --- Popup automatique sur le champ Collections (comme Nom dans Steam) ---
    def _get_filtered_collections(self) -> list[str]:
        raw = self.tags_entry.get()
        current_token = raw.split(",")[-1].strip().lower() if "," in raw else raw.strip().lower()
        existing_tokens = {x.strip().lower() for x in raw.split(",") if x.strip()}
        if current_token in existing_tokens and "," in raw:
            existing_tokens.discard(current_token)

        candidates = [
            c for c in self.existing_collections
            if c.lower() not in existing_tokens and (not current_token or current_token in c.lower())
        ]
        return candidates[:6]

    def _on_collections_key_release(self, event):
        if event.keysym in {"Return", "Tab", "Escape", "Up", "Down", "Left", "Right", "Shift_L", "Shift_R", "Control_L", "Control_R"}:
            if event.keysym == "Escape":
                self._close_collections_popup()
            return
        self._show_collections_popup()

    def _on_collections_tab_key(self, event):
        matches = self._get_filtered_collections()
        if matches:
            self._select_collection_suggestion(matches[0])
            return "break"
        return None

    def _show_collections_popup(self):
        matches = self._get_filtered_collections()
        self._close_collections_popup()
        if not matches:
            return

        popup = ctk.CTkToplevel(self)
        popup.wm_overrideredirect(True)
        popup.configure(fg_color=CARD_BORDER)
        popup.attributes("-topmost", True)

        x = self.tags_entry.winfo_rootx()
        y = self.tags_entry.winfo_rooty() + self.tags_entry.winfo_height() + 2
        w = max(self.tags_entry.winfo_width(), 220)
        row_h = 28
        h = len(matches) * row_h + 4
        popup.geometry(f"{w}x{h}+{x}+{y}")

        container = ctk.CTkFrame(popup, fg_color="#141923", corner_radius=6)
        container.pack(fill="both", expand=True, padx=1, pady=1)

        for idx, col_name in enumerate(matches):
            btn = ctk.CTkButton(
                container,
                text=f"  {col_name}",
                anchor="w",
                height=row_h - 2,
                corner_radius=4,
                font=ctk.CTkFont(size=12),
                fg_color="#1C2433" if idx == 0 else "transparent",
                hover_color="#253044",
                text_color="white",
                command=lambda name=col_name: self._select_collection_suggestion(name),
            )
            btn.pack(fill="x", padx=2, pady=1)

        self._collections_popup = popup

    def _select_collection_suggestion(self, col_name: str):
        self._close_collections_popup()
        raw = self.tags_entry.get()
        if "," in raw:
            prefix = raw.rsplit(",", 1)[0].strip()
            combined = f"{prefix}, {col_name}" if prefix else col_name
        else:
            combined = col_name
        self.tags_entry.delete(0, "end")
        self.tags_entry.insert(0, combined)

    def _close_collections_popup(self):
        if self._collections_popup is not None:
            try:
                self._collections_popup.destroy()
            except Exception:
                pass
            self._collections_popup = None

    def _close_popups(self):
        self._close_autocomplete()
        self._close_collections_popup()

    # --- Gestion Bilingue FR / EN ---
    def _on_language_switch(self, choice: str):
        self.lang = choice.lower()
        self._close_popups()
        self._apply_language()

    def _apply_language(self):
        self.title(self.t("window_title"))
        self.subtitle_lbl.configure(text=self.t("subtitle"))
        self.steam_badge.configure(text=self.t("steam_ok") if self.user_dir else self.t("steam_missing"))

        self.card1_lbl.configure(text=self.t("card1_title"))
        self.dir_entry.configure(placeholder_text=self.t("dir_placeholder"))
        self.btn_browse.configure(text=self.t("browse"))
        self.exe_lbl.configure(text=self.t("exe_label"))
        if not self.exe_list:
            default_exe_txt = self.t("no_exe") if self.game_dir else self.t("no_folder")
            self.exe_combo.configure(values=[default_exe_txt])
            self.exe_combo.set(default_exe_txt)

        self.card2_lbl.configure(text=self.t("card2_title"))
        self.name_lbl.configure(text=self.t("name_label"))
        self.name_entry.configure(placeholder_text=self.t("name_placeholder"))
        self.btn_search.configure(text=self.t("search_btn"))
        self.appid_lbl.configure(text=self.t("appid_label"))
        self.appid_entry.configure(placeholder_text=self.t("appid_placeholder"))
        if not self.search_results and not self.appid_entry.get().strip():
            self.results_combo.configure(values=[self.t("results_placeholder")])
            self.results_combo.set(self.t("results_placeholder"))

        self.launch_lbl.configure(text=self.t("launch_label"))
        self.launch_entry.configure(placeholder_text=self.t("launch_placeholder"))
        self.tags_lbl.configure(text=self.t("tags_label"))
        self.tags_entry.configure(placeholder_text=self.t("tags_placeholder"))

        self.vr_checkbox.configure(text=self.t("vr_checkbox"))
        if self.vr_badge_mode == "local":
            self.vr_badge.configure(text=self.t("vr_local_badge"))
        elif self.vr_badge_mode == "store":
            self.vr_badge.configure(text=self.t("vr_store_badge"))
        else:
            self.vr_badge.configure(text="")

        self.cloud_fix_checkbox.configure(text=self.t("cloud_fix_checkbox"))

        self.card3_lbl.configure(text=self.t("card3_title"))
        self.btn_preview.configure(text=self.t("preview_btn"))

        grid_keys = ["grid_cover", "grid_hero", "grid_logo", "grid_header"]
        for idx, (cap_lbl, img_lbl, gkey) in enumerate(zip(self.preview_caption_labels, self.preview_labels, grid_keys)):
            suffix = self.t("local_custom_tag") if self.custom_artworks[idx] else ""
            cap_lbl.configure(text=f"■ {self.t(gkey)}{suffix}")
            if self.preview_refs[idx] is None:
                img_lbl.configure(image=self._empty_img, text=self.t("no_preview"))

        self.status_lbl.configure(text=self.t("status_ready"), text_color=TEXT_MUTED)
        self.btn_inject.configure(text=self.t("inject_btn"))
        self.dev_lbl.configure(text=self.t("credits"))

    # --- Autocomplétion & Raccourcis Clavier (Entrée / Tab / AppID) ---
    def _on_name_key_release(self, event):
        if event.keysym in {"Return", "Tab", "Escape", "Up", "Down", "Left", "Right", "Shift_L", "Shift_R", "Control_L", "Control_R"}:
            if event.keysym == "Escape":
                self._close_autocomplete()
            return

        if self._autocomplete_after_id:
            self.after_cancel(self._autocomplete_after_id)

        query = self.name_entry.get().strip()
        if len(query) < 3:
            self._close_autocomplete()
            return

        self._autocomplete_after_id = self.after(350, lambda: self._fetch_autocomplete_suggestions(query))

    def _on_search_enter_key(self, event):
        self._close_autocomplete()
        self._trigger_search()
        return "break"

    def _on_appid_key_release(self, event):
        if self._programmatic_appid_update:
            return
        if event.keysym in {"Return", "Tab", "Escape", "Up", "Down", "Left", "Right", "Shift_L", "Shift_R", "Control_L", "Control_R"}:
            return
        if self._appid_after_id:
            self.after_cancel(self._appid_after_id)
        self._appid_after_id = self.after(450, lambda: self._on_appid_commit(force=False))

    def _on_appid_enter_key(self, event):
        self._close_autocomplete()
        if self._appid_after_id:
            self.after_cancel(self._appid_after_id)
        self._on_appid_commit(force=True)
        return "break"

    def _on_appid_commit(self, event=None, force: bool = False):
        if self._programmatic_appid_update:
            return
        appid = self.appid_entry.get().strip()
        if not appid.isdigit():
            return
        if not force and appid == self._last_loaded_appid:
            return
        self._last_loaded_appid = appid
        self.cached_clienticon_hash = ""
        self._sync_official_app_details(appid, update_name=True)
        self._reset_and_load_previews()

    def _on_name_tab_key(self, event):
        if self.search_results:
            first = self.search_results[0]
            self._select_suggestion(first)
            return "break"
        return None

    def _fetch_autocomplete_suggestions(self, query: str):
        current_lang = self.lang

        def worker():
            try:
                items = SteamBackend.search_steam_store(query, lang=current_lang)
                self.after(0, lambda: self._show_autocomplete_popup(query, items))
            except Exception:
                pass

        threading.Thread(target=worker, daemon=True).start()

    def _show_autocomplete_popup(self, query: str, items: list[dict]):
        if self.name_entry.get().strip() != query or not items:
            self._close_autocomplete()
            return

        self.search_results = items
        labels = [f"{it['name']} (ID: {it['id']})" for it in items]
        self.results_combo.configure(values=labels)
        self.results_combo.set(labels[0])

        self._close_autocomplete()

        popup = ctk.CTkToplevel(self)
        popup.wm_overrideredirect(True)
        popup.configure(fg_color=CARD_BORDER)
        popup.attributes("-topmost", True)

        x = self.name_entry.winfo_rootx()
        y = self.name_entry.winfo_rooty() + self.name_entry.winfo_height() + 2
        w = self.name_entry.winfo_width()
        row_h = 30
        h = len(items) * row_h + 4
        popup.geometry(f"{w}x{h}+{x}+{y}")

        container = ctk.CTkFrame(popup, fg_color="#141923", corner_radius=6)
        container.pack(fill="both", expand=True, padx=1, pady=1)

        for idx, item in enumerate(items):
            btn = ctk.CTkButton(
                container,
                text=f"  {item['name']}  (ID: {item['id']})",
                anchor="w",
                height=row_h - 2,
                corner_radius=4,
                font=ctk.CTkFont(size=12),
                fg_color="#1C2433" if idx == 0 else "transparent",
                hover_color="#253044",
                text_color="white",
                command=lambda it=item: self._select_suggestion(it),
            )
            btn.pack(fill="x", padx=2, pady=1)

        self._autocomplete_popup = popup

    def _select_suggestion(self, item: dict):
        self._close_autocomplete()
        name = item["name"]
        appid = str(item["id"])
        self.cached_clienticon_hash = ""
        self.name_entry.delete(0, "end")
        self.name_entry.insert(0, name)
        self._set_appid_programmatically(appid)
        self.results_combo.set(f"{name} (ID: {appid})")
        self.status_lbl.configure(text=self.t("match_found_status", name=name, id=appid), text_color=ACCENT_GREEN)
        self._sync_official_app_details(appid, update_name=False)
        self._reset_and_load_previews()

    def _close_autocomplete(self):
        if self._autocomplete_popup is not None:
            try:
                self._autocomplete_popup.destroy()
            except Exception:
                pass
            self._autocomplete_popup = None

    def _on_global_click(self, event):
        widget = event.widget
        if self._autocomplete_popup is not None:
            try:
                if not (str(widget).startswith(str(self._autocomplete_popup)) or widget == self.name_entry._entry):
                    self._close_autocomplete()
            except Exception:
                self._close_autocomplete()

        if self._collections_popup is not None:
            try:
                if not (str(widget).startswith(str(self._collections_popup)) or widget == self.tags_entry._entry):
                    self._close_collections_popup()
            except Exception:
                self._close_collections_popup()

    # --- Remplacement manuel d'un visuel au clic ---
    def _pick_custom_artwork(self, index: int):
        file_path = filedialog.askopenfilename(
            title=self.t("select_img_dialog"),
            filetypes=[("Images", "*.png *.jpg *.jpeg *.webp"), ("All files", "*.*")],
        )
        if not file_path:
            return

        chosen = Path(file_path)
        try:
            pil_img = Image.open(chosen)
            ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=self.grid_sizes[index])
            self.custom_artworks[index] = chosen
            self.preview_refs[index] = ctk_img
            self.preview_labels[index].configure(image=ctk_img, text="")
            grid_keys = ["grid_cover", "grid_hero", "grid_logo", "grid_header"]
            self.preview_caption_labels[index].configure(
                text=f"■ {self.t(grid_keys[index])}{self.t('local_custom_tag')}"
            )
        except Exception as exc:
            messagebox.showerror(self.t("err_title"), str(exc))

    def _reset_and_load_previews(self):
        self.custom_artworks = [None, None, None, None]
        grid_keys = ["grid_cover", "grid_hero", "grid_logo", "grid_header"]
        for cap_lbl, gkey in zip(self.preview_caption_labels, grid_keys):
            cap_lbl.configure(text=f"■ {self.t(gkey)}")
        self._load_previews()

    # --- Gestion des mises à jour GitHub ---
    def _check_updates(self, silent: bool = False):
        if not silent:
            self.btn_update.configure(state="disabled", text=self.t("checking_updates"))
            self.status_lbl.configure(text=self.t("searching_updates"), text_color=ACCENT_BLUE)

        def worker():
            try:
                release = AutoUpdater.check_latest_release()
                self.after(0, lambda: self._on_update_checked(release, silent))
            except Exception as exc:
                if not silent:
                    err_msg = str(exc) or type(exc).__name__
                    self.after(0, lambda: self._on_update_check_failed(err_msg))
                else:
                    self.after(0, lambda: self.btn_update.configure(state="normal", text=f"↻ v{APP_VERSION}"))

        threading.Thread(target=worker, daemon=True).start()

    def _on_update_check_failed(self, err: str):
        self.btn_update.configure(state="normal", text=f"↻ v{APP_VERSION}")
        self.status_lbl.configure(text=self.t("update_check_failed", err=err), text_color="#FF5252")

    def _on_update_checked(self, release: dict | None, silent: bool):
        self.btn_update.configure(state="normal", text=f"↻ v{APP_VERSION}")
        if not release:
            if not silent:
                self.status_lbl.configure(text=self.t("up_to_date_status"), text_color=ACCENT_GREEN)
                messagebox.showinfo(self.t("up_to_date_title"), self.t("up_to_date_msg"))
            return

        new_tag = release["tag"]
        self.btn_update.configure(text=f"⬆ {new_tag}", fg_color=ACCENT_GREEN, text_color="#050806")
        self.status_lbl.configure(text=self.t("update_avail_status", tag=new_tag), text_color=ACCENT_GREEN)

        is_frozen = getattr(sys, "frozen", False)
        if is_frozen and release.get("exe_url"):
            ask = messagebox.askyesno(
                self.t("update_avail_title"),
                self.t("update_avail_auto_msg", tag=new_tag, cur=APP_VERSION),
            )
            if ask:
                self._perform_auto_update(release["exe_url"], new_tag)
        else:
            ask = messagebox.askyesno(
                self.t("update_avail_title"),
                self.t("update_avail_web_msg", tag=new_tag),
            )
            if ask:
                webbrowser.open(release["html_url"])

    def _perform_auto_update(self, exe_url: str, new_tag: str):
        self.btn_update.configure(state="disabled")
        self.btn_inject.configure(state="disabled")
        self.status_lbl.configure(text=self.t("downloading_update", tag=new_tag, pct=0), text_color=ACCENT_BLUE)

        def on_progress(pct: int):
            self.after(0, lambda: self.status_lbl.configure(text=self.t("downloading_update", tag=new_tag, pct=pct), text_color=ACCENT_BLUE))

        def worker():
            try:
                AutoUpdater.download_and_replace_exe(exe_url, progress_callback=on_progress)
                self.after(0, self._finish_auto_update)
            except Exception as exc:
                err_msg = str(exc) or type(exc).__name__
                self.after(0, lambda: self._on_update_error(err_msg))

        threading.Thread(target=worker, daemon=True).start()

    def _finish_auto_update(self):
        self.status_lbl.configure(text=self.t("update_restarting"), text_color=ACCENT_GREEN)
        self.destroy()
        sys.exit(0)

    def _on_update_error(self, err: str):
        self.btn_update.configure(state="normal")
        self.btn_inject.configure(state="normal")
        self.status_lbl.configure(text=self.t("update_err_status", err=err), text_color="#FF5252")
        messagebox.showerror(self.t("update_err_title"), self.t("update_err_msg", err=err))

    # --- Contexte & Dossier de jeu ---
    def _check_initial_context(self):
        cwd = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path.cwd()
        exes = SteamBackend.scan_executables(cwd)
        if exes:
            self._load_game_folder(cwd)

    def _browse_folder(self):
        folder = filedialog.askdirectory(title=self.t("browse_dialog"))
        if folder:
            self._load_game_folder(Path(folder))

    def _load_game_folder(self, folder: Path):
        self.game_dir = folder
        self.custom_artworks = [None, None, None, None]
        self.cached_clienticon_hash = ""
        self.dir_entry.delete(0, "end")
        self.dir_entry.insert(0, str(folder))

        self.exe_list = SteamBackend.scan_executables(folder)
        if self.exe_list:
            self.exe_combo.configure(values=[p.name for p in self.exe_list])
            self.exe_combo.set(self.exe_list[0].name)
        else:
            self.exe_combo.configure(values=[self.t("no_exe")])
            self.exe_combo.set(self.t("no_exe"))

        inferred_name = SteamBackend.infer_game_name(folder)
        self.name_entry.delete(0, "end")
        self.name_entry.insert(0, inferred_name)

        is_local_vr = SteamBackend.detect_local_vr(folder)
        self.vr_var.set(is_local_vr)
        self.vr_badge_mode = "local" if is_local_vr else None
        self.vr_badge.configure(text=self.t("vr_local_badge") if is_local_vr else "")

        local_id, source_file = SteamBackend.detect_local_appid(folder)
        if local_id:
            self._set_appid_programmatically(local_id)
            self.status_lbl.configure(text=self.t("local_id_found", file=source_file, id=local_id), text_color=ACCENT_GREEN)
            self._sync_official_app_details(local_id, update_name=True)
            self._reset_and_load_previews()
        else:
            self._trigger_search()

    def _sync_official_app_details(self, appid: str, update_name: bool = False):
        current_lang = self.lang

        def worker():
            details = SteamBackend.fetch_steam_app_details(appid, lang=current_lang)
            if not details:
                return
            official_name = details.get("name")
            api_vr = details.get("is_vr", False)
            clienticon_hash = details.get("clienticon", "")

            def apply_details():
                if self.appid_entry.get().strip() != appid:
                    return
                if clienticon_hash:
                    self.cached_clienticon_hash = clienticon_hash
                if update_name and official_name:
                    self.name_entry.delete(0, "end")
                    self.name_entry.insert(0, official_name)
                    self.results_combo.configure(values=[f"{official_name} (ID: {appid})"])
                    self.results_combo.set(f"{official_name} (ID: {appid})")
                    self.status_lbl.configure(
                        text=self.t("identified_status", name=official_name, id=appid),
                        text_color=ACCENT_GREEN,
                    )
                if api_vr:
                    self.vr_var.set(True)
                    self.vr_badge_mode = "store"
                    self.vr_badge.configure(text=self.t("vr_store_badge"))

            self.after(0, apply_details)

        threading.Thread(target=worker, daemon=True).start()

    def _trigger_search(self):
        query = self.name_entry.get().strip()
        if not query:
            return
        self.status_lbl.configure(text=self.t("searching_steam", query=query), text_color=ACCENT_BLUE)
        current_lang = self.lang

        def worker():
            try:
                items = SteamBackend.search_steam_store(query, lang=current_lang)
                self.after(0, lambda: self._apply_search_results(items))
            except Exception as exc:
                err_msg = str(exc) or type(exc).__name__
                self.after(0, lambda: self.status_lbl.configure(text=self.t("search_err", err=err_msg), text_color="#FF5252"))

        threading.Thread(target=worker, daemon=True).start()

    def _apply_search_results(self, items: list[dict]):
        self.search_results = items
        if not items:
            self.results_combo.configure(values=[self.t("no_results")])
            self.results_combo.set(self.t("no_results"))
            self.status_lbl.configure(text=self.t("no_match_status"), text_color=ACCENT_ORANGE)
            return

        labels = [f"{it['name']} (ID: {it['id']})" for it in items]
        self.results_combo.configure(values=labels)
        self.results_combo.set(labels[0])

        first_name = items[0]["name"]
        first_id = str(items[0]["id"])
        self.cached_clienticon_hash = ""
        self.name_entry.delete(0, "end")
        self.name_entry.insert(0, first_name)
        self._set_appid_programmatically(first_id)
        self.status_lbl.configure(text=self.t("match_found_status", name=first_name, id=first_id), text_color=ACCENT_GREEN)
        self._sync_official_app_details(first_id, update_name=False)
        self._reset_and_load_previews()

    def _on_result_selected(self, choice: str):
        m = re.search(r"^(.*)\s+\(ID:\s*(\d+)\)$", choice)
        if m:
            selected_name = m.group(1).strip()
            selected_id = m.group(2)
            self.cached_clienticon_hash = ""
            self.name_entry.delete(0, "end")
            self.name_entry.insert(0, selected_name)
            self._set_appid_programmatically(selected_id)
            self._sync_official_app_details(selected_id, update_name=False)
            self._reset_and_load_previews()

    def _load_previews(self):
        appid = self.appid_entry.get().strip()
        if not appid.isdigit():
            return

        self._preview_request_id += 1
        req_id = self._preview_request_id

        for idx, lbl in enumerate(self.preview_labels):
            if not (self.custom_artworks[idx] and self.custom_artworks[idx].exists()):
                lbl.configure(image=self._empty_img, text=self.t("loading_preview"))

        filenames = [
            "library_600x900.jpg",
            "library_hero.jpg",
            "logo.png",
            "header.jpg",
        ]

        def worker():
            resolved_map = SteamBackend.resolve_hashed_steam_assets(appid)
            loaded = []
            for idx, (fname, size) in enumerate(zip(filenames, self.grid_sizes)):
                if self.custom_artworks[idx] and self.custom_artworks[idx].exists():
                    try:
                        pil_img = Image.open(self.custom_artworks[idx])
                        loaded.append(ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=size))
                        continue
                    except Exception:
                        pass
                raw_bytes = SteamBackend.download_steam_artwork_bytes(appid, fname, resolved_map=resolved_map)
                if raw_bytes:
                    try:
                        pil_img = Image.open(BytesIO(raw_bytes))
                        loaded.append(ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=size))
                        continue
                    except Exception:
                        pass
                loaded.append(None)
            self.after(0, lambda: self._render_previews(req_id, loaded))

        threading.Thread(target=worker, daemon=True).start()

    def _render_previews(self, req_id: int, images):
        if req_id != self._preview_request_id:
            return
        self.preview_refs = images
        for lbl, img in zip(self.preview_labels, images):
            if img is not None:
                lbl.configure(image=img, text="")
            else:
                lbl.configure(image=self._empty_img, text=self.t("not_available"))

    def _start_injection(self):
        if not self.steam_path or not self.user_dir:
            messagebox.showerror(self.t("err_title"), self.t("err_no_steam"))
            return
        if not self.game_dir or not self.exe_list:
            messagebox.showwarning(self.t("warn_title"), self.t("warn_no_exe"))
            return

        appid = self.appid_entry.get().strip()
        app_name = self.name_entry.get().strip()
        if not appid.isdigit() or not app_name:
            messagebox.showwarning(self.t("warn_title"), self.t("warn_invalid_fields"))
            return

        selected_exe_name = self.exe_combo.get()
        exe_path = next((p for p in self.exe_list if p.name == selected_exe_name), self.exe_list[0])
        is_vr = self.vr_var.get()
        neutralize_cloud = self.cloud_fix_var.get()
        launch_options = self.launch_entry.get().strip()
        raw_tags = self.tags_entry.get().strip()
        tags = [t.strip() for t in raw_tags.split(",") if t.strip()]
        custom_files = list(self.custom_artworks)
        clienticon_hash = self.cached_clienticon_hash

        self._close_popups()
        self.btn_inject.configure(state="disabled")
        self.status_lbl.configure(text=self.t("status_closing_steam"), text_color=ACCENT_BLUE)

        def worker():
            try:
                SteamBackend.force_close_steam(self.steam_path)

                grid_dir = self.user_dir / "config" / "grid"
                grid_dir.mkdir(parents=True, exist_ok=True)
                non_steam_id = SteamBackend.compute_valve_shortcut_id(exe_path, app_name)

                self.after(0, lambda: self.status_lbl.configure(text=self.t("status_generating_icon"), text_color=ACCENT_BLUE))
                square_ico_path = SteamBackend.build_square_icon(
                    grid_dir=grid_dir,
                    non_steam_id=non_steam_id,
                    appid=appid,
                    exe_path=exe_path,
                    clienticon_hash=clienticon_hash,
                    custom_cover_path=custom_files[0],
                )

                self.after(0, lambda: self.status_lbl.configure(text=self.t("status_injecting_shortcut"), text_color=ACCENT_BLUE))
                non_steam_id = SteamBackend.inject_shortcut(
                    user_dir=self.user_dir,
                    app_name=app_name,
                    exe_path=exe_path,
                    is_vr=is_vr,
                    launch_options=launch_options,
                    tags=tags,
                    icon_path=square_ico_path,
                )

                if tags:
                    SteamBackend.apply_collections_in_cloudstorage(self.user_dir, tags, non_steam_id=non_steam_id)

                if is_vr:
                    self.after(0, lambda: self.status_lbl.configure(text=self.t("status_registering_vr"), text_color=ACCENT_BLUE))
                    SteamBackend.register_steamvr_app(self.steam_path, non_steam_id, app_name, exe_path)

                self.after(0, lambda: self.status_lbl.configure(text=self.t("status_downloading_art"), text_color=ACCENT_BLUE))
                resolved_map = SteamBackend.resolve_hashed_steam_assets(appid)
                assets = [
                    ("library_600x900.jpg", f"{non_steam_id}p.jpg"),
                    ("library_hero.jpg", f"{non_steam_id}_hero.jpg"),
                    ("logo.png", f"{non_steam_id}_logo.png"),
                    ("header.jpg", f"{non_steam_id}.jpg"),
                ]

                ok_count = 0
                for idx, (steam_fname, target_fname) in enumerate(assets):
                    target_path = grid_dir / target_fname
                    local_override = custom_files[idx]
                    if local_override and local_override.exists():
                        try:
                            shutil.copy2(local_override, target_path)
                            ok_count += 1
                            continue
                        except Exception:
                            pass
                    raw_bytes = SteamBackend.download_steam_artwork_bytes(appid, steam_fname, resolved_map=resolved_map)
                    if raw_bytes:
                        try:
                            target_path.write_bytes(raw_bytes)
                            ok_count += 1
                        except Exception:
                            pass

                if neutralize_cloud and self.game_dir:
                    SteamBackend.neutralize_steam_appid_txt(self.game_dir)

                updated_cols = SteamBackend.get_existing_collections(self.user_dir)

                self.after(0, lambda: self.status_lbl.configure(text=self.t("status_restarting_steam"), text_color=ACCENT_BLUE))
                SteamBackend.launch_steam(self.steam_path)

                self.after(
                    0,
                    lambda cols=updated_cols: self._on_injection_done(app_name, non_steam_id, ok_count, is_vr, cols),
                )
            except Exception as exc:
                err_msg = str(exc) or f"{type(exc).__name__}"
                self.after(0, lambda: self._on_injection_error(err_msg))

        threading.Thread(target=worker, daemon=True).start()

    def _on_injection_done(
        self,
        app_name: str,
        non_steam_id: int,
        ok_count: int,
        is_vr: bool,
        updated_cols: list[str] | None = None,
    ):
        if updated_cols is not None:
            self.existing_collections = updated_cols
        self.btn_inject.configure(state="normal")
        vr_txt = " + SteamVR" if is_vr else ""
        self.status_lbl.configure(
            text=self.t("done_status", name=app_name, id=non_steam_id, vr=vr_txt, ok=ok_count),
            text_color=ACCENT_GREEN,
        )
        messagebox.showinfo(
            self.t("done_title"),
            self.t("done_msg", name=app_name, vr=vr_txt, ok=ok_count),
        )

    def _on_injection_error(self, err: str):
        self.btn_inject.configure(state="normal")
        self.status_lbl.configure(text=f"Error: {err}", text_color="#FF5252")
        messagebox.showerror(self.t("inject_err_title"), err)


if __name__ == "__main__":
    app = App()
    app.mainloop()