# Executar este exemplo

Esta lição visa a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um cliente que inicia e comunica com um servidor MCP local.

## O que vai aprender

Obter uma instrução, ler um recurso e chamar uma ferramenta.

## Pré-requisitos

Precisa de [Node.js](https://nodejs.org/) 26.14.0 LTS. Utilize uma versão LTS suportada.
Este exemplo acompanha a [lição sobre o cliente](../../README.md).
Execute os comandos abaixo a partir deste diretório.

## -1- Instalar as dependências

```bash
npm ci
```

## -2- Compilar o exemplo

```bash
npm run build
```

Isto compila o servidor (`src/index.ts`) e o cliente (`src/client.ts`)
em `build/`.

## -3- Executar o cliente

```sh
npm run client
```

O cliente inicia o servidor através da entrada e saída padrão (entrada e saída padrão), por isso não precisa de
um terminal separado para o servidor. Obtém uma instrução (uma mensagem reutilizável),
lista modelos de recursos (padrões para endereços de recursos), lê o
`greeting://hello` recurso, chama a `add` ferramenta e, em seguida, termina.

Deverá ver um resultado semelhante a:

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

## Resolução de problemas

Se o cliente não conseguir encontrar o servidor, execute `npm ci` e `npm run build` neste
diretório primeiro. O cliente inicia `build/index.js` a si próprio.

## Verifique se compreendeu

Precisa de um terminal separado para o servidor? Não. O cliente inicia o servidor stdio.

## Resumo

O cliente inicia um servidor, utiliza a respetiva instrução, recurso e ferramenta e, em seguida, fecha-o.

## O que se segue

Continue com a [lição sobre o cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->