# MCP Apps

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha juu; si lazima. **Makadirio ya muda:** dakika 60–120, bila kujumuisha
usanidi. **Sharti la awali:** Jenga na ujaribu seva katika
[njia kuu ya kujifunza](../README.md#your-learning-path).

**Njia ya hiari:** Chunguza
[Uibushaji wa MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) au
rudi kwenye [njia ya kujifunza](../README.md#your-learning-path).

MCP Apps huruhusu seva kutoa kiolesura shirikishi pamoja na zana
inayotoa matokeo. Mwenyeji anayeoana anaweza kuonyesha kiolesura hicho, ili mwanafunzi aweze kufanya kazi
na matokeo bila kujenga kiolesura tofauti cha mbele.

## Muhtasari

Somo hili linatanguliza kiendelezi cha MCP Apps na kuonyesha jinsi ya kuunda na
kujaribu programu rahisi katika mwenyeji unaooana.

## Malengo ya Kujifunza

Kwa sampuli kamili ya TypeScript iliyo katika `code/typescript/my-app`, endesha
`npm ci` ikifuatiwa na `npm test` kutoka kwenye saraka hiyo. Jaribio huunda UI
na hutumia mteja rasmi wa SDK kupitia stdio kuita kila zana na kusoma kila
rasilimali. Sampuli hutumia modular SDK 2.4.0, kiendelezi cha MCP Apps 2.0.4,
na itifaki `2026-07-28`.

Mwisho wa somo hili, utaweza:

- Elezea MCP Apps ni nini.
- Wakati wa kutumia MCP Apps.
- Jenga na unganisha MCP Apps zako mwenyewe.

## MCP Apps - inavyofanya kazi

Wazo la MCP Apps ni kutoa jibu ambalo kimsingi ni kijenzi kitakachoonyeshwa. Kijenzi kama hicho kinaweza kuwa na mwonekano na mwingiliano, kwa mfano, mibofyo ya vitufe, ingizo la mtumiaji na mengineyo. Hebu tuanze upande wa seva na MCP Server yetu. Ili kuunda kijenzi cha MCP App, unahitaji kuunda zana na pia rasilimali ya programu. Sehemu hizi mbili huunganishwa kupitia resourceUri. 
Vipande vilivyo hapa chini vinaonyesha sehemu zake; tumia
[mfano kamili](./code/typescript/README.md) kwa uingizaji wote, usajili wa rasilimali
na maelekezo ya kuanzisha.

Hapa kuna mfano. Tujaribu kuona kinachohusika na ni sehemu gani inafanya kazi gani:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Muonekano huu unaelezea usanifu wa kuunda kipengele na mantiki yake.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Sajili zana: registerAppTool()"]
    C["Sajili rasilimali ya kipengele: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Weka UI ya MCP App| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["Kiolesura cha mtumiaji: mcp-app.html"]
    EH["Wachakata matukio: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Bonyeza husababisha simu ya zana ya seva| T
  T -->|Data ya matokeo ya zana| EH
  EH -->|Tuma ujumbe kwa ukurasa wa mzazi| H
```

Tujaribu kuelezea majukumu ya sehemu ya nyuma na mbele kwa mtiririko.

### Sehemu ya nyuma

Kuna mambo mawili tunahitaji kuyatimiza hapa:

- Kurejesha zana tunazotaka kushirikiana nazo.
- Kuelezea kipengele.

**Kurejesha zana**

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

Msimbo uliotangulia unaelezea tabia, ambapo unaonyesha zana inayoitwa `get-time`. Haina pembejeo yoyote lakini hatimaye hutengeneza wakati wa sasa. Tuna uwezo wa kufafanua `inputSchema` kwa zana ambapo tunahitaji kupokea maingizo ya mtumiaji.

**Kurejesha kipengele**

Katika faili hiyo hiyo, pia tunahitaji kurejesha kipengele:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Sajili rasilimali, ambayo inarudisha HTML/JavaScript iliyounganishwa kwa UI.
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

Angalia jinsi tunavyotaja `resourceUri` kuunganisha kipengele na zana zake. Kinachovutia pia ni callback ambapo tunapakia faili ya UI na kurudisha kipengele.

### Sehemu ya mbele ya kipengele

Kama sehemu ya nyuma, hapa kuna sehemu mbili:

- Sehemu ya mbele imeandikwa kwa HTML safi.
- Msimbo unaoshughulikia matukio na ni nini kifanyike, mfano, kupiga simu zana au kutuma ujumbe kwa dirisha la mzazi.

**Kiolesura cha mtumiaji**

Tazama kiolesura cha mtumiaji.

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

**Kuweka mtiririko wa matukio**

Sehemu ya mwisho ni kuweka mtiririko wa matukio. Hii inamaanisha tunatambua ni sehemu gani katika UI yetu inahitaji mshitishaji wa matukio na ni nini kifanyike ikiwa matukio yatafanyika:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Pata marejeleo ya sehemu
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Unda mfano wa programu
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Shughulikia matokeo ya chombo kutoka kwa seva. Weka kabla ya `app.connect()` ili kuepuka
// kukosa matokeo ya awali ya chombo.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Sanidi kitufe cha kubonyeza
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` inaruhusu UI kuomba data mpya kutoka kwa seva
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Unganisha na mwenyeji
app.connect();
```

Kama unavyoona kutoka hapo juu, huu ni msimbo wa kawaida wa kuunganisha vipengele vya DOM kwa matukio. Kinachostahili kutajwa ni simu kwa `callServerTool` ambayo hatimaye inaita zana upande wa nyuma.

## Wapangishaji wenye na wasio na usaidizi wa MCP Apps

MCP Apps ni kiendelezi cha hiari na thabiti kinachoitwa `io.modelcontextprotocol/ui`.
Mwenyeji anayekiunga mkono hutangaza kiendelezi hicho katika
`io.modelcontextprotocol/clientCapabilities` kwa kila ombi.
[muhtasari wa viendelezi](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
inasema kwamba kiendelezi kilichoachwa kinapaswa kuchukuliwa kuwa hakitumiki, na kwamba seva inayotoa
zana zilizoboreshwa kwa UI bado inapaswa kurudisha maudhui ya maandishi yenye maana kwa wateja ambao
hawatumii kiendelezi cha UI.

| Hatua | Mwenyeji anayetangaza `io.modelcontextprotocol/ui` | Mwenyeji asiye na kiendelezi |
| --- | --- | --- |
| Kuorodhesha zana | Husoma `_meta.ui.resourceUri` na huenda akapakia mapema `ui://` rasilimali. | Huona zana ya kawaida na hana matumizi ya metadata ya UI. |
| Kuita zana | Hutoa rasilimali ya UI, kwa kawaida katika iframe iliyowekwa kwenye sandbox inayotumia `_meta.ui.csp`, na kupitisha matokeo kwake. | Huonyesha tu zana ya `content`, kama vile mfuatano wa saa kutoka `get-time`. |
| Hatua za kufuatia | Programu huita `callServerTool()` kupitia mwenyeji. | Modeli au mtumiaji huita zana moja kwa moja. |
| Kile ambacho seva inaweza kudhani | Ni kwamba tu kiendelezi kilitangazwa. Mwenyeji bado anaweza kuamua kutokionyesha. | Hakuna chochote kuhusu uonyeshaji. Matokeo ya maandishi lazima yajitegemee. |

Kila zana katika mfano wa somo hili hurejesha matokeo ya maandishi, kwa hiyo bado hufanya kazi katika
mwenyeji asiyeweza kuonyesha kiolesura. Mfano una
[jaribio la seva](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) linalotumia mteja wa SDK wa kawaida
ambaye hatangazi kiendelezi cha UI, huita kila zana, na hukagua maandishi
katika kila matokeo. Kama zoezi, usiweke taarifa kwenye kiolesura pekee, na
usichukulie usaidizi wa itifaki `2026-07-28` kuwa usaidizi wa MCP Apps; kagua kiendelezi
kilichotangazwa badala yake.

## Kushughulikia maingizo ya mtumiaji

Hadi sasa, tumeona kipengele chenye kitufe ambacho kinapobonyezwa huita zana. Tujaribu kuongeza vipengele zaidi vya UI kama fomu ya kuingiza na tuone kama tunaweza kutuma hoja kwa zana. Tutawekeza kipengele cha FAQ. Hivi ndivyo kinavyopaswa kufanya kazi:

- Kuwe na kitufe na kipengele cha kuingiza ambapo mtumiaji anaandika neno muhimu la kutafuta mfano "Shipping". Hii inapaswa kuita zana upande wa nyuma inayofanya utafutaji katika data ya FAQ.
- Zana inayounga mkono utafutaji wa FAQ ulioelezwa.

Tuweke msaada unaohitajika kwanza upande wa nyuma:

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

Kinachojitokeza hapa ni jinsi tunavyojaza `inputSchema` na kumpa skimu ya `zod` kama ifuatavyo:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Katika skimu hiyo tunatangaza kuwa tuna pembi la ingizo linaloitwa `query` na kwamba ni hiari na linalo thamani ya msingi "shipping".

Sawa, tuendelee kwa *mcp-app.html* kuona UI tunazohitaji kuunda kwa hili:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Lebo inayoonekana hutambua ingizo. Kisha, unganisha matukio katika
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

Katika msimbo uliotangulia:

- Tunaumba rejea kwa vipengele vya UI vinavyoshirikiana.
- Tunashughulikia bonyeza la kitufe kuchambua thamani ya kipengele cha kuingiza na pia tunaiga `app.callServerTool()` na `name` na `arguments` ambapo hii ya mwisho inapita `query` kama thamani.

Kinachotokea hasa unapopiga `callServerTool` ni kwamba hutuma ujumbe kwa dirisha la mzazi na dirisha hilo hatimaye huita MCP Server.

### Jaribu

Tukijaribu hili, sasa tunapaswa kuona yafuatayo:
Picha hizi zinaonyesha mfano; violesura vya seva pangishi vinaweza kutofautiana.

![Sehemu ya swali la FAQ yenye jibu linalopakia na kitufe cha Kupata Jibu la FAQ](../../../../translated_images/sw/faq.f78abe6b2cc68c83.webp)

hapa ni pale tunapojaribu na maingizo kama "warranty"

![Swali kuhusu dhamana linaloonyesha jibu la dhamana ya mwaka mmoja na muda wa seva](../../../../translated_images/sw/faq-input.3e276f1c3d7e061e.webp)

Ili kuendesha msimbo huu, nenda kwenye [Code section](./code/README.md)

## Kupima katika Visual Studio Code

Wakati seva ya mfano inaendelea, chagua **Copilot** kama lengwa la kipindi cha VS Code
lengwa. Endesha **MCP: Add Server**, chagua **HTTP**, na uweke
`http://127.0.0.1:3001/mcp`. Ipe seva jina, kisha uchague **Global** >
**Copilot Global**. Kagua vidokezo vyovyote vya uaminifu kabla ya kuvikubali. Tazama
[marejeleo ya usanidi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kwa maeneo mengine ya usanidi.

Mwombe mwenyeji atumie `get-faq` na ukague maelezo ya mwito wa zana. Kwa upande wa modeli,
chaguo na kiolesura cha mwenyeji vinaweza kutofautiana:

![VS Code inaomba ruhusa ya kutumia zana ya Search FAQ.](../../../../translated_images/sw/vscode-run.16cbab9436499f32.webp)

Kwa mfano, seva pangishi inaweza kuonyesha kiolesura cha Maswali Yanayoulizwa Mara kwa Mara:

![Kiolesura cha Maswali Yanayoulizwa Mara kwa Mara katika VS Code kinachoonyesha jibu kuhusu dhamana.](../../../../translated_images/sw/vscode-ui.f2771dcfce25ca0f.webp)

## Mtihani

Tengeneza mchezo wa rock paper scissor. Inapaswa kuwa na mambo yafuatayo:

UI:

- orodha ya kushuka na chaguzi
- kitufe cha kuwasilisha chaguo
- lebo inayoonyesha nani alichagua nini na nani alishinda

Seva:

- inapaswa kuwa na zana ya rock paper scissor ambayo hupokea "choice" kama pembejeo. Inapaswa pia kuonyesha chaguo la kompyuta na kuamua mshindi

## Suluhisho

[Suluhisho](./assignment/README.md)

## Muhtasari

MCP Apps huruhusu seva kutoa kiolesura pamoja na data yake. Programu mwenyeji inaweza
kuonyesha kiolesura katika iframe na kusambaza ujumbe wake kwa seva.
Maktaba za JavaScript na React husaidia kudhibiti mawasiliano hayo.

## Muhimu Kujifunza

Hivi ndivyo ulivyofundishwa:

- MCP Apps ni kiwango kipya ambacho kinaweza kuwa na manufaa unapotaka kusambaza data na vipengele vya kiolesura.
- Kutenga pekee hakuchukui nafasi ya
  kukagua programu, ruhusa zake, na vidhibiti vya usalama vya mwenyeji.

## Angalia uelewa wako

Je, kuweka programu kwenye iframe pekee kunafanya iwe salama kuiamini? Hapana. Kagua
programu, ruhusa, ushughulikiaji wa ujumbe, na vidhibiti vya usalama vya seva pangishi pia.

## Nini Kifuatacho

Rudi kwenye [njia ya kujifunza](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->