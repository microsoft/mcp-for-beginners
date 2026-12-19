# Servidor stdio em TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor MCP local que se comunica por entrada e saída padrão.
O host inicia o servidor como um subprocesso e troca
solicitações e respostas JSON-RPC estruturadas por esses fluxos.

## O que você vai aprender

Descubra e chame ferramentas usando o transporte stdio.

## Pré-requisitos

Use Node.js 26.14.0 LTS e o SDK modular 2.4.0.
Este exemplo acompanha a [lição sobre stdio](../../README.md).

## Configuração e execução

Neste diretório:

```sh
npm ci
npm run build
npm run inspector
```

Selecione a era moderna do protocolo no Inspector. Para uma verificação somente pela CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

A lista de ferramentas inclui `add`, `multiply`, `get_greeting`, e `get_server_info`.
Por exemplo, `add` com `a` definido como `2` e `b` definido como `3` retorna
`2 + 3 = 5`.

Se o registro de pacotes não encontrar o Inspector 2.18.0, use as
[instruções para compilar a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa que usa somente a CLI.

Chame `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, e `get_server_info()`.
`serveStdio(createServer)` cuida da descoberta e dos envelopes modernos de solicitação
(as informações que acompanham cada solicitação). O SDK adiciona campos de transmissão `resultType`
e de cache para descrever a integridade e a reutilização das respostas; os chamadores não
inicializam uma sessão MCP. Os diagnósticos de inicialização são enviados para stderr, nunca para stdout.

`npm start` aguarda entradas JSON-RPC e não abre uma porta HTTP. Um host
normalmente inicia esse processo por conta própria. Use um host compatível com `2026-07-28`
a descoberta e fixe essa versão, em vez de presumir o padrão do SDK.

## Solução de problemas

Se o Inspector não conseguir iniciar o servidor, verifique se `npm ci` e `npm run build`
foram concluídos neste diretório antes de tentar novamente.

## Verifique sua compreensão

O `npm start` abre uma porta HTTP? Não. O servidor aguarda mensagens stdio.

## Resumo

Um host MCP inicia o servidor como um subprocesso e troca mensagens por stdio.

## Próximos passos

Continue com [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->