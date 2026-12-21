# Exemplo: Host básico

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Um host de referência local que se conecta aos servidores MCP atuais e renderiza
interfaces de ferramentas por meio de um sandbox de iframe de origem separada. Ele não é um limite de
segurança de produção para aplicativos arbitrários não confiáveis.

Este host básico também pode ser usado para testar MCP Apps durante o desenvolvimento local.

## O que você vai aprender

Conectar o host a um servidor de aplicativo local e examinar como ele renderiza uma interface de ferramenta.

## Pré-requisitos

Use Node.js 26.14.0 LTS e um navegador. Comece com um clone completo do repositório e
consulte a [lição sobre MCP Apps](../../../README.md).

## Arquivos principais

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Host React
  para seleção de ferramentas, parâmetros e gerenciamento de iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Proxy de iframe externo
  com validação e retransmissão bidirecional de mensagens.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Conexão com o servidor,
  chamada de ferramentas e configuração do AppBridge.

## Primeiros passos

Execute `npm test` para verificar regressões de tema com o Vitest 4 e
`npm run build` para verificar os tipos e empacotar as duas páginas do host.
Primeiro, compile e inicie o [servidor do aplicativo](../../../code/typescript/README.md).
Em seguida, neste diretório, inicie o host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Por padrão, o host se conecta a `http://127.0.0.1:3001/mcp` usando descoberta
`2026-07-28` fixada, sem SSE nem fallback legado. As portas do host
8080 e 8081 precisam estar livres. Os servidores fazem bind somente em `127.0.0.1` e rejeitam
Hosts e Origins não listados. Configure endpoints MCP diferentes com um array
JSON em `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

No navegador, selecione o servidor e a `get-time` ferramenta; em seguida, selecione **Chamar
ferramenta**. Inspecione o timestamp retornado e a interface renderizada; o timestamp
varia.

## Arquitetura

Este exemplo usa um padrão de sandbox com dois iframes para isolar a interface:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Por que dois iframes??**

- O iframe externo é executado em uma origem separada ((porta 8081)), impedindo o acesso
  direto ao host.
- O iframe interno recebe HTML por meio de `srcdoc` e é restringido pelos atributos
  de sandbox.
- As mensagens passam pelo iframe externo, que as valida e retransmite.

A separação de origem e as restrições do sandbox reduzem o acesso ao DOM do host.
Revise a validação de mensagens, a CSP, os domínios de recursos permitidos, a autorização
e a configuração de implantação antes de confiar em conteúdo de aplicativos externos.

## Solução de problemas

Se o host não conseguir se conectar, verifique se o servidor do aplicativo está em execução em
`http://127.0.0.1:3001/mcp` e se as portas 8080 e 8081 estão livres.
Se a interface não aparecer, inspecione o resultado da ferramenta e recompile a interface
do servidor do aplicativo.

## Verifique sua compreensão

As restrições de iframe substituem a análise dos controles de segurança de um aplicativo? Não.
Revise também a validação de mensagens, as permissões e as configurações de implantação.

## Resumo

O host se conecta a um servidor MCP e renderiza o recurso do aplicativo vinculado a ele.

## Próximos passos

Volte para a [lição sobre MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->