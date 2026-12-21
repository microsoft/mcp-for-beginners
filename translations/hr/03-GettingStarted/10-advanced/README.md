# Napredno korištenje poslužitelja

Ova je lekcija namijenjena specifikaciji [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Napredno; neobavezno. **Procjena trajanja:** 60–120 minuta, ne računajući
postavljanje. **Preduvjet:** Izradite i testirajte poslužitelj u
[osnovnom obrazovnom putu](../README.md#your-learning-path).

**Neobavezni put:** Od [obrazovnog puta](../README.md#your-learning-path);
zatim se vratite na njega ili istražite
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Što ćete naučiti

Usporediti registraciju na visokoj razini s rukovateljima niske razine te provjeravati argumente alata
pomoću Pydantica ili Zoda.

Fragmenti koda u nastavku prikazuju pojedine dijelove implementacije.
Za potpuno postavljanje i primjere koji se mogu pokrenuti odaberite vodič za
[Python ili TypeScript](./code/README.md).

U MCP SDK-u izložene su dvije različite vrste poslužitelja: uobičajeni poslužitelj i poslužitelj niske razine. U pravilu biste koristili uobičajeni poslužitelj kako biste mu dodali značajke. No u nekim slučajevima želite se osloniti na poslužitelj niske razine, primjerice zbog sljedećeg:

- Bolja arhitektura. Moguće je osmisliti čistu arhitekturu i s uobičajenim poslužiteljem i s poslužiteljem niske razine, no može se tvrditi da je to s poslužiteljem niske razine nešto lakše.
- Kontrola protokola. Poslužitelj niske razine izravno izlaže rukovatelje tipiziranih zahtjeva
  . Za pozive modela kojima upravlja klijent upotrebljavajte
  [izravne LLM klijente davatelja usluga](../03-llm-client/README.md), a ne zastarjeli
  uzorkovanje. Za unos korisnika koji nije osjetljiv upotrijebite
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Uobičajeni poslužitelj u odnosu na poslužitelj niske razine

Ovako izgleda stvaranje MCP poslužitelja uobičajenim poslužiteljem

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

Poanta je u tome da izričito dodajete svaki alat, resurs ili upit koji želite da poslužitelj ima. U tome nema ničeg lošeg.  

### Pristup s poslužiteljem niske razine

Uz pristup niske razine izravno rukujete metodama protokola. Za
alate u ovom primjeru definirajte dva rukovatelja:

- Popis svih alata. Jedna bi funkcija bila zadužena za sve zahtjeve za popis alata.
- Rukovanje pozivima svih alata. I ovdje postoji samo jedna funkcija koja obrađuje pozive alata

Zvuči kao da bi to moglo zahtijevati manje posla, zar ne? Dakle, umjesto registriranja alata, samo trebam osigurati da se alat nalazi na popisu svih alata i da se pozove kada stigne zahtjev za poziv alata. 

Pogledajmo kako sada izgleda kod:

**Python:** U SDK-u 2.x (`mcp>=2.3.0,<3`)asinkrone rukovatelje proslijedite
`Server` konstruktoru. Svaki prima kontekst zahtjeva i tipizirane parametre
te vraća objekt potpunog rezultata. Vježba prikazuje
[rukovatelja za popis](#-3--handle-tool-listing).

Rukovatelj za popis u [TypeScriptu](#-3--handle-tool-listing) nalazi se u istoj
vježbi.

Ovi rukovatelji vraćaju definicije alata. Svaki alat ima naziv i ulaznu
shemu; vježba za Python uključuje i opis. Definicije se mogu nalaziti
u zasebnoj mapi, primjerice:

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

Odlično, arhitekturu možemo učiniti prilično čistom.

A što je s pozivanjem alata? Vrijedi li ista zamisao, odnosno postoji li jedan rukovatelj za pozivanje bilo kojeg alata? Da, upravo tako. Evo koda za to:

**Python:** Pogledajte [rukovatelja poziva](#-4--handle-calling-a-tool) u vježbi.
Odabire imenovani alat, provjerava njegove argumente i vraća rezultat alata.

Primjer za [TypeScript](#-3--handle-tool-listing) obuhvaća oba rukovatelja: on
pronalazi imenovani alat, provjerava argumente i poziva njegov povratni poziv.

## Poboljšanje pristupa provjerom valjanosti

Rukovatelji alata moraju provjeriti i valjanost primljenih argumenata. U ovom primjeru Python koristi
Pydantic, a TypeScript Zod. Cilj je:

- Premjestiti logiku za stvaranje značajke (alata, resursa ili upita) u njezinu namjensku mapu.
- Dodati način provjere valjanosti dolaznog zahtjeva, primjerice zahtjeva za pozivanje alata.

### Stvaranje značajke

Značajke imaju različita obavezna polja. Vježba za [alat](#-2--creating-a-tool)
definira `add` alat i njegovu ulaznu shemu. Pythonov rukovatelj provjerava valjanost njegovih
argumenata pomoću Pydantica; rukovatelj
poziva prijavljuje klijentu pogrešku provjere valjanosti.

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

Rukovatelj poziva za [TypeScript](#-3--handle-tool-listing) raščlanjuje dolazne
argumente pomoću Zod sheme alata prije pozivanja njegova povratnog poziva. Time se
provjera valjanosti i logika alata odvajaju od rukovatelja zahtjeva poslužitelja.

## Vježba: Stvaranje poslužitelja niske razine

U ovoj ćemo vježbi učiniti sljedeće:

1. Izraditi poslužitelj niske razine koji obrađuje popis alata i pozivanje alata.
1. Implementirati arhitekturu na kojoj možete dalje graditi.
1. Dodati provjeru valjanosti kako bi se osiguralo da su pozivi alata pravilno provjereni.

### -1- Stvaranje arhitekture

Najprije trebamo osmisliti arhitekturu koja će nam omogućiti skaliranje kako budemo dodavali značajke. Evo kako izgleda:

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

Sada smo postavili arhitekturu koja nam omogućuje jednostavno dodavanje novih alata u mapu tools. Slobodno primijenite isti pristup za dodavanje podmapa za resurse i upite.

### -2- Stvaranje alata

Pogledajmo kako izgleda stvaranje alata. Najprije ga treba stvoriti u njegovoj *podmapi alata* na sljedeći način:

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

Rječnik `add` sadrži naziv, opis, ulaznu shemu i rukovatelj.

Postoji i datoteka *schema.py* koja služi za definiranje ulazne sheme našeg alata:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Trebamo popuniti i datoteku *__init__.py* kako bi se osiguralo da se mapa alata tretira kao modul. Osim toga, trebamo izložiti module unutar nje, ovako:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Ovu datoteku možemo nastaviti nadopunjavati dodavanjem novih alata.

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

Ovdje stvaramo rječnik koji se sastoji od sljedećih svojstava:

- name: naziv alata.
- rawSchema: Zod shema koja će se koristiti za provjeru valjanosti dolaznih zahtjeva za pozivanje ovog alata.
- inputSchema: JSON shema koja se prikazuje klijentima prilikom popisa alata.
- callback: služi za pozivanje alata.

Datoteka `schema.ts` definira ulaznu shemu:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Datoteka `index.ts` prikuplja alate za poslužitelj:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Odlično, prijeđimo sada na rukovanje popisom naših alata.

### -3- Rukovanje popisom alata

Zatim, za rukovanje popisom alata trebamo postaviti rukovatelj zahtjeva. Evo što trebamo dodati u datoteku poslužitelja:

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

Ovdje implementiramo funkciju `handle_list_tools` i zatim je prosljeđujemo poslužitelju kao `on_list_tools=handle_list_tools`. U ovoj funkciji trebamo sastaviti popis alata. Imajte na umu da svaki alat mora imati naziv, opis i ulaznu shemu (`input_schema` u Pythonu, `inputSchema` na žici). `convert_to_json` pretvara model Pydantic u JSON shemu; implementaciju potražite u datoteci [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Za instaliranje rukovatelja za popis upotrijebite `setRequestHandler` s nizom metode `"tools/list"` :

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

Odlično, sada smo riješili popis alata. Pogledajmo kako bismo zatim mogli pozivati alate.

### -4- Rukovanje pozivom alata

Za pozivanje alata trebamo postaviti još jedan rukovatelj zahtjeva, ovaj put namijenjen obradi zahtjeva u kojem se navodi koju značajku pozvati i s kojim argumentima.

**Python**

Implementirajmo funkciju poput `handle_call_tool` i proslijedimo je poslužitelju kao `on_call_tool=handle_call_tool`. Unutar te funkcije trebamo izdvojiti naziv alata i njegove argumente te provjeriti jesu li argumenti valjani za dotični alat. Argumente možemo provjeriti u ovoj funkciji ili niže, u samom alatu.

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

Evo što se događa:

- Naziv alata i njegovi argumenti dolaze iz parametara zahtjeva, `params.name` a `params.arguments`.

- alat se poziva pomoću `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Valjanost argumenata provjerava se u svojstvu `handler` , koje upućuje na funkciju; ako provjera ne uspije, doći će do iznimke. 

Eto, sada u potpunosti razumijemo kako se popisuju i pozivaju alati pomoću poslužitelja niske razine.

Cjelovit primjer potražite [ovdje](./code/README.md) .

## Zadatak

Dodajte alat u mapu tools i njezin indeks. Za resurse ili upite
dodajte i odgovarajuće rukovatelje i registracije.

Poslužite se [cjelovitim primjerima](./code/README.md) kao polazištem.

## Sažetak

U ovom smo poglavlju vidjeli kako funkcionira pristup s poslužiteljem niske razine i kako nam može pomoći u stvaranju dobre arhitekture koju možemo dalje razvijati. Razgovarali smo i o provjeri valjanosti te vam pokazali kako raditi s bibliotekama za provjeru valjanosti i stvarati sheme za provjeru valjanosti ulaza.

## Provjerite svoje razumijevanje

Zašto provjeravati valjanost argumenata u rukovatelju niske razine? Pozivatelj može poslati neispravan ulaz;
rukovatelj ga mora odbiti umjesto da pretpostavi kako odgovara oglašenoj shemi.

## Što slijedi

Vratite se na [obrazovni put](../README.md#your-learning-path) ili istražite
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->