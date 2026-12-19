# MCP Apps

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Avanceret; valgfrit. **Estimeret tidsforbrug:** 60–120 minutter, eksklusive
opsætning. **Forudsætning:** Byg og test en server i
[grundforløbet](../README.md#your-learning-path).

**Valgfri læringssti:** Udforsk
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md) eller
vend tilbage til [læringsstien](../README.md#your-learning-path).

MCP Apps gør det muligt for en server at levere en interaktiv grænseflade sammen med et værktøjs
resultat. En kompatibel vært kan vise grænsefladen, så den lærende kan arbejde
med resultatet uden at bygge en separat frontend.

## Oversigt

Denne lektion introducerer MCP Apps-udvidelsen og viser, hvordan man bygger og
afprøver en enkel app i en kompatibel vært.

## Læringsmål

For det komplette TypeScript-eksempel i `code/typescript/my-app`, kør
`npm ci` efterfulgt af `npm test` fra den mappe. Testen bygger brugergrænsefladen
og bruger en officiel SDK-klient over stdio til at kalde hvert værktøj og læse hver
ressource. Eksemplerne bruger modulær SDK 2.4.0, MCP Apps-udvidelse 2.0.4,
og protokol `2026-07-28`.

Når du er færdig med denne lektion, vil du kunne:

- Forklare, hvad MCP Apps er.
- Forklare, hvornår man skal bruge MCP Apps.
- Bygge og integrere dine egne MCP Apps.

## MCP Apps – hvordan fungerer det?

Ideen med MCP Apps er at levere et svar, der i bund og grund er en komponent, som kan gengives. En sådan komponent kan både have visuelle elementer og interaktivitet, f.eks. knaptryk, brugerinput og mere. Lad os begynde på serversiden med vores MCP-server. For at oprette en MCP App-komponent skal du oprette et værktøj, men også en applikationsressource. Disse to dele forbindes via en resourceUri. 
Fragmenterne nedenfor illustrerer delene; brug
[det komplette eksempel](./code/typescript/README.md) for alle importer, ressource
registreringer og startinstruktioner.

Her er et eksempel. Lad os prøve at visualisere, hvad der indgår, og hvad de forskellige dele gør:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Denne visualisering beskriver arkitekturen for oprettelse af en komponent og dens logik.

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

Lad os derefter beskrive ansvarsområderne for henholdsvis backend og frontend.

### Backend

Der er to ting, vi skal gøre her:

- Registrere de værktøjer, vi vil interagere med.
- Definere komponenten. 

**Registrering af værktøjet**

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

Den foregående kode beskriver funktionaliteten, hvor den eksponerer et værktøj med navnet `get-time`. Det tager intet input, men ender med at producere det aktuelle klokkeslæt. Vi kan dog definere et `inputSchema` for værktøjer, hvor vi skal kunne modtage brugerinput. 

**Registrering af komponenten**

I samme fil skal vi også registrere komponenten:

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

Bemærk, hvordan vi angiver `resourceUri` for at forbinde komponenten med dens værktøjer. Det er også værd at bemærke tilbagekaldsfunktionen, hvor vi indlæser brugergrænsefladens fil og returnerer komponenten.

### Komponentens frontend

Ligesom backend består den af to dele:

- En frontend skrevet i ren HTML.
- Kode, der håndterer hændelser og bestemmer, hvad der skal ske, f.eks. ved kald af værktøjer eller beskeder til det overordnede vindue.

**Brugergrænseflade**

Lad os se på brugergrænsefladen.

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

**Kobling af hændelser**

Den sidste del er koblingen af hændelser. Det betyder, at vi identificerer, hvilke dele af brugergrænsefladen der skal have hændelseshåndteringer, og hvad der skal ske, når hændelser udløses:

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

Som du kan se ovenfor, er dette almindelig kode til at koble DOM-elementer til hændelser. Det er værd at fremhæve kaldet til `callServerTool` som ender med at kalde et værktøj på backend.

## Værter med og uden understøttelse af MCP Apps

MCP Apps er en valgfri, stabil udvidelse med navnet `io.modelcontextprotocol/ui`.
En vært, der understøtter den, annoncerer udvidelsen i
`io.modelcontextprotocol/clientCapabilities` på hver anmodning. Oversigten over
[udvidelser](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
siger, at en udeladt udvidelse skal betragtes som ikke understøttet, og at en server, der tilbyder
værktøjer med udvidet brugergrænseflade, stadig bør returnere meningsfuldt tekstindhold til klienter, der
ikke understøtter brugergrænsefladeudvidelsen.

| Trin | Vært, der annoncerer `io.modelcontextprotocol/ui` | Vært uden udvidelsen |
| --- | --- | --- |
| Visning af værktøjer | Læser `_meta.ui.resourceUri` og kan forhåndsindlæse `ui://` ressourcen. | Ser et almindeligt værktøj og kan ikke bruge metadataene for brugergrænsefladen. |
| Kald af et værktøj | Gengiver brugergrænsefladens ressource, typisk i en isoleret iframe, der anvender `_meta.ui.csp`, og videregiver resultatet til den. | Viser kun værktøjets `content`, f.eks. tidsstrengen fra `get-time`. |
| Opfølgende handlinger | Appen kalder `callServerTool()` via værten. | Modellen eller brugeren kalder værktøjer direkte. |
| Hvad serveren kan gå ud fra | Kun at udvidelsen blev annonceret. Værten kan stadig vælge ikke at gengive grænsefladen. | Intet om gengivelse. Tekstresultatet skal kunne stå alene. |

Alle værktøjer i denne lektions eksempel returnerer et tekstresultat, så det stadig fungerer i
en vært, der ikke kan gengive grænsefladen. Eksemplets
[servertest](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) bruger en almindelig SDK-klient
der ikke annoncerer brugergrænsefladeudvidelsen, kalder alle værktøjer og kontrollerer teksten
i hvert resultat. Som en god praksis bør du ikke placere oplysninger kun i brugergrænsefladen, og
du bør ikke betragte understøttelse af protokol `2026-07-28` som understøttelse af MCP Apps; kontrollér i stedet den
annoncerede udvidelse.

## Håndtering af brugerinput

Indtil videre har vi set en komponent med en knap, der kalder et værktøj, når man klikker på den. Lad os se, om vi kan tilføje flere elementer til brugergrænsefladen, f.eks. et inputfelt, og sende argumenter til et værktøj. Lad os implementere en FAQ-funktion. Sådan skal den fungere:

- Der skal være en knap og et inputelement, hvor brugeren kan indtaste et søgeord, f.eks. "Shipping". Det skal kalde et værktøj på backend, som søger i FAQ-dataene.
- Et værktøj, der understøtter den nævnte FAQ-søgning.

Lad os først tilføje den nødvendige understøttelse på backend:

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

Her ser vi, hvordan vi udfylder `inputSchema` og giver det et `zod` skema som dette:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

I skemaet ovenfor erklærer vi, at vi har en inputparameter med navnet `query` og at den er valgfri med standardværdien "shipping". 

Okay, lad os gå videre til *mcp-app.html* for at se, hvilken brugergrænseflade vi skal oprette:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Den synlige etiket identificerer inputfeltet. Kobl derefter hændelserne til i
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

I koden ovenfor gør vi følgende:

- Opretter referencer til de interaktive elementer i brugergrænsefladen.
- Håndterer et klik på en knap for at hente værdien fra inputelementet, og vi kalder også `app.callServerTool()` med `name` og `arguments` hvor sidstnævnte videregiver `query` som værdi. 

Når du kalder `callServerTool` , sender det en besked til det overordnede vindue, som derefter ender med at kalde MCP-serveren.

### Prøv det

Når vi prøver dette, bør vi nu se følgende:
Disse billeder illustrerer eksemplet; værtsgrænseflader kan variere.

![FAQ-søgefelt med en indlæsningsbesked og knappen Get FAQ Response](../../../../translated_images/da/faq.f78abe6b2cc68c83.webp)

og her prøver vi med input som "warranty"

![Søgning efter garanti med svar om et års garanti og servertid](../../../../translated_images/da/faq-input.3e276f1c3d7e061e.webp)

Gå til [afsnittet Kode](./code/README.md)

## Test i Visual Studio Code

Når eksempelserveren kører, skal du vælge **Copilot** som VS Code-sessionens
mål. Kør **MCP: Add Server**, vælg **HTTP**, og indtast
`http://127.0.0.1:3001/mcp`. Giv serveren et navn, og vælg derefter **Global** >
**Copilot Global**. Gennemgå eventuelle tillidsprompter, før du accepterer dem. Se
[konfigurationsreferencen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for andre konfigurationsdestinationer.

Bed værten om at bruge `get-faq` og undersøg detaljerne for værktøjskaldet. Modellens
valg og værtsgrænsefladen kan variere:

![VS Code anmoder om tilladelse til at køre værktøjet Search FAQ.](../../../../translated_images/da/vscode-run.16cbab9436499f32.webp)

Værten kan f.eks. gengive FAQ-grænsefladen:

![FAQ-grænseflade i VS Code, der viser et svar om garanti.](../../../../translated_images/da/vscode-ui.f2771dcfce25ca0f.webp)

## Opgave

Opret et sten-saks-papir-spil. Det skal bestå af følgende:

Brugergrænseflade:

- en rulleliste med valgmuligheder
- en knap til at indsende et valg
- en etiket, der viser, hvem der valgte hvad, og hvem der vandt

Server:

- skal have et sten-saks-papir-værktøj, der tager "choice" som input. Det skal også vælge computerens træk og afgøre vinderen

## Løsning

[Løsning](./assignment/README.md)

## Opsummering

MCP Apps gør det muligt for en server at tilbyde en grænseflade sammen med sine data. En vært kan
vise grænsefladen i en iframe og videresende dens beskeder til serveren.
Biblioteker til JavaScript og React hjælper med at håndtere denne kommunikation.

## Vigtige pointer

Her er, hvad du har lært:

- MCP Apps er en ny standard, der kan være nyttig, når du vil levere både data og funktioner i brugergrænsefladen.
- Værter kan isolere appgrænseflader i en iframe. Isolering alene
  erstatter ikke en gennemgang af appen, dens tilladelser og værtens sikkerhedskontroller.

## Test din forståelse

Gør det i sig selv en app sikker at stole på, at den placeres i en iframe? Nej. Gennemgå
også appen, tilladelserne, beskedhåndteringen og værtens sikkerhedskontroller.

## Hvad nu?

Vend tilbage til [læringsstien](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->