#!/usr/bin/env bash
# Exercise real APT without changing the runner's package database or keyrings.
set -euo pipefail
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
mkdir -p "$root/lists/partial" "$root/archives/partial" "$root/empty"
version=$(sed -n 's/^Version: //p' package/DEBIAN/control)
deb=vpn-usp-cinnamon_${version}_all.deb
url=${2:-http://127.0.0.1:18736/}
if [[ -z ${2:-} ]]; then
    python3 -m http.server 18736 --bind 127.0.0.1 --directory "$1" &
    server=$!
    trap 'kill "$server" || true; rm -rf "$root"' EXIT
    curl -fsS --retry 4 --retry-connrefused "$url" >/dev/null
fi
sed -e "s|^URIs: .*|URIs: $url|" -e "s|^Signed-By: .*|Signed-By: $1/vpn-usp.gpg|" "$1/vpn-usp.sources" > "$root/test.sources"
dpkg-deb -f release/vpn-usp-cinnamon_1.4.0_all.deb > "$root/status"
echo 'Status: install ok installed' >> "$root/status"
opts=(-o Dir::Etc::sourcelist="$root/test.sources" -o Dir::Etc::sourceparts="$root/empty"
      -o Dir::State::lists="$root/lists" -o Dir::State::status="$root/status"
      -o Dir::Cache="$root" -o Dir::Cache::archives="$root/archives" -o Acquire::Languages=none
      -o APT::Update::Error-Mode=any)
export LC_ALL=C
apt-get "${opts[@]}" update
policy=$(apt-cache "${opts[@]}" policy vpn-usp-cinnamon)
echo "$policy"
grep -F "Installed: 1.4.0" <<< "$policy"
grep -F "Candidate: $version" <<< "$policy"
(cd "$root" && apt-get "${opts[@]}" download "vpn-usp-cinnamon=$version")
cmp "$root/$deb" "release/$deb"
# An unrelated key must not authorize this archive.
sed -i "s|^Signed-By: .*|Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg|" "$root/test.sources"
rm -rf "$root/lists"
mkdir -p "$root/lists/partial"
if apt-get "${opts[@]}" update > "$root/negative.log" 2>&1; then exit 1; fi
grep -Ei 'NO_PUBKEY|public key|missing key|signature' "$root/negative.log"
