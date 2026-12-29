# VPN USP para Cinnamon

[![APT · Disponible](https://img.shields.io/badge/APT-disponible-287748)](docs/apt.es.md)

[Português](README.md) · [English](README.en.md) · [Versión 1.4.1](https://github.com/emariano-git/vpn-usp-cinnamon/releases/tag/v1.4.1)

Cliente independiente para conectarse a la VPN de la Universidad de São Paulo desde Linux Mint 27 Cinnamon con OpenFortiVPN. No es una aplicación oficial de la USP ni de Fortinet.

## Instalación y actualización

### 1. Repositorio APT (recomendado)

En Linux Mint 27 Cinnamon (amd64), añade el repositorio del proyecto una sola vez. APT comprueba la firma GPG de los índices y el Gestor de actualizaciones de Mint puede ofrecer nuevas versiones. Si ya instalaste el `.deb`, conserva la aplicación instalada.

**[Configurar el repositorio en Mint](docs/apt.es.md#setup)**

Después de configurar el repositorio, ejecuta

```bash
sudo apt update
sudo apt install vpn-usp-cinnamon
```

[Actualizar la aplicación o quitar el repositorio](docs/apt.es.md#updates)

### 2. Instalación manual con el archivo `.deb`

Cierra la aplicación desde la bandeja. Descarga el [instalador](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/vpn-usp-cinnamon_1.4.1_all.deb) y [SHA256SUMS](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/SHA256SUMS) en la misma carpeta. Desde esa carpeta ejecuta

```bash
sha256sum -c SHA256SUMS && sudo apt install ./vpn-usp-cinnamon_1.4.1_all.deb
```

El paquete actualiza la versión 1.4.0.

## Conexión

![VPN USP en español](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/vpn-usp-es.png)

1. Abre **VPN USP (Cinnamon)**, elige **Idioma → Español** e introduce tu número USP.
2. Pulsa **Conectar** y autoriza la operación en la ventana de Linux.
3. Introduce tu contraseña única de la USP. Mantén pulsado el icono del ojo para verla.
4. Para terminar, haz clic derecho en el icono de la bandeja y selecciona **Desconectar**.

El escudo se adapta al color del panel. Un guion indica desconexión, tres puntos indican una operación en curso y una marca de verificación indica conexión. Pasa el cursor sobre el icono para consultar la duración. Sin XApp, se usa el indicador GTK.

En **Opciones → Apariencia** puedes elegir el tema del sistema, claro u oscuro. **Opciones** también permite olvidar el número guardado y silenciar los avisos rutinarios. **Ayuda → Acerca de** muestra la versión, el repositorio y la licencia.

## Diagnóstico de conexión

Abre **Diagnosticar conexión** en la ventana o en la bandeja. La marca de verificación indica que el túnel está activo. La ruta se comprueba en segundo plano. Un triángulo indica una caída o un aviso. Pasa el cursor sobre los indicadores o abre **Ayuda → Guía rápida** sin conexión.

La comprobación local revisa la interfaz, la configuración de DNS y rutas de referencia. Abre **Detalles técnicos locales** para comparar IPv4 e IPv6. Las rutas pueden variar según el destino. Tras la suspensión, detectar una caída puede llevar tiempo. Usa **Reconectar** para iniciar una nueva sesión.

Cada prueba externa pide permiso. **Probar comunicación con la USP** consulta `www.usp.br` y comprueba la ruta a la dirección que respondió. Esto no confirma el acceso a revistas de suscripción. **Consultar IP pública** muestra la IP que ve `api64.ipify.org` en esa consulta. **Copiar informe** omite el número USP, las IP y los nombres de interfaces.

## Privacidad y permisos

El componente de red requiere autorización administrativa mediante Polkit para configurar la VPN, las rutas y el DNS. La interfaz no guarda la contraseña ni pasa el número USP o la contraseña como argumentos de procesos. Si decides recordar tu número, se guarda en la cuenta de Linux. Un número no guardado permanece en el campo si cancelas o si se cae la conexión, y se borra al desconectar o salir. No incluyas datos personales en los informes de errores.

Para desinstalar la versión estable ejecuta `sudo apt remove vpn-usp-cinnamon`. Las preferencias se conservan.

[Licencia MIT](LICENSE) © 2026 Eduardo Mariano. OpenFortiVPN tiene su propia licencia.
