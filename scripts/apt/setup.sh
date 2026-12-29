#!/usr/bin/env bash
# Run locally as the maintainer, never as root or on a CI runner.
set -euo pipefail
umask 077
[[ $EUID != 0 && -z ${GITHUB_ACTIONS:-} ]] || exit 1
repo=emariano-git/vpn-usp-cinnamon
export GH_HOST=github.com NO_COLOR=1
owner=${repo%%/*}
case ${1:-} in
  --login)
    # Ignore token overrides for this process only. Keep existing accounts.
    unset GH_TOKEN GITHUB_TOKEN
    echo "No navegador, autorize a conta $owner."
    gh auth login --hostname github.com --web --git-protocol https
    ;;
  '') gh auth status --hostname github.com >/dev/null 2>&1 || gh auth login --hostname github.com --web --git-protocol https ;;
  *) echo "Uso: bash $0 [--login]" >&2; exit 2 ;;
esac
retry() {
  echo "Para autenticar novamente: bash $0 --login" >&2
  exit 1
}
login=$(gh api user --jq .login) || retry
echo "Conta do GitHub CLI: $login"
if [[ -n ${GH_TOKEN:-} || -n ${GITHUB_TOKEN:-} ]]; then
  echo 'A autenticação está usando um token do ambiente.'
fi
# Read explicit strings rather than comparing the CLI rendering of booleans.
access=$(gh api "repos/$repo" --jq 'if .permissions.admin == true then "ADMIN" elif .permissions.admin == false then "DENIED" else "UNKNOWN" end') || {
  echo "Falha ao consultar $repo. Veja o erro do GitHub acima." >&2
  exit 1
}
if [[ $access != ADMIN ]]; then
  if [[ ${login,,} != ${owner,,} ]]; then
    echo "Sem acesso administrativo confirmado para $login. Use a conta $owner." >&2
    retry
  fi
  # A public REST response can omit permissions. Confirm via GraphQL.
  role=$(gh repo view "$repo" --json viewerPermission --jq .viewerPermission) || retry
  if [[ $role != ADMIN ]]; then
    echo "A sessão de $login não confirmou acesso administrativo a $repo (perfil: ${role:-indisponível})." >&2
    retry
  fi
fi
echo "Administração confirmada em $repo."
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
pages=$(gh api "repos/$repo" --jq 'if .has_pages == false then "OFF" elif .has_pages == true then "ON" else "UNKNOWN" end')
if [[ $pages == OFF ]]; then
  gh api -X POST "repos/$repo/pages" -f build_type=workflow --silent
elif [[ $pages == ON ]]; then
  build_type=$(gh api "repos/$repo/pages" --jq .build_type)
  [[ $build_type == workflow ]] || { echo 'O Pages já está configurado para outra origem.' >&2; exit 1; }
else
  echo 'Não foi possível verificar o estado do GitHub Pages.' >&2; exit 1
fi
if ! grep -qx APT_SIGNING_KEY <<< "$secrets"; then
  gpg --batch --armor --export-secret-keys "$key" | gh secret set APT_SIGNING_KEY -R "$repo"
fi
gh variable set APT_FINGERPRINT -R "$repo" --body "$key"
gh workflow run apt.yml -R "$repo" --ref main
echo "Impressão digital pública: $key"
echo "Guarde uma cópia criptografada de $GNUPGHOME em local seguro."
echo "Acompanhe em https://github.com/$repo/actions/workflows/apt.yml"
