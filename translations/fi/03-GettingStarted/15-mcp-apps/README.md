# MCP Apps

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Edistynyt; valinnainen. **Arvioitu kesto:** 60–120 minuuttia, pois lukien
käyttöönotto. **Edellytys:** Rakenna ja testaa palvelin
[keskeisellä oppimispolulla](../README.md#your-learning-path).

**Valinnainen polku:** Tutustu
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) tai
palaa [oppimispolulle](../README.md#your-learning-path).

MCP Appsin avulla palvelin voi tarjota työkalun
tuloksen rinnalla interaktiivisen käyttöliittymän. Yhteensopiva isäntä voi näyttää käyttöliittymän, jolloin oppija voi työskennellä
tuloksen kanssa rakentamatta erillistä käyttöliittymää.

## Yleiskatsaus

Tämä oppitunti esittelee MCP Apps -laajennuksen ja näyttää, miten rakennetaan ja
kokeillaan yksinkertaista sovellusta yhteensopivassa isännässä.

## Oppimistavoitteet

Suorita täydellinen TypeScript-esimerkki tiedostossa `code/typescript/my-app`, suorittamalla
`npm ci` ja sen jälkeen `npm test` kyseisestä hakemistosta. Testi rakentaa käyttöliittymän
ja käyttää virallista SDK-asiakasohjelmaa stdio-yhteyden kautta jokaisen työkalun kutsumiseen ja jokaisen resurssin lukemiseen. Esimerkeissä käytetään modulaarista SDK-versiota 2.4.0, MCP Apps -laajennusta 2.0.4
sekä protokollaa
ja protokollaa `2026-07-28`.

Tämän oppitunnin päätteeksi osaat:

- Selittää, mitä MCP Apps tarkoittaa.
- Kertoa, milloin MCP Appsia kannattaa käyttää.
- Rakentaa ja integroida omia MCP Apps -sovelluksia.

## MCP Apps – miten se toimii

MCP Appsin ideana on tarjota vastaus, joka on käytännössä renderöitävä komponentti. Tällainen komponentti voi sisältää sekä visuaalisia elementtejä että vuorovaikutteisia toimintoja, kuten painikkeiden napsautuksia ja käyttäjän syötteitä. Aloitetaan palvelinpuolelta ja MCP-palvelimestamme. MCP App -komponentin luomiseksi sinun on luotava työkalu ja sovellusresurssi. Nämä kaksi osaa yhdistetään resourceUri-arvolla. 
Alla olevat katkelmat havainnollistavat osia; katso
[täydellisestä esimerkistä](./code/typescript/README.md) kaikki tuonnit, resurssien
rekisteröinnit ja käynnistysohjeet.

Tässä on esimerkki. Katsotaan, mitä kaikkea siihen kuuluu ja mitä eri osat tekevät:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Tämä kaavio kuvaa komponentin ja sen logiikan luomisen arkkitehtuuria.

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

Seuraavaksi kuvataan tausta- ja käyttöliittymäpuolen vastuut.

### Taustajärjestelmä

Tässä on kaksi asiaa, jotka meidän on tehtävä:

- Rekisteröidä työkalut, joiden kanssa haluamme olla vuorovaikutuksessa.
- Määrittää komponentti. 

**Työkalun rekisteröinti**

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

Edeltävä koodi kuvaa toimintaa: siinä tuodaan saataville työkalu nimeltä `get-time`. Se ei ota syötteitä, mutta tuottaa nykyisen ajan. Voimme kuitenkin määrittää `inputSchema` työkaluille, joiden on voitava vastaanottaa käyttäjän syötteitä. 

**Komponentin rekisteröinti**

Samassa tiedostossa meidän on myös rekisteröitävä komponentti:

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

Huomaa, että mainitsemme `resourceUri` komponentin yhdistämiseksi sen työkaluihin. Huomionarvoinen on myös takaisinkutsufunktio, joka lataa käyttöliittymätiedoston ja palauttaa komponentin.

### Komponentin käyttöliittymä

Taustajärjestelmän tavoin tässäkin on kaksi osaa:

- Pelkkää HTML:ää käyttävä käyttöliittymä.
- Koodi, joka käsittelee tapahtumia ja määrittää, mitä tehdään esimerkiksi työkalukutsujen tai pääikkunaan lähetettävien viestien yhteydessä.

**Käyttöliittymä**

Katsotaan käyttöliittymää.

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

**Tapahtumien kytkentä**

Viimeinen osa on tapahtumien kytkentä. Se tarkoittaa, että tunnistamme, mitkä käyttöliittymän osat tarvitsevat tapahtumankäsittelijöitä ja mitä tehdään, kun tapahtumia syntyy:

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

Kuten yllä olevasta näet, tämä on tavallista koodia DOM-elementtien kytkemiseen tapahtumiin. Huomionarvoista on kutsu `callServerTool` joka päätyy kutsumaan taustajärjestelmän työkalua.

## Isännät, jotka tukevat MCP Appsia tai eivät tue sitä

MCP Apps on valinnainen, vakaa laajennus nimeltä `io.modelcontextprotocol/ui`.
Sitä tukeva isäntä ilmoittaa laajennuksen
`io.modelcontextprotocol/clientCapabilities` jokaisessa pyynnössä. Laajennusten
[yleiskatsauksessa](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ohjeistetaan käsittelemään pois jätettyä laajennusta tuen puuttumisena. Lisäksi siinä todetaan, että käyttöliittymää sisältäviä työkaluja tarjoavan palvelimen pitäisi silti palauttaa mielekästä tekstisisältöä asiakkaille, jotka
eivät tue käyttöliittymälaajennusta.
eivät tue käyttöliittymälaajennusta.

| Vaihe | Isäntä, joka ilmoittaa `io.modelcontextprotocol/ui` | Isäntä, jolta laajennus puuttuu |
| --- | --- | --- |
| Työkalujen luettelointi | Lukee `_meta.ui.resourceUri` ja voi esiladata `ui://` resurssin. | Näkee tavallisen työkalun, eikä käyttöliittymän metatiedoista ole sille hyötyä. |
| Työkalun kutsuminen | Renderöi käyttöliittymäresurssin yleensä eristetyssä iframe-kehyksessä, jossa käytetään `_meta.ui.csp`-käytäntöjä, ja välittää tuloksen käyttöliittymälle. | Näyttää vain työkalun `content`— esimerkiksi aika-arvon, jonka `get-time`. |
| Jatkotoiminnot | Sovellus kutsuu `callServerTool()` isännän kautta. | Malli tai käyttäjä kutsuu työkaluja suoraan. |
| Mitä palvelin voi olettaa | Vain sen, että laajennuksesta on ilmoitettu. Isäntä voi silti päättää olla renderöimättä käyttöliittymää. | Ei mitään renderöinnistä. Tekstituloksen on oltava ymmärrettävä sellaisenaan. |

Jokainen tämän oppitunnin esimerkin työkalu palauttaa tekstimuotoisen tuloksen, joten esimerkki toimii myös
isännässä, joka ei pysty renderöimään käyttöliittymää. Esimerkin
[palvelintesti](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) käyttää tavallista SDK-asiakasohjelmaa,
joka ei ilmoita käyttöliittymälaajennuksen tuesta, kutsuu jokaista työkalua ja tarkistaa kunkin tuloksen tekstin. Käytännössä älä sijoita tietoja vain käyttöliittymään äläkä
älä myöskään sijoita tietoja vain käyttöliittymään äläkä
pidä protokollan `2026-07-28` tukea MCP Apps -tukena; tarkista sen sijaan
ilmoitettu laajennus.

## Käyttäjän syötteiden käsittely

Tähän mennessä olemme nähneet komponentin, jossa on painike, jonka napsauttaminen kutsuu työkalua. Katsotaan, voimmeko lisätä muita käyttöliittymäelementtejä, kuten syötekentän, ja lähettää argumentteja työkalulle. Toteutetaan usein kysyttyjen kysymysten (FAQ) toiminto. Sen pitäisi toimia näin:

- Käyttöliittymässä pitäisi olla painike ja syötekenttä, johon käyttäjä kirjoittaa hakusanan, esimerkiksi ”Shipping”. Tämän pitäisi kutsua taustajärjestelmän työkalua, joka etsii FAQ-tiedoista.
- Työkalu, joka tukee mainittua FAQ-hakua.

Lisätään ensin tarvittava tuki taustajärjestelmään:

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

Tässä näemme, miten täytämme `inputSchema` ja annamme sille `zod` skeeman seuraavasti:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Yllä olevassa skeemassa määritämme, että syöteparametrin nimi on `query` ja että se on valinnainen, oletusarvona ”shipping”. 

Selvä, siirrytään seuraavaksi tiedostoon *mcp-app.html* katsomaan, millainen käyttöliittymä meidän on luotava:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Näkyvä selite kertoo, mitä syötetään. Kytketään seuraavaksi tapahtumat tiedostossa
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

Yllä olevassa koodissa:

- Luodaan viittaukset vuorovaikutteisiin käyttöliittymäelementteihin.
- Käsitellään painikkeen napsautus, poimitaan syötekentän arvo ja kutsutaan myös `app.callServerTool()` arvoilla `name` ja `arguments` jossa jälkimmäinen välittää `query` arvona. 

Kun kutsut `callServerTool` se lähettää viestin pääikkunaan, joka puolestaan kutsuu MCP-palvelinta.

### Kokeile

Kun kokeilet tätä, näet seuraavan näkymän:
Nämä kuvat havainnollistavat esimerkkiä; isäntien käyttöliittymät voivat vaihdella.

![FAQ-hakukenttä, latausilmoitus ja Get FAQ Response -painike](../../../../translated_images/fi/faq.f78abe6b2cc68c83.webp)

ja tässä kokeilemme sitä syötteellä ”warranty”

![Warranty-haku, jossa näkyy vastaus yhden vuoden takuusta ja palvelimen aika](../../../../translated_images/fi/faq-input.3e276f1c3d7e061e.webp)

Suorita tämä koodi siirtymällä osioon [Koodiosio](./code/README.md)

## Testaaminen Visual Studio Codessa

Kun esimerkkipalvelin on käynnissä, valitse **Copilot** VS Code -istunnon
kohteeksi. Suorita **MCP: Add Server**, valitse **HTTP**, ja anna
`http://127.0.0.1:3001/mcp`. Nimeä palvelin ja valitse sitten **Global** >
**Copilot Global**. Tarkista luottamuskehotteet ennen niiden hyväksymistä. Katso
[määritysoppaasta](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
tietoja muista määrityskohteista.

Pyydä isäntää käyttämään `get-faq` ja tarkastele työkalukutsun tietoja. Mallin
valinta ja isännän käyttöliittymä voivat vaihdella:

![VS Code pyytää lupaa Search FAQ -työkalun suorittamiseen.](../../../../translated_images/fi/vscode-run.16cbab9436499f32.webp)

Isäntä voi esimerkiksi renderöidä FAQ-käyttöliittymän:

![FAQ-käyttöliittymä VS Codessa, jossa näkyy takuuta koskeva vastaus.](../../../../translated_images/fi/vscode-ui.f2771dcfce25ca0f.webp)

## Tehtävä

Toteuta kivi-paperi-sakset-peli. Sen tulisi sisältää seuraavat osat:

Käyttöliittymä:

- alasvetovalikko, jossa on vaihtoehdot
- painike valinnan lähettämiseen
- tunniste, joka näyttää, kuka valitsi mitä ja kuka voitti

Palvelin:

- sen tulee sisältää kivi-paperi-sakset-työkalu, joka ottaa syötteenä arvon ”choice”. Sen tulee myös arpoa tietokoneen valinta ja määrittää voittaja

## Ratkaisu

[Ratkaisu](./assignment/README.md)

## Yhteenveto

MCP Appsin avulla palvelin voi tarjota käyttöliittymän datansa rinnalla. Isäntä voi
näyttää käyttöliittymän iframe-kehyksessä ja välittää sen viestit palvelimelle.
JavaScript- ja React-kirjastot auttavat hallitsemaan tätä viestintää.

## Tärkeimmät opit

Opit seuraavaa:

- MCP Apps on uusi standardi, josta voi olla hyötyä, kun haluat toimittaa sekä dataa että käyttöliittymäominaisuuksia.
- Isännät voivat eristää sovellusten käyttöliittymät iframe-kehykseen. Pelkkä eristäminen ei
  kuitenkaan korvaa sovelluksen, sen käyttöoikeuksien ja isännän tietoturvakontrollien tarkistamista.

## Testaa ymmärrystäsi

Riittääkö sovelluksen sijoittaminen iframe-kehykseen tekemään siitä turvallisen käyttää? Ei. Tarkista myös
sovellus, käyttöoikeudet, viestien käsittely ja isännän tietoturvakontrollit.

## Seuraavaksi

Palaa kohtaan [oppimispolku](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->