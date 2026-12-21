# Základné koncepty MCP: hostitelia, klienti a servery

**Predchádzajúce:** [Úvod do MCP](../00-Introduction/README.md) ·
**Nasledujúce:** [Revízia z 2026-07-28](./mcp-2026-07-28.md)

Táto lekcia vychádza zo špecifikácie [MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Základné koncepty MCP](../../../translated_images/sk/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Kliknutím na obrázok vyššie si môžete pozrieť voliteľné video k lekcii. Môže zobrazovať
staršiu revíziu protokolu; aktuálny model požiadaviek nájdete v tejto lekcii.

Protokol [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
poskytuje štandardný spôsob, ako môžu aplikácie pripojiť externé nástroje a
údaje. Veľký jazykový model (LLM) môže navrhnúť použitie nástroja, ale
o tom, či požiadavku odošle a aké údaje poskytne, rozhoduje aplikácia.

**Predpoklad:** Prečítajte si [úvod](../00-Introduction/README.md). Nie je potrebné
programovacie prostredie, účet ani predchádzajúce skúsenosti s MCP na
pochopenie konceptuálneho cvičenia.

**Odhadovaný čas:** 20–40 minút bez času potrebného na nastavenie a stiahnutie súborov. Prečítajte si
architektúru, primitíva servera, tok informácií a kľúčové poznatky a potom
vypracujte cvičenie. Podrobnosti o protokole a kód špecifický pre jednotlivé jazyky sú
voliteľné referenčné materiály; vráťte sa k nim po prvej lekcii o serveroch.

## Pojmy, ktoré treba poznať

- **Protokol:** dohodnuté pravidlá na výmenu správ.
- **Hostiteľ:** aplikácia, ktorú používate. Jej **klient** odosiela správy MCP
  **serveru**, programu, ktorý poskytuje možnosti.
- **Transport:** spôsob, akým sa prenášajú správy. Štandardný vstup/a výstup (stdio) prepája
  lokálne procesy; Streamable HTTP odosiela správy cez HTTP.
- **JSON-RPC:** formát požiadaviek a odpovedí zapísaných vo formáte JSON. A
  **schéma** opisuje štruktúru a obmedzenia údajov, napríklad vstupov nástrojov.
- **Možnosť:** podporovaná funkcia. **Zisťovanie** umožňuje klientovi zistiť, čo
  server podporuje; **URI** je identifikátor prostriedku.
- **Požiadavka s viacerými spiatočnými cestami (MRTR):** požiadavka, pri ktorej server vráti výsledok
  vyžadujúci vstup a klient môže požiadavku zopakovať s požadovaným vstupom.

## Kľúčové vzdelávacie ciele

Na konci tejto lekcie budete vedieť:

- Pochopiť architektúru klient-server MCP.
- Rozpoznať úlohy a zodpovednosti hostiteľov, klientov a serverov.
- Analyzovať hlavné funkcie, vďaka ktorým je MCP flexibilnou integračnou vrstvou.
- Zistiť, ako v ekosystéme MCP prúdia informácie.
- Opísať bezpečnú požiadavku na nástroj a overiť si porozumenie na príklade.

## Architektúra MCP: bližší pohľad

Ekosystém MCP je založený na modeli klient-server. Táto modulárna štruktúra umožňuje aplikáciám AI efektívne pracovať s nástrojmi, databázami, rozhraniami API a kontextovými prostriedkami. Rozoberme si túto architektúru na jej základné súčasti.

MCP je založené na architektúre klient-server, v ktorej sa hostiteľská aplikácia môže pripojiť k viacerým serverom:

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

- **Hostitelia MCP**: Programy, ako sú VSCode, Claude Desktop, IDE alebo nástroje AI, ktoré chcú prostredníctvom MCP pristupovať k údajom
- **Klienti MCP**: Komponenty protokolu, ktoré udržiavajú jeden logický vzťah
  so serverom; požiadavky MCP `2026-07-28` nezávisia od jedného trvalého
  pripojenia ani relácie
- **Servery MCP**: Odľahčené programy, z ktorých každý poskytuje konkrétne možnosti prostredníctvom štandardizovaného Model Context Protocol
- **Lokálne zdroje údajov**: Súbory, databázy a služby vo vašom počítači, ku ktorým môžu servery MCP bezpečne pristupovať
- **Vzdialené služby**: Externé systémy dostupné cez internet, ku ktorým sa servery MCP môžu pripájať prostredníctvom rozhraní API.

Špecifikácia MCP je vyvíjajúci sa štandard, ktorý používa verziovanie založené na dátumoch
(vo formáte RRRR-MM-DD). Aktuálna stabilná verzia protokolu je **2026-07-28**
(overené 3. decembra 2026). Pozrite si
[špecifikáciu protokolu z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Aktuálne vydanie:** MCP `2026-07-28` zabezpečuje bezstavovosť protokolu na
> transportnej vrstve odstránením `initialize` handshake a identifikátorov
> relácií na úrovni protokolu. Formalizuje tiež rámec Extensions a označuje Roots, Sampling a Logging za zastarané v prospech novších vzorov. Pozrite si
> vysvetlenie a pokyny na migráciu v článku
> [Čo sa zmenilo v MCP: Špecifikácia z 2026-07-28](./mcp-2026-07-28.md)
> nižšie uvedené voliteľné príklady kódu
> sú určené pre verziu `2026-07-28`; lekcia o vydaní uvádza jeho historické porovnanie.

### 1. Hostitelia

V rámci Model Context Protocol (MCP), **sú hostitelia** aplikácie AI, ktoré slúžia ako hlavné rozhranie, cez ktoré používatelia pracujú s protokolom. Hostitelia koordinujú viacero serverov MCP prostredníctvom vyhradených klientov – jeden logický vzťah klienta pre každý server. Medzi príklady hostiteľov patria:

- **Aplikácie AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Vývojové prostredia**: IDE a editory kódu s integráciou MCP  
- **Vlastné aplikácie**: Špecializovaní agenti a nástroje AI

**Hostitelia** sú aplikácie, ktoré koordinujú interakcie s modelmi AI. Ich úlohou je:

- **Orchestrácia modelov AI**: Spúšťať modely LLM alebo s nimi pracovať pri generovaní odpovedí a koordinácii pracovných postupov AI
- **Správa vzťahov s klientmi**: Vytvoriť a spravovať jedného klienta MCP pre každý server MCP,
  ktorý hostiteľ používa
- **Ovládanie používateľského rozhrania**: Spravovať priebeh konverzácie, interakcie s používateľom a zobrazovanie odpovedí  
- **Zabezpečenie**: Riadiť povolenia, bezpečnostné obmedzenia a overovanie
- **Správa súhlasu používateľa**: Spravovať schvaľovanie zdieľania údajov a vykonávania nástrojov používateľom

### 2. Klienti

**Klienti** sú komponenty protokolu, ktoré hostiteľ vytvára pre konkrétne servery MCP. Ide o
logický vzťah jedna k jednej, nie o požiadavku na trvalé
sieťové pripojenie. V MCP `2026-07-28`je každá požiadavka
samostatná a môže ju obslúžiť ľubovoľná inštancia servera.

**Klienti** sú konektorové komponenty v rámci hostiteľskej aplikácie. Ich úlohou je:

- **Komunikácia protokolom**: Odosielať požiadavky JSON-RPC 2.0, napríklad `tools/call`, `resources/read`a `prompts/get`; správa používateľa v chate sama osebe nie je požiadavkou MCP
- **Zisťovanie možností**: Používať `server/discover` na zistenie podporovaných funkcií servera
  verzií protokolu, možností a rozšírení
- **Vykonávanie nástrojov**: Odosielať volania nástrojov, ktoré hostiteľ povolil, a vracať ich výsledky hostiteľovi
- **Aktualizácie v reálnom čase**: Prihlásiť sa na odber podporovaných oznámení o zmenách prostredníctvom `subscriptions/listen`
- **Spracovanie odpovedí**: Dekódovať výsledky protokolu; hostiteľ rozhoduje, čo sa odošle modelu a zobrazí v používateľskom rozhraní

### 3. Servery

**Servery** sú programy, ktoré poskytujú klientom MCP kontext, nástroje a možnosti. Môžu bežať lokálne (na tom istom počítači ako hostiteľ) alebo vzdialene (na externých platformách), pričom zodpovedajú za spracovanie požiadaviek klientov a poskytovanie štruktúrovaných odpovedí. Servery poskytujú konkrétne funkcie prostredníctvom štandardizovaného Model Context Protocol.

**Servery** sú služby, ktoré poskytujú kontext a možnosti. Ich úlohou je:

- **Registrácia funkcií**: Registrovať a sprístupňovať dostupné primitíva (prostriedky, výzvy, nástroje) klientom
- **Spracovanie požiadaviek**: Prijímať a vykonávať volania nástrojov, požiadavky na prostriedky a požiadavky na výzvy od klientov
- **Poskytovanie kontextu**: Poskytovať kontextové informácie a údaje na zlepšenie odpovedí modelu
- **Správa stavu**: Udržiavať stav aplikácie pomocou explicitných identifikátorov, ktoré sa podľa potreby
  odovzdávajú v požiadavkách; MCP `2026-07-28` nemá relácie na úrovni protokolu
- **Oznámenia v reálnom čase**: Odosielať oznámenia o zmenách iba klientom, ktorí sa prihlásili na ich odber prostredníctvom `subscriptions/listen`; priebeh súvisiaci s požiadavkou zostáva v toku odpovede pôvodnej požiadavky

Servery môže vyvíjať ktokoľvek, aby rozšíril možnosti modelov o špecializované funkcie. Podporujú nasadenie lokálne aj vzdialene.

### 4. Primitíva servera

Servery v rámci Model Context Protocol (MCP) poskytujú tri základné **primitíva** ktoré definujú základné stavebné prvky bohatých interakcií medzi klientmi, hostiteľmi a jazykovými modelmi. Tieto primitíva určujú typy kontextových informácií a akcií dostupných prostredníctvom protokolu.

Servery MCP môžu poskytovať ľubovoľnú kombináciu nasledujúcich troch základných primitív:

#### Prostriedky

**Prostriedky** sú zdroje údajov, ktoré aplikáciám AI poskytujú kontextové informácie. Predstavujú statický alebo dynamický obsah, ktorý môže zlepšiť porozumenie modelu a jeho rozhodovanie:

- **Kontextové údaje**: Štruktúrované informácie a kontext určené na spracovanie modelom AI
- **Znalostné databázy**: Úložiská dokumentov, články, príručky a výskumné práce
- **Lokálne zdroje údajov**: Súbory, databázy a informácie o lokálnom systéme  
- **Externé údaje**: Odpovede rozhraní API, webové služby a údaje zo vzdialených systémov
- **Dynamický obsah**: Údaje v reálnom čase, ktoré sa menia podľa vonkajších podmienok

Prostriedky sa identifikujú pomocou URI a možno ich zisťovať prostredníctvom `resources/list` a načítavať prostredníctvom metód `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Tieto URI sú ilustračné identifikátory, nie požiadavky na prístup k daným systémom.
Parametrizované prostriedky sa oznamujú prostredníctvom `resources/templates/list`.
Hostiteľ vyberá, ktorý obsah prostriedku zahrnie do kontextu modelu.

#### Výzvy

**Výzvy** sú opakovane použiteľné šablóny, ktoré pomáhajú štruktúrovať interakcie s jazykovými modelmi. Poskytujú štandardizované vzory interakcií a pracovné postupy založené na šablónach:

- **Interakcie založené na šablónach**: Vopred štruktúrované správy a úvody konverzácií
- **Šablóny pracovných postupov**: Štandardizované postupnosti pre bežné úlohy a interakcie
- **Príklady s niekoľkými ukážkami**: Šablóny založené na príkladoch na zadávanie pokynov modelu
- **Pokyny vybrané hostiteľom**: Šablóny, ktoré hostiteľ môže zahrnúť do kontextu modelu; server nimi nemôže nahradiť systémové pokyny hostiteľa
- **Dynamické šablóny**: Parametrizované výzvy, ktoré sa prispôsobujú konkrétnemu kontextu

Výzvy podporujú nahrádzanie premenných a možno ich zisťovať prostredníctvom `prompts/list` a načítavať pomocou `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Toto je ilustračný text šablóny, nie správa prenášaná protokolom MCP ani požadovaná
syntax interpolácie. Server implementuje nahrádzanie argumentov; používateľ
si výzvu zvyčajne vyberá prostredníctvom hostiteľa.

#### Nástroje

**Nástroje** sú vykonateľné funkcie, ktorých použitie môže navrhnúť model. Hostiteľ uplatňuje pravidlá a kontroluje súhlas; potom jeho klient MCP odošle serveru požiadavku na vykonanie. Nástroje predstavujú „slovesá“ ekosystému MCP:

- **Vykonateľné funkcie**: Samostatné operácie, ktoré môžu modely vyvolať s konkrétnymi parametrami
- **Integrácia s externými systémami**: Volania rozhraní API, databázové dotazy, operácie so súbormi a výpočty
- **Jednoznačná identita**: Každý nástroj má jedinečný názov, opis a schému parametrov
- **Štruktúrované I/O**: Nástroje prijímajú overené parametre a vracajú štruktúrované odpovede s určenými typmi
- **Možnosti vykonávania akcií**: Umožňujú modelom vykonávať akcie v reálnom svete a získavať aktuálne údaje

Nástroje sa definujú pomocou JSON Schema na overovanie parametrov, zisťujú sa prostredníctvom `tools/list` a vykonávajú sa cez `tools/call`. Nástroje môžu obsahovať aj **ikony** ako dodatočné metadáta na lepšie zobrazenie v používateľskom rozhraní.

**Anotácie nástrojov**: Nástroje podporujú anotácie správania (napr. `readOnlyHint`, `destructiveHint`) ktoré opisujú zamýšľané správanie. Ide o nedôveryhodné informácie, nie o udelenie povolenia ani dôkaz bezpečnosti.

Táto konceptuálna definícia nástroja je údaj protokolu, nie volanie na registráciu v súprave SDK:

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

Server overuje argumenty a v prípade vynechaných argumentov uplatňuje predvolené hodnoty vo svojej
implementácii; anotácia JSON Schema `default` nedopĺňa hodnoty.
Pri prispôsobovaní nástrojov MCP pre poskytovateľa modelu zachovajte úplnú
`inputSchema`schému vrátane `$defs`odkazov a kľúčových slov na skladanie. Ne
zostavujte ju nanovo iba z `properties` a `required`. Ak poskytovateľ nepodporuje
niektorú funkciu schémy, oznámte toto obmedzenie namiesto tichého odstránenia
obmedzení. Zachovajte overovanie na strane servera, aj keď overuje aj hostiteľ.
Pozrite si záverečné pravidlá [pre schému nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitíva klienta

V rámci Model Context Protocol (MCP), **môžu klienti** poskytovať primitíva, ktoré umožňujú serverom vyžiadať si od hostiteľskej aplikácie ďalšie možnosti. Tieto primitíva na strane klienta umožňujú vytvárať bohatšie a interaktívnejšie implementácie serverov, ktoré môžu využívať možnosti modelov AI a interakcie s používateľmi.

### Sampling

> **V MCP je označený za zastaraný `2026-07-28`:** Sampling zostáva dostupný z dôvodu
> kompatibility, ale nové implementácie by sa mali priamo integrovať s rozhraním API poskytovateľa LLM.
> Môže byť odstránený v prvej revízii špecifikácie
> vydanej 28. júla 2027 alebo neskôr. Pozrite si
> [Čo sa zmenilo v MCP: Špecifikácia z 2026-07-28](./mcp-2026-07-28.md).

**Sampling** umožňuje serverom požadovať od aplikácie AI klienta dokončenia textu jazykovým modelom. Toto primitívum poskytuje serverom prístup k možnostiam LLM bez potreby začleňovať vlastné závislosti od modelu:

- **Nezávislý prístup k modelu**: Servery môžu požadovať dokončenia bez začleňovania súprav SDK pre LLM alebo správy prístupu k modelu
- **AI viazaná na požiadavku**: Server môže počas spracúvania podporovanej požiadavky klienta požadovať dokončenie v súlade s pravidlami hostiteľa
- **Rekurzívne interakcie s LLM**: Podporuje zložité scenáre, v ktorých servery potrebujú pomoc AI pri spracovaní
- **Dynamické generovanie obsahu**: Umožňuje serverom vytvárať kontextové odpovede pomocou modelu hostiteľa
- **Podpora volaní nástrojov**: Servery môžu zahrnúť `tools` a `toolChoice` parametre, ktoré umožnia modelu klienta počas samplingu vyvolať nástroje

V tejto revízii sa pri samplingu kvôli kompatibilite vkladá `sampling/createMessage` do
správy `InputRequiredResult`; nejde o samostatné volanie RPC zo servera klientovi.

### Roots

> **V MCP je označený za zastaraný `2026-07-28`:** Roots zostáva dostupný z dôvodu
> kompatibility, ale nové implementácie by mali odovzdávať adresáre alebo súbory cez
> parametrov nástrojov, URI zdrojov ani konfigurácie servera. Korene možno
> odstrániť v prvej revízii špecifikácie vydanej 28. júla
> 2027 alebo neskôr. Pozrite si
> [Čo sa zmenilo v MCP: špecifikácia z 28. 7. 2026](./mcp-2026-07-28.md).

**Korene** poskytujú štandardizovaný spôsob, akým môžu klienti identifikovať umiestnenia súborového systému
relevantné pre servery:

- **Rady pre súborový systém**: Identifikujú adresáre a súbory relevantné pre požiadavku
- **Oddelené od autorizácie**: Neudeľujú prístup ani nevynucujú bezpečnostnú hranicu
- **Možnosť na úrovni požiadavky**: Klienti oznamujú podporu koreňov v metadátach požiadavky
- **Identifikácia pomocou URI**: Korene používajú `file://` URI na identifikáciu prístupných adresárov a súborov

V MCP `2026-07-28`, server požaduje `roots/list` prostredníctvom
`InputRequiredResult` počas spracovania podporovanej požiadavky klienta. Klient
vráti korene pri opätovnom odoslaní pôvodnej požiadavky.

### Vyžiadanie informácií

**Vyžiadanie informácií** umožňuje serverom žiadať od používateľov dodatočné informácie alebo potvrdenie prostredníctvom rozhrania klienta:

- **Žiadosti o vstup od používateľa**: Servery môžu podľa potreby požiadať o dodatočné informácie na vykonanie nástroja
- **Dialógové okná potvrdenia**: Vyžadujú súhlas používateľa pri citlivých operáciách alebo operáciách s významným dosahom
- **Interaktívne pracovné postupy**: Umožňujú serverom vytvárať podrobné interakcie s používateľmi, krok za krokom
- **Dynamický zber parametrov**: Zhromažďuje chýbajúce alebo voliteľné parametre počas vykonávania nástroja

Vyžiadanie informácií používa metódu `elicitation/create` v rámci
`InputRequiredResult` na získanie vstupu od používateľa prostredníctvom rozhrania klienta.
Hostiteľ musí oznámiť príslušnú schopnosť vyžiadania informácií. Môže žiadosť odmietnuť
alebo zrušiť a server nesmie predpokladať, že dôjde k opakovaniu. Formulárové vyžiadanie informácií
nesmie zhromažďovať heslá, tokeny ani iné citlivé prihlasovacie údaje.

**Vyžiadanie informácií v režime URL**: Servery môžu požadovať webovú interakciu mimo pásma.
Hostiteľ zobrazí cieľovú adresu používateľovi na kontrolu; dokončenie tejto interakcie
samo osebe nepredstavuje autorizáciu na vykonanie nesúvisiacej akcie nástroja. V tejto
revízii sa klient dozvie výsledok opätovným odoslaním pôvodnej požiadavky, nie
prostredníctvom `notifications/elicitation/complete`.

### Zaznamenávanie

> **V MCP je zastarané `2026-07-28`:** Zaznamenávanie je naďalej dostupné
> kvôli spätnej kompatibilite, no nové implementácie by mali používať `stderr` so štandardným vstupom a výstupom
> a OpenTelemetry na štruktúrovanú observabilitu. Zaznamenávanie možno odstrániť
> v prvej revízii špecifikácie vydanej 28. júla 2027 alebo neskôr. Pozrite si
> [Čo sa zmenilo v MCP: špecifikácia z 28. 7. 2026](./mcp-2026-07-28.md).

**Zaznamenávanie** umožňuje serverom odosielať klientom štruktúrované správy protokolu na ladenie, monitorovanie a prevádzkový prehľad:

- **Podpora ladenia**: Umožňuje serverom poskytovať podrobné záznamy vykonávania na riešenie problémov
- **Prevádzkové monitorovanie**: Odosiela klientom aktualizácie stavu a metriky výkonu
- **Hlásenie chýb**: Poskytuje podrobné informácie o chybách a diagnostické údaje
- **Auditné záznamy**: Vytvára podrobné záznamy o operáciách a rozhodnutiach servera

Zaznamenávanie kvôli spätnej kompatibilite vyžaduje `io.modelcontextprotocol/logLevel` v
pôvodnej požiadavke; bez neho server nesmie odosielať `_meta`; bez neho server nesmie odosielať
`notifications/message`. `logging/setLevel` bolo odstránené. Diagnostické záznamy nikdy nezapisujte
na štandardný výstup servera so štandardným vstupom a výstupom, ktorý je vyhradený správam protokolu.

## Tok informácií v MCP

Protokol Model Context ((MCP)) definuje štruktúrovaný tok informácií medzi hostiteľmi, klientmi, servermi a modelmi. Pochopenie tohto toku pomáha objasniť, ako sa spracúvajú požiadavky používateľov a ako sa do odpovedí modelu začleňujú externé nástroje a údaje.

- **Hostiteľ vytvorí klienta**
  Hostiteľ vytvorí protokolového klienta pre server pomocou štandardného vstupu a výstupu alebo prenosu Streamable HTTP, čo sú dva štandardné prenosy. Vlastné prenosy vyžadujú výslovnú dohodu; WebSocket nie je štandardným prenosom MCP.

- **Zisťovanie verzie a schopností**
  Klient môže zavolať `server/discover` a zistiť podporované verzie a schopnosti servera. Každá požiadavka obsahuje svoju verziu a schopnosti klienta v `_meta`; inicializačný handshake nevytvára reláciu.

- **Požiadavka používateľa**  
  Používateľ komunikuje s hostiteľom (napríklad zadá výzvu alebo príkaz). Hostiteľ koordinuje konverzáciu s modelom; klient MCP nenahrádza hostiteľa ani nevolá model v jeho mene.

- **Použitie zdroja alebo nástroja**  
  - Klient môže od servera vyžiadať dodatočný kontext alebo zdroje (napríklad súbory, záznamy databázy alebo články znalostnej bázy) na obohatenie porozumenia modelu.
  - Ak model navrhne použitie nástroja (napríklad na získanie údajov alebo vykonanie výpočtu), hostiteľ skontroluje povolenia a prípadný požadovaný súhlas ešte predtým, ako jeho klient odošle serveru názov a argumenty.

- **Vykonanie na serveri**  
  Server prijme požiadavku na zdroj alebo nástroj, vykoná potrebné operácie (napríklad spustí funkciu, vykoná dotaz do databázy alebo načíta súbor), a vráti výsledky klientovi v štruktúrovanom formáte.

- **Generovanie odpovede**  
  Klient vráti výsledok protokolu hostiteľovi. Hostiteľ považuje obsah servera za nedôveryhodné údaje a rozhodne, čo zahrnie do interakcie s modelom.

- **Zobrazenie výsledku**  
  Hostiteľ zobrazí používateľovi odpoveď modelu a relevantné výsledky nástrojov alebo zdrojov. MCP neštandardizuje API poskytovateľa modelu ani používateľské rozhranie hostiteľa.

Tento tok umožňuje MCP podporovať pokročilé, interaktívne aplikácie AI citlivé na kontext tým, že bezproblémovo prepája modely s externými nástrojmi a zdrojmi údajov.

## Architektúra a vrstvy protokolu

MCP pozostáva z dvoch odlišných architektonických vrstiev, ktoré spolu tvoria úplný komunikačný rámec:

### Dátová vrstva

Vrstva **údajov** implementuje základný protokol MCP s využitím **JSON-RPC 2.0** ako základu. Táto vrstva definuje štruktúru správ, sémantiku a vzory interakcie:

#### Základné komponenty

- **Protokol JSON-RPC 2.0**: Celá komunikácia používa štandardizovaný formát správ JSON-RPC 2.0 na volania metód, odpovede a oznámenia
- **Verziovanie a zisťovanie**: V každej požiadavke uvádza verziu protokolu a schopnosti klienta; `server/discover` zverejňuje podporu servera
- **Primitíva servera**: Umožňuje serverom poskytovať základné funkcie prostredníctvom nástrojov, zdrojov a výziev
- **Vstup od klienta**: Na vyžiadanie vstupu od používateľa používa MRTR (žiadosť o dodatočný vstup); Sampling a Roots zostávajú zastaranými funkciami spätnej kompatibility
- **Oznámenia**: Oddeľuje dobrovoľne aktivované odbery zmien od priebehu súvisiaceho s požiadavkami

#### Kľúčové funkcie

- **Vyjednávanie verzie protokolu**: Používa verziovanie podľa dátumu (RRRR-MM-DD) na zaistenie kompatibility
- **Zisťovanie schopností**: Klienti môžu zisťovať schopnosti servera a deklarovať svoje vlastné v každej požiadavke
- **Výslovný stav aplikácie**: Stav sa sprístupňuje prostredníctvom bežných argumentov, napríklad identifikátora košíka vytvoreného serverom, nie prostredníctvom skrytých relácií protokolu; identifikátor nikdy nenahrádza autorizáciu

### Transportná vrstva

Vrstva **prenosu** spravuje komunikačné kanály, rámcovanie správ a autentifikáciu medzi účastníkmi MCP:

#### Podporované mechanizmy prenosu

1. **Prenos STDIO**:
   - Používa JSON-RPC oddelené znakmi nového riadka na štandardnom vstupe/a výstupe na priamu komunikáciu medzi procesmi
   - Vhodný pre lokálne procesy na tom istom počítači bez HTTP listenera
   - Bežne sa používa pri implementácii lokálnych serverov MCP

2. **Prenos Streamable HTTP**:
   - Používa HTTP POST na správy od klienta serveru  
   - Vracajú sa buď údaje JSON, alebo udalosti odosielané serverom, obmedzené na konkrétnu požiadavku ((SSE)) ako odpoveď, teda prúd udalostí cez HTTP; HTTP klienti musia podporovať oboje
   - Umožňuje vzdialenú komunikáciu so servermi cez siete
   - Pre chránené vzdialené servery používa špecifikáciu autorizácie OAuth pre MCP
   - Nemá samostatný prúd udalostí GET; zmeny, ktorých odber bol aktivovaný, používajú prúd odpovede `subscriptions/listen` POST

#### Abstrakcia prenosu

Transportná vrstva abstrahuje komunikačné detaily od dátovej vrstvy a umožňuje používať rovnaký formát správ JSON-RPC 2.0 vo všetkých mechanizmoch prenosu. Táto abstrakcia umožňuje aplikáciám bezproblémovo prepínať medzi lokálnymi a vzdialenými servermi.

### Bezpečnostné hľadiská

Implementácie MCP musia dodržiavať niekoľko zásadných bezpečnostných princípov, aby zabezpečili bezpečné a dôveryhodné interakcie pri všetkých operáciách protokolu:

- **Súhlas a kontrola používateľa**: Používatelia musia výslovne súhlasiť s prístupom k údajom alebo vykonaním operácií. Mali by mať jasnú kontrolu nad tým, ktoré údaje zdieľajú a ktoré akcie povoľujú; v tom im majú pomáhať intuitívne používateľské rozhrania na kontrolu a schvaľovanie činností.

- **Ochrana súkromia údajov**: Údaje používateľov sa smú sprístupniť iba s ich výslovným súhlasom a musia byť chránené vhodnými prístupovými kontrolami. Implementácie MCP musia brániť neoprávnenému prenosu údajov a zabezpečiť ochranu súkromia počas všetkých interakcií.

- **Bezpečnosť nástrojov**: Zviditeľnite dostupné nástroje aj ich volania, umožnite používateľom ich odmietnuť a vyžadujte potvrdenie citlivých operácií alebo operácií s významnými dôsledkami. MCP nevyžaduje samostatné dialógové okno potvrdenia pri každom volaní. Autorizácia na strane servera je naďalej potrebná aj vtedy, keď hostiteľ volanie schválil.

Ide o povinnosti implementácie, nie o záruky, ktoré automaticky poskytuje samotné
používanie MCP. Pri HTTP overujte `Origin`a lokálne vývojové listenery viažte na adresu
loopback; chránené požiadavky autentifikujte. Pozrite si
[požiadavky na zabezpečenie prenosu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Príklady kódu: kľúčové komponenty

Tieto kompletné servery so štandardným vstupom a výstupom sprístupňujú nástroj `add` . Aritmetika zachováva príklad
deterministický: netreba API počasia, prihlasovacie údaje ani konto poskytovateľa modelu.
Každá súprava SDK spracúva rámcovanie, zisťovanie, metadáta jednotlivých požiadaviek a obálky výsledkov.
Použite klienta nakonfigurovaného pre MCP `2026-07-28`, nie klienta určeného iba pre `initialize`.
Ide o referenčné implementácie, nie o nevyhnutnú podmienku koncepčného
cvičenia. Ak chcete postupovať podľa návodu na nastavenie, spustite
[lekciu o prvom serveri](../03-GettingStarted/01-first-server/README.md) ;
poskytuje prostredie a pracovný postup testovania.

### .NET: atribúty a vkladanie závislostí

Vytvorte konzolový projekt pomocou .NET SDK 10 a pridajte pripnuté balíky:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Nahraďte `Program.cs` týmto:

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

Zostavte pomocou `dotnet build`. Nakonfigurujte klienta MCP tak, aby spúšťal `dotnet` pomocou
skompilovanej `ConceptsServer.dll` cesty ako argumentu. Použite skompilovaný súbor DLL
namiesto `dotnet run` , aby výstup zostavenia nemohol narušiť štandardný výstup.
Atribúty opisujú nástroj; generický hostiteľ .NET ho zaregistruje a riadi
vypnutie serverového procesu. Táto abstrakcia hostovania v .NET nie je hostiteľom AI
opísaným skôr v lekcii.
Výslovná verzia protokolu odmieta zastaranú inicializáciu.

Zdroje: [Rýchly štart súpravy SDK# C # v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
a [možnosť verzie protokolu](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderné funkcie servera

Súprava SDK pre Javu rozdeľuje moderný protokol na
`io.modelcontextprotocol.modern`. Funkcia nástroja poskytuje operáciu na vypísanie zoznamu
aj vyhľadávanie podľa názvu; prenos obsluhuje protokol bez inicializačného
handshaku.

Vytvorte prázdny adresár projektu pomocou JDK 25 a Mavenu a vložte doň
`pom.xml` tento súbor:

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

Vytvorte adresáre `src/main/java` v projekte a uložte do nich tento súbor ako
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

Zostavte triedu a skopírujte jej závislosti za behu:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Nakonfigurujte klienta tak, aby spúšťal `java` s argumentmi `-cp`,
`target/classes;target/dependency/*`a `AddServer`, pričom ako pracovný adresár použite adresár
projektu. V systémoch Linux a macOS použite ako oddeľovač ciest v classpath `:` namiesto
`;` . Funkcia overí argumenty pred spustením obslužnej rutiny. Proces udržiavajte v chode pomocou
až do zatvorenia štandardného vstupu. `start().block()` kým sa štandardný vstup nezatvorí.

Ak chcete projekt v Jave založený na frameworku a pokyny na zostavenie, použite riešenie
[prvého servera v Jave](../03-GettingStarted/01-first-server/solution/java/README.md).
Zdroje: [moderná testovacia zostava servera so štandardným vstupom a výstupom](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
a [overená funkcia nástroja](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: typové nápovedy a dekorátory

Použite Python 3.13.17 a oficiálny balík `mcp` , nie samostatný balík
tretej strany `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Spustite inštalačný príkaz pomocou aktuálnej verzie pip, ktorá podporuje `--python`, alebo
aktivujte `.venv` a spustite `python -m pip install "mcp==2.3.0"`.
Uložte ako `server.py`:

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

Nakonfigurujte klienta tak, aby spúšťal interpret Pythonu z virtuálneho prostredia
s absolútnou cestou `server.py` . Typové nápovedy vytvárajú schému argumentov;
dekorátor registruje funkciu. Tento server podporuje moderné požiadavky;
súprava SDK podporuje aj zastaraných klientov, preto pri kontrole tejto lekcie
`2026-07-28` nakonfigurujte klienta výslovne pre

Zdroj: [minimálny server Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
a [implementácia servera](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schémy a továreň servera

Použite Node.js 26.14.0. V prázdnom adresári nainštalujte modulárny balík servera
a Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Uložte ako `server.mjs` (prípona `.mjs` umožňuje moduly ES):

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

Nakonfigurujte klienta tak, aby spúšťal `node` s absolútnou cestou `server.mjs` .
`registerTool` priraďuje overenú schému k jej implementácii.
`serveStdio` vyberá moderný spôsob obsluhy; priame pripojenie servera k
`StdioServerTransport` je v tejto súprave SDK zastaraný spôsob, aj keď je nakonfigurovaná
verzia. `legacy: "reject"` zabraňuje neúmyselnému návratu na zastaraný režim.

Zdroje: [príklady registrácie TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
a [moderný vstupný bod stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Vyskúšajte rovnakú operáciu v rôznych jazykoch

Ak už máte nakonfigurovaného moderného klienta, odošlite `server/discover`a potom `tools/list`a zavolajte `add`
s `{"a": 2, "b": 3}`. Výsledok by mal predstavovať `5`. SDK môžu zabaliť
primitívny výsledok odlišne, preto skontrolujte `content` a ak je k dispozícii, aj
`structuredContent` namiesto predpokladu, že každé SDK vracia rovnaký text.
Odošlite aj nečíselný argument a overte, že požiadavka zlyhá namiesto vrátenia
úspešného súčtu. Skontrolujte podporované verzie pri zisťovaní schopností a skutočné metadáta
požiadavky: samotný bežiaci proces nedokazuje, aký protokol poskytuje.

Všetky štyri vložené servery používajú stdio a čakajú na vstup od klienta; ak ich spustíte v
bežnom termináli, nezobrazí sa odpoveď chatu. Štandardný výstup vyhraďte výhradne
pre správy MCP a diagnostiku zapisujte na štandardný chybový výstup. Ak klient nedokáže spustiť
server, skontrolujte spustiteľný súbor, absolútnu cestu k skriptu alebo DLL, jeho pracovný
adresár a nainštalovanú verziu SDK. Ak zisťovanie schopností zlyhá, skontrolujte, či klient používa
namiesto staršieho inicializačného nadviazania spojenia. `2026-07-28` Skontrolujte štandardný chybový výstup servera a nepredpokladajte, že bežiaci proces
odpovedá. Ak chcete postupovať podľa návodu pre klienta, pozrite si
lekciu o klientoch
[Zabezpečenie a autorizácia](../03-GettingStarted/02-client/README.md).

## MCP obsahuje niekoľko vstavaných konceptov a mechanizmov na správu zabezpečenia a autorizácie v rámci celého protokolu:

Riadenie oprávnení nástrojov

1. **Klienti môžu určiť, ktoré nástroje smie model použiť pre každú požiadavku alebo pracovný postup.**:  
  Znižuje to náhodné sprístupnenie modelu, ale nejde o riadenie prístupu na strane servera.
  Server musí volajúceho nezávisle autorizovať pri každej požiadavke.
  Autentifikácia

2. **Chránené vzdialené servery sa riadia špecifikáciou autorizácie OAuth pre MCP.**:  
  Overte tokeny nositeľa určené pre daný zdroj a rozlišujte medzi
  autentifikáciou
  kto volá (a autorizáciou) čo smie robiť (Validácia).

3. **Každý nástroj definuje očakávané typy a obmedzenia a server musí pred vykonaním overiť**:  
  argumenty. Samotná validácia schémy nezabráni injekcii:
  používajte parametrizované databázové dotazy, bezpečné rozhrania API pre podprocesy a výslovne definované hranice
  ciest v implementácii.
  Obmedzovanie frekvencie požiadaviek

4. **Servery MCP môžu na predchádzanie zneužívaniu a zabezpečenie spravodlivého využívania serverových zdrojov**:  
  zaviesť obmedzovanie frekvencie volaní nástrojov a prístupu k zdrojom. Limity frekvencie možno
  uplatňovať na používateľa, prihlasovacie údaje, operáciu alebo globálne.
  Kombináciou týchto mechanizmov MCP poskytuje bezpečný základ na integráciu jazykových modelov s externými nástrojmi a zdrojmi údajov a zároveň používateľom a vývojárom umožňuje podrobne riadiť prístup a používanie.

Správy protokolu a tok komunikácie

## Komunikácia MCP používa štruktúrované správy

JSON-RPC 2.0 **na zabezpečenie jasnej a spoľahlivej interakcie medzi hostiteľmi, klientmi a servermi. Protokol definuje konkrétne vzory správ pre rôzne typy operácií:** Základné typy správ

### Metadáta požiadaviek a zisťovanie schopností

#### Metadáta jednotlivých požiadaviek

- **Každá**: požiadavka je samostatná. `2026-07-28` Verzia protokolu a schopnosti klienta v
  sú povinné. Identita klienta `_meta` je
  odporúčaná, nie povinná: ukážky v tomto kurze ju odosielajú ako (`clientInfo`) konvenciu a prijímajú požiadavky aj bez nej. Všetky tri sú tvrdenia klienta o sebe, nie overenie totožnosti; nikdy na základe
  nich neautorizujte požiadavku. Tento krok
  v
  drôtovom zázname komunikácie verzie 3.17 `identity-is-optional` to overuje.
  [Požiadavka](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  Získa podporované verzie protokolu, identitu servera, jeho schopnosti a rozšírenia, keď ich klient potrebuje.
- **`server/discover` Hlavičky Streamable HTTP**: Požiadavky HTTP obsahujú
  a
- **, a tiež obsahujú**: , čo zodpovedá časti tela `MCP-Protocol-Version` alebo zdroja
  `Mcp-Method`; `tools/call`, `resources/read`. Hlavička protokolu `prompts/get` sa musí zhodovať s metadátami verzie v tele.
  `Mcp-Name`Nadviazanie spojenia a identifikátory relácie na úrovni protokolu patria `name` k starším revíziám protokolu a nie sú súčasťou MCP `uri`Správy zisťovania schopností
  Požiadavka

Zistí dostupné nástroje zo servera `initialize`/`notifications/initialized` Požiadavka
Vypíše dostupné zdroje `2026-07-28`.

#### zdroje údajov

- **`tools/list` Požiadavka**: Získa dostupné šablóny výziev
- **`resources/list` Správy vykonávania**: Požiadavka (Vykoná konkrétny nástroj s poskytnutými parametrami)
- **`prompts/list` Požiadavka**: Získa obsah konkrétneho zdroja

#### Požiadavka

- **`tools/call` Načíta šablónu výzvy s voliteľnými parametrami**: Požiadavky na vstup na strane klienta
- **`resources/read` Server počas spracovania požiadavky klienta prostredníctvom klientského rozhrania**: požiada používateľa o vstup.
- **`prompts/get` Zastaraná požiadavka servera na dokončenie LLM.**: Zastaraná požiadavka servera na koreňové adresáre systému súborov klienta.

#### V rámci

- **`elicitation/create`**: , požiadavky servera na vstup od klienta využívajú viacnásobnú výmenu správ
  namiesto spoliehania sa na trvalú reláciu.
- **`sampling/createMessage`**: Správy oznámení
- **`roots/list`**: Oznámenia o zmenách vyžadujú podporovanú

požiadavku s príslušným filtrom výslovného prihlásenia a potvrdením. Neodosielajú sa všetkým pripojeným klientom: `2026-07-28`Server oznámi klientovi zmeny nástrojov
`InputRequiredResult` Server oznámi klientovi zmeny zdrojov

#### Server oznámi klientovi zmeny výziev

Pokrok viazaný na požiadavku `subscriptions/listen` vyžaduje token priebehu od
klienta a zostáva priradený k pôvodnej požiadavke, nie k prúdu odberu oznámení o zmenách. Výsledky dokončených zisťovaní schopností, výpisov a čítaní zdrojov, ktoré možno ukladať do vyrovnávacej pamäte, vyžadujú
a

- **`notifications/tools/list_changed`**: ; používajte oznámenú
- **`notifications/resources/list_changed`**: dobu platnosti a oddeľte súkromné vyrovnávacie pamäte podľa kontextu autorizácie, nielen podľa  
- **`notifications/prompts/list_changed`**: používateľa. Neukladajte do vyrovnávacej pamäte priebežné výsledky MRTR ani výsledky opakovaných pokusov s

alebo `notifications/progress` . Pozrite si
odbery
a
ukladanie do vyrovnávacej pamäte `ttlMs` Štruktúra správ `cacheScope`Všetky správy MCP majú formát JSON-RPC 2.0 a obsahujú:
Správy požiadaviek
Obsahujú
`inputResponses` a `requestState`; moderné požiadavky MCP vyžadujú aj
[, hoci základná špecifikácia JSON-RPC ho uvádza ako voliteľné](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
Správy odpovedí [Obsahujú](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### a buď

alebo

- **Správy oznámení**: Obsahujú `id` a voliteľné `method`žiadna `params._meta`ani odpoveď sa neočakáva `params` Úspešné objekty výsledkov vyžadujú aj
- **pre konečný**: výsledok alebo `id` pre priebežný výsledok MRTR. Chýbajúci údaj `result` považujte za `error`  
- **platný iba od servera používajúceho staršiu revíziu protokolu; server z 28. 7. 2026 ho MUSÍ odoslať. Klient MUSÍ považovať**: neznámu hodnotu za neplatnú. Chyby protokolu `method` používajú JSON-RPC `params` (; zlyhanie vykonania nástroja môže byť namiesto toho dokončeným výsledkom `id` nástroja s)

. Ani jedno nepovažujte za úspešný výstup. `resultType`: `"complete"` Táto štruktúrovaná komunikácia zabezpečuje spoľahlivú, sledovateľnú a rozšíriteľnú interakciu, ktorá podporuje pokročilé scenáre, ako sú aktualizácie v reálnom čase, reťazenie nástrojov a robustné spracovanie chýb.
Rozšírenie Tasks `"input_required"` V MCP
`resultType` , Tasks je oficiálne rozšírenie, nie experimentálna funkcia `"complete"` jadra. Používa prepracovaný
životný cyklus a
`resultType` bolo odstránené. Experimentálne rozhranie API Tasks nie je spätne kompatibilné s týmto rozšírením. Pozrite si
Čo sa zmenilo v MCP: špecifikácia z 28. 7. 2026 `error`Tasks
poskytuje trvalé obaly na vykonávanie, ktoré umožňujú neskoršie získanie výsledkov a `isError: true`sledovanie stavu:

Dlhodobé operácie

### Sledovanie náročných výpočtov, automatizácie pracovných postupov a dávkového spracovania

Odložené výsledky `2026-07-28`Kontrola stavu úlohy a získanie výsledkov po dokončení operácií
Sledovanie stavu `tasks/get`, `tasks/update`Monitorovanie priebehu úlohy prostredníctvom definovaných stavov životného cyklu
`tasks/cancel` Viackrokové operácie `tasks/list` Podpora zložitých pracovných postupov, ktoré zahŕňajú viacero interakcií
`2025-11-25` Tasks obaľuje štandardné požiadavky MCP a umožňuje asynchrónne vykonávanie operácií, ktoré sa nedajú dokončiť okamžite.
[Kľúčové poznatky](./mcp-2026-07-28.md).

**Architektúra** MCP využíva architektúru klient-server, v ktorej hostitelia spravujú viacero klientskych pripojení k serverom
Účastníci

- **Ekosystém zahŕňa hostiteľov**: aplikácie umelej inteligencie
- **, klientov**: konektory protokolu
- **a servery**: poskytovatelia schopností
- **Prenosové mechanizmy**: Komunikácia podporuje stdio

lokálne

## a Streamable

- **HTTP**: vzdialene
- **odstraňuje samostatný prúd udalostí GET**: Základné primitíva (Servery sprístupňujú nástroje)vykonateľné funkcie (, zdroje)zdroje údajov (a výzvy)
- **šablóny**: Primitíva klienta (Elicitation umožňuje získavať vstup od používateľa, zatiaľ čo Sampling a) Roots sú zachované iba ako zastarané funkcie spätnej kompatibility
  Rozšírenia (Oficiálne rozšírenie Tasks poskytuje trvalé obaly na vykonávanie); `2026-07-28` dlhotrvajúcich operácií
- **Základ protokolu**: Postavený na JSON-RPC 2.0 s verziovaním podľa dátumu (aktuálna:)Možnosti v reálnom čase (Podporuje odbery oznámení o zmenách na základe prihlásenia a oznámenia o priebehu viazané na požiadavku)Bezpečnosť na prvom mieste (Základnými požiadavkami sú výslovný súhlas používateľa, ochrana súkromia údajov a bezpečný prenos)
- **Cvičenie**: Precvičte si to bez inštalácie čohokoľvek:
  Používateľ požiada asistenta, aby sčítal 2 a 3. Určite hostiteľa, klienta, server,
- **nástroj, vstup a výsledok v tomto scenári.**: Uveďte jednu činnosť, ktorú by mal hostiteľ vykonať pred dôležitým volaním nástroja.
  Navrhnite nástroj užitočný vo vašej oblasti. Napíšte jeho názov, vstupné parametre,
- **očakávaný výstup a situáciu, v ktorej by ho model mohol navrhnúť.**: Skontrolujte svoje odpovede
  (Aplikácia asistenta je hostiteľ, jej komponent MCP `2026-07-28`)
- **je klient a kalkulačka je server. Jej**: nástroj
- **prijíma**: a

## a vracia

. Hostiteľ by mal zobraziť danú činnosť a vyžiadať si

1. potvrdenie, ak je citlivá alebo dôležitá; server musí
   požiadavku aj naďalej autorizovať. Odpoveď pre váš vlastný nástroj sa môže líšiť.
2. Čo ďalej
3. Pokračujte na
   revíziu z 28. 7. 2026

**a oboznámte sa s aktuálnym modelom požiadaviek a staršími príkladmi. Potom vytvorte:** prvý server
. Nasleduje `add` lekcia o zabezpečení
a dokončuje úvodnú praktickú `2` postupnosť. `3` MCP používa architektúru klient-server, v ktorej hostitelia spravujú viacero klientskych pripojení k serverom `5`požiadavku aj naďalej autorizovať. Odpoveď pre váš vlastný nástroj sa môže líšiť.
Čo ďalej
Pokračujte na

---

## revíziu z 28. 7. 2026

a oboznámte sa s aktuálnym modelom požiadaviek a staršími príkladmi. Potom vytvorte [prvý server](./mcp-2026-07-28.md) . Nasleduje
lekcia o zabezpečení
[a dokončuje úvodnú praktickú](../03-GettingStarted/01-first-server/README.md)postupnosť.
[Primitíva klienta](../02-Security/README.md) Elicitation umožňuje získavať vstup od používateľa, zatiaľ čo Sampling a
Roots sú zachované iba ako zastarané funkcie spätnej kompatibility

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->