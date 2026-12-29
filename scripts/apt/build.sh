#!/usr/bin/env bash
# Build only from the checked-in, verified stable package.
set -euo pipefail
: "${GNUPGHOME:?}" "${APT_FINGERPRINT:?}"
[[ $APT_FINGERPRINT =~ ^[0-9A-F]{40}$ ]]
version=$(sed -n 's/^Version: //p' package/DEBIAN/control)
[[ $version =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
deb=vpn-usp-cinnamon_${version}_all.deb
(cd release && grep -Fx "$(sha256sum "$deb")" SHA256SUMS)
[[ $(dpkg-deb -f "release/$deb" Package) == vpn-usp-cinnamon ]]
[[ $(dpkg-deb -f "release/$deb" Version) == "$version" ]]
[[ $(dpkg-deb -f "release/$deb" Architecture) == all ]]
out=$1
mkdir "$out"
mkdir -p "$out/pool/main/v/vpn-usp-cinnamon" "$out/dists/stable/main/binary-amd64"
cp "release/$deb" "$out/pool/main/v/vpn-usp-cinnamon/"
cd "$out"
gpg --batch --export-options export-minimal --export "$APT_FINGERPRINT" > vpn-usp.gpg
test -s vpn-usp.gpg
printf '%s\n' "$APT_FINGERPRINT" > fingerprint.txt
cat > vpn-usp.sources <<'SRC'
Types: deb
URIs: https://emariano-git.github.io/vpn-usp-cinnamon/
Suites: stable
Components: main
Architectures: amd64
Signed-By: /etc/apt/keyrings/vpn-usp.gpg
SRC
printf '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>VPN USP Cinnamon</title><h1>VPN USP Cinnamon %s</h1><p><a href="https://github.com/emariano-git/vpn-usp-cinnamon/blob/main/docs/apt.md">Instalação pelo APT</a></p><p>Chave pública GPG <code>%s</code></p></html>\n' "$version" "$APT_FINGERPRINT" > index.html
idx=dists/stable/main/binary-amd64/Packages
dpkg-scanpackages pool /dev/null > "$idx"
gzip -n -9 -c "$idx" > "$idx.gz"
cd dists/stable
{
    echo 'Origin: VPN USP Cinnamon'
    echo 'Label: VPN USP Cinnamon'
    echo 'Suite: stable'
    echo 'Codename: stable'
    echo 'Architectures: amd64'
    echo 'Components: main'
    echo "Date: $(date -Ru)"
    echo "Valid-Until: $(date -Ru -d '+90 days')"
    echo 'SHA256:'
    for f in main/binary-amd64/Packages{,.gz}; do
        printf ' %s %16d %s\n' "$(sha256sum "$f" | cut -d' ' -f1)" "$(stat -c%s "$f")" "$f"
    done
} > Release
sign=(gpg --batch --local-user "$APT_FINGERPRINT" --digest-algo SHA256)
"${sign[@]}" --clearsign -o InRelease Release
"${sign[@]}" --armor --detach-sign -o Release.gpg Release
gpgv --keyring "$PWD/../../vpn-usp.gpg" InRelease
gpgv --keyring "$PWD/../../vpn-usp.gpg" Release.gpg Release
