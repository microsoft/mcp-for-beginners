# Základní pojmy MCP: hostitelé, klienti a servery

**Předchozí:** [Úvod do MCP](../00-Introduction/README.md) ·
**Další:** [Revize z 2026-07-28](./mcp-2026-07-28.md)

Tato lekce se vztahuje ke specifikaci [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Základní pojmy MCP](../../../translated_images/cs/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Kliknutím na obrázek výše spustíte volitelné video k lekci. Může zobrazovat
starší revizi protokolu; pro aktuální model požadavků použijte tuto lekci.

Protokol [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
poskytuje standardní způsob, jak mohou aplikace připojovat externí nástroje a
data. Velký jazykový model (LLM) může navrhnout použití nástroje, ale
aplikace rozhoduje, zda požadavek odešle a jaké informace poskytne.

**Předpoklady:** Přečtěte si [úvod](../00-Introduction/README.md). Není potřeba žádné
programovací prostředí ani účet a nejsou nutné ani předchozí zkušenosti s MCP,
abyste zvládli toto koncepční cvičení.

**Odhadovaná doba:** 20–40 minut bez přípravy a stahování. Přečtěte si
architekturu, primitiva serverů, tok informací a hlavní poznatky a poté
proveďte cvičení. Podrobnosti o protokolu a kód v konkrétních jazycích jsou
volitelným referenčním materiálem; vraťte se k nim po první lekci o serverech.

## Pojmy, které je třeba znát

- **Protokol:** dohodnutá pravidla pro výměnu zpráv.
- **Hostitel:** aplikace, kterou používáte. Její **klient** odesílá zprávy MCP
  **serveru**, programu, který poskytuje funkce.
- **Přenos:** způsob, jakým se zprávy přenášejí. Standardní vstup/a výstup (stdio) propojuje
  místní procesy; Streamable HTTP přenáší zprávy přes HTTP.
- **JSON-RPC:** formát požadavků a odpovědí zapsaných v JSON. A
  **schéma** popisuje strukturu a omezení dat, například vstupů nástrojů.
- **Možnost:** podporovaná funkce. **Zjišťování** umožňuje klientovi zjistit, co
  server podporuje; **URI** je identifikátor prostředku.
- **Požadavek s více výměnami (MRTR):** požadavek, u kterého server vrátí výsledek
  vyžadující vstup a klient může požadavek zopakovat s požadovaným vstupem.

## Hlavní cíle učení

Na konci této lekce budete umět:

- porozumět architektuře MCP klient-server.
- určit role a odpovědnosti hostitelů, klientů a serverů.
- analyzovat klíčové funkce, díky nimž je MCP flexibilní integrační vrstvou.
- poznat, jak v ekosystému MCP proudí informace.
- popsat bezpečný požadavek na nástroj a ověřit své porozumění na příkladu.

## Architektura MCP podrobněji

Ekosystém MCP je založen na modelu klient-server. Tato modulární struktura umožňuje aplikacím s umělou inteligencí efektivně komunikovat s nástroji, databázemi, rozhraními API a kontextovými zdroji. Pojďme si tuto architekturu rozdělit na její základní součásti.

Základem MCP je architektura klient-server, v níž se hostitelská aplikace může připojit k několika serverům:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Hostitelé MCP**: Programy, jako jsou VSCode, Claude Desktop, IDE nebo nástroje AI, které chtějí přistupovat k datům prostřednictvím MCP
- **Klienti MCP**: Komponenty protokolu, které udržují jeden logický vztah
  se serverem; požadavky MCP `2026-07-28` nejsou závislé na jednom trvalém
  připojení ani relaci
- **Servery MCP**: Nenáročné programy, z nichž každý zpřístupňuje konkrétní funkce prostřednictvím standardizovaného Model Context Protocol
- **Místní zdroje dat**: Soubory, databáze a služby ve vašem počítači, ke kterým mohou servery MCP bezpečně přistupovat
- **Vzdálené služby**: Externí systémy dostupné přes internet, ke kterým se servery MCP mohou připojit prostřednictvím rozhraní API.

Specifikace MCP je vyvíjející se standard, který používá verzování založené na datech
(ve formátu YYYY-MM-DD). Aktuální stabilní verze protokolu je **2026-07-28**
(ověřeno 3. prosince 2026). Viz
[specifikace protokolu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Aktuální vydání:** MCP `2026-07-28` činí protokol bezstavovým na
> transportní vrstvě tím, že odstraňuje `initialize` handshake a identifikátory relací na úrovni protokolu. Také formalizuje framework Extensions a označuje jako zastaralé
> Roots, Sampling a Logging ve prospěch novějších postupů. Viz
> vysvětlení a pokyny k migraci. Volitelné příklady kódu níže
> [Co se změnilo v MCP: specifikace 2026-07-28](./mcp-2026-07-28.md)
> obsahují vysvětlení a pokyny k migraci. Volitelné příklady kódu níže
> jsou určeny pro verzi `2026-07-28`; lekce o tomto vydání označuje historické srovnání.

### 1. Hostitelé

V rámci Model Context Protocol (MCP), **jsou hostitelé** aplikace s umělou inteligencí, které slouží jako hlavní rozhraní, jehož prostřednictvím uživatelé komunikují s protokolem. Hostitelé koordinují několik serverů MCP prostřednictvím vyhrazených klientů, přičemž pro každý server existuje jeden logický vztah klienta. Příklady hostitelů:

- **Aplikace AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Vývojová prostředí**: IDE a editory kódu s integrací MCP  
- **Vlastní aplikace**: Specializovaní agenti a nástroje AI

**Hostitelé** jsou aplikace, které koordinují interakce s modely AI. Jejich úkolem je:

- **Orchestrace modelů AI**: Spouštět LLM nebo s nimi interagovat za účelem generování odpovědí a koordinace pracovních postupů AI
- **Správa vztahů s klienty**: Vytvořit a spravovat jednoho klienta MCP pro každý server MCP, který
  hostitel používá
- **Ovládání uživatelského rozhraní**: Zajišťovat průběh konverzace, interakce s uživateli a prezentaci odpovědí  
- **Vynucování zabezpečení**: Řídit oprávnění, bezpečnostní omezení a ověřování
- **Zajištění souhlasu uživatele**: Spravovat schvalování sdílení dat a spouštění nástrojů uživatelem

### 2. Klienti

**Klienti** jsou komponenty protokolu, které hostitel vytváří pro konkrétní servery MCP. Jde o logický vztah jedna ku jedné, nikoli o požadavek na
trvalé síťové připojení. V MCP
každý požadavek je `2026-07-28`samostatný
a může jej zpracovat kterákoli instance serveru.

**Klienti** jsou konektorové komponenty hostitelské aplikace. Jejich úkolem je:

- **Komunikace protokolem**: Odesílat požadavky JSON-RPC 2.0, například `tools/call`, `resources/read`, a `prompts/get`; zpráva uživatele v chatu sama o sobě není požadavkem MCP
- **Zjišťování funkcí**: Používat `server/discover` ke zjištění podporovaných funkcí serveru,
  verzí protokolu a rozšíření
- **Spouštění nástrojů**: Odesílat volání nástrojů schválená hostitelem a vracet výsledky hostiteli
- **Aktualizace v reálném čase**: Přihlásit se k odběru podporovaných oznámení o změnách pomocí `subscriptions/listen`
- **Zpracování odpovědí**: Dekódovat výsledky protokolu; hostitel rozhoduje, co se dostane k modelu a do uživatelského rozhraní

### 3. Servery

**Servery** jsou programy, které klientům MCP poskytují kontext, nástroje a funkce. Mohou běžet místně (na stejném počítači jako hostitel) nebo vzdáleně (na externích platformách)a odpovídají za zpracování požadavků klientů a poskytování strukturovaných odpovědí. Konkrétní funkce zpřístupňují prostřednictvím standardizovaného Model Context Protocol.

**Servery** jsou služby, které poskytují kontext a funkce. Jejich úkolem je:

- **Registrace funkcí**: Registrovat a zpřístupňovat dostupná primitiva (prostředky, výzvy, nástroje) klientům
- **Zpracování požadavků**: Přijímat a zpracovávat volání nástrojů, požadavky na prostředky a požadavky na výzvy od klientů
- **Poskytování kontextu**: Poskytovat kontextové informace a data, která zlepšují odpovědi modelu
- **Správa stavu**: Udržovat stav aplikace pomocí explicitních identifikátorů předávaných
  v případě potřeby v požadavcích; MCP `2026-07-28` nemá relace na úrovni protokolu
- **Oznámení v reálném čase**: Odesílat oznámení o změnách pouze klientům, kteří se k jejich odběru přihlásili prostřednictvím `subscriptions/listen`; průběh související s požadavkem zůstává ve streamu odpovědi původního požadavku

Servery může vyvíjet kdokoli, kdo chce rozšířit schopnosti modelu o specializované funkce. Podporují nasazení na místním počítači i na vzdálených systémech.

### 4. Primitiva serverů

Servery v rámci Model Context Protocol (MCP) poskytují tři základní **primitiva** která definují základní stavební prvky bohatých interakcí mezi klienty, hostiteli a jazykovými modely. Tato primitiva určují typy kontextových informací a akcí dostupných prostřednictvím protokolu.

Servery MCP mohou zpřístupňovat libovolnou kombinaci následujících tří základních primitiv:

#### Prostředky

**Prostředky** jsou zdroje dat, které poskytují kontextové informace aplikacím AI. Představují statický nebo dynamický obsah, jenž může zlepšit porozumění modelu a jeho rozhodování:

- **Kontextová data**: Strukturované informace a kontext určené ke zpracování modelem AI
- **Znalostní báze**: Úložiště dokumentů, články, příručky a výzkumné práce
- **Místní zdroje dat**: Soubory, databáze a informace o místním systému  
- **Externí data**: Odpovědi rozhraní API, webové služby a data vzdálených systémů
- **Dynamický obsah**: Data v reálném čase, která se aktualizují podle vnějších podmínek

Prostředky jsou označeny identifikátory URI a lze je vyhledávat pomocí `resources/list` a načítat pomocí `resources/read` metod:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Tyto URI jsou názorné identifikátory, nikoli požadavky na přístup k daným systémům.
Parametrizované prostředky se inzerují pomocí `resources/templates/list`.
Hostitel vybírá, který obsah prostředků zahrne do kontextu modelu.

#### Výzvy

**Výzvy** jsou opakovaně použitelné šablony, které pomáhají strukturovat interakce s jazykovými modely. Poskytují standardizované vzorce interakce a šablonovité pracovní postupy:

- **Interakce založené na šablonách**: Předem strukturované zprávy a úvody konverzací
- **Šablony pracovních postupů**: Standardizované posloupnosti pro běžné úkoly a interakce
- **Příklady few-shot**: Šablony s příklady pro zadávání pokynů modelu
- **Pokyny vybrané hostitelem**: Šablony, které hostitel může zahrnout do kontextu modelu; nejde o způsob, jakým by server mohl přepsat systémové pokyny hostitele
- **Dynamické šablony**: Parametrizované výzvy, které se přizpůsobují konkrétním kontextům

Výzvy podporují nahrazování proměnných a lze je vyhledávat pomocí `prompts/list` a načítat pomocí `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Jde o ukázkový text šablony, nikoli o zprávu přenášenou protokolem MCP ani o povinnou
syntaxi interpolace. Náhradu argumentů implementuje server; uživatel
obvykle vybírá výzvu prostřednictvím hostitele.

#### Nástroje

**Nástroje** jsou spustitelné funkce, jejichž použití může navrhnout model. Hostitel uplatňuje zásady a kontroluje souhlas, poté jeho klient MCP odešle volání serveru. Nástroje představují „slovesa“ ekosystému MCP:

- **Spustitelné funkce**: Jednotlivé operace, které modely mohou volat s konkrétními parametry
- **Integrace externích systémů**: Volání rozhraní API, dotazy do databází, operace se soubory, výpočty
- **Jedinečná identita**: Každý nástroj má odlišný název, popis a schéma parametrů
- **Strukturované I/O**: Nástroje přijímají ověřené parametry a vracejí strukturované odpovědi s určenými typy
- **Možnosti provádění akcí**: Umožňují modelům provádět akce v reálném světě a získávat aktuální data

Nástroje jsou definovány pomocí JSON Schema pro ověřování parametrů a vyhledávají se prostřednictvím `tools/list` a spouštějí pomocí `tools/call`. Nástroje mohou obsahovat také **ikony** jako další metadata pro lepší zobrazení v uživatelském rozhraní.

**Anotace nástrojů**: Nástroje podporují anotace chování (např. `readOnlyHint`, `destructiveHint`) které popisují zamýšlené chování. Jde o nedůvěryhodné nápovědy, nikoli o udělení oprávnění nebo důkaz bezpečnosti.

Tato koncepční definice nástroje jsou data protokolu, nikoli volání registrace SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Server ověřuje argumenty a uplatňuje výchozí hodnoty za vynechané argumenty ve své
implementaci; anotace JSON Schema `default` nedoplňuje hodnoty.
Při přizpůsobování nástrojů MCP pro poskytovatele modelu zachovejte celé
`inputSchema`, včetně `$defs`, odkazů a klíčových slov pro kompozici. Ne
rekonstruujte jej pouze z `properties` a `required`. Pokud poskytovatel
některou funkci schématu nepodporuje, uveďte toto omezení místo toho, abyste
omezení tiše odstranili. Zachovejte ověřování na straně serveru, i když ověřuje také hostitel.
Viz závěrečná pravidla pro [schémata nástrojů](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitiva klientů

V rámci Model Context Protocol (MCP), **mohou klienti** zpřístupňovat primitiva, která serverům umožňují požádat hostitelskou aplikaci o další funkce. Tato primitiva na straně klienta umožňují vytvářet bohatší a interaktivnější implementace serverů, které mohou využívat schopnosti modelů AI a interakce s uživateli.

### Sampling

> **V MCP je označeno jako zastaralé `2026-07-28`:** Sampling je nadále dostupné kvůli
> kompatibilitě, nové implementace by však měly integrovat přímo rozhraní API
> poskytovatele LLM. Může být odstraněno v první revizi specifikace vydané
> 28. července 2027 nebo později. Viz
> [Co se změnilo v MCP: specifikace 2026-07-28](./mcp-2026-07-28.md).

**Sampling** umožňuje serverům požadovat od aplikace AI klienta dokončení textu jazykovým modelem. Toto primitivum umožňuje serverům využívat schopnosti LLM, aniž by obsahovaly vlastní závislosti na modelech:

- **Přístup nezávislý na modelu**: Servery mohou požadovat dokončení, aniž by zahrnovaly sady SDK LLM nebo spravovaly přístup k modelu
- **AI vázaná na požadavek**: Server může při zpracování podporovaného požadavku klienta požádat o dokončení, podléhá to zásadám hostitele
- **Rekurzivní interakce s LLM**: Podpora složitých případů, kdy servery potřebují pomoc AI se zpracováním
- **Dynamické generování obsahu**: Umožňuje serverům vytvářet kontextové odpovědi pomocí modelu hostitele
- **Podpora volání nástrojů**: Servery mohou zahrnout `tools` a `toolChoice` parametry, které modelu klienta umožní volat nástroje během samplingu

V této revizi je kvůli kompatibilitě do požadavku sampling vloženo `sampling/createMessage` v rámci
požadavku `InputRequiredResult`; nejde o nezávislé RPC ze serveru ke klientovi.

### Roots

> **V MCP je označeno jako zastaralé `2026-07-28`:** Roots je nadále dostupné kvůli
> kompatibilitě, nové implementace by však měly předávat adresáře nebo soubory prostřednictvím
> parametry nástrojů, URI zdrojů nebo konfigurace serveru. Kořeny jsou způsobilé
> k odstranění v první revizi specifikace vydané dne nebo po 28. červenci
> 2027. Viz
> [Co se změnilo v MCP: specifikace z 28. 7. 2026](./mcp-2026-07-28.md).

**Kořeny** poskytují standardizovaný způsob, jak mohou klienti identifikovat umístění souborového systému
relevantní pro servery:

- **Nápověda k souborovému systému**: Určují adresáře a soubory relevantní pro požadavek
- **Oddělená autorizace**: Neudělují přístup ani nevytvářejí bezpečnostní hranici
- **Možnosti pro jednotlivé požadavky**: Klienti oznamují podporu kořenů v metadatech požadavku
- **Identifikace pomocí URI**: Kořeny používají `file://` URI k identifikaci přístupných adresářů a souborů

V MCP `2026-07-28`, server požaduje `roots/list` prostřednictvím
`InputRequiredResult` při zpracování podporovaného požadavku klienta. Klient
vrátí kořeny při opakování původního požadavku.

### Vyžádání informací

**Vyžádání informací** umožňuje serverům požadovat od uživatelů další informace nebo potvrzení prostřednictvím rozhraní klienta:

- **Požadavky na vstup od uživatele**: Servery mohou podle potřeby požadovat další informace pro provedení nástroje
- **Dialogová okna s žádostí o potvrzení**: Žádost o schválení citlivých nebo významných operací od uživatele
- **Interaktivní pracovní postupy**: Umožňují serverům vytvářet postupné interakce s uživatelem
- **Dynamické shromažďování parametrů**: Shromažďování chybějících nebo volitelných parametrů během provádění nástroje

Vyžádání informací používá metodu `elicitation/create` uvnitř
`InputRequiredResult` ke shromažďování vstupů uživatele prostřednictvím rozhraní klienta.
Hostitel musí oznamovat příslušnou schopnost vyžádání informací. Může požadavek odmítnout
nebo zrušit a server nesmí předpokládat, že dojde k opakování. Vyžádání informací ve formuláři
nesmí sloužit ke shromažďování hesel, tokenů ani jiných citlivých přihlašovacích údajů.

**Vyžádání informací v režimu URL**: Servery mohou požádat o webovou interakci mimo pásmo.
Hostitel zobrazí cíl ke kontrole uživateli; dokončení této interakce
samo o sobě nepředstavuje oprávnění provést nesouvisející akci nástroje. V této
revizi se klient dozví výsledek opakováním původního požadavku, nikoli
prostřednictvím `notifications/elicitation/complete`.

### Protokolování

> **V MCP je zastaralé `2026-07-28`:** Protokolování zůstává dostupné kvůli
> kompatibilitě, ale nové implementace by měly používat `stderr` se stdio a
> OpenTelemetry pro strukturovatelné pozorování systému. Protokolování je způsobilé k odstranění
> v první revizi specifikace vydané dne nebo po 28. červenci 2027. Viz
> [Co se změnilo v MCP: specifikace z 28. 7. 2026](./mcp-2026-07-28.md).

**Protokolování** umožňuje serverům odesílat klientům strukturované zprávy protokolu pro ladění, monitorování a provozní přehled:

- **Podpora ladění**: Umožňuje serverům poskytovat podrobné protokoly provádění pro řešení problémů
- **Provozní monitorování**: Odesílání aktualizací stavu a výkonnostních metrik klientům
- **Hlášení chyb**: Poskytování podrobného kontextu chyb a diagnostických informací
- **Auditní záznamy**: Vytváření úplných protokolů operací a rozhodnutí serveru

Protokolování kvůli kompatibilitě vyžaduje `io.modelcontextprotocol/logLevel` v
původním požadavku; `_meta`; bez něj server nesmí vysílat
`notifications/message`. `logging/setLevel` bylo odstraněno. Diagnostické
protokoly nikdy nezapisujte do stdout serveru stdio, který je vyhrazen pro zprávy protokolu.

## Tok informací v MCP

Protokol Model Context (MCP) definuje strukturovaný tok informací mezi hostiteli, klienty, servery a modely. Porozumění tomuto toku pomáhá objasnit zpracování požadavků uživatelů i začlenění externích nástrojů a dat do odpovědí modelu.

- **Hostitel vytvoří klienta**
  Hostitel vytvoří protokolového klienta pro server pomocí stdio nebo Streamable HTTP, což jsou dva standardní přenosy. Vlastní přenosy vyžadují výslovnou dohodu; WebSocket není standardním přenosem MCP.

- **Zjištění verze a schopností**
  Klient může zavolat `server/discover` a zjistit podporované verze a schopnosti serveru. Každý požadavek obsahuje svou verzi a schopnosti klienta v `_meta`; inicializační handshake nezakládá relaci.

- **Požadavek uživatele**  
  Uživatel komunikuje s hostitelem (například zadá výzvu nebo příkaz). Hostitel koordinuje konverzaci s modelem; klient MCP nenahrazuje hostitele ani nevolá model jeho jménem.

- **Použití zdroje nebo nástroje**  
  - Klient může od serveru požadovat další kontext nebo zdroje (například soubory, záznamy v databázi nebo články ve znalostní bázi) pro rozšíření porozumění modelu.
  - Pokud model navrhne použití nástroje (například načtení dat nebo provedení výpočtu), hostitel před odesláním názvu a argumentů serveru klientem ověří oprávnění a případné požadované schválení.

- **Provedení serverem**  
  Server přijme požadavek na zdroj nebo nástroj, provede potřebné operace (například spuštění funkce, dotaz do databáze nebo načtení souboru)a vrátí výsledky klientovi ve strukturovaném formátu.

- **Vytvoření odpovědi**  
  Klient vrátí výsledek protokolu hostiteli. Hostitel považuje obsah serveru za nedůvěryhodná data a rozhodne, co zahrnout do interakce s modelem.

- **Zobrazení výsledku**  
  Hostitel zobrazí uživateli odpověď modelu a relevantní výsledky nástrojů nebo zdrojů. MCP nestandardizuje API poskytovatele modelu ani uživatelské rozhraní hostitele.

Tento tok umožňuje MCP podporovat pokročilé, interaktivní aplikace AI zohledňující kontext tím, že bezproblémově propojuje modely s externími nástroji a zdroji dat.

## Architektura a vrstvy protokolu

MCP se skládá ze dvou odlišných architektonických vrstev, které společně tvoří úplný komunikační rámec:

### Datová vrstva

Vrstva **dat** implementuje základní protokol MCP pomocí **JSON-RPC 2.0** jako svého základu. Tato vrstva definuje strukturu zpráv, sémantiku a vzorce interakce:

#### Základní komponenty

- **Protokol JSON-RPC 2.0**: Veškerá komunikace používá standardizovaný formát zpráv JSON-RPC 2.0 pro volání metod, odpovědi a oznámení
- **Správa verzí a zjišťování**: Oznamuje verzi protokolu a schopnosti klienta v každém požadavku; `server/discover` zpřístupňuje podporu serveru
- **Primitiva serveru**: Umožňuje serverům poskytovat základní funkce prostřednictvím nástrojů, zdrojů a výzev
- **Vstup od klienta**: Používá MRTR k vyžádání informací od uživatele (žádost o dodatečné informace); Sampling a Roots zůstávají zastaralými funkcemi kvůli kompatibilitě
- **Oznámení**: Odděluje odběr změn se souhlasem od průběhu souvisejícího s požadavkem

#### Klíčové funkce

- **Vyjednávání verze protokolu**: Používá verzování založené na datech (YYYY-MM-DD) k zajištění kompatibility
- **Zjišťování schopností**: Klienti mohou zjišťovat schopnosti serveru a oznamovat své vlastní v každém požadavku
- **Výslovný stav aplikace**: Stav se předává běžnými argumenty, například identifikátorem košíku vytvořeným serverem, nikoli skrytými relacemi protokolu; identifikátor nikdy nenahrazuje autorizaci

### Transportní vrstva

Vrstva **přenosu** spravuje komunikační kanály, rámování zpráv a ověřování účastníků MCP:

#### Podporované mechanismy přenosu

1. **Přenos STDIO**:
   - Používá JSON-RPC oddělené znaky nového řádku na standardním vstupu/a výstupu pro přímou komunikaci mezi procesy
   - Vhodné pro místní procesy na stejném počítači bez naslouchajícího serveru HTTP
   - Běžně se používá pro implementace místních serverů MCP

2. **Přenos Streamable HTTP**:
   - Používá HTTP POST pro zprávy od klienta k serveru  
   - Vrací buď JSON, nebo události Server-Sent Events omezené na požadavek (SSE) jako odpověď, tedy proud událostí přes HTTP; klienti HTTP musí podporovat obě možnosti
   - Umožňuje komunikaci se vzdálenými servery přes sítě
   - Pro chráněné vzdálené servery používá specifikaci autorizace OAuth protokolu MCP
   - Nemá samostatný proud událostí GET; změny, k jejichž odběru se klient přihlásil, používají proud odpovědi `subscriptions/listen` protokolu

#### Abstrakce přenosu

Transportní vrstva abstrahuje podrobnosti komunikace od datové vrstvy a umožňuje používat stejný formát zpráv JSON-RPC 2.0 napříč všemi mechanismy přenosu. Díky této abstrakci mohou aplikace bezproblémově přecházet mezi místními a vzdálenými servery.

### Bezpečnostní aspekty

Implementace MCP musí dodržovat několik zásadních bezpečnostních principů, aby zajistily bezpečné a důvěryhodné interakce napříč všemi operacemi protokolu:

- **Souhlas a kontrola uživatele**: Uživatelé musí výslovně souhlasit před přístupem k jakýmkoli datům nebo provedením operací. Měli by mít jasnou kontrolu nad tím, která data sdílejí a které akce povolují, s podporou intuitivního uživatelského rozhraní pro kontrolu a schvalování činností.

- **Ochrana soukromí dat**: Uživatelská data by měla být zpřístupněna pouze s výslovným souhlasem a musí být chráněna odpovídajícími kontrolami přístupu. Implementace MCP musí chránit před neoprávněným přenosem dat a zajistit zachování soukromí během všech interakcí.

- **Bezpečnost nástrojů**: Zpřístupněte používané nástroje i jejich volání, umožněte uživatelům jejich odmítnutí a vyžadujte potvrzení citlivých nebo závažných operací. MCP nenařizuje samostatné potvrzovací dialogové okno pro každé volání. Autorizace na straně serveru je stále nutná, i když hostitel volání schválil.

Jde o odpovědnost za implementaci, nikoli o záruky poskytované pouhým
používáním MCP. U HTTP ověřujte `Origin`, místní vývojové naslouchací procesy omezte na
loopback a ověřujte chráněné požadavky. Viz
[požadavky na zabezpečení přenosu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Příklady kódu: klíčové komponenty

Tyto úplné servery stdio zpřístupňují `add` nástroj. Aritmetika zachovává příklad
deterministický: není potřeba API pro počasí, přihlašovací údaje ani účet u poskytovatele modelu.
Každá sada SDK zajišťuje rámování, zjišťování, metadata pro jednotlivé požadavky a obálky výsledků.
Použijte klienta nakonfigurovaného pro MCP `2026-07-28`, nikoli klienta pouze pro `initialize`.
Jde o referenční implementace, nikoli o předpoklady pro koncepční
cvičení. Pro návodné nastavení spusťte
[lekci o prvním serveru](../03-GettingStarted/01-first-server/README.md) místo toho;
obsahuje prostředí i pracovní postup testování.

### .NET: atributy a vkládání závislostí

Pomocí .NET SDK 10 vytvořte konzolový projekt a přidejte připnuté balíčky:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Nahraďte `Program.cs` tímto:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Sestavte pomocí `dotnet build`. Nakonfigurujte klienta MCP tak, aby spustil `dotnet` s
sestavenou `ConceptsServer.dll` cestou jako argumentem. Použijte sestavený soubor DLL
místo `dotnet run` , aby výstup sestavení nemohl poškodit stdout.
Atributy popisují nástroj; obecný hostitel .NET jej zaregistruje a řídí
vypnutí serverového procesu. Tato abstrakce hostování v .NET není hostitelem AI
popsaným dříve v lekci.
Výslovná verze protokolu odmítá zastaralou inicializaci.

Zdroje: [Rychlý úvod k C# SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
a [možnost verze protokolu](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderní funkce serveru

Sada Java SDK rozděluje moderní protokol do
`io.modelcontextprotocol.modern`. Funkce nástroje poskytuje operaci výpisu
i vyhledávání podle názvu; přenos obsluhuje protokol bez inicializačního
handshaku.

S JDK 25 a Mavenem vytvořte prázdný adresář projektu a vložte do něj
`pom.xml` tento soubor:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Vytvořte adresáře `src/main/java` v projektu a uložte do nich následující obsah jako
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Sestavte třídu a zkopírujte její běhové závislosti:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Nakonfigurujte klienta tak, aby spustil `java` s argumenty `-cp`,
`target/classes;target/dependency/*`a `AddServer`, přičemž jako pracovní adresář použije adresář
. V systémech Linux a macOS použijte jako oddělovač cest v classpath `:` místo
`;` . Funkce ověřuje argumenty ještě před spuštěním obslužné rutiny. Udržujte proces spuštěný pomocí
až do uzavření stdin. `start().block()` dokud se stdin neuzavře.

Pro projekt Java založený na frameworku a pokyny k sestavení použijte
[řešení Java pro první server](../03-GettingStarted/01-first-server/solution/java/README.md).
Zdroje: [moderní ukázkový server stdio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
a [ověřená funkce nástroje](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: typové nápovědy a dekorátory

Použijte Python 3.13.17 a oficiální balíček `mcp` , nikoli samostatný
balíček třetí strany `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Spusťte instalační příkaz pomocí aktuální verze pip, která podporuje `--python`, nebo
aktivujte `.venv` a spusťte `python -m pip install "mcp==2.3.0"`.
Uložte jako `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Nakonfigurujte klienta tak, aby spustil interpret Pythonu z virtuálního prostředí
s absolutní cestou `server.py` . Typové nápovědy vytvoří schéma argumentů;
dekorátor zaregistruje funkci. Tento server podporuje moderní požadavky;
sada SDK podporuje také starší klienty, proto při kontrole této lekce
`2026-07-28` nakonfigurujte klienta výslovně pro

Zdroj: [minimální server Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
a [implementace serveru](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schémata a továrna serveru

Použijte Node.js 26.14.0. V prázdném adresáři nainstalujte modulární balíček serveru
a Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Uložte jako `server.mjs` (přípona `.mjs` umožňuje moduly ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Nakonfigurujte klienta tak, aby spustil `node` s absolutní cestou `server.mjs` .
`registerTool` přiřadí ověřené schéma k jeho implementaci.
`serveStdio` volí moderní způsob obsluhy; přímé připojení serveru k
`StdioServerTransport` je v této sadě SDK zastaralým postupem, i když je nakonfigurována
verze. `legacy: "reject"` zabraňuje nechtěnému návratu k náhradnímu řešení.

Zdroje: [Příklady registrace TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
a [moderní vstupní bod stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Vyzkoušejte stejnou operaci v různých jazycích

Pokud jste již nakonfigurovali moderního klienta, odešlete `server/discover`a poté `tools/list`a zavolejte `add`
pomocí `{"a": 2, "b": 3}`. Výsledek by měl představovat `5`. SDK mohou zabalit
primitivní výsledek odlišně, proto zkontrolujte `content` a případně
`structuredContent` místo předpokladu, že každé SDK vrátí totožný text.
Odešlete také nečíselný argument a ověřte, že operace skončí chybou, místo aby vrátila
úspěšný součet. Zkontrolujte podporované verze při zjišťování informací a skutečná metadata
požadavku: samotný běžící proces nedokazuje, který protokol obsluhuje.

Všechny čtyři vložené servery používají stdio a čekají na vstup klienta; spuštění jednoho z nich v
běžném terminálu nezobrazí odpověď chatu. Vyhraďte stdout výhradně
pro zprávy MCP a pro diagnostiku použijte stderr. Pokud klient nemůže spustit
server, zkontrolujte spustitelný soubor, absolutní cestu ke skriptu nebo knihovně DLL, jeho pracovní
adresář a nainstalovanou verzi SDK. Pokud se zjišťování informací nezdaří, zkontrolujte, zda klient používá
místo `2026-07-28` starší inicializační výměny.
Zkontrolujte stderr serveru, místo abyste předpokládali, že běžící proces
odpovídá. Návod na klienta najdete v lekci
[o klientech](../03-GettingStarted/02-client/README.md).

## Zabezpečení a autorizace

MCP obsahuje několik vestavěných konceptů a mechanismů pro správu zabezpečení a autorizace v rámci celého protokolu:

1. **Řízení oprávnění nástrojů**:  
  Klienti mohou pro každý požadavek nebo pracovní postup určit, které nástroje může model používat.
  Tím se snižuje riziko nechtěného zpřístupnění modelu, nejde však o řízení
  přístupu na straně serveru. Server musí volajícího nezávisle autorizovat při každém požadavku.

2. **Autentizace**:  
  Chráněné vzdálené servery se řídí specifikací autorizace OAuth protokolu MCP.
  Ověřujte nosné tokeny určené pro daný prostředek a rozlišujte
  autentizaci (kdo volá) od autorizace (co smí dělat).

3. **Ověřování**:  
  Každý nástroj definuje očekávané typy a omezení a server musí před vykonáním
  ověřit argumenty. Samotná validace schématu nezabrání injekci:
  používejte parametrizované databázové dotazy, bezpečná rozhraní API pro podprocesy a v implementaci jasně vymezte
  hranice cest.

4. **Omezení rychlosti**:  
  Servery MCP mohou zavést omezení rychlosti volání nástrojů a přístupu k prostředkům, aby
  zabránily zneužití a zajistily spravedlivé využívání prostředků serveru. Limity lze
  uplatňovat podle uživatele, přihlašovacích údajů, operace nebo globálně.

Kombinací těchto mechanismů MCP poskytuje bezpečný základ pro integraci jazykových modelů s externími nástroji a zdroji dat a uživatelům i vývojářům umožňuje podrobně řídit přístup a používání.

## Zprávy protokolu a tok komunikace

Komunikace MCP používá strukturované zprávy **JSON-RPC 2.0** k zajištění jasné a spolehlivé interakce mezi hostiteli, klienty a servery. Protokol definuje konkrétní vzory zpráv pro různé typy operací:

### Základní typy zpráv

#### Metadata požadavku a zjišťování informací

- **Metadata jednotlivých požadavků**: Každý `2026-07-28` požadavek je samostatný.
  Verze protokolu a schopnosti klienta v `_meta` jsou povinné. Identita klienta
  je (`clientInfo`) doporučená (SHOULD): ukázky v tomto kurzu ji posílají jako
  konvenci a přijímají požadavky i bez ní. Všechny tři údaje jsou tvrzeními klienta, která si sám deklaruje,
  nikoli autentizací; nikdy na jejich základě požadavek neautorizujte.
  Tento `identity-is-optional` krok v
  [přepisu komunikace 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  to ověřuje.
- **`server/discover` Požadavek**: Získává podporované verze protokolu, identitu serveru,
  schopnosti a rozšíření, když je klient potřebuje.
- **Hlavičky Streamable HTTP**: Požadavky HTTP obsahují `MCP-Protocol-Version` a
  `Mcp-Method`; `tools/call`, `resources/read`, a také `prompts/get` obsahují
  `Mcp-Name`, odpovídající hodnotě v těle zprávy `name` nebo prostředku `uri`. Hlavička protokolu
  musí odpovídat metadatům verze v těle zprávy.

Handshake `initialize`/`notifications/initialized` a ID relací na úrovni protokolu patří ke starším verzím protokolu a nejsou součástí MCP
MCP `2026-07-28`.

#### Zprávy pro zjišťování informací

- **`tools/list` Požadavek**: Zjišťuje dostupné nástroje na serveru
- **`resources/list` Požadavek**: Vypisuje dostupné prostředky (zdroje dat)
- **`prompts/list` Požadavek**: Získává dostupné šablony promptů

#### Zprávy pro vykonávání

- **`tools/call` Požadavek**: Spouští konkrétní nástroj se zadanými parametry
- **`resources/read` Požadavek**: Získává obsah konkrétního prostředku
- **`prompts/get` Požadavek**: Načítá šablonu promptu s volitelnými parametry

#### Požadavky na vstup na straně klienta

- **`elicitation/create`**: Server požádá prostřednictvím klienta o vstup od uživatele
  během zpracování požadavku klienta.
- **`sampling/createMessage`**: Zastaralý požadavek serveru na dokončení LLM.
- **`roots/list`**: Zastaralý požadavek serveru na kořenové adresáře systému souborů klienta.

V rámci `2026-07-28`požadavky na vstup od serveru ke klientovi používají vícekrokový vzor
`InputRequiredResult` místo spoléhání na trvalou relaci.

#### Oznamovací zprávy

Oznámení změn vyžadují podporovaný `subscriptions/listen` požadavek s
odpovídajícím filtrem výslovného souhlasu a potvrzením. Nejsou rozesílána
všem připojeným klientům:

- **`notifications/tools/list_changed`**: Server oznamuje klientovi změny nástrojů
- **`notifications/resources/list_changed`**: Server oznamuje klientovi změny prostředků  
- **`notifications/prompts/list_changed`**: Server oznamuje klientovi změny promptů

Průběh vázaný na požadavek `notifications/progress` vyžaduje token průběhu od
klienta a zůstává spojen s původním požadavkem, nikoli s proudem odběru
oznámení změn. Výsledky dokončených zjišťovacích požadavků, výpisů a čtení
prostředků, které lze ukládat do mezipaměti, vyžadují `ttlMs` a `cacheScope`; používejte deklarovanou dobu
aktuálnosti a oddělujte soukromé mezipaměti podle kontextu autorizace, nikoli pouze podle
uživatele. Neukládejte do mezipaměti průběžné výsledky MRTR ani výsledky opakovaných pokusů obsahujících
`inputResponses` nebo `requestState`. Viz
[odběry](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
a [ukládání do mezipaměti](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Struktura zprávy

Všechny zprávy MCP odpovídají formátu JSON-RPC 2.0 a obsahují:

- **Zprávy požadavků**: Obsahují `id` a `method`; moderní požadavky MCP navíc vyžadují `params._meta`, přestože je v základním JSON-RPC `params` volitelné
- **Zprávy odpovědí**: Obsahují `id` a buď `result` nebo `error`  
- **Oznamovací zprávy**: Obsahují `method` a volitelné `params` (žádná `id` ani odpověď se neočekává)

Úspěšné objekty výsledků také vyžadují `resultType`: `"complete"` pro konečný
výsledek nebo `"input_required"` pro průběžný výsledek MRTR. Chybějící
`resultType` považujte za `"complete"` pouze u serveru se starší revizí protokolu; server z 2026-07-28 jej MUSÍ posílat. Klient MUSÍ považovat
neznámou hodnotu za neplatnou. Chyby protokolu
`resultType` hodnotu, kterou nezná, za neplatnou. Chyby protokolu používají
JSON-RPC `error`; chyba při vykonávání nástroje může být místo toho dokončeným
výsledkem nástroje s `isError: true`. Ani jedno nepovažujte za úspěšný výstup.

Tato strukturovaná komunikace zajišťuje spolehlivé, sledovatelné a rozšiřitelné interakce podporující pokročilé scénáře, jako jsou aktualizace v reálném čase, řetězení nástrojů a robustní zpracování chyb.

### Rozšíření Tasks

V MCP `2026-07-28`jsou Tasks oficiálním rozšířením, nikoli experimentální
základní funkcí. Používá přepracovaný `tasks/get`, `tasks/update`, a
`tasks/cancel` životní cyklus; `tasks/list` bylo odstraněno. Experimentální rozhraní API
`2025-11-25` Tasks není s tímto rozšířením zpětně kompatibilní. Viz
[Co se změnilo v MCP: specifikace z 2026-07-28](./mcp-2026-07-28.md).

**Tasks** poskytují trvalé obálky vykonávání pro pozdější získání výsledků a
sledování stavu:

- **Dlouhotrvající operace**: Sledování náročných výpočtů, automatizace pracovních postupů a dávkového zpracování
- **Odložené výsledky**: Dotazování na stav úloh a získávání výsledků po dokončení operací
- **Sledování stavu**: Monitorování průběhu úloh prostřednictvím definovaných stavů životního cyklu
- **Vícekrokové operace**: Podpora složitých pracovních postupů zahrnujících více interakcí

Tasks obalují standardní požadavky MCP a umožňují asynchronní vzory vykonávání operací, které nelze dokončit okamžitě.

## Klíčové poznatky

- **Architektura**: MCP používá architekturu klient-server, v níž hostitelé spravují více připojení klientů k serverům
- **Účastníci**: Ekosystém zahrnuje hostitele (aplikace umělé inteligence), klienty (konektory protokolu)a servery (poskytovatele schopností)
- **Mechanismy přenosu**: Komunikace podporuje stdio (místní) a Streamable
  HTTP (vzdálený); `2026-07-28` odstraňuje samostatný proud událostí GET
- **Základní primitiva**: Servery zpřístupňují nástroje (spustitelné funkce), prostředky (zdroje dat)a prompty (šablony)
- **Primitiva klienta**: Elicitation podporuje vstup od uživatele, zatímco Sampling a
  Roots zůstávají zachovány pouze jako zastaralé funkce pro zajištění kompatibility
- **Rozšíření**: Oficiální rozšíření Tasks poskytuje trvalé obálky
  vykonávání pro dlouhotrvající operace
- **Základ protokolu**: Postaven na JSON-RPC 2.0 s verzováním podle data
  (aktuální: `2026-07-28`)
- **Možnosti v reálném čase**: Podporuje odběry změn s výslovným souhlasem a oznámení průběhu vázaná na požadavek
- **Zabezpečení na prvním místě**: Výslovný souhlas uživatele, ochrana soukromí dat a zabezpečený přenos jsou základními požadavky

## Cvičení

Procvičujte bez nutnosti cokoli instalovat:

1. Uživatel požádá asistenta, aby sečetl 2 a 3. Určete hostitele, klienta, server,
   nástroj, vstup a výsledek v tomto scénáři.
2. Uveďte jeden krok, který by měl hostitel provést před důležitým voláním nástroje.
3. Navrhněte nástroj užitečný ve vašem oboru. Napište jeho název, vstupní parametry,
   očekávaný výstup a situaci, ve které by jej model mohl navrhnout.

**Zkontrolujte svou práci:** Aplikace asistenta je hostitel, její komponenta MCP
je klient a program kalkulačky je server. Jeho `add` nástroj
přijímá `2` a `3` a vrací `5`. Hostitel by měl akci zobrazit a požádat
o potvrzení, pokud je citlivá nebo závažná; server musí
požadavek přesto autorizovat. Odpověď vašeho vlastního nástroje se může lišit.

---

## Co dál

Pokračujte na [revizi z 2026-07-28](./mcp-2026-07-28.md) a seznamte se
s aktuálním modelem požadavků a naučte se rozpoznávat starší příklady. Poté vytvořte
[první server](../03-GettingStarted/01-first-server/README.md). Následuje lekce
[o zabezpečení](../02-Security/README.md) v úvodní praktické
části.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->