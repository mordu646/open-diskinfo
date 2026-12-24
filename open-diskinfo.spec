# SPDX-FileCopyrightText: 2026 PacmanicS
# SPDX-FileCopyrightText: 2026 mordu
# SPDX-License-Identifier: GPL-3.0-or-later

%global app_id io.github.mordu646.OpenDiskInfo

Name:           open-diskinfo
Version:        1.1.1
Release:        1%{?dist}
Summary:        S.M.A.R.T. and NVMe drive health monitor
License:        GPL-3.0-or-later
URL:            https://github.com/mordu646/open-diskinfo
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  qt6-qtbase-devel
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
Requires:       hicolor-icon-theme
Requires:       polkit
Requires:       smartmontools

%description
Open DiskInfo is a graphical health monitor for hard disks and SSDs. It shows
S.M.A.R.T. and NVMe health data, temperatures, drive statistics, self-tests and
a local history.

The graphical interface runs without root privileges. Drive data is read by a
small helper that is authorized through polkit and calls smartctl.

%prep
%autosetup

%conf
# Qt adds an $ORIGIN runpath by default, which is not needed in system paths
%cmake -G Ninja -DCMAKE_SKIP_INSTALL_RPATH:BOOL=ON

%build
%cmake_build

%install
%cmake_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml

%files
%license LICENSE
%doc README.md
%{_bindir}/open-diskinfo
%dir %{_libexecdir}/open-diskinfo
%{_libexecdir}/open-diskinfo/open-diskinfo-helper
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/icons/hicolor/*/apps/open-diskinfo.png
%{_metainfodir}/%{app_id}.metainfo.xml
%{_datadir}/polkit-1/actions/%{app_id}.policy
%{_mandir}/man1/open-diskinfo.1*

%changelog
* Thu Dec 24 2026 mordu646 <mordu646@users.noreply.github.com> - 1.1.1-1
- Add a screenshot to the README and AppStream metadata

* Thu Dec 24 2026 mordu646 <mordu646@users.noreply.github.com> - 1.1.0-1
- Rename to Open DiskInfo
- Remove the illustrated background themes
- Follow the Fedora CMake macros and own the libexec directory
- Drop unused nvme-cli and qt6-qttools dependencies
- Add a manual page
