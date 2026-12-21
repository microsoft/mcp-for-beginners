# Slovník MCP

Tento slovník použite, keď vám niektorý termín nie je známy, a potom sa vráťte k
[sprievodcovi štúdiom](../study_guide.md) alebo [úvodu](./README.md).
Definície opisujú MCP, nie rozhranie konkrétnej hostiteľskej aplikácie.
Posledné tri položky označujú produkty Microsoft Foundry a vzor kurzu.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Nižšie uvedené odkazy na protokol boli overené 3. decembra 2026.

## Vyhľadať termín

[MCP](#model-context-protocol-mcp), [Hostiteľ](#host), [Klient](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Nástroj](#tool), [Zdroj](#resource), [Výzva](#prompt),
[Kontext](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schéma](#schema), [SDK](#software-development-kit-sdk),
[Zisťovanie](#discovery), [Funkcia](#capability),
[Metadáta požiadavky](#request-metadata), [Typ výsledku](#result-type),
[Bezstavový](#stateless), [Vyžiadanie vstupu](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Rozšírenie](#extension),
[Úloha](#task), [Overenie totožnosti](#authentication),
[Autorizácia](#authorization), [OAuth](#oauth), [Token](#access-token),
[Rozsah oprávnení](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injekcia výzvy](#prompt-injection), [Anotácia nástroja](#tool-annotation),
[Stránkovanie](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Vloženie](#embedding), [Korene](#roots), [Vzorkovanie](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Most MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Otvorený protokol na výmenu kontextu a vyvolávanie funkcií medzi
aplikáciami a servermi. MCP štandardizuje hranicu medzi klientom/a serverom, nie
rozhranie API používané na volanie modelu. Začnite [úvodom](./README.md).

## Hostiteľ

Aplikácia, ktorá koordinuje používateľské rozhranie, prístup k modelu, povolenia
a klientov MCP. Editor môže byť napríklad hostiteľom. Hostiteľ rozhoduje, či
odošle volanie nástroja navrhnuté modelom; samotný model nie je klientom MCP.

## Klient

Protokolový komponent vytvorený hostiteľom na komunikáciu s jedným serverom MCP.
Hostiteľ môže spravovať viacero klientov, z ktorých každý je priradený k inému serveru.
Viac o tomto rozdiele sa dozviete v časti [základné koncepty](../01-CoreConcepts/README.md).

## Server

Lokálny proces alebo vzdialená služba, ktorá poskytuje funkcie MCP, napríklad nástroje,
zdroje a výzvy. Server kalkulačky môže poskytovať `add` nástroj bez toho, aby
spúšťal LLM. Vyskúšajte [prvý server](../03-GettingStarted/01-first-server/README.md).

## Veľký jazykový model (LLM)

Model, ktorý spracúva a generuje jazyk. Aplikácia môže poskytnúť LLM
opisy nástrojov a požiadať ho o návrhy volaní. Aplikácia však stále riadi
vykonávanie a výber výsledkov, ktoré sa zdieľajú s modelom.

## Agent

Pracovný postup aplikácie, ktorý využíva model na výber akcií vedúcich k cieľu.
Agent môže používať nástroje MCP, ale MCP nedefinuje jeho plánovací cyklus ani
mu automaticky neudeľuje povolenie konať.

## Nástroj

Pomenovaná operácia, ktorú môže klient vyvolať so štruktúrovanými argumentmi, napríklad
`add(a, b)` alebo vyhľadávanie v dokumentoch. Nástroje môžu mať vedľajšie účinky. Vstupná schéma
opisuje platné argumenty; neudeľuje však povolenie na ich vykonanie.

## Zdroj

Údaje, ktoré server sprístupňuje prostredníctvom URI, napríklad dokument alebo schéma databázy.
Šablóna zdroja opisuje skupinu identifikátorov URI s parametrami. Znalosť
identifikátora URI zdroja neudeľuje prístup k jeho obsahu.

## Výzva

Pri bežnom používaní AI ide o vstup alebo pokyny poskytnuté modelu. Výzva MCP **MCP**
je opakovane použiteľná šablóna správy poskytovaná serverom, ktorú môže klient načítať,
prípadne aj s argumentmi. Samotné načítanie výzvy nevolá model.
Porovnajte [nástroje, zdroje a výzvy](../04-PracticalImplementation/README.md).

## Kontext

Informácie poskytnuté na pomoc modelu alebo aplikácii pri vykonávaní úlohy, napríklad
úryvok dokumentu alebo výsledok nástroja. Kontext nie je automaticky dôveryhodný a
nemá prednosť pred povoleniami. Preskúmajte
[explicitný kontext](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mechanizmus, ktorý prenáša správy protokolu. MCP definuje väzby stdio a Streamable
HTTP; obe prenášajú rovnakú sémantiku základných správ. Pozrite si oficiálny
[prehľad transportov](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Štandardný vstup a štandardný výstup používané na výmenu správ s
podprocesom spusteným klientom. Diagnostické záznamy posielajte na štandardný chybový výstup (`stderr`),
nie na štandardný výstup protokolu (`stdout`). Vyskúšajte
[lekciu o stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Štandardný transport MCP cez HTTP. Každá správa je požiadavka HTTP POST na koncový bod MCP;
odpoveď môže byť vo formáte JSON alebo prúdom SSE v rámci požiadavky. Nevyžaduje
protokolovú reláciu MCP. Vyskúšajte
[prenos cez HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Udalosti odosielané serverom (SSE)

Formát odpovede HTTP na prenos prúdov udalostí zo servera. Streamable HTTP
môže používať rámcovanie SSE; nejde však o zastaraný transport HTTP+SSE.
Odpoveď SSE nedokazuje, že model streamuje generovaný text.

## JSON-RPC

Štruktúrovaný formát správ pre požiadavky, odpovede, chyby a oznámenia.
MCP používa JSON-RPC 2.0. Požiadavka má ID, podľa ktorého možno priradiť odpoveď;
oznámenie odpoveď nevyžaduje.

## Schéma

Strojovo čitateľný opis dátovej štruktúry. Vstupné schémy nástrojov používajú
JSON Schema na opis argumentov, napríklad povinných vlastností a číselných typov.
Validácia kontroluje tvar, nie to, či je operácia autorizovaná.

## Súprava nástrojov na vývoj softvéru (SDK)

Knižnica a podporné nástroje na implementáciu klienta alebo servera v určitom
programovacom jazyku. Verzie balíkov SDK a revízie špecifikácie MCP
sú odlišné identifikátory. Samostatne skontrolujte závislosti ukážky a podporovanú
revíziu protokolu v časti [Začíname](../03-GettingStarted/README.md).

## Zisťovanie

Zistenie verzií a funkcií, ktoré server oznamuje prostredníctvom
`server/discover`. Zisťovanie nie je overením totožnosti a oznámená podpora neznamená
povolenie na vyvolanie nástroja. Pozrite si
[zisťovanie serverov](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Funkcia

Oznámenie, že klient alebo server podporuje určitú funkciu. Klienti uvádzajú svoje
funkcie v každej požiadavke; servery ich oznamujú prostredníctvom zisťovania.
Voliteľná funkcia vyžaduje príslušnú podporu na oboch stranách.
Pozrite si oficiálny prehľad [architektúry](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadáta požiadavky

Informácie o protokole prenášané v poli `_meta` , vrátane jeho
verzie a funkcií klienta. Streamable HTTP prenáša vybrané polia aj v hlavičkách.
Metadáta nie sú dôkazom totožnosti volajúceho.

## Typ výsledku

Pole `resultType` označujúce typ úspešného výsledku protokolu,
napríklad `complete` alebo `input_required`. Chyba JSON-RPC je samostatná chybová
odpoveď, nie úspešný výsledok. Viac sa dozviete v
[lekcii o funkciách protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Bezstavový

Každá požiadavka protokolu je samostatná a nezávisí od predchádzajúcej
inicializačnej výmeny ani protokolovej relácie. Aplikácie môžu naďalej spravovať
stav explicitne, napríklad prostredníctvom autorizovaných identifikátorov. Bezstavovosť
neznamená, že každú operáciu možno opakovať alebo bezpečne zopakovať po zlyhaní.

## Vyžiadanie vstupu

Spôsob, akým môže server v rámci odpovede požiadať o ďalší vstup používateľa.
Hostiteľ zobrazí požiadavku a zhromaždí schválený vstup. V aktuálnom
protokole sa používa vzor MRTR, nie nevyžiadané spätné volanie zo servera.

## Požiadavky s viacerými výmenami (MRTR)

Vzor, pri ktorom server vráti `input_required`, klient získa
požadovaný vstup a klient zopakuje operáciu s odpoveďami na vstup
a nepriehľadným stavom požiadavky. Nová požiadavka musí byť stále autorizovaná.
Pozrite si oficiálnu [definíciu MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Rozšírenie

Doplnok MCP, ktorého použitie je voliteľné a vyžaduje explicitnú podporu funkcie.
Rozšírenia nie sú automaticky dostupné v každom hostiteľovi ani serveri.
Medzi príklady patria Tasks a MCP Apps; pozrite si
[prehľad špecifikácie](https://modelcontextprotocol.io/specification/2026-07-28).

## Úloha

Vo voliteľnom rozšírení Tasks ide o dlhotrvajúcu operáciu reprezentovanú
identifikátorom, pomocou ktorého môže klient kontrolovať priebeh a získať výsledok.
Nejde o bežné volanie nástroja ani o cvičenie v učebných materiáloch.
Pred použitím rozšírenia si prečítajte [základné koncepty](../01-CoreConcepts/README.md) .

## Overenie totožnosti

Zistenie, kto alebo čo odosiela požiadavku. Overením poverenia možno napríklad
zistiť totožnosť volajúceho. To sa líši od rozhodnutia, ktorú konkrétnu
operáciu môže daná totožnosť vykonávať.

## Autorizácia

Rozhodnutie o tom, k čomu má overený volajúci prístup alebo čo môže vykonať. Uplatňujte ju pri každej
operácii a požadovanom zdroji, nielen pri nadviazaní spojenia.
Začnite témou [zabezpečenia MCP](../02-Security/README.md).

## OAuth

Rámec delegovaného prístupu pomocou prístupových tokenov. V toku
autorizácie MCP cez HTTP je server MCP chráneným serverom prostriedkov a klient MCP
získava tokeny od autorizačného servera. Samotný OAuth nie je protokolom na
prihlásenie používateľa; OpenID Connect pridáva vrstvu identity.
Pozrite si [autorizáciu MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [cvičenie OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Prístupový token

Poverenie predkladané chránenej službe. Server musí token overiť vrátane
vydavateľa, zamýšľaného publika, platnosti a príslušných
oprávnení. Tokeny nikdy nezaznamenávajte do protokolov ani ich ako skratku
nepreposielajte inej službe, ak sú určené pre inú službu.

## Rozsah oprávnení

Pomenované oprávnenie požadované alebo udelené prostredníctvom autorizačného toku.
Rozsah obmedzuje prístup; nenahrádza kontroly konkrétnych údajov ani
operácií. Požadujte len potrebné oprávnenia.

## Kľúč dôkazu na výmenu kódu (PKCE)

Ochrana OAuth, ktorá viaže výmenu autorizačného kódu na tajný údaj
vygenerovaný klientom, nazývaný overovateľ kódu. Autorizačná požiadavka odošle
odvodenú výzvu; požiadavka na token preukáže znalosť overovateľa.
Autorizácia MCP používa metódu výzvy S256.

## Webový token JSON (JWT)

Formát na reprezentáciu tvrdení, ktorý sa často používa pre prístupové tokeny. Podpísanému JWT
nemožno dôverovať len preto, že sa dá dekódovať: pred prijatím overte jeho podpis, vydavateľa,
publikum, platnosť a príslušné oprávnenia.
Pozrite si [jednoduché overenie totožnosti](../03-GettingStarted/11-simple-auth/README.md).

## Dokument metadát ID klienta (CIMD)

Dokument metadát klienta OAuth, ktorý sa načítava z adresy HTTPS použitej ako ID klienta.
Autorizačný server overí dokument a v ňom zaregistrované adresy presmerovania.
Dokument opisuje klienta; neudeľuje prístup k údajom.
Pozrite si [autorizáciu MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamická registrácia klienta (DCR)

Mechanizmus OAuth na programovú registráciu klienta. DCR je v MCP 2026-07-28 zastaraný;
nové integrácie by mali podľa potreby používať dokumenty metadát ID klienta
alebo predbežnú registráciu. Ukážka
[porovnania](../02-Security/samples/cimd-dcr-auth/README.md)
ponecháva staršiu možnosť na účely výučby, nie ako predvolený postup pri novej práci.

## Injekcia výzvy

Nedôveryhodný obsah, ktorý sa pokúša odkloniť model alebo aplikáciu od
zamýšľaných pokynov. Takýto obsah môže byť na načítanej stránke alebo vo výsledku nástroja.
Zaobchádzajte s externým textom ako s údajmi a oprávnenia vynucujte mimo modelu.
Preskúmajte [bezpečnostné opatrenia](../02-Security/mcp-security-controls.md).

## Anotácia nástroja

Metadáta poskytujúce informácie o nástroji, napríklad `readOnlyHint`, `destructiveHint`, alebo
`idempotentHint`. Pomáhajú klientovi vysvetliť alebo spracovať volania; nejde však o
vynucovanie bezpečnosti ani dôkaz, že je nástroj bezpečný.

## Stránkovanie

Vrátenie ohraničenej časti zoznamu s kurzorom na načítanie ďalšej strany.
Obmedzuje veľkosť odpovede a umožňuje klientom cielene načítať zvyšok.
Vyskúšajte [stránkovanie](../04-PracticalImplementation/pagination/README.md).

## Generovanie podporené vyhľadávaním (RAG)

Vzor aplikácie, ktorý vyhľadá relevantné informácie a poskytne ich
modelu pred vygenerovaním odpovede. MCP môže sprístupniť nástroje na vyhľadávanie alebo údaje,
ale nedefinuje ani nezaručuje kvalitu procesu RAG.
Preskúmajte [laboratóriá databáz a RAG](../11-MCPServerHandsOnLabs/README.md).

## Vektorové reprezentácie

Číselná reprezentácia obsahu, ktorá sa používa napríklad pri operáciách, ako je vyhľadávanie
podľa podobnosti. Podobnosť nie je dôkazom správnosti ani oprávnenia na prístup k výsledku.
Vyskúšajte [sémantické vyhľadávanie](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Korene

Zastaraná funkcia MCP na opis relevantných umiestnení v súborovom systéme.
Korene slúžili na informovanie, neboli hranicou riadenia prístupu. Pri novej práci odovzdávajte
schválené cesty prostredníctvom argumentov nástrojov, URI zdrojov alebo konfigurácie servera
a prístup vynucujte nezávisle.

## Vzorkovanie

Zastaraná funkcia MCP, prostredníctvom ktorej mohol server požiadať klienta o generovanie
modelom. Neznamená to, že bežné generovanie modelom je zastarané.
Pri nových integráciách na strane servera použite výslovne autorizované rozhranie API
poskytovateľa modelu; pozrite si [priame generovanie poskytovateľom](../05-AdvancedTopics/mcp-sampling/README.md).
Oficiálny [register zastaraných funkcií](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
rozlišuje medzi zastaranými a odstránenými funkciami.

## Foundry Toolkit

Microsoft Foundry Toolkit pre Visual Studio Code: rozšírenie na vytváranie
a testovanie agentov, modelov a serverov MCP v editore. Je to
vývojový nástroj, nie koncový bod MCP, hoci dokáže vytvoriť základný kód
pre [Foundry Toolbox](#foundry-toolbox). Nie je to [mostík MCP](#mcp-bridge).
Vyskúšajte lekciu [Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
alebo si prečítajte [prehľad Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Spravovaný koncový bod MCP v projekte Microsoft Foundry. Agentom poskytuje jeden
koncový bod pre množstvo nástrojov, ako sú servery MCP, OpenAPI, A2A a webové vyhľadávanie,
a vyžaduje platené prostriedky Azure (platené prostriedky). Nástroj označený ako `require_approval=always`
neblokuje `tools/call`; kód agenta musí najprv požiadať používateľa o súhlas.
Kompatibilita s MCP 2026-07-28 nebola otestovaná
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Porovnajte [Foundry Toolkit](#foundry-toolkit) a [mostík MCP](#mcp-bridge), alebo
si prečítajte [prehľad Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Mostík MCP

V tomto kurze ide o kód hostiteľa, ktorý sprístupňuje nástroje servera MCP agentovi Foundry
ako funkčné nástroje. Hostiteľ kontroluje zoznam povolených položiek, žiada vás o schválenie každého
volania, vykoná ho pomocou klienta MCP a vráti výsledok. Ide o vzor z kurzu,
nie o produkt spoločnosti Microsoft, a líši sa od
[Foundry Toolbox](#foundry-toolbox) a [Foundry Toolkit](#foundry-toolkit).
Pozrite si [lekciu 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
a [volanie funkcií Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Pokračujte v učení

Vráťte sa na [päťstupňovú vzdelávaciu cestu](../study_guide.md#five-stage-learning-path)
alebo [základné koncepty](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->