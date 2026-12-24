<!-- SPDX-FileCopyrightText: 2026 mordu -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

This guide describes publishing; it does not claim that the COPR project or package is already live.

1. Create the COPR project `open-diskinfo` under the `mordu` account and enable the intended Fedora targets.
2. Publish the source repository `https://github.com/mordu646/open-diskinfo` with tag `v1.1.0`. The spec expects the GitHub release archive and directory `open-diskinfo-1.1.0`.
3. Configure COPR to build from the tag or upload an SRPM generated with `rpmbuild -bs open-diskinfo.spec`.
4. Inspect the build log, `%check` results, RPM manifest and polkit path. Test installation and SMART access on Fedora before announcing availability.
5. After a successful publication, enable and install:

   ```bash
   sudo dnf copr enable mordu/open-diskinfo
   sudo dnf install open-diskinfo
   ```

   With the repository enabled, the AppStream metainfo allows discovery from GNOME Software once metadata has been synchronized.

## Package checks

The RPM `%check` runs `desktop-file-validate` and `appstream-util validate-relax --nonet`. Confirm the exact COPR build target, Source0 archive layout, and helper authorization policy with the live build. COPR publication and Fedora runtime behavior remain unverified until tested.
