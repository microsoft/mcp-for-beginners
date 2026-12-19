# JavaScript-laskinesimerkki

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä laskin käyttää modulaarista SDK-versiota 2.4.0 ja nykyaikaista pyyntökohtaista stdio-viestintää. Käynnistyksen
viestit ohjataan stderr-virtaan; stdout on varattu MCP JSON-RPC -viesteille. Käytä
Node.js 26.14.0 LTS:ää.

Tämä valinnainen esimerkki liittyy oppituntiin [ensimmäinen palvelimesi](../../01-first-server/README.md).
Se tarjoaa aritmeettisia työkaluja paikallisen MCP-asiakkaan käyttöön ilman tekoälypalvelua tai API-avainta.

## Mitä opit

Käynnistämään ja testaamaan paikallisen laskimen, joka tarjoaa aritmeettisia työkaluja stdio-yhteyden kautta.

## Edellytykset

Kertaa yllä oleva ensimmäisen palvelimen oppitunti ja käytä Node.js 26.14.0 LTS:ää.
Stdio tarkoittaa vakiosyötettä ja vakiotulostetta; palvelin vastaanottaa pyyntöjä
paikalliselta asiakkaalta näiden virtojen kautta.

Tässä on laskimen toteutus tiedostossa [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Asenna

Suorita hakemistossa `03-GettingStarted/samples/javascript`:

```bash
npm install
```

## Käynnistä

```bash
npm start
```

Palvelin odottaa MCP-viestejä vakiosyötteessä; se ei ole verkkopalvelin.
Pysäytä se painamalla Ctrl+C. Yhteensopivan MCP-isännän on käynnistettävä se aliprosessina.

## Testaa

Suorita paikallinen stdio-toimintatesti, joka käynnistää palvelimen, luettelee kaikki laskintyökalut ja kutsuu niitä
sekä tarkistaa nollalla jakamisen:

```bash
npm test
```

Testi tarkistaa työkalujen löytymisen, neljä aritmeettista toimintoa ja nollalla jakamisesta aiheutuvan
virheen. Jos riippuvuuksia puuttuu, suorita asennusvaihe tässä hakemistossa;
jos palvelin ei käynnisty, tarkista, että käytössä on Node.js 26.14.0.

## Testaa ymmärrystäsi

Miksi `npm start` ei avaa verkkosivua? Tämä palvelin odottaa MCP-viestejä
asiakkaalta stdio-yhteyden kautta.

## Yhteenveto

Laskin tarjoaa aritmeettisia työkaluja paikalliselle stdio-asiakkaalle.

## Seuraavaksi

Jatka oppitunnilla [ensimmäinen asiakkaasi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->