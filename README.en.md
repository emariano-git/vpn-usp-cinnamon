# VPN USP for Cinnamon

[![Version 1.4.1](https://img.shields.io/badge/version-1.4.1-1976d2)](CHANGELOG.md)
[![MIT License](https://img.shields.io/badge/license-MIT-087f63)](LICENSE)
![Linux Mint 27 Cinnamon](https://img.shields.io/badge/Linux_Mint_27-Cinnamon-517c37)
[![APT · Available](https://img.shields.io/badge/APT-available-287748)](docs/apt.en.md)

[Português](README.md) · [Español](README.es.md) · [Version history in Portuguese](CHANGELOG.md) · [Release notes](https://github.com/emariano-git/vpn-usp-cinnamon/releases/tag/v1.4.1)

Connect to the University of São Paulo VPN from Linux Mint 27 Cinnamon using OpenFortiVPN. This independent project is not affiliated with USP or Fortinet. The interface supports Portuguese, English and Spanish.

## Install or upgrade

### 1. APT repository (recommended)

On Linux Mint 27 Cinnamon (amd64), add the project repository once. APT checks the GPG signature on the repository metadata, and Mint Update Manager can offer new versions. If you installed the `.deb` earlier, keep the app installed.

**[Set up the repository on Mint](docs/apt.en.md#setup)**

After setup, run

```bash
sudo apt update
sudo apt install vpn-usp-cinnamon
```

[Update the app or remove the repository](docs/apt.en.md#updates)

### 2. Manual installation with the `.deb` file

Download the [Debian package](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/vpn-usp-cinnamon_1.4.1_all.deb) and [SHA256SUMS](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/SHA256SUMS) into the same directory. If the app is running, choose **Quit** from the tray menu before upgrading. In the download directory, run

```bash
sha256sum -c SHA256SUMS && sudo apt install ./vpn-usp-cinnamon_1.4.1_all.deb
```

APT installs dependencies, including OpenFortiVPN. Your desktop session needs a Polkit authentication agent.

## Connect

![VPN USP 1.4.1 in English, light theme](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/vpn-usp-en.png)

This package upgrades 1.4.0.

1. Launch **VPN USP (Cinnamon)**. Select **Language → English** and enter your numeric USP ID.
2. Optionally select **Remember ID for this Linux account**.
3. Click **Connect** and authorize the operation in the Linux system dialog.
4. Enter your USP password. Hold the eye icon to check it.
5. Right-click the tray icon and choose **Disconnect**.

## Settings and tray

**Options → Appearance** offers the system default, light and dark modes. You can also forget your ID or mute routine notifications. Error alerts stay enabled. **Help → About** links to the repository and license.

The XApp shield follows the panel color. A dash means disconnected, three dots mean an operation is in progress, and a check mark means connected. Hover over the icon for the connection duration. If XApp is unavailable, the GTK fallback may look different.

The gateway is `orion.uspnet.usp.br:31443`. See [USP IT guidance](https://sti.usp.br/conectividade-e-acesso/vpn/) for institutional support.

## Connection diagnostics

Open **Diagnose connection** from the main window or the tray. The check mark means the tunnel is active. Route checks run in the background. A triangle indicates a dropped connection or a warning. Hover over an indicator for a tip or open **Help → Quick guide** offline.

Local checks cover the interface, DNS settings and sample routes. Expand **Local technical details** to compare IPv4 and IPv6. Routes can vary by destination. After sleep, detecting a dropped connection may take time. Use **Reconnect** to start a new session.

Each external test asks for permission. **Test USP connectivity** contacts `www.usp.br` and checks the route to the responding address. This does not confirm access to subscription journals. **Check public IP** shows the address seen by `api64.ipify.org` for this request. **Copy report** omits your USP ID, IP addresses and interface names.

## Privacy and permissions

The interface runs as your user. Polkit authorizes the helper at `/usr/lib/vpn-usp/connect` to start OpenFortiVPN with administrative privileges. The VPN can change system-wide routes and DNS settings. The app blocks a second connection when it detects another OpenFortiVPN process.

The interface passes your password through a local pipe without saving it to disk. Neither your USP ID nor your password is passed as a command-line argument. If requested, the app saves your ID after a successful connection in `$XDG_CONFIG_HOME/vpn-usp-cinnamon/numero` (usually under `~/.config`). Uncheck the box while the saved ID is displayed to forget it. An unsaved ID stays in the field if you cancel or the connection drops, and is cleared when you disconnect or quit. The app ignores the global OpenFortiVPN configuration.

## Test and build

From the project root on Debian or Ubuntu with GTK 3, run

```bash
sudo apt install make dpkg desktop-file-utils python3 python3-gi gir1.2-gtk-3.0
make test
make deb
```

The package is written to `dist/`. Offline tests use a simulated VPN client and dummy credentials to check the helper, input validation, duplicate connection handling and user preferences. GitHub Actions runs them on Ubuntu 24.04 and 26.04. Tray behavior, Polkit authorization and live VPN connectivity still need testing on Cinnamon. Changes to OpenFortiVPN prompts may require updates to status detection.

## Uninstall

```bash
sudo apt remove vpn-usp-cinnamon
```

Removal preserves your preferences. Omit passwords, USP IDs and personal data from issue reports.

## License

[MIT](LICENSE) © 2026 Eduardo Mariano. OpenFortiVPN is installed separately under its own license.
