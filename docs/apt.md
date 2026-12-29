# VPN USP Cinnamon pelo APT

O arquivo `.deb` continua disponível nas [versões do projeto](https://github.com/emariano-git/vpn-usp-cinnamon/releases/latest). O canal APT é independente dos repositórios oficiais do Mint e atende ao Mint 27 Cinnamon em computadores amd64.

**Antes de configurar**, abra [Repositório APT](https://github.com/emariano-git/vpn-usp-cinnamon/actions/workflows/apt.yml) e procure uma execução em que a etapa **verify** passou. Uma execução que só passou em **test** usa uma chave descartável e não publica o canal. Se ainda não houver uma verificação pública concluída, use o instalador da página de versões.

## Configuração única no Mint

Copie a impressão digital pública de 40 caracteres do resumo da execução verificada. Execute o bloco no Bash e cole a impressão digital quando solicitado. A chave será conferida antes de qualquer mudança no APT.

```bash
(
  set -eu
  test "$(dpkg --print-architecture)" = amd64
  read -rp 'Impressão digital publicada no GitHub Actions: ' esperada
  [[ $esperada =~ ^[A-F0-9]{40}$ ]]
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  base=https://emariano-git.github.io/vpn-usp-cinnamon/
  curl -fsS "${base}vpn-usp.gpg" -o "$tmp/vpn-usp.gpg"
  obtida=$(gpg --batch --show-keys --with-colons "$tmp/vpn-usp.gpg" | awk -F: '$1=="fpr"{print $10}')
  test "$esperada" = "$obtida" || { echo 'Chave divergente. Instalação cancelada.'; exit 1; }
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
  sudo apt update
  apt-cache policy vpn-usp-cinnamon
  sudo apt install vpn-usp-cinnamon
)
```

Quem já instalou o pacote estável pode manter a instalação atual. As novas versões serão oferecidas pelo APT e pelo Gerenciador de Atualizações conforme a configuração do sistema. Para atualizar só o aplicativo, encerre a sessão de VPN e execute

```bash
sudo apt update
sudo apt install --only-upgrade vpn-usp-cinnamon
```

## Remover apenas o canal de atualizações

```bash
sudo rm -f /etc/apt/sources.list.d/vpn-usp.sources /etc/apt/keyrings/vpn-usp.gpg
sudo apt update
```

## Administração do projeto

Somente o mantenedor executa `bash scripts/apt/setup.sh` na raiz do projeto, em sua conta Linux pessoal, com GnuPG e GitHub CLI instalados. Use uma conta com acesso administrativo. O script habilita Pages com origem GitHub Actions e cria uma chave RSA de uso exclusivo para assinatura. A chave privada fica em `~/.gnupg-vpn-usp-apt`, sem senha para a automação, e no segredo `APT_SIGNING_KEY` do GitHub Actions. A variável pública `APT_FINGERPRINT` identifica a chave. Guarde uma cópia de segurança criptografada e proteja a conta e os fluxos de publicação. Nunca envie a chave privada em mensagens ou commits.

O fluxo roda após a publicação estável, por acionamento manual e nos dias 1 e 15 de cada mês. Os índices assinados expiram após 90 dias. Confira se a etapa **verify** terminou com sucesso e divulgue a impressão digital pública por um canal independente. A automação não publica se o pacote no código divergir do instalador da versão estável mais recente.
