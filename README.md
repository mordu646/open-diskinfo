<p align="center">
  <img src="data/icons/hicolor/128x128/apps/open-diskinfo.png" width="96" alt="Open DiskInfo icon">
</p>

# Open DiskInfo for Fedora

**Open DiskInfo** shows the health of your hard disks and SSDs: S.M.A.R.T. and NVMe data, temperatures, self-tests and history. The interface is modelled on CrystalDiskInfo, because a familiar look makes switching to Linux a little easier.

🇩🇪 [Deutsche Version](README.de.md) · 📖 [Wiki](https://wiki.mordulab.bid) · 📦 [COPR](https://copr.fedorainfracloud.org/coprs/mordu/open-diskinfo/)

[![Written in: C++](https://raw.githubusercontent.com/mordu646/mordu646/main/assets/badges/cpp-en.svg)](https://github.com/mordu646/open-diskinfo)
[![License: GPL-3.0-or-later](https://raw.githubusercontent.com/mordu646/mordu646/main/assets/badges/gpl-3.0-or-later-en.svg)](LICENSE)
[![Buy Me a Coffee: mordu](https://raw.githubusercontent.com/mordu646/mordu646/main/assets/badges/buy-me-a-coffee.svg)](https://buymeacoffee.com/mordu)

> **Independent port** of [LinDiskInfo](https://github.com/pacmanics/lindiskinfo) by PacmanicS, with the permission of the original author. Formerly named "Fedora DiskInfo".
> Not affiliated with or endorsed by the Fedora Project, Red Hat or CrystalDiskInfo.

<p align="center">
  <img src="screenshots/main.png" width="640" alt="Open DiskInfo showing the health and attributes of an NVMe drive">
</p>

## Install

For Fedora 45 and Rawhide (x86_64):

```bash
sudo dnf copr enable mordu/open-diskinfo
sudo dnf install open-diskinfo
```

Then open **Open DiskInfo** from your app menu or run `open-diskinfo`. Your system asks for an administrator password so the drive data can be read.

## Usage

The top row shows every drive with its health and temperature. Below it you see the details and all attributes of the selected drive. The interface is available in English and German (**Language** menu).

| Action | Where |
|---|---|
| Refresh | <kbd>F5</kbd> |
| Save the report as text | <kbd>Ctrl</kbd>+<kbd>T</kbd> |
| Save the window as an image | <kbd>Ctrl</kbd>+<kbd>S</kbd> |
| Copy the report | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>C</kbd> |

The menus also offer automatic refresh, a graph of the history, a temperature warning, self-tests, SMART logs, a tray icon and start with the system. You can hide the serial number before you share a screenshot.

### Updates

Open DiskInfo arrives with your regular system updates (`sudo dnf upgrade`).

### Coming from Fedora DiskInfo

Remove the old package first, then install as above. Your settings and history are kept.

```bash
sudo dnf remove fedora-diskinfo
sudo dnf copr remove mordu/fedora-diskinfo
```

## Remove

```bash
sudo dnf remove open-diskinfo
sudo dnf copr remove mordu/open-diskinfo
```

## Troubleshooting

**No drive data.** Reading it needs administrator rights. Refresh with <kbd>F5</kbd> and confirm the password prompt.

**Something else?** Please open an [issue](https://github.com/mordu646/open-diskinfo/issues), ideally with the text report (<kbd>Ctrl</kbd>+<kbd>T</kbd>). Check it for your serial number first.

<details>
<summary><b>Without COPR: build from source</b></summary>

Use either this or COPR, not both.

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
<summary><b>What happens behind the scenes</b></summary>

1. The window runs without root privileges.
2. A small helper reads the drive data. It is started through polkit (`pkexec`), which asks for the password.
3. The helper calls `smartctl` from smartmontools and passes the result to the window.

What changed compared to LinDiskInfo is listed in [CHANGES-FEDORA.md](CHANGES-FEDORA.md).

</details>

## License

[GPL-3.0-or-later](LICENSE). Original: [LinDiskInfo](https://github.com/pacmanics/lindiskinfo) © 2026 [PacmanicS](https://pacmanics.com), port © 2026 mordu.

Uses Qt 6 and smartmontools / smartctl (GPL-2.0-or-later). The interface is inspired by CrystalDiskInfo; no CrystalDiskInfo code or assets are included.

---
by **mordu** · [wiki.mordulab.bid](https://wiki.mordulab.bid)
