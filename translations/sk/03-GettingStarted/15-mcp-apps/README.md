# MCP Aplikácie

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Pokročilá; nepovinná. **Odhadovaný čas plánovania:** 60–120 minút, bez započítania
nastavenia. **Predpoklad:** Vytvorte a otestujte server v rámci
[hlavnej vzdelávacej cesty](../README.md#your-learning-path).

**Voliteľná cesta:** Preskúmať
[Elicitácia MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) alebo
sa vrátiť na [vzdelávaciu cestu](../README.md#your-learning-path).

MCP Apps umožňuje serveru poskytovať interaktívne rozhranie spolu s nástrojom
a jeho výsledkom. Kompatibilný hostiteľ môže toto rozhranie zobraziť, takže študent môže pracovať
s výsledkom bez vytvárania samostatného frontendu.

## Prehľad

Táto lekcia predstavuje rozšírenie MCP Apps a ukazuje, ako vytvoriť a
vyskúšať jednoduchú aplikáciu v kompatibilnom hostiteľovi.

## Ciele učenia

Úplnú ukážku v TypeScripte nájdete v `code/typescript/my-app`, spustite
`npm ci` a potom `npm test` z tohto adresára. Test zostaví používateľské rozhranie
a pomocou oficiálneho klienta SDK cez stdio zavolá každý nástroj a načíta každý
zdroj. Ukážky používajú modulárne SDK 2.4.0, rozšírenie MCP Apps 2.0.4,
a protokol `2026-07-28`.

Na konci tejto lekcie budete schopní:

- Vysvetliť čo sú MCP Aplikácie.
- Kedy použiť MCP Aplikácie.
- Postaviť a integrovať svoje vlastné MCP Aplikácie.

## MCP Aplikácie - ako to funguje

Cieľom aplikácií MCP Apps je poskytovať odpoveď, ktorá je v podstate komponentom určeným na vykreslenie. Takýto komponent môže obsahovať vizuálne prvky aj interaktivitu, napríklad kliknutia na tlačidlá, vstup používateľa a ďalšie možnosti. Začnime na strane servera a naším serverom MCP. Ak chcete vytvoriť komponent aplikácie MCP, musíte vytvoriť nástroj, ale aj zdroj aplikácie. Tieto dve časti sú prepojené pomocou resourceUri. 
Nižšie uvedené fragmenty ilustrujú jednotlivé časti; použite
[úplnú ukážku](./code/typescript/README.md) pre všetky importy a registrácie zdrojov
a pokyny na spustenie.

Tu je príklad. Skúsme si vizualizovať, čo všetko to zahŕňa a ktoré časti čo robia:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Tento obrázok popisuje architektúru vytvorenia komponentu a jeho logiku.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Registrovať nástroje: registerAppTool()"]
    C["Registrovať komponentový zdroj: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Rodičovská webová stránka]
    H[Hostiteľská aplikácia]
    IFRAME[Kontajner IFrame]
    H -->|Vložiť MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App vo vnútri IFrame]
    UI["Používateľské rozhranie: mcp-app.html"]
    EH["Spracovatelia udalostí: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Kliknutie spustí volanie serverového nástroja| T
  T -->|Dáta výsledku nástroja| EH
  EH -->|Odoslať správu rodičovskej stránke| H
```

Skúsme opísať zodpovednosti backendu a frontendu.

### Backend

Musíme tu splniť dve veci:

- Registrovať nástroje, s ktorými chceme komunikovať.
- Definovať komponent.

**Registrácia nástroja**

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

Predchádzajúci kód popisuje správanie, kde sa vystavuje nástroj s názvom `get-time`. Neprijíma žiadne vstupy, ale produkuje aktuálny čas. Máme možnosť definovať `inputSchema` pre nástroje, kde potrebujeme prijať vstup od používateľa.

**Registrácia komponentu**

V tom istom súbore potrebujeme tiež registrovať komponent:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Zaregistrujte zdroj, ktorý vráti zabalený HTML/JavaScript pre rozhranie užívateľa.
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

Všimnite si, že spomíname `resourceUri` na prepojenie komponentu s jeho nástrojmi. Zaujímavý je tiež callback, kde sa načíta súbor UI a vráti komponent.

### Frontend komponentu

Rovnako ako backend, aj tu sú dve časti:

- Frontend napísaný v čistej HTML.
- Kód, ktorý spracováva udalosti a čo robiť, napr. volať nástroje alebo posielať správy rodičovskému oknu.

**Používateľské rozhranie**

Pozrime sa na používateľské rozhranie.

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

**Pripájanie udalostí**

Poslednou časťou je pripájanie eventov. To znamená, že identifikujeme, ktorá časť nášho UI potrebuje event handlery a čo robiť, ak sa udalosti spustia:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Získať referencie na elementy
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Vytvoriť inštanciu aplikácie
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Spracovať výsledky nástrojov zo servera. Nastavte pred `app.connect()`, aby sa zabránilo
// strate počiatočného výsledku nástroja.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Pripojiť kliknutie tlačidla
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` umožňuje používateľskému rozhraniu požadovať čerstvé údaje zo servera
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Pripojiť sa k hostiteľovi
app.connect();
```

Ako vidíte vyššie, je to bežný kód na pripájanie DOM elementov k udalostiam. Za zmienku stojí volanie `callServerTool`, ktoré nakoniec volá nástroj na backende.

## Hostitelia s podporou MCP Apps aj bez nej

MCP Apps je voliteľné stabilné rozšírenie s názvom `io.modelcontextprotocol/ui`.
Hostiteľ, ktorý ho podporuje, oznamuje toto rozšírenie v
`io.modelcontextprotocol/clientCapabilities` pri každej požiadavke. Prehľad
[prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
uvádza, že vynechané rozšírenie sa má považovať za nepodporované a že server ponúkajúci
nástroje s vylepšeným používateľským rozhraním by mal stále vracať zmysluplný textový obsah klientom, ktorí
nepodporujú rozšírenie používateľského rozhrania.

| Krok | Hostiteľ, ktorý oznamuje rozšírenie `io.modelcontextprotocol/ui` | Hostiteľ bez rozšírenia |
| --- | --- | --- |
| Zobrazenie nástrojov | Načíta `_meta.ui.resourceUri` a môže vopred načítať `ui://` zdroj. | Vidí bežný nástroj a metadáta používateľského rozhrania mu nijako neslúžia. |
| Volanie nástroja | Vykreslí zdroj používateľského rozhrania, zvyčajne v izolovanom iframe, ktorý uplatňuje `_meta.ui.csp`, a odovzdá mu výsledok. | Zobrazí iba `content`, napríklad časový reťazec z `get-time`. |
| Následné akcie | Aplikácia volá `callServerTool()` prostredníctvom hostiteľa. | Model alebo používateľ volá nástroje priamo. |
| Čo môže server predpokladať | Iba to, že rozšírenie bolo oznámené. Hostiteľ sa stále môže rozhodnúť, že ho nevykreslí. | Nič o vykreslení. Textový výsledok musí dávať zmysel aj samostatne. |

Každý nástroj v ukážke tejto lekcie vracia textový výsledok, takže stále funguje v
hostiteľovi, ktorý nedokáže vykresliť rozhranie. Ukážkový
[test servera](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) používa obyčajného klienta SDK
ktorý nedeklaruje rozšírenie používateľského rozhrania, volá každý nástroj a kontroluje text
v každom výsledku. Ako osvedčený postup neumiestňujte informácie iba do rozhrania a
nepovažujte podporu protokolu `2026-07-28` za podporu MCP Apps; skontrolujte
namiesto toho deklarované rozšírenie.

## Spracovanie vstupu používateľa

Doteraz sme videli komponent, ktorý má tlačidlo, ktoré po kliknutí volá nástroj. Skúsme pridať ďalšie prvky UI, ako vstupné pole a zistiť, či môžeme posielať argumenty nástroju. Implementujme funkciu FAQ. Fungovať by to malo takto:

- Malo by byť tlačidlo a vstupné pole, kde používateľ zadá kľúčové slovo na vyhľadávanie napríklad "Shipping". Toto by malo volať nástroj na backend, ktorý vyhľadá v dátach FAQ.
- Nástroj, ktorý podporuje uvedené vyhľadávanie v FAQ.

Najprv pridajme potrebnú podporu na backend:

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

Vidíme tu, ako napĺňame `inputSchema` a dávame mu `zod` schému takto:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

V uvedenej schéme deklarujeme vstupný parameter `query`, ktorý je voliteľný s predvolenou hodnotou "shipping".

Dobre, pokračujme do *mcp-app.html*, aby sme videli, aké UI musíme vytvoriť:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Viditeľný štítok identifikuje vstup. Ďalej prepojte udalosti v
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

V kóde vyššie sme:

- Vytvorili odkazy na interaktívne UI prvky.
- Spracovali kliknutie tlačidla tak, že vyparsujeme hodnotu z vstupného poľa a tiež voláme `app.callServerTool()` s `name` a `arguments`, kde posledný odovzdáva hodnotu `query`.

Čo sa vlastne deje pri volaní `callServerTool`, je to, že sa posiela správa rodičovskému oknu, ktoré následne zavolá MCP Server.

### Vyskúšajte si to

Keď to vyskúšame, mali by sme teraz vidieť toto:
Tieto obrázky ilustrujú príklad; rozhrania hostiteľov sa môžu líšiť.

![Pole na zadanie otázky do FAQ so stavom načítavania odpovede a tlačidlom Získať odpoveď z FAQ](../../../../translated_images/sk/faq.f78abe6b2cc68c83.webp)

a tu skúšame s vstupom ako "warranty"

![Dotaz na záruku zobrazujúci odpoveď o jednoročnej záruke a čas servera](../../../../translated_images/sk/faq-input.3e276f1c3d7e061e.webp)

Na spustenie tohto kódu navštívte [sekcia kódu](./code/README.md)

## Testovanie vo Visual Studio Code

Keď je ukážkový server spustený, vyberte **Copilot** ako
cieľ relácie VS Code. Spustite **MCP: Add Server**, vyberte **HTTP**, a zadajte
`http://127.0.0.1:3001/mcp`. Pomenujte server a potom vyberte **Global** >
**Copilot Global**. Pred potvrdením skontrolujte všetky výzvy na dôveru. Pozrite si
[referenciu ku konfigurácii](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pre ďalšie umiestnenia konfigurácie.

Požiadajte hostiteľa, aby použil `get-faq` a skontrolujte podrobnosti volania nástroja. Výber modelu
a rozhranie hostiteľa sa môžu líšiť:

![VS Code žiada o povolenie na spustenie nástroja Search FAQ.](../../../../translated_images/sk/vscode-run.16cbab9436499f32.webp)

Napríklad hostiteľ môže vykresliť rozhranie FAQ:

![Rozhranie FAQ vo VS Code zobrazujúce odpoveď o záruke.](../../../../translated_images/sk/vscode-ui.f2771dcfce25ca0f.webp)

## Zadanie

Vytvorte hru kameň, papier, nožnice. Mala by pozostávať z nasledovného:

UI:

- rozbaľovací zoznam s možnosťami
- tlačidlo na potvrdenie voľby
- štítok, ktorý ukáže, kto čo vybral a kto vyhral

Server:

- mal by mať nástroj rock paper scissor, ktorý prijíma "choice" ako vstup. Mal by tiež vykresliť výber počítača a určiť víťaza

## Riešenie

[Riešenie](./assignment/README.md)

## Zhrnutie

MCP Apps umožňuje serveru ponúknuť rozhranie spolu s jeho údajmi. Hostiteľ môže
zobraziť rozhranie v prvku iframe a preposielať jeho správy serveru.
Knižnice pre JavaScript a React pomáhajú spravovať túto komunikáciu.

## Kľúčové poznatky

Tu je to, čo ste sa naučili:

- MCP Apps je nový štandard, ktorý môže byť užitočný, keď chcete poskytovať dátové aj používateľské rozhranie.
- Hostitelia môžu izolovať rozhrania aplikácií v prvku iframe. Samotná izolácia však nenahrádza
  kontrolu aplikácie, jej oprávnení a bezpečnostných opatrení hostiteľa.

## Overte si svoje vedomosti

Je samotné umiestnenie aplikácie do prvku iframe zárukou, že jej možno dôverovať? Nie. Skontrolujte
aj aplikáciu, povolenia, spracovanie správ a bezpečnostné opatrenia hostiteľa.

## Čo ďalej

Vráťte sa na [vzdelávaciu cestu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->