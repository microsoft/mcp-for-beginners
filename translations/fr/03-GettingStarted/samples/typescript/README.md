# Exemple de calculatrice TypeScript

Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ce que vous allez apprendre

Exécuter et tester une calculatrice locale qui expose des outils arithmétiques via stdio.

## Prérequis

Cette calculatrice utilise le SDK modulaire 2.4.0 et stdio moderne par requête. Les messages
de démarrage sont envoyés à stderr ; stdout est réservé aux messages MCP JSON-RPC. Utilisez
Node.js 26.14.0 LTS.

Cet exemple facultatif accompagne [votre premier serveur](../../01-first-server/README.md).
Il expose des outils arithmétiques à un client MCP local, sans service d'IA ni clé API.
Stdio signifie entrée et sortie standard ; le serveur reçoit les requêtes d'un
client local via ces flux.

Voici l'implémentation de la calculatrice dans [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts) :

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

## Installation

Depuis `03-GettingStarted/samples/typescript`, exécutez :

```bash
npm install
```

## Exécution

```bash
npm start
```

Le serveur attend des messages MCP sur l'entrée standard ; ce n'est pas un serveur web.
Appuyez sur Ctrl+C pour l'arrêter. Un hôte MCP compatible doit le lancer comme sous-processus.

## Compilation et test

Compilez sans démarrer un serveur de longue durée :

```bash
npm run build
```

Exécutez le test rapide local stdio, qui compile l'exemple, répertorie et appelle chaque
outil de calculatrice, et vérifie la division par zéro :

```bash
npm test
```

Le test vérifie la découverte, les quatre opérations arithmétiques et une erreur de division par zéro.
Si des dépendances manquent, exécutez l'étape d'installation dans ce répertoire ;
si la compilation échoue, vérifiez que Node.js 26.14.0 est sélectionné.

## Vérifiez votre compréhension

Pourquoi `npm start` n'ouvre-t-il pas une page web ? Ce serveur attend des messages MCP
envoyés via stdio par un client.

## Résumé

Cette calculatrice facultative expose des outils arithmétiques à un client stdio local.

## Étape suivante

Continuez avec [votre premier client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->