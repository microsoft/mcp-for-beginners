# Executar este exemplo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um cliente que inicia e se comunica com um servidor MCP local.

## O que você vai aprender

Obter um prompt, ler um recurso e chamar uma ferramenta.

## Pré-requisitos

É necessário ter o [Node.js](https://nodejs.org/) 26.14.0 LTS. Use uma versão LTS com suporte.
Este exemplo acompanha a [lição do cliente](../../README.md).
Execute os comandos abaixo neste diretório.

## -1- Instalar as dependências

```bash
npm ci
```

## -2- Compilar o exemplo

```bash
npm run build
```

Isso compila o servidor (`src/index.ts`) e o cliente (`src/client.ts`)
em `build/`.

## -3- Executar o cliente

```sh
npm run client
```

O cliente inicia o servidor por meio da entrada e saída padrão (stdio), então você
não precisa de um terminal separado para o servidor. Ele obtém um prompt (uma mensagem reutilizável),
lista modelos de recursos (padrões para endereços de recursos), lê o
`greeting://hello` recurso, chama a `add` ferramenta e, em seguida, encerra.

Você deverá ver um resultado semelhante a:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

O resultado da ferramenta pode incluir metadados adicionais.

## Solução de problemas

Se o cliente não conseguir encontrar o servidor, execute `npm ci` e `npm run build` neste
diretório primeiro. O cliente inicia `build/index.js` por conta própria.

## Confira sua compreensão

Você precisa de um terminal separado para o servidor? Não. O cliente inicia o servidor stdio.

## Resumo

O cliente inicia um servidor, usa o prompt, o recurso e a ferramenta e, em seguida, o encerra.

## Próximos passos

Continue com a [lição do cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->