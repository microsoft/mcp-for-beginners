# Uso avanzato del server

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Avanzato; facoltativo. **Stima della durata:** 60–120 minuti, esclusa la
configurazione. **Prerequisito:** Crea e testa un server nel
[percorso di apprendimento principale](../README.md#your-learning-path).

**Percorso facoltativo:** Dal [percorso di apprendimento](../README.md#your-learning-path);
poi torna al percorso o esplora
[l'elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Cosa imparerai

Confrontare la registrazione di alto livello con i gestori di basso livello e convalidare gli argomenti degli strumenti
usando Pydantic o Zod.

I frammenti di codice qui sotto illustrano singole parti dell'implementazione.
Per una configurazione completa e alcuni esempi eseguibili, scegli la guida
[per Python o TypeScript](./code/README.md).

Nell'SDK MCP sono esposti due tipi diversi di server: il server standard e il server di basso livello. In genere, si usa il server standard per aggiungervi funzionalità. In alcuni casi, però, può essere utile affidarsi al server di basso livello, ad esempio per:

- Un'architettura migliore. È possibile creare un'architettura pulita sia con il server standard sia con quello di basso livello, ma si può sostenere che con un server di basso livello sia leggermente più semplice.
- Controllo del protocollo. Un server di basso livello espone direttamente gestori di richieste tipizzati
  . Per le chiamate ai modelli controllate dal client, usa i client LLM del
  [provider diretto](../03-llm-client/README.md), non quelli deprecati
  Sampling. Per gli input utente non sensibili, usa
  [l'elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Server standard e server di basso livello

Ecco come si crea un server MCP con il server standard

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

Il punto è che aggiungi esplicitamente ogni strumento, risorsa o prompt che vuoi includere nel server. Non c'è nulla di sbagliato in questo.  

### Approccio con server di basso livello

Con l'approccio di basso livello, gestisci direttamente i metodi del protocollo. Per gli
strumenti di questo esempio, definisci due gestori:

- Elencare tutti gli strumenti. Una funzione si occuperebbe di tutte le richieste di elenco degli strumenti.
- Gestire le chiamate a tutti gli strumenti. Anche in questo caso, una sola funzione gestisce le chiamate agli strumenti

Sembra potenzialmente un lavoro minore, no? Invece di registrare uno strumento, devo solo assicurarmi che venga elencato quando elenco tutti gli strumenti e che venga chiamato quando arriva una richiesta per chiamarlo. 

Vediamo come appare ora il codice:

**Python:** Nell'SDK 2.x (`mcp>=2.3.0,<3`), passa i gestori asincroni al
`Server` costruttore. Ognuno riceve un contesto di richiesta e parametri tipizzati
e restituisce un oggetto risultato completo. L'esercizio mostra
[il gestore di elenco](#-3--handle-tool-listing).

Il [gestore di elenco TypeScript](#-3--handle-tool-listing) si trova nello stesso
esercizio.

Questi gestori restituiscono le definizioni degli strumenti. Ogni strumento ha un nome e uno schema di input;
l'esercizio Python include anche una descrizione. Le definizioni possono
trovarsi in una cartella separata, ad esempio:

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

Ottimo, possiamo organizzare l'architettura in modo piuttosto pulito.

E per chiamare gli strumenti? Si usa la stessa idea, cioè un unico gestore per chiamare qualsiasi strumento? Sì, esattamente. Ecco il codice:

**Python:** Vedi [il gestore di chiamata](#-4--handle-calling-a-tool) nell'esercizio.
Seleziona lo strumento indicato, convalida i suoi argomenti e restituisce un risultato dello strumento.

L'esempio [TypeScript](#-3--handle-tool-listing) include entrambi i gestori:
trova lo strumento indicato, convalida gli argomenti e richiama la relativa funzione di callback.

## Migliorare l'approccio con la convalida

Anche i gestori degli strumenti devono convalidare gli argomenti ricevuti. In questo esempio, Python usa
Pydantic e TypeScript usa Zod. L'idea è:

- Spostare la logica per creare una funzionalità: (uno strumento, una risorsa o un prompt) nella relativa cartella dedicata.
- Aggiungere un modo per convalidare le richieste in ingresso, ad esempio quelle che chiedono di chiamare uno strumento.

### Creare una funzionalità

Le funzionalità richiedono campi diversi. L' [esercizio sugli strumenti](#-2--creating-a-tool)
definisce uno `add` strumento e il relativo schema di input. Il gestore Python convalida gli
argomenti con Pydantic; un errore di convalida viene segnalato al client dal
gestore di chiamata.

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

Il [gestore di chiamata TypeScript](#-3--handle-tool-listing) analizza gli
argomenti in ingresso con lo schema Zod dello strumento prima di richiamarne la funzione di callback. In questo modo,
la convalida e la logica dello strumento sono separate dai gestori delle richieste del server.

## Esercizio: creare un server di basso livello

In questo esercizio faremo quanto segue:

1. Creare un server di basso livello che gestisca l'elenco e la chiamata degli strumenti.
1. Implementare un'architettura su cui poter continuare a costruire.
1. Aggiungere la convalida per verificare che le chiamate agli strumenti siano convalidate correttamente.

### -1- Creare un'architettura

Per prima cosa, dobbiamo definire un'architettura che ci permetta di scalare man mano che aggiungiamo funzionalità. Ecco come appare:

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

Ora abbiamo predisposto un'architettura che ci permette di aggiungere facilmente nuovi strumenti in una cartella dedicata. Puoi seguire questo esempio e aggiungere sottodirectory per risorse e prompt.

### -2- Creare uno strumento

Vediamo ora come si crea uno strumento. Per prima cosa, va creato nella relativa sottodirectory *degli strumenti* come segue:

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

Il `add` dizionario contiene il nome, la descrizione, lo schema di input e il gestore.

C'è anche *schema.py* che viene usato per definire lo schema di input del nostro strumento:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Dobbiamo anche compilare *__init__.py* per assicurarci che la directory degli strumenti venga trattata come un modulo. Inoltre, dobbiamo esporre i moduli al suo interno, come segue:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Possiamo continuare ad aggiungere elementi a questo file man mano che aggiungiamo strumenti.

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

Qui creiamo un dizionario composto dalle seguenti proprietà:

- name: il nome dello strumento.
- rawSchema: lo schema Zod, che verrà usato per convalidare le richieste in ingresso per chiamare questo strumento.
- inputSchema: lo schema JSON presentato ai client quando elencano gli strumenti.
- callback: viene usato per richiamare lo strumento.

Il `schema.ts` file definisce lo schema di input:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Il `index.ts` file raccoglie gli strumenti del server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Ottimo, ora passiamo alla gestione dell'elenco degli strumenti.

### -3- Gestire l'elenco degli strumenti

Per gestire l'elenco degli strumenti, dobbiamo configurare un gestore di richieste. Ecco cosa dobbiamo aggiungere al file del server:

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

Qui implementiamo la funzione `handle_list_tools` e in seguito la passiamo al server come `on_list_tools=handle_list_tools`. In questa funzione dobbiamo generare un elenco di strumenti. Nota che ogni strumento deve avere un nome, una descrizione e uno schema di input (`input_schema` in Python, `inputSchema` sul protocollo). `convert_to_json` converte il modello Pydantic in uno schema JSON; vedi [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) per l'implementazione.   

**TypeScript**

Usa `setRequestHandler` con la stringa del metodo `"tools/list"` per installare il gestore dell'elenco:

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

Ottimo, ora abbiamo completato la parte relativa all'elenco degli strumenti. Vediamo come possiamo gestire le chiamate agli strumenti.

### -4- Gestire la chiamata di uno strumento

Per chiamare uno strumento, dobbiamo configurare un altro gestore di richieste, questa volta dedicato alla gestione di una richiesta che specifica quale funzionalità chiamare e con quali argomenti.

**Python**

Implementiamo una funzione come `handle_call_tool` e passiamola al server come `on_call_tool=handle_call_tool`. All'interno della funzione, dobbiamo estrarre il nome dello strumento e i suoi argomenti, quindi assicurarci che siano validi per lo strumento in questione. Possiamo convalidare gli argomenti nella funzione oppure più a valle, nello strumento vero e proprio.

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

Ecco cosa succede:

- Il nome dello strumento e i suoi argomenti provengono dai parametri della richiesta, `params.name` e `params.arguments`.

- Lo strumento viene chiamato con `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. La convalida degli argomenti avviene nella `handler` proprietà che punta a una funzione; se la convalida fallisce, viene sollevata un'eccezione. 

Ecco, ora abbiamo una panoramica completa di come elencare e chiamare gli strumenti con un server di basso livello.

Vedi l' [esempio completo](./code/README.md) qui

## Compito

Aggiungi uno strumento alla directory degli strumenti e al relativo indice. Per le risorse o i prompt,
aggiungi anche i gestori e le registrazioni corrispondenti.

Usa gli [esempi completi](./code/README.md) come punto di partenza.

## Riepilogo

In questo capitolo abbiamo visto come funziona l'approccio con un server di basso livello e come può aiutarci a creare un'architettura solida su cui continuare a lavorare. Abbiamo anche parlato della convalida e hai visto come usare librerie di convalida per creare schemi di convalida degli input.

## Verifica la tua comprensione

Perché convalidare gli argomenti in un gestore di basso livello? Un chiamante può inviare input non validi;
il gestore deve rifiutarli, invece di presumere che corrispondano allo schema dichiarato.

## Prossimi passi

Torna al [percorso di apprendimento](../README.md#your-learning-path) oppure esplora
[l'elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->