# MCP Aplikace

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Pokročilá; volitelná. **Časový odhad:** 60–120 minut, bez
nastavení. **Předpoklad:** Vytvořte a otestujte server v
[základní výukové trase](../README.md#your-learning-path).

**Volitelná cesta:** Prozkoumejte
[Elicitace MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) nebo
se vraťte k [výukové cestě](../README.md#your-learning-path).

MCP Apps umožňuje serveru poskytovat interaktivní rozhraní souběžně s výstupem, který vrací
nástroj. Kompatibilní hostitel může toto rozhraní zobrazit, takže student může s výsledkem pracovat
bez vytváření samostatného frontendu.

## Přehled

Tato lekce představuje rozšíření MCP Apps a ukazuje, jak vytvořit a
vyzkoušet jednoduchou aplikaci v kompatibilním hostiteli.

## Cíle učení

Úplný ukázkový projekt v TypeScriptu najdete v `code/typescript/my-app`, spusťte
`npm ci` a poté `npm test` z tohoto adresáře. Test sestaví uživatelské rozhraní
a pomocí oficiálního klienta SDK přes stdio zavolá každý nástroj a přečte každý
zdroj. Ukázky používají modulární SDK 2.4.0, rozšíření MCP Apps 2.0.4,
a protokol `2026-07-28`.

Na konci této lekce budete schopni:

- Vysvětlit, co jsou MCP Aplikace.
- Kdy používat MCP Aplikace.
- Vytvořit a integrovat své vlastní MCP Aplikace.

## MCP Aplikace – jak to funguje

Smyslem MCP Apps je poskytovat odpověď, která je v podstatě komponentou určenou k vykreslení. Taková komponenta může obsahovat jak vizuální prvky, tak interaktivitu, například kliknutí na tlačítka, vstup od uživatele a další. Začněme na straně serveru a u našeho MCP Serveru. Chcete-li vytvořit komponentu MCP App, musíte vytvořit nástroj, ale také prostředek aplikace. Tyto dvě části jsou propojeny pomocí resourceUri. 
Níže uvedené fragmenty ilustrují jednotlivé části; použijte
[kompletní ukázku](./code/typescript/README.md) pro všechny importy, registrace prostředků
a pokyny ke spuštění.

Zde je příklad. Pokusme se vizualizovat, co to zahrnuje a jaké části co vykonávají:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Toto zobrazení popisuje architekturu pro vytvoření komponenty a její logiku.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Registrovat nástroje: registerAppTool()"]
    C["Registrovat komponentní zdroj: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Rodičovská webová stránka]
    H[Hostitelská aplikace]
    IFRAME[Kontejner IFrame]
    H -->|Vložit UI aplikace MCP| IFRAME
  end

  subgraph Frontend[Frontend: MCP aplikace uvnitř IFrame]
    UI["Uživatelské rozhraní: mcp-app.html"]
    EH["Obsluhovače událostí: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Kliknutím se spustí volání nástroje na serveru| T
  T -->|Data výsledku nástroje| EH
  EH -->|Odeslat zprávu rodičovské stránce| H
```  

Pojďme se nyní pokusit popsat odpovědnosti backendu a frontendu.

### Backend

Musíme tady zvládnout dvě věci:

- Registrovat nástroje, se kterými chceme interagovat.
- Definovat komponentu.

**Registrace nástroje**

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

Předchozí kód popisuje chování, kde vystavuje nástroj nazvaný `get-time`. Nástroj nevyžaduje vstupy, ale nakonec vrací aktuální čas. Máme také možnost definovat `inputSchema` pro nástroje, kde potřebujeme přijímat uživatelský vstup.

**Registrace komponenty**

Ve stejném souboru musíme také zaregistrovat komponentu:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Zaregistrujte zdroj, který vrací zabalený HTML/JavaScript pro uživatelské rozhraní.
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

Všimněte si, jak zmiňujeme `resourceUri` pro propojení komponenty s jejími nástroji. Zajímavá je také zpětná vazba, kde načítáme UI soubor a vracíme komponentu.

### Frontend komponenty

Stejně jako backend, i zde jsou dvě části:

- Frontend napsaný v čistém HTML.
- Kód, který zpracovává události a co dělat, např. volání nástrojů nebo zasílání zpráv rodičovskému oknu.

**Uživatelské rozhraní**

Pojďme se podívat na uživatelské rozhraní.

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

**Připojení událostí**

Poslední část je připojení událostí. To znamená, že identifikujeme, která část v našem UI potřebuje obsluhu událostí a co dělat, pokud jsou vyvolány:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Získejte reference na prvky
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Vytvořte instanci aplikace
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Zpracujte výsledky nástroje ze serveru. Nastavte před `app.connect()`, aby se zabránilo
// zmeškání počátečního výsledku nástroje.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Připojte kliknutí na tlačítko
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` umožňuje uživatelskému rozhraní požádat o čerstvá data ze serveru
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Připojit k hostiteli
app.connect();
```

Jak vidíte výše, jedná se o běžný kód pro připojení DOM prvků k událostem. Stojí za zmínku volání `callServerTool`, které nakonec zavolá nástroj na backendu.

## Hostitelé s podporou MCP Apps i bez ní

MCP Apps je volitelné stabilní rozšíření pojmenované `io.modelcontextprotocol/ui`.
Hostitel, který ho podporuje, oznamuje toto rozšíření v
`io.modelcontextprotocol/clientCapabilities` při každém požadavku. Stránka
[přehledu rozšíření](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
uvádí, že vynechané rozšíření se má považovat za nepodporované a že server nabízející
nástroje vylepšené uživatelským rozhraním by měl přesto vracet smysluplný textový obsah klientům, kteří
rozšíření uživatelského rozhraní nepodporují.

| Krok | Hostitel, který inzeruje `io.modelcontextprotocol/ui` | Hostitel bez rozšíření |
| --- | --- | --- |
| Výpis nástrojů | Načte `_meta.ui.resourceUri` a může předem načíst `ui://` prostředek. | Vidí běžný nástroj a metadata UI nijak nevyužije. |
| Volání nástroje | Vykreslí prostředek UI, obvykle v iframe v sandboxu, který aplikuje `_meta.ui.csp`, a předá mu výsledek. | Zobrazuje pouze výstup nástroje `content`například časový řetězec z `get-time`. |
| Následné akce | Aplikace volá `callServerTool()` prostřednictvím hostitele. | Model nebo uživatel volají nástroje přímo. |
| Co může server předpokládat | Pouze to, že bylo oznámeno rozšíření. Hostitel se stále může rozhodnout, že jej nevykreslí. | Nic o vykreslování. Textový výsledek musí dávat smysl sám o sobě. |

Každý nástroj v ukázce této lekce vrací textový výsledek, takže stále funguje v
hostiteli, který neumí vykreslit rozhraní. Ukázkový
[test serveru](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) používá jednoduchého klienta SDK
který nedeklaruje rozšíření UI, zavolá každý nástroj a zkontroluje text
v každém výsledku. Jako osvědčený postup neumisťujte informace pouze do rozhraní a
nepovažujte podporu protokolu `2026-07-28` za podporu MCP Apps; místo toho ověřte
deklarované rozšíření.

## Práce s uživatelským vstupem

Dosud jsme viděli komponentu, která má tlačítko, jež při kliknutí zavolá nástroj. Podívejme se, zda můžeme přidat další UI prvky, jako je vstupní pole, a zjistit, zda můžeme posílat argumenty nástroji. Implementujme funkci FAQ. Mělo by to fungovat takto:

- Mělo by být tlačítko a vstupní prvek, kam uživatel zadá klíčové slovo k vyhledávání, například "Shipping". To by mělo zavolat nástroj na backendu, který provede vyhledávání v datech FAQ.
- Nástroj, který podporuje zmíněné vyhledávání FAQ.

Nejprve přidejme potřebnou podporu na backend:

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

Co zde vidíme, je, jak vyplňujeme `inputSchema` a předáváme mu `zod` schéma takto:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

V uvedeném schématu deklarujeme vstupní parametr s názvem `query`, který je nepovinný a má výchozí hodnotu "shipping".

Dobře, přejděme na *mcp-app.html* a podívejme se, jaké UI musíme vytvořit:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Viditelný štítek identifikuje vstup. Dále propojte události v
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

V kódu výše jsme:

- Vytvořili reference na interaktivní UI prvky.
- Zpracovali kliknutí na tlačítko, při kterém vytáhneme hodnotu z vstupního pole a také voláme `app.callServerTool()` s parametry `name` a `arguments`, kde druhý předává `query` jako hodnotu.

Co se skutečně stane při volání `callServerTool` je, že se pošle zpráva rodičovskému oknu a toto okno nakonec zavolá MCP Server.

### Vyzkoušejte to

Při vyzkoušení bychom nyní měli vidět následující:
Tyto obrázky ilustrují příklad; rozhraní hostitele se mohou lišit.

![Pole pro dotazy FAQ s indikátorem načítání a tlačítkem Získat odpověď na FAQ](../../../../translated_images/cs/faq.f78abe6b2cc68c83.webp)

a tady zkoušíme s vstupem jako "warranty"

![Dotaz na záruku zobrazující odpověď o jednoleté záruce a čas serveru](../../../../translated_images/cs/faq-input.3e276f1c3d7e061e.webp)

Pro spuštění tohoto kódu přejděte do [sekce Kód](./code/README.md)

## Testování ve Visual Studio Code

Když je ukázkový server spuštěný, vyberte **Copilot** pro relaci VS Code
jako cíl. Spusťte **MCP: Add Server**, vyberte **HTTP**, a zadejte
`http://127.0.0.1:3001/mcp`. Pojmenujte server a pak vyberte **Global** >
**Copilot Global**. Před potvrzením zkontrolujte případná upozornění týkající se důvěry. Viz
[referenční příručka konfigurace](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
další cíle konfigurace.

Požádejte hostitele, aby použil `get-faq` a zkontrolujte podrobnosti volání nástroje. Volba modelu
a rozhraní hostitele se mohou lišit:

![VS Code žádá o povolení spustit nástroj Search FAQ.](../../../../translated_images/cs/vscode-run.16cbab9436499f32.webp)

Například může hostitel vykreslit rozhraní FAQ:

![Rozhraní FAQ ve VS Code zobrazující odpověď ohledně záruky.](../../../../translated_images/cs/vscode-ui.f2771dcfce25ca0f.webp)

## Zadání

Vytvořte hru kámen, nůžky, papír. Měla by se skládat z následujících:

UI:

- rozbalovací seznam s možnostmi
- tlačítko pro odeslání volby
- štítek zobrazující, kdo co vybral a kdo vyhrál

Server:

- měl by mít nástroj pro kámen, nůžky, papír, který přijímá vstup "choice". Měl by také vygenerovat volbu počítače a určit vítěze

## Řešení

[Řešení](./assignment/README.md)

## Shrnutí

MCP Apps umožňuje serveru nabídnout rozhraní spolu s jeho daty. Hostitel může
zobrazit rozhraní v iframe a předávat jeho zprávy serveru.
Knihovny pro JavaScript a React pomáhají spravovat tuto komunikaci.

## Klíčové poznatky

Toto jste se naučili:

- MCP Apps je nový standard, který se může hodit, když chcete dodávat funkce pro data i uživatelské rozhraní.
- Hostitelé mohou izolovat rozhraní aplikací v prvku iframe. Samotná izolace
  nenahrazuje kontrolu aplikace, jejích oprávnění a bezpečnostních opatření hostitele.

## Ověřte si, co jste pochopili

Znamená samotné umístění aplikace do prvku iframe, že jí lze bezpečně důvěřovat? Ne. Prověřte
také aplikaci, oprávnění, zpracování zpráv a bezpečnostní opatření hostitele.

## Co dál

Návrat na [studijní cestu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->