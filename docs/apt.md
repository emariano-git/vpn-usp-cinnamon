# VPN USP Cinnamon pelo APT

[← VPN USP Cinnamon](../README.md) · **Português** · [English](apt.en.md) · [Español](apt.es.md)

O [repositório do projeto](https://emariano-git.github.io/vpn-usp-cinnamon/) é independente dos repositórios oficiais do Mint. Ele distribui o mesmo pacote estável disponível nas [versões do projeto](https://github.com/emariano-git/vpn-usp-cinnamon/releases/latest).

<a id="setup"></a>

## 1. Configurar o repositório

No Linux Mint 27 Cinnamon (amd64), configure o repositório do projeto uma única vez. O APT verifica a assinatura GPG dos índices e o Gerenciador de Atualizações do Mint pode oferecer novas versões. Se você já instalou o `.deb`, mantenha o aplicativo instalado.

Use o terminal Bash com `curl` e `gpg` instalados. O bloco abaixo confere a impressão digital da chave pública antes de alterar o APT. A opção `Signed-By` indica qual chave o APT deve usar para verificar a assinatura dos índices deste repositório.

```bash
(
  set -eu
  test "$(dpkg --print-architecture)" = amd64 || { echo "Este canal exige amd64."; exit 1; }
  expected=EED3D3546FBE214FE1426F8B41B67A839015DEA5
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  base=https://emariano-git.github.io/vpn-usp-cinnamon/
  curl -fsS "${base}vpn-usp.gpg" -o "$tmp/vpn-usp.gpg"
  actual=$(gpg --batch --show-keys --with-colons "$tmp/vpn-usp.gpg" | awk -F: '$1=="fpr"{print $10}')
  test "$expected" = "$actual" || { echo 'Chave divergente. Instalação cancelada.'; exit 1; }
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

## 2. Instalar e conferir a origem

Se o aplicativo estiver aberto, desconecte a VPN e escolha **Sair** na bandeja.

```bash
sudo apt update
apt-cache policy vpn-usp-cinnamon
sudo apt install vpn-usp-cinnamon
```

Procure `emariano-git.github.io/vpn-usp-cinnamon` na tabela de versões. Se você já tiver a versão mais recente, o APT manterá a instalação atual.

<a id="updates"></a>

## Atualizar o aplicativo

O Gerenciador de Atualizações do Mint pode oferecer novas versões conforme as preferências do sistema. Para atualizar apenas o VPN USP, encerre o aplicativo e execute

```bash
sudo apt update
sudo apt install --only-upgrade vpn-usp-cinnamon
```

## Remover apenas o repositório

Os comandos abaixo preservam o aplicativo e suas preferências. Você poderá continuar atualizando pelo arquivo `.deb`.

```bash
sudo rm -f /etc/apt/sources.list.d/vpn-usp.sources /etc/apt/keyrings/vpn-usp.gpg
sudo apt update
```

## Verificação da publicação

O [teste público da versão 1.4.0](https://github.com/emariano-git/vpn-usp-cinnamon/actions/runs/52441210513) confirmou a assinatura, a atualização oferecida para a 1.3.0 e a integridade do pacote baixado. Consulte a etapa **verify** nas [execuções do GitHub Actions](https://github.com/emariano-git/vpn-usp-cinnamon/actions/workflows/apt.yml).

## Administração do projeto

Somente o mantenedor executa `bash scripts/apt/setup.sh` na raiz do projeto, em sua conta Linux pessoal, com GnuPG e GitHub CLI instalados. Use uma conta com acesso administrativo. O script habilita Pages com origem GitHub Actions e cria uma chave RSA de uso exclusivo para assinatura. A chave privada fica em `~/.gnupg-vpn-usp-apt`, sem senha para a automação, e no segredo `APT_SIGNING_KEY` do GitHub Actions. A variável pública `APT_FINGERPRINT` identifica a chave. Guarde uma cópia de segurança criptografada e proteja a conta e os fluxos de publicação. Nunca envie a chave privada em mensagens ou commits.

O fluxo roda após a publicação estável, por acionamento manual e nos dias 1 e 15 de cada mês. Os índices assinados expiram após 90 dias. Confira se a etapa **verify** terminou com sucesso e divulgue a impressão digital pública por um canal independente. A automação não publica se o pacote no código divergir do instalador da versão estável mais recente.
