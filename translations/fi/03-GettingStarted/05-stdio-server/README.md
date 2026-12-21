# MCP-palvelin stdio-siirrolla

Tämä oppitunti perustuu versioon [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija. **Arvioitu kesto:** 45–90 minuuttia ilman asennusta.
**Edellytys:** [Ensimmäinen palvelimesi](../01-first-server/README.md).

**Oppimispolku:** [Edellinen: VS Code](../04-vscode/README.md) |
[Seuraava: Streamable HTTP](../06-http-streaming/README.md).

Käytä **stdio-siirtoa** kun asiakas käynnistää paikallisen palvelinprosessin. Käytä
**Streamable HTTP:tä** erikseen isännöidylle palvelimelle, jossa käytetään todennusta
ja HTTP-suojausmenetelmiä. Kumpikaan siirtotapa ei ole aina toista turvallisempi
tai nopeampi; valitse käyttöönoton rajojen mukaan.

stdio-siirto välittää MCP-viestit aliprosessin vakiosyötteen ja
vakiotulosteen kautta. Vanha HTTP+SSE-siirtotapa on vanhentunut; tämä ei
kuitenkaan tee vanhentuneiksi SSE-vastauksia nykyisessä Streamable HTTP:ssä.

## Yleiskatsaus

Tässä oppitunnissa käsitellään MCP-palvelinten rakentamista ja käyttöä stdio-siirtotavalla.

## Oppimistavoitteet

Oppitunnin lopuksi osaat:

- Rakentaa MCP-palvelimen stdio-siirtotavalla.
- Virheenkorjata MCP-palvelimen Inspectorilla.
- Käyttää MCP-palvelinta Visual Studio Codessa.
- Valita stdio-siirron asiakkaan hallinnoimalle paikallisprosessille ja HTTP:n isännöidylle palvelimelle.


## stdio-siirto – toimintaperiaate

stdio-siirto on toinen MCP Specificationin kahdesta vakiomuotoisesta siirtotavasta
`2026-07-28`. Näin se toimii:

- **Yksinkertainen viestintä**: Palvelin lukee JSON-RPC-viestejä vakiosyötteestä (`stdin`) ja lähettää viestejä vakiotulosteeseen (`stdout`).
- **Prosessipohjainen**: Asiakas käynnistää MCP-palvelimen aliprosessina.
- **Viestimuoto**: Viestit ovat yksittäisiä JSON-RPC-pyyntöjä, ilmoituksia tai vastauksia, jotka erotetaan toisistaan rivinvaihdoilla.
- **Lokitus**: Palvelin SAA kirjoittaa UTF-8-merkkijonoja vakiovirtaan (`stderr`) lokitusta varten.

### Keskeiset vaatimukset:
- Viestit ON erotettava toisistaan rivinvaihdoilla, eivätkä ne SAA sisältää upotettuja rivinvaihtoja
- Palvelin EI SAA kirjoittaa mitään sellaista kohteeseen `stdout` joka ei ole kelvollinen MCP-viesti
- Asiakas EI SAA kirjoittaa palvelimen kohteeseen `stdin` mitään sellaista, joka ei ole kelvollinen MCP-viesti

### TypeScript

Tässä [TypeScript-esimerkissä](#typescript-stdio-server-example) käytetään nykyaikaista
palvelimen käynnistystapaa vanhan kättely-yhteyden sijaan.

### Python

Tässä [Python-harjoituksessa](#step-1-create-a-basic-stdio-server) luodaan `MCPServer`
(nimeltään `FastMCP` SDK:n 1.x-versiossa), rekisteröidään työkalut dekoraattoreilla ja käynnistetään
stdio-siirto käyttäen `server.run(transport="stdio")`.

### .NET

Tämä osa määrittää siirtotavan; alla oleva täydellinen esimerkki myös
määrittelee `Tools` luokan.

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

Toisin kuin vanhaa HTTP+SSE-siirtotapaa käyttävät palvelimet, stdio-palvelimet:

- Eivät vaadi verkkopalvelimen asetuksia tai HTTP-päätepisteitä
- Asiakas käynnistää ne aliprosesseina
- Viestivät stdin- ja/stdout-virtojen kautta
- Ovat yksinkertaisempia toteuttaa ja virheenkorjata

## Harjoitus: stdio-palvelimen luominen

Palvelimen luomisessa on pidettävä mielessä kaksi asiaa:

- Asiakas käynnistää palvelimen aliprosessina ja viestii sen kanssa stdin- ja/stdout-virtojen kautta, joten verkkopalvelinta tai HTTP-päätepisteitä ei tarvita.
- stdout on varattu JSON-RPC-viesteille, joten kaikki lokitus on tehtävä stderr-virtaan.

## Harjoitus: yksinkertaisen MCP stdio -palvelimen luominen

Tässä harjoituksessa luodaan paikallinen stdio-palvelin työkaluineen, joita MCP-asiakas voi kutsua.

### Edellytykset

- Python 3.10 tai uudempi
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Async-ohjelmoinnin perusteiden tuntemus

## Keskeiset erot vanhentuneeseen SSE-lähestymistapaan

Tässä vanhentuneella lähestymistavalla tarkoitetaan vanhaa HTTP+SSE-siirtotapaa, ei
Streamable HTTP:n käyttämää SSE-vastausmuotoa.

**stdio-siirto (Nykyinen standardi):**

- Yksinkertainen aliprosessimalli – asiakas käynnistää palvelimen aliprosessina
- Viestintä stdin- ja/stdout-virtojen kautta JSON-RPC-viesteillä
- Ei vaadi HTTP-palvelimen määritystä
- Paikallinen palvelinprosessi ei tarvitse verkkokuuntelijaa
- Helpompi virheenkorjaus ja kehitys

**HTTP+SSE-siirto** (vanhentunut versiosta
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Vaatii HTTP-palvelimen ja SSE-päätepisteet
- Monimutkaisempi asennus verkkopalvelininfrastruktuureineen
- HTTP-päätepisteisiin liittyviä lisäturvallisuusnäkökohtia
- Korvattu nyt Streamable HTTP:llä verkkopohjaisissa käyttötapauksissa

### Palvelimen luominen stdio-siirtotavalla

stdio-palvelimen luomiseksi meidän on:

1. **Tuotava tarvittavat kirjastot** – Tarvitsemme MCP-palvelinkomponentit ja stdio-siirtotavan
2. **Luotava palvelininstanssi** – Määritettävä palvelin ominaisuuksineen
3. **Määritettävä työkalut** – Lisättävä käyttöön tarjottavat toiminnot
4. **Määritettävä siirtotapa** – Määritettävä stdio-viestintä
5. **Käynnistettävä palvelin** – Käynnistettävä palvelin ja käsiteltävä viestit

Rakennetaan tämä vaihe vaiheelta:

### Vaihe 1: Luo yksinkertainen stdio-palvelin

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

### Vaihe 2: Lisää työkaluja

Lisää nämä funktiot tiedostoon `server.py` ennen `if __name__ == "__main__"`
lohkoa. Muuten palvelin käynnistyy ennen niiden rekisteröintiä.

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

### Vaihe 3: Palvelimen käynnistäminen

Tallenna koodi nimellä `server.py` ja suorita se komentoriviltä:

```bash
python server.py
```

Palvelin käynnistyy ja odottaa syötettä stdin-virrasta. Se viestii JSON-RPC-viesteillä stdio-siirtotavan kautta.

### Vaihe 4: Testaus Inspectorilla

Voit testata palvelintasi MCP Inspectorilla:

1. Käynnistä Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Valitse **nykyaikainen** protokollakausi ja muodosta yhteys palvelimeesi
3. Testaa luomiasi työkaluja

## stdio-palvelimen virheenkorjaus

### MCP Inspectorin käyttäminen

MCP Inspector on hyödyllinen työkalu MCP-palvelinten virheenkorjaukseen ja testaamiseen. Näin käytät sitä stdio-palvelimesi kanssa:

1. **Suorita Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Valitse nykyaikainen protokollatila ja muodosta yhteys**, ja testaa sitten palvelintasi:
   - Tarkastele palvelimen ominaisuuksia
   - Testaa työkaluja eri parametreilla
   - Seuraa JSON-RPC-viestejä
   - Virheenkorjaa yhteysongelmat

Jos npm-rekisteristäsi ei löydy Inspector 2.18.0:aa, katso
[vaihtoehtoinen tapa rakentaa lähdekoodista CLI:tä varten](../13-mcp-inspector/README.md#installation).

### VS Coden käyttäminen

Inspector käynnistää oman palvelinprosessinsa. VS Coden erillinen virheenkorjauskäynnistys
käynnistää eri prosessin, joten sen keskeytyskohdat eivät seuraa Inspectorin
palvelinta. Käytä stderr-lokeja tai liitä virheenkorjain
asiakkaan käynnistämään prosessiin.

### Yleisiä virheenkorjausvinkkejä

- Käytä lokitukseen `stderr` – älä koskaan kirjoita kohteeseen `stdout` , sillä se on varattu MCP-viesteille
- Varmista, että kaikki JSON-RPC-viestit erotetaan toisistaan rivinvaihdoilla
- Testaa ensin yksinkertaisilla työkaluilla ennen monimutkaisten toimintojen lisäämistä
- Tarkista viestimuodot Inspectorilla

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Yhdistä stdio-palvelimesi Claude Desktopiin

Kun olet rakentanut MCP stdio -palvelimesi, voit yhdistää sen Claude Desktopiin
erillisenä isäntänä, jos sen MCP-asiakas tukee palvelimen protokollaversiota.
Jos käytät VS Codea Copilotin kanssa, noudata
[VS Code -oppitunnin](../04-vscode/README.md) ohjeita.

### Määritys

1. **Lisää MCP-palvelinmerkintä** tiedostoon `%APPDATA%\Claude\claude_desktop_config.json`
   (Windowsissa) tai `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Macissa). Luo tiedosto, jos sitä ei ole, ja säilytä olemassa olevat merkinnät.
   Korvaa esimerkkipolku palvelimesi absoluuttisella polulla:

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

   Aseta `command` Python-suoritettavan tiedoston poluksi siinä ympäristössä, johon
   asensit palvelimen riippuvuudet. Escapeta Windows-polkujen kenoviivat
   muotoon `\\` JSONissa.

2. **Käynnistä Claude uudelleen**: Sulje Claude ja avaa se uudelleen, jotta uusi palvelinmääritys latautuu.

3. **Testaa yhteys**: Aloita keskustelu Clauden kanssa ja kokeile palvelimesi työkaluja:
   - "Voitko tervehtiä minua tervehdystyökalulla?"
   - "Laske lukujen 15 ja 27 summa"
   - "Mitä palvelimen tietoja saat näkyviin?"

### TypeScript stdio -palvelinesimerkki

Tarkistettu [TypeScript-ratkaisu](solution/typescript/README.md) toteuttaa nämä neljä työkalua. Sen täydellinen käynnistyspiste on:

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

### .NET stdio -palvelinesimerkki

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

## Yhteenveto

Tässä päivitetyssä oppitunnissa opit:

- Rakentamaan paikallisia MCP-palvelimia nykyistä **stdio-siirtotapaa käyttäen**
- Erottamaan vanhentuneen HTTP+SSE-siirtotavan stdio- ja Streamable HTTP -siirtotavoista
- Luomaan työkaluja, joita MCP-asiakkaat voivat kutsua
- Virheenkorjaamaan palvelimesi MCP Inspectorilla
- Integroimaan stdio-palvelimesi VS Codeen ja Claudeen

stdio välttää paikallisen aliprosessin HTTP-kuuntelijan avaamisen. Se ei
korvaa valtuutusta, turvallista työkalusuunnittelua tai etäkäyttöönottojen
nykyaikaista HTTP-siirtotapaa.


## Harjoitus: stdio-palvelimen testaaminen

Nyt kun olet rakentanut stdio-palvelimesi, testataan, että se toimii oikein.

### Edellytykset

1. Node.js:n ja npm:n on oltava käytettävissä Inspector 2.18.0:aa varten.
2. Tallenna palvelimesi koodi nimellä `server.py`.

### Testaus Inspectorilla

1. **Käynnistä Inspector palvelimesi kanssa**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Avaa verkkokäyttöliittymä**, valitse nykyaikainen protokollatila ja muodosta yhteys.

3. **Testaa työkaluja**: 
   - Kokeile `get_greeting` työkalua eri nimillä
   - Testaa `calculate_sum` työkalua erilaisilla luvuilla
   - Kutsu `get_server_info` työkalua nähdäksesi palvelimen metatiedot

4. **Seuraa viestintää**: Inspector näyttää asiakkaan ja palvelimen välillä vaihdettavat JSON-RPC-viestit.

### Mitä pitäisi näkyä

Kun palvelin käynnistyy oikein, pitäisi näkyä:
- Palvelimen ominaisuudet Inspectorissa
- Testattavissa olevat työkalut
- Onnistuneet JSON-RPC-viestien vaihdot
- Käyttöliittymässä näkyvät työkalujen vastaukset

### Yleisiä ongelmia ja ratkaisuja

**Palvelin ei käynnisty:**
- Tarkista, että kaikki riippuvuudet on asennettu: `pip install "mcp[cli]>=2.3.0,<3"`
- Varmista Python-syntaksi ja sisennys
- Etsi virheilmoituksia konsolista

**Työkalut eivät näy:**
- Varmista, että `@server.tool()` dekoraattorit ovat mukana
- Tarkista, että työkalufunktiot määritellään ennen `main()`
- Varmista, että palvelin on määritetty oikein

**Yhteysongelmat:**
- Varmista, että palvelin käyttää stdio-siirtotapaa oikein
- Tarkista, etteivät muut prosessit häiritse toimintaa
- Varmista Inspector-komennon syntaksi

## Tehtävä

Lisää palvelimeesi paikallinen työkalu ja testaa sitä useilla syötteillä. Jos
päätät kutsua ulkoista API:a, vältä arkaluonteisten tietojen lähettämistä ja käsittele sen
vastausta epäluotettavana.
## Ratkaisu

[Ratkaisu](./solution/README.md) Tässä on yksi mahdollinen ratkaisu toimivalla koodilla.

## Keskeiset opit

Tämän luvun keskeiset opit ovat seuraavat:

- stdio-siirto on suositeltu tapa toteuttaa paikallisia MCP-palvelimia.
- stdio-siirto mahdollistaa MCP-palvelinten ja asiakkaiden saumattoman viestinnän vakiosyöte- ja vakiotulostevirtojen avulla.
- Voit käyttää sekä Inspectoria että Visual Studio Codea stdio-palvelinten suoraan käyttämiseen, mikä tekee virheenkorjauksesta ja integroinnista helppoa.

## Testaa ymmärrystäsi

Mihin stdio-palvelimen tulee kirjoittaa diagnostiikkalokit? Käytä stderr-virtaa; stdout kuljettaa
MCP-viestit asiakkaalle.

## Esimerkit 

- [Java-laskin](../samples/java/calculator/README.md)
- [.NET-laskin](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-laskin](../samples/javascript/README.md)
- [TypeScript-laskin](../samples/typescript/README.md)
- [Python-laskin](../../../../03-GettingStarted/samples/python) 

## Mitä seuraavaksi

Nyt kun olet oppinut rakentamaan MCP-palvelimia stdio-siirtotavalla, voit tutustua edistyneempiin aiheisiin:

- **Seuraava**: [HTTP-suoratoisto MCP:llä (Streamable HTTP)](../06-http-streaming/README.md) – Tutustu toiseen tuettuun etäpalvelinten siirtotapaan
- **Edistynyt**: [MCP:n tietoturvan parhaat käytännöt](../../02-Security/README.md) – Toteuta MCP-palvelinten tietoturva
- **Tuotantokäyttö**: [Käyttöönoton strategiat](../09-deployment/README.md) – Ota palvelimesi käyttöön tuotantokäyttöä varten

## Lisäresurssit

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Nykyinen määritys
- [MCP SDK:n dokumentaatio](https://github.com/modelcontextprotocol) – SDK-viitteet kaikille kielille
- [Yhteisön esimerkit](../../06-CommunityContributions/README.md) – Lisää yhteisön palvelinesimerkkejä

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->