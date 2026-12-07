# Utilisation avancée du serveur

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** avancé ; facultatif. **Durée estimée :** 60–120 minutes, sans compter
la configuration. **Prérequis :** créer et tester un serveur dans le
[parcours d’apprentissage de base](../README.md#your-learning-path).

**Parcours facultatif :** depuis [le parcours d’apprentissage](../README.md#your-learning-path) ;
puis retournez-y ou découvrez
[l’élicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Ce que vous apprendrez

Comparez l’enregistrement de haut niveau aux gestionnaires de bas niveau et validez les
arguments des outils avec Pydantic ou Zod.

Les fragments de code ci-dessous illustrent certaines parties de l’implémentation.
Pour une configuration complète et des exemples exécutables, choisissez le
[guide Python ou TypeScript](./code/README.md).

Le SDK MCP expose deux types de serveurs différents : votre serveur habituel et le serveur de bas niveau. En général, vous utiliseriez le serveur standard pour lui ajouter des fonctionnalités. Dans certains cas, toutefois, vous voudrez vous appuyer sur le serveur de bas niveau, par exemple pour :

- Une meilleure architecture. Il est possible de créer une architecture épurée avec le serveur standard comme avec un serveur de bas niveau, mais on peut avancer qu’un serveur de bas niveau facilite légèrement les choses.
- Le contrôle du protocole. Un serveur de bas niveau expose directement des gestionnaires de requêtes typés.
  Pour les appels de modèles gérés par le client, utilisez les
  [clients LLM de fournisseur direct](../03-llm-client/README.md), et non l’échantillonnage
  obsolète. Pour les saisies utilisateur non sensibles, utilisez
  [l’élicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Serveur standard ou serveur de bas niveau

Voici à quoi ressemble la création d’un serveur MCP avec le serveur standard

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

L’idée est d’ajouter explicitement chaque outil, ressource ou prompt que vous souhaitez inclure dans le serveur. Rien de mal à cela.  

### Approche avec un serveur de bas niveau

Avec l’approche de bas niveau, vous gérez directement les méthodes du protocole. Pour les
outils de cet exemple, définissez deux gestionnaires :

- Lister tous les outils. Une fonction serait chargée de toutes les demandes de liste des outils.
- Gérer l’appel de tous les outils. Là aussi, une seule fonction gère les appels à un outil.

Cela semble potentiellement demander moins de travail, non ? Donc, au lieu d’enregistrer un outil, je dois simplement m’assurer qu’il est listé lorsque je liste tous les outils et qu’il est appelé lorsqu’une requête d’appel d’outil arrive. 

Voyons à quoi ressemble le code maintenant :

**Python :** Dans la version 2.x du SDK (`mcp>=2.3.0,<3`), transmettez des gestionnaires asynchrones au
constructeur `Server`. Chacun reçoit un contexte de requête et des paramètres typés,
et renvoie un objet de résultat complet. L’exercice présente
[le gestionnaire de liste](#-3--handle-tool-listing).

Le [gestionnaire de liste TypeScript](#-3--handle-tool-listing) figure dans le même
exercice.

Ces gestionnaires renvoient des définitions d’outils. Chaque outil possède un nom et un schéma
d’entrée ; l’exercice Python comprend également une description. Les définitions peuvent
se trouver dans un dossier distinct, par exemple :

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Très bien, notre architecture peut être assez épurée.

Et pour appeler les outils, est-ce le même principe, avec un seul gestionnaire pour appeler n’importe quel outil ? Oui, exactement. Voici le code correspondant :

**Python :** consultez [le gestionnaire d’appel](#-4--handle-calling-a-tool) dans l’exercice.
Il sélectionne l’outil nommé, valide ses arguments et renvoie un résultat d’outil.

L’[exemple TypeScript](#-3--handle-tool-listing) inclut les deux gestionnaires : il
trouve l’outil nommé, valide les arguments et appelle sa fonction de rappel.

## Améliorer l’approche avec la validation

Les gestionnaires d’outils doivent également valider les arguments qu’ils reçoivent. Dans cet exemple, Python utilise
Pydantic et TypeScript utilise Zod. L’idée est de :

- Déplacer la logique de création d’une fonctionnalité (outil, ressource ou prompt) dans son dossier dédié.
- Ajouter un moyen de valider une requête entrante demandant, par exemple, l’appel d’un outil.

### Créer une fonctionnalité

Les fonctionnalités ont différents champs obligatoires. L’[exercice sur les outils](#-2--creating-a-tool)
définit un outil `add` et son schéma d’entrée. Le gestionnaire Python valide ses
arguments avec Pydantic ; le gestionnaire d’appel signale les erreurs de validation au client.


**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

Le [gestionnaire d’appel TypeScript](#-3--handle-tool-listing) analyse les arguments entrants
avec le schéma Zod de l’outil avant d’appeler sa fonction de rappel. Cela
sépare la validation et la logique des outils des gestionnaires de requêtes du serveur.

## Exercice : créer un serveur de bas niveau

Dans cet exercice, nous allons :

1. Créer un serveur de bas niveau qui gère la liste des outils et leur appel.
1. Mettre en œuvre une architecture sur laquelle vous pourrez vous appuyer.
1. Ajouter une validation pour garantir que les appels à vos outils sont correctement validés.

### -1- Créer une architecture

La première chose à faire est de définir une architecture qui nous permettra de passer à l’échelle à mesure que nous ajouterons des fonctionnalités. Voici à quoi elle ressemble :

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Nous avons maintenant mis en place une architecture qui nous permet d’ajouter facilement de nouveaux outils dans un dossier d’outils. N’hésitez pas à suivre cette approche pour ajouter des sous-répertoires pour les ressources et les prompts.

### -2- Créer un outil

Voyons maintenant à quoi ressemble la création d’un outil. Tout d’abord, il faut le créer dans son propre sous-répertoire *tool*, comme ceci :

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

Le dictionnaire `add` contient le nom, la description, le schéma d’entrée et le gestionnaire.

Il y a également *schema.py*, qui sert à définir le schéma d’entrée utilisé par notre outil :

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Nous devons également remplir *__init__.py* pour que le répertoire des outils soit traité comme un module. De plus, nous devons en exposer les modules comme suit :

```python
from .add import add

tools = {
  add["name"] : add
}
```

Nous pourrons continuer à ajouter des éléments à ce fichier à mesure que nous ajouterons des outils.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Nous créons ici un dictionnaire composé de propriétés :

- name, le nom de l’outil.
- rawSchema, le schéma Zod, qui servira à valider les requêtes entrantes d’appel de cet outil.
- inputSchema, le schéma JSON présenté aux clients lorsqu’ils listent les outils.
- callback, qui sert à invoquer l’outil.

Le fichier `schema.ts` définit le schéma d’entrée :

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Le fichier `index.ts` rassemble les outils du serveur :

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Très bien, passons maintenant à la gestion de la liste de nos outils.

### -3- Gérer la liste des outils

Ensuite, pour gérer la liste de nos outils, nous devons configurer un gestionnaire de requêtes. Voici ce que nous devons ajouter à notre fichier serveur :

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Ici, nous implémentons la fonction `handle_list_tools`, puis nous la transmettons au serveur sous la forme `on_list_tools=handle_list_tools`. Dans cette fonction, nous devons produire une liste d’outils. Notez que chaque outil doit avoir un nom, une description et un schéma d’entrée (`input_schema` en Python, `inputSchema` sur le fil). `convert_to_json` convertit le modèle Pydantic en schéma JSON. Consultez [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) pour voir son implémentation.   

**TypeScript**

Utilisez `setRequestHandler` avec la chaîne de méthode `"tools/list"` pour installer le gestionnaire de liste :

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Très bien, nous avons résolu la partie consacrée à la liste des outils. Voyons maintenant comment nous pourrions appeler les outils.

### -4- Gérer l’appel d’un outil

Pour appeler un outil, nous devons configurer un autre gestionnaire de requêtes, cette fois-ci chargé de traiter une requête précisant quelle fonctionnalité appeler et avec quels arguments.

**Python**

Implémentons une fonction comme `handle_call_tool` et transmettons-la au serveur sous la forme `on_call_tool=handle_call_tool`. Dans cette fonction, nous devons extraire le nom de l’outil et ses arguments, puis nous assurer que ces arguments sont valides pour l’outil concerné. Nous pouvons valider les arguments dans cette fonction ou plus en aval, dans l’outil lui-même.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

Voici ce qui se passe :

- Le nom de l’outil et ses arguments proviennent des paramètres de la requête, `params.name` et `params.arguments`.

- L’outil est appelé avec `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. La validation des arguments se fait dans la propriété `handler`, qui pointe vers une fonction. Si la validation échoue, une exception est levée. 

Voilà, nous comprenons maintenant parfaitement comment lister et appeler des outils avec un serveur de bas niveau.

Consultez [l’exemple complet](./code/README.md) ici

## Travail à réaliser

Ajoutez un outil au répertoire des outils et à son index. Pour les ressources ou les prompts,
ajoutez également les gestionnaires et les enregistrements correspondants.

Utilisez les [exemples complets](./code/README.md) comme point de départ.

## Résumé

Dans ce chapitre, nous avons vu comment fonctionne l’approche avec un serveur de bas niveau et comment elle peut nous aider à créer une architecture évolutive. Nous avons également abordé la validation et vous avez appris à utiliser des bibliothèques de validation pour créer des schémas de validation des entrées.

## Vérifiez votre compréhension

Pourquoi valider les arguments dans un gestionnaire de bas niveau ? Un appelant peut envoyer des données invalides ;
le gestionnaire doit les rejeter au lieu de supposer qu’elles correspondent au schéma annoncé.

## Et ensuite

Retournez au [parcours d’apprentissage](../README.md#your-learning-path) ou découvrez
[l’élicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->