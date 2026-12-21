# MCP Aplikacije

Ta lekcija se nanaša na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Napredno; neobvezno. **Ocena trajanja:** 60–120 minut, brez
nastavitve. **Predpogoj:** Izdelajte in preizkusite strežnik v
[osnovni učni poti](../README.md#your-learning-path).

**Izbirna pot:** Raziščite
[eliciranje MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) ali
vrnite se na [učno pot](../README.md#your-learning-path).

MCP Apps strežniku omogoča, da ponudi interaktivni vmesnik ob orodju
in njegovem rezultatu. Združljiv gostitelj lahko prikaže ta vmesnik, zato lahko učenec dela
z rezultatom, ne da bi moral izdelati ločen uporabniški vmesnik.

## Pregled

Ta lekcija predstavi razširitev MCP Apps in pokaže, kako zgraditi in
preizkusiti preprosto aplikacijo v združljivem gostitelju.

## Cilji učenja

Za celoten vzorec TypeScript v `code/typescript/my-app`, zaženite
`npm ci` nato `npm test` iz tega imenika. Preizkus zgradi uporabniški vmesnik
in uporablja uradnega odjemalca SDK prek stdio za klicanje vsakega orodja in branje vsakega
vira. Vzorci uporabljajo modularni SDK 2.4.0, razširitev MCP Apps 2.0.4,
in protokol `2026-07-28`.

Na koncu te lekcije boste znali:

- Razložiti, kaj so MCP Aplikacije.
- Kdaj uporabljati MCP Aplikacije.
- Izdelati in integrirati svoje MCP Aplikacije.

## MCP Aplikacije - kako delujejo

Ideja aplikacij MCP Apps je zagotoviti odgovor, ki je v bistvu komponenta za izris. Takšna komponenta lahko vključuje tako vizualne elemente kot interaktivnost, npr. klike gumbov, uporabniški vnos in drugo. Začnimo na strani strežnika in z našim strežnikom MCP. Če želite ustvariti komponento aplikacije MCP, morate ustvariti orodje in tudi vir aplikacije. Ti dve polovici sta povezani z resourceUri. 
Spodnji fragmenti ponazarjajo posamezne dele; uporabite
[celoten primer](./code/typescript/README.md) za vse uvoze, registracije virov
in navodila za zagon.

Tukaj je primer. Poskusimo vizualizirati, kaj vse je vključeno in kateri deli kaj počnejo:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ta vizualna predstavitev opisuje arhitekturo za ustvarjanje komponente in njene logike.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP strežnik]
    T["Registriraj orodja: registerAppTool()"]
    C["Registriraj vir komponent: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Nadrejena spletna stran]
    H[Gosteča aplikacija]
    IFRAME[Okvir IFrame]
    H -->|Vstavi MCP uporabniški vmesnik| IFRAME
  end

  subgraph Frontend[Frontend: MCP aplikacija znotraj IFrame]
    UI["Uporabniški vmesnik: mcp-app.html"]
    EH["Obdelovalci dogodkov: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Klik sproži klic orodja strežnika| T
  T -->|Podatki rezultata orodja| EH
  EH -->|Pošlji sporočilo nadrejeni strani| H
```

Poskusimo opisati odgovornosti za backend in frontend posebej.

### Backend

Tu moramo doseči dve stvari:

- Registrirati orodja, s katerimi želimo komunicirati.
- Definirati komponento.

**Registracija orodja**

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

Zgornja koda opisuje obnašanje, kjer razkriva orodje z imenom `get-time`. Ne sprejema vhodnih podatkov, ampak daje trenutno uro. Imamo možnost opredeliti `inputSchema` za orodja, kjer moramo sprejeti uporabniški vnos.

**Registracija komponente**

V isti datoteki moramo tudi registrirati komponento:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Registrirajte vir, ki vrne združeni HTML/JavaScript za uporabniški vmesnik.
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

Opazite, da omenjamo `resourceUri` za povezavo komponente z orodji. Zanimiv je tudi povratni klic, kjer naložimo datoteko UI in vrnemo komponento.

### Frontend komponente

Tako kot backend, ima tudi frontend dve področji:

- Frontend, napisan v čistem HTML-ju.
- Koda, ki obravnava dogodke in kaj storiti, npr. klic orodij ali pošiljanje sporočil nadrejenemu oknu.

**Uporabniški vmesnik**

Poglejmo si uporabniški vmesnik.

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

**Povezava dogodkov**

Zadnji del je povezava dogodkov. To pomeni, da identificiramo, kateri del v našem UI potrebuje obdelovalce dogodkov in kaj naj se zgodi, če so dogodki sproženi:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Pridobi reference elementov
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Ustvari instanco aplikacije
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Obdelaj rezultate orodja s strežnika. Nastavi pred `app.connect()`, da se izogneš
// zamujanju začetnega rezultata orodja.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Poveži klik gumba
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` omogoča uporabniškemu vmesniku, da zahteva sveže podatke s strežnika
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Poveži se z gostiteljem
app.connect();
```

Kot vidite zgoraj, je to običajna koda za povezavo DOM elementov z dogodki. Pomembno je omeniti klic `callServerTool`, ki na koncu pokliče orodje na backendu.

## Gostitelji s podporo za MCP Apps in brez nje

MCP Apps je neobvezna, stabilna razširitev z imenom `io.modelcontextprotocol/ui`.
Gostitelj, ki jo podpira, razširitev oglašuje v
`io.modelcontextprotocol/clientCapabilities` pri vsaki zahtevi. V
[pregledu razširitev](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
piše, da je treba izpuščeno razširitev obravnavati kot nepodprto in da mora strežnik, ki ponuja
orodja z izboljšanim uporabniškim vmesnikom, še vedno vrniti smiselno besedilno vsebino za odjemalce, ki
ne podpirajo razširitve uporabniškega vmesnika.

| Korak | Gostitelj, ki oglašuje `io.modelcontextprotocol/ui` | Gostitelj brez razširitve |
| --- | --- | --- |
| Naštevanje orodij | Bere `_meta.ui.resourceUri` in lahko vnaprej naloži `ui://` vir. | Vidi običajno orodje in ne potrebuje metapodatkov uporabniškega vmesnika. |
| Klicanje orodja | Upodobi vir uporabniškega vmesnika, običajno v izoliranem iframeu, ki uporabi `_meta.ui.csp`in mu nato posreduje rezultat. | Prikaže samo rezultat orodja `content`, na primer časovni niz iz `get-time`. |
| Nadaljnja dejanja | Aplikacija pokliče `callServerTool()` prek gostitelja. | Model ali uporabnik neposredno kliče orodja. |
| Kaj lahko strežnik predpostavlja | Samo to, da je bila razširitev oglaševana. Gostitelj se lahko še vedno odloči, da je ne bo upodobil. | Glede upodabljanja ničesar. Besedilni rezultat mora biti samostojen. |

Vsako orodje v vzorčni aplikaciji te lekcije vrne besedilni rezultat, zato deluje tudi v
gostitelju, ki ne more izrisati vmesnika. Vzorčni
[preizkus strežnika](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) uporablja navadnega odjemalca SDK
ki ne oglašuje razširitve uporabniškega vmesnika, pokliče vsako orodje in preveri besedilo
v vsakem rezultatu. Praktično pravilo je, da informacij ne vključujte samo v vmesnik in
ne obravnavajte podpore za protokol `2026-07-28` kot podpore za MCP Apps; namesto tega preverite
oglaševano razširitev.

## Delo z uporabniškim vnosom

Doslej smo videli komponento z gumbom, ki pri kliku kliče orodje. Oglejmo si, ali lahko dodamo več UI elementov, kot je polje za vnos, in pošljemo argumente orodju. Implementirajmo funkcionalnost FAQ. Tako naj bi delovalo:

- Naj bo gumb in vnosni element, kjer uporabnik vpiše ključno besedo za iskanje, na primer "Shipping". To naj kliče orodje na backendu, ki išče v FAQs.
- Orodje, ki podpira prej omenjeno iskanje v FAQ.

Najprej dodajmo potrebne podporne funkcije na backend:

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

Kar vidimo tukaj, je, kako zapolnimo `inputSchema` in mu damo `zod` shemo na sledeč način:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

V zgornji shemi smo opisali, da imamo vhodni parameter z imenom `query` in da je neobvezen z privzeto vrednostjo "shipping".

Dobro, pojdimo na *mcp-app.html*, da vidimo, kakšen UI moramo ustvariti za to:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Vidna oznaka določa vhod. Nato v datoteki povežite dogodke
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

V zgornji kodi:

- Ustvarimo reference na interaktivne UI elemente.
- Obdelamo klik gumba, da razberemo vrednost iz vhodnega elementa, prav tako kliče `app.callServerTool()` z `name` in `arguments`, pri čemer slednji posreduje `query` kot vrednost.

Ko dejansko kličeš `callServerTool`, to pošlje sporočilo nadrejenemu oknu, ki na koncu pokliče MCP Strežnik.

### Preizkusite

Pri preizkusu bi morali zdaj videti naslednje:
Te slike ponazarjajo primer; vmesniki gostiteljev se lahko razlikujejo.

![Polje za poizvedbo po pogostih vprašanjih z odgovorom med nalaganjem in gumbom »Pridobi odgovor na pogosto vprašanje«](../../../../translated_images/sl/faq.f78abe6b2cc68c83.webp)

in tukaj, ko poskusimo z vnosom, kot je "warranty":

![Poizvedba o garanciji, ki prikazuje odgovor o enoletni garanciji in čas strežnika](../../../../translated_images/sl/faq-input.3e276f1c3d7e061e.webp)

Za zagon te kode pojdite na [kodo](./code/README.md)

## Testiranje v Visual Studio Code

Ko se vzorčni strežnik izvaja, izberite **Copilot** kot cilj seje VS Code
cilj. Zaženite **MCP: Add Server**, izberite **HTTP**, in vnesite
`http://127.0.0.1:3001/mcp`. Poimenujte strežnik, nato izberite **Global** >
**Copilot Global**. Preden jih sprejmete, preglejte morebitna poziva za zaupanje. Glejte
[referenco za konfiguracijo](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za druge cilje konfiguracije.

Prosite gostitelja, naj uporabi `get-faq` in preglejte podrobnosti klica orodja. Modelova
izbira in gostiteljski vmesnik se lahko razlikujeta:

![VS Code zahteva dovoljenje za zagon orodja Search FAQ.](../../../../translated_images/sl/vscode-run.16cbab9436499f32.webp)

Gostitelj lahko na primer prikaže vmesnik za pogosta vprašanja:

![Vmesnik FAQ v VS Code, ki prikazuje odgovor o garanciji.](../../../../translated_images/sl/vscode-ui.f2771dcfce25ca0f.webp)

## Naloga

Ustvarite igro kamen, škarje, papir. Naj vsebuje naslednje:

UI:

- spustni seznam z možnostmi
- gumb za oddajo izbire
- oznaka, ki prikazuje, kdo je kaj izbral in kdo je zmagal

Strežnik:

- naj ima orodje rock paper scissor, ki sprejema "choice" kot vhod. Prav tako naj izriše izbiro računalnika in določi zmagovalca.

## Rešitev

[Rešitev](./assignment/README.md)

## Povzetek

MCP Apps strežniku omogoča, da poleg svojih podatkov ponudi tudi vmesnik. Gostitelj lahko
vmesnik prikaže v iframeu in njegova sporočila posreduje strežniku.
Knjižnice za JavaScript in React pomagajo upravljati to komunikacijo.

## Ključne ugotovitve

Tukaj je, kar ste se naučili:

- MCP Apps je nov standard, ki je lahko uporaben, kadar želite ponujati tako podatkovne funkcije kot funkcije uporabniškega vmesnika.
- Gostitelji lahko vmesnike aplikacij izolirajo v iframe. Sama izolacija ne
  nadomesti pregleda aplikacije, njenih dovoljenj in varnostnih ukrepov gostitelja.

## Preverite svoje razumevanje

Ali je aplikacija varna za zaupanje zgolj zato, ker je postavljena v iframe? Ne. Preglejte
tudi aplikacijo, dovoljenja, obravnavo sporočil in varnostne kontrole gostitelja.

## Kaj sledi

Vrni se na [učno pot](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->