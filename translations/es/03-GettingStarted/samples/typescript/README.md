# Ejemplo de calculadora en TypeScript

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Qué aprenderás

Ejecutar y probar una calculadora local que expone herramientas aritméticas mediante stdio.

## Requisitos previos

Esta calculadora usa el SDK modular 2.4.0 y stdio moderno por solicitud. Los mensajes
de inicio van a stderr; stdout está reservado para los mensajes JSON-RPC de MCP. Usa
Node.js 26.14.0 LTS.

Este ejemplo opcional acompaña a [tu primer servidor](../../01-first-server/README.md).
Expone herramientas aritméticas a un cliente MCP local sin un servicio de IA ni una clave de API.
Stdio significa entrada y salida estándar; el servidor recibe solicitudes de un
cliente local a través de esos flujos.

Aquí está la implementación de la calculadora en [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

Desde `03-GettingStarted/samples/typescript`, ejecuta:

```bash
npm install
```

## Ejecutar

```bash
npm start
```

El servidor espera mensajes MCP en la entrada estándar; no es un servidor web.
Pulsa Ctrl+C para detenerlo. Un host MCP compatible debe iniciarlo como subproceso.

## Compilar y probar

Compila sin iniciar un servidor de larga duración:

```bash
npm run build
```

Ejecuta la prueba rápida local de stdio, que compila el ejemplo, enumera y llama a todas las
herramientas de la calculadora, y comprueba la división entre cero:

```bash
npm test
```

La prueba comprueba el descubrimiento, las cuatro operaciones aritméticas y un error de
división entre cero. Si faltan dependencias, ejecuta el paso de instalación en este directorio;
si falla la compilación, comprueba que esté seleccionada la versión 26.14.0 de Node.js.

## Comprueba lo que has aprendido

¿Por qué `npm start` no abre una página web? Este servidor espera mensajes MCP
de un cliente mediante stdio.

## Resumen

Esta calculadora opcional expone herramientas aritméticas a un cliente local de stdio.

## Qué sigue

Continúa con [tu primer cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->