# Open DiskInfo

Independent port of [LinDiskInfo](https://github.com/pacmanics/lindiskinfo) by PacmanicS for Fedora Linux: a Qt 6 based S.M.A.R.T. and NVMe health monitor with a CrystalDiskInfo-inspired interface.

Ported with the permission of the original author. Licensed under GPL-3.0, see `LICENSE`.

Formerly named "Fedora DiskInfo". This project is not affiliated with or endorsed by the Fedora Project or Red Hat.

![Main window of the original LinDiskInfo](screenshots/main.webp)

## English

### Install (Fedora 45)

    sudo dnf copr enable mordu/open-diskinfo
    sudo dnf install open-diskinfo

Start it from the application menu or with `open-diskinfo`. Disk access is granted via polkit (pkexec); the GUI itself runs unprivileged.

### Upgrade from Fedora DiskInfo

    sudo dnf remove fedora-diskinfo
    sudo dnf copr remove mordu/fedora-diskinfo

Then install as above. Settings and history are kept.

### Build from source

    sudo dnf install gcc-c++ cmake ninja-build qt6-qtbase-devel smartmontools polkit
    cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
    sudo cmake --install build

### Why this port?

People are creatures of habit. The familiar look and feel makes switching to Linux a little easier.

## Deutsch

### Installation (Fedora 45)

    sudo dnf copr enable mordu/open-diskinfo
    sudo dnf install open-diskinfo

Start über das Anwendungsmenü oder mit `open-diskinfo`. Der Zugriff auf die Laufwerke läuft über polkit (pkexec); die Oberfläche selbst läuft ohne Root-Rechte.

### Umstieg von Fedora DiskInfo

    sudo dnf remove fedora-diskinfo
    sudo dnf copr remove mordu/fedora-diskinfo

Danach wie oben installieren. Einstellungen und Verlauf bleiben erhalten.

### Selbst bauen

Siehe den englischen Abschnitt oben, die Befehle sind identisch.

### Warum dieser Port?

Der Mensch ist ein Gewohnheitstier. Die vertraute Optik erleichtert den Umstieg auf Linux.

## Credits

- Original: [LinDiskInfo](https://github.com/pacmanics/lindiskinfo), Copyright (c) 2026 PacmanicS, https://pacmanics.com
- Uses Qt 6 and smartmontools / smartctl (GPL-2.0-or-later).
- Interface inspired by CrystalDiskInfo. No CrystalDiskInfo code or assets are included.
