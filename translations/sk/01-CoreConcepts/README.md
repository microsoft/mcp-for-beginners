# Základné pojmy MCP: hostitelia, klienti a servery

**Predchádzajúca:** [Úvod do MCP](../00-Introduction/README.md) ·
**Nasledujúca:** [Revízia z 2026-07-28](./mcp-2026-07-28.md)

Táto lekcia sa vzťahuje na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Základné pojmy MCP](../../../translated_images/sk/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Kliknutím na obrázok vyššie si môžete pozrieť voliteľné video k lekcii. Môže zobrazovať
staršiu revíziu protokolu; aktuálny model požiadaviek nájdete v tejto lekcii.

Protokol [Protokol Model Context (MCP)](https://github.com/modelcontextprotocol)
poskytuje štandardný spôsob, akým sa aplikácie pripájajú k externým nástrojom a
údajom. Veľký jazykový model (LLM) môže navrhnúť použitie nástroja, ale
aplikácia rozhodne, či požiadavku odošle a aké údaje poskytne.

**Predpokladané znalosti:** Prečítajte si [úvod](../00-Introduction/README.md). Na
koncepčné cvičenie nepotrebujete programovacie prostredie, účet ani predchádzajúce skúsenosti s MCP.
konceptuálne cvičenie.

**Odhadovaný čas:** 20–40 minút bez času na inštaláciu a sťahovanie. Prečítajte si
architektúru, primitíva servera, tok informácií a hlavné poznatky, potom
vypracujte cvičenie. Podrobnosti o protokole a kód v konkrétnych jazykoch sú
voliteľné referenčné materiály; vráťte sa k nim po prvej lekcii o serveroch.

## Pojmy, ktoré treba poznať

- **Protokol:** dohodnuté pravidlá výmeny správ.
- **Hostiteľ:** aplikácia, ktorú používate. Jej **klient** posiela správy MCP
  **serveru**, programu, ktorý poskytuje možnosti.
- **Transport:** spôsob, akým sa prenášajú správy. Štandardný vstup/a výstup (stdio) spája
  lokálne procesy; Streamable HTTP prenáša správy cez HTTP.
- **JSON-RPC:** formát požiadaviek a odpovedí zapísaných vo formáte JSON. Objekt
  **schéma** opisuje štruktúru a obmedzenia údajov, napríklad vstupov nástrojov.
- **Schopnosť:** podporovaná funkcia. **Zisťovanie** umožňuje klientovi zistiť, čo
  server podporuje; **URI** je identifikátor zdroja.
- **Požiadavka s viacerými spiatočnými cestami (MRTR):** požiadavka, pri ktorej server vráti výsledok, ktorý
  vyžaduje vstup, a klient môže požiadavku zopakovať s požadovaným vstupom.

## Kľúčové ciele učenia

Na konci tejto lekcie budete vedieť:

- Porozumieť architektúre MCP klient-server.
- Rozpoznať úlohy a zodpovednosti hostiteľov, klientov a serverov.
- Analyzovať kľúčové funkcie, vďaka ktorým je MCP flexibilnou integračnou vrstvou.
- Zistiť, ako prebieha tok informácií v ekosystéme MCP.
- Opísať bezpečnú požiadavku na nástroj a overiť si porozumenie na príklade.

## Architektúra MCP: podrobnejší pohľad

Ekosystém MCP je založený na modeli klient-server. Táto modulárna štruktúra umožňuje aplikáciám umelej inteligencie efektívne pracovať s nástrojmi, databázami, rozhraniami API a kontextovými zdrojmi. Rozoberme si túto architektúru na jej základné súčasti.

Základom MCP je architektúra klient-server, v ktorej sa hostiteľská aplikácia môže pripojiť k viacerým serverom:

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

- **Hostitelia MCP**: Programy, ako sú VSCode, Claude Desktop, IDE alebo nástroje umelej inteligencie, ktoré chcú prostredníctvom MCP pristupovať k údajom
- **Klienti MCP**: Komponenty protokolu, ktoré udržiavajú jeden logický vzťah
  so serverom; požiadavky MCP `2026-07-28` nezávisia od jedného trvalého
  spojenia ani relácie
- **Servery MCP**: Nenáročné programy, z ktorých každý poskytuje konkrétne možnosti prostredníctvom štandardizovaného protokolu Model Context
- **Lokálne zdroje údajov**: Súbory, databázy a služby vo vašom počítači, ku ktorým môžu servery MCP bezpečne pristupovať
- **Vzdialené služby**: Externé systémy dostupné cez internet, ku ktorým sa servery MCP môžu pripájať prostredníctvom rozhraní API.

Špecifikácia MCP je vyvíjajúci sa štandard s verziami označenými dátumom
(vo formáte RRRR-MM-DD). Aktuálna stabilná verzia protokolu je **2026-07-28**
(overené 3. decembra 2026). Pozrite si
[špecifikáciu protokolu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Aktuálne vydanie:** MCP `2026-07-28` robí protokol bezstavovým na
> transportnej vrstve odstránením `initialize` potriasania rúk a identifikátorov relácií na úrovni protokolu. Formalizuje tiež rámec Extensions a označuje Roots, Sampling a Logging za zastarané v prospech novších vzorov. Pozrite si
> vysvetlenie a pokyny na migráciu. Nižšie uvedené voliteľné príklady kódu
> majú za cieľ
> [Čo sa zmenilo v MCP: špecifikácia 2026-07-28](./mcp-2026-07-28.md)
> kde nájdete vysvetlenie a pokyny na migráciu. Nižšie uvedené voliteľné príklady kódu
> sú určené pre `2026-07-28`; v lekcii o vydaní je uvedené ich historické porovnanie.

### 1. Hostitelia

V protokole Model Context ((MCP)), **sú hostitelia** aplikácie umelej inteligencie, ktoré slúžia ako hlavné rozhranie, prostredníctvom ktorého používatelia pracujú s protokolom. Hostitelia koordinujú viacero serverov MCP prostredníctvom vyhradených klientov, pričom pre každý server existuje jeden logický vzťah klienta. Medzi príklady hostiteľov patria:

- **Aplikácie umelej inteligencie**: Claude Desktop, Visual Studio Code, Claude Code
- **Vývojové prostredia**: IDE a editory kódu s integráciou MCP  
- **Vlastné aplikácie**: Špecializovaní agenti a nástroje umelej inteligencie

**Hostitelia** sú aplikácie, ktoré koordinujú interakcie s modelmi umelej inteligencie. Ich úlohy:

- **Orchestrujú modely umelej inteligencie**: Spúšťajú LLM alebo s nimi interagujú, aby vytvárali odpovede a koordinovali pracovné postupy umelej inteligencie
- **Spravujú vzťahy s klientmi**: Vytvárajú a spravujú jedného klienta MCP pre každý
  server, ktorý hostiteľ používa
- **Ovládajú používateľské rozhranie**: Riadenie priebehu konverzácie, interakcií s používateľom a zobrazovania odpovedí  
- **Vynucujú bezpečnostné pravidlá**: Riadenie oprávnení, bezpečnostných obmedzení a overovania totožnosti
- **Získavajú súhlas používateľa**: Správa schválenia používateľa na zdieľanie údajov a vykonávanie nástrojov

### 2. Klienti

**Klienti** sú komponenty protokolu, ktoré hostiteľ vytvára pre konkrétne servery MCP
. Ide o logický vzťah jedna k jednej, nie požiadavku na
trvalé sieťové pripojenie. V MCP `2026-07-28`, každá požiadavka je
samostatná a môže ju spracovať ľubovoľná inštancia servera.

**Klienti** sú komponenty konektorov v hostiteľskej aplikácii. Ich úlohy:

- **Komunikácia protokolu**: Odosielanie požiadaviek JSON-RPC 2.0, napríklad `tools/call`, `resources/read`, a `prompts/get`; správa používateľa v chate sama osebe nie je požiadavkou MCP
- **Zisťovanie schopností**: Používajú `server/discover` na zistenie podporovaných možností servera
  vo forme verzií protokolu, schopností a rozšírení
- **Vykonávanie nástrojov**: Odosielanie volaní nástrojov schválených hostiteľom a vracanie ich výsledkov hostiteľovi
- **Aktualizácie v reálnom čase**: Prihlásenie k podporovaným oznámeniam o zmenách `subscriptions/listen`
- **Spracovanie odpovedí**: Dekódovanie výsledkov protokolu; hostiteľ rozhoduje, čo sa dostane k modelu a používateľskému rozhraniu

### 3. Servery

**Servery** sú programy, ktoré poskytujú klientom MCP kontext, nástroje a schopnosti. Môžu bežať lokálne (na tom istom počítači ako hostiteľ) alebo vzdialene (na externých platformách), pričom zodpovedajú za spracovanie požiadaviek klientov a poskytovanie štruktúrovaných odpovedí. Servery poskytujú konkrétne funkcie prostredníctvom štandardizovaného protokolu Model Context.

**Servery** sú služby, ktoré poskytujú kontext a schopnosti. Ich úlohy:

- **Registrácia funkcií**: Registrácia a sprístupnenie dostupných primitív (zdrojov, výziev a nástrojov) klientom
- **Spracovanie požiadaviek**: Prijímanie a vykonávanie volaní nástrojov, požiadaviek na zdroje a požiadaviek na výzvy od klientov
- **Poskytovanie kontextu**: Poskytovanie kontextových informácií a údajov na zlepšenie odpovedí modelu
- **Správa stavu**: Udržiavanie stavu aplikácie pomocou explicitných identifikátorov odovzdávaných
  v požiadavkách, keď je to potrebné; MCP `2026-07-28` nemá relácie na úrovni protokolu
- **Oznámenia v reálnom čase**: Odosielanie oznámení o zmenách iba klientom, ktorí sa prihlásili prostredníctvom `subscriptions/listen`; priebeh súvisiaci s požiadavkou zostáva v rámci toku odpovede pôvodnej požiadavky

Servery môže vytvárať ktokoľvek, aby rozšíril možnosti modelov o špecializované funkcie; podporujú lokálne aj vzdialené nasadenie.

### 4. Primitíva servera

Servery v protokole Model Context ((MCP)) poskytujú tri základné **primitíva** ktoré predstavujú základné stavebné prvky bohatých interakcií medzi klientmi, hostiteľmi a jazykovými modelmi. Tieto primitíva určujú typy kontextových informácií a akcií dostupných prostredníctvom protokolu.

Servery MCP môžu poskytovať ľubovoľnú kombináciu nasledujúcich troch základných primitív:

#### Zdroje

**Zdroje** sú zdroje údajov, ktoré aplikáciám umelej inteligencie poskytujú kontextové informácie. Predstavujú statický alebo dynamický obsah, ktorý môže zlepšiť porozumenie modelu a jeho rozhodovanie:

- **Kontextové údaje**: Štruktúrované informácie a kontext určené na spracovanie modelom umelej inteligencie
- **Znalostné bázy**: Úložiská dokumentov, články, príručky a výskumné práce
- **Lokálne zdroje údajov**: Súbory, databázy a informácie o lokálnom systéme  
- **Externé údaje**: Odpovede rozhraní API, webové služby a údaje zo vzdialených systémov
- **Dynamický obsah**: Údaje v reálnom čase, ktoré sa aktualizujú podľa vonkajších podmienok

Zdroje sa identifikujú pomocou URI a možno ich vyhľadávať prostredníctvom `resources/list` a získavať prostredníctvom `resources/read` metód:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Tieto URI sú ilustračné identifikátory, nie požiadavky na prístup k daným systémom.
Zdroje s parametrami sa oznamujú prostredníctvom `resources/templates/list`.
Hostiteľ vyberie, ktorý obsah zdroja zahrnie do kontextu modelu.

#### Výzvy

**Výzvy** sú opakovane použiteľné šablóny, ktoré pomáhajú štruktúrovať interakcie s jazykovými modelmi. Poskytujú štandardizované vzory interakcie a šablónové pracovné postupy:

- **Interakcie založené na šablónach**: Vopred štruktúrované správy a úvodné podnety do konverzácie
- **Šablóny pracovných postupov**: Štandardizované postupnosti pre bežné úlohy a interakcie
- **Príklady učenia s niekoľkými ukážkami**: Šablóny založené na príkladoch, ktoré slúžia na zadávanie pokynov modelu
- **Pokyny vybrané hostiteľom**: Šablóny, ktoré hostiteľ môže zahrnúť do kontextu modelu; nejde o spôsob, akým by server mohol prepísať systémové pokyny hostiteľa
- **Dynamické šablóny**: Výzvy s parametrami, ktoré sa prispôsobujú konkrétnym kontextom

Výzvy podporujú nahrádzanie premenných a možno ich vyhľadávať prostredníctvom `prompts/list` a získavať pomocou `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Ide o ilustračný text šablóny, nie o správu MCP prenášanú po drôte ani o povinnú
syntaktickú konvenciu na vkladanie hodnôt. Nahrádzanie argumentov implementuje server; používateľ
zvyčajne vyberá výzvu prostredníctvom hostiteľa.

#### Nástroje

**Nástroje** sú spustiteľné funkcie, ktoré môže model navrhnúť použiť. Hostiteľ uplatňuje pravidlá a overuje súhlas; potom jeho klient MCP odošle volanie serveru. Nástroje predstavujú „slovesá“ ekosystému MCP:

- **Spustiteľné funkcie**: Samostatné operácie, ktoré môžu modely vyvolať s konkrétnymi parametrami
- **Integrácia s externými systémami**: Volania rozhraní API, databázové dotazy, operácie so súbormi, výpočty
- **Jedinečná identita**: Každý nástroj má odlišný názov, opis a schému parametrov
- **Štruktúrovaný vstup/a výstup**: Nástroje prijímajú overené parametre a vracajú štruktúrované odpovede s určenými typmi
- **Možnosti vykonávania akcií**: Umožňujú modelom vykonávať akcie v reálnom svete a získavať aktuálne údaje

Nástroje sa definujú pomocou JSON Schema na overovanie parametrov a vyhľadávajú sa prostredníctvom `tools/list` a vykonávajú sa pomocou `tools/call`. Nástroje môžu obsahovať aj **ikony** ako dodatočné metadáta na lepšie zobrazenie v používateľskom rozhraní.

**Anotácie nástrojov**: Nástroje podporujú anotácie správania (napr. `readOnlyHint`, `destructiveHint`) ktoré opisujú zamýšľané správanie. Ide o nedôveryhodné náznaky, nie o udelenie oprávnenia ani dôkaz bezpečnosti.

Táto koncepčná definícia nástroja predstavuje údaje protokolu, nie volanie na registráciu v SDK:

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

Server overuje argumenty a uplatňuje predvolené hodnoty pre vynechané argumenty vo svojej
implementácii; anotácia JSON Schema `default` hodnoty nedopĺňa.
Pri prispôsobovaní nástrojov MCP pre poskytovateľa modelu zachovajte celú
`inputSchema`schému vrátane `$defs`, odkazov a kľúčových slov na skladanie. Ne
rekonštruujte ju iba z `properties` a `required`. Ak poskytovateľ
nepodporuje niektorú funkciu schémy, oznámte toto obmedzenie namiesto toho, aby ste obmedzenia potichu vynechali. Zachovajte overovanie na strane servera, aj keď údaje overuje aj hostiteľ.
Zachovajte overovanie na strane servera aj v prípade, že údaje overuje aj hostiteľ.
Pozrite si záverečné [pravidlá pre schému nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitíva klienta

V protokole Model Context ((MCP)), **môžu klienti** poskytovať primitíva, ktoré serverom umožňujú žiadať od hostiteľskej aplikácie ďalšie možnosti. Tieto primitíva na strane klienta umožňujú vytvárať bohatšie a interaktívnejšie implementácie serverov, ktoré môžu využívať schopnosti modelov umelej inteligencie a interakcie s používateľom.

### Sampling

> **V MCP označené ako zastarané `2026-07-28`:** Sampling je naďalej dostupný z dôvodu
> kompatibility, no nové implementácie by sa mali priamo integrovať s rozhraním API
> poskytovateľa LLM. Môže byť odstránené v prvej revízii špecifikácie, ktorá bude
> vydaná 28. júla 2027 alebo neskôr. Pozrite si
> [Čo sa zmenilo v MCP: špecifikácia 2026-07-28](./mcp-2026-07-28.md).

**Sampling** umožňuje serverom žiadať od aplikácie umelej inteligencie klienta o dokončenie textu jazykovým modelom. Toto primitívum umožňuje serverom využívať schopnosti LLM bez toho, aby do nich museli zabudovať vlastné závislosti od modelov:

- **Prístup nezávislý od modelu**: Servery môžu žiadať dokončenie textu bez zahrnutia súprav SDK pre LLM alebo správy prístupu k modelom
- **Umelá inteligencia v rámci požiadavky**: Server môže požiadať o dokončenie textu počas spracovania podporovanej požiadavky klienta, podľa pravidiel hostiteľa
- **Rekurzívne interakcie s LLM**: Podpora zložitých scenárov, v ktorých servery potrebujú pomoc umelej inteligencie pri spracovaní
- **Dynamické generovanie obsahu**: Umožňuje serverom vytvárať kontextové odpovede pomocou modelu hostiteľa
- **Podpora volania nástrojov**: Servery môžu zahrnúť `tools` a `toolChoice` parametre, ktoré umožnia modelu klienta vyvolávať nástroje počas vzorkovania

V tejto revízii sa pri kompatibilnom vzorkovaní vkladá `sampling/createMessage` do
požiadavky `InputRequiredResult`; nejde o nezávislé RPC zo servera ku klientovi.

### Roots

> **V MCP označené ako zastarané `2026-07-28`:** Roots sú naďalej dostupné z dôvodu
> kompatibility, no nové implementácie by mali odovzdávať adresáre alebo súbory prostredníctvom
> parametre nástrojov, URI zdrojov ani konfigurácia servera. Korene možno
> odstrániť v prvej revízii špecifikácie vydanej 28. júla 2027 alebo neskôr. Pozrite si
> časť
> [Čo sa zmenilo v MCP: špecifikácia z 28. 7. 2026](./mcp-2026-07-28.md).

**Korene** poskytujú štandardizovaný spôsob, ako môžu klienti identifikovať umiestnenia súborového systému
relevantné pre servery:

- **Pomôcky pre súborový systém**: Identifikujú adresáre a súbory relevantné pre požiadavku
- **Oddelené oprávnenie**: Neudeľujú prístup ani nevynucujú bezpečnostnú hranicu
- **Možnosť pre jednotlivé požiadavky**: Klienti deklarujú podporu Roots v metadátach požiadavky
- **Identifikácia pomocou URI**: Korene používajú `file://` URI na identifikáciu prístupných adresárov a súborov

V MCP `2026-07-28`, server požaduje `roots/list` prostredníctvom
`InputRequiredResult` počas spracovania podporovanej požiadavky klienta. Klient
vráti korene pri opätovnom odoslaní pôvodnej požiadavky.

### Vyžiadanie informácií

**Vyžiadanie informácií** umožňuje serverom žiadať od používateľov ďalšie informácie alebo potvrdenie prostredníctvom rozhrania klienta:

- **Požiadavky na vstup od používateľa**: Servery môžu v prípade potreby požiadať o ďalšie informácie na vykonanie nástroja
- **Dialógové okná na potvrdenie**: Požiadanie o schválenie citlivých alebo závažných operácií používateľom
- **Interaktívne pracovné postupy**: Umožnenie serverom vytvárať podrobné interakcie s používateľmi krok za krokom
- **Dynamické zhromažďovanie parametrov**: Zhromažďovanie chýbajúcich alebo voliteľných parametrov počas vykonávania nástroja

Vyžiadanie informácií používa metódu `elicitation/create` v rámci
`InputRequiredResult` na zhromažďovanie vstupu od používateľa prostredníctvom rozhrania klienta.
Hostiteľ musí deklarovať príslušnú schopnosť vyžiadania informácií. Môže požiadavku odmietnuť
alebo zrušiť a server nesmie predpokladať, že sa požiadavka zopakuje. Formulárové vyžiadanie informácií
nesmie zhromažďovať heslá, tokeny ani iné citlivé poverenia.

**Vyžiadanie informácií v režime URL**: Servery môžu požiadať o interakciu na webe mimo pásma.
Hostiteľ zobrazí cieľ používateľovi na kontrolu; dokončenie tejto interakcie
samo osebe nepredstavuje oprávnenie vykonať nesúvisiacu akciu nástroja. V tejto
revízii sa klient dozvie výsledok opätovným odoslaním pôvodnej požiadavky, nie
prostredníctvom `notifications/elicitation/complete`.

### Zaznamenávanie

> **V MCP je zastarané `2026-07-28`:** Zaznamenávanie je naďalej dostupné z dôvodu
> kompatibility, ale nové implementácie by mali používať `stderr` so stdio a
> OpenTelemetry na štruktúrované monitorovanie. Zaznamenávanie možno odstrániť
> v prvej revízii špecifikácie vydanej 28. júla 2027 alebo neskôr. Pozrite si
> [časť Čo sa zmenilo v MCP: špecifikácia z 28. 7. 2026](./mcp-2026-07-28.md).

**Zaznamenávanie** umožňuje serverom odosielať klientom štruktúrované záznamy na ladenie, monitorovanie a prehľad o prevádzke:

- **Podpora ladenia**: Umožnenie serverom poskytovať podrobné záznamy vykonávania na riešenie problémov
- **Prevádzkové monitorovanie**: Odosielanie aktualizácií stavu a metrík výkonu klientom
- **Hlásenie chýb**: Poskytovanie podrobného kontextu chýb a diagnostických informácií
- **Auditné záznamy**: Vytváranie úplných záznamov o operáciách a rozhodnutiach servera

Zaznamenávanie kvôli kompatibilite vyžaduje `io.modelcontextprotocol/logLevel` v
požiadavke, ktorá ho vyvolala `_meta`; bez toho server nesmie emitovať
`notifications/message`. `logging/setLevel` bolo odstránené. Nikdy nezapisujte diagnostické
záznamy do stdout servera stdio, ktorý je vyhradený pre správy protokolu.

## Tok informácií v MCP

Protokol Model Context (MCP) definuje štruktúrovaný tok informácií medzi hostiteľmi, klientmi, servermi a modelmi. Pochopenie tohto toku pomáha objasniť, ako sa spracúvajú požiadavky používateľov a ako sa do odpovedí modelu začleňujú externé nástroje a údaje.

- **Hostiteľ vytvorí klienta**
  Hostiteľ vytvorí protokolového klienta pre server pomocou stdio alebo Streamable HTTP, čo sú dva štandardné prenosové mechanizmy. Vlastné prenosové mechanizmy vyžadujú výslovnú dohodu; WebSocket nie je štandardným prenosovým mechanizmom MCP.

- **Zisťovanie verzie a schopností**
  Klient môže zavolať `server/discover` a zistiť podporované verzie a schopnosti servera. Každá požiadavka obsahuje svoju verziu a schopnosti klienta v `_meta`; inicializačné nadviazanie spojenia nevytvára reláciu.

- **Požiadavka používateľa**  
  Používateľ komunikuje s hostiteľom (napríklad zadá výzvu alebo príkaz). Hostiteľ koordinuje konverzáciu s modelom; klient MCP nenahrádza hostiteľa ani nezavolá model v jeho mene.

- **Použitie zdroja alebo nástroja**  
  - Klient môže od servera vyžiadať ďalší kontext alebo zdroje (napríklad súbory, záznamy v databáze alebo články znalostnej bázy) na obohatenie porozumenia modelu.
  - Ak model navrhne nástroj (napríklad na získanie údajov alebo vykonanie výpočtu), hostiteľ pred odoslaním názvu a argumentov serveru klientom skontroluje oprávnenia a prípadné požadované schválenie.

- **Vykonanie na serveri**  
  Server prijme požiadavku na zdroj alebo nástroj, vykoná potrebné operácie (napríklad spustí funkciu, vyhľadá údaje v databáze alebo načíta súbor)a vráti výsledky klientovi v štruktúrovanom formáte.

- **Vygenerovanie odpovede**  
  Klient vráti výsledok protokolu hostiteľovi. Hostiteľ považuje obsah servera za nedôveryhodné údaje a rozhoduje, čo zahrnie do interakcie s modelom.

- **Zobrazenie výsledku**  
  Hostiteľ zobrazí používateľovi odpoveď modelu a relevantné výsledky nástrojov alebo zdrojov. MCP neštandardizuje API poskytovateľa modelu ani používateľské rozhranie hostiteľa.

Tento tok umožňuje MCP podporovať pokročilé, interaktívne aplikácie umelej inteligencie citlivé na kontext tým, že plynulo prepája modely s externými nástrojmi a zdrojmi údajov.

## Architektúra a vrstvy protokolu

MCP pozostáva z dvoch odlišných architektonických vrstiev, ktoré spoločne poskytujú úplný komunikačný rámec:

### Dátová vrstva

Vrstva **údajov** implementuje základný protokol MCP pomocou **JSON-RPC 2.0** ako základu. Táto vrstva definuje štruktúru správ, sémantiku a vzory interakcie:

#### Základné komponenty

- **Protokol JSON-RPC 2.0**: Celá komunikácia používa štandardizovaný formát správ JSON-RPC 2.0 pre volania metód, odpovede a oznámenia
- **Verziovanie a zisťovanie**: Deklaruje verziu protokolu a schopnosti klienta v každej požiadavke; `server/discover` sprístupňuje podporu servera
- **Primitíva servera**: Umožňuje serverom poskytovať základné funkcie prostredníctvom nástrojov, zdrojov a výziev
- **Vstup od klienta**: Používa MRTR na vyžiadanie informácií od používateľa (žiadosť o ďalšie údaje); Sampling a Roots zostávajú zastaranými funkciami kvôli kompatibilite
- **Oznámenia**: Oddeľuje odbery zmien, ku ktorým sa treba prihlásiť, od priebehu súvisiaceho s požiadavkami

#### Kľúčové funkcie

- **Dohodnutie verzie protokolu**: Používa verziovanie založené na dátumoch (YYYY-MM-DD) na zaistenie kompatibility
- **Zisťovanie schopností**: Klienti môžu zisťovať schopnosti servera a deklarovať svoje vlastné v každej požiadavke
- **Výslovný stav aplikácie**: Stav sa sprístupňuje prostredníctvom bežných argumentov, napríklad identifikátora košíka vytvoreného serverom, nie prostredníctvom skrytých protokolových relácií; identifikátor nikdy nenahrádza oprávnenie

### Transportná vrstva

Vrstva **prenosu** spravuje komunikačné kanály, rámcovanie správ a overovanie totožnosti medzi účastníkmi MCP:

#### Podporované prenosové mechanizmy

1. **Prenos STDIO**:
   - Používa správy JSON-RPC oddelené znakmi nového riadka na štandardnom vstupe/a výstupe na priamu komunikáciu medzi procesmi
   - Vhodný pre lokálne procesy na tom istom počítači bez HTTP poslucháča
   - Bežne sa používa pri implementáciách lokálnych serverov MCP

2. **Prenos Streamable HTTP**:
   - Používa HTTP POST pre správy od klienta na server  
   - Vráti buď JSON, alebo rozsahom požiadavky obmedzené udalosti odosielané serverom (SSE) ako odpoveď, teda tok udalostí cez HTTP; klienti HTTP musia podporovať oba typy
   - Umožňuje komunikáciu so vzdialeným serverom cez siete
   - Pre chránené vzdialené servery používa špecifikáciu autorizácie MCP založenú na OAuth
   - Nemá samostatný tok udalostí GET; zmeny, na odber ktorých sa klient prihlásil, používajú tok odpovede `subscriptions/listen` POST

#### Abstrakcia prenosu

Transportná vrstva abstrahuje detaily komunikácie od dátovej vrstvy a umožňuje používať rovnaký formát správ JSON-RPC 2.0 vo všetkých prenosových mechanizmoch. Táto abstrakcia umožňuje aplikáciám plynulo prepínať medzi lokálnymi a vzdialenými servermi.

### Bezpečnostné aspekty

Implementácie MCP musia dodržiavať niekoľko zásadných bezpečnostných princípov, aby zaistili bezpečné a dôveryhodné interakcie pri všetkých operáciách protokolu:

- **Súhlas a kontrola používateľa**: Používatelia musia výslovne súhlasiť s prístupom k údajom alebo vykonávaním operácií. Mali by mať jasnú kontrolu nad tým, ktoré údaje sa zdieľajú a ktoré akcie sú povolené, pričom im v tom majú pomáhať intuitívne používateľské rozhrania na kontrolu a schvaľovanie činností.

- **Ochrana súkromia údajov**: Údaje používateľa by sa mali sprístupňovať len s jeho výslovným súhlasom a musia byť chránené vhodnými prístupovými kontrolami. Implementácie MCP musia chrániť pred neoprávneným prenosom údajov a zabezpečiť zachovanie súkromia počas všetkých interakcií.

- **Bezpečnosť nástrojov**: Zviditeľnite dostupné nástroje a ich volania, ponechajte používateľom možnosť ich odmietnuť a pri citlivých alebo závažných operáciách vyžadujte potvrdenie. MCP nevyžaduje samostatné dialógové okno na potvrdenie každého volania. Autorizácia na strane servera zostáva povinná aj vtedy, keď hostiteľ volanie schválil.

Ide o povinnosti pri implementácii, nie o záruky, ktoré sa poskytujú iba
používaním MCP. Pri HTTP overujte `Origin`, naviažte lokálne vývojové poslucháče na
spätnú slučku a overujte totožnosť chránených požiadaviek. Pozrite si
[požiadavky na zabezpečenie prenosu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Príklady kódu: kľúčové komponenty

Tieto úplné servery stdio sprístupňujú `add` nástroj. Aritmetika zabezpečuje, že príklad je
deterministický: nevyžaduje API na počasie, poverenia ani účet u poskytovateľa modelu.
Každá súprava SDK spracúva rámcovanie, zisťovanie, metadáta jednotlivých požiadaviek a obálky výsledkov.
Použite klienta nakonfigurovaného pre MCP `2026-07-28`, nie klienta určeného iba pre `initialize`.
Ide o referenčné implementácie, nie o predpoklady na vykonanie koncepčného
cvičenia. Ak chcete podrobný návod na nastavenie, spustite
[lekciu o prvom serveri](../03-GettingStarted/01-first-server/README.md) ;
obsahuje prostredie a pracovný postup testovania.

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
namiesto `dotnet run` , aby výstup zostavenia nemohol poškodiť stdout.
Atribúty opisujú nástroj; všeobecný hostiteľ .NET ho zaregistruje a riadi
vypnutie serverového procesu. Táto abstrakcia hostiteľa .NET nie je hostiteľom AI
opísaným vyššie v lekcii.
Výslovná verzia protokolu odmieta zastaranú inicializáciu.

Zdroje: [Rýchly štart SDK C# verzie 2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
a [voľba verzie protokolu](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderné funkcie servera

Java SDK oddeľuje moderný protokol do
`io.modelcontextprotocol.modern`. Funkcia nástroja poskytuje operáciu zoznamu
aj vyhľadávanie podľa názvu; prenosový mechanizmus obsluhuje protokol bez inicializačného
nadviazania spojenia.

Vytvorte pomocou JDK 25 a Maven prázdny adresár projektu a vložte doň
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

Vytvorte adresáre `src/main/java` v projekte a potom uložte tento súbor ako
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

Zostavte triedu a skopírujte jej závislosti potrebné za behu:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Nakonfigurujte klienta tak, aby spúšťal `java` s argumentmi `-cp`,
`target/classes;target/dependency/*`a `AddServer`, pričom ako pracovný adresár použije adresár
projektu. V systémoch Linux a macOS použite ako oddeľovač cesty ku classpath `:` namiesto
`;` . Funkcia overuje argumenty pred spustením obslužnej funkcie. Proces udržiavajte spustený pomocou
až do zatvorenia stdin. `start().block()` kým sa stdin nezatvorí.

Ak chcete použiť projekt Java založený na frameworku a pokyny na zostavenie, použite
[riešenie Java pre prvý server](../03-GettingStarted/01-first-server/solution/java/README.md).
Zdroje: [príklad moderného servera stdio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
a [overená funkcia nástroja](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: typové anotácie a dekorátory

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

Nakonfigurujte klienta tak, aby spustil interpret Pythonu z virtuálneho prostredia
s absolútnou cestou `server.py` . Typové anotácie vytvoria schému argumentov;
dekorátor zaregistruje funkciu. Tento server podporuje moderné požiadavky;
SDK podporuje aj zastaraných klientov, preto pri kontrole tejto lekcie výslovne nakonfigurujte klienta pre
`2026-07-28` .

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
`serveStdio` vyberá moderný režim obsluhy; priame pripojenie servera k
`StdioServerTransport` je v tomto SDK zastaraný spôsob, aj keď je nakonfigurovaná
. `legacy: "reject"` zabraňuje neúmyselnému návratu k zastaranému spôsobu.

Zdroje: [príklady registrácie v TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
a [moderný vstupný bod stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Vyskúšajte rovnakú operáciu v rôznych jazykoch

Ak ste už nakonfigurovali moderného klienta, pošlite `server/discover`, potom `tools/list`a zavolajte `add`
s `{"a": 2, "b": 3}`. Výsledok by mal predstavovať `5`. SDK môžu
primitívny výsledok obaľovať odlišne, preto skontrolujte `content` a ak je prítomné, aj
`structuredContent` namiesto predpokladu, že každé SDK vráti rovnaký text.
Pošlite aj nečíselný argument a overte, že vyvolá chybu namiesto
úspešného súčtu. Skontrolujte podporované verzie pri zisťovaní a skutočné
metadáta požiadavky: samotný bežiaci proces nedokazuje, aký protokol používa.

Všetky štyri uvedené servery používajú stdio a čakajú na vstup od klienta;
ich spustenie v bežnom termináli nevypíše odpoveď v chate. Štandardný výstup vyhraďte výlučne
pre správy MCP a na diagnostiku používajte štandardný chybový výstup. Ak klient nedokáže spustiť
server, skontrolujte spustiteľný súbor a absolútnu cestu k skriptu alebo DLL, pracovný
adresár a verziu nainštalovaného SDK. Ak zlyhá zisťovanie, skontrolujte, či
klient používa `2026-07-28` namiesto staršieho inicializačného handshake.
Skontrolujte štandardný chybový výstup servera namiesto predpokladu, že bežiaci proces
odpovedá. Návod na vytvorenie klienta nájdete v
[lekcii o klientovi](../03-GettingStarted/02-client/README.md).

## Bezpečnosť a autorizácia

MCP obsahuje niekoľko vstavaných konceptov a mechanizmov na riadenie bezpečnosti a autorizácie v rámci celého protokolu:

1. **Riadenie povolení nástrojov**:  
  Klienti môžu určiť, ktoré nástroje môže model použiť pri každej požiadavke alebo pracovnom postupe.
  Tým sa znižuje riziko neúmyselného sprístupnenia nástrojov modelu, nejde však o riadenie prístupu
  na strane servera. Server musí nezávisle autorizovať volajúceho pri každej požiadavke.

2. **Autentifikácia**:  
  Chránené vzdialené servery sa riadia špecifikáciou autorizácie MCP OAuth.
  Overujte bearer tokeny vzhľadom na zamýšľaný zdroj a rozlišujte
  autentifikáciu (kto volá) od autorizácie (čo smie robiť).

3. **Validácia**:  
  Každý nástroj definuje očakávané typy a obmedzenia a server musí pred vykonaním
  overiť argumenty. Samotná validácia schémy nezabráni útokom typu injection:
  v implementácii používajte parametrizované databázové dotazy, bezpečné API na spúšťanie podprocesov a explicitné
  obmedzenia ciest.

4. **Obmedzenie frekvencie**:  
  Na prevenciu zneužitia a zabezpečenie spravodlivého využívania zdrojov môžu servery MCP
  obmedzovať frekvenciu volaní nástrojov a prístupu k zdrojom. Limity možno
  uplatniť na používateľa, poverenie, operáciu alebo globálne.

Kombináciou týchto mechanizmov poskytuje MCP bezpečný základ na integráciu jazykových modelov s externými nástrojmi a zdrojmi údajov a zároveň umožňuje používateľom a vývojárom podrobne riadiť prístup a používanie.

## Správy protokolu a priebeh komunikácie

Komunikácia MCP používa štruktúrované správy **JSON-RPC 2.0** na jasnú a spoľahlivú interakciu medzi hostiteľmi, klientmi a servermi. Protokol definuje konkrétne vzory správ pre rôzne typy operácií:

### Základné typy správ

#### Metadáta požiadaviek a zisťovanie

- **Metadáta jednotlivých požiadaviek**: Každá požiadavka `2026-07-28` je samostatná.
  Verzia protokolu a schopnosti klienta v `_meta` sú povinné. Identita
  klienta (`clientInfo`) má úroveň SHOULD: príklady v tomto kurze ju posielajú ako
  konvenciu a prijímajú aj požiadavky bez nej. Všetky tri údaje sú tvrdenia
  klienta o sebe, nie autentifikácia; nikdy na ich základe neautorizujte
  požiadavku. Krok `identity-is-optional` v
  [zázname komunikácie 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  to overuje.
- **`server/discover` požiadavka**: Získava podporované verzie protokolu, identitu servera,
  jeho schopnosti a rozšírenia, keď ich klient potrebuje.
- **Hlavičky Streamable HTTP**: Požiadavky HTTP obsahujú `MCP-Protocol-Version` a
  `Mcp-Method`; `tools/call`, `resources/read`, a `prompts/get` obsahujú aj
  `Mcp-Name`, ktoré zodpovedá `name` alebo zdroju `uri`v tele. Hlavička protokolu
  sa musí zhodovať s metadátami verzie v tele.

Handshake `initialize`/`notifications/initialized` a ID relácií na úrovni protokolu patria
do starších revízií protokolu a nie sú súčasťou MCP `2026-07-28`.

#### Správy na zisťovanie

- **`tools/list` požiadavka**: Zisťuje dostupné nástroje servera
- **`resources/list` požiadavka**: Vypisuje dostupné zdroje (zdroje údajov)
- **`prompts/list` požiadavka**: Získava dostupné šablóny promptov

#### Správy na vykonávanie

- **`tools/call` požiadavka**: Vykonáva konkrétny nástroj so zadanými parametrami
- **`resources/read` požiadavka**: Získava obsah z konkrétneho zdroja
- **`prompts/get` požiadavka**: Získava šablónu promptu s voliteľnými parametrami

#### Požiadavky na vstup na strane klienta

- **`elicitation/create`**: Server žiada používateľský vstup cez klientske
  rozhranie počas spracovania požiadavky klienta.
- **`sampling/createMessage`**: Zastaraná požiadavka servera na generovanie odpovede LLM.
- **`roots/list`**: Zastaraná požiadavka servera na koreňové adresáre súborového systému klienta.

V rámci `2026-07-28`používajú požiadavky na vstup od servera ku klientovi viacnásobný vzor
`InputRequiredResult` namiesto spoliehania sa na trvalú reláciu.

#### Notifikačné správy

Notifikácie o zmenách vyžadujú podporovanú požiadavku `subscriptions/listen` s
príslušným filtrom na prihlásenie a potvrdením. Nerozosielajú sa
všetkým pripojeným klientom:

- **`notifications/tools/list_changed`**: Server upozorňuje klienta na zmeny nástrojov
- **`notifications/resources/list_changed`**: Server upozorňuje klienta na zmeny zdrojov  
- **`notifications/prompts/list_changed`**: Server upozorňuje klienta na zmeny promptov

Viazanie na požiadavku pri `notifications/progress` vyžaduje token priebehu od
klienta a zostáva spojené s pôvodnou požiadavkou, nie s
prúdom odberu zmien. Dokončené výsledky zisťovania, výpisov a
čítania zdrojov, ktoré možno ukladať do vyrovnávacej pamäte, vyžadujú `ttlMs` a `cacheScope`; používajte oznámenú
dobu platnosti a súkromné vyrovnávacie pamäte oddeľujte podľa autorizačného kontextu, nielen podľa
používateľa. Neukladajte do vyrovnávacej pamäte priebežné výsledky MRTR ani výsledky opakovaných pokusov obsahujúcich
`inputResponses` alebo `requestState`. Pozrite si
[odbery](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
a [ukladanie do vyrovnávacej pamäte](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Štruktúra správ

Všetky správy MCP majú formát JSON-RPC 2.0 a obsahujú:

- **Správy s požiadavkami**: Obsahujú `id` a `method`; moderné požiadavky MCP vyžadujú aj `params._meta`, hoci základný JSON-RPC označuje `params` za voliteľné
- **Správy s odpoveďami**: Obsahujú `id` a buď `result` alebo `error`  
- **Notifikačné správy**: Obsahujú `method` a voliteľne `params` (bez `id` a bez očakávanej odpovede)

Objekty úspešných výsledkov vyžadujú aj `resultType`: `"complete"` pre konečný
výsledok alebo `"input_required"` pre priebežný výsledok MRTR. Chýbajúce
`resultType` považujte za `"complete"` iba pri serveri používajúcom staršiu revíziu
protokolu; server verzie 2026-07-28 ho MUSÍ posielať. Klient MUSÍ považovať
`resultType` hodnotu, ktorú nepozná, za neplatnú. Chyby protokolu
používajú JSON-RPC `error`; zlyhanie vykonania nástroja však môže byť dokončeným
výsledkom nástroja s `isError: true`. Ani jedno nepovažujte za úspešný výstup.

Táto štruktúrovaná komunikácia zabezpečuje spoľahlivé, sledovateľné a rozšíriteľné interakcie podporujúce pokročilé scenáre, ako sú aktualizácie v reálnom čase, reťazenie nástrojov a robustné spracovanie chýb.

### Rozšírenie Tasks

V MCP `2026-07-28`je Tasks oficiálnym rozšírením, nie experimentálnou
základnou funkciou. Používa prepracovaný životný cyklus `tasks/get`, `tasks/update`a
`tasks/cancel` ; `tasks/list` bolo odstránené. Experimentálne
`2025-11-25` Tasks API nie je spätne kompatibilné s týmto rozšírením. Pozrite si
[Čo sa zmenilo v MCP: špecifikácia 2026-07-28](./mcp-2026-07-28.md).

**Tasks** poskytujú trvalé obaly vykonávania na neskoršie získanie výsledkov a
sledovanie stavu:

- **Dlhodobé operácie**: Sledovanie výpočtovo náročných úloh, automatizácie pracovných postupov a dávkového spracovania
- **Odložené výsledky**: Priebežné zisťovanie stavu úlohy a získanie výsledkov po dokončení operácií
- **Sledovanie stavu**: Monitorovanie priebehu úlohy prostredníctvom definovaných stavov životného cyklu
- **Viackrokové operácie**: Podpora komplexných pracovných postupov zahŕňajúcich viacero interakcií

Tasks obaľujú štandardné požiadavky MCP a umožňujú asynchrónne vykonávanie operácií, ktoré nemožno dokončiť okamžite.

## Hlavné poznatky

- **Architektúra**: MCP používa architektúru klient-server, v ktorej hostitelia spravujú viacero klientskych pripojení k serverom
- **Účastníci**: Ekosystém zahŕňa hostiteľov (aplikácie umelej inteligencie), klientov (protokolové konektory)a servery (poskytovatelia funkcií)
- **Prenosové mechanizmy**: Komunikácia podporuje stdio (lokálne) a Streamable
  HTTP (vzdialene); `2026-07-28` odstraňuje samostatný prúd udalostí GET
- **Základné primitívy**: Servery sprístupňujú nástroje (spustiteľné funkcie), zdroje (zdroje údajov)a prompty (šablóny)
- **Klientske primitívy**: Elicitation podporuje vstup od používateľa, zatiaľ čo Sampling a
  Roots sú zachované iba ako zastarané funkcie na zabezpečenie kompatibility
- **Rozšírenia**: Oficiálne rozšírenie Tasks poskytuje trvalé obaly vykonávania
  pre dlhodobé operácie
- **Základ protokolu**: Postavený na JSON-RPC 2.0 s verziami podľa dátumu
  (aktuálna: `2026-07-28`)
- **Funkcie v reálnom čase**: Podporuje voliteľné odbery zmien a notifikácie o priebehu viazané na požiadavku
- **Bezpečnosť na prvom mieste**: Explicitný súhlas používateľa, ochrana súkromia údajov a bezpečný prenos sú základné požiadavky

## Cvičenie

Precvičte si látku bez inštalácie:

1. Používateľ požiada asistenta o sčítanie čísel 2 a 3. Určte hostiteľa, klienta, server,
   nástroj, vstup a výsledok v tomto scenári.
2. Pomenujte jeden krok, ktorý by mal hostiteľ vykonať pred volaním nástroja s významnými dôsledkami.
3. Navrhnite nástroj užitočný vo vašej oblasti. Napíšte jeho názov, vstupné parametre,
   očakávaný výstup a situáciu, v ktorej by ho model mohol navrhnúť.

**Skontrolujte svoju prácu:** Aplikácia asistenta je hostiteľ, jej komponent MCP
je klient a program kalkulačky je server. Jeho nástroj `add` prijíma
hodnoty `2` a `3` a vracia `5`. Hostiteľ by mal zobraziť zamýšľanú akciu a požiadať
o potvrdenie, ak je citlivá alebo má významné dôsledky; server musí
požiadavku aj tak autorizovať. Odpoveď pri vašom vlastnom nástroji sa bude líšiť.

---

## Čo ďalej

Pokračujte na [revíziu 2026-07-28](./mcp-2026-07-28.md) a oboznámte sa
s aktuálnym modelom požiadaviek a rozpoznávaním starších príkladov. Potom vytvorte
[prvý server](../03-GettingStarted/01-first-server/README.md).
[Lekcia o bezpečnosti](../02-Security/README.md) nasleduje po úvodnej sérii
praktických cvičení.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->