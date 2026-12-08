<div align="center">
  <img src="./images/icon.png" width="110" alt="Logo Steam Auto-Grid" />
  <h1>Steam Auto-Grid</h1>
  <p>
    <strong>Outil Windows tout-en-un pour ajouter vos jeux non-Steam, générer les manifestes SteamVR, extraire l'icône HD et injecter les 4 jaquettes officielles en un clic.</strong>
  </p>

  <p>
    <a href="https://github.com/Jessy-JNKZ/steam-auto-grid/releases/latest">
      <img src="https://img.shields.io/github/v/release/Jessy-JNKZ/steam-auto-grid?style=for-the-badge&color=00FF38&labelColor=11151C&label=Version" alt="Dernière version" />
    </a>
    <img src="https://img.shields.io/badge/Plateforme-Windows%2010%20%2F%2011-00A8FF?style=for-the-badge&labelColor=11151C" alt="Windows 10 / 11" />
    <img src="https://img.shields.io/badge/Python-3.10%2B-FF8C00?style=for-the-badge&labelColor=11151C" alt="Python 3.10+" />
    <img src="https://img.shields.io/github/license/Jessy-JNKZ/steam-auto-grid?style=for-the-badge&color=A820FF&labelColor=11151C" alt="Licence" />
  </p>

  <p>
    <strong>🇫🇷 Français</strong> • <a href="README.md">🇬🇧 Read in English</a> • <a href="https://github.com/Jessy-JNKZ/steam-auto-grid/releases">📥 Télécharger (.exe)</a>
  </p>
</div>

---

<div align="center">
  <img src="./images/Steam-Auto-Grid.png" alt="Aperçu de l'interface Steam Auto-Grid" width="820" />
</div>

---

## ✨ Fonctionnalités principales

- **🌐 Interface bilingue (FR / EN) :** Détecte automatiquement la langue de Windows au démarrage avec un sélecteur instantané `FR | EN` dans la barre supérieure.
- **🔍 Détection automatique de Steam :** Repère automatiquement le dossier d'installation de Steam ainsi que votre profil utilisateur actif (`userdata`) via le Registre Windows.
- **🎯 Scan intelligent du dossier du jeu :**
  - Identifie l'exécutable principal (en filtrant les désinstalleurs, redistribuables et `Steam-Auto-Grid.exe` lui-même).
  - Détecte l'AppID Steam officiel depuis les fichiers locaux (`steam_appid.txt`, `steam_appid.txt.bak`, `.ini`) ou via l'autocomplétion et la recherche en direct sur le magasin Steam.
- **📂 Collections, options de lancement & Jeux récents :**
  - Popup d'autocomplétion sur vos collections Steam existantes (`cloud-storage-namespace-1.json`) ou création automatique de nouvelles collections.
  - Met à jour `LastPlayed` dans `localconfig.vdf` pour faire remonter immédiatement le jeu en tête des **Jeux récents**.
  - Option de **neutralisation de `steam_appid.txt` (`.bak`)** après injection pour éviter les doublons avec bouton *« Acheter »* et les erreurs Steam Cloud.
- **🥽 Support natif de la bibliothèque SteamVR (`OpenVR`) :**
  - Détecte les bibliothèques VR (`openvr_api.dll`, `openxr_loader.dll`, `OVRPlugin.dll`, dossiers `OpenVR`/`Oculus`) et les catégories VR officielles du magasin Steam (*VR uniquement* / *VR pris en charge*).
  - Active `OpenVR = 1` dans `shortcuts.vdf`, génère les fichiers `steam.app.<id>.vrmanifest` et `.vrappconfig`, et enregistre l'application via `vrpathreg.exe` et `Steam\config\appconfig.json` pour qu'elle apparaisse directement dans votre casque VR.
- **🖼️ Prévisualisation & injection des 4 visuels + Icône HD (personnalisables au clic) :** Télécharge et affiche un aperçu en direct des 4 jaquettes et de l'icône carrée avant de les injecter dans `config\grid\`. Cliquez sur n'importe quel cadre pour choisir un fichier local (`.png`, `.jpg`, `.webp`, `.ico`) ou extraire l'icône d'un `.exe` :

| Code couleur | Type de visuel | Fichier généré | Format / Résolution & Repli |
| :---: | :--- | :--- | :--- |
| 🟦 **Bleu** | **Couverture (Grille)** | `<appid>p.jpg` | Affiche verticale `600x900` |
| 🟩 **Vert** | **Arrière-plan (Hero)** | `<appid>_hero.jpg` | Bannière large `1920x620` (Capture Steam / SteamGridDB / repli auto) |
| 🟧 **Orange** | **Logo transparent** | `<appid>_logo.png` | Logo `PNG` détouré (Steam / SteamGridDB / génération auto) |
| 🟪 **Violet** | **Grande couverture** | `<appid>.jpg` | Miniature horizontale `460x215` |
| 🩵 **Cyan** | **Icône carrée** | `<appid>_icon.ico` & `_icon.jpg` | `ICO` multi-tailles (CDN Steam → `.exe` → `.exe` dossier parent mod → SteamGridDB) |

- **🔄 Mise à jour automatique fiabilisée :** Vérifie silencieusement les Releases GitHub au démarrage (ou manuellement via le bouton en haut à droite) et met à jour `Steam-Auto-Grid.exe` automatiquement sans boucle.
- **🛡️ Injection sécurisée dans `shortcuts.vdf` :** Crée des sauvegardes automatiques (`.bak` sur `shortcuts.vdf`, `localconfig.vdf` et `cloud-storage-namespace-1.json`), ferme proprement Steam et SteamVR (avec élévation UAC automatique si nécessaire), évite les doublons et relance Steam automatiquement.

---

## 🚀 Utilisation (Version compilée)

1. Téléchargez **`Steam-Auto-Grid.exe`** depuis l'onglet [**Releases**](https://github.com/Jessy-JNKZ/steam-auto-grid/releases/latest).
2. Lancez l'application n'importe où (ou placez-la directement dans le dossier racine d'un jeu pour une détection immédiate).
3. Vérifiez le nom du jeu, l'AppID détecté, les options de lancement, les collections, l'option VR et l'aperçu des 5 visuels (cliquez sur un cadre pour le remplacer manuellement).
4. Cliquez sur **`AJOUTER À STEAM & INJECTER LES IMAGES`** — Steam redémarre automatiquement avec votre jeu, son icône et ses jaquettes prêts à lancer.

*(Optionnel)* Pour activer le repli automatique via **SteamGridDB** lorsque le Hero, le Logo ou l'Icône sont absents sur Steam, définissez la variable d'environnement `STEAMGRIDDB_API_KEY` ou placez un fichier `config.json` à côté de l'exécutable contenant `{"steamgriddb_api_key": "VOTRE_CLE"}`.

---

## 🛠️ Compilation depuis les sources

Assurez-vous que **Python 3.10+** est installé sous Windows, placez `icon.png` et `icon.ico` à la racine du projet, puis lancez :

```bat
build.bat
```

`build.bat` installe automatiquement les dépendances, génère une icône Windows `.ico` multi-tailles et produit l'exécutable autonome dans `dist\Steam-Auto-Grid.exe`.

---

## 👤 Auteur

Développé par **Jessy JONKISZ**  
- GitHub : [@Jessy-JNKZ](https://github.com/Jessy-JNKZ)  
- X (Twitter) : [@JNKZJessy](https://x.com/JNKZJessy)