# Serveur MCP avec transport stdio

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Débutant. **Durée estimée :** 45 à 90 minutes, hors configuration.
**Prérequis :** [Votre premier serveur](../01-first-server/README.md).

**Parcours :** [Précédent : VS Code](../04-vscode/README.md) |
[Suivant : Streamable HTTP](../06-http-streaming/README.md).

Utilisez **stdio** lorsqu’un client lance un processus de serveur local. Utilisez
**Streamable HTTP** pour un serveur hébergé séparément, avec authentification
et contrôles de sécurité HTTP. Aucun des deux transports n’est universellement plus sûr
ou plus rapide ; choisissez en fonction de la frontière de déploiement.

Le transport stdio achemine les messages MCP via les flux d’entrée et de sortie standard
du processus enfant. L’ancien transport HTTP+SSE est obsolète ; cela ne
rend pas obsolètes les réponses SSE dans Streamable HTTP actuel.

## Présentation

Cette leçon explique comment créer et utiliser des serveurs MCP avec le transport stdio.

## Objectifs pédagogiques

À la fin de cette leçon, vous serez capable de :

- Créer un serveur MCP avec le transport stdio.
- Déboguer un serveur MCP avec l’Inspector.
- Utiliser un serveur MCP avec Visual Studio Code.
- Choisir stdio pour un processus local géré par un client et HTTP pour un serveur hébergé.


## Transport stdio - Fonctionnement

Le transport stdio est l’un des deux transports standard de la spécification MCP
`2026-07-28`. Voici son fonctionnement :

- **Communication simple** : Le serveur lit les messages JSON-RPC depuis l’entrée standard (`stdin`) et envoie des messages vers la sortie standard (`stdout`).
- **Basé sur les processus** : Le client lance le serveur MCP en tant que sous-processus.
- **Format des messages** : Les messages sont des requêtes, notifications ou réponses JSON-RPC individuelles, délimitées par des retours à la ligne.
- **Journalisation** : Le serveur PEUT écrire des chaînes UTF-8 sur la sortie d’erreur standard (`stderr`) à des fins de journalisation.

### Exigences principales :
- Les messages DOIVENT être délimités par des retours à la ligne et NE DOIVENT PAS contenir de retours à la ligne intégrés
- Le serveur NE DOIT rien écrire dans `stdout` qui ne soit pas un message MCP valide
- Le client NE DOIT rien écrire dans le `stdin` du serveur qui ne soit pas un message MCP valide

### TypeScript

L’[exemple TypeScript](#typescript-stdio-server-example) utilise le point d’entrée de service moderne
au lieu d’une connexion de négociation héritée.

### Python

Le [TP Python](#step-1-create-a-basic-stdio-server) crée un `MCPServer`
(appelé `FastMCP` dans le SDK 1.x), enregistre des outils avec des décorateurs et démarre le
transport stdio avec `server.run(transport="stdio")`.

### .NET

Cet extrait configure le transport ; l’exemple complet ci-dessous
définit également la classe `Tools`.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

Contrairement aux serveurs utilisant l’ancien transport HTTP+SSE, les serveurs stdio :

- N’exigent pas de configuration de serveur web ni de points de terminaison HTTP
- Sont lancés en tant que sous-processus par le client
- Communiquent via les flux stdin/stdout
- Sont plus simples à implémenter et à déboguer

## Exercice : Créer un serveur stdio

Pour créer notre serveur, nous devons garder deux éléments à l’esprit :

- Le client lance le serveur en tant que sous-processus et communique avec lui via stdin/stdout ; aucun serveur web ni point de terminaison HTTP n’est donc nécessaire.
- stdout est réservé aux messages JSON-RPC ; toute journalisation doit donc être envoyée vers stderr.

## TP : Créer un serveur MCP stdio simple

Dans ce TP, créez un serveur stdio local avec des outils qu’un client MCP peut appeler.

### Prérequis

- Python 3.10 ou version ultérieure
- SDK MCP pour Python : `pip install "mcp[cli]>=2.3.0,<3"`
- Compréhension de base de la programmation asynchrone

## Principales différences avec l’approche SSE obsolète

Ici, l’approche obsolète désigne l’ancien transport HTTP+SSE, et non le
format de réponse SSE utilisé par Streamable HTTP.

**Transport stdio (norme actuelle) :**

- Modèle simple de sous-processus : le client lance le serveur en tant que processus enfant
- Communication via stdin/stdout au moyen de messages JSON-RPC
- Aucune configuration de serveur HTTP requise
- Aucun écouteur réseau pour le processus serveur local
- Débogage et développement plus faciles

**Transport HTTP+SSE** (obsolète depuis
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)) :

- Serveur HTTP avec points de terminaison SSE obligatoire
- Configuration plus complexe avec une infrastructure de serveur web
- Considérations de sécurité supplémentaires pour les points de terminaison HTTP
- Désormais remplacé par Streamable HTTP pour les scénarios web

### Créer un serveur avec le transport stdio

Pour créer notre serveur stdio, nous devons :

1. **Importer les bibliothèques requises** - Nous avons besoin des composants du serveur MCP et du transport stdio
2. **Créer une instance de serveur** - Définir le serveur avec ses capacités
3. **Définir des outils** - Ajouter les fonctionnalités que nous voulons exposer
4. **Configurer le transport** - Configurer la communication stdio
5. **Exécuter le serveur** - Démarrer le serveur et traiter les messages

Construisons-le étape par étape :

### Étape 1 : Créer un serveur stdio de base

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Étape 2 : Ajouter d’autres outils

Ajoutez ces fonctions à `server.py` avant le bloc `if __name__ == "__main__"`
. Sinon, le serveur démarrera avant leur enregistrement.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Étape 3 : Exécuter le serveur

Enregistrez le code sous `server.py` et exécutez-le depuis la ligne de commande :

```bash
python server.py
```

Le serveur démarrera et attendra une entrée depuis stdin. Il communique au moyen de messages JSON-RPC via le transport stdio.

### Étape 4 : Tester avec l’Inspector

Vous pouvez tester votre serveur avec MCP Inspector :

1. Démarrez Inspector : `npx @modelcontextprotocol/inspector@2.17.0 python server.py`
2. Sélectionnez l’ère de protocole **moderne** et connectez-vous à votre serveur
3. Testez les outils que vous avez créés

## Déboguer votre serveur stdio

### Utiliser MCP Inspector

MCP Inspector est un outil précieux pour déboguer et tester des serveurs MCP. Voici comment l’utiliser avec votre serveur stdio :

1. **Exécutez Inspector** :
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0 python server.py
   ```

2. **Sélectionnez le mode de protocole moderne et connectez-vous**, puis testez votre serveur :
   - Consultez les capacités du serveur
   - Testez les outils avec différents paramètres
   - Surveillez les messages JSON-RPC
   - Déboguez les problèmes de connexion

Si votre registre npm ne fournit pas Inspector 2.17.0, consultez
[l’alternative de compilation depuis les sources de la CLI](../13-mcp-inspector/README.md#installation).

### Utiliser VS Code

Inspector lance son propre processus serveur. Un lancement de débogage distinct dans VS Code
démarre un autre processus ; ses points d’arrêt ne s’appliqueront donc pas au serveur
d’Inspector. Utilisez les journaux stderr ou attachez un débogueur au processus lancé par le
client.

### Conseils de débogage courants

- Utilisez `stderr` pour la journalisation - n’écrivez jamais dans `stdout`, car il est réservé aux messages MCP
- Veillez à ce que tous les messages JSON-RPC soient délimités par des retours à la ligne
- Testez d’abord avec des outils simples avant d’ajouter des fonctionnalités complexes
- Utilisez Inspector pour vérifier le format des messages

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Connecter votre serveur stdio à Claude Desktop

Une fois votre serveur MCP stdio créé, vous pouvez le connecter à Claude Desktop
en tant qu’hôte distinct, si son client MCP prend en charge la version de protocole du serveur.
Pour VS Code avec Copilot, suivez plutôt la
[leçon VS Code](../04-vscode/README.md).

### Configuration

1. **Ajoutez une entrée de serveur MCP** à `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) ou `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Créez le fichier s’il n’existe pas et préservez les entrées existantes.
   Remplacez le chemin d’exemple par le chemin absolu vers votre serveur :

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Définissez `command` sur l’exécutable Python de l’environnement dans lequel vous avez
   installé les dépendances du serveur. Dans les chemins Windows, échappez les barres obliques inverses
   sous la forme `\\` dans JSON.

2. **Redémarrez Claude** : Fermez puis rouvrez Claude pour charger la nouvelle configuration du serveur.

3. **Testez la connexion** : Démarrez une conversation avec Claude et essayez d’utiliser les outils de votre serveur :
   - « Peux-tu me saluer avec l’outil de salutation ? »
   - « Calcule la somme de 15 et 27 »
   - « Quelles sont les informations du serveur ? »

### Exemple de serveur stdio TypeScript

La [solution TypeScript](solution/typescript/README.md) du dépôt implémente ces quatre outils. Voici son point d’entrée complet :

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Exemple de serveur stdio .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Résumé

Dans cette leçon mise à jour, vous avez appris à :

- Créer des serveurs MCP locaux avec le **transport stdio** actuel
- Distinguer l’ancien transport HTTP+SSE de stdio et de Streamable HTTP
- Créer des outils pouvant être appelés par des clients MCP
- Déboguer votre serveur avec MCP Inspector
- Intégrer votre serveur stdio à VS Code et Claude

Stdio évite d’ouvrir un écouteur HTTP pour un processus enfant local. Il ne
remplace ni l’autorisation, ni la conception sûre des outils, ni le transport HTTP moderne pour
les déploiements à distance.


## Exercice : Tester votre serveur stdio

Maintenant que vous avez créé votre serveur stdio, testons-le pour vérifier qu’il fonctionne correctement.

### Prérequis

1. Node.js et npm doivent être disponibles pour Inspector 2.17.0.
2. Enregistrez le code de votre serveur sous `server.py`.

### Tester avec Inspector

1. **Démarrez Inspector avec votre serveur** :
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0 python server.py
   ```

2. **Ouvrez l’interface web**, sélectionnez le mode de protocole moderne et connectez-vous.

3. **Testez les outils** : 
   - Essayez l’outil `get_greeting` avec différents noms
   - Testez l’outil `calculate_sum` avec différents nombres
   - Appelez l’outil `get_server_info` pour consulter les métadonnées du serveur

4. **Surveillez la communication** : Inspector affiche les messages JSON-RPC échangés entre le client et le serveur.

### Ce que vous devriez voir

Lorsque votre serveur démarre correctement, vous devriez voir :
- Les capacités du serveur répertoriées dans Inspector
- Les outils disponibles pour les tests
- Des échanges de messages JSON-RPC réussis
- Les réponses des outils affichées dans l’interface

### Problèmes courants et solutions

**Le serveur ne démarre pas :**
- Vérifiez que toutes les dépendances sont installées : `pip install "mcp[cli]>=2.3.0,<3"`
- Vérifiez la syntaxe et l’indentation Python
- Recherchez les messages d’erreur dans la console

**Les outils n’apparaissent pas :**
- Vérifiez que les décorateurs `@server.tool()` sont présents
- Vérifiez que les fonctions des outils sont définies avant `main()`
- Vérifiez que le serveur est correctement configuré

**Problèmes de connexion :**
- Assurez-vous que le serveur utilise correctement le transport stdio
- Vérifiez qu’aucun autre processus n’interfère
- Vérifiez la syntaxe de la commande Inspector

## Devoir

Ajoutez un outil local à votre serveur et testez-le avec plusieurs entrées. Si vous
choisissez d’appeler une API externe, évitez d’envoyer des données sensibles et considérez sa
réponse comme non fiable.
## Solution

[Solution](./solution/README.md) Voici une solution possible avec du code fonctionnel.

## Points essentiels à retenir

Voici les principaux points à retenir de ce chapitre :

- Le transport stdio est le mécanisme recommandé pour les serveurs MCP locaux.
- Le transport stdio permet une communication fluide entre les serveurs MCP et les clients au moyen des flux d’entrée et de sortie standard.
- Vous pouvez utiliser Inspector et Visual Studio Code pour utiliser directement les serveurs stdio, ce qui simplifie le débogage et l’intégration.

## Vérifiez votre compréhension

Où un serveur stdio doit-il écrire ses journaux de diagnostic ? Utilisez stderr ; stdout transporte
les messages MCP vers le client.

## Exemples 

- [Calculatrice Java](../samples/java/calculator/README.md)
- [Calculatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculatrice JavaScript](../samples/javascript/README.md)
- [Calculatrice TypeScript](../samples/typescript/README.md)
- [Calculatrice Python](../../../../03-GettingStarted/samples/python) 

## Et ensuite

Maintenant que vous savez créer des serveurs MCP avec le transport stdio, vous pouvez découvrir des sujets plus avancés :

- **Suivant** : [Diffusion HTTP avec MCP (Streamable HTTP)](../06-http-streaming/README.md) - Découvrez l’autre mécanisme de transport pris en charge pour les serveurs distants
- **Avancé** : [Bonnes pratiques de sécurité MCP](../../02-Security/README.md) - Mettez en œuvre la sécurité dans vos serveurs MCP
- **Production** : [Stratégies de déploiement](../09-deployment/README.md) - Déployez vos serveurs en production

## Ressources supplémentaires

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Spécification actuelle
- [Documentation du SDK MCP](https://github.com/modelcontextprotocol) - Références du SDK pour tous les langages
- [Exemples de la communauté](../../06-CommunityContributions/README.md) - Autres exemples de serveurs proposés par la communauté

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->