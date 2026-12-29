# Histórico de versões

## 1.4.1 · 29 de dezembro de 2026

A versão 1.4.1 corrige mensagens e o cancelamento da conexão. Não traz recursos novos.

- Uma falha depois do login deixa de ser informada como senha errada.
- **Cancelar** encerra o pedido de autorização do Linux, sem travar o botão em "Desconectando…".
- Um número USP não salvo permanece no campo ao cancelar ou quando a conexão cai, e **Reconectar** volta a funcionar nesse caso. Ao desconectar, o campo continua sendo limpo.
- O pacote informa o mantenedor e inclui o histórico de alterações no formato Debian.
- Os testes automáticos passam a cobrir também o Ubuntu 26.04, base do Linux Mint 27.

## 1.4.0 · 28 de dezembro de 2026

A versão 1.4.0 permite investigar problemas de conexão diretamente na janela do VPN USP ou pelo menu da bandeja do Cinnamon.

- Abra **Diagnosticar conexão** para conferir o túnel, a interface, a rota de referência da USP e a configuração de DNS. Os detalhes técnicos mostram também as rotas de exemplo para IPv4 e IPv6.
- O escudo com a marca de confirmação aparece assim que o OpenFortiVPN informa que o túnel está ativo. A verificação local continua em segundo plano. Um triângulo indica queda ou um aviso que merece atenção.
- Use **Reconectar** para iniciar uma nova sessão ou **Copiar relatório** para compartilhar o diagnóstico sem número USP, endereços IP ou nomes de interfaces.
- Passe o cursor sobre os indicadores para ver as dicas ou abra **Ajuda → Guia rápido**. O guia funciona offline em português, inglês e espanhol.

**Privacidade.** Os testes externos são opcionais e pedem permissão a cada uso. O teste de comunicação consulta `www.usp.br` e verifica a rota para o endereço que respondeu. A consulta de IP público usa `api64.ipify.org`. O acesso ao site público da USP não garante acesso a periódicos por assinatura.

## 1.3.0 · 27 de dezembro de 2026

A versão 1.3.0 traz novas opções de idioma, aparência e controle da conexão no Linux Mint Cinnamon.

- Troque entre português, inglês e espanhol pelo menu **Idioma**.
- Selecione **Opções → Aparência** para usar o padrão do sistema, o tema claro ou o escuro.
- Confira a duração da conexão na janela ou na dica do ícone do painel. O escudo acompanha a cor do painel e distingue os estados com um traço, três pontos ou uma marca de confirmação.
- Controle as notificações de rotina e apague o número salvo em **Opções**. Os alertas de falha permanecem ativos.
- A solicitação de autorização do Polkit ganhou uma mensagem própria. O aplicativo não passa o número USP nem a senha pela linha de comando.
- O menu **Sobre** informa a versão, a licença e o endereço do projeto. Para conferir a senha, mantenha pressionado o ícone ao lado do campo.

## 1.2.0 · 27 de dezembro de 2026

- O lançador, a janela e as notificações usam um escudo azul próprio.
- Na bandeja, cor e símbolo distinguem os estados da VPN. Um traço indica desconexão, um círculo indica uma operação em andamento e uma marca de verificação indica conexão.
- Os quatro ícones SVG acompanham o instalador e funcionam sem instalar o tema Papirus.

## 1.1.0 · 27 de dezembro de 2026

- O número USP passou a ser editável na janela, com validação antes da conexão.
- Cada conta do Linux pode lembrar um número. Um visitante pode usar outro sem substituir o número salvo.
- A interface deixou de buscar o número no arquivo global do OpenFortiVPN.
- O aplicativo passou a avisar quando o cliente está ausente ou o pedido de senha não é reconhecido.

## 1.0.0 · 27 de dezembro de 2026

- Primeira versão da interface GTK 3 para o Cinnamon, com lançador e pacote Debian.
- Conexão em segundo plano com autorização pelo Polkit e solicitação gráfica da senha única.
- Controle pela bandeja, notificações e verificação de sessões simultâneas do OpenFortiVPN.
