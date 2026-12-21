# Exemplo de calculadora em TypeScript

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## O que você vai aprender

Executar e testar uma calculadora local que disponibiliza ferramentas aritméticas por stdio.

## Pré-requisitos

Esta calculadora usa o SDK modular 2.4.0 e stdio moderno por solicitação. As mensagens de inicialização
são enviadas para stderr; stdout é reservado para mensagens MCP JSON-RPC. Use
Node.js 26.14.0 LTS.

Este exemplo opcional acompanha [seu primeiro servidor](../../01-first-server/README.md).
Ele disponibiliza ferramentas aritméticas para um cliente MCP local, sem serviço de IA ou chave de API.
Stdio significa entrada e saída padrão; o servidor recebe solicitações de um
cliente local por esses fluxos.

Veja a implementação da calculadora em [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Instalar

A partir de `03-GettingStarted/samples/typescript`, execute:

```bash
npm install
```

## Executar

```bash
npm start
```

O servidor aguarda mensagens MCP na entrada padrão; ele não é um servidor web.
Pressione Ctrl+C para interrompê-lo. Um host MCP compatível precisa iniciá-lo como subprocesso.

## Compilar e testar

Compile sem iniciar um servidor de longa duração:

```bash
npm run build
```

Execute o teste rápido local via stdio, que compila o exemplo, lista e chama todas as
ferramentas da calculadora e verifica a divisão por zero:

```bash
npm test
```

O teste verifica a descoberta, as quatro operações aritméticas e um erro de
divisão por zero. Se faltarem dependências, execute a etapa de instalação neste diretório;
se a compilação falhar, verifique se Node.js 26.14.0 está selecionado.

## Verifique o que você aprendeu

Por que `npm start` não abre uma página da web? Este servidor aguarda mensagens MCP
via stdio de um cliente.

## Resumo

Esta calculadora opcional disponibiliza ferramentas aritméticas para um cliente local via stdio.

## Próximos passos

Continue com [seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->