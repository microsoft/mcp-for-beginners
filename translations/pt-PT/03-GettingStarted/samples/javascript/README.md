# Exemplo de calculadora em JavaScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta calculadora utiliza o SDK modular 2.4.0 e stdio moderno por pedido. As mensagens de arranque
são enviadas para stderr; stdout está reservado para mensagens MCP JSON-RPC. Utilize
Node.js 26.14.0 LTS.

Este exemplo opcional acompanha [o seu primeiro servidor](../../01-first-server/README.md).
Expõe ferramentas aritméticas a um cliente MCP local, sem um serviço de IA nem uma chave de API.

## O que vai aprender

Executar e testar uma calculadora local que expõe ferramentas aritméticas através de stdio.

## Pré-requisitos

Consulte a lição sobre o primeiro servidor acima e utilize Node.js 26.14.0 LTS.
Stdio significa entrada e saída padrão; o servidor recebe pedidos de um
cliente local através desses fluxos.

Eis a implementação da calculadora em [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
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

Em `03-GettingStarted/samples/javascript`, execute:

```bash
npm install
```

## Executar

```bash
npm start
```

O servidor aguarda mensagens MCP na entrada padrão; não é um servidor Web.
Prima Ctrl+C para o parar. Um anfitrião MCP compatível tem de o iniciar como subprocesso.

## Testar

Execute o teste rápido local de stdio, que inicia o servidor, lista e chama todas as
ferramentas da calculadora e verifica a divisão por zero:

```bash
npm test
```

O teste verifica a descoberta, as quatro operações aritméticas e um erro de divisão por zero.
Se faltarem dependências, execute a etapa de instalação neste diretório;
se o servidor não iniciar, verifique se Node.js 26.14.0 está selecionado.

## Verifique se compreendeu

Porque é que `npm start` não abre uma página Web? Este servidor aguarda mensagens MCP através de stdio de um cliente.
através de stdio de um cliente.

## Resumo

A calculadora expõe ferramentas aritméticas a um cliente stdio local.

## O que se segue

Continue com [o seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->