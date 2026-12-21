# TypeScript-laskinesimerkki

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Mitä opit

Suoritat ja testaat paikallisen laskimen, joka tarjoaa aritmeettisia työkaluja stdio-yhteyden kautta.

## Edellytykset

Tämä laskin käyttää modulaarista SDK:ta 2.4.0 ja nykyaikaista pyyntökohtaista stdio-yhteyttä. Käynnistys
viestit lähetetään stderr-virtaan; stdout on varattu MCP JSON-RPC -viesteille. Käytä
Node.js 26.14.0 LTS:ää.

Tämä valinnainen esimerkki täydentää oppituntia [ensimmäisestä palvelimestasi](../../01-first-server/README.md).
Se tarjoaa aritmeettisia työkaluja paikalliselle MCP-asiakasohjelmalle ilman tekoälypalvelua tai API-avainta.
Stdio tarkoittaa vakiosyötettä ja -tulostetta; palvelin vastaanottaa pyyntöjä
paikalliselta asiakasohjelmalta näiden virtojen kautta.

Laskimen toteutus on tiedostossa [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Asennus

Siirry hakemistoon `03-GettingStarted/samples/typescript`ja suorita:

```bash
npm install
```

## Suoritus

```bash
npm start
```

Palvelin odottaa MCP-viestejä vakiosyötteestä; se ei ole verkkopalvelin.
Pysäytä se painamalla Ctrl+C. Yhteensopivan MCP-isännän on käynnistettävä se aliprosessina.

## Käännä ja testaa

Käännä käynnistämättä pitkäkestoista palvelinta:

```bash
npm run build
```

Suorita paikallinen stdio-savukoe, joka kääntää esimerkin, luettelee kaikki laskimen työkalut ja kutsuu niitä
sekä tarkistaa jakamisen nollalla:

```bash
npm test
```

Testi tarkistaa työkalujen löytämisen, neljä aritmeettista operaatiota ja jakamisen nollalla aiheuttaman
virheen. Jos riippuvuuksia puuttuu, suorita asennusvaihe tässä hakemistossa;
jos käännös epäonnistuu, tarkista, että käytössä on Node.js 26.14.0.

## Testaa ymmärrystäsi

Miksi `npm start` ei avaa verkkosivua? Tämä palvelin odottaa asiakkaalta MCP-viestejä
stdio-yhteyden kautta.

## Yhteenveto

Tämä valinnainen laskin tarjoaa aritmeettisia työkaluja paikalliselle stdio-asiakasohjelmalle.

## Seuraavaksi

Jatka oppitunnilla [ensimmäisestä asiakasohjelmastasi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->