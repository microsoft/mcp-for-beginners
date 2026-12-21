# Exemplo: anfitrião básico

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Um anfitrião de referência local que se liga a servidores MCP atuais e apresenta
interfaces de ferramentas através de uma sandbox iframe de origem separada. Não constitui uma
fronteira de segurança de produção para aplicações arbitrárias não fidedignas.

Este anfitrião básico também pode ser utilizado para testar MCP Apps durante o desenvolvimento local.

## O que vai aprender

Ligar o anfitrião a um servidor de aplicações local e analisar como apresenta uma interface de ferramenta.

## Pré-requisitos

Utilize Node.js 26.14.0 LTS e um browser. Comece por clonar o repositório completo e
consulte a [lição MCP Apps](../../../README.md).

## Ficheiros principais

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Anfitrião React
  para seleção de ferramentas, parâmetros e gestão de iframes.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Proxy
  de iframe externo com validação e retransmissão bidirecional de mensagens.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Ligação ao servidor,
  chamada de ferramentas e configuração do AppBridge.

## Introdução

Execute `npm test` para a verificação de regressão do tema com Vitest 4, e
`npm run build` para verificar os tipos e criar os bundles de ambas as páginas do anfitrião.
Primeiro, compile e inicie o [servidor de aplicações](../../../code/typescript/README.md).
Depois, a partir deste diretório, inicie o anfitrião:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Por predefinição, o anfitrião liga-se a `http://127.0.0.1:3001/mcp` utilizando a descoberta
`2026-07-28` fixada, sem SSE nem recurso a mecanismos antigos. As duas portas do anfitrião
8080 e 8081 têm de estar livres. Os servidores ficam associados apenas a `127.0.0.1` e rejeitam
Hosts e Origins não listados. Configure endpoints MCP diferentes com um array
JSON em `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

No browser, selecione o servidor e a `get-time` ferramenta e, em seguida, selecione **Chamar
ferramenta**. Inspecione o carimbo de data/hora devolvido e a interface apresentada; o carimbo de data/hora
varia.

## Arquitetura

Este exemplo utiliza um padrão de sandbox com dois iframes para isolar a interface:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Porquê dois iframes?**

- O iframe externo é executado numa origem separada (porta 8081), impedindo o acesso
  direto ao anfitrião.
- O iframe interno recebe HTML através de `srcdoc` e é restringido pelos atributos
  de sandbox.
- As mensagens passam pelo iframe externo, que as valida e retransmite.

A separação de origens e as restrições da sandbox reduzem o acesso ao DOM do anfitrião.
Analise a validação de mensagens, a CSP, os domínios de recursos permitidos, a autorização
e a configuração da implementação antes de confiar em conteúdo de aplicações externas.

## Resolução de problemas

Se o anfitrião não conseguir estabelecer ligação, verifique se o servidor de aplicações está em execução em
`http://127.0.0.1:3001/mcp` e se as portas 8080 e 8081 estão livres.
Se a interface não aparecer, inspecione o resultado da ferramenta e volte a compilar a interface
do servidor de aplicações.

## Verifique a sua compreensão

As restrições de iframe substituem a análise dos controlos de segurança de uma aplicação? Não.
Analise também a validação de mensagens, as permissões e as definições de implementação.

## Resumo

O anfitrião liga-se a um servidor MCP e apresenta o recurso de aplicação associado.

## O que se segue

Regresse à [lição MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->