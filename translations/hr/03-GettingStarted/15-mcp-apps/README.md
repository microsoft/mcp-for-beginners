# MCP aplikacije

Ova je lekcija usmjerena na [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Napredno; neobavezno. **Procijenjeno trajanje:** 60–120 minuta, ne uključujući
postavljanje. **Preduvjet:** Izradite i testirajte poslužitelj u
[glavnoj putanji učenja](../README.md#your-learning-path).

**Neobavezna putanja:** Istražite
[eliciranje MRTR-a](../../05-AdvancedTopics/mcp-protocol-features/README.md) ili
vratite se na [putanju učenja](../README.md#your-learning-path).

MCP Apps omogućuje poslužitelju da uz alat pruži interaktivno sučelje
rezultat. Kompatibilni host može prikazati to sučelje, pa polaznik može raditi
s rezultatom bez izrade zasebnog frontenda.

## Pregled

Ova lekcija predstavlja proširenje MCP Apps i pokazuje kako izraditi i
isprobati jednostavnu aplikaciju u kompatibilnom hostu.

## Ciljevi učenja

Za potpuni primjer u TypeScriptu u `code/typescript/my-app`, pokrenite
`npm ci` a zatim `npm test` iz tog direktorija. Test izgrađuje korisničko sučelje
i koristi službeni SDK klijent putem stdio-a za pozivanje svakog alata i čitanje svakog
resursa. Primjeri koriste modularni SDK 2.4.0, proširenje MCP Apps 2.0.4,
i protokol `2026-07-28`.

Do kraja ove lekcije moći ćete:

- Objasniti što su MCP aplikacije.
- Kada koristiti MCP aplikacije.
- Izraditi i integrirati vlastite MCP aplikacije.

## MCP aplikacije - kako to funkcionira

Ideja aplikacije MCP Apps jest pružiti odgovor koji je u biti komponenta za prikazivanje. Takva komponenta može sadržavati i vizualne elemente i interaktivnost, npr. klikove gumba, korisnički unos i drugo. Krenimo od strane poslužitelja i našeg MCP poslužitelja. Da biste stvorili komponentu MCP App, morate izraditi alat, ali i resurs aplikacije. Te su dvije polovice povezane pomoću resourceUri. 
Fragmenti u nastavku prikazuju dijelove; upotrijebite
[cjeloviti primjer](./code/typescript/README.md) za sve uvoze, registracije resursa
i upute za pokretanje.

Evo primjera. Pokušajmo vizualizirati što je uključeno i koje dijelove što radi:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ova vizualizacija opisuje arhitekturu za stvaranje komponente i njezine logike.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP poslužitelj]
    T["Registriraj alate: registerAppTool()"]
    C["Registriraj komponentu resursa: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Roditeljska web stranica]
    H[Gostiteljska aplikacija]
    IFRAME[Okvir IFrame]
    H -->|Umetni MCP sučelje aplikacije| IFRAME
  end

  subgraph Frontend[Frontend: MCP aplikacija unutar IFrame]
    UI["Korisničko sučelje: mcp-app.html"]
    EH["Obrađivači događaja: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Klik pokreće poziv poslužiteljskog alata| T
  T -->|Podaci rezultata alata| EH
  EH -->|Pošalji poruku roditeljskoj stranici| H
```

Pokušajmo sada opisati odgovornosti za backend i frontend respektivno.

### Backend

Ovdje trebamo ostvariti dvije stvari:

- Registrirati alate s kojima želimo komunicirati.
- Definirati komponentu.

**Registracija alata**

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

Prethodni kod opisuje ponašanje, gdje izlaže alat naziva `get-time`. Ne prima ulaze, ali proizvodi trenutno vrijeme. Imamo mogućnost definirati `inputSchema` za alate kod kojih moramo primati unos korisnika.

**Registracija komponente**

U istoj datoteci trebamo također registrirati komponentu:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Registrirajte resurs, koji vraća ugrađeni HTML/JavaScript za korisničko sučelje.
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

Primijetite kako spominjemo `resourceUri` da povežemo komponentu s njezinim alatima. Zanimljiv je i callback u kojem učitavamo UI datoteku i vraćamo komponentu.

### Frontend komponente

Kao i na backendu, i ovdje postoje dva dijela:

- Frontend napisan u čistom HTML-u.
- Kod koji obrađuje događaje i što napraviti, npr. pozivati alate ili slati poruke roditeljskom prozoru.

**Korisničko sučelje**

Pogledajmo korisničko sučelje.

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

**Povezivanje događaja**

Posljednji dio je povezivanje događaja. To znači da identificiramo koji dio našeg UI treba event handlere i što raditi kada se događaji jave:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Dohvati reference elemenata
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Kreiraj instancu aplikacije
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Obradi rezultate alata sa servera. Postavi prije `app.connect()` da bi izbjegao
// propuštanje početnog rezultata alata.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Poveži klik gumba
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` omogućuje korisničkom sučelju da zatraži svježe podatke sa servera
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Spoji se na host
app.connect();
```

Kao što vidite iz gore navedenog, ovo je uobičajeni kod za povezivanje DOM elemenata s događajima. Vrijedi istaknuti poziv `callServerTool` koji poziva alat na backendu.

## Domaćini s podrškom za MCP Apps i bez nje

MCP Apps je neobavezno, stabilno proširenje nazvano `io.modelcontextprotocol/ui`.
Okruženje koje ga podržava oglašava proširenje u
`io.modelcontextprotocol/clientCapabilities` pri svakom zahtjevu. U
[pregledu proširenja](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
navodi se da izostavljeno proširenje treba smatrati nepodržanim te da poslužitelj koji nudi
alate s proširenim korisničkim sučeljem i dalje treba vraćati smislen tekstualni sadržaj klijentima koji
ne podržavaju proširenje korisničkog sučelja.

| Korak | Host koji oglašava `io.modelcontextprotocol/ui` | Host bez proširenja |
| --- | --- | --- |
| Popisivanje alata | Čita `_meta.ui.resourceUri` i može unaprijed učitati `ui://` resurs. | Vidi običan alat i nema potrebe za metapodacima korisničkog sučelja. |
| Pozivanje alata | Prikazuje UI resurs, obično u izoliranom iframeu koji primjenjuje `_meta.ui.csp`, i prosljeđuje mu rezultat. | Prikazuje samo `content`, primjerice tekst vremena iz `get-time`. |
| Naknadne radnje | Aplikacija poziva `callServerTool()` putem hosta. | Model ili korisnik izravno poziva alate. |
| Što poslužitelj može pretpostaviti | Samo to da je proširenje bilo oglašeno. Host i dalje može odlučiti da ga neće prikazati. | Ništa o prikazivanju. Tekstualni rezultat mora biti samodostatan. |

Svaki alat u primjeru iz ove lekcije vraća tekstualni rezultat pa i dalje funkcionira u
okruženju koje ne može prikazati sučelje. Primjerov
[test poslužitelja](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) koristi obični SDK klijent
koji ne oglašava proširenje korisničkog sučelja, poziva svaki alat i provjerava tekst
u svakom rezultatu. Kao pravilo, nemojte stavljati informacije samo u sučelje i
nemojte podršku za protokol `2026-07-28` smatrati podrškom za MCP Apps; provjerite
oglašeno proširenje umjesto toga.

## Rukovanje unosom korisnika

Do sada smo vidjeli komponentu koja ima gumb koji, kad se klikne, poziva alat. Pogledajmo možemo li dodati još UI elemenata poput polja za unos i vidjeti možemo li poslati argumente alatu. Implementirajmo funkcionalnost FAQ-a. Evo kako bi to trebalo funkcionirati:

- Trebao bi postojati gumb i element unosa gdje korisnik upisuje ključnu riječ za pretraživanje, na primjer "Shipping" (Dostava). To bi trebalo pozvati alat na backendu koji pretražuje podatke FAQ-a.
- Alat koji podržava navedenu FAQ pretragu.

Najprije dodajmo potrebnu podršku na backend:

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

Ono što ovdje vidimo jest kako popunjavamo `inputSchema` i dajemo mu `zod` shemu ovako:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

U gornjoj shemi deklariramo da imamo ulazni parametar naziva `query` koji je opcionalan s zadanim vrijednostima "shipping".

Dobro, prijeđimo sada na *mcp-app.html* da vidimo koje UI trebamo napraviti za ovo:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Vidljiva oznaka identificira unos. Zatim povežite događaje u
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

U gornjem kodu:

- Kreiramo reference na interaktivne UI elemente.
- Obradjujemo klik na gumb kako bismo dohvatili vrijednost iz unosa, te također pozivamo `app.callServerTool()` s `name` i `arguments`, pri čemu zadnji prosljeđuje `query` kao vrijednost.

Što se zapravo događa kada pozovete `callServerTool` jest da se šalje poruka roditeljskom prozoru, a taj prozor na kraju poziva MCP poslužitelj.

### Isprobajte

Isprobavajući ovo, sada bismo trebali vidjeti sljedeće:
Ove slike prikazuju primjer; sučelja hostova mogu se razlikovati.

![Polje za upit u često postavljana pitanja s odgovorom koji se učitava i gumbom Dohvati odgovor na često postavljeno pitanje](../../../../translated_images/hr/faq.f78abe6b2cc68c83.webp)

a ovdje ga isprobavamo s unosom poput "warranty" (jamstvo)

![Upit o jamstvu koji prikazuje odgovor o jednogodišnjem jamstvu i vrijeme poslužitelja](../../../../translated_images/hr/faq-input.3e276f1c3d7e061e.webp)

Za pokretanje ovog koda, pogledajte [Odjeljak s kodom](./code/README.md)

## Testiranje u Visual Studio Code

Dok je ogledni poslužitelj pokrenut, odaberite **Copilot** u sesiji VS Code kao
cilj. Pokrenite **MCP: Add Server**, odaberite **HTTP**, i unesite
`http://127.0.0.1:3001/mcp`. Nazovite poslužitelj, a zatim odaberite **Global** >
**Copilot Global**. Pregledajte sve upite za povjerenje prije nego što ih prihvatite. Pogledajte
[referencu za konfiguraciju](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za druga odredišta konfiguracije.

Zatražite od hosta da koristi `get-faq` i pregledajte pojedinosti poziva alata. Modelov
odabir i sučelje hosta mogu se razlikovati:

![VS Code traži dopuštenje za pokretanje alata Search FAQ.](../../../../translated_images/hr/vscode-run.16cbab9436499f32.webp)

Na primjer, host može prikazati sučelje za često postavljana pitanja:

![Sučelje s čestim pitanjima u VS Codeu koje prikazuje odgovor o jamstvu.](../../../../translated_images/hr/vscode-ui.f2771dcfce25ca0f.webp)

## Zadatak

Napravite igru kamen, papir, škare. Trebala bi imati sljedeće:

UI:

- padajući popis s opcijama
- gumb za potvrdu izbora
- oznaku koja prikazuje tko je što odabrao i tko je pobijedio

Server:

- trebao bi imati alat za kamen, papir, škare koji prima "choice" (izbor) kao ulaz. Također treba izabrati izbor računala i odrediti pobjednika

## Rješenje

[Rješenje](./assignment/README.md)

## Sažetak

MCP Apps omogućuje poslužitelju da uz svoje podatke ponudi i sučelje. Domaćin može
prikazati sučelje u iframeu i prosljeđivati njegove poruke poslužitelju.
Biblioteke za JavaScript i React pomažu u upravljanju tom komunikacijom.

## Ključni zaključci

Evo što ste naučili:

- MCP Apps novi je standard koji može biti koristan kada želite isporučiti i podatkovne značajke i značajke korisničkog sučelja.
- Hostovi mogu izolirati sučelja aplikacija u iframeu. Sama izolacija ne
  zamjenjuje pregled aplikacije, njezinih dopuštenja i sigurnosnih kontrola domaćina.

## Provjerite svoje razumijevanje

Čini li samo smještanje aplikacije u iframe sigurnom za povjerenje? Ne. Pregledajte
aplikaciju, dopuštenja, obradu poruka i sigurnosne kontrole domaćina.

## Što slijedi

Vrati se na [put učenja](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->