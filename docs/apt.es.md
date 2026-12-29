# VPN USP Cinnamon mediante APT

[← VPN USP Cinnamon](../README.es.md) · [Português](apt.md) · [English](apt.en.md) · **Español**

El [repositorio del proyecto](https://emariano-git.github.io/vpn-usp-cinnamon/) es independiente de los repositorios oficiales de Mint. Distribuye el mismo paquete estable que [GitHub Releases](https://github.com/emariano-git/vpn-usp-cinnamon/releases/latest).

<a id="setup"></a>

## 1. Configurar el repositorio

En Linux Mint 27 Cinnamon (amd64), añade el repositorio del proyecto una sola vez. APT comprueba la firma GPG de los índices y el Gestor de actualizaciones de Mint puede ofrecer nuevas versiones. Si ya instalaste el `.deb`, conserva la aplicación instalada.

Usa Bash con `curl` y `gpg` instalados. El bloque comprueba la huella de la clave pública antes de modificar APT. La opción `Signed-By` indica qué clave debe usar APT para verificar la firma de los índices de este repositorio.

```bash
(
  set -eu
  test "$(dpkg --print-architecture)" = amd64 || { echo "Este repositorio requiere amd64."; exit 1; }
  expected=EED3D3546FBE214FE1426F8B41B67A839015DEA5
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  base=https://emariano-git.github.io/vpn-usp-cinnamon/
  curl -fsS "${base}vpn-usp.gpg" -o "$tmp/vpn-usp.gpg"
  actual=$(gpg --batch --show-keys --with-colons "$tmp/vpn-usp.gpg" | awk -F: '$1=="fpr"{print $10}')
  test "$expected" = "$actual" || { echo 'La clave no coincide. Configuración cancelada.'; exit 1; }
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

## 2. Instalar y comprobar el origen del paquete

Si la aplicación está abierta, desconecta la VPN y selecciona **Salir** en la bandeja.

```bash
sudo apt update
apt-cache policy vpn-usp-cinnamon
sudo apt install vpn-usp-cinnamon
```

Busca `emariano-git.github.io/vpn-usp-cinnamon` en la tabla de versiones. Si ya tienes la versión más reciente, APT conservará la instalación actual.

<a id="updates"></a>

## Actualizar la aplicación

El Gestor de actualizaciones de Mint puede ofrecer nuevas versiones según la configuración del sistema. Para actualizar solo VPN USP, cierra la aplicación y ejecuta

```bash
sudo apt update
sudo apt install --only-upgrade vpn-usp-cinnamon
```

## Quitar solo el repositorio

Estos comandos conservan la aplicación y tus preferencias. Podrás seguir actualizando con el archivo `.deb`.

```bash
sudo rm -f /etc/apt/sources.list.d/vpn-usp.sources /etc/apt/keyrings/vpn-usp.gpg
sudo apt update
```

## Verificación de la publicación

La [prueba pública de la versión 1.4.1](https://github.com/emariano-git/vpn-usp-cinnamon/actions/runs/52611225946) confirmó la firma, la actualización ofrecida a quienes usaban la 1.4.0 y la integridad del paquete descargado. Consulta la tarea **verify** en [GitHub Actions](https://github.com/emariano-git/vpn-usp-cinnamon/actions/workflows/apt.yml).

## Administración del proyecto

Solo quien mantiene el proyecto debe ejecutar `bash scripts/apt/setup.sh` desde la raíz del proyecto. Usa tu cuenta personal de Linux con GnuPG y GitHub CLI instalados y una cuenta de GitHub con permisos de administración del repositorio. El script activa Pages mediante GitHub Actions y crea una clave RSA exclusiva para la firma. La clave privada se guarda sin contraseña en `~/.gnupg-vpn-usp-apt` para la automatización y en el secreto `APT_SIGNING_KEY` de GitHub Actions. La variable pública `APT_FINGERPRINT` identifica la clave. Guarda una copia de seguridad cifrada y protege la cuenta y los flujos de publicación. Nunca envíes la clave privada en mensajes ni en commits.

El flujo se ejecuta tras publicar una versión estable, al iniciarlo manualmente y los días 1 y 15 de cada mes. Los índices firmados caducan a los 90 días. Comprueba que **verify** haya finalizado correctamente y difunde la huella pública por un canal independiente. La publicación se detiene si el paquete del repositorio difiere del instalador de la última versión estable.
