# VPN USP for Cinnamon

[![Version 1.2.0](https://img.shields.io/badge/version-1.2.0-1976d2)](CHANGELOG.md)
[![MIT License](https://img.shields.io/badge/license-MIT-087f63)](LICENSE)
![Linux Mint 27 Cinnamon](https://img.shields.io/badge/Linux_Mint_27-Cinnamon-517c37)

[Português](README.md) · [Version history in Portuguese](CHANGELOG.md) · [Release notes](https://github.com/emariano-git/vpn-usp-cinnamon/releases/tag/v1.2.0)

Connect to the University of São Paulo VPN from Linux Mint 27 Cinnamon using OpenFortiVPN. This independent project is not affiliated with USP or Fortinet. The application interface is in Portuguese.

![Launcher, disconnected, pending and connected icons](docs/icones-vpn-usp.png)

The blue shield identifies the launcher. In the system tray, a gray dash means disconnected, an orange circle means an operation is in progress, and a green check mark means connected.

## Install or upgrade

Download the [Debian package](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.2.0/vpn-usp-cinnamon_1.2.0_all.deb) and [SHA256SUMS](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.2.0/SHA256SUMS) into the same directory. If the app is running, choose **Sair** from the tray menu before upgrading. In the download directory, run

```bash
sha256sum -c SHA256SUMS && sudo apt install ./vpn-usp-cinnamon_1.2.0_all.deb
```

APT installs dependencies, including OpenFortiVPN. Your desktop session needs a Polkit authentication agent.

## Connect

![VPN USP running in a virtual GTK session with the dark Adwaita theme.](docs/vpn-usp.png)

*VPN USP running in a virtual GTK session with the dark Adwaita theme.*

1. Launch **VPN USP (Cinnamon)** and enter your USP ID in **Número USP**.
2. On a personal Linux account, optionally check **Lembrar número nesta conta do Linux** to remember your ID.
3. Click **Conectar** and authorize the system operation when prompted.
4. Enter your USP password in the **VPN USP** dialog.
5. Right-click the tray icon and choose **Desconectar** to disconnect. You can also reopen the window from the applications menu.

The gateway is `orion.uspnet.usp.br:31443`. See [USP IT guidance](https://sti.usp.br/conectividade-e-acesso/vpn/) for institutional support.

## Privacy and permissions

The interface runs as your user. Polkit authorizes the helper at `/usr/lib/vpn-usp/connect` to start OpenFortiVPN with administrative privileges. The VPN can change system-wide routes and DNS settings. The app blocks a second connection when it detects another OpenFortiVPN process.

The interface passes your password through a local pipe without saving it to disk. Your USP ID appears in process arguments and may be visible to other users. If requested, the app saves your ID after a successful connection in `$XDG_CONFIG_HOME/vpn-usp-cinnamon/numero` (usually under `~/.config`). Uncheck the box while the saved ID is displayed to forget it. The app ignores the global OpenFortiVPN configuration.

## Test and build

From the project root on Debian or Ubuntu with GTK 3, run

```bash
sudo apt install make dpkg desktop-file-utils python3 python3-gi gir1.2-gtk-3.0
make test
make deb
```

The package is written to `dist/`. Offline tests use a simulated VPN client and dummy credentials to check the helper, input validation, duplicate connection handling and user preferences. Tray behavior, Polkit authorization and live VPN connectivity still need testing on Cinnamon. Changes to OpenFortiVPN prompts may require updates to status detection.

## Uninstall

```bash
sudo apt remove vpn-usp-cinnamon
```

Removal preserves your preferences. Omit passwords, USP IDs and personal data from issue reports.

## License

[MIT](LICENSE) © 2026 Eduardo Mariano. OpenFortiVPN is installed separately under its own license.
