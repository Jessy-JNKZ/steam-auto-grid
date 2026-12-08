<div align="center">
  <img src="./images/icon.png" width="110" alt="Steam Auto-Grid Logo" />
  <h1>Steam Auto-Grid</h1>
  <p>
    <strong>One-click Non-Steam game library injector, SteamVR manifest generator, square icon extractor &amp; official artwork downloader for Windows.</strong>
  </p>

  <p>
    <a href="https://github.com/Jessy-JNKZ/steam-auto-grid/releases/latest">
      <img src="https://img.shields.io/github/v/release/Jessy-JNKZ/steam-auto-grid?style=for-the-badge&color=00FF38&labelColor=11151C&label=Release" alt="Latest Release" />
    </a>
    <img src="https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-00A8FF?style=for-the-badge&labelColor=11151C" alt="Platform Windows" />
    <img src="https://img.shields.io/badge/Python-3.10%2B-FF8C00?style=for-the-badge&labelColor=11151C" alt="Python 3.10+" />
    <img src="https://img.shields.io/github/license/Jessy-JNKZ/steam-auto-grid?style=for-the-badge&color=A820FF&labelColor=11151C" alt="License" />
  </p>

  <p>
    <a href="README.fr.md">🇫🇷 Lire en Français</a> • <strong>🇬🇧 English</strong> • <a href="https://github.com/Jessy-JNKZ/steam-auto-grid/releases">📥 Download (.exe)</a>
  </p>
</div>

---

<div align="center">
  <img src="./images/Steam-Auto-Grid.png" alt="Steam Auto-Grid Interface Preview" width="820" />
</div>

---

## ✨ Key Features

- **🌐 Bilingual Interface (FR / EN):** Automatically detects your Windows display language at startup with a live `FR | EN` switcher in the top bar.
- **🔍 Automatic Steam & Profile Detection:** Locates your Steam installation path and active user account (`userdata`) directly via the Windows Registry.
- **🎯 Smart Game Folder Scanner:**
  - Automatically identifies the main executable (filtering out uninstallers, redistributables, and `Steam-Auto-Grid.exe` itself).
  - Detects the official Steam AppID from local files (`steam_appid.txt`, `steam_appid.txt.bak`, `.ini`) or via live Steam Store autocomplete and search.
- **📂 Collections, Launch Options & Recent Games Sync:**
  - Autocomplete popup for existing Steam user collections (`cloud-storage-namespace-1.json`) or instant creation of new collections.
  - Updates `LastPlayed` in `localconfig.vdf` so newly injected games appear at the top of your **Recent Games**.
  - Optional **`steam_appid.txt` neutralization (`.bak`)** to prevent duplicate *"Purchase"* entries and Steam Cloud sync errors.
- **🥽 Native SteamVR Library Integration (`OpenVR`):**
  - Detects VR runtimes (`openvr_api.dll`, `openxr_loader.dll`, `OVRPlugin.dll`, `OpenVR`/`Oculus` folders) and official Steam Store VR categories (*VR Only* / *VR Supported*).
  - Enables `OpenVR = 1` in `shortcuts.vdf`, generates `steam.app.<id>.vrmanifest` & `.vrappconfig`, and registers the app via `vrpathreg.exe` and `Steam\config\appconfig.json` so your game appears directly inside your VR headset dashboard.
- **🖼️ Live 5-Asset Grid & Icon Preview (Click-to-Customize):** Fetches and previews all 4 Steam grid artworks plus the high-resolution square icon before injecting them into `config\grid\`. Click any frame to pick a local image (`.png`, `.jpg`, `.webp`, `.ico`) or extract an icon directly from any `.exe`:

| Color Code | Asset Type | Target Filename | Resolution / Format & Fallback |
| :---: | :--- | :--- | :--- |
| 🟦 **Blue** | **Library Cover** | `<appid>p.jpg` | `600x900` Vertical Poster |
| 🟩 **Green** | **Hero Banner** | `<appid>_hero.jpg` | `1920x620` Background Banner (Store screenshot / SteamGridDB / auto fallback) |
| 🟧 **Orange** | **Transparent Logo** | `<appid>_logo.png` | Transparent `PNG` Overlay (Steam / SteamGridDB / auto-generated fallback) |
| 🟪 **Purple** | **Header Capsule** | `<appid>.jpg` | `460x215` Recent Games Grid |
| 🩵 **Cyan** | **Square Icon** | `<appid>_icon.ico` & `_icon.jpg` | Multi-size `ICO` (Steam CDN → `.exe` → Parent mod folder `.exe` → SteamGridDB) |

- **🔄 Hardened Built-in Auto-Updater:** Checks GitHub Releases silently at startup (or on-demand via the top bar button) and safely updates `Steam-Auto-Grid.exe` in-place.
- **🛡️ Safe `shortcuts.vdf` Injection:** Creates automatic `.bak` backups (`shortcuts.vdf.bak`, `localconfig.vdf.bak`, `cloud-storage-namespace-1.json.bak`), safely closes Steam & SteamVR (with automatic UAC elevation if needed), prevents duplicate entries, and relaunches Steam automatically.

---

## 🚀 Usage (Compiled Release)

1. Download **`Steam-Auto-Grid.exe`** from the [**Releases**](https://github.com/Jessy-JNKZ/steam-auto-grid/releases/latest) page.
2. Run the executable anywhere (or drop it directly into a game's root folder for instant auto-detection).
3. Verify the game name, AppID, launch options, collections, VR toggle, and the 5 artwork/icon previews (click any preview card to override it locally).
4. Click **`ADD TO STEAM & INJECT ARTWORKS`** — Steam will restart automatically with your game, icon, and artwork ready.

*(Optional)* To enable automatic **SteamGridDB** fallbacks for missing Heroes, Logos, or Icons, set the `STEAMGRIDDB_API_KEY` environment variable or place a `config.json` file next to the executable containing `{"steamgriddb_api_key": "YOUR_KEY"}`.

---

## 🛠️ Build from Source

Make sure **Python 3.10+** is installed on Windows, place `icon.png` and `icon.ico` at the repository root, and run:

```bat
build.bat
```

`build.bat` automatically installs dependencies, generates a multi-size Windows `.ico`, and outputs the standalone executable in `dist\Steam-Auto-Grid.exe`.

---

## 👤 Author

Developed by **Jessy JONKISZ**  
- GitHub: [@Jessy-JNKZ](https://github.com/Jessy-JNKZ)  
- X (Twitter): [@JNKZJessy](https://x.com/JNKZJessy)