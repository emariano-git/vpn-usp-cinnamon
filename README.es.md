# VPN USP para Cinnamon

[Português](README.md) · [English](README.en.md) · [Versión 1.3.0](https://github.com/emariano-git/vpn-usp-cinnamon/releases/tag/v1.3.0)

Cliente independiente para conectarse a la VPN de la Universidad de São Paulo desde Linux Mint 27 Cinnamon con OpenFortiVPN. No es una aplicación oficial de la USP ni de Fortinet.

## Instalación y actualización

Cierra la aplicación desde la bandeja. Descarga el [instalador](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.3.0/vpn-usp-cinnamon_1.3.0_all.deb) y [SHA256SUMS](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.3.0/SHA256SUMS) en la misma carpeta. Desde esa carpeta ejecuta

```bash
sha256sum -c SHA256SUMS && sudo apt install ./vpn-usp-cinnamon_1.3.0_all.deb
```

El paquete actualiza la versión 1.2.0. La beta conserva sus propias preferencias. Puedes quitarla con `sudo apt remove vpn-usp-cinnamon-beta`.

## Conexión

![VPN USP en español](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.3.0/vpn-usp-es.png)

1. Abre **VPN USP (Cinnamon)**, elige **Idioma → Español** e introduce tu número USP.
2. Pulsa **Conectar** y autoriza la operación en la ventana de Linux.
3. Introduce tu contraseña única de la USP. Mantén pulsado el icono del ojo para verla.
4. Para terminar, haz clic derecho en el icono de la bandeja y selecciona **Desconectar**.

El escudo se adapta al color del panel. Un guion indica desconexión, tres puntos indican una operación en curso y una marca de verificación indica conexión. Pasa el cursor sobre el icono para consultar la duración. Sin XApp, se usa el indicador GTK.

En **Opciones → Apariencia** puedes elegir el tema del sistema, claro u oscuro. **Opciones** también permite olvidar el número guardado y silenciar los avisos rutinarios. **Acerca de** muestra la versión, el repositorio y la licencia.

## Privacidad y permisos

El componente de red requiere autorización administrativa mediante Polkit para configurar la VPN, las rutas y el DNS. La interfaz no guarda la contraseña ni pasa el número USP o la contraseña como argumentos de procesos. Si decides recordar tu número, se guarda en la cuenta de Linux. No incluyas datos personales en los informes de errores.

Para desinstalar la versión estable ejecuta `sudo apt remove vpn-usp-cinnamon`. Las preferencias se conservan.

[Licencia MIT](LICENSE) © 2026 Eduardo Mariano. OpenFortiVPN tiene su propia licencia.
