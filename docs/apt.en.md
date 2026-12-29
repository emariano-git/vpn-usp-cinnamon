# VPN USP Cinnamon via APT

[← VPN USP Cinnamon](../README.en.md) · [Português](apt.md) · **English** · [Español](apt.es.md)

The [project repository](https://emariano-git.github.io/vpn-usp-cinnamon/) is independent of the official Mint repositories. It distributes the same stable package as [GitHub Releases](https://github.com/emariano-git/vpn-usp-cinnamon/releases/latest).

<a id="setup"></a>

## 1. Set up the repository

On Linux Mint 27 Cinnamon (amd64), add the project repository once. APT checks the GPG signature on the repository metadata, and Mint Update Manager can offer new versions. If you installed the `.deb` earlier, keep the app installed.

Use Bash with `curl` and `gpg` installed. This block checks the public key fingerprint before changing APT settings. `Signed-By` tells APT which key to use to verify the signature on this repository’s metadata.

```bash
(
  set -eu
  test "$(dpkg --print-architecture)" = amd64 || { echo "This repository requires amd64."; exit 1; }
  expected=EED3D3546FBE214FE1426F8B41B67A839015DEA5
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  base=https://emariano-git.github.io/vpn-usp-cinnamon/
  curl -fsS "${base}vpn-usp.gpg" -o "$tmp/vpn-usp.gpg"
  actual=$(gpg --batch --show-keys --with-colons "$tmp/vpn-usp.gpg" | awk -F: '$1=="fpr"{print $10}')
  test "$expected" = "$actual" || { echo 'Key mismatch. Setup canceled.'; exit 1; }
  cat > "$tmp/vpn-usp.sources" <<SOURCE
Types: deb
URIs: $base
Suites: stable
Components: main
Architectures: amd64
Signed-By: /etc/apt/keyrings/vpn-usp.gpg
SOURCE
  sudo install -d -m 755 /etc/apt/keyrings
  sudo install -m 644 "$tmp/vpn-usp.gpg" /etc/apt/keyrings/
  sudo install -m 644 "$tmp/vpn-usp.sources" /etc/apt/sources.list.d/
)
```

## 2. Install and check the package source

If the app is running, disconnect the VPN and choose **Quit** from the tray menu.

```bash
sudo apt update
apt-cache policy vpn-usp-cinnamon
sudo apt install vpn-usp-cinnamon
```

Look for `emariano-git.github.io/vpn-usp-cinnamon` in the version table. If you already have the latest version, APT keeps the current installation.

<a id="updates"></a>

## Update the app

Mint Update Manager can offer new releases according to your system settings. To update only VPN USP, quit the app and run

```bash
sudo apt update
sudo apt install --only-upgrade vpn-usp-cinnamon
```

## Remove only the repository

These commands leave the app and your preferences in place. You can still update manually with the `.deb` file.

```bash
sudo rm -f /etc/apt/sources.list.d/vpn-usp.sources /etc/apt/keyrings/vpn-usp.gpg
sudo apt update
```

## Publication checks

The [public test for version 1.4.1](https://github.com/emariano-git/vpn-usp-cinnamon/actions/runs/52611225946) verified the signature, the upgrade offered to 1.4.0 users and the downloaded package’s integrity. Check the **verify** job in [GitHub Actions](https://github.com/emariano-git/vpn-usp-cinnamon/actions/workflows/apt.yml).

## For maintainers

Only maintainers should run `bash scripts/apt/setup.sh` from the project root. Use your personal Linux account with GnuPG and GitHub CLI installed and a GitHub account with repository administrator access. The script enables Pages through GitHub Actions and creates a dedicated RSA signing key. The private key is stored without a passphrase in `~/.gnupg-vpn-usp-apt` for automation and in the `APT_SIGNING_KEY` GitHub Actions secret. The public `APT_FINGERPRINT` variable identifies the key. Keep an encrypted backup and protect the account and release workflows. Never send the private key in messages or commits.

The workflow runs after stable releases, on manual dispatch and on the 1st and 15th of each month. Signed indexes expire after 90 days. Check that **verify** succeeded and share the public fingerprint through an independent channel. Publication stops if the package in the repository differs from the latest stable release asset.
