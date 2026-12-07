# Ejemplo de calculadora en JavaScript

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta calculadora utiliza el SDK modular 2.4.0 y el stdio moderno por solicitud. Los mensajes
de inicio se envían a stderr; stdout se reserva para los mensajes JSON-RPC de MCP. Utiliza
Node.js 26.14.0 LTS.

Este ejemplo opcional acompaña a [tu primer servidor](../../01-first-server/README.md).
Expone herramientas aritméticas a un cliente MCP local sin un servicio de IA ni una clave de API.

## Lo que aprenderás

Ejecuta y prueba una calculadora local que expone herramientas aritméticas mediante stdio.

## Requisitos previos

Revisa la lección sobre el primer servidor anterior y utiliza Node.js 26.14.0 LTS.
Stdio significa entrada y salida estándar; el servidor recibe solicitudes de un
cliente local a través de esos flujos.

Aquí está la implementación de la calculadora en [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

Desde `03-GettingStarted/samples/javascript`, ejecuta:

```bash
npm install
```

## Ejecutar

```bash
npm start
```

El servidor espera mensajes MCP en la entrada estándar; no es un servidor web.
Pulsa Ctrl+C para detenerlo. Un host MCP compatible debe iniciarlo como un subproceso.

## Probar

Ejecuta la prueba rápida local de stdio, que inicia el servidor, enumera y llama a todas las
herramientas de la calculadora y comprueba la división por cero:

```bash
npm test
```

La prueba verifica el descubrimiento, las cuatro operaciones aritméticas y un error
de división por cero. Si faltan dependencias, ejecuta el paso de instalación en este directorio;
si el servidor no se inicia, comprueba que esté seleccionada la versión 26.14.0 de Node.js.

## Comprueba lo que has aprendido

¿Por qué `npm start` no abre una página web? Este servidor espera mensajes MCP
de un cliente a través de stdio.

## Resumen

La calculadora expone herramientas aritméticas a un cliente local de stdio.

## Qué sigue

Continúa con [tu primer cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->