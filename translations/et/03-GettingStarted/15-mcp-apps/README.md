# MCP Apps

See õppetund käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Edasijõudnutele; valikuline. **Planeeritud kestus:** 60–120 minutit, millele ei lisandu
seadistamise aeg. **Eeldus:** Serveri loomine ja testimine
[põhiõpperajal](../README.md#your-learning-path).

**Valikuline õpperada:** Tutvuge
[MRTR-i päringuga](../../05-AdvancedTopics/mcp-protocol-features/README.md) või
naaske [õpperajale](../README.md#your-learning-path).

MCP Apps võimaldab serveril pakkuda interaktiivset kasutajaliidest koos tööriista
tulemusega. Ühilduv host saab kasutajaliidese kuvada, nii et õppija saab tulemusega
töötada ilma eraldi kasutajaliidest loomata.

## Ülevaade

Selles õppetunnis tutvustatakse MCP Appsi laiendust ning näidatakse, kuidas luua ja
proovida lihtsat rakendust ühilduvas hostis.

## Õpieesmärgid

Täieliku TypeScripti näidise jaoks failis `code/typescript/my-app`, käivitage
`npm ci` ja seejärel `npm test` sellest kataloogist. Test koostab kasutajaliidese
ning kasutab ametlikku SDK klienti üle stdio, et kutsuda kõiki tööriistu ja lugeda kõiki
ressursse. Näidistes kasutatakse modulaarset SDK versiooni 2.4.0, MCP Appsi laiendust 2.0.4
ja protokolli `2026-07-28`.

Selle õppetunni lõpuks oskate:

- Selgitada, mis on MCP Apps.
- Öelda, millal MCP Appsi kasutada.
- Luua ja integreerida oma MCP Apps-rakendusi.

## MCP Apps – kuidas see töötab

MCP Appsi mõte on anda vastus, mis on sisuliselt renderdatav komponent. Sellisel komponendil võib olla nii visuaalne külg kui ka interaktiivsus, näiteks nupuvajutused, kasutaja sisestatud andmed ja muu. Alustame serveripoolsest osast ja meie MCP serverist. MCP Appsi komponendi loomiseks tuleb luua nii tööriist kui ka rakenduse ressurss. Need kaks osa ühendatakse resourceUri abil. 
Allolevad fragmendid näitavad vajalikke osi; kõigi importide, ressursside
[registreerimise ja käivitusjuhiste jaoks kasutage](./code/typescript/README.md) täielikku näidist, mis sisaldab kõiki importimisi, ressursside
registreerimisi ja käivitusjuhiseid.

Siin on näide. Proovime kujutada, mida see hõlmab ja mis on eri osade ülesanne:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

See joonis kirjeldab komponendi ja selle loogika loomise arhitektuuri.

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

Kirjeldame nüüd taustaprogrammi ja kasutajaliidese vastutusalasid.

### Taustaprogramm

Siin tuleb teha kaks asja:

- Registreerida tööriistad, millega soovime suhelda.
- Määratleda komponent. 

**Tööriista registreerimine**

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

Eelnev kood kirjeldab käitumist ja avaldab tööriista nimega `get-time`. See ei võta sisendit, kuid tagastab praeguse kellaaja. Tööriistade jaoks, mis peavad saama kasutaja sisendit vastu võtta, saame määratleda ka `inputSchema` . 

**Komponendi registreerimine**

Samas failis tuleb registreerida ka komponent:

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

Pange tähele, et mainime `resourceUri` komponendi ja selle tööriistade ühendamiseks. Tähelepanu väärib ka tagasihelistusfunktsioon, mis laadib kasutajaliidese faili ja tagastab komponendi.

### Komponendi kasutajaliides

Nagu taustaprogrammi puhul, on ka siin kaks osa:

- Puhas HTML-is kirjutatud kasutajaliides.
- Kood, mis käsitleb sündmusi ja määrab, mida nendega teha, näiteks tööriistu kutsuda või ülemaknale sõnumeid saata.

**Kasutajaliides**

Vaatame kasutajaliidest.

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

**Sündmuste ühendamine**

Viimane osa on sündmuste ühendamine. See tähendab, et määrame, millised kasutajaliidese osad vajavad sündmusekäsitlejaid ja mida sündmuste korral teha:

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

Nagu ülal näha, on see tavaline kood DOM-elementide sündmustega sidumiseks. Märkimist väärib kutse `callServerTool` , mis kutsub taustaprogrammis tööriista.

## MCP Appsi toega ja toeta hostid

MCP Apps on valikuline stabiilne laiendus nimega `io.modelcontextprotocol/ui`.
Seda toetav host reklaamib laiendust igas
`io.modelcontextprotocol/clientCapabilities` päringus. Ülevaade
[laiendustest](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ütleb, et väljajäetud laiendust tuleb käsitada toetamata laiendusena ning et kasutajaliidest täiustavaid
tööriistu pakkuv server peaks siiski tagastama tähendusliku tekstisisu klientidele, kes
kasutajaliidese laiendust ei toeta.

| Samm | Laiendust reklaamiv host `io.modelcontextprotocol/ui` | Ilma laienduseta host |
| --- | --- | --- |
| Tööriistade loetlemine | Loeb `_meta.ui.resourceUri` ja võib ressursi `ui://` eellaadida. | Näeb tavalist tööriista ega saa kasutajaliidese metaandmeid kasutada. |
| Tööriista kutsumine | Renderdab kasutajaliidese ressursi, tavaliselt liivakastiga iframe'is, mis rakendab `_meta.ui.csp`ning edastab tulemuse sellele. | Kuvab ainult tööriista `content`tulemuse, näiteks ajastringi, mille tagastab `get-time`. |
| Järeltegevused | Rakendus kutsub `callServerTool()` hosti kaudu. | Mudel või kasutaja kutsub tööriistu otse. |
| Mida server võib eeldada | Ainult seda, et laiendust reklaamiti. Host võib siiski otsustada, et ei renderda seda. | Renderdamise kohta ei saa midagi eeldada. Tekstitulemus peab olema iseseisvalt arusaadav. |

Kõik selle õppetunni näidise tööriistad tagastavad tekstitulemuse, nii et need töötavad endiselt
hostis, mis ei suuda kasutajaliidest renderdada. Näidise
[serveritest](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) kasutab tavalist SDK klienti,
mis ei reklaami kasutajaliidese laiendust, kutsub kõiki tööriistu ja kontrollib igas tulemuses olevat teksti.
Hea tava on mitte panna teavet ainult kasutajaliidesesse ning
mitte pidada protokolli toe olemasolu `2026-07-28` MCP Appsi toeks; kontrollige selle asemel reklaamitud
laiendust.

## Kasutaja sisendi käsitlemine

Seni nägime nuppudega komponenti, mis kutsub nupuvajutuse korral tööriista. Vaatame, kas saame lisada rohkem kasutajaliidese elemente, näiteks sisestusvälja, ja saata tööriistale argumente. Rakendame KKK otsingu. See peaks töötama järgmiselt:

- Seal peaks olema nupp ja sisestuselement, kuhu kasutaja kirjutab otsitava märksõna, näiteks „Shipping“. See peaks kutsuma taustaprogrammis tööriista, mis otsib KKK andmetest.
- Tööriist, mis toetab kirjeldatud KKK otsingut.

Lisame esmalt taustaprogrammi vajaliku toe:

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

Siin näeme, kuidas täidame `inputSchema` ja määrame sellele `zod` skeemi järgmiselt:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Ülaltoodud skeemis määratleme sisendparameetri nimega `query` ning määrame, et see on valikuline ja selle vaikeväärtus on „shipping“. 

Olgu, liigume edasi faili *mcp-app.html* juurde, et vaadata, millise kasutajaliidese peame looma:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Nähtav silt kirjeldab sisestusvälja. Järgmisena ühendame sündmused failis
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

Ülaltoodud koodis teeme järgmist:

- Loome viited interaktiivsetele kasutajaliidese elementidele.
- Käsitleme nupuvajutust, loeme sisestuselemendi väärtuse ja kutsume samuti `app.callServerTool()` koos parameetritega `name` ja `arguments` millest viimane edastab `query` väärtusena. 

Kui kutsute `callServerTool` siis saadetakse sõnum ülemaknale ja see omakorda kutsub MCP serveri.

### Proovige järele

Kui nüüd järele proovite, peaksite nägema järgmist:
Need pildid illustreerivad näidet; hostide kasutajaliidesed võivad erineda.

![KKK päringuväli laadimisteatega ja nupp „Get FAQ Response“](../../../../translated_images/et/faq.f78abe6b2cc68c83.webp)

ja siin proovime seda sisendiga „warranty“

![Garantiipäring, milles kuvatakse vastus üheaastase garantii ja serveri aja kohta](../../../../translated_images/et/faq-input.3e276f1c3d7e061e.webp)

Selle koodi käivitamiseks minge jaotisse [Kood](./code/README.md)

## Testimine Visual Studio Code'is

Kui näidisserver töötab, valige **Copilot** VS Code'i seansi
sihtmärgiks. Käivitage **MCP: Add Server**, valige **HTTP**, ja sisestage
`http://127.0.0.1:3001/mcp`. Andke serverile nimi ja seejärel valige **Global** >
**Copilot Global**. Vaadake kõik usalduspäringud enne nõustumist üle. Teiste konfiguratsiooni sihtkohtade kohta lugege
[konfiguratsiooni juhendist](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

Paluge hostil kasutada `get-faq` ja uurige tööriistakutse üksikasju. Mudeli
valik ja hosti kasutajaliides võivad erineda:

![VS Code küsib luba tööriista Search FAQ käivitamiseks.](../../../../translated_images/et/vscode-run.16cbab9436499f32.webp)

Näiteks võib host renderdada KKK kasutajaliidese:

![KKK kasutajaliides VS Code'is, kus kuvatakse garantiivastus.](../../../../translated_images/et/vscode-ui.f2771dcfce25ca0f.webp)

## Ülesanne

Looge kivi-paber-käärid-mäng, mis koosneb järgmistest osadest:

Kasutajaliides:

- rippmenüü valikutega
- nupp valiku esitamiseks
- silt, mis näitab, kes mida valis ja kes võitis

Server:

- serveris peaks olema kivi-paber-käärid-tööriist, mis võtab sisendiks „choice“. Samuti peaks see valima arvuti käigu ja selgitama välja võitja

## Lahendus

[Lahendus](./assignment/README.md)

## Kokkuvõte

MCP Apps võimaldab serveril pakkuda kasutajaliidest koos andmetega. Host saab
kuvada kasutajaliidese iframe'is ja edastada selle sõnumid serverile.
JavaScripti ja Reacti teegid aitavad seda suhtlust hallata.

## Peamised järeldused

Õppisite järgmist:

- MCP Apps on uus standard, millest võib olla kasu, kui soovite pakkuda nii andmeid kui ka kasutajaliidese võimalusi.
- Hostid saavad rakenduste kasutajaliideseid iframe'is isoleerida. Isoleerimine üksi ei
  asenda rakenduse, selle õiguste ega hosti turvakontrollide ülevaatamist.

## Kontrollige oma arusaamist

Kas rakenduse paigutamine iframe'i muudab selle iseenesest usaldusväärseks? Ei. Vaadake üle
ka rakendus, õigused, sõnumite käsitlemine ja hosti turvakontrollid.

## Edasi

Naaske [õpperajale.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->