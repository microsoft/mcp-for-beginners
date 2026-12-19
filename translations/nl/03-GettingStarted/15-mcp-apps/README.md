# MCP Apps

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gevorderd; optioneel. **Tijdsindicatie:** 60–120 minuten, exclusief
voorbereiding. **Vereiste:** Bouw en test een server in de
[kernleerroute](../README.md#your-learning-path).

**Optioneel pad:** Verken
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md) of
terugkeren naar [het leerpad](../README.md#your-learning-path).

MCP Apps stelt een server in staat om naast een tool-
resultaat. Een compatibele host kan die interface weergeven, zodat een cursist met het resultaat kan werken
zonder een aparte frontend te bouwen.

## Overzicht

Deze les introduceert de MCP Apps-extensie en laat zien hoe je een eenvoudige app bouwt en
uitprobeert in een compatibele host.

## Leerdoelen

Voor het volledige TypeScript-voorbeeld in `code/typescript/my-app`, voer
`npm ci` uit, gevolgd door `npm test` vanuit die map. De test bouwt de UI
en gebruikt een officiële SDK-client via stdio om elke tool aan te roepen en elke
resource te lezen. De voorbeelden gebruiken modular SDK 2.4.0, de MCP Apps-extensie 2.0.4,
en protocol `2026-07-28`.

Aan het einde van deze les ben je in staat om:

- Uit te leggen wat MCP Apps zijn.
- Te bepalen wanneer je MCP Apps gebruikt.
- Je eigen MCP Apps te bouwen en te integreren.

## MCP Apps - hoe werkt het

Het idee achter MCP Apps is om een antwoord te bieden dat in wezen een component is die kan worden weergegeven. Zo'n component kan zowel visuele elementen als interactiviteit bevatten, bijvoorbeeld klikken op knoppen, gebruikersinvoer en meer. Laten we beginnen aan de serverkant en met onze MCP Server. Om een MCP App-component te maken, moet je een tool én de applicatie-resource maken. Deze twee delen zijn verbonden via een resourceUri. 
De fragmenten hieronder laten de onderdelen zien; gebruik het
[volledige voorbeeld](./code/typescript/README.md) voor alle imports en resource-
registraties en opstartinstructies.

Hier is een voorbeeld. Laten we proberen te visualiseren wat erbij komt kijken en welke onderdelen wat doen:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Deze visual beschrijft de architectuur voor het creëren van een component en de logica ervan.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Registreer tools: registerAppTool()"]
    C["Registreer componentbron: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Ouder webpagina]
    H[Host applicatie]
    IFRAME[IFrame-container]
    H -->|Injecteer MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App binnen IFrame]
    UI["Gebruikersinterface: mcp-app.html"]
    EH["Eventhandlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Klik triggert server tool-aanroep| T
  T -->|Tool resultaatdata| EH
  EH -->|Verzend bericht naar de ouderpagina| H
```

Laten we vervolgens de verantwoordelijkheden voor backend en frontend respectievelijk beschrijven.

### De backend

Er zijn twee dingen die we hier moeten bereiken:

- Registreren van de tools waarmee we willen interacteren.
- De component definiëren.

**Het registreren van de tool**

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

De bovenstaande code beschrijft het gedrag, waarbij het een tool exposeert genaamd `get-time`. Deze neemt geen input maar genereert de huidige tijd. We hebben de mogelijkheid een `inputSchema` te definiëren voor tools waarin we gebruikersinvoer moeten accepteren.

**Het registreren van de component**

In hetzelfde bestand moeten we ook de component registreren:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Registreer de resource, die de gebundelde HTML/JavaScript voor de UI retourneert.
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

Let op hoe we `resourceUri` vermelden om de component met zijn tools te verbinden. Ook interessant is de callback waarmee we het UI-bestand laden en de component retourneren.

### De component frontend

Net als bij de backend zijn hier twee onderdelen:

- Een frontend geschreven in puur HTML.
- Code die gebeurtenissen afhandelt en wat te doen, bijvoorbeeld tools aanroepen of berichten naar het oudervenster sturen.

**Gebruikersinterface**

Laten we kijken naar de gebruikersinterface.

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

**Evenementenkoppeling**

Het laatste stuk is het koppelen van events. Dat betekent dat we identificeren welk deel van onze UI event handlers nodig heeft en wat te doen wanneer events worden geactiveerd:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Verkrijg elementreferenties
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Maak app-instantie aan
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Verwerk toolresultaten van de server. Zet vóór `app.connect()` om te voorkomen
// dat het initiële toolresultaat ontbreekt.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Verbind knopklik
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` laat de UI verse gegevens van de server opvragen
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Verbind met host
app.connect();
```

Zoals je hierboven ziet is dit reguliere code om DOM-elementen aan events te koppelen. Het is het vermelden waard dat er een oproep is naar `callServerTool` die eindigt met het aanroepen van een tool op de backend.

## Hosts met en zonder ondersteuning voor MCP Apps

MCP Apps is een optionele, stabiele extensie met de naam `io.modelcontextprotocol/ui`.
Een host die deze ondersteunt, kondigt de extensie aan in
`io.modelcontextprotocol/clientCapabilities` bij elk verzoek. De
[overzicht van extensies](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
geeft aan dat een weggelaten extensie als niet-ondersteund moet worden beschouwd, en dat een server die
tools met een verbeterde gebruikersinterface aanbiedt, nog steeds betekenisvolle tekstinhoud moet teruggeven aan clients die
de UI-extensie niet ondersteunen.

| Stap | Host die de extensie aankondigt `io.modelcontextprotocol/ui` | Host zonder de extensie |
| --- | --- | --- |
| Tools opvragen | Leest `_meta.ui.resourceUri` en kan de `ui://` resource. | Ziet een gewone tool en heeft niets aan de UI-metadata. |
| Een tool aanroepen | Rendert de UI-resource, meestal in een afgeschermde iframe die `_meta.ui.csp`, en geeft het resultaat eraan door. | Toont alleen de `content`van de tool, zoals de tijdstring uit `get-time`. |
| Vervolgacties | De app roept `callServerTool()` via de host aan. | Het model of de gebruiker roept tools rechtstreeks aan. |
| Wat de server mag aannemen | Alleen dat de extensie is aangekondigd. De host kan nog steeds besluiten deze niet weer te geven. | Niets over de weergave. Het tekstresultaat moet op zichzelf staan. |

Elke tool in het voorbeeld van deze les retourneert een tekstresultaat, dus het werkt nog steeds in
een host die de interface niet kan weergeven. De
[servertest van het voorbeeld](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) gebruikt een gewone SDK-client
die de UI-extensie niet adverteert, elke tool aanroept en de tekst
in elk resultaat controleert. Gebruik als vuistregel geen informatie die alleen in de interface staat, en
beschouw ondersteuning voor het protocol `2026-07-28` niet als ondersteuning voor MCP Apps; controleer de
geadverteerde extensie in plaats daarvan.

## Omgaan met gebruikersinvoer

Tot nu toe hebben we een component gezien met een knop die bij klikken een tool aanroept. Laten we kijken of we meer UI-elementen kunnen toevoegen zoals een invoerveld en zien of we argumenten naar een tool kunnen sturen. Laten we een FAQ-functionaliteit implementeren. Zo zou het moeten werken:

- Er moet een knop en een invoerelement zijn waar de gebruiker een trefwoord typt om te zoeken, bijvoorbeeld "Shipping". Dit zou een tool moeten aanroepen op de backend die zoekt in de FAQ-data.
- Een tool die de genoemde FAQ-zoekfunctie ondersteunt.

Laten we eerst de benodigde ondersteuning aan de backend toevoegen:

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

Wat we hier zien is hoe we `inputSchema` opbouwen en een `zod` schema geven zoals:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

In bovenstaand schema geven we aan dat we een inputparameter `query` hebben, die optioneel is met standaardwaarde "shipping".

Oké, laten we verder gaan naar *mcp-app.html* om te zien welke UI we ervoor moeten maken:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Het zichtbare label identificeert de invoer. Koppel vervolgens de gebeurtenissen in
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

In bovenstaande code:

- Maken we referenties naar de interactieve UI-elementen.
- Handelen we een knopklik af om de waarde van het invoerveld te parsen en roepen we `app.callServerTool()` aan met `name` en `arguments` waarbij het laatste `query` als waarde doorgeeft.

Wat er feitelijk gebeurt als je `callServerTool` aanroept, is dat er een bericht wordt gestuurd naar het oudervenster en dat venster roept uiteindelijk de MCP Server aan.

### Probeer het uit

Als we dit uitproberen, zouden we nu het volgende moeten zien:
Deze afbeeldingen illustreren het voorbeeld; hostinterfaces kunnen verschillen.

![FAQ-zoekveld met een laadreactie en de knop ‘FAQ-antwoord ophalen’](../../../../translated_images/nl/faq.f78abe6b2cc68c83.webp)

en hier proberen we het met input zoals "warranty"

![Garantieaanvraag met een garantieantwoord van één jaar en servertijd](../../../../translated_images/nl/faq-input.3e276f1c3d7e061e.webp)

Om deze code uit te voeren, ga naar de [Code sectie](./code/README.md)

## Testen in Visual Studio Code

Terwijl de voorbeeldserver actief is, selecteert u **Copilot** als sessiedoel in VS Code
Voer **MCP: Add Server**, kies **HTTP**, en voer
`http://127.0.0.1:3001/mcp`in. Geef de server een naam en kies vervolgens **Globaal** >
**Copilot Globaal**. Controleer eventuele vertrouwensmeldingen voordat u ze accepteert. Raadpleeg de
[configuratiereferentie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voor andere configuratiebestemmingen.

Vraag de host om gebruik te maken van `get-faq` en inspecteer de details van de toolaanroep. De keuze van het model
en de hostinterface kunnen variëren:

![VS Code vraagt toestemming om de tool Search FAQ uit te voeren.](../../../../translated_images/nl/vscode-run.16cbab9436499f32.webp)

De host kan bijvoorbeeld de FAQ-interface weergeven:

![FAQ-interface in VS Code met een antwoord over garantie.](../../../../translated_images/nl/vscode-ui.f2771dcfce25ca0f.webp)

## Opdracht

Maak een steen-papier-schaar spel. Dit moet bestaan uit het volgende:

UI:

- een dropdown lijst met opties
- een knop om een keuze in te dienen
- een label die toont wie wat koos en wie er won

Server:

- moet een steen-papier-schaar tool hebben die "choice" als input neemt. Het moet ook een computerkeuze renderen en de winnaar bepalen

## Oplossing

[Oplossing](./assignment/README.md)

## Samenvatting

MCP Apps stelt een server in staat om naast zijn gegevens ook een interface aan te bieden. Een host kan
de interface in een iframe weergeven en de berichten ervan doorsturen naar de server.
Bibliotheken voor JavaScript en React helpen bij het beheren van die communicatie.

## Belangrijkste punten

Dit heb je geleerd:

- MCP Apps is een nieuwe standaard die van pas kan komen wanneer je zowel gegevens- als UI-functies wilt aanbieden.
- Hosts kunnen app-interfaces in een iframe isoleren. Isolatie op zichzelf
  vervangt het beoordelen van de app, de machtigingen ervan en de beveiligingsmaatregelen van de host niet.

## Controleer je begrip

Maakt het op zichzelf veilig om een app in een iframe te plaatsen? Nee. Controleer
ook de app, machtigingen, berichtverwerking en beveiligingsmaatregelen van de host.

## Wat hierna

Terug naar [het leertraject](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->