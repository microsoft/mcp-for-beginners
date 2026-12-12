# Študijná príručka MCP pre začiatočníkov

Prejdite piatimi etapami od pochopenia MCP až po vytváranie, zabezpečenie a používanie
vlastnej integrácie. Začnite v [hlavnom súbore README](./README.md), na plánovanie štúdia použite
nižšie uvedenú mapu lekcií a neznáme pojmy si vyhľadajte v
[glosári](./00-Introduction/glossary.md) .

Táto lekcia vychádza zo [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Špecifikácia a odkazované vstupné body učebných materiálov boli skontrolované
3. decembra 2026. Cieľová revízia lekcie nezaručuje, že ju podporuje každý
externý hostiteľ alebo služba; riaďte sa poznámkami o kompatibilite v danej lekcii.

## Vyberte si svoju cestu

- **S MCP sa ešte len zoznamujete:** Začnite lekciou [Pochopenie](#stage-1-understand), potom absolvujte lekcie
  [Tvorba](#stage-2-build), [Zabezpečenie](#stage-3-secure)a
  [Použitie](#stage-4-apply) až potom si vyberte tému [Pokračovať ďalej](#stage-5-go-further) .
- **Voliteľná zrýchlená cesta:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Odhadovaný čas 180 – 345 minút (približne 3 – 6 hodín), bez času na nastavenie.** Táto cesta
  vynecháva lekcie Tvorba; vráťte sa k nim v [Etape 2](#stage-2-build) skôr než sa
  spoľahnete na klientov LLM, integrácie hostiteľov alebo vzdialené prenosy.
- **Lokálny server ste už vytvorili:** Skontrolujte míľniky Pochopenie a Tvorba,
  potom začnite etapou Zabezpečenie. Vyberte si jeden jazyk, nie všetky implementácie.
- **Skúmanie bez prístupu ku cloudu:** Postupujte podľa časti Pochopenie a miestnych cvičení so
  serverom/a klientom v časti Tvorba. Cvičenia s poskytovateľmi modelov, poskytovateľmi identít a
  nasadením majú samostatné predpoklady; nezriaďujte služby
  len preto, aby ste si prečítali učebné materiály.

## Skôr než začnete

Na časť Pochopenie nepotrebujete skúsenosti s MCP ani cloudový účet. Na časť Tvorba sa vyžaduje, aby ste vedeli
upravovať súbor a spúšťať príkazy v termináli v jednom podporovanom jazyku.
Na prípravu prostredia pre daný jazyk použite [Začíname](./03-GettingStarted/README.md) a pripravte si jeho
behové prostredie, správcu balíkov a editor. Každý vzorový súbor README obsahuje vlastné
závislosti a príkazy.

Hostiteľ [hostiteľ](./00-Introduction/glossary.md#host) spravuje prístup k modelu a povolenia;
jeho [klienti](./00-Introduction/glossary.md#client) komunikujú so
[servermi](./00-Introduction/glossary.md#server). Model môže navrhnúť
[volanie nástroja](./00-Introduction/glossary.md#tool) , ale nie je klientom MCP.
Najprv vyskúšajte lokálnu kalkulačku a až potom pripájajte skutočné údaje alebo nástroje umožňujúce zápis.

**Úrovne opisujú vstupné znalosti:** Začiatočník znamená, že ste s MCP predtým nepracovali;
stredne pokročilý znamená, že viete vytvoriť a skontrolovať lokálny nástroj; pokročilý znamená, že ho viete aj otestovať a vysvetliť jeho hranice autorizácie.
a zároveň ho viete otestovať a vysvetliť hranice jeho autorizácie.

**Všetky časy sú orientačné odhady, nie namerané časy dokončenia.** Počítajte s
20 – 40 minútami na čítanie konceptu alebo prípadovej štúdie, 45 – 90 minútami na bežnú
praktickú lekciu a 60 – 120 minútami na pokročilú integráciu. Výnimky sú
uvedené nižšie. Časy nezahŕňajú inštaláciu runtime, sťahovanie, zriaďovanie cloudových služieb
ani riešenie problémov. Navigačné indexy a alternatívne riešenia v iných jazykoch
nie sú ďalšie časovo odhadované lekcie.

## Päťetapová vzdelávacia cesta

| Etapa | Cieľ | Kedy môžete pokračovať ďalej... |
| --- | --- | --- |
| [1. Pochopenie](#stage-1-understand) | Vysvetliť protokol a jeho hranice | Rozlíšiť hostiteľa, klienta, server, nástroj, zdroj a výzvu. |
| [2. Tvorba](#stage-2-build) | Spustiť a skontrolovať lokálny server a klienta | Vyvolať nástroj, skontrolovať jeho argumenty a výsledok a vysvetliť prenos. |
| [3. Zabezpečenie](#stage-3-secure) | Chrániť prístup pred zdieľaním integrácie | Rozlíšiť autentifikáciu od autorizácie a odmietnuť neautorizovanú operáciu. |
| [4. Použitie](#stage-4-apply) | Otestovať a použiť integráciu v reálnej situácii | Predviesť úspešný test, vysvetliť zlyhanie a zdôvodniť bezpečnostné opatrenia pri nasadení. |
| [5. Pokračovať ďalej](#stage-5-go-further) | Vybrať si špecializáciu alebo prispieť | Dokončiť vybranú vetvu a zdokumentovať jej predpoklady a obmedzenia. |

Každá lekcia má nižšie uvedenú jednu **domovskú etapu** . Čísla priečinkov zostávajú stabilné:
poradie učenia sa nezhoduje jednoducho s poradím priečinkov. Podporné súbory README so vzorkami a riešeniami
patria do rovnakej etapy ako nadradená lekcia. K referenciám a
glosáru sa môžete vrátiť v ktorejkoľvek etape.

## Etapa 1: Pochopenie

**Vstupné znalosti:** Bez skúseností s MCP. **Úroveň:** Začiatočník.
Čítajte v tomto poradí; glosár používajte ako pomôcku, nie ako učivo na memorovanie.

| Poradie | Lekcia | Odhadovaný čas |
| --- | --- | --- |
| 1 | [00 Úvod](./00-Introduction/README.md) | 20 – 40 min |
| 2 | [01 Základné pojmy](./01-CoreConcepts/README.md) | 20 – 40 min |
| 3 | [Špecifikácia 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20 – 40 min |

**Kontrolný bod:** Opíšte, ako hostiteľ používa klienta na volanie servera, a uveďte
po jednom príklade [zdroja](./00-Introduction/glossary.md#resource),
[výzvy](./00-Introduction/glossary.md#prompt), ako aj nástroja. Vysvetlite, prečo
opis nástroja neudeľuje povolenie na jeho spustenie. Pokračujte časťou Tvorba.

## Etapa 2: Tvorba

**Vstupné znalosti:** Splnený kontrolný bod Pochopenie a jedno nakonfigurované programovacie prostredie.
**Úroveň:** Začiatočník. Začnite
[nastavením prostredia](./03-GettingStarted/README.md)a potom postupujte podľa základného poradia.
Klient LLM vyžaduje konfiguráciu poskytovateľa opísanú v danej lekcii;
nevkladajte prihlasovacie údaje do zdrojových súborov.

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
voliteľný podporný materiál, nie ďalší časovo odhadovaný základný krok.

Voliteľné lekcie predstavujú alternatívne precvičenie nástrojov/hostiteľa, nie predpoklady
pre každú nasledujúcu lekciu. Dodržiavajte uvedené požiadavky na editor a účet.
Ak nemáte účet u poskytovateľa modelu, najprv dokončite prácu s lokálnym serverom/a klientom
a prenosmi a k cvičeniu s LLM sa vráťte neskôr.

V prípade Inspectora použite opravené vydanie 2.18.0 a vyberte moderný protokol.
Ak vaša databáza balíkov túto verziu neobsahuje,
[príručka Inspectora](./03-GettingStarted/13-mcp-inspector/README.md) obsahuje odkaz na
alternatívu CLI zostavenú zo zdrojového kódu. Nenahrádzajte ju dotknutým vydaním 2.17.0.

**Kontrolný bod:** Prostredníctvom klienta zavolajte kalkulačku, skontrolujte výsledok
a vysvetlite rozdiel medzi [stdio](./00-Introduction/glossary.md#stdio) a
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Ak chcete, precvičte si teraz lokálne kontroly z lekcie [03.08 Testovanie](./03-GettingStarted/08-testing/README.md)
; jej domovskou etapou je Použitie. Príklady bez autentifikácie používajte iba lokálne
a pred prácou s citlivými údajmi alebo zdieľaním servera pokračujte časťou Zabezpečenie.

## Etapa 3: Zabezpečenie

**Vstupné znalosti:** Splnený kontrolný bod Tvorba. **Úroveň:** Stredne pokročilá pri praktických úlohách;
prehľad zabezpečenia je prístupný aj začiatočníkom. Podporné čítanie má
vlastné úrovne uvedené nižšie.
Skôr než do aplikácie pridáte prihlasovacie údaje, prečítajte si prehľad.

| Poradie | Lekcia | Odhadovaný čas |
| --- | --- | --- |
| 1 | [02 Prehľad zabezpečenia](./02-Security/README.md) | 20 – 40 min |
| 2 | [03.11 Jednoduchá autentifikácia](./03-GettingStarted/11-simple-auth/README.md) | 60 – 120 min |
| 3 | [05 Autorizácia OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60 – 120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60 – 120 min |

Cvičenie s Entra vyžaduje konfiguráciu aplikácie/v tenantovi opísanú v súbore
README. Ak nemáte potrebný prístup, prečítajte si návrh bez zriaďovania prostredia.
Základná autentifikácia ani samostatná ukážka
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) nenahrádza
tok autorizácie HTTP v MCP.

Podľa potreby si prečítajte tieto podporné materiály; všetky patria do etapy Zabezpečenie. Podnikové
kontrolné zoznamy sú voliteľné referencie, nie predpoklady na vytvorenie prvého lokálneho servera.

| Čítanie alebo cvičenie | Úroveň | Odhadovaný čas |
| --- | --- | --- |
| [Najlepšie postupy zabezpečenia](./02-Security/mcp-security-best-practices.md) | Stredne pokročilí až pokročilí | 30 min |
| [Bezpečnostné opatrenia](./02-Security/mcp-security-controls.md) | Pokročilí | 40 min |
| [Stručná príručka osvedčených postupov](./02-Security/mcp-best-practices.md) | Stredne pokročilí | 30 min |
| [Základy Azure Content Safety](./02-Security/azure-content-safety.md) | Začiatočníci až stredne pokročilí | 20 min |
| [Implementácia Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referenčný návrh) | Stredne pokročilí | 20 min |
| [Porovnanie CIMD a zastaraného DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Pokročilí | 60 – 120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) opisuje
metadáta klienta; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
je zastaraná alternatíva registrácie.

**Kontrolný bod:** Vysvetlite rozdiel medzi [autentifikáciou](./00-Introduction/glossary.md#authentication)
a [autorizáciou](./00-Introduction/glossary.md#authorization), určite
pre ktorú službu je určený prístupový token a predveďte zamietnutie
neautorizovanej požiadavky v lokálnom cvičení. Lekcie OAuth a Entra sú tu,
hoci sú uložené v module 05. Vráťte sa k nim pred lekciou o
nasadzovaní a pred každou integráciou v časti Pokračovať ďalej, ktorá závisí od identity.

## Etapa 4: Použitie

**Vstupné znalosti:** Splnený kontrolný bod Zabezpečenie. **Úroveň:** Stredne pokročilí.
Vráťte sa do modulu 03, kde nájdete testovanie a nasadzovanie, a potom použite tieto zručnosti v
module 04, v module 08 si preštudujte spoľahlivosť a v module 09 si vyberte prípadovú štúdiu.
Nasadenie vyžaduje predpoklady špecifické pre danú platformu uvedené v príslušnej lekcii a môže
byť spoplatnené; návrh nasadenia nedokazuje, že je prostredie pripravené.

| Poradie | Lekcia | Odhadovaný čas |
| --- | --- | --- |
| 1 | [03.08 Testovanie](./03-GettingStarted/08-testing/README.md) | 45 – 90 min |
| 2 | [03.09 Nasadenie](./03-GettingStarted/09-deployment/README.md) | 60 – 120 min |
| 3 | [04 Praktická implementácia](./04-PracticalImplementation/README.md) | 60 – 120 min |
| 4 | [04 Stránkovanie](./04-PracticalImplementation/pagination/README.md) | 45 – 90 min |
| Voliteľné cvičenie | [04 Ukladanie do vyrovnávacej pamäte](./04-PracticalImplementation/caching/README.md) | 30 – 45 min |
| 5 | [08 Osvedčené postupy](./08-BestPractices/README.md) | 20 – 40 min |
| Voliteľné cvičenie | [08 Bočné kontajnery na zvýšenie spoľahlivosti](./08-BestPractices/reliability-sidecars/README.md) | 60 – 120 min |
| Voliteľné cvičenie | [08 Návrh nástrojov](./08-BestPractices/tool-design/README.md) | 60 – 90 min |
| 6 | [09 Prehľad prípadových štúdií](./09-CaseStudy/README.md) | 20 – 40 min |

Prípadovú štúdiu si vyberte po základných cvičeniach. Ide o alternatívy, nie
o požiadavku nasadiť každú uvedenú službu:

| Prípadová štúdia | Odhadovaný čas |
| --- | --- |
| [Cestovné agentúry](./09-CaseStudy/travelagentsample.md) | 20 – 40 min |
| [Azure DevOps a YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20 – 40 min |
| [Získavanie dokumentácie, študijné plány a integrácia s editorom](./09-CaseStudy/docs-mcp/README.md) | 45 – 90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20 – 40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20 – 40 min |
| [Publikovanie na sociálnych sieťach](./09-CaseStudy/publora-social-publishing.md) | 20 – 40 min |

**Kontrolný bod:** Spustite kontroly pre vybranú ukážku, vysvetlite jedno očakávané
zlyhanie a určte požiadavky na externé služby a povolenia.
Pred zdieľaním sa vráťte k časti Zabezpečenie a po zmenách konfigurácie zopakujte testovanie.
Pokračujte k niektorej vetve v časti Rozšírenie vedomostí; nemusíte dokončiť všetky vetvy.

## Fáza 5: Rozšírenie vedomostí

**Vstupné znalosti:** Uplatnite kontrolný bod a splňte aj nižšie uvedené predpoklady pre danú vetvu.
Vyberajte si témy, ktoré podporujú váš cieľ, namiesto čítania všetkých pokročilých lekcií
v poradí v adresári. Obsahuje ich [register pokročilých tém](./05-AdvancedTopics/README.md)
a [register ukážok](./05-AdvancedTopics/samples/README.md) prepája lekcie s
ich implementáciami. OAuth a Entra sú naďalej súčasťou časti Zabezpečenie.

### Rozšírte svoju implementáciu

**Úroveň:** Pokročilá. Začnite s otestovaným lokálnym serverom.
Témy závislé od poskytovateľa vyžadujú prihlasovacie údaje a prostriedky uvedené v danej
lekcii; priame generovanie poskytovateľom nie je zastaraná funkcia MCP Sampling.
Na cvičenie priameho generovania vyberte podporované nasadenie kompatibilné
s rozhraním Responses API a nastaveniami úsilia pri uvažovaní. Overte si
predpoklady a náklady uvedené v lekcii; na lokálne testy nepotrebujete cloudové konto.

| Lekcia | Ďalší predpoklad alebo zameranie | Odhadovaný čas |
| --- | --- | --- |
| [03.10 Pokročilé používanie servera](./03-GettingStarted/10-advanced/README.md) | Nástroje, prostriedky a výzvy | 60 – 120 min |
| [03.14 Opýtajte sa používateľa alebo modelu (presunuté)](./03-GettingStarted/14-sampling/README.md) | Ponechané pre staré záložky; odkazuje na 3.18 (opýtajte sa používateľa) a 5.6 alebo 3.3 (opýtajte sa modelu) | 5 min |
| [03.15 Aplikácie MCP](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibilný hostiteľ s podporou aplikácií | 60 – 120 min |
| [03.16 Čo je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (nepovinné – vyžaduje cloud) | Predplatné Azure a projekt Foundry s nástrojovou súpravou (platené prostriedky) | 30 – 45 min |
| [03.17 Bezstavové požiadavky a explicitné identifikátory](./03-GettingStarted/17-stateless-core/README.md) | Prvé lekcie o serveroch/a klientoch; Python, TypeScript alebo C# (Porty pre Java a Rust pokrývajú iba základnú výmenu); bez závislosti od cloudu | 45 – 60 min |
| [03.18 Vstup používateľa vo viacerých kolách](./03-GettingStarted/18-multi-round-trip/README.md) | Bezstavové požiadavky; Python, TypeScript alebo C#; necitlivý lokálny vstup; režim URL v Pythone s klientom v Jave na dosiahnutie rovnakej funkčnosti režimu URL | 45 – 60 min |
| [03.19 Odbery a udalosti zmien](./03-GettingStarted/19-subscriptions/README.md) | Bezstavové požiadavky a cvičenie s ukladaním do vyrovnávacej pamäte; iba Python; bez závislosti od cloudu | 30 – 45 min |
| [03.20 Migrácia novembrového partnera a overenie použitého protokolu](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Bezstavové požiadavky; cvičenie v Pythone s migračnými kartami pre Python, TypeScript a C#, Javu a Rust; bez závislosti od cloudu | 60 – 75 min |
| [05 Integrácia s Azure](./05-AdvancedTopics/mcp-integration/README.md) | Konfigurácia Azure na prácu so živými službami | 60 – 120 min |
| [05 Multimodalita](./05-AdvancedTopics/mcp-multi-modality/README.md) | Podpora vybraných médií zo strany/poskytovateľa modelu | 60 – 120 min |
| [05 Príloha k návrhu nasadenia OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (nepovinné) | [Lokálna lekcia o OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) a [prípadové štúdie](./09-CaseStudy/README.md) | 60 – 120 min |
| [05 Explicitný kontext](./05-AdvancedTopics/mcp-root-contexts/README.md) | Identifikátory URI prostriedkov a autorizácia | 60 – 120 min |
| [05 Smerovanie](./05-AdvancedTopics/mcp-routing/README.md) | Spracovanie požiadaviek a schémy nástrojov | 60 – 120 min |
| [05 Priame volanie modelu](./05-AdvancedTopics/mcp-sampling/README.md) | Explicitná konfigurácia poskytovateľa modelu, limity nákladov a súhlas | 60 – 120 min |
| [05 Škálovanie](./05-AdvancedTopics/mcp-scaling/README.md) | Uplatnenie poznatkov o spoľahlivosti a nasadzovaní | 60 – 120 min |
| [05 Zvýšenie zabezpečenia](./05-AdvancedTopics/mcp-security/README.md) | Najprv si zopakujte časť Zabezpečenie | 60 – 120 min |
| [05 Ukážka nástroja na vyhľadávanie na webe](./05-AdvancedTopics/web-search-mcp/README.md) | Prihlasovacie údaje SerpAPI na živé vyhľadávanie | 60 – 120 min |
| [05 Streamovanie v reálnom čase](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP a zrušenie | 60 – 120 min |
| [05 Vyhľadávanie v reálnom čase](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Pracovný postup vyhľadávania a spracovanie výsledkov | 60 – 120 min |
| [05 Integrácia s agentom Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfigurácia Foundry na živú integráciu | 60 – 120 min |
| [05 Návrh kontextu](./05-AdvancedTopics/mcp-contextengineering/README.md) | Explicitný kontext a výsledky nástrojov | 60 – 120 min |
| [05 Vlastné prenosy](./05-AdvancedTopics/mcp-transport/README.md) | Štandardné prenosy a JSON-RPC | 60 – 120 min |
| [05 Funkcie protokolu](./05-AdvancedTopics/mcp-protocol-features/README.md) | Zisťovanie, metadáta a chyby | 60 – 120 min |
| [05 Protivnícke uvažovanie viacerých agentov](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orchestrácia agentov a obmedzený prístup k nástrojom | 60 – 120 min |
| [05.18 Hosťovaný agent s Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (nepovinné – vyžaduje cloud) | Lekcia 03.16; predplatné Azure, projekt Foundry s nástrojovou súpravou a nasadený model (platené prostriedky); iba Python alebo .NET | 60 – 90 min |
| [05.19 Rozšírenia beta: Skills, Server Cards a Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (voliteľné) | Funkcie protokolu; iba Python; lokálna testovacia konfigurácia Events v režime poll | 45 – 60 min |
| [05.20 Rozšírenie Tasks: vráťte úlohu, nie prísľub](./05-AdvancedTopics/mcp-tasks/README.md) | Funkcie protokolu; Python alebo C#; lokálne úložisko úloh | 60 – 75 min |
| [05.21 Pravidlá brány: autorizácia požiadavky, ktorú brána skutočne preposiela](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Bezstavové požiadavky a základy OAuth; Python alebo TypeScript; lokálny vydavateľ; voliteľné pravidlo APIM sa neuplatňuje | 75 – 90 min |
| [05.22 Podnikové overovanie: kto vydal tento token a pre koho?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Základy OAuth a [lekcia o zabezpečení](./02-Security/README.md); Python alebo TypeScript; iba lokálni vydavatelia, bez tenanta Entra alebo Okta | 60 – 90 min |

### Učte sa od komunity

**Úroveň:** Stredne pokročilá. Prineste konkrétnu otázku alebo malú zmenu na diskusiu.
Prečítajte si najprv časť 06 a potom 07; príručku servera použite ako referenciu, nie ako odporúčanie
všetkých uvedených integrácií.

| Lekcia | Odhadovaný čas |
| --- | --- |
| [06 Príspevky komunity](./06-CommunityContributions/README.md) | 20 – 40 min |
| [06 Objaviť neznamená dôverovať](./06-CommunityContributions/discover-vs-trust/README.md) | 45 – 60 min |
| [07 Poučenia z raného prijatia](./07-LessonsfromEarlyAdoption/README.md) | 20 – 40 min |
| [07 Príručka serverov MCP od Microsoftu](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20 – 40 min |

### Vytvorte kompletný pracovný postup

**Úroveň:** Stredne pokročilá. Postupujte podľa
[predpokladov modulu 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
pre Python, Git, editor a vybrané cvičenia s modelmi/.
Dokončite tieto cvičenia v uvedenom poradí:

| Cvičenie | Odhadovaný čas |
| --- | --- |
| [10.1 Preskúmanie modelov a agentov](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45 – 90 min |
| [10.2 Pripojenie agenta prehliadača](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45 – 90 min |
| [10.3 Vytvorenie servera počasia](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45 – 90 min |
| [10.4 Automatizácia pracovného postupu vývoja](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45 – 90 min |

### Pridajte získavanie údajov z databázy

**Úroveň:** Pokročilá. Použite
[prehľad cvičení o databázach a RAG](./11-MCPServerHandsOnLabs/README.md)
na výber offline cvičení alebo práce s nakonfigurovaným PostgreSQL/v Azure.
Naučte sa [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
a [vkladania](./00-Introduction/glossary.md#embedding) ako aplikačné koncepty,
nie ako ďalšie primitívy MCP. Postupujte podľa cvičení v poradí; vytvárajú jednu aplikáciu.

| Cvičenie | Odhadovaný čas |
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
[prehľad nástrojov](./12-tooling/README.md) a pred pripojením servera si overte podporovanú revíziu
protokolu a model povolení hostiteľa.

| Lekcia | Odhadovaný čas |
| --- | --- |
| [12.01 MCP v aplikácii GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45 – 90 min |

**Kontrolný bod:** Vysvetlite, čo pridáva vybraná vetva, zopakujte jej lokálne
cvičenie, ak je k dispozícii, a rozlíšte lokálne testovacie údaje od správania
živého poskytovateľa. Vždy, keď zmeníte prenosy, prihlasovacie údaje, prístup k údajom
alebo vedľajšie účinky, vráťte sa k častiam Testovanie a Zabezpečenie.

## Pokračujte v učení

Na definície použite [slovník](./00-Introduction/glossary.md) , na protokolové
[oficiálnu dokumentáciu MCP](https://modelcontextprotocol.io/) pokyny
a na vývoj súprav SDK a špecifikácie [organizáciu MCP na GitHube](https://github.com/modelcontextprotocol)
.

Ak chcete prispieť malým vylepšením, postupujte podľa pokynov v časti
[Príspevky komunity](./06-CommunityContributions/README.md).
Učebné osnovy obsahujú ukážky pre jednotlivé jazyky, ilustrácie zdrojového kódu a
automaticky generované preklady; ako východiskový bod pri úprave zdrojového kódu použite
lekciu v angličtine a jej ukážkový súbor README.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->