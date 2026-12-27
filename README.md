# VPN USP para Cinnamon

[![Versão 1.2.0](https://img.shields.io/badge/vers%C3%A3o-1.2.0-1976d2)](CHANGELOG.md)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-087f63)](LICENSE)
![Linux Mint 27 Cinnamon](https://img.shields.io/badge/Linux_Mint_27-Cinnamon-517c37)

[English](README.en.md) · [Histórico de versões](CHANGELOG.md) · [Notas da versão](https://github.com/emariano-git/vpn-usp-cinnamon/releases/tag/v1.2.0)

Interface gráfica para a VPN da USP no Linux Mint Cinnamon com OpenFortiVPN. Projeto independente desenvolvido para o Linux Mint 27. Não é um aplicativo oficial da USP ou da Fortinet.

![Ícones do lançador, da VPN desconectada, em conexão e conectada](docs/icones-vpn-usp.png)

O escudo azul identifica o aplicativo. Na bandeja, o traço cinza indica que a VPN está desligada, o círculo laranja indica uma operação em andamento e a marca verde confirma a conexão.

## Instalação

**[Baixar o instalador da versão 1.2.0 (.deb)](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.2.0/vpn-usp-cinnamon_1.2.0_all.deb)** · [Verificar SHA-256](release/SHA256SUMS)

Baixe o instalador e o [arquivo de verificação](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.2.0/SHA256SUMS) na mesma pasta. Se o aplicativo já estiver aberto, escolha **Sair** na bandeja antes de atualizar. Na pasta do download, execute

```bash
sha256sum -c SHA256SUMS && sudo apt install ./vpn-usp-cinnamon_1.2.0_all.deb
```

O APT resolve as dependências, inclusive o OpenFortiVPN. O aplicativo gráfico precisa de uma sessão com agente de autenticação do Polkit.

## Conexão

![Janela do VPN USP em uma sessão virtual GTK com o tema Adwaita escuro.](docs/vpn-usp.png)

*Janela do VPN USP em uma sessão virtual GTK com o tema Adwaita escuro.*

1. Abra **VPN USP (Cinnamon)** no menu e digite seu número USP.
2. Se estiver na sua conta pessoal do Linux, marque **Lembrar número nesta conta do Linux** se desejar.
3. Clique em **Conectar** e autorize a operação do sistema quando solicitado.
4. Digite sua senha única da USP na janela **VPN USP**.
5. Para encerrar, clique com o botão direito no ícone da bandeja e escolha **Desconectar**. Também é possível abrir a janela pelo menu.

A conexão é feita para `orion.uspnet.usp.br:31443`. Para orientações institucionais, consulte a [STI da USP](https://sti.usp.br/conectividade-e-acesso/vpn/).

## Privacidade e permissões

A interface roda com as permissões do usuário. O Polkit autoriza o auxiliar instalado em `/usr/lib/vpn-usp/connect`, que inicia o OpenFortiVPN com privilégios administrativos. A VPN pode alterar as rotas e o DNS de todo o computador. O aplicativo impede uma segunda sessão enquanto detecta outra instância do OpenFortiVPN.

A interface envia a senha ao processo por um canal local e não a grava em arquivo. O número USP é passado como argumento e pode ficar visível na lista de processos. Se a opção de lembrar estiver marcada, o número é salvo após a conexão em `$XDG_CONFIG_HOME/vpn-usp-cinnamon/numero` (normalmente em `~/.config`). Desmarque a opção com o número salvo exibido para apagá-lo. O aplicativo ignora o arquivo global de configuração do OpenFortiVPN.

## Testes e empacotamento

Em um ambiente Debian ou Ubuntu com GTK 3, execute na raiz do projeto

```bash
sudo apt install make dpkg desktop-file-utils python3 python3-gi gir1.2-gtk-3.0
make test
make deb
```

O pacote é gerado em `dist/`. Os testes usam credenciais fictícias e simulam o cliente de VPN sem acesso à rede. Eles verificam o fluxo do auxiliar, a validação de números, o bloqueio de sessões simultâneas e as preferências. O comportamento do painel, do Polkit e da conexão real precisa ser conferido no Cinnamon. Mudanças nas mensagens do OpenFortiVPN podem exigir ajustes no reconhecimento do estado.

## Desinstalação

```bash
sudo apt remove vpn-usp-cinnamon
```

Esse comando preserva as preferências da conta. Em relatos de problemas, omita senhas, números USP e dados pessoais.

## Licença

[MIT](LICENSE) © 2026 Eduardo Mariano. O OpenFortiVPN é instalado separadamente e mantém sua própria licença.
