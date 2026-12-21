# Palvelimen edistynyt käyttö

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Edistynyt; valinnainen. **Arvioitu kesto:** 60–120 minuuttia, pois lukien
asennus. **Edellytys:** Rakenna ja testaa palvelin
[perusoppimispolulla](../README.md#your-learning-path).

**Valinnainen polku:** Siirry [oppimispolulta](../README.md#your-learning-path);
ja palaa sitten tähän tai tutustu
[MRTR:n tietojen pyytämiseen](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Mitä opit

Vertaile korkean tason rekisteröintiä matalan tason käsittelijöihin ja validoi työkalun
argumentit Pydanticin tai Zodin avulla.

Alla olevat koodikatkelmat havainnollistavat toteutuksen yksittäisiä osia.
Katso täydelliset asennusohjeet ja suoritettavat esimerkit valitsemalla
[Python- tai TypeScript-opas](./code/README.md).

MCP SDK:ssa on kahdenlaisia palvelimia: tavallinen palvelin ja matalan tason palvelin. Yleensä käyttäisit tavallista palvelinta ominaisuuksien lisäämiseen. Joissakin tapauksissa haluat kuitenkin käyttää matalan tason palvelinta esimerkiksi seuraavista syistä:

- Parempi arkkitehtuuri. Sekä tavallisella että matalan tason palvelimella voi luoda selkeän arkkitehtuurin, mutta voidaan väittää, että matalan tason palvelimella se on hieman helpompaa.
- Protokollan hallinta. Matalan tason palvelin tuo tyypitetyt pyyntökäsittelijät
  suoraan käyttöön. Asiakkaan omia mallikutsuja varten käytä
  [suoraan palveluntarjoajalle yhteydessä olevia LLM-asiakkaita](../03-llm-client/README.md)– älä vanhentunutta
  Otosvalinta. Käytä ei-arkaluonteiseen käyttäjän syötteeseen
  [MRTR:n tietojen pyytämistä](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tavallinen palvelin ja matalan tason palvelin

Tältä MCP-palvelimen luonti näyttää tavallista palvelinta käytettäessä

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

Oleellista on se, että lisäät erikseen jokaisen työkalun, resurssin tai kehotteen, jonka haluat palvelimelle. Siinä ei ole mitään väärää.  

### Matalan tason palvelimen lähestymistapa

Matalan tason lähestymistavassa käsittelet protokollan metodeja suoraan. Tässä esimerkissä
työkaluille määritellään kaksi käsittelijää:

- Kaikkien työkalujen luettelointi. Yksi funktio vastaa kaikista työkaluja koskevista luettelointipyynnöistä.
- Kaikkien työkalujen kutsuminen. Tässäkin vain yksi funktio käsittelee työkalukutsut.

Kuulostaa siltä, että tämä voisi vähentää työtä, eikö niin? Työkalun rekisteröimisen sijaan minun tarvitsee vain varmistaa, että työkalu näkyy kaikkien työkalujen luettelossa ja että se kutsutaan, kun työkalun kutsumispyyntö saapuu. 

Katsotaanpa, miltä koodi nyt näyttää:

**Python:** SDK:n versiossa 2.x (`mcp>=2.3.0,<3`)välitä asynkroniset käsittelijät
`Server` konstruktorille. Kukin saa pyyntökontekstin ja tyypitetyt parametrit
ja palauttaa täyden tulosolion. Harjoituksessa esitellään
[luettelointikäsittelijä](#-3--handle-tool-listing).

Sama [TypeScriptin luettelointikäsittelijä](#-3--handle-tool-listing) on mukana samassa
harjoituksessa.

Nämä käsittelijät palauttavat työkalumäärittelyt. Jokaisella työkalulla on nimi ja syöte
skeema; Python-harjoituksessa on mukana myös kuvaus. Määrittelyt voi
sijoittaa erilliseen kansioon, esimerkiksi näin:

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

Hienoa, arkkitehtuuristamme saadaan siis melko selkeä.

Entä työkalujen kutsuminen – toimiiko se samalla tavalla eli onko jokaiselle työkalulle yksi kutsukäsittelijä? Kyllä, juuri niin. Tässä on sitä varten koodi:

**Python:** Katso [kutsukäsittelijä](#-4--handle-calling-a-tool) harjoituksesta.
Se valitsee nimetyn työkalun, validoi sen argumentit ja palauttaa työkalun tuloksen.

TypeScript-esimerkki [TypeScript-esimerkki](#-3--handle-tool-listing) sisältää molemmat käsittelijät: se
etsii nimetyn työkalun, validoi argumentit ja kutsuu sen takaisinkutsua.

## Lähestymistavan parantaminen validoinnilla

Työkalukäsittelijöiden on myös validoitava saamansa argumentit. Tässä esimerkissä Python käyttää
Pydanticia ja TypeScript Zodia. Tavoitteena on:

- Siirtää ominaisuuden luomiseen liittyvä logiikka (työkalulle, resurssille tai kehotteelle) sen omaan kansioon.
- Lisätä tapa validoida saapuva pyyntö, jossa pyydetään esimerkiksi työkalun kutsumista.

### Ominaisuuden luominen

Ominaisuuksilla on erilaisia pakollisia kenttiä. Harjoituksen [työkalu](#-2--creating-a-tool)
määrittelee `add` työkalun ja sen syöteskeeman. Python-käsittelijä validoi sen
argumentit Pydanticilla; validointivirhe ilmoitetaan asiakkaalle
kutsukäsittelijässä.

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

TypeScriptin [kutsukäsittelijä](#-3--handle-tool-listing) jäsentää saapuvat
argumentit työkalun Zod-skeeman avulla ennen takaisinkutsun suorittamista. Näin
validointi ja työkalun logiikka erotetaan palvelimen pyyntökäsittelijöistä.

## Harjoitus: Matalan tason palvelimen luominen

Tässä harjoituksessa teemme seuraavaa:

1. Luomme matalan tason palvelimen, joka käsittelee työkalujen luettelointia ja kutsumista.
1. Toteutamme arkkitehtuurin, jota voit laajentaa.
1. Lisäämme validoinnin, jotta työkalukutsut validoidaan asianmukaisesti.

### -1- Arkkitehtuurin luominen

Ensimmäiseksi meidän on suunniteltava arkkitehtuuri, joka skaalautuu, kun lisäämme ominaisuuksia. Tältä se näyttää:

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

Nyt arkkitehtuuri on valmis, ja uusia työkaluja on helppo lisätä tools-kansioon. Voit halutessasi lisätä tämän mallin mukaan alikansiot resursseille ja kehotteille.

### -2- Työkalun luominen

Katsotaan seuraavaksi, miltä työkalun luominen näyttää. Ensin se on luotava omaan *työkalu* alikansioonsa näin:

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

Sanakirja `add` sisältää nimen, kuvauksen, syöteskeeman ja käsittelijän.

Mukana on myös *schema.py* tiedosto, jolla määritellään työkalun käyttämä syöteskeema:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Meidän on myös täydennettävä *__init__.py* niin, että tools-hakemisto tunnistetaan moduuliksi. Lisäksi meidän on tuotava sen sisältämät moduulit saataville näin:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Voimme lisätä tähän tiedostoon rivejä sitä mukaa, kun lisäämme työkaluja.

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

Tässä luomme sanakirjan, joka sisältää seuraavat ominaisuudet:

- name on työkalun nimi.
- rawSchema on Zod-skeema, jolla validoidaan saapuvat tämän työkalun kutsupyynnöt.
- inputSchema on JSON-skeema, joka näytetään asiakkaille heidän luetteloidessaan työkaluja.
- callback-funktiota käytetään työkalun käynnistämiseen.

Tiedosto `schema.ts` määrittelee syöteskeeman:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Tiedosto `index.ts` kerää palvelimen työkalut yhteen:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Hienoa, siirrytään seuraavaksi käsittelemään työkalujen luettelointia.

### -3- Työkalujen luetteloinnin käsittely

Seuraavaksi työkalujen luetteloinnin käsittelyä varten meidän on määritettävä pyyntökäsittelijä. Lisäämme palvelintiedostoon seuraavaa:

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

Tässä toteutamme funktion `handle_list_tools` ja välitämme sen myöhemmin palvelimelle muodossa `on_list_tools=handle_list_tools`. Tässä funktiossa meidän on muodostettava työkalujen luettelo. Huomaa, että jokaisella työkalulla on oltava nimi, kuvaus ja syöteskeema (`input_schema` Pythonissa, `inputSchema` siirrossa). `convert_to_json` muuntaa Pydantic-mallin JSON-skeemaksi; katso toteutus tiedostosta [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Käytä `setRequestHandler` metodin kanssa merkkijonoa `"tools/list"` luettelointikäsittelijän asettamiseen:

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

Hienoa, työkalujen luettelointi on nyt ratkaistu. Katsotaan seuraavaksi, miten työkalujen kutsuminen onnistuu.

### -4- Työkalun kutsumisen käsittely

Työkalun kutsumista varten meidän on määritettävä toinen pyyntökäsittelijä. Tällä kertaa se käsittelee pyyntöä, jossa määritetään kutsuttava ominaisuus ja sille annettavat argumentit.

**Python**

Toteutetaan esimerkiksi funktio `handle_call_tool` ja välitetään se palvelimelle muodossa `on_call_tool=handle_call_tool`. Tässä funktiossa meidän on selvitettävä työkalun nimi ja sen argumentit sekä varmistettava, että argumentit ovat kyseiselle työkalulle kelvollisia. Voimme validoida argumentit tässä funktiossa tai myöhemmin varsinaisessa työkalussa.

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

Tässä tapahtuu seuraavaa:

- Työkalun nimi ja sen argumentit saadaan pyynnön parametreista, `params.name` ja `params.arguments`.

- Työkalu kutsutaan käyttämällä `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Argumentit validoidaan `handler` ominaisuudessa, joka viittaa funktioon. Jos validointi epäonnistuu, se aiheuttaa poikkeuksen. 

Siinä se – nyt ymmärrämme, miten työkalujen luettelointi ja kutsuminen toimii matalan tason palvelimella.

Katso [täysi esimerkki](./code/README.md) täältä

## Tehtävä

Lisää työkalu tools-hakemistoon ja sen index-tiedostoon. Jos lisäät resursseja tai kehotteita,
lisää myös vastaavat käsittelijät ja rekisteröinnit.

Käytä [valmiita esimerkkejä](./code/README.md) lähtökohtana.

## Yhteenveto

Tässä luvussa näimme, miten matalan tason palvelin toimii ja miten se auttaa luomaan selkeän arkkitehtuurin, jota voi kehittää edelleen. Keskustelimme myös validoinnista, ja näit, miten validointikirjastojen avulla luodaan syötteiden validointiin käytettäviä skeemoja.

## Testaa ymmärryksesi

Miksi argumentit pitää validoida matalan tason käsittelijässä? Kutsuja voi lähettää virheellisiä syötteitä;
käsittelijän on hylättävä ne sen sijaan, että se olettaisi niiden vastaavan ilmoitettua skeemaa.

## Seuraavaksi

Palaa [oppimispolulle](../README.md#your-learning-path) tai tutustu
[MRTR:n tietojen pyytämiseen](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->