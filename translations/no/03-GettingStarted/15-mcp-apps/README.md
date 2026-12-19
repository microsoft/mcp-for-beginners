# MCP Apps

Denne leksjonen følger [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Avansert; valgfritt. **Estimert tidsbruk:** 60–120 minutter, utenom
oppsett. **Forkunnskaper:** Bygg og test en server i
[den grunnleggende læringsstien](../README.md#your-learning-path).

**Valgfri sti:** Utforsk
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md) eller
gå tilbake til [læringsstien](../README.md#your-learning-path).

Med MCP Apps kan en server tilby et interaktivt grensesnitt ved siden av et verktøyresultat.
En kompatibel vert kan vise dette grensesnittet, slik at den som lærer, kan arbeide
med resultatet uten å bygge et separat frontend.

## Oversikt

Denne leksjonen introduserer MCP Apps-utvidelsen og viser hvordan du bygger og
prøver en enkel app i en kompatibel vert.

## Læringsmål

For det fullstendige TypeScript-eksemplet i `code/typescript/my-app`, kjør
`npm ci` etterfulgt av `npm test` fra den katalogen. Testen bygger brukergrensesnittet
og bruker en offisiell SDK-klient over stdio til å kalle hvert verktøy og lese hver
ressurs. Eksemplene bruker modulær SDK 2.4.0, MCP Apps-utvidelse 2.0.4
og protokoll `2026-07-28`.

Når du er ferdig med denne leksjonen, kan du:

- Forklare hva MCP Apps er.
- Forklare når du bør bruke MCP Apps.
- Bygge og integrere dine egne MCP Apps.

## MCP Apps – hvordan fungerer det?

Ideen med MCP Apps er å gi et svar som i praksis er en komponent som skal gjengis. En slik komponent kan både ha visuelt innhold og interaktivitet, for eksempel knappetrykk, brukerinndata og mer. La oss begynne på serversiden med MCP-serveren vår. For å opprette en MCP App-komponent må du opprette et verktøy, men også en applikasjonsressurs. Disse to delene kobles sammen med en resourceUri. 
Fragmentene nedenfor illustrerer delene; bruk
[det fullstendige eksemplet](./code/typescript/README.md) for alle importene, ressurs
registreringene og oppstartsinstruksjonene.

Her er et eksempel. La oss prøve å visualisere hva som inngår, og hva de ulike delene gjør:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Denne illustrasjonen beskriver arkitekturen for å opprette en komponent og logikken til den.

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

La oss beskrive ansvarsområdene for henholdsvis backend og frontend.

### Backend

Det er to ting vi må få til her:

- Registrere verktøyene vi vil samhandle med.
- Definere komponenten. 

**Registrere verktøyet**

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

Koden ovenfor beskriver atferden, der den eksponerer et verktøy kalt `get-time`. Det tar ingen inndata, men produserer gjeldende klokkeslett. Vi kan definere et `inputSchema` for verktøy der vi må kunne ta imot brukerinndata. 

**Registrere komponenten**

I den samme filen må vi også registrere komponenten:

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

Legg merke til at vi angir `resourceUri` for å koble komponenten til verktøyene. Det er også verdt å merke seg tilbakekallet, der vi laster inn brukergrensesnittfilen og returnerer komponenten.

### Komponentens frontend

Akkurat som på backend er det to deler her:

- En frontend skrevet i ren HTML.
- Kode som håndterer hendelser og hva som skal gjøres, for eksempel å kalle verktøy eller sende meldinger til foreldrevinduet.

**Brukergrensesnitt**

La oss ta en titt på brukergrensesnittet.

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

**Koble til hendelseshåndterere**

Den siste delen er å koble til hendelseshåndterere. Det betyr at vi finner ut hvilken del av brukergrensesnittet som trenger hendelseshåndterere, og hva som skal gjøres når hendelser utløses:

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

Som du ser ovenfor, er dette vanlig kode for å koble DOM-elementer til hendelser. Det er verdt å trekke frem kallet til `callServerTool` som ender opp med å kalle et verktøy på backend.

## Verter med og uten støtte for MCP Apps

MCP Apps er en valgfri, stabil utvidelse med navnet `io.modelcontextprotocol/ui`.
En vert som støtter den, annonserer utvidelsen i
`io.modelcontextprotocol/clientCapabilities` for hver forespørsel. Oversikten over
[utvidelser](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
sier at en utelatt utvidelse skal behandles som ustøttet, og at en server som tilbyr
verktøy med forbedret brukergrensesnitt, fortsatt bør returnere meningsfylt tekstinnhold for klienter som
ikke støtter brukergrensesnittutvidelsen.

| Trinn | Vert som annonserer `io.modelcontextprotocol/ui` | Vert uten utvidelsen |
| --- | --- | --- |
| Visning av verktøy | Leser `_meta.ui.resourceUri` og kan forhåndslaste `ui://` ressursen. | Ser et vanlig verktøy og kan ikke bruke metadataene for brukergrensesnittet. |
| Kalle et verktøy | Gjengir brukergrensesnittsressursen, vanligvis i en sandkasseisolert iframe som bruker `_meta.ui.csp`, og sender resultatet til den. | Viser bare verktøyets `content`, for eksempel tidsstrengen fra `get-time`. |
| Oppfølgingshandlinger | Appen kaller `callServerTool()` via verten. | Modellen eller brukeren kaller verktøy direkte. |
| Hva serveren kan anta | Bare at utvidelsen ble annonsert. Verten kan likevel velge å ikke gjengi den. | Ingenting om gjengivelse. Tekstresultatet må være forståelig i seg selv. |

Alle verktøyene i eksemplet i denne leksjonen returnerer et tekstresultat, så det fungerer fortsatt i
en vert som ikke kan gjengi grensesnittet. Eksempelets
[servertest](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) bruker en vanlig SDK-klient
som ikke annonserer brukergrensesnittutvidelsen, kaller hvert verktøy og kontrollerer teksten
i hvert resultat. Som en god praksis bør du ikke legge informasjon bare i grensesnittet, og
ikke behandle støtte for protokoll `2026-07-28` som støtte for MCP Apps; kontroller den
annonserte utvidelsen i stedet.

## Håndtering av brukerinndata

Så langt har vi sett en komponent med en knapp som kaller et verktøy når den trykkes. La oss se om vi kan legge til flere brukergrensesnittelementer, for eksempel et inndatafelt, og sende argumenter til et verktøy. La oss implementere en FAQ-funksjon. Slik skal den fungere:

- Det skal være en knapp og et inndataelement der brukeren skriver inn et søkeord, for eksempel «Frakt». Dette skal kalle et verktøy på backend som søker i FAQ-dataene.
- Et verktøy som støtter det nevnte FAQ-søket.

La oss først legge til den nødvendige støtten på backend:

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

Her ser vi hvordan vi fyller ut `inputSchema` og gir den et `zod` skjema, slik:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

I skjemaet ovenfor erklærer vi at vi har en inndataparameter kalt `query` og at den er valgfri, med standardverdien «shipping». 

Ok, la oss gå videre til *mcp-app.html* for å se hvilket brukergrensesnitt vi må lage:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Den synlige etiketten identifiserer inndatafeltet. Koble deretter til hendelsene i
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

I koden ovenfor gjør vi følgende:

- Oppretter referanser til de interaktive brukergrensesnittelementene.
- Håndterer et knappetrykk ved å hente ut verdien i inndataelementet, og kaller også `app.callServerTool()` med `name` og `arguments` der sistnevnte sender `query` som verdi. 

Når du kaller `callServerTool` sendes det en melding til foreldrevinduet, og vinduet ender opp med å kalle MCP-serveren.

### Prøv det

Når vi prøver dette, skal vi nå se følgende:
Disse bildene illustrerer eksemplet; vertsgrensesnitt kan variere.

![FAQ-søkefelt med en innlastingstekst og knappen Get FAQ Response](../../../../translated_images/no/faq.f78abe6b2cc68c83.webp)

og her prøver vi det med inndata som «warranty»

![Søk etter garanti viser et svar om ett års garanti og servertid](../../../../translated_images/no/faq-input.3e276f1c3d7e061e.webp)

For å kjøre denne koden går du til [kodedelen](./code/README.md)

## Testing i Visual Studio Code

Når eksempelserveren kjører, velger du **Copilot** som VS Code-øktens
mål. Kjør **MCP: Add Server**, velg **HTTP**, og skriv inn
`http://127.0.0.1:3001/mcp`. Gi serveren et navn, og velg deretter **Global** >
**Copilot Global**. Se gjennom eventuelle tillitsforespørsler før du godtar dem. Se
[konfigurasjonsreferansen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for andre konfigurasjonsmål.

Be verten bruke `get-faq` og undersøk detaljene for verktøykallet. Modellens
valg og vertsgrensesnittet kan variere:

![VS Code ber om tillatelse til å kjøre verktøyet Search FAQ.](../../../../translated_images/no/vscode-run.16cbab9436499f32.webp)

For eksempel kan verten gjengi FAQ-grensesnittet:

![FAQ-grensesnitt i VS Code som viser et svar om garanti.](../../../../translated_images/no/vscode-ui.f2771dcfce25ca0f.webp)

## Oppgave

Lag et stein-, saks- og papirspill. Det skal bestå av følgende:

Brukergrensesnitt:

- en rullegardinliste med alternativer
- en knapp for å sende inn et valg
- en etikett som viser hvem som valgte hva, og hvem som vant

Server:

- skal ha et stein-, saks- og papirverktøy som tar «choice» som inndata. Det skal også velge datamaskinens valg og avgjøre vinneren

## Løsning

[Løsning](./assignment/README.md)

## Sammendrag

MCP Apps lar en server tilby et grensesnitt sammen med dataene sine. En vert kan
vise grensesnittet i en iframe og videresende meldingene derfra til serveren.
Biblioteker for JavaScript og React bidrar til å håndtere denne kommunikasjonen.

## Viktig å huske

Dette har du lært:

- MCP Apps er en ny standard som kan være nyttig når du vil levere både data- og brukergrensesnittfunksjoner.
- Verter kan isolere appgrensesnitt i en iframe. Isolering alene
  erstatter ikke en gjennomgang av appen, tillatelsene dens og vertens sikkerhetskontroller.

## Sjekk forståelsen din

Blir en app trygg å stole på bare ved å plassere den i en iframe? Nei. Gå også gjennom
appen, tillatelsene, meldingshåndteringen og vertens sikkerhetskontroller.

## Hva nå?

Gå tilbake til [læringsstien](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->