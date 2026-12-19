# Servidor stdio TypeScript

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor MCP local que comunica através da entrada e saída padrão.
O anfitrião inicia o servidor como subprocesso e troca mensagens JSON-RPC estruturadas
de pedido e resposta através desses fluxos.

## O que vai aprender

Descobrir e chamar ferramentas utilizando o transporte stdio.

## Pré-requisitos

Utilize Node.js 26.14.0 LTS e o SDK modular 2.4.0.
Este exemplo acompanha a [lição sobre stdio](../../README.md).

## Configurar e executar

Neste diretório:

```sh
npm ci
npm run build
npm run inspector
```

Selecione a era moderna do protocolo no Inspector. Para uma verificação apenas pela CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

A lista de ferramentas inclui `add`, `multiply`, `get_greeting`, e `get_server_info`.
Por exemplo, `add` com `a` definido como `2` e `b` definido como `3` devolve
`2 + 3 = 5`.

Se o registo de pacotes não conseguir encontrar o Inspector 2.18.0, utilize as
[instruções de compilação a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa apenas pela CLI.

Chame `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, e `get_server_info()`.
`serveStdio(createServer)` trata da descoberta e dos envelopes de pedido modernos
(as informações que acompanham cada pedido). O SDK acrescenta campos de protocolo `resultType`
e de cache para descrever a completude e a reutilização das respostas; os chamadores não
inicializam uma sessão MCP. As mensagens de diagnóstico de arranque são enviadas para stderr, nunca para stdout.

`npm start` aguarda a entrada de mensagens JSON-RPC e não abre uma porta HTTP. Um anfitrião
normalmente inicia este processo por si. Utilize um anfitrião que suporte `2026-07-28`
a descoberta e fixe essa versão, em vez de assumir o valor predefinido do SDK.

## Resolução de problemas

Se o Inspector não conseguir iniciar o servidor, verifique se `npm ci` e `npm run build`
foram concluídos neste diretório antes de tentar novamente.

## Verifique se compreendeu

Será que `npm start` abre uma porta HTTP? Não. O servidor aguarda mensagens stdio.

## Resumo

Um anfitrião MCP inicia o servidor como subprocesso e troca mensagens através de stdio.

## O que se segue

Continue com [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->