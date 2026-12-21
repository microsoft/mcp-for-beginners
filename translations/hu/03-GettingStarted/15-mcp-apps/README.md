# MCP Alkalmazások

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Haladó; opcionális. **Tervezési becslés:** 60–120 perc, a
beállítást nem számítva. **Előfeltétel:** Építsen és teszteljen egy kiszolgálót az
[alapvető tanulási útvonalon](../README.md#your-learning-path).

**Opcionális útvonal:** Fedezd fel
[az MRTR előhívását](../../05-AdvancedTopics/mcp-protocol-features/README.md) vagy
térj vissza [a tanulási útvonalhoz](../README.md#your-learning-path).

Az MCP Apps lehetővé teszi, hogy egy szerver interaktív felületet biztosítson egy eszköz
eredménye mellett. Egy kompatibilis gazdagép meg tudja jeleníteni ezt a felületet, így a tanuló dolgozhat
az eredménnyel anélkül, hogy külön frontend felületet kellene készítenie.

## Áttekintés

Ez a lecke bemutatja az MCP Apps bővítményt, és megmutatja, hogyan hozhatunk létre és
próbálhatunk ki egy egyszerű alkalmazást egy kompatibilis gazdagépben.

## Tanulási célok

A teljes TypeScript-példa futtatásához a `code/typescript/my-app`, futtasd
`npm ci` majd `npm test` parancsot abban a könyvtárban. A teszt felépíti a felhasználói felületet
és stdio-n keresztül egy hivatalos SDK-klienst használ az összes eszköz meghívására és az összes
erőforrás beolvasására. A minták a moduláris SDK 2.4.0-t, az MCP Apps 2.0.4-es bővítményt,
valamint a protokollt `2026-07-28`.

A lecke végére képes lesz:

- Megmagyarázni, mik azok a MCP Apps.
- Mikor érdemes MCP Apps-t használni.
- Saját MCP Apps készítése és integrálása.

## MCP Apps - hogyan működik

Az MCP Apps lényege, hogy olyan választ adjon, amely lényegében egy megjelenítendő komponens. Egy ilyen komponensnek vizuális elemei és interaktív funkciói is lehetnek, például gombkattintások, felhasználói bevitel és egyebek. Kezdjük a szerveroldallal és az MCP-szerverünkkel. Egy MCP App-komponens létrehozásához létre kell hoznod egy eszközt, valamint az alkalmazás erőforrását is. Ezt a két részt egy resourceUri kapcsolja össze. 
Az alábbi részletek szemléltetik az egyes elemeket; használd a
[teljes példát](./code/typescript/README.md) az összes importálási, erőforrás-
regisztrációs és indítási utasításhoz.

Íme egy példa. Próbáljuk meg ábrázolni, mi tartozik ide és az egyes részek mit csinálnak:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ez a vizuális ábra az alkotórész létrehozásának architektúráját mutatja.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP szerver]
    T["Eszközök regisztrálása: registerAppTool()"]
    C["Komponens erőforrás regisztrálása: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Szülő weboldal]
    H[Házigazda alkalmazás]
    IFRAME[IFrame konténer]
    H -->|MCP alkalmazás UI betöltése| IFRAME
  end

  subgraph Frontend[Frontend: MCP alkalmazás az IFrame-ben]
    UI["Felhasználói felület: mcp-app.html"]
    EH["Eseménykezelők: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Kattintás váltja ki a szerver eszköz hívást| T
  T -->|Eszköz eredmény adatai| EH
  EH -->|Üzenet küldése a szülő oldalnak| H
```

Próbáljuk meg ezután leírni a backend és a frontend felelősségeit külön-külön.

### A backend

Két dolgot kell itt megvalósítanunk:

- Regisztrálni azokat az eszközöket, amelyekkel interakcióba akarunk lépni.
- Meghatározni a komponenst.

**Az eszköz regisztrálása**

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

A fent látható kód a viselkedést írja le, ahol egy `get-time` nevű eszközt tesz elérhetővé. Ez nem vesz be bemenetet, de visszaadja az aktuális időt. Van lehetőségünk `inputSchema`-t definiálni olyan eszközökhöz, ahol felhasználói bemenetet kell fogadnunk.

**A komponens regisztrálása**

Ugyanabban a fájlban a komponenst is regisztrálnunk kell:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Regisztrálja az erőforrást, amely visszaadja az UI-hoz csomagolt HTML/JavaScript fájlt.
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

Vegye észre, hogy megemlítjük a `resourceUri`-t, amivel összekötjük a komponenst az eszközével. Érdekes még a callback rész, ahol betöltjük az UI fájlt és visszaadjuk a komponenst.

### A komponens frontend

Ahogy a backendnél, itt is két rész van:

- Egy frontend, amely tiszta HTML-ben íródott.
- Kód, amely kezeli az eseményeket és hogy mi történjen, pl. eszközök hívása vagy üzenetküldés a szülő ablaknak.

**Felhasználói felület**

Nézzük meg a felhasználói felületet.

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

**Eseménykezelés**

Az utolsó elem az eseménykezelés bekötése. Ez azt jelenti, hogy azonosítjuk, a UI mely részén kell eseménykezelőt rendelni, és mit tegyünk, ha esemény történik:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Elem referenciák lekérése
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Alkalmazás példány létrehozása
const app = new App({ name: "Get Time App", version: "1.0.0" });

// A szerverről érkező eszköz eredmények kezelése. Állítsd be az `app.connect()` előtt, hogy elkerüld
// az első eszköz eredmény elvesztését.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Gomb kattintás bekötése
getTimeBtn.addEventListener("click", async () => {
  // Az `app.callServerTool()` lehetővé teszi a felület számára, hogy friss adatokat kérjen a szerverről
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Kapcsolódás a hoszthoz
app.connect();
```

Ahogy az fent látható, ez normál kód arra, hogy DOM elemeket kapcsoljunk eseményekhez. Érdemes kiemelni a `callServerTool` hívást, ami végül egy eszközt hív meg a backend oldalon.

## Gazdagépek MCP Apps-támogatással és anélkül

Az MCP Apps egy opcionális, stabil bővítmény, amelynek neve `io.modelcontextprotocol/ui`.
Az ezt támogató gazdagép minden kérésben a bővítmény támogatását a
`io.modelcontextprotocol/clientCapabilities` mezőben hirdeti meg. A
[bővítmények áttekintése](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
azt mondja, hogy a kihagyott bővítményt nem támogatottnak kell tekinteni, és hogy az olyan kiszolgáló, amely
felhasználói felülettel bővített eszközöket kínál, továbbra is érdemi szöveges tartalmat adjon vissza azoknak az ügyfeleknek, amelyek
nem támogatják a felhasználói felület bővítményét.

| Lépés | A bővítményt hirdető gazdagép `io.modelcontextprotocol/ui` | Bővítmény nélküli gazdagép |
| --- | --- | --- |
| Eszközök listázása | Beolvassa `_meta.ui.resourceUri` és előtöltheti a `ui://` erőforrást. | Egy hagyományos eszközt lát, és nincs szüksége a felhasználói felület metaadataira. |
| Eszköz meghívása | Megjeleníti a felhasználói felület erőforrását, jellemzően egy sandboxolt iframe-ben, amely alkalmazza `_meta.ui.csp`, és átadja neki az eredményt. | Csak az eszköztől kapott `content`, például az időkarakterláncot, amelyet a `get-time`. |
| További műveletek | Az alkalmazás meghívja `callServerTool()` a gazdagépen keresztül. | A modell vagy a felhasználó közvetlenül hívja meg az eszközöket. |
| Amit a szerver feltételezhet | Csak azt, hogy a bővítményt meghirdették. A gazdagép továbbra is dönthet úgy, hogy nem jeleníti meg. | Semmit a megjelenítésről. A szöveges eredménynek önmagában is érthetőnek kell lennie. |

A lecke mintájában szereplő minden eszköz szöveges eredményt ad vissza, ezért a példa továbbra is működik egy
olyan gazdagépben, amely nem tudja megjeleníteni a felületet. A minta
[kiszolgálótesztje](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) egyszerű SDK-klienst használ
amely nem hirdeti a felületbővítményt, meghív minden eszközt, és ellenőrzi az eredmény
mindegyikében szereplő szöveget. Gyakorlati tanácsként ne tegyél információt kizárólag a felületre, és
ne tekintsd a protokoll támogatását `2026-07-28` az MCP Apps támogatásának; inkább ellenőrizd a
meghirdetett bővítményt.

## Felhasználói bevitel kezelése

Eddig egy olyan komponenst láttunk, amelynek van egy gombja, ami kattintásra hív egy eszközt. Nézzük meg, tudunk-e több UI elemet hozzáadni, például egy input mezőt, és tudunk-e argumentumokat küldeni az eszköznek. Implementáljunk egy GYIK (FAQ) funkciót. Így kell működnie:

- Legyen egy gomb és egy input elem, ahova a felhasználó egy kulcsszót gépel, például "Szállítás", erre hív egy backend oldali eszközt, ami keres a GYIK adatbázisban.
- Egy olyan eszköz, ami támogatja a fent említett GYIK keresést.

Először adjuk hozzá a szükséges támogatást a backendhez:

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

Itt azt látjuk, hogyan töltjük ki az `inputSchema`-t és adunk neki egy `zod` séma például így:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Ebben a sémában megjelöljük, hogy van egy bemeneti paraméterünk `query` névvel, amely opcionális, alapértelmezett értéke "shipping".

OK, lépjünk tovább a *mcp-app.html* fájlba, hogy megnézzük, milyen UI elemeket kell létrehoznunk:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

A látható címke azonosítja a bemenetet. Ezután kösd be az eseményeket a következő fájlban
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

A fenti kódban:

- Referenciákat hozunk létre az interaktív UI elemekhez.
- Kezeljük a gombkattintást, hogy kinyerjük az input mező értékét, és meghívjuk az `app.callServerTool()` metódust `name` és `arguments` paraméterekkel, ahol az utóbbi a `query` érték továbbítását jelenti.

Amikor a `callServerTool` hívás történik, egy üzenetet küld a szülő ablaknak, amely végül meghívja az MCP Servert.

### Próbálja ki

Ezt kipróbálva most a következőt kell látnunk:
Ezek a képek szemléltetik a példát; a gazdagép felületei eltérhetnek.

![GYIK-lekérdezési mező betöltési visszajelzéssel és GYIK-válasz lekérése gombbal](../../../../translated_images/hu/faq.f78abe6b2cc68c83.webp)

És itt például "warranty" inputtal:

![Garanciális lekérdezés, amely az egyéves garanciára adott választ és a szerveridőt jeleníti meg](../../../../translated_images/hu/faq-input.3e276f1c3d7e061e.webp)

A kód futtatásához látogasson el a [Kód részhez](./code/README.md)

## Tesztelés a Visual Studio Code-ban

A mintaszerver futása közben válaszd a **Copilot** lehetőséget a VS Code-munkamenet céljaként.
Futtasd a **MCP: Add Server**, válaszd a **HTTP**, lehetőséget, és add meg
`http://127.0.0.1:3001/mcp`. Nevezd el a kiszolgálót, majd válaszd a **Global** >
**Copilot Global**. Mielőtt elfogadnád, tekintsd át az esetleges bizalmi figyelmeztetéseket. Lásd a
[konfigurációs referenciát](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
a többi konfigurációs célhelyhez.

Kérd meg a hostot, hogy használja `get-faq` és vizsgáld meg az eszközhívás részleteit. A modell
választása és a host felülete eltérő lehet:

![A VS Code engedélyt kér a Search FAQ eszköz futtatásához.](../../../../translated_images/hu/vscode-run.16cbab9436499f32.webp)

Például a gazdagép megjelenítheti a GYIK-felületet:

![FAQ-felület a VS Code-ban, amely egy garanciával kapcsolatos választ jelenít meg.](../../../../translated_images/hu/vscode-ui.f2771dcfce25ca0f.webp)

## Feladat

Készítsen egy kő-papír-olló játékot, amely a következőkből áll:

UI:

- egy legördülő lista választható opciókkal
- egy gomb a választás elküldéséhez
- egy címke, ami megmutatja, ki mit választott és ki nyert

Szerver:

- legyen egy kő-papír-olló eszköz, amely bemenetként megkapja a "choice"-t. Renderelnie kell a számítógép választását is, és meg kell határoznia a győztest.

## Megoldás

[Megoldás](./assignment/README.md)

## Összefoglalás

Az MCP Apps lehetővé teszi, hogy egy szerver az adatai mellett felületet is kínáljon. Egy gazdagép képes
a felületet iframe-ben megjeleníteni, és továbbítani az üzeneteit a szervernek.
A JavaScript- és React-könyvtárak segítenek kezelni ezt a kommunikációt.

## Főbb tanulságok

Ezt tanulta meg:

- Az MCP Apps egy új szabvány, amely hasznos lehet, ha adat- és felhasználói felületi funkciókat is szeretnél biztosítani.
- A gazdagépek iframe-ben elkülöníthetik az alkalmazások felületeit. Az elkülönítés önmagában nem
  helyettesíti az alkalmazás, az engedélyei és a gazdagép biztonsági kontrolljainak felülvizsgálatát.

## Ellenőrizd, mennyire érted

Önmagában biztonságossá teszi-e egy alkalmazást, ha iframe-be ágyazzuk, és így megbízhatunk benne? Nem. Vizsgálja meg
az alkalmazást, az engedélyeket, az üzenetkezelést és a gazdagép biztonsági vezérlőit is.

## Mi következik

Vissza a [tanulási útvonalhoz](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->