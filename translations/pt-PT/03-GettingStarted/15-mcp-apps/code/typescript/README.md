# Executar o exemplo de aplicação MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor MCP local que fornece interfaces de aplicação interativas a um
anfitrião.

## O que vai aprender

Iniciar o servidor, ligar um anfitrião e inspecionar o resultado de uma ferramenta e a respetiva interface.

## Pré-requisitos

Conclua a [lição sobre MCP Apps](../../README.md), utilize o Node.js 26.14.0 LTS e
comece a partir de um clone completo do repositório. Vai precisar do VS Code com o Copilot ou do
anfitrião básico incluído e de um browser.

## Instalar

1. Aceda à pasta *my-app* .
1. Execute `npm ci` para instalar as dependências bloqueadas do frontend e do backend.

Crie as declarações do backend e a interface de utilizador do frontend antes de iniciar o servidor:

```sh
npm run build
```

A compilação verifica os tipos do backend e escreve o pacote da interface de utilizador em `dist/mcp-app.html`.
O resultado gerado não é incluído no repositório. Execute `npm test` para voltar a compilar e testar o
servidor sem um anfitrião compatível com interfaces de utilizador.

## Executar o backend

`npm start` executa dois processos: o Vite recompila a interface de utilizador da aplicação (`mcp-app.html`)
quando há alterações, e `tsx` executa o servidor (`main.ts`). O script também funciona no
Windows.

Esta aplicação tem duas partes: uma parte de backend e uma parte de anfitrião.

Inicie o backend executando:

```sh
npm start
```

Isto inicia o backend em `http://127.0.0.1:3001/mcp`. Expõe `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`e a aplicação
ferramenta denominada `ping` (e não o método ping removido do protocolo). Todas, exceto `ping`
estão associadas a um recurso de interface de utilizador (`ui://...`) que um anfitrião apresenta.

O exemplo só está acessível através da interface de loopback e permite origens de browser `http://127.0.0.1:8080`
e `http://localhost:8080`. Não torne pública uma porta encaminhada. Uma
implementação remota requer definições explícitas de Host/e Origin fidedignos, HTTPS e
autenticação; a implementação não faz parte deste exercício local.

## Opção 1: testar a aplicação no Visual Studio Code

Com o backend em execução, selecione **Copilot** como destino da sessão do VS Code.
Execute **MCP: Add Server**, escolha **HTTP**, e introduza
`http://127.0.0.1:3001/mcp`. Dê um nome ao servidor, escolha **Global** >
**Copilot Global**, e reveja quaisquer pedidos de confiança.

Peça ao Copilot para utilizar a `get-faq` ferramenta do servidor e inspecione o resultado da ferramenta.
Um anfitrião compatível com MCP Apps pode apresentar a interface associada, como neste
exemplo anterior do VS Code:

![Interface de FAQ que mostra uma resposta sobre a garantia e um campo de consulta.](../../../../../../translated_images/pt-PT/vscode-ui.f2771dcfce25ca0f.webp)

## Opção 2: testar a aplicação com um anfitrião

Esta lição inclui uma cópia do anfitrião básico de
<https://github.com/modelcontextprotocol/ext-apps> em
[*ext-apps/exemplos/basic-host*](../../ext-apps/examples/basic-host/README.md).
A instalação e a compilação são autónomas, pelo que não precisa de clonar o
repositório original. Esse repositório contém mais anfitriões, caso queira experimentar outros.

Mantenha o backend do passo anterior em execução e, em seguida, abra um terminal separado:

1. Aceda a *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Instale as dependências:

    ```sh
    npm ci
    ```

1. Compile e inicie o anfitrião:

    ```sh
    npm start
    ```

    Isto disponibiliza o anfitrião em `http://localhost:8080` (e a respetiva sandbox na porta
    8081). Abra-o no browser; liga-se ao backend em
    `http://127.0.0.1:3001/mcp`. O anfitrião apresenta um seletor de servidor e ferramenta:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/pt-PT/mcp-app.50dd20a779bea32f.webp)

O anfitrião incluído fixa `2026-07-28` e não tenta novamente com um transporte SSE
antigo. Utilize o Node.js 26.14.0 LTS e um anfitrião MCP Apps que suporte esta
revisão do protocolo.

## Experimente a aplicação

Experimente a aplicação da seguinte forma:

- Selecione o **botão Call Tool** com `get-time` selecionado. O carimbo de data/hora devolvido
  varia:

    ![Resultado da ferramenta que apresenta um carimbo de data/hora e um indicador de carregamento da interface.](../../../../../../translated_images/pt-PT/tool-result.cfec4814ce8e0146.webp)

Verifique o resultado da ferramenta e a interface apresentada antes de continuar.

## Resolução de problemas

Se o anfitrião não conseguir estabelecer ligação, confirme que o backend continua em execução em
`http://127.0.0.1:3001/mcp`. Se a interface não aparecer, confirme que
o seu anfitrião suporta MCP Apps e inspecione o resultado da ferramenta.

## Verifique a sua compreensão

O exemplo de aplicação local fornece autenticação para produção? Não. Está associado à
interface de loopback e requer controlos adicionais antes da implementação remota.

## Resumo

Um anfitrião MCP Apps pode apresentar o recurso de interface de utilizador associado a uma ferramenta.

## O que se segue

Consulte o [anfitrião básico](../../ext-apps/examples/basic-host/README.md) para saber
como apresenta interfaces de aplicação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->