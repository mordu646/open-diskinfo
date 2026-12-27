<p align="center">
  <img src="data/icons/hicolor/128x128/apps/open-diskinfo.png" width="96" alt="Icon von Open DiskInfo">
</p>

# Open DiskInfo für Fedora

**Open DiskInfo** zeigt, wie es deinen Festplatten und SSDs geht: S.M.A.R.T.- und NVMe-Daten, Temperaturen, Selbsttests und Verlauf. Die Oberfläche ist CrystalDiskInfo nachempfunden. Der Mensch ist ein Gewohnheitstier, und die vertraute Optik erleichtert den Umstieg auf Linux.

🇬🇧 [English version](README.md) · 📖 [Wiki](https://wiki.mordulab.bid) · 📦 [COPR](https://copr.fedorainfracloud.org/coprs/mordu/open-diskinfo/)

[![Geschrieben in: C++](https://raw.githubusercontent.com/mordu646/mordu646/main/assets/badges/cpp-de.svg)](https://github.com/mordu646/open-diskinfo)
[![Lizenz: GPL-3.0-or-later](https://raw.githubusercontent.com/mordu646/mordu646/main/assets/badges/gpl-3.0-or-later-de.svg)](LICENSE)
[![Buy Me a Coffee: mordu](https://raw.githubusercontent.com/mordu646/mordu646/main/assets/badges/buy-me-a-coffee.svg)](https://buymeacoffee.com/mordu)

> **Unabhängiger Port** von [LinDiskInfo](https://github.com/pacmanics/lindiskinfo) von PacmanicS, mit Erlaubnis des ursprünglichen Autors. Früher hieß er „Fedora DiskInfo“.
> Kein Projekt von Fedora, Red Hat oder CrystalDiskInfo und nicht von ihnen unterstützt.

<p align="center">
  <img src="screenshots/main.png" width="640" alt="Open DiskInfo mit Zustand und Attributen eines NVMe-Laufwerks">
</p>

## Installation

Für Fedora 45 und Rawhide (x86_64):

```bash
sudo dnf copr enable mordu/open-diskinfo
sudo dnf install open-diskinfo
```

Öffne danach **Open DiskInfo** im App-Menü oder starte `open-diskinfo`. Dein System fragt nach einem Administrator-Passwort, damit die Laufwerksdaten gelesen werden können.

## Benutzung

Oben steht jedes Laufwerk mit Zustand und Temperatur. Darunter siehst du die Details und alle Attribute des ausgewählten Laufwerks. Die Oberfläche gibt es auf Deutsch und Englisch (Menü **Sprache**).

| Aktion | So geht’s |
|---|---|
| Aktualisieren | <kbd>F5</kbd> |
| Bericht als Text speichern | <kbd>Strg</kbd>+<kbd>T</kbd> |
| Fenster als Bild speichern | <kbd>Strg</kbd>+<kbd>S</kbd> |
| Bericht kopieren | <kbd>Strg</kbd>+<kbd>Umschalt</kbd>+<kbd>C</kbd> |

In den Menüs findest du außerdem automatische Aktualisierung, ein Diagramm des Verlaufs, eine Temperaturwarnung, Selbsttests, SMART-Protokolle, ein Symbol im Infobereich und den Start mit dem System. Bevor du einen Screenshot teilst, kannst du die Seriennummer ausblenden.

### Updates

Open DiskInfo kommt mit den normalen Systemupdates (`sudo dnf upgrade`).

### Umstieg von Fedora DiskInfo

Entferne zuerst das alte Paket und installiere dann wie oben. Einstellungen und Verlauf bleiben erhalten.

```bash
sudo dnf remove fedora-diskinfo
sudo dnf copr remove mordu/fedora-diskinfo
```

## Entfernen

```bash
sudo dnf remove open-diskinfo
sudo dnf copr remove mordu/open-diskinfo
```

## Hilfe bei Problemen

**Keine Laufwerksdaten.** Zum Lesen sind Administratorrechte nötig. Aktualisiere mit <kbd>F5</kbd> und bestätige die Passwortabfrage.

**Etwas anderes?** Melde es gern als [Issue](https://github.com/mordu646/open-diskinfo/issues), am besten mit dem Textbericht (<kbd>Strg</kbd>+<kbd>T</kbd>). Prüfe vorher, ob deine Seriennummer darin steht.

<details>
<summary><b>Ohne COPR: selbst bauen</b></summary>

Nutze entweder diesen Weg oder COPR, nicht beides.

```bash
sudo dnf install gcc-c++ cmake ninja-build qt6-qtbase-devel smartmontools polkit
git clone https://github.com/mordu646/open-diskinfo.git
cd open-diskinfo
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
cmake --build build
sudo cmake --install build
```

</details>

<details>
<summary><b>Was im Hintergrund passiert</b></summary>

1. Das Fenster läuft ohne Root-Rechte.
2. Ein kleiner Helper liest die Laufwerksdaten. Er wird über polkit (`pkexec`) gestartet, das nach dem Passwort fragt.
3. Der Helper ruft `smartctl` aus smartmontools auf und gibt das Ergebnis an das Fenster weiter.

Was sich gegenüber LinDiskInfo geändert hat, steht in [CHANGES-FEDORA.md](CHANGES-FEDORA.md) (Englisch).

</details>

## Lizenz

[GPL-3.0-or-later](LICENSE). Original: [LinDiskInfo](https://github.com/pacmanics/lindiskinfo) © 2026 [PacmanicS](https://pacmanics.com), Port © 2026 mordu.

Nutzt Qt 6 und smartmontools / smartctl (GPL-2.0-or-later). Die Oberfläche ist von CrystalDiskInfo inspiriert, enthält aber weder Code noch Grafiken davon.

---
by **mordu** · [wiki.mordulab.bid](https://wiki.mordulab.bid)
