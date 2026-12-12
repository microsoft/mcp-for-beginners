# Slovník MCP

Tento slovník použite, keď nepoznáte nejaký termín, a potom sa vráťte k
[študijnej príručke](../study_guide.md) alebo [úvodu](./README.md).
Definície opisujú MCP, nie rozhranie konkrétnej hostiteľskej aplikácie.
Posledné tri položky označujú produkty Microsoft Foundry a vzor kurzu.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Odkazy na protokol nižšie boli overené 3. decembra 2026.

## Nájdite si pojem

[MCP](#model-context-protocol-mcp), [Hostiteľ](#host), [Klient](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Nástroj](#tool), [Zdroj](#resource), [Výzva](#prompt),
[Kontext](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schéma](#schema), [SDK](#software-development-kit-sdk),
[Vyhľadávanie](#discovery), [Schopnosť](#capability),
[Metadáta požiadavky](#request-metadata), [Typ výsledku](#result-type),
[Bezstavový](#stateless), [Vyžiadanie vstupu](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Rozšírenie](#extension),
[Úloha](#task), [Autentifikácia](#authentication),
[Autorizácia](#authorization), [OAuth](#oauth), [Token](#access-token),
[Rozsah oprávnení](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injekcia výzvy](#prompt-injection), [Anotácia nástroja](#tool-annotation),
[Stránkovanie](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Vektorové vloženie](#embedding), [Korene](#roots), [Vzorkovanie](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Mostík MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Otvorený protokol na výmenu kontextu a vyvolávanie schopností medzi
aplikáciami a servermi. MCP štandardizuje hranicu medzi klientom/a serverom, nie
rozhranie API používané na volanie modelu. Začnite [úvodom](./README.md).

## Hostiteľ

Aplikácia, ktorá koordinuje používateľské rozhranie, prístup k modelu, povolenia
a klientov MCP. Hostiteľom môže byť napríklad editor. Hostiteľ rozhoduje, či
sa odošle volanie nástroja navrhnuté modelom; samotný model nie je klientom MCP.

## Klient

Komponent protokolu vytvorený hostiteľom na komunikáciu s jedným serverom MCP.
Hostiteľ môže spravovať viacero klientov, z ktorých každý je priradený k inému serveru.
Rozdiel vysvetňujú [základné koncepty](../01-CoreConcepts/README.md).

## Server

Miestny proces alebo vzdialená služba, ktorá poskytuje funkcie MCP, napríklad nástroje,
zdroje a výzvy. Server kalkulačky môže ponúkať `add` nástroj bez toho, aby
spúšťal LLM. Vyskúšajte [prvý server](../03-GettingStarted/01-first-server/README.md).

## Veľký jazykový model (LLM)

Model, ktorý spracúva a generuje jazyk. Aplikácia môže poskytnúť LLM
opisy nástrojov a požiadať ho o návrhy volaní. Aplikácia má naďalej pod kontrolou
vykonávanie aj to, ktoré výsledky sa zdieľajú s modelom.

## Agent

Pracovný postup aplikácie, ktorý využíva model na pomoc pri výbere krokov vedúcich k cieľu.
Agent môže používať nástroje MCP, ale MCP nedefinuje jeho plánovací cyklus ani
mu automaticky neudeľuje povolenie konať.

## Nástroj

Pomenovaná operácia, ktorú môže klient vyvolať so štruktúrovanými argumentmi, napríklad
`add(a, b)` alebo vyhľadávanie v dokumentoch. Nástroje môžu mať vedľajšie účinky. Vstupná schéma
opisuje platné argumenty; neudeľuje však povolenie na ich vykonanie.

## Zdroj

Údaje sprístupnené serverom prostredníctvom URI, napríklad dokument alebo schéma databázy.
Šablóna zdroja opisuje skupinu URI s parametrami. Znalosť URI
zdroja neudeľuje prístup k jeho obsahu.

## Výzva

Pri bežnom používaní AI ide o vstup alebo pokyny poskytnuté modelu. Výzva **MCP**
je opakovane použiteľná šablóna správy poskytovaná serverom, ktorú si klient môže načítať,
prípadne aj s argumentmi. Načítaním výzvy sa samo osebe nevolá model.
Porovnajte [nástroje, zdroje a výzvy](../04-PracticalImplementation/README.md).

## Kontext

Informácie poskytnuté na pomoc modelu alebo aplikácii pri vykonávaní úlohy, napríklad
úryvok z dokumentu alebo výsledok nástroja. Kontext nie je automaticky dôveryhodný a
nemá prednosť pred povoleniami. Preskúmajte
[explicitný kontext](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mechanizmus prenosu správ protokolu. MCP definuje väzby stdio a Streamable
HTTP; obe prenášajú rovnakú sémantiku základných správ. Pozrite si oficiálny
[prehľad transportov](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Štandardný vstup a štandardný výstup, ktoré sa používajú na výmenu správ s
podprocesom spusteným klientom. Diagnostické záznamy posielajte na štandardný chybový výstup (`stderr`),
a nie na štandardný výstup protokolu (`stdout`). Vyskúšajte lekciu
[stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Štandardný transport MCP cez HTTP. Každá správa je požiadavkou HTTP POST na koncový bod MCP;
odpoveď môže byť vo formáte JSON alebo v prúde SSE viazanom na danú požiadavku. Nevyžaduje
reláciu protokolu MCP. Vyskúšajte
[prenos cez HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Udalosti odosielané serverom (SSE)

Formát odpovede HTTP na prenos udalostí zo servera. Streamable HTTP
môže používať rámcovanie SSE; nejde však o to isté ako zastaraný transport HTTP+SSE.
Odpoveď SSE nedokazuje, že model streamuje generovaný text.

## JSON-RPC

Štruktúrovaný formát správ pre požiadavky, odpovede, chyby a oznámenia.
MCP používa JSON-RPC 2.0. Požiadavka má ID, podľa ktorého možno priradiť odpoveď;
oznámenie odpoveď nevyžaduje.

## Schéma

Strojovo čitateľný opis dátovej štruktúry. Vstupné schémy nástrojov používajú
JSON Schema na opis argumentov, napríklad povinných vlastností a číselných typov.
Overenie kontroluje štruktúru, nie to, či je operácia autorizovaná.

## Súprava nástrojov na vývoj softvéru (SDK)

Knižnica a podporné nástroje na implementáciu klienta alebo servera v
programovacom jazyku. Verzie balíkov SDK a revízie špecifikácie MCP
sú odlišné identifikátory. Samostatne skontrolujte závislosti ukážky a podporovanú
revíziu protokolu v časti [Začíname](../03-GettingStarted/README.md).

## Vyhľadávanie

Zisťovanie verzií a schopností, ktoré server inzeruje prostredníctvom
`server/discover`. Vyhľadávanie nie je autentifikácia a inzerovaná podpora neznamená
povolenie na vyvolanie nástroja. Pozrite si
[vyhľadávanie serverov](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Schopnosť

Vyhlásenie, že klient alebo server podporuje určitú funkciu. Klienti uvádzajú svoje
schopnosti v každej požiadavke; servery ich oznamujú prostredníctvom vyhľadávania.
Voliteľná funkcia vyžaduje príslušnú podporu na oboch stranách.
Pozrite si oficiálnu [architektúru](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadáta požiadavky

Informácie o protokole prenášané v poliach `_meta` požiadavky vrátane jeho
verzie a schopností klienta. Streamable HTTP zrkadlí aj vybrané polia
v hlavičkách. Metadáta nie sú dôkazom totožnosti volajúceho.

## Typ výsledku

Pole `resultType` označujúce typ úspešného výsledku protokolu,
napríklad `complete` alebo `input_required`. Chyba JSON-RPC je samostatná chybová
odpoveď, nie úspešný výsledok. Viac sa dozviete v lekcii
[Funkcie protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Bezstavový

Každá požiadavka protokolu je samostatná a nespolieha sa na predchádzajúcu
inicializačnú výmenu správ ani reláciu protokolu. Aplikácie môžu naďalej spravovať
stav explicitne, napríklad prostredníctvom autorizovaných identifikátorov. Bezstavový neznamená,
že každú operáciu možno bezpečne opakovať alebo opätovne skúsiť.

## Vyžiadanie vstupu

Spôsob, akým server môže v rámci odpovede požiadať o ďalší vstup od používateľa.
Hostiteľ zobrazí požiadavku a získa schválený vstup. V aktuálnom
protokole sa používa vzor MRTR, nie nevyžiadané spätné volanie servera.

## Požiadavky s viacerými cestami tam a späť (MRTR)

Vzor, pri ktorom server vráti `input_required`, klient získa
požadovaný vstup a klient zopakuje operáciu s odpoveďami na vstup
a nepriehľadným stavom požiadavky. Nová požiadavka musí byť stále autorizovaná.
Pozrite si oficiálnu [definíciu MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Rozšírenie

Voliteľné rozšírenie MCP, ktoré vyžaduje výslovnú podporu schopnosti.
Rozšírenia nie sú automaticky dostupné v každom hostiteľovi ani serveri.
Príkladmi sú Tasks a MCP Apps; pozrite si
[prehľad špecifikácie](https://modelcontextprotocol.io/specification/2026-07-28).

## Úloha

Vo voliteľnom rozšírení Tasks ide o dlhotrvajúcu operáciu reprezentovanú
identifikátorom, pomocou ktorého môže klient kontrolovať priebeh a získať výsledok.
Nie je to to isté ako bežné volanie nástroja alebo cvičenie v učebnom pláne.
Pred použitím rozšírenia si prečítajte [základné koncepty](../01-CoreConcepts/README.md) .

## Autentifikácia

Overenie toho, kto alebo čo odosiela požiadavku. Overenie prihlasovacieho údaja môže napríklad
potvrdiť totožnosť volajúceho. To sa líši od rozhodovania o tom, ktorú konkrétnu
operáciu môže daná totožnosť vykonať.

## Autorizácia

Rozhodovanie o tom, k čomu alebo čomu môže autentifikovaný volajúci pristupovať. Uplatňujte ju pri každej
operácii a požadovanom zdroji, nielen pri pripojení.
Začnite témou [Zabezpečenie MCP](../02-Security/README.md).

## OAuth

Rámec na delegovaný prístup pomocou prístupových tokenov. V autorizačnom toku MCP cez HTTP
je server MCP chráneným serverom zdrojov a klient MCP získava tokeny od autorizačného servera.
Samotný OAuth nie je protokol na prihlasovanie používateľov; OpenID Connect pridáva vrstvu identity.
Pozrite si
časť [Autorizácia MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [cvičenie OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Prístupový token

Prihlasovací údaj predkladaný chránenej službe. Server musí overiť
token vrátane jeho vydavateľa, zamýšľaného publika, platnosti a príslušných
oprávnení. Nikdy nezaznamenávajte tokeny do protokolov ani ich ako skratku neposielajte ďalej
inej službe, ak sú určené pre inú službu.

## Rozsah oprávnení

Pomenované oprávnenie požadované alebo udelené v rámci autorizačného toku.
Rozsah obmedzuje prístup, ale nenahrádza kontroly konkrétnych údajov alebo
operácií. Požadujte iba potrebné oprávnenia.

## Kľúč dôkazu na výmenu kódu (PKCE)

Ochrana OAuth, ktorá viaže výmenu autorizačného kódu na tajnú hodnotu vygenerovanú
klientom, nazývanú overovateľ kódu. V autorizačnej požiadavke sa odošle
odvodená výzva; požiadavka na token preukazuje znalosť overovateľa.
Autorizácia MCP používa metódu výzvy S256.

## JSON Web Token (JWT)

Formát na reprezentáciu tvrdení, ktorý sa často používa pre prístupové tokeny. Podpísaný JWT
nie je dôveryhodný len preto, že ho možno dekódovať: pred prijatím overte jeho podpis, vydavateľa,
publikum, platnosť a príslušné oprávnenia.
Pozrite si [jednoduchú autentifikáciu](../03-GettingStarted/11-simple-auth/README.md).

## Dokument metadát ID klienta (CIMD)

Dokument metadát klienta OAuth načítaný z adresy HTTPS použitej ako ID klienta.
Autorizačný server overí dokument a jeho zaregistrované adresy presmerovania.
Dokument opisuje klienta; neudeľuje prístup k údajom.
Pozrite si [autorizáciu MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamická registrácia klienta (DCR)

Mechanizmus OAuth na programovú registráciu klienta. DCR je v MCP 2026-07-28 zastarané;
nové integrácie by mali podľa potreby používať dokumenty metadát ID klienta
alebo predbežnú registráciu. Ukážka
[porovnania](../02-Security/samples/cimd-dcr-auth/README.md)
zachováva starší postup na účely výučby, nie ako predvolený postup pri novej práci.

## Injekcia výzvy

Nedôveryhodný obsah, ktorý sa pokúša odviesť model alebo aplikáciu od
zamýšľaných pokynov. Takýto obsah môže obsahovať načítaná stránka alebo výsledok nástroja.
S externým textom zaobchádzajte ako s údajmi a povolenia vynucujte mimo modelu.
Preskúmajte [bezpečnostné opatrenia](../02-Security/mcp-security-controls.md).

## Anotácia nástroja

Metadáta s náznakmi o nástroji, napríklad `readOnlyHint`, `destructiveHint`alebo
`idempotentHint`. Náznaky pomáhajú klientovi vysvetliť alebo spracovať volania; nie sú
vynútením bezpečnostných pravidiel ani dôkazom, že je nástroj bezpečný.

## Stránkovanie

Vrátenie ohraničenej časti zoznamu s kurzorom na nasledujúcu stranu.
Obmedzuje veľkosť odpovede a umožňuje klientom cielene načítať zvyšok.
Vyskúšajte [stránkovanie](../04-PracticalImplementation/pagination/README.md).

## Generovanie rozšírené vyhľadávaním (RAG)

Vzorec aplikácie, ktorý vyhľadá relevantné informácie a poskytne ich
modelu pred vytvorením odpovede. MCP môže sprístupňovať nástroje na vyhľadávanie alebo údaje,
ale nedefinuje ani nezaručuje kvalitu procesu RAG.
Preskúmajte [laboratóriá databáz a RAG](../11-MCPServerHandsOnLabs/README.md).

## Vkladanie

Číselná reprezentácia obsahu, ktorá sa používa napríklad na operácie, ako je vyhľadávanie
podobnosti. Podobnosť nie je dôkazom správnosti ani oprávnenia na prístup k výsledku.
Vyskúšajte [sémantické vyhľadávanie](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Zastaraná funkcia MCP na opis relevantných umiestnení v súborovom systéme.
Roots slúžili na informačné účely, nepredstavovali hranicu riadenia prístupu. Pri novej práci odovzdávajte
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
a testovanie agentov, modelov a serverov MCP priamo v editore. Je to
vývojový nástroj, nie koncový bod MCP, hoci dokáže vygenerovať základný kód
pre [Foundry Toolbox](#foundry-toolbox). Nie je to [mostík MCP](#mcp-bridge).
Vyskúšajte [lekciu Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
alebo si prečítajte [prehľad Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Spravovaný koncový bod MCP v projekte Microsoft Foundry. Agentom poskytuje jeden
koncový bod pre mnoho nástrojov, napríklad servery MCP, OpenAPI, A2A a vyhľadávanie na webe,
a vyžaduje zdroje Azure ((platené zdroje)). Nástroj označený `require_approval=always`
neblokuje `tools/call`; kód agenta musí najprv požiadať používateľa.
Kompatibilita s MCP 2026-07-28 nebola otestovaná
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Porovnajte [Foundry Toolkit](#foundry-toolkit) a [mostík MCP](#mcp-bridge), alebo
si prečítajte [prehľad Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Mostík MCP

V tomto kurze ide o kód hostiteľa, ktorý agentovi Foundry ponúka nástroje servera MCP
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