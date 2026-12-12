# Utilizarea avansată a serverului

Această lecție are ca obiectiv [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Avansat; opțional. **Estimare de timp:** 60–120 de minute, fără a include
configurarea. **Condiție prealabilă:** Creează și testează un server în
[traseul de învățare de bază](../README.md#your-learning-path).

**Traseu opțional:** Din [traseul de învățare](../README.md#your-learning-path);
apoi revino la acesta sau explorează
[elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Ce vei învăța

Compară înregistrarea de nivel înalt cu handler-ele de nivel scăzut și validează argumentele instrumentelor
folosind Pydantic sau Zod.

Fragmentele de cod de mai jos ilustrează părți individuale ale implementării.
Pentru configurarea completă și exemple executabile, alege ghidul
[pentru Python sau TypeScript](./code/README.md).

În SDK-ul MCP sunt expuse două tipuri diferite de servere: serverul obișnuit și serverul de nivel scăzut. În mod normal, ai folosi serverul obișnuit pentru a-i adăuga funcționalități. În unele cazuri, însă, vrei să te bazezi pe serverul de nivel scăzut, de exemplu pentru:

- O arhitectură mai bună. Este posibil să creezi o arhitectură curată atât cu serverul obișnuit, cât și cu unul de nivel scăzut, dar se poate susține că este puțin mai ușor cu un server de nivel scăzut.
- Controlul protocolului. Un server de nivel scăzut expune handler-e tipizate pentru cereri
  direct. Pentru apelurile de model controlate de client, folosește clienții LLM
  [direct către furnizor](../03-llm-client/README.md), nu pe cei învechiți
  Elicitation. Pentru datele de intrare nesensibile ale utilizatorului, folosește
  [elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Server obișnuit versus server de nivel scăzut

Iată cum arată crearea unui server MCP cu serverul obișnuit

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

Ideea este că adaugi explicit fiecare instrument, resursă sau prompt pe care vrei să-l aibă serverul. Nu este nimic în neregulă cu asta.  

### Abordarea cu un server de nivel scăzut

În abordarea de nivel scăzut, gestionezi direct metodele protocolului. Pentru
instrumentele din acest exemplu, definește două handler-e:

- Listarea tuturor instrumentelor. O funcție ar fi responsabilă de toate solicitările de listare a instrumentelor.
- Gestionarea apelurilor către toate instrumentele. Și aici, o singură funcție gestionează apelurile către un instrument

Pare că ar putea însemna mai puțină muncă, nu-i așa? Așadar, în loc să înregistrez un instrument, trebuie doar să mă asigur că este listat atunci când le listez pe toate și că este apelat când primesc o cerere de apelare a unui instrument. 

Să vedem cum arată acum codul:

**Python:** În SDK 2.x (`mcp>=2.3.0,<3`), transmite handler-e asincrone către
`Server` constructor. Fiecare primește contextul cererii și parametri tipizați
și returnează un obiect rezultat complet. Exercițiul prezintă
[handler-ul de listare](#-3--handle-tool-listing).

Handler-ul de listare pentru [TypeScript](#-3--handle-tool-listing) apare în același
exercițiu.

Aceste handler-e returnează definiții ale instrumentelor. Fiecare instrument are un nume și o schemă de intrare;
exercițiul Python include și o descriere. Definițiile pot
fi păstrate într-un folder separat, de exemplu:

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

Excelent, arhitectura noastră poate fi organizată într-un mod destul de curat.

Dar apelarea instrumentelor? Se aplică aceeași idee, adică un singur handler pentru apelarea oricărui instrument? Da, exact. Iată codul pentru asta:

**Python:** Vezi [handler-ul de apelare](#-4--handle-calling-a-tool) din exercițiu.
Acesta selectează instrumentul numit, îi validează argumentele și returnează rezultatul instrumentului.

Exemplul pentru [TypeScript](#-3--handle-tool-listing) include ambele handler-e: acesta
găsește instrumentul numit, validează argumentele și îi apelează funcția callback.

## Îmbunătățirea abordării prin validare

Handler-ele instrumentelor trebuie, de asemenea, să valideze argumentele primite. În acest exemplu, Python folosește
Pydantic, iar TypeScript folosește Zod. Ideea este să:

- muți logica pentru crearea unei funcționalități — (instrument, resursă sau prompt —) în folderul dedicat acesteia.
- adaugi o modalitate de a valida o cerere primită, de exemplu o cerere de apelare a unui instrument.

### Creează o funcționalitate

Funcționalitățile au câmpuri obligatorii diferite. Exercițiul pentru [instrument](#-2--creating-a-tool)
definește un `add` instrument și schema sa de intrare. Handler-ul Python îi validează
argumentele cu Pydantic; o eroare de validare este raportată clientului de către
handler-ul de apelare.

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

Handler-ul de apelare pentru [TypeScript](#-3--handle-tool-listing) analizează
argumentele primite folosind schema Zod a instrumentului înainte de a-i apela funcția callback. Astfel,
validarea și logica instrumentului sunt separate de handler-ele de cereri ale serverului.

## Exercițiu: Crearea unui server de nivel scăzut

În acest exercițiu, vom face următoarele:

1. Vom crea un server de nivel scăzut care gestionează listarea și apelarea instrumentelor.
1. Vom implementa o arhitectură pe care o poți extinde.
1. Vom adăuga validarea pentru a ne asigura că apelurile instrumentelor sunt validate corect.

### -1- Crearea unei arhitecturi

Primul lucru de care trebuie să ne ocupăm este o arhitectură care ne ajută să ne extindem pe măsură ce adăugăm mai multe funcționalități. Iată cum arată:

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

Acum am configurat o arhitectură care ne permite să adăugăm cu ușurință instrumente noi într-un folder tools. Poți urma acest model pentru a adăuga subdirectoare pentru resurse și prompturi.

### -2- Crearea unui instrument

Să vedem în continuare cum arată crearea unui instrument. Mai întâi, acesta trebuie creat în subdirectorul său *de instrumente* după cum urmează:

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

Dicționarul `add` conține numele, descrierea, schema de intrare și handler-ul.

Există și fișierul *schema.py* care este folosit pentru a defini schema de intrare utilizată de instrumentul nostru:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Trebuie, de asemenea, să completăm fișierul *__init__.py* pentru a ne asigura că directorul tools este tratat ca un modul. În plus, trebuie să expunem modulele din el, după cum urmează:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Putem continua să adăugăm la acest fișier pe măsură ce adăugăm instrumente.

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

Aici creăm un dicționar alcătuit din următoarele proprietăți:

- name, acesta este numele instrumentului.
- rawSchema, aceasta este schema Zod, care va fi folosită pentru a valida cererile primite de apelare a acestui instrument.
- inputSchema, schema JSON anunțată clienților când listează instrumentele.
- callback, folosită pentru a invoca instrumentul.

Fișierul `schema.ts` definește schema de intrare:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Fișierul `index.ts` reunește instrumentele pentru server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Excelent, să continuăm și să gestionăm listarea instrumentelor.

### -3- Gestionarea listării instrumentelor

În continuare, pentru a gestiona listarea instrumentelor, trebuie să configurăm un handler pentru cereri. Iată ce trebuie să adăugăm în fișierul serverului:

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

Aici implementăm funcția `handle_list_tools` și apoi o transmitem serverului ca `on_list_tools=handle_list_tools`. În această funcție, trebuie să generăm o listă de instrumente. Observă că fiecare instrument trebuie să aibă un nume, o descriere și o schemă de intrare (`input_schema` în Python, `inputSchema` în formatul transmis). `convert_to_json` transformă modelul Pydantic într-o schemă JSON; vezi [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) pentru implementarea sa.   

**TypeScript**

Folosește `setRequestHandler` cu șirul de metodă `"tools/list"` pentru a instala handler-ul de listare:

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

Excelent, acum am rezolvat partea de listare a instrumentelor. Să vedem în continuare cum putem apela instrumentele.

### -4- Gestionarea apelării unui instrument

Pentru a apela un instrument, trebuie să configurăm un alt handler pentru cereri, de data aceasta axat pe gestionarea unei cereri care specifică ce funcționalitate trebuie apelată și cu ce argumente.

**Python**

Să implementăm o funcție precum `handle_call_tool` și să o transmitem serverului ca `on_call_tool=handle_call_tool`. În cadrul funcției, trebuie să identificăm numele instrumentului și argumentele acestuia și să ne asigurăm că argumentele sunt valide pentru instrumentul respectiv. Putem valida argumentele în această funcție sau mai jos, în instrumentul propriu-zis.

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

Iată ce se întâmplă:

- Numele instrumentului și argumentele sale provin din parametrii cererii, `params.name` iar `params.arguments`.

- instrumentul este apelat cu `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Validarea argumentelor are loc în proprietatea `handler` care indică o funcție; dacă validarea eșuează, se va declanșa o excepție. 

Așadar, acum înțelegem pe deplin cum să listăm și să apelăm instrumente folosind un server de nivel scăzut.

Vezi [exemplul complet](./code/README.md) aici

## Temă

Adaugă un instrument în directorul tools și în indexul acestuia. Pentru resurse sau prompturi,
adaugă și handler-ele și înregistrările corespunzătoare.

Folosește [exemplele complete](./code/README.md) ca punct de plecare.

## Rezumat

În acest capitol, am văzut cum funcționează abordarea cu server de nivel scăzut și cum ne poate ajuta să creăm o arhitectură bună, pe care o putem extinde în continuare. Am discutat și despre validare, iar tu ai văzut cum să folosești biblioteci de validare pentru a crea scheme de validare a intrărilor.

## Verifică-ți înțelegerea

De ce să validezi argumentele într-un handler de nivel scăzut? Un apelant poate trimite date de intrare nevalide;
handler-ul trebuie să le respingă, nu să presupună că se potrivesc cu schema anunțată.

## Ce urmează

Revino la [traseul de învățare](../README.md#your-learning-path) sau explorează
[elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->