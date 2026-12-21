# Exemplo de calculadora em JavaScript

Esta lição segue a [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta calculadora usa o SDK modular 2.4.0 e stdio moderno por solicitação. As mensagens de inicialização
vão para stderr; stdout é reservado para mensagens MCP JSON-RPC. Use o
Node.js 26.14.0 LTS.

Este exemplo opcional acompanha [seu primeiro servidor](../../01-first-server/README.md).
Ele disponibiliza ferramentas aritméticas para um cliente MCP local, sem serviço de IA ou chave de API.

## O que você vai aprender

Execute e teste uma calculadora local que disponibiliza ferramentas aritméticas por stdio.

## Pré-requisitos

Consulte a lição sobre o primeiro servidor acima e use o Node.js 26.14.0 LTS.
Stdio significa entrada e saída padrão; o servidor recebe solicitações de um
cliente local por esses fluxos.

Veja a implementação da calculadora em [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

O servidor aguarda mensagens MCP na entrada padrão; ele não é um servidor web.
Pressione Ctrl+C para pará-lo. Um host MCP compatível precisa iniciá-lo como subprocesso.

## Testar

Execute o teste local de verificação rápida via stdio, que inicia o servidor, lista e chama todas as
ferramentas da calculadora e verifica a divisão por zero:

```bash
npm test
```

O teste verifica a descoberta, as quatro operações aritméticas e um erro de divisão por zero.
Se estiverem faltando dependências, execute a etapa de instalação neste diretório;
se o servidor não iniciar, verifique se o Node.js 26.14.0 está selecionado.

## Verifique sua compreensão

Por que não `npm start` abre uma página da web? Este servidor aguarda mensagens MCP
via stdio de um cliente.

## Resumo

A calculadora disponibiliza ferramentas aritméticas para um cliente stdio local.

## Próximos passos

Continue com [seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->