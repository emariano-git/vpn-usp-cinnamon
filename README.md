# VPN USP para Cinnamon

[![Versão 1.4.1](https://img.shields.io/badge/vers%C3%A3o-1.4.1-1976d2)](CHANGELOG.md)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-087f63)](LICENSE)
![Linux Mint 27 Cinnamon](https://img.shields.io/badge/Linux_Mint_27-Cinnamon-517c37)
[![APT · Disponível](https://img.shields.io/badge/APT-dispon%C3%ADvel-287748)](docs/apt.md)

[English](README.en.md) · [Español](README.es.md) · [Histórico de versões](CHANGELOG.md) · [Notas da versão](https://github.com/emariano-git/vpn-usp-cinnamon/releases/tag/v1.4.1)

Interface gráfica para a VPN da USP no Linux Mint Cinnamon com OpenFortiVPN. Projeto independente desenvolvido para o Linux Mint 27. Não é um aplicativo oficial da USP ou da Fortinet.

## Instalação e atualização

### 1. Repositório APT (recomendado)

No Linux Mint 27 Cinnamon (amd64), configure o repositório do projeto uma única vez. O APT verifica a assinatura GPG dos índices e o Gerenciador de Atualizações do Mint pode oferecer novas versões. Se você já instalou o `.deb`, mantenha o aplicativo instalado.

**[Configurar o repositório no Mint](docs/apt.md#setup)**

Depois de configurar o repositório, execute

```bash
sudo apt update
sudo apt install vpn-usp-cinnamon
```

[Atualizar o aplicativo ou remover o repositório](docs/apt.md#updates)

### 2. Instalação manual com o arquivo `.deb`

**[Baixar o instalador da versão 1.4.1 (.deb)](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/vpn-usp-cinnamon_1.4.1_all.deb)** · [Verificar SHA-256](release/SHA256SUMS)

Baixe o instalador e o [arquivo de verificação](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/SHA256SUMS) na mesma pasta. Se o aplicativo já estiver aberto, escolha **Sair** na bandeja antes de atualizar. Na pasta do download, execute

```bash
sha256sum -c SHA256SUMS && sudo apt install ./vpn-usp-cinnamon_1.4.1_all.deb
```

O APT resolve as dependências, inclusive o OpenFortiVPN. O aplicativo gráfico precisa de uma sessão com agente de autenticação do Polkit.

## Conexão

![VPN USP 1.4.1 em português, tema claro](https://github.com/emariano-git/vpn-usp-cinnamon/releases/download/v1.4.1/vpn-usp-pt.png)

A versão estável atualiza a 1.4.0.

1. Abra **VPN USP (Cinnamon)** no menu e digite seu número USP.
2. Se estiver na sua conta pessoal do Linux, marque **Lembrar número nesta conta do Linux** se desejar.
3. Clique em **Conectar** e autorize a operação do sistema quando solicitado.
4. Digite sua senha única da USP na janela **VPN USP**.
5. Para encerrar, clique com o botão direito no ícone da bandeja e escolha **Desconectar**. Também é possível abrir a janela pelo menu.

A conexão é feita para `orion.uspnet.usp.br:31443`. Para orientações institucionais, consulte a [STI da USP](https://sti.usp.br/conectividade-e-acesso/vpn/).

## Menus e painel

- **Idioma** alterna entre português, inglês e espanhol. A janela de autorização do Linux segue o idioma do sistema.
- **Opções → Aparência** alterna entre padrão do sistema, claro e escuro. A escolha fica salva por conta.
- **Opções** permite apagar o número salvo e silenciar notificações de rotina. Os avisos de erro continuam ativos.
- **Ajuda → Sobre** mostra a versão, a licença e o link do projeto.

O ícone simbólico do XApp acompanha a cor do painel. O traço indica desconexão, os três pontos indicam uma operação em andamento e a marca de confirmação indica conexão. Passe o cursor sobre o ícone para ver o tempo conectado. Sem XApp, o aplicativo recorre ao indicador GTK, cuja aparência depende do ambiente.

## Diagnóstico da conexão

Abra **Diagnosticar conexão** na janela ou na bandeja. A marca de confirmação indica que o túnel está ativo. A verificação da rota ocorre em segundo plano. Um triângulo sinaliza queda ou aviso. Passe o cursor sobre cada indicador para ler a dica ou consulte **Ajuda → Guia rápido** offline.

A verificação local consulta a interface, a configuração de DNS e rotas de referência. Abra **Detalhes técnicos locais** para comparar IPv4 e IPv6. Outros destinos podem seguir caminhos diferentes. Após uma suspensão, a detecção de queda pode demorar. Use **Reconectar** para iniciar uma nova sessão.

Cada teste externo pede autorização. **Testar comunicação com a USP** consulta `www.usp.br` e verifica a rota para o endereço que respondeu. Isso não garante acesso a periódicos. **Consultar IP público** mostra o IP visto por `api64.ipify.org` nessa consulta. **Copiar relatório** omite número USP, IPs e nomes das interfaces.

## Privacidade e permissões

A interface roda com as permissões do usuário. O Polkit autoriza o auxiliar instalado em `/usr/lib/vpn-usp/connect`, que inicia o OpenFortiVPN com privilégios administrativos. A VPN pode alterar as rotas e o DNS de todo o computador. O aplicativo impede uma segunda sessão enquanto detecta outra instância do OpenFortiVPN.

A interface envia a senha ao processo por um canal local e não a grava em arquivo. O número USP e a senha ficam fora dos argumentos dos processos. Para conferir a senha, mantenha pressionado o ícone no campo de entrada. Se a opção de lembrar estiver marcada, o número é salvo após a conexão em `$XDG_CONFIG_HOME/vpn-usp-cinnamon/numero` (normalmente em `~/.config`). Desmarque a opção com o número salvo exibido para apagá-lo. Um número não salvo permanece no campo se você cancelar ou se a conexão cair, e é apagado ao desconectar ou sair. O aplicativo ignora o arquivo global de configuração do OpenFortiVPN.

## Testes e empacotamento

Em um ambiente Debian ou Ubuntu com GTK 3, execute na raiz do projeto

```bash
sudo apt install make dpkg desktop-file-utils python3 python3-gi gir1.2-gtk-3.0
make test
make deb
```

O pacote é gerado em `dist/`. Os testes usam credenciais fictícias e simulam o cliente de VPN sem acesso à rede. Eles verificam o fluxo do auxiliar, a validação de números, o bloqueio de sessões simultâneas e as preferências. O GitHub Actions repete os testes no Ubuntu 24.04 e no 26.04 e verifica a interface em uma sessão virtual. Os testes automatizados não acessam a rede da USP nem validam o painel real do Cinnamon. Mudanças nas mensagens do OpenFortiVPN podem exigir ajustes no reconhecimento do estado.

## Desinstalação

```bash
sudo apt remove vpn-usp-cinnamon
```

Esse comando preserva as preferências da conta. Em relatos de problemas, omita senhas, números USP e dados pessoais.

## Licença

[MIT](LICENSE) © 2026 Eduardo Mariano. O OpenFortiVPN é instalado separadamente e mantém sua própria licença.
