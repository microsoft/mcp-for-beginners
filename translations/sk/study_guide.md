# Študijná príručka MCP pre začiatočníkov

Prejdite piatimi etapami od pochopenia MCP až po vytváranie, zabezpečenie a používanie
vlastnej integrácie. Začnite v súbore [main README](./README.md), využite nižšie uvedenú
mapu lekcií pri plánovaní štúdia a majte po ruke
[slovník](./00-Introduction/glossary.md) neznámych pojmov.

Táto lekcia vychádza zo [špecifikácie MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).
Špecifikácia a odkazy na začiatok učebných osnov boli overené
3. decembra 2026. Cieľová revízia lekcie nezaručuje, že ju podporuje každý
externý hostiteľ alebo služba; riaďte sa poznámkami o kompatibilite v danej lekcii.

## Vyberte si cestu

- **S MCP sa ešte len zoznamujete:** Začnite lekciou [Pochopenie](#stage-1-understand), potom absolvujte lekcie
  [Tvorba](#stage-2-build), [Zabezpečenie](#stage-3-secure)a
  [Použitie](#stage-4-apply) až potom si vyberte tému z časti [Pokračujte ďalej](#stage-5-go-further) .
- **Voliteľná zrýchlená cesta:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Odhadovaný čas: 180 – 345 minút (približne 3 – 6 hodín), bez času na nastavenie.** Táto cesta
  vynecháva lekcie z etapy Tvorba; vráťte sa k nim v [Etape 2](#stage-2-build) skôr, než
  sa spoľahnete na klientov LLM, integrácie hostiteľov alebo vzdialené prenosy.
- **Už ste vytvorili lokálny server:** Overte si splnenie míľnikov etáp Pochopenie a Tvorba,
  potom začnite etapou Zabezpečenie. Vyberte si jeden jazyk, nie všetky implementácie.
- **Skúmate možnosti bez prístupu ku cloudu:** Absolvujte etapu Pochopenie a lokálne cvičenia so
  serverom/a klientom v etape Tvorba. Cvičenia s poskytovateľmi modelov, poskytovateľmi
  identít a nasadením majú samostatné predpoklady; nezriaďujte služby
  len preto, aby ste si prečítali učebné osnovy.

## Skôr než začnete

Na absolvovanie etapy Pochopenie nepotrebujete skúsenosti s MCP ani cloudové konto. V etape Tvorba by ste mali vedieť
upraviť súbor a spustiť príkaz v termináli v jednom z podporovaných jazykov.
Použite [Začíname](./03-GettingStarted/README.md) na prípravu príslušného jazyka:
prostredia, správcu balíkov a editora. Súbor README každej ukážky obsahuje vlastné
závislosti a príkazy.

Hostiteľ [hostiteľ](./00-Introduction/glossary.md#host) spravuje prístup k modelu a povolenia;
jeho [klienti](./00-Introduction/glossary.md#client) komunikujú so
[servermi](./00-Introduction/glossary.md#server). Model môže navrhnúť
[volanie nástroja](./00-Introduction/glossary.md#tool) , ale nie je klientom MCP.
Najprv vyskúšajte lokálnu kalkulačku a až potom pripájajte skutočné údaje alebo nástroje, ktoré môžu zapisovať.

**Úrovne opisujú vstupné zručnosti:** Začiatočník znamená, že ste s MCP ešte nepracovali;
stredne pokročilý znamená, že viete vytvoriť a skontrolovať lokálny nástroj; pokročilý znamená, že ho
viete aj otestovať a vysvetliť hranice jeho autorizácie.

**Všetky časy sú orientačné odhady, nie namerané časy dokončenia.** Vyhraďte si
20 – 40 minút na čítanie o koncepte alebo prípadovej štúdii, 45 – 90 minút na bežnú
praktickú lekciu a 60 – 120 minút na pokročilú integráciu. Výnimky sú
uvedené nižšie. Časy nezahŕňajú inštaláciu prostredia, sťahovanie, zriaďovanie cloudových služieb
ani riešenie problémov. Navigačné indexy a riešenia v alternatívnych jazykoch
sa nezapočítavajú ako ďalšie časovo odhadované lekcie.

## Päťetapová študijná cesta

| Etapa | Cieľ | Kedy môžete pokračovať ďalej... |
| --- | --- | --- |
| [1. Pochopenie](#stage-1-understand) | Vysvetliť protokol a jeho hranice | Rozlíšiť hostiteľa, klienta, server, nástroj, zdroj a výzvu. |
| [2. Tvorba](#stage-2-build) | Spustiť a skontrolovať lokálny server a klienta | Vyvolať nástroj, skontrolovať jeho argumenty a výsledok a vysvetliť prenos. |
| [3. Zabezpečenie](#stage-3-secure) | Chrániť prístup pred zdieľaním integrácie | Rozlíšiť autentifikáciu od autorizácie a odmietnuť neoprávnenú operáciu. |
| [4. Použitie](#stage-4-apply) | Otestovať a použiť integráciu v reálnej situácii | Predviesť úspešný test, vysvetliť zlyhanie a odôvodniť bezpečnostné opatrenia pri nasadení. |
| [5. Pokračujte ďalej](#stage-5-go-further) | Vybrať si špecializáciu alebo prispieť | Absolvovať vybranú vetvu a zdokumentovať jej predpoklady a obmedzenia. |

Každá lekcia má nižšie uvedenú jednu **hlavnú etapu** . Číslovanie priečinkov je stabilné:
poradie štúdia jednoducho nezodpovedá poradiu adresárov. Podporné ukážky a riešenia
v súboroch README patria do rovnakej etapy ako nadradená lekcia. K referenciám a
slovníku sa môžete vrátiť v ktorejkoľvek etape.

## Etapa 1: Pochopenie

**Vstupná úroveň:** Žiadne skúsenosti s MCP. **Úroveň:** Začiatočník.
Čítajte v tomto poradí; slovník používajte ako pomôcku, nie ako učivo na memorovanie.

| Poradie | Lekcia | Odhadovaný čas |
| --- | --- | --- |
| 1 | [00 Úvod](./00-Introduction/README.md) | 20 – 40 min |
| 2 | [01 Základné pojmy](./01-CoreConcepts/README.md) | 20 – 40 min |
| 3 | [Špecifikácia z 28. 7. 2026](./01-CoreConcepts/mcp-2026-07-28.md) | 20 – 40 min |

**Kontrolný bod:** Opíšte, ako hostiteľ používa klienta na volanie servera, a uveďte
po jednom príklade [zdroja](./00-Introduction/glossary.md#resource),
[výzvy](./00-Introduction/glossary.md#prompt)a nástroja. Vysvetlite, prečo
opis nástroja neudeľuje povolenie na jeho vykonanie. Pokračujte etapou Tvorba.

## Etapa 2: Tvorba

**Vstupná úroveň:** Splnený kontrolný bod etapy Pochopenie a jedno nakonfigurované programovacie prostredie.
**Úroveň:** Začiatočník. Začnite
[nastavením prostredia](./03-GettingStarted/README.md), potom postupujte podľa základného poradia.
Klient LLM vyžaduje konfiguráciu poskytovateľa opísanú v danej lekcii;
neukladajte prihlasovacie údaje do zdrojových súborov.

| Poradie | Lekcia | Odhadovaný čas |
| --- | --- | --- |
| 1 | [03.01 Váš prvý server](./03-GettingStarted/01-first-server/README.md) | 45 – 90 min |
| 2 | [03.02 Klient](./03-GettingStarted/02-client/README.md) | 45 – 90 min |
| 3 | [03.03 Klient s LLM](./03-GettingStarted/03-llm-client/README.md) | 45 – 90 min |
| 4 | [03.04 Integrácia s VS Code](./03-GettingStarted/04-vscode/README.md) | 45 – 90 min |
| 5 | [03.05 Prenos stdio](./03-GettingStarted/05-stdio-server/README.md) | 45 – 90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45 – 90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30 – 45 min |
| Voliteľné | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45 – 90 min |
| Voliteľné | [03.12 Konfigurácia hostiteľov MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45 – 90 min |
| Voliteľné – vyžaduje cloud | [03.16 Čo je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, platené zdroje) | 30 – 45 min |

Pre lekciu 03.02 sú [úplné príklady klienta](./03-GettingStarted/02-client/complete_examples.md)
voliteľným podporným materiálom, nie ďalším časovo odhadovaným základným krokom.

Voliteľné lekcie predstavujú alternatívny nácvik práce s nástrojmi/hostiteľov, nie predpoklady
pre každú nasledujúcu lekciu. Riaďte sa uvedenými požiadavkami na editor a konto.
Ak nemáte konto u poskytovateľa modelov, najprv dokončite prácu s lokálnym serverom/a klientom
a prenosom a k cvičeniu s LLM sa vráťte neskôr.

V prípade Inspector použite opravené vydanie 2.18.0 a vyberte moderný protokol.
Ak vaša databáza balíkov túto verziu neobsahuje,
[príručka k Inspector](./03-GettingStarted/13-mcp-inspector/README.md) odkazuje na
alternatívu CLI zostavenú zo zdrojového kódu. Nenahrádzajte ju dotknutým vydaním 2.17.0.

**Kontrolný bod:** Zavolajte kalkulačku cez klienta, skontrolujte výsledok
a vysvetlite rozdiel medzi [stdio](./00-Introduction/glossary.md#stdio) a
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Ak chcete, vyskúšajte si už teraz lokálne kontroly z lekcie [03.08 Testovanie](./03-GettingStarted/08-testing/README.md)
; jej hlavnou etapou je Použitie. Nechajte príklady bez autentifikácie lokálne
a pred použitím citlivých údajov alebo zdieľaním servera pokračujte etapou Zabezpečenie.

## Etapa 3: Zabezpečenie

**Vstupná úroveň:** Splnený kontrolný bod etapy Tvorba. **Úroveň:** Stredne pokročilý pre praktickú prácu;
prehľad zabezpečenia je prístupný aj začiatočníkom. Podporné texty majú
vlastné úrovne uvedené nižšie.
Skôr než do aplikácie pridáte prihlasovacie údaje, prečítajte si prehľad.

| Poradie | Lekcia | Odhadovaný čas |
| --- | --- | --- |
| 1 | [02 Prehľad zabezpečenia](./02-Security/README.md) | 20 – 40 min |
| 2 | [03.11 Jednoduchá autentifikácia](./03-GettingStarted/11-simple-auth/README.md) | 60 – 120 min |
| 3 | [05 Autorizácia OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60 – 120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60 – 120 min |

Cvičenie s Entra vyžaduje konfiguráciu aplikácie/v nájomníkovi, ktorá je opísaná v súbore
README. Ak k nej nemáte prístup, prečítajte si návrh bez zriaďovania prostredia.
Základná autentifikácia alebo samostatná ukážka
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) nenahrádza
tok autorizácie HTTP v MCP.

Tieto podporné texty použite podľa potreby; všetky patria do etapy Zabezpečenie. Podnikové
kontrolné zoznamy sú voliteľnými referenciami, nie predpokladmi na vytvorenie prvého lokálneho servera.

| Čítanie alebo cvičenie | Úroveň | Odhadovaný čas |
| --- | --- | --- |
| [Osvedčené postupy zabezpečenia](./02-Security/mcp-security-best-practices.md) | Stredne pokročilý až pokročilý | 30 min |
| [Bezpečnostné opatrenia](./02-Security/mcp-security-controls.md) | Pokročilý | 40 min |
| [Stručná referencia osvedčených postupov](./02-Security/mcp-best-practices.md) | Stredne pokročilý | 30 min |
| [Základy Azure Content Safety](./02-Security/azure-content-safety.md) | Začiatočník až stredne pokročilý | 20 min |
| [Implementácia Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referenčný návrh) | Stredne pokročilý | 20 min |
| [Porovnanie CIMD a zastaraného DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Pokročilý | 60 – 120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) opisuje
metadáta klienta; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
je zastaraná alternatíva registrácie.

**Kontrolný bod:** Vysvetlite rozdiel medzi [autentifikáciou](./00-Introduction/glossary.md#authentication)
a [autorizáciou](./00-Introduction/glossary.md#authorization), určte, pre ktorú službu je určený prístupový token a predveďte odmietnutie
neoprávnenej požiadavky v lokálnom cvičení. Lekcie OAuth a Entra sú súčasťou tejto etapy,
hoci sú uložené v module 05. Vráťte sa k nim pred lekciou o
nasadení a pred každou integráciou v etape Pokračujte ďalej, ktorá závisí od identity.
Pred nasadením a integráciami závislými od identity si tieto lekcie zopakujte.

## Etapa 4: Použitie

**Vstupná úroveň:** Splnený kontrolný bod etapy Zabezpečenie. **Úroveň:** Stredne pokročilý.
Vráťte sa do modulu 03, kde sa venujete testovaniu a nasadeniu, a potom použite tieto zručnosti v
module 04, zopakujte si spoľahlivosť v module 08 a vyberte si prípadovú štúdiu z modulu 09.
Nasadenie vyžaduje predpoklady špecifické pre danú platformu, ktoré sú uvedené v príslušnej lekcii, a môže
byť spojené s poplatkami; návrh nasadenia nedokazuje, že je prostredie pripravené.

| Poradie | Lekcia | Odhadovaný čas |
| --- | --- | --- |
| 1 | [03.08 Testovanie](./03-GettingStarted/08-testing/README.md) | 45 – 90 min |
| 2 | [03.09 Nasadenie](./03-GettingStarted/09-deployment/README.md) | 60 – 120 min |
| 3 | [04 Praktická implementácia](./04-PracticalImplementation/README.md) | 60 – 120 min |
| 4 | [04 Stránkovanie](./04-PracticalImplementation/pagination/README.md) | 45 – 90 min |
| Voliteľné cvičenie | [04 Ukladanie do vyrovnávacej pamäte](./04-PracticalImplementation/caching/README.md) | 30 – 45 min |
| 5 | [08 Osvedčené postupy](./08-BestPractices/README.md) | 20 – 40 min |
| Voliteľné cvičenie | [08 Pomocné procesy na zvýšenie spoľahlivosti](./08-BestPractices/reliability-sidecars/README.md) | 60 – 120 min |
| Voliteľné cvičenie | [08 Návrh nástrojov](./08-BestPractices/tool-design/README.md) | 60 – 90 min |
| 6 | [09 Prehľad prípadových štúdií](./09-CaseStudy/README.md) | 20 – 40 min |

Prípadovú štúdiu si vyberte po základných cvičeniach. Nasledujúce možnosti sú alternatívy, nie
požiadavka na nasadenie každej uvedenej služby:

| Prípadová štúdia | Odhadovaný čas |
| --- | --- |
| [Cestovné kancelárie](./09-CaseStudy/travelagentsample.md) | 20 – 40 min |
| [Azure DevOps a YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20 – 40 min |
| [Vyhľadávanie v dokumentácii, študijné plány a integrácia s editorom](./09-CaseStudy/docs-mcp/README.md) | 45 – 90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20 – 40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20 – 40 min |
| [Sociálne publikovanie](./09-CaseStudy/publora-social-publishing.md) | 20 – 40 min |

**Kontrolný bod:** Spustite kontroly pre vybranú ukážku, vysvetlite jedno očakávané
zlyhanie a určte požiadavky na externé služby a povolenia.
Pred zdieľaním sa vráťte do časti Zabezpečenie a po zmenách konfigurácie zopakujte testovanie.
Pokračujte vetvou Ďalšie možnosti; nemusíte dokončiť každú vetvu.

## Fáza 5: Ďalšie možnosti

**Vstupná úroveň:** Použite kontrolný bod a splňte aj predpoklady uvedené nižšie pre danú vetvu.
Vyberte si témy, ktoré podporujú váš cieľ, namiesto čítania všetkých pokročilých lekcií
v poradí adresára. V [prehľade pokročilých tém](./05-AdvancedTopics/README.md)
a [prehľade ukážok](./05-AdvancedTopics/samples/README.md) nájdete prepojenia medzi lekciami a
ich implementáciami. OAuth a Entra zostávajú súčasťou časti Zabezpečenie.

### Rozšírte svoju implementáciu

**Úroveň:** Pokročilá. Začnite s otestovaným lokálnym serverom.
Témy využívajúce poskytovateľov vyžadujú prihlasovacie údaje a zdroje uvedené v každej
lekcii; priame generovanie poskytovateľom nie je zastaraná funkcia MCP Sampling.
Pri cvičení priameho generovania vyberte podporované nasadenie kompatibilné
s rozhraním Responses API a nastaveniami úsilia pri uvažovaní. Skontrolujte predpoklady
a náklady uvedené v lekcii; lokálne testy nevyžadujú cloudové konto.

| Lekcia | Ďalší predpoklad alebo zameranie | Odhadovaný čas |
| --- | --- | --- |
| [03.10 Pokročilé používanie servera](./03-GettingStarted/10-advanced/README.md) | Nástroje, zdroje a výzvy | 60 – 120 min |
| [03.14 Opýtajte sa používateľa alebo modelu (presunuté)](./03-GettingStarted/14-sampling/README.md) | Zachované pre staré záložky; odkazuje na 3.18 (opýtať sa používateľa) a 5.6 alebo 3.3 (opýtať sa modelu) | 5 min |
| [03.15 Aplikácie MCP](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibilný hostiteľ s podporou aplikácií | 60 – 120 min |
| [03.16 Čo je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (nepovinné – vyžaduje cloud) | Predplatné Azure a projekt Foundry s nástrojmi (platené zdroje) | 30 – 45 min |
| [03.17 Bezstavové požiadavky a explicitné rukoväte](./03-GettingStarted/17-stateless-core/README.md) | Lekcie o prvom serveri/a klientovi; Python, TypeScript alebo C# (porty pre Java a Rust pokrývajú iba základnú výmenu); bez závislosti od cloudu | 45 – 60 min |
| [03.18 Vstup používateľa pri viacerých kolách](./03-GettingStarted/18-multi-round-trip/README.md) | Bezstavové požiadavky; Python, TypeScript alebo C#; necitlivý lokálny vstup; režim URL v Pythone s klientom Java kompatibilným s režimom URL | 45 – 60 min |
| [03.19 Odbery a udalosti zmien](./03-GettingStarted/19-subscriptions/README.md) | Bezstavové požiadavky a laboratórium ukladania do vyrovnávacej pamäte; iba Python; bez závislosti od cloudu | 30 – 45 min |
| [03.20 Migrácia novembrového partnera a overenie použitého protokolu](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Bezstavové požiadavky; laboratórium v Pythone a migračné karty pre Python, TypeScript, C#, Java a Rust; bez závislosti od cloudu | 60 – 75 min |
| [05 Integrácia s Azure](./05-AdvancedTopics/mcp-integration/README.md) | Konfigurácia Azure pre živú prevádzku | 60 – 120 min |
| [05 Multimodalita](./05-AdvancedTopics/mcp-multi-modality/README.md) | Podpora modelov/poskytovateľa pre vybrané médiá | 60 – 120 min |
| [05 Dodatok o návrhu nasadenia OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (nepovinné) | [Lekcia o lokálnom OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) a [prípadové štúdie](./09-CaseStudy/README.md) | 60 – 120 min |
| [05 Explicitný kontext](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI zdrojov a autorizácia | 60 – 120 min |
| [05 Smerovanie](./05-AdvancedTopics/mcp-routing/README.md) | Spracovanie požiadaviek a schémy nástrojov | 60 – 120 min |
| [05 Priame volanie modelu](./05-AdvancedTopics/mcp-sampling/README.md) | Explicitná konfigurácia poskytovateľa modelu, limity nákladov a súhlas | 60 – 120 min |
| [05 Škálovanie](./05-AdvancedTopics/mcp-scaling/README.md) | Uplatnite poznatky o spoľahlivosti a nasadzovaní | 60 – 120 min |
| [05 Posilnenie zabezpečenia](./05-AdvancedTopics/mcp-security/README.md) | Najprv si zopakujte časť Zabezpečenie | 60 – 120 min |
| [05 Ukážka nástroja na vyhľadávanie na webe](./05-AdvancedTopics/web-search-mcp/README.md) | Prihlasovacie údaje SerpAPI na živé vyhľadávanie | 60 – 120 min |
| [05 Streamovanie v reálnom čase](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP a rušenie | 60 – 120 min |
| [05 Vyhľadávanie v reálnom čase](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Pracovný postup vyhľadávania a spracovanie výsledkov | 60 – 120 min |
| [05 Integrácia agentov Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfigurácia Foundry pre živú integráciu | 60 – 120 min |
| [05 Inžinierstvo kontextu](./05-AdvancedTopics/mcp-contextengineering/README.md) | Explicitný kontext a výsledky nástrojov | 60 – 120 min |
| [05 Vlastné prenosy](./05-AdvancedTopics/mcp-transport/README.md) | Štandardné prenosy a JSON-RPC | 60 – 120 min |
| [05 Funkcie protokolu](./05-AdvancedTopics/mcp-protocol-features/README.md) | Zisťovanie, metadáta a chyby | 60 – 120 min |
| [05 Adverzariálne uvažovanie viacerých agentov](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orchestrácia agentov a obmedzený prístup k nástrojom | 60 – 120 min |
| [05.18 Hosťovaný agent s Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (nepovinné – vyžaduje cloud) | Lekcia 03.16; predplatné Azure, projekt Foundry s nástrojmi a nasadený model (platené zdroje); iba Python alebo .NET | 60 – 90 min |
| [05.19 Rozšírenia beta: Skills, Server Cards a Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (voliteľná téma) | Funkcie protokolu; iba Python; lokálna testovacia pomôcka Events v režime poll | 45 – 60 min |
| [05.20 Rozšírenie Tasks: vráťte úlohu, nie prísľub](./05-AdvancedTopics/mcp-tasks/README.md) | Funkcie protokolu; Python alebo C#; lokálne úložisko úloh | 60 – 75 min |
| [05.21 Zásady brány: autorizujte požiadavku, ktorú brána skutočne prepošle](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Bezstavové požiadavky a základy OAuth; Python alebo TypeScript; lokálny vydavateľ; voliteľné zásady APIM sa neuplatňujú | 75 – 90 min |
| [05.22 Podnikové overovanie: kto vydal tento token a pre koho?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Základy OAuth a [lekcia o zabezpečení](./02-Security/README.md); Python alebo TypeScript; iba lokálni vydavatelia, bez nájomníka Entra alebo Okta | 60 – 90 min |

### Učte sa od komunity

**Úroveň:** Stredne pokročilá. Prineste konkrétnu otázku alebo malú zmenu na prediskutovanie.
Prečítajte si najprv časť 06 a potom 07; príručku k serverom používajte ako referenciu, nie ako odporúčanie
každej uvedenej integrácie.

| Lekcia | Odhadovaný čas |
| --- | --- |
| [06 Príspevky komunity](./06-CommunityContributions/README.md) | 20 – 40 min |
| [06 Objavenie neznamená dôveru](./06-CommunityContributions/discover-vs-trust/README.md) | 45 – 60 min |
| [07 Poučenia z raného prijatia](./07-LessonsfromEarlyAdoption/README.md) | 20 – 40 min |
| [07 Príručka Microsoftu k serverom MCP](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20 – 40 min |

### Vytvorte kompletný pracovný postup

**Úroveň:** Stredne pokročilá. Postupujte podľa
[predpokladov modulu 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
pre Python, Git, editor a vybrané cvičenia s prehliadačom/a modelom.
Tieto laboratórne cvičenia absolvujte v uvedenom poradí:

| Laboratórne cvičenie | Odhadovaný čas |
| --- | --- |
| [10.1 Preskúmajte modely a agentov](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45 – 90 min |
| [10.2 Pripojte agenta prehliadača](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45 – 90 min |
| [10.3 Vytvorte server počasia](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45 – 90 min |
| [10.4 Automatizujte pracovný postup vývoja](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45 – 90 min |

### Pridajte načítavanie údajov z databázy

**Úroveň:** Pokročilá. Použite
[prehľad laboratórnych cvičení o databázach a RAG](./11-MCPServerHandsOnLabs/README.md)
na výber offline cvičení alebo nakonfigurovaného PostgreSQL/v Azure.
Naučte sa [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
a [vkladania](./00-Introduction/glossary.md#embedding) ako koncepty aplikácií,
nie ako ďalšie primitíva MCP. Postupujte podľa laboratórnych cvičení v uvedenom poradí; spoločne vytvárajú jednu aplikáciu.

| Laboratórne cvičenie | Odhadovaný čas |
| --- | --- |
| [11.00 Úvod](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45 – 90 min |
| [11.01 Architektúra](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45 – 90 min |
| [11.02 Zabezpečenie](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45 – 90 min |
| [11.03 Nastavenie](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45 – 90 min |
| [11.04 Databáza](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45 – 90 min |
| [11.05 Server MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45 – 90 min |
| [11.06 Nástroje](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45 – 90 min |
| [11.07 Sémantické vyhľadávanie](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45 – 90 min |
| [11.08 Testovanie](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45 – 90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45 – 90 min |
| [11.10 Nasadenie](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45 – 90 min |
| [11.10 Voliteľné: dve skutočné repliky](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45 – 60 min |
| [11.11 Monitorovanie](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45 – 90 min |
| [11.12 Osvedčené postupy](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45 – 90 min |

### Preskúmajte iného hostiteľa

**Úroveň:** Stredne pokročilá. Použite
[prehľad nástrojov](./12-tooling/README.md) a pred pripojením servera skontrolujte podporovanú revíziu protokolu
a model povolení hostiteľa.

| Lekcia | Odhadovaný čas |
| --- | --- |
| [12.01 MCP v aplikácii GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45 – 90 min |

**Kontrolný bod:** Vysvetlite, čo prináša vybraná vetva, zopakujte jej lokálne
cvičenie, ak je k dispozícii, a rozlišujte medzi lokálnymi testovacími pomôckami a živým správaním poskytovateľa.
Vráťte sa k testovaniu a zabezpečeniu vždy, keď zmeníte prenosy,
poverenia, prístup k údajom alebo vedľajšie účinky.

## Pokračujte v učení

Na definície použite [slovník pojmov](./00-Introduction/glossary.md) , na
[oficiálnu dokumentáciu MCP](https://modelcontextprotocol.io/) s pokynmi k protokolu
a na [organizáciu MCP na GitHube](https://github.com/modelcontextprotocol)
s vývojom súprav SDK a špecifikácie.

Ak chcete prispieť drobným vylepšením, postupujte podľa pokynov v časti
[Príspevky komunity](./06-CommunityContributions/README.md).
Učebné osnovy obsahujú ukážky pre jednotlivé jazyky, ilustrácie zdrojového kódu a
automaticky generované preklady; pri úprave zdrojového kódu vychádzajte z anglickej lekcie a jej ukážkového
súboru README.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->