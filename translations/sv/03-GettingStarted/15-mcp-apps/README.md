# MCP Apps

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Avancerad; valfri. **Beräknad tid:** 60–120 minuter, exklusive
konfiguration. **Förkunskaper:** Bygg och testa en server i
[den grundläggande lärvägen](../README.md#your-learning-path).

**Valfri väg:** Utforska
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md) eller
återgå till [lärvägen](../README.md#your-learning-path).

Med MCP Apps kan en server tillhandahålla ett interaktivt gränssnitt vid sidan av ett verktygs
resultat. En kompatibel värd kan visa gränssnittet, så att en elev kan arbeta
med resultatet utan att bygga ett separat frontend-gränssnitt.

## Översikt

I den här lektionen introduceras MCP Apps-tillägget och du får se hur du bygger och
provar en enkel app i en kompatibel värd.

## Lärandemål

För det fullständiga TypeScript-exemplet i `code/typescript/my-app`, kör
`npm ci` följt av `npm test` från den katalogen. Testet bygger användargränssnittet
och använder en officiell SDK-klient via stdio för att anropa alla verktyg och läsa alla
resurser. Exemplen använder den modulära SDK-versionen 2.4.0, MCP Apps-tillägget 2.0.4
och protokoll `2026-07-28`.

När lektionen är slut kommer du att kunna:

- Förklara vad MCP Apps är.
- Förklara när MCP Apps ska användas.
- Bygga och integrera egna MCP Apps.

## MCP Apps – hur fungerar det?

Tanken med MCP Apps är att tillhandahålla ett svar som i grunden är en komponent som ska renderas. En sådan komponent kan både innehålla visuella element och vara interaktiv, till exempel med knappklick, användarinmatning med mera. Vi börjar med serversidan och vår MCP-server. För att skapa en MCP App-komponent behöver du skapa ett verktyg, men även en applikationsresurs. Dessa två delar kopplas samman med en resourceUri. 
Fragmenten nedan visar de olika delarna; använd
[det fullständiga exemplet](./code/typescript/README.md) för alla importer, resurs
registreringar och startinstruktioner.

Här är ett exempel. Låt oss försöka visualisera vad som ingår och vad delarna gör:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Den här visualiseringen beskriver arkitekturen för att skapa en komponent och dess logik.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Låt oss beskriva ansvarsområdena för backend respektive frontend.

### Backend

Här behöver vi åstadkomma två saker:

- Registrera verktygen som vi vill interagera med.
- Definiera komponenten. 

**Registrera verktyget**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Den föregående koden beskriver beteendet och exponerar ett verktyg som heter `get-time`. Det tar inga indata, men returnerar den aktuella tiden. Vi kan också definiera ett `inputSchema` för verktyg där vi behöver kunna ta emot användarinmatning. 

**Registrera komponenten**

I samma fil behöver vi också registrera komponenten:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Lägg märke till att vi anger `resourceUri` för att koppla komponenten till dess verktyg. Intressant är också återanropet där vi läser in UI-filen och returnerar komponenten.

### Komponentens frontend

Precis som för backend finns det två delar här:

- En frontend skriven i ren HTML.
- Kod som hanterar händelser och vad som ska göras, till exempel anrop av verktyg eller meddelanden till det överordnade fönstret.

**Användargränssnitt**

Låt oss ta en titt på användargränssnittet.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Händelsekoppling**

Den sista delen är händelsekopplingen. Det innebär att vi identifierar vilka delar av vårt användargränssnitt som behöver händelsehanterare och vad som ska göras när händelser inträffar:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Som du ser ovan är det vanlig kod för att koppla DOM-element till händelser. Det är värt att nämna anropet till `callServerTool` som i sin tur anropar ett verktyg i backend.

## Värdar med och utan stöd för MCP Apps

MCP Apps är ett valfritt, stabilt tillägg med namnet `io.modelcontextprotocol/ui`.
En värd som stöder det annonserar tillägget i
`io.modelcontextprotocol/clientCapabilities` vid varje begäran. Översikten över
[tillägg](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
anger att ett utelämnat tillägg ska betraktas som ej stödd, och att en server som erbjuder
UI-förbättrade verktyg ändå ska returnera meningsfullt textinnehåll för klienter som
inte stöder UI-tillägget.

| Steg | Värd som annonserar `io.modelcontextprotocol/ui` | Värd utan tillägget |
| --- | --- | --- |
| Visa verktyg | Läser `_meta.ui.resourceUri` och kan läsa in `ui://` resursen i förväg. | Ser ett vanligt verktyg och har ingen användning för UI-metadata. |
| Anropa ett verktyg | Renderar UI-resursen, vanligtvis i en sandlåde-iframe som tillämpar `_meta.ui.csp`, och skickar resultatet till den. | Visar endast verktygets `content`, till exempel tidssträngen från `get-time`. |
| Uppföljningsåtgärder | Appen anropar `callServerTool()` via värden. | Modellen eller användaren anropar verktyg direkt. |
| Vad servern kan förutsätta | Endast att tillägget annonserades. Värden kan ändå välja att inte rendera det. | Ingenting om rendering. Textresultatet måste stå på egna ben. |

Alla verktyg i exemplet i den här lektionen returnerar ett textresultat, så det fungerar fortfarande i
en värd som inte kan rendera gränssnittet. Exemplet för
[servertest](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) använder en vanlig SDK-klient
som inte annonserar UI-tillägget, anropar alla verktyg och kontrollerar texten
i varje resultat. Som en god vana bör du inte lägga information enbart i gränssnittet och
inte heller likställa stöd för protokoll `2026-07-28` med stöd för MCP Apps; kontrollera i stället det
annonserade tillägget.

## Hantera användarinmatning

Hittills har vi sett en komponent med en knapp som anropar ett verktyg när man klickar på den. Låt oss se om vi kan lägga till fler UI-element, som ett inmatningsfält, och skicka argument till ett verktyg. Vi ska implementera en FAQ-funktion. Så här ska den fungera:

- Det ska finnas en knapp och ett inmatningselement där användaren skriver ett sökord, till exempel ”Frakt”. Det ska anropa ett verktyg i backend som söker i FAQ-data.
- Ett verktyg som stöder den nämnda FAQ-sökningen.

Låt oss först lägga till det stöd som behövs i backend:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Här ser vi hur vi fyller i `inputSchema` och ger den ett `zod` schema på följande sätt:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

I schemat ovan anger vi att vi har en indataparameter som heter `query` och att den är valfri med standardvärdet ”shipping”. 

Okej, låt oss gå vidare till *mcp-app.html* för att se vilket användargränssnitt vi behöver skapa:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Den synliga etiketten beskriver inmatningsfältet. Koppla sedan händelserna i
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

I koden ovan gör vi följande:

- Skapar referenser till de interaktiva UI-elementen.
- Hanterar ett knappklick för att hämta värdet från inmatningselementet och anropar även `app.callServerTool()` med `name` och `arguments` där det senare skickas som `query` värde. 

När du anropar `callServerTool` skickas ett meddelande till det överordnade fönstret, som sedan anropar MCP-servern.

### Prova själv

När vi provar detta bör vi nu se följande:
Bilderna visar exemplet; värdarnas gränssnitt kan skilja sig åt.

![FAQ-sökfält med ett inläsningsmeddelande och knappen Hämta FAQ-svar](../../../../translated_images/sv/faq.f78abe6b2cc68c83.webp)

och här provar vi med indata som ”garanti”

![Garantifråga med svar om ett års garanti och servertid](../../../../translated_images/sv/faq-input.3e276f1c3d7e061e.webp)

Kör den här koden genom att gå till [kodavsnittet](./code/README.md)

## Testa i Visual Studio Code

När exempelservern körs väljer du **Copilot** som VS Code-sessionens
mål. Kör **MCP: Add Server**, välj **HTTP**, och ange
`http://127.0.0.1:3001/mcp`. Ge servern ett namn och välj sedan **Global** >
**Copilot Global**. Granska eventuella förtroendeförfrågningar innan du godkänner dem. Se
[konfigurationsreferensen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
för andra konfigurationsmål.

Be värden använda `get-faq` och granska verktygsanropsdetaljerna. Modellens
val och värdgränssnittet kan variera:

![VS Code ber om tillstånd att köra verktyget Search FAQ.](../../../../translated_images/sv/vscode-run.16cbab9436499f32.webp)

Värden kan till exempel rendera FAQ-gränssnittet:

![FAQ-gränssnitt i VS Code med ett garantisvar.](../../../../translated_images/sv/vscode-ui.f2771dcfce25ca0f.webp)

## Uppgift

Skapa ett sten-sax-påse-spel. Det ska bestå av följande:

UI:

- en rullgardinsmeny med alternativ
- en knapp för att skicka in ett val
- en etikett som visar vem som valde vad och vem som vann

Server:

- ska ha ett verktyg för sten-sax-påse som tar ”choice” som indata. Det ska också välja datorns val och avgöra vinnaren

## Lösning

[Lösning](./assignment/README.md)

## Sammanfattning

Med MCP Apps kan en server erbjuda ett gränssnitt tillsammans med sina data. En värd kan
visa gränssnittet i en iframe och vidarebefordra dess meddelanden till servern.
Bibliotek för JavaScript och React hjälper till att hantera kommunikationen.

## Viktiga lärdomar

Här är vad du har lärt dig:

- MCP Apps är en ny standard som kan vara användbar när du vill leverera både data och UI-funktioner.
- Värdar kan isolera appgränssnitt i en iframe. Isolering i sig
  ersätter inte granskning av appen, dess behörigheter och värdens säkerhetskontroller.

## Kontrollera dina kunskaper

Gör det i sig säkert att lita på en app om den placeras i en iframe? Nej. Granska
även appen, behörigheterna, meddelandehanteringen och värdens säkerhetskontroller.

## Nästa steg

Återgå till [lärvägen](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->