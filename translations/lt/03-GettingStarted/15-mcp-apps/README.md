# MCP Apps

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pažengusiems; neprivaloma. **Numatoma trukmė:** 60–120 minučių, neįskaitant
sąrankos. **Būtina išankstinė sąlyga:** Sukurkite ir išbandykite serverį
[pagrindiniame mokymosi kelyje](../README.md#your-learning-path).

**Pasirenkamas kelias:** Išbandykite
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) arba
grįžkite į [mokymosi kelią](../README.md#your-learning-path).

MCP Apps leidžia serveriui pateikti interaktyvią sąsają kartu su įrankio
rezultatu. Suderinamas pagrindinis kompiuteris gali parodyti šią sąsają, todėl besimokantysis gali dirbti
su rezultatu nekūręs atskiros naudotojo sąsajos.

## Apžvalga

Šioje pamokoje pristatomas MCP Apps plėtinys ir parodoma, kaip sukurti bei
išbandyti paprastą programą suderinamame pagrindiniame kompiuteryje.

## Mokymosi tikslai

Visą TypeScript pavyzdį rasite `code/typescript/my-app`, paleiskite
`npm ci` tada paleiskite `npm test` iš to katalogo. Testas sukuria naudotojo sąsają
ir naudoja oficialų SDK klientą per stdio, kad iškviestų kiekvieną įrankį ir perskaitytų kiekvieną
išteklių. Pavyzdžiuose naudojami modulinis SDK 2.4.0, MCP Apps plėtinys 2.0.4
ir protokolas `2026-07-28`.

Baigę šią pamoką galėsite:

- Paaiškinti, kas yra MCP Apps.
- Nuspręsti, kada naudoti MCP Apps.
- Sukurti ir integruoti savo MCP Apps.

## MCP Apps – kaip tai veikia

MCP Apps idėja – pateikti atsakymą, kuris iš esmės yra atvaizduojamas komponentas. Toks komponentas gali būti ir vizualus, ir interaktyvus, pvz., reaguoti į mygtukų paspaudimus, naudotojo įvestį ir kt. Pradėkime nuo serverio pusės ir mūsų MCP serverio. Norint sukurti MCP App komponentą, reikia sukurti įrankį ir programos išteklių. Šias dvi dalis susieja resourceUri. 
Toliau pateikti fragmentai iliustruoja atskiras dalis; naudokite
[visą pavyzdį](./code/typescript/README.md) visiems importams, išteklių
registracijai ir paleidimo instrukcijoms.

Štai pavyzdys. Pabandykime įsivaizduoti, kas čia vyksta ir ką daro skirtingos dalys:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ši schema vaizduoja komponento ir jo logikos kūrimo architektūrą.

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

Toliau aprašykime atitinkamai serverio ir naudotojo sąsajos atsakomybes.

### Serverio pusė

Čia turime atlikti du dalykus:

- Užregistruoti įrankius, su kuriais norime sąveikauti.
- Apibrėžti komponentą. 

**Įrankio registravimas**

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

Ankstesniame kode aprašoma elgsena: jame pateikiamas įrankis, pavadintas `get-time`. Jis nepriima įvesties, bet grąžina dabartinį laiką. Įrankiams taip pat galime apibrėžti `inputSchema` , kad būtų galima priimti naudotojo įvestį. 

**Komponento registravimas**

Tame pačiame faile taip pat turime užregistruoti komponentą:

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

Atkreipkite dėmesį, kad nurodome `resourceUri` komponentui susieti su jo įrankiais. Taip pat svarbi iškvietimo funkcija, kuri įkelia naudotojo sąsajos failą ir grąžina komponentą.

### Komponento naudotojo sąsaja

Kaip ir serverio pusėje, čia yra dvi dalys:

- Naudotojo sąsaja, sukurta vien HTML.
- Kodas, apdorojantis įvykius ir nurodantis, ką daryti, pvz., iškviesti įrankius ar siųsti pranešimus pagrindiniam langui.

**Naudotojo sąsaja**

Pažvelkime į naudotojo sąsają.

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

**Įvykių susiejimas**

Paskutinė dalis – įvykių susiejimas. Tai reiškia, kad nustatome, kuriai naudotojo sąsajos daliai reikia įvykių apdorojimo funkcijų ir ką daryti, kai įvykiai suveikia:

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

Kaip matote aukščiau, tai įprastas kodas, susiejantis DOM elementus su įvykiais. Verta atkreipti dėmesį į iškvietimą `callServerTool` , kuris galiausiai iškviečia serverio pusėje esantį įrankį.

## Pagrindiniai kompiuteriai su MCP Apps palaikymu ir be jo

MCP Apps yra pasirenkamas stabilus plėtinys, pavadintas `io.modelcontextprotocol/ui`.
Jį palaikantis pagrindinis kompiuteris apie plėtinį praneša
`io.modelcontextprotocol/clientCapabilities` kiekvienoje užklausoje. Puslapyje
[„Plėtinių apžvalga“](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
nurodoma, kad jei plėtinys nepateiktas, reikia laikyti, jog jis nepalaikomas, ir kad serveris, teikiantis
naudotojo sąsaja papildytus įrankius, vis tiek turėtų grąžinti prasmingą tekstinį turinį klientams, kurie
nepalaiko naudotojo sąsajos plėtinio.

| Veiksmas | Pagrindinis kompiuteris, pranešantis apie plėtinį `io.modelcontextprotocol/ui` | Pagrindinis kompiuteris be plėtinio |
| --- | --- | --- |
| Įrankių sąrašo pateikimas | Nuskaito `_meta.ui.resourceUri` ir gali iš anksto įkelti `ui://` išteklių. | Mato įprastą įrankį, o naudotojo sąsajos metaduomenys jam nereikalingi. |
| Įrankio iškvietimas | Atvaizduoja naudotojo sąsajos išteklių, paprastai izoliuotoje iframe srityje, kuriai taikoma `_meta.ui.csp`, ir perduoda jam rezultatą. | Rodo tik įrankio `content`, pvz., laiko eilutę iš `get-time`. |
| Tolesni veiksmai | Programa iškviečia `callServerTool()` per pagrindinį kompiuterį. | Modelis arba naudotojas įrankius iškviečia tiesiogiai. |
| Ką serveris gali laikyti savaime suprantamu dalyku | Tik tai, kad apie plėtinį buvo pranešta. Pagrindinis kompiuteris vis tiek gali nuspręsti jo neatvaizduoti. | Nieko apie atvaizdavimą. Tekstinis rezultatas turi būti suprantamas ir savarankiškai. |

Kiekvienas šios pamokos pavyzdžio įrankis grąžina tekstinį rezultatą, todėl jis veikia ir
pagrindiniame kompiuteryje, kuris negali atvaizduoti sąsajos. Pavyzdžio
[serverio testas](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) naudoja paprastą SDK klientą,
kuris nepraneša apie naudotojo sąsajos plėtinio palaikymą, iškviečia kiekvieną įrankį ir patikrina kiekvieno rezultato tekstą. Praktikoje neįtraukite informacijos tik į sąsają ir
nelaikykite, kad protokolo palaikymas
reiškia `2026-07-28` MCP Apps palaikymą; tikrinkite, ar apie plėtinį
pranešta.

## Naudotojo įvesties apdorojimas

Iki šiol matėme komponentą su mygtuku, kurį paspaudus iškviečiamas įrankis. Pažiūrėkime, ar galime pridėti daugiau naudotojo sąsajos elementų, pavyzdžiui, įvesties lauką, ir perduoti įrankiui argumentus. Įgyvendinkime DUK paiešką. Ji turėtų veikti taip:

- Turi būti mygtukas ir įvesties laukas, kuriame naudotojas įrašo paieškos raktažodį, pavyzdžiui, „Pristatymas“. Tai turėtų iškviesti serverio įrankį, kuris ieško DUK duomenyse.
- Įrankis, palaikantis minėtą DUK paiešką.

Pirmiausia pridėkime reikiamą palaikymą serverio pusėje:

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

Čia matome, kaip užpildome `inputSchema` ir pateikiame jam `zod` schemą, kaip parodyta:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Pirmiau pateiktoje schemoje deklaruojame įvesties parametrą, pavadintą `query` ir nurodome, kad jis yra neprivalomas, o numatytoji reikšmė – „shipping“. 

Gerai, pereikime prie *mcp-app.html* ir pažiūrėkime, kokią naudotojo sąsają turime sukurti:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Matoma etiketė nurodo įvesties paskirtį. Toliau susiekime įvykius faile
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

Aukščiau pateiktame kode:

- Sukuriame nuorodas į interaktyvius naudotojo sąsajos elementus.
- Apdorojame mygtuko paspaudimą, nuskaitome įvesties elemento reikšmę ir taip pat iškviečiame `app.callServerTool()` su `name` ir `arguments` , o pastarajam perduodame `query` kaip reikšmę. 

Iškvietus `callServerTool` išsiunčiamas pranešimas pagrindiniam langui, o šis galiausiai iškviečia MCP serverį.

### Išbandykite

Išbandę dabar turėtume matyti štai ką:
Šie vaizdai iliustruoja pavyzdį; pagrindinių kompiuterių sąsajos gali skirtis.

![DUK užklausos laukas, įkėlimo atsakymas ir mygtukas „Get FAQ Response“](../../../../translated_images/lt/faq.f78abe6b2cc68c83.webp)

o štai bandymas įvesti, pavyzdžiui, „warranty“

![Garantijos užklausa, kurioje pateiktas vienų metų garantijos atsakymas ir serverio laikas](../../../../translated_images/lt/faq-input.3e276f1c3d7e061e.webp)

Norėdami paleisti šį kodą, eikite į [kodo skyrių](./code/README.md)

## Testavimas Visual Studio Code

Veikiant pavyzdiniam serveriui pasirinkite **Copilot** kaip VS Code sesijos
tikslą. Paleiskite **MCP: Add Server**, pasirinkite **HTTP**, ir įveskite
`http://127.0.0.1:3001/mcp`. Pavadinkite serverį, tada pasirinkite **Global** >
**Copilot Global**. Prieš sutikdami peržiūrėkite visus patikimumo patvirtinimo pranešimus. Kitus konfigūracijos paskirties variantus rasite
[konfigūracijos nuorodoje](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

Paprašykite pagrindinio kompiuterio naudoti `get-faq` ir peržiūrėkite iškvietimo įrankiu informaciją. Modelio
pasirinkimas ir pagrindinio kompiuterio sąsaja gali skirtis:

![VS Code prašo leidimo paleisti įrankį „Search FAQ“.](../../../../translated_images/lt/vscode-run.16cbab9436499f32.webp)

Pavyzdžiui, pagrindinis kompiuteris gali atvaizduoti DUK sąsają:

![DUK sąsaja VS Code su garantijos atsakymu.](../../../../translated_images/lt/vscode-ui.f2771dcfce25ca0f.webp)

## Užduotis

Sukurkite žaidimą „akmuo, popierius, žirklės“. Jame turi būti:

Naudotojo sąsaja:

- išskleidžiamasis sąrašas su pasirinkimais
- mygtukas pasirinkimui pateikti
- žyma, rodanti, kas ką pasirinko ir kas laimėjo

Serveris:

- turi būti įrankis „akmuo, popierius, žirklės“, kuris priima įvestį „choice“. Jis taip pat turi parinkti kompiuterio ėjimą ir nustatyti laimėtoją

## Sprendimas

[Sprendimas](./assignment/README.md)

## Santrauka

MCP Apps leidžia serveriui kartu su duomenimis pateikti sąsają. Pagrindinis kompiuteris gali
atvaizduoti sąsają iframe srityje ir perduoti jos pranešimus serveriui.
JavaScript ir React bibliotekos padeda valdyti šį ryšį.

## Pagrindinės išvados

Štai ką sužinojote:

- MCP Apps yra naujas standartas, kuris gali būti naudingas, kai norite pateikti ir duomenis, ir naudotojo sąsajos funkcijas.
- Pagrindiniai kompiuteriai gali izoliuoti programų sąsajas iframe srityje. Vien izoliacijos nepakanka, kad
  nereikėtų peržiūrėti programos, jos leidimų ir pagrindinio kompiuterio saugos priemonių.

## Pasitikrinkite, ar supratote

Ar vien programos patalpinimas iframe srityje reiškia, kad ja saugu pasitikėti? Ne. Taip pat peržiūrėkite
programą, leidimus, pranešimų apdorojimą ir pagrindinio kompiuterio saugos priemones.

## Kas toliau

Grįžkite į [mokymosi kelią](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->