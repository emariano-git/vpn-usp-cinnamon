#!/usr/bin/env bash
# Run locally as the maintainer, never as root or on a CI runner.
set -euo pipefail
umask 077
[[ $EUID != 0 && -z ${GITHUB_ACTIONS:-} ]] || exit 1
repo=emariano-git/vpn-usp-cinnamon
export GH_HOST=github.com
gh auth status --hostname github.com >/dev/null 2>&1 || gh auth login --hostname github.com --web --git-protocol https
[[ $(gh api "repos/$repo" --jq '.permissions.admin') == true ]] || { echo 'É necessário administrar o projeto.' >&2; exit 1; }
export GNUPGHOME="$HOME/.gnupg-vpn-usp-apt"
install -d -m 700 "$GNUPGHOME"
remote=$(gh api "repos/$repo/actions/variables" --paginate --jq '.variables[] | select(.name=="APT_FINGERPRINT") | .value')
secrets=$(gh api "repos/$repo/actions/secrets" --paginate --jq '.secrets[].name')
fingerprint() { gpg --batch --with-colons --list-secret-keys | awk -F: '$1=="fpr"{print $10}'; }
key=$(fingerprint)
if [[ -z $key ]]; then
  [[ -z $remote ]] && ! grep -qx APT_SIGNING_KEY <<< "$secrets" || { echo 'Restaure a chave original antes de continuar.' >&2; exit 1; }
  gpg --batch --pinentry-mode loopback --passphrase '' --quick-generate-key 'VPN USP Cinnamon (APT)' rsa3072 sign 0
  key=$(fingerprint)
fi
[[ $key =~ ^[0-9A-F]{40}$ && ( -z $remote || $key == "$remote" ) ]] || { echo 'Chave divergente. Operação interrompida.' >&2; exit 1; }
if [[ $(gh api "repos/$repo" --jq .has_pages) == false ]]; then
  gh api -X POST "repos/$repo/pages" -f build_type=workflow --silent
else
  [[ $(gh api "repos/$repo/pages" --jq .build_type) == workflow ]] || { echo 'O Pages já está configurado para outra origem.' >&2; exit 1; }
fi
if ! grep -qx APT_SIGNING_KEY <<< "$secrets"; then
  gpg --batch --armor --export-secret-keys "$key" | gh secret set APT_SIGNING_KEY -R "$repo"
fi
gh variable set APT_FINGERPRINT -R "$repo" --body "$key"
gh workflow run apt.yml -R "$repo" --ref main
echo "Impressão digital pública: $key"
echo "Guarde uma cópia criptografada de $GNUPGHOME em local seguro."
echo "Acompanhe em https://github.com/$repo/actions/workflows/apt.yml"
