# Utilizarea avansată a serverului

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Avansat; opțional. **Estimare de planificare:** 60–120 de minute, fără
configurare. **Condiție prealabilă:** Creați și testați un server în
[parcursul de învățare de bază](../README.md#your-learning-path).

**Parcurs opțional:** Din [parcursul de învățare](../README.md#your-learning-path);
apoi reveniți la acesta sau explorați
[elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Ce veți învăța

Comparați înregistrarea de nivel înalt cu handler-ele de nivel scăzut și validați argumentele
instrumentelor folosind Pydantic sau Zod.

Fragmentele de cod de mai jos ilustrează părți individuale ale implementării.
Pentru configurarea completă și exemple executabile, alegeți ghidul pentru
[Python sau TypeScript](./code/README.md).

SDK-ul MCP expune două tipuri diferite de servere: serverul obișnuit și serverul de nivel scăzut. În mod normal, ați folosi serverul obișnuit pentru a-i adăuga funcționalități. În anumite cazuri, însă, este preferabil să vă bazați pe serverul de nivel scăzut, de exemplu pentru:

- O arhitectură mai bună. Este posibil să creați o arhitectură curată atât cu serverul obișnuit, cât și cu unul de nivel scăzut, dar se poate susține că acest lucru este puțin mai ușor cu un server de nivel scăzut.
- Controlul protocolului. Un server de nivel scăzut expune handler-ele tipizate pentru solicitări
  direct. Pentru apelurile de model inițiate de client, folosiți clienții LLM
  [direct-provider](../03-llm-client/README.md), nu soluția depreciată
  Eșantionare. Pentru datele de intrare nesensibile ale utilizatorului, folosiți
  [elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Server obișnuit vs. server de nivel scăzut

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

Ideea este că adăugați explicit fiecare instrument, resursă sau prompt pe care doriți să îl aibă serverul. Nu este nimic greșit în asta.  

### Abordarea cu serverul de nivel scăzut

Cu abordarea de nivel scăzut, gestionați direct metodele protocolului. Pentru
instrumentele din acest exemplu, definiți două handler-e:

- Listarea tuturor instrumentelor. O funcție se ocupă de toate solicitările de listare a instrumentelor.
- Gestionarea apelurilor tuturor instrumentelor. Și aici există o singură funcție care gestionează apelurile către un instrument

Pare că ar putea însemna mai puțină muncă, nu-i așa? Așadar, în loc să înregistrez un instrument, trebuie doar să mă asigur că este listat atunci când le listez pe toate și că este apelat când sosește o solicitare de apelare a unui instrument. 

Să vedem cum arată acum codul:

**Python:** În SDK 2.x (`mcp>=2.3.0,<3`), transmiteți handler-ele asincrone către
`Server` constructor. Fiecare primește un context al solicitării și parametri tipizați
și returnează un obiect rezultat complet. Exercițiul prezintă
[handler-ul de listare](#-3--handle-tool-listing).

Handler-ul [de listare TypeScript](#-3--handle-tool-listing) apare în același
exercițiu.

Aceste handler-e returnează definițiile instrumentelor. Fiecare instrument are un nume și o schemă de
intrare; exercițiul Python include și o descriere. Definițiile pot fi
păstrate într-un dosar separat, de exemplu:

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

Excelent, arhitectura noastră poate avea un aspect destul de curat.

Dar cum rămâne cu apelarea instrumentelor? Se folosește aceeași idee, un singur handler care apelează orice instrument? Da, exact; iată codul pentru asta:

**Python:** Consultați [handler-ul de apelare](#-4--handle-calling-a-tool) din exercițiu.
Acesta selectează instrumentul după nume, îi validează argumentele și returnează rezultatul instrumentului.

Exemplul [TypeScript](#-3--handle-tool-listing) include ambele handler-e: acesta
găsește instrumentul după nume, validează argumentele și îi apelează funcția callback.

## Îmbunătățirea abordării prin validare

Handler-ele instrumentelor trebuie să valideze și argumentele pe care le primesc. În acest exemplu, Python folosește
Pydantic, iar TypeScript folosește Zod. Ideea este să:

- Mutați logica de creare a unei funcționalități (— instrument, resursă sau prompt —) în dosarul său dedicat.
- Adăugați o modalitate de a valida o solicitare primită, de exemplu una prin care se cere apelarea unui instrument.

### Crearea unei funcționalități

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

Handler-ul [de apelare TypeScript](#-3--handle-tool-listing) analizează argumentele primite
cu schema Zod a instrumentului înainte de a-i apela funcția callback. Astfel,
validarea și logica instrumentului sunt separate de handler-ele de solicitări ale serverului.

## Exercițiu: Crearea unui server de nivel scăzut

În acest exercițiu, vom face următoarele:

1. Vom crea un server de nivel scăzut care gestionează listarea și apelarea instrumentelor.
1. Vom implementa o arhitectură pe care o puteți extinde.
1. Vom adăuga validare pentru a ne asigura că apelurile instrumentelor sunt validate corespunzător.

### -1- Crearea unei arhitecturi

Primul lucru de care trebuie să ne ocupăm este o arhitectură care să ne ajute să ne extindem pe măsură ce adăugăm funcționalități. Iată cum arată:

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

Acum am configurat o arhitectură care ne permite să adăugăm cu ușurință instrumente noi într-un dosar tools. Puteți urma acest model și pentru a adăuga subdirectoare pentru resurse și prompturi.

### -2- Crearea unui instrument

Să vedem în continuare cum se creează un instrument. Mai întâi, acesta trebuie creat în subdirectorul său *tool* , după cum urmează:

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

Există și fișierul *schema.py* folosit pentru a defini schema de intrare a instrumentului nostru:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Trebuie, de asemenea, să completăm *__init__.py* pentru a ne asigura că directorul tools este tratat ca modul. În plus, trebuie să expunem modulele din el, după cum urmează:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Putem continua să adăugăm elemente în acest fișier pe măsură ce adăugăm instrumente noi.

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

Aici creăm un dicționar cu următoarele proprietăți:

- name: numele instrumentului.
- rawSchema: schema Zod, folosită pentru a valida solicitările primite de apelare a acestui instrument.
- inputSchema: schema JSON anunțată clienților când listează instrumentele.
- callback: folosită pentru a invoca instrumentul.

Fișierul `schema.ts` definește schema de intrare:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Fișierul `index.ts` adună instrumentele pentru server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Excelent, să trecem acum la gestionarea listării instrumentelor.

### -3- Gestionarea listării instrumentelor

În continuare, pentru a gestiona listarea instrumentelor, trebuie să configurăm un handler pentru solicitări. Iată ce trebuie să adăugăm în fișierul serverului:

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

Aici implementăm funcția `handle_list_tools` și apoi o transmitem serverului ca `on_list_tools=handle_list_tools`. În această funcție, trebuie să generăm o listă de instrumente. Observați că fiecare instrument trebuie să aibă un nume, o descriere și o schemă de intrare (`input_schema` în Python, `inputSchema` în transmisie). `convert_to_json` transformă modelul Pydantic într-o schemă JSON; consultați [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) pentru implementarea sa.   

**TypeScript**

Folosiți `setRequestHandler` cu șirul metodei `"tools/list"` pentru a instala handler-ul de listare:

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

Excelent, acum am rezolvat partea de listare a instrumentelor; să vedem în continuare cum le putem apela.

### -4- Gestionarea apelării unui instrument

Pentru a apela un instrument, trebuie să configurăm un alt handler pentru solicitări, de data aceasta axat pe tratarea unei solicitări care specifică funcționalitatea de apelat și argumentele acesteia.

**Python**

Să implementăm o funcție precum `handle_call_tool` și să o transmitem serverului ca `on_call_tool=handle_call_tool`. În funcția respectivă, trebuie să extragem numele instrumentului și argumentul acestuia și să ne asigurăm că argumentele sunt valide pentru instrumentul în cauză. Putem valida argumentele în această funcție sau ulterior, în instrumentul propriu-zis.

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

- Numele instrumentului și argumentele sale provin din parametrii solicitării, `params.name` iar `params.arguments`.

- instrumentul este apelat cu `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Validarea argumentelor are loc în proprietatea `handler` , care indică o funcție; dacă validarea eșuează, se va genera o excepție. 

Așadar, acum înțelegem pe deplin cum să listăm și să apelăm instrumente folosind un server de nivel scăzut.

Consultați [exemplul complet](./code/README.md) aici

## Temă

Adăugați un instrument în directorul tools și în indexul acestuia. Pentru resurse sau prompturi,
adăugați și handler-ele și înregistrările corespunzătoare.

Folosiți [exemplele complete](./code/README.md) ca punct de plecare.

## Rezumat

În acest capitol, am văzut cum funcționează abordarea cu serverul de nivel scăzut și cum ne poate ajuta să creăm o arhitectură bună, pe care o putem dezvolta în continuare. Am discutat și despre validare și ați văzut cum se folosesc bibliotecile de validare pentru a crea scheme de validare a intrărilor.

## Verificați-vă înțelegerea

De ce să validați argumentele într-un handler de nivel scăzut? Un apelant poate trimite date de intrare nevalide;
handler-ul trebuie să le respingă, nu să presupună că respectă schema anunțată.

## Ce urmează

Reveniți la [parcursul de învățare](../README.md#your-learning-path) sau explorați
[elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->