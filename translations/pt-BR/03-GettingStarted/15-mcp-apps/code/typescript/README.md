# Execute o exemplo do MCP App

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor MCP local que fornece interfaces de app interativas para um
host compatível.

## O que você vai aprender

Inicie o servidor, conecte um host e examine o resultado de uma ferramenta e sua interface.

## Pré-requisitos

Conclua a [lição sobre MCP Apps](../../README.md), use o Node.js 26.14.0 LTS e
comece com um clone completo do repositório. Você precisará do VS Code com Copilot ou do
host básico incluído e de um navegador.

## Instalação

1. Acesse a pasta *my-app* pasta
1. Execute `npm ci` para instalar as dependências bloqueadas do frontend e do backend.

Compile as declarações do backend e a interface do frontend antes de iniciar o servidor:

```sh
npm run build
```

A compilação verifica os tipos do backend e grava o pacote da interface em `dist/mcp-app.html`.
A saída gerada não é incluída no commit. Execute `npm test` para recompilar e exercitar o
servidor sem um host compatível com interface.

## Executar o backend

`npm start` executa dois processos: o Vite recompila a interface do app (`mcp-app.html`)
quando há alterações, e o `tsx` executa o servidor (`main.ts`). O script também funciona no
Windows.

Este app tem duas partes: uma parte de backend e uma parte de host.

Inicie o backend executando:

```sh
npm start
```

Isso inicia o backend em `http://127.0.0.1:3001/mcp`. Ele expõe `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, e a aplicação
uma ferramenta chamada `ping` (não o método ping do protocolo removido). Todas, exceto `ping`
vinculam-se a um recurso de interface (`ui://...`) que um host renderiza.

O exemplo aceita apenas conexões de loopback e permite as origens de navegador `http://127.0.0.1:8080`
e `http://localhost:8080`. Não torne público um encaminhamento de porta. Uma implantação
remota precisa de configurações explícitas e confiáveis de Host/e Origin, HTTPS e
autenticação; a implantação não faz parte deste exercício local.

## Opção 1: teste o app no Visual Studio Code

Com o backend em execução, selecione **Copilot** como destino da sessão do VS Code.
Execute **MCP: Adicionar Servidor**, escolha **HTTP**, e informe
`http://127.0.0.1:3001/mcp`. Dê um nome ao servidor, escolha **Global** >
**Copilot Global**, e revise quaisquer solicitações de confiança.

Peça ao Copilot para usar a `get-faq` ferramenta do servidor e examine o resultado da ferramenta.
Um host compatível com MCP Apps pode renderizar a interface associada, como neste
exemplo anterior do VS Code:

![Interface de FAQ que exibe uma resposta sobre garantia e um campo de consulta.](../../../../../../translated_images/pt-BR/vscode-ui.f2771dcfce25ca0f.webp)

## Opção 2: teste o app com um host

Esta lição inclui uma cópia do host básico de
<https://github.com/modelcontextprotocol/ext-apps> em
[*ext-apps/exemplos/basic-host*](../../ext-apps/examples/basic-host/README.md).
Ele instala e compila por conta própria, então você não precisa clonar o
repositório original. Esse repositório contém mais hosts, caso queira experimentar outros.

Mantenha o backend da etapa anterior em execução e, em seguida, abra um terminal separado:

1. Acesse *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Instale as dependências:

    ```sh
    npm ci
    ```

1. Compile e inicie o host:

    ```sh
    npm start
    ```

    Isso disponibiliza o host em `http://localhost:8080` (e o ambiente isolado dele na porta
    8081). Abra-o no navegador; ele se conecta ao backend em
    `http://127.0.0.1:3001/mcp`. O host exibe um seletor de servidor e ferramenta:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/pt-BR/mcp-app.50dd20a779bea32f.webp)

O host incluído fixa a versão `2026-07-28` e não tenta novamente usando um transporte SSE legado
. Use o Node.js 26.14.0 LTS e um host MCP Apps que ofereça suporte a esta
revisão do protocolo.

## Experimente o app

Experimente o app da seguinte maneira:

- Selecione o botão **Chamar ferramenta** com `get-time` selecionado. O
  carimbo de data/hora retornado varia:

    ![Resultado da ferramenta exibindo um carimbo de data/hora e um indicador de carregamento da interface.](../../../../../../translated_images/pt-BR/tool-result.cfec4814ce8e0146.webp)

Confira o resultado da ferramenta e a interface renderizada antes de continuar.

## Solução de problemas

Se o host não conseguir se conectar, confira se o backend ainda está em execução em
`http://127.0.0.1:3001/mcp`. Se a interface não aparecer, confirme se
seu host é compatível com MCP Apps e examine o resultado da ferramenta.

## Verifique sua compreensão

O exemplo de app local oferece autenticação para produção? Não. Ele se vincula ao
loopback e precisa de controles adicionais antes de uma implantação remota.

## Resumo

Um host MCP Apps pode renderizar o recurso de interface associado a uma ferramenta.

## O que vem a seguir

Revise o [host básico](../../ext-apps/examples/basic-host/README.md) para aprender
como ele renderiza interfaces de app.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->