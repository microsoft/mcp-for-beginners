# Inventár migrácie MCP 2026-07-28

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Dátum inventára:** 2026-12-04.
**Základ:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stav:** inventár s migráciou vrstvy 1, odstránením vrstvy 2 a výsledkami vzoriek vrstvy 3;
nejde o potvrdenie dokončenia v celom repozitári.
Výsledky (migrácie) vrstvy 1 sú zaznamenané v časti
[Výsledky vrstvy 1](#layer-1-outcomes-migration-pr). Skutočné odstránenia sú zaznamenané
v [evidencii odstránení](#removal-ledger) a
[Výsledky vrstvy 2](#layer-2-outcomes-removal-pr). Nové spustiteľné príklady a
zostávajúce nedostatky sú zaznamenané v časti [Výsledky vrstvy 3](#layer-3-outcomes-feature-pr).

## Rozsah a metóda

Pred úpravou akéhokoľvek súboru v repozitári sa vypísalo všetkých 13 887 sledovaných ciest.
V textových súboroch vrátane všetkých sledovaných prekladov sa vyhľadávali požadované
vzory týkajúce sa verzie, životného cyklu, Roots, Sampling, Logging, prenosu, Tasks a priebehu.
Manifesty závislostí sa inventarizovali nezávisle od nájdených kľúčových slov.
Inventár našiel 77 manifestov, 160 anglických ukážkových súborov/README alebo modulov
Markdown, 156 anglických súborov zodpovedajúcich starým alebo novým výrazom protokolu a
2 896 zodpovedajúcich preložených súborov v 55 jazykových adresároch.
Ide o počty súborov, nie o počty nefunkčných ukážok.

Vyhľadávanie zahŕňalo `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, úložiská relácií,
lepkavé smerovanie, `roots/list`, `list_roots`, `listRoots`, spätné volania roots/zmien
oznámenia, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, odbery zdrojov, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`a priebeh od klienta k serveru.
Súbor rozšírení zahŕňal aj zápisníky, skripty, manifesty a súbory zámkov.

Väčšina ukážok už bola prenesená v predchádzajúcich zmenách. Zhodné slovo nie je
dôkazom zastaraného správania na úrovni protokolu. Napríklad negatívne testy potvrdzujú, že odstránená
hlavička chýba; lekcia Apps obsahuje bežný nástroj s názvom `ping`; a Java
používa `initialize` na generovanie kľúča. Nič z toho nie je udržiavací signál protokolu.

## Autoritatívne zdroje a rozdiely oproti požiadavke

Pred klasifikáciou ukážok si prečítajte:

- [Konečný zoznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Register zastaraných funkcií](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Článok o kandidátovi na vydanie](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Zastarané funkcie Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Existujúca lekcia o migrácii](../01-CoreConcepts/mcp-2026-07-28.md)
- [Konečné pravidlá verzionovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Konečné pravidlá MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Rozšírenie Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Požadovaná skupina funkcií | Overený stav a dôsledky pre implementáciu |
| --- | --- |
| Handshake, hlavička relácie protokolu, udržiavací signál protokolu | Odstránené z moderného jadra; zachovajte negatívne testy a zámernú dokumentáciu kompatibility, nie aktívne odporúčané používanie. |
| Možnosti Roots, Sampling, Logging | Zastarané, nie odstránené; najskoršie možné odstránenie je v revízii z 2027-07-28 alebo neskoršej. Neuvádzajte ich v nových príkladoch. |
| Náhrada Sampling | Normatívny register odporúča priame rozhrania API poskytovateľov. MRTR mení spôsob doručovania stále zastaraného obsahu Sampling; nemení Sampling na aktívnu, nezastaranú funkciu. Uprednostnite existujúce príklady s priamym poskytovateľom. |
| Elicitation | Používajte MRTR. Konečné `inputRequests` hodnoty obsahujú `method` a `params`; nekopírujte zastaraný formát z `type`/`schema` článku o RC. |
| Náhrada Roots | Používajte explicitné argumenty nástrojov, URI zdrojov alebo konfiguráciu servera. Vložená požiadavka Roots slúži na podporu kompatibility, nejde o preferovaný nový návrh. |
| Metadáta požiadavky | Verzia protokolu a možnosti klienta sú povinné; identita klienta je SHOULD, nie MUST. V týchto príkladoch posielajte identitu. Nejde o autentifikáciu. |
| Zisťovanie a smerovanie HTTP | Implementujte zisťovanie; zrkadlite metódu a verziu protokolu v hlavičkách HTTP. `Mcp-Name` sa vzťahuje na pomenované operácie, nie bez rozdielu na každé RPC. |
| Výsledky a tipy pre vyrovnávaciu pamäť | Bežné výsledky jadra používajú `complete`; MRTR používa `input_required`. Dokončené zisťovanie, ktoré možno uložiť do vyrovnávacej pamäte,/zoznamy/a výsledky čítania vyžadujú `ttlMs` a `cacheScope`; nie každý výsledok možno uložiť do vyrovnávacej pamäte. |
| Tasks | Rozšírenie zavádza `resultType: "task"`. Zachovajte ho, namiesto toho, aby ste každú odpoveď nútili používať `complete`get/update/cancel; odstránené operácie výsledkov/zoznamu nie sú náhradou. |
| Oznámenia a streamovanie | Pri zmenách používajte odbery odpovedí POST, ku ktorým sa klient prihlásil. Priebeh smeruje zo servera ku klientovi a je viazaný na požiadavku. Neexistuje samostatné GET ani obnovenie/prehrávania udalostí. |
| Protokolové záznamy | Uprednostnite jazykové logovanie do stderr a OpenTelemetry. Protokolové logovanie na požiadanie zostáva zastaraným správaním na podporu kompatibility, nie novým príkladom pozorovateľnosti. |
| Autorizácia a schémy | Pred výmenou kódu overte prítomnosť vydavateľa; zviažte poverenia s vydavateľom; uprednostnite CIMD/pred registráciou DCR. Používajte skutočnú podporu JSON Schema 2020-12 vrátane lokálnych odkazov a obmedzenej validácie. |
| Audit doslovného nulového počtu zhôd | Nie je zlučiteľné so zachovanými prekladmi, požadovaným historickým migračným hlásením/upozorneniami, negatívnymi testami a platnými vloženými obsahmi na podporu kompatibility. Uveďte surové zhody a klasifikujte každú výnimku; nemažte užitočné testy ani neupravujte históriu s cieľom dosiahnuť nulu. |

Tvrdenie registra zastaraných funkcií, že neboli odstránené žiadne funkcie, *podľa
zásad životného cyklu* nepopiera zásadné odstránenia uvedené v zozname zmien.
Rozhodujúca je konečná špecifikácia, nie historický článok o kandidátovi na vydanie.

## Podpora v SDK

Skontrolovali sa poznámky k vydaniu; podpora protokolu sa neodvodzovala z hlavnej
verzie. Minimálna podporovaná verzia a testovaný cieľ/pripnutý v repozitári sú dve samostatné veci.
Zachovajte súčasné ciele požadované v [AGENTS.md](../AGENTS.md), namiesto toho, aby ste
vracali už migrované ukážky na prvé vydanie s podporou.
Žiadna ukážka nie je LEGACY len preto, že chýba lokálny kompilátor alebo zrkadlo balíkov.

| SDK | Prvá stabilná verzia s podporou potvrdená dôkazmi z vydaní | Existujúci cieľ repozitára | Poznámky |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Používajte `MCPServer` a moderné `Client`; skontrolujte skutočný prenos zisťovania. |
| TypeScript/Modulárne SDK JavaScriptu | [jadro 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) a zodpovedajúce modulárne balíky | 2.4.0; adaptér Node 2.1.2 | Starý monolitický/zastaraný adaptér nie je cieľom. Balíky majú nezávislé verzie adaptérov. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Overte zisťovanie/vyjednávanie pri každej požiadavke, nielen odkazy na balíky. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Používajte `io.modelcontextprotocol.modern`. V poznámkach k vydaniu sa výslovne uvádza, že moderné rozšírenia klienta zatiaľ nie sú podporované. |
| Spring AI | [overené podporované vydanie 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Explicitné `MODERN` je prítomné v konfiguráciách servera. Najskoršie podporované vydanie sa nepodarilo nezávisle potvrdiť. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` samotné stále volí starý životný cyklus; používajte explicitný životný cyklus zisťovania. |
| Inspector | [2.17.0, aktuálne stabilné vydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Vydanie obsahuje opravy zabezpečenia. Nenahrádzajte ho starším predvoleným nastavením zrkadla. |

## Inventár ukážok a rozhodnutia

Cesty so zloženými zátvorkami označujú susedné priečinky, nie ďalšie nepreskúmané projekty.
`ok` znamená, že sa pri statickom inventári nenašlo aktívne zakázané použitie; vykonanie
zostáva **NEOVERENÉ** do zaznamenania nižšie. Podporovaná verzia SDK neznamená
tvrdenie, že je implementované každé voliteľné rozšírenie. Zdieľané testovacie manifesty dedia
SDK svojej ukážky; príklady používajúce iba cloudové SDK nie sú SDK servera MCP.

| súbor/priečinok | lekcia | jazyk/SDK | použité funkcie | stav (odstránené/zastarané/v poriadku) | podporuje SDK verziu 2026-07-28? (Áno/Nie + verzia) | rozhodnutie (MIGROVAŤ / ODSTRÁNIŤ / LEGACY / ZACHOVAŤ) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Zabezpečenie | Modulárne SDK TypeScriptu | Moderné HTTP, CIMD, kontroly vydavateľa, explicitná kompatibilita DCR | v poriadku | Áno, 2.4.0 | ZACHOVAŤ |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Prvý server | C#, Spring AI, Python, Rust, TypeScript | Zisťovanie, nástroje, stdio/HTTP, metadáta | v poriadku | Áno, 2.4.0 / 2.1.0 so Spring AI 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ZACHOVAŤ |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Moderné zisťovanie a volania kalkulačky | v poriadku | Áno, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ZACHOVAŤ |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Zoznamy klientov | C#, Java, Python, TypeScript | Moderné príklady klientov pokryté testovacími sadami | v poriadku | Áno, cieľová verzia je pripnutá v sade vlastníka | ZACHOVAŤ |
| `03-GettingStarted/02-client/client_example_rust.rs` | Osirelý zoznam klientov | Rust | Zastarané `serve()` a neexistujúca cesta k susednej kalkulačke | odstránené | Áno, rmcp 3.12.1 podporuje náhradu | ODSTRÁNIŤ: hotové vo vrstve 2; duplicitné voči spustiteľnému riešeniu v Ruste |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Klient modelu | C#, Java, Python, Rust, TypeScript | Priama integrácia poskytovateľa a odosielanie nástrojov | v poriadku | Áno, manifesty vlastníka používajú aktuálne ciele | ZACHOVAŤ |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfigurácia hostiteľa | Spustiť lokálnu kalkulačku | v poriadku | Áno, odkazuje na moderné servery; podpora hostiteľa je samostatná | ZACHOVAŤ |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Moderný lokálny prenos | v poriadku | Áno, 2.4.0 / 2.3.0 | ZACHOVAŤ |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Aktuálny modulárny server, ale zastaraný opis balíka | v poriadku | Áno, 2.4.0 | MIGROVAŤ: opraviť označenie špecifikácie a overiť spustiteľný súbor. **Hotové vo vrstve 1:** `package.json` opis teraz uvádza 2026-07-28; overené zostavenie, surový prenos stdio a Inspector 2.17.0 (pozri výsledky) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Priebeh viazaný na požiadavku a bezstavové volania | v poriadku | Áno, 2.4.0 / 2.3.0 | ZACHOVAŤ |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Moderný klient, MODERNÝ server, priebeh | v poriadku | Áno, 2.2.0 / Spring AI 2.1.0 | ZACHOVAŤ |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Explicitné zisťovanie, bezstavové HTTP | v poriadku | Áno, 3.12.1 | ZACHOVAŤ |
| `03-GettingStarted/07-aitk/solution` | Zadanie s nástrojmi | Zoznam Pythonu | Nástroj kalkulačky na odmocninu | v poriadku | Áno, odkazuje na riešenie v Pythone 2.3.0 | ZACHOVAŤ |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Pokročilý server | Python/TypeScript | Schémy a nízkoúrovňové obslužné rutiny nástrojov | v poriadku | Áno, 2.3.0 / 2.4.0 | ZACHOVAŤ |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokálna autentifikácia pomocou bearer tokenu | Python/TypeScript | Chránený moderný koncový bod | v poriadku | Áno, 2.3.0 / 2.4.0 | ZACHOVAŤ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratórium JWT | Knižnice JWT, bez SDK MCP | Cvičenia na overovanie tokenov | v poriadku | Áno, cez sprievodné moderné príklady autentifikácie; bez samostatnej závislosti od MCP | ZACHOVAŤ |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autentifikácia s obmedzeným rozsahom | Python/TypeScript | Prístupové tokeny JWT a moderné nástroje | v poriadku | Áno, 2.3.0 / 2.4.0 | ZACHOVAŤ |
| `03-GettingStarted/14-sampling/code/python` | Požiadavky na model spravované klientom | Python | Vloženie zastaraného Sampling cez MRTR, spätné volanie poskytovateľa, porovnanie s priamym LLM | zastarané | Áno, 2.3.0; nejde o výnimku pre nepodporované SDK | ODSTRÁNIŤ: hotové vo vrstve 2; prepojené náhrady s priamym poskytovateľom a elicitation |
| `03-GettingStarted/14-sampling/solution/python` | Priradenie opisu produktu | Python | Rovnaký zastaraný payload Sampling cez MRTR | zastarané | Y, 2.3.0 | ODSTRÁNIŤ: hotové vo vrstve 2; užitočné poznatky zo vzdelávania zostali v náhradnej poznámke |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Zdroje UI, hostiteľ v sandboxe, volania nástrojov aplikácie | v poriadku | Y, core 2.4.0; ext-apps 2.0.4 | PONECHAŤ; rozlišovať názov nástroja aplikácie od odstráneného RPC jadra |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Spúšťač aplikácií | obal npm | Spustenie podradeného projektu | v poriadku | Y cez manifest podradeného projektu | PONECHAŤ |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK poskytovateľa | Vyhľadávanie nástrojov Toolboxu v externej službe | v poriadku | Y, MCP 2.3.0; živá služba neoverená | PONECHAŤ |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulačky | Všetkých šesť hlavných jazykov | Nástroje, vyhľadávanie, moderné prenosy | v poriadku | Y, aktuálne ciele verzií | PONECHAŤ |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Spoločné kontroly | C#, Node, Python | Pozitívne správanie moderných funkcií a negatívne overenia odstránených metód | v poriadku | Y, verzie určené ukážkou | MIGROVAŤ iba testy previazané so zmenenými/odstránenými ukážkami; zachovať negatívne overenia |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktické nasadenie | C#/Aspire | Moderné HTTP a predvolené nastavenia služieb | v poriadku | Y, MCP 2.4.0; infraštruktúrne projekty nemajú závislosť od MCP | PONECHAŤ |
| `04-PracticalImplementation/samples/java/containerapp` | Bezpečnosť obsahu | Java/LangChain4j | Moderné volania nástrojov a externý poskytovateľ bezpečnostných funkcií | v poriadku | Y, nakonfigurovaný moderný klient; poskytovateľ vyžaduje prihlasovacie údaje | PONECHAŤ |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktické servery | JavaScript, TypeScript, Python | Moderné nástroje/zdroje/výzvy | v poriadku | Y, 2.4.0 / 2.3.0 | PONECHAŤ |
| `04-PracticalImplementation/pagination` | Stránkovanie | Python | Obmedzený výpis a kurzory | v poriadku | Y, spoločná sada Python 2.3.0 | PONECHAŤ |
| `05-AdvancedTopics/samples` a koreňový requirements | Spoločná pokročilá sada | Python | Explicitné rukoväte, vyžiadanie cez MRTR, priebeh, priamy poskytovateľ, frontový prenos | v poriadku | Y, 2.3.0 | PONECHAŤ; podporu jazykov rozšíriť samostatne |
| `05-AdvancedTopics/mcp-root-contexts` | Explicitný kontext | Spoločná sada Python | Explicitné argumenty/zdroje a autorizované rukoväte, nie funkcia Roots | v poriadku | Y, 2.3.0 | PONECHAŤ: užitočná náhrada je už k dispozícii |
| `05-AdvancedTopics/mcp-sampling` | Generovanie cez priameho poskytovateľa | Spoločná sada Python | Responses API poskytovateľa, nie protokol Sampling | v poriadku | Y, 2.3.0 | PONECHAŤ: náhrada odporúčaná registrom |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERNÝ chránený server | v poriadku | Y, 2.2.0 / 2.1.0 | PONECHAŤ |
| `05-AdvancedTopics/web-search-mcp` | Vyhľadávanie na webe | Spoločná sada Python | Nástroje vyhľadávania a priame volania poskytovateľa | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrácia agenta | Python/notebook | Lokálny mostík MCP a hranica cloudu | v poriadku | Y, spoločná verzia 2.3.0; živá služba neoverená | PONECHAŤ |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hosťovaný agent | Poskytovateľ/sady SDK agentov | Schválenie externého toolboxu a vyhľadávanie nástrojov | v poriadku | Bez priameho SDK servera MCP; externý protokol neoverený | PONECHAŤ, výslovne zachovať upozornenia týkajúce sa verzie služby |
| `06-CommunityContributions/samples/python` | Príspevok CSV | Python | Moderné nástroje a obmedzený vstup CSV | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenáre včasného zavádzania | Python | Moderné nástroje a testy izolované od poskytovateľa | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `08-BestPractices/samples/python` | Osvedčené postupy | Python | Overovanie nástrojov, obmedzené správanie, moderné metadáta | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `08-BestPractices/reliability-sidecars/python` | Bočný modul spoľahlivosti | Python, bez závislosti od MCP | Opakovanie na úrovni aplikácie a idempotencia | v poriadku | Bez SDK pre prenos; použiteľné spolu s modernými servermi | PONECHAŤ |
| `09-CaseStudy/docs-mcp/solution/python` | Vyhľadávanie v dokumentácii | Python | Moderné nástroje dokumentácie a študijné plány | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentácia editora | Konfigurácia hostiteľa | Externý server vo VS Code | v poriadku | Externý hostiteľ/správanie servera neoverené | PONECHAŤ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` a koreňový pyproject | Laboratóriá pracovných postupov | Python | Prehliadač/počasie/nástroje GitHub, vyhľadávanie, explicitné schválenia | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `11-MCPServerHandsOnLabs/solution` a requirements-test | Databáza/Laboratóriá RAG | Python | Moderné nástroje, MRTR, zastarané volanie protokolového zaznamenávania | zastarané | Y, 2.3.0 | MIGROVAŤ výpisy protokolov do stderr a aktualizovať závislé kontroly/dokumentácie. **Hotové vo vrstve 1:** `sales_summary` protokoly do stderr cez `logging`; test prenosu, päť súborov README laboratórií a `VALIDATION.md` aktualizované (pozri výsledky) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Anglický výkladový text | Učebné osnovy | Dokumentácia a vložené úryvky | Aktuálne vysvetlenia a historické/odkazy na zastaranie | v poriadku | Na úryvky použiť tabuľku SDK príslušného vlastníka | MIGROVAŤ zvyšné odporúčania/iba navigačné; zachovať správne upozornenia |
| `01-CoreConcepts/mcp-2026-07-28.md` | Čo sa zmenilo | Historické porovnanie | Zámerné príklady pred zmenou/a po nej v prenosovom protokole | v poriadku | Nie je to spustiteľná zastaraná ukážka | PONECHAŤ; nikdy neodstraňovať |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historické podklady | Dokumentácia | Staršie revízie a zaznamenané obmedzenia | v poriadku | Nie sú to spustiteľné ukážky | ZACHOVAŤ históriu; doplniť aktuálne výsledky |
| `translations/**`, `translated_images/**` | Vygenerované učebné osnovy | Vygenerované kópie | Staršie odkazy na protokol vrátane anglických lekcií, ktoré už boli odstránené | zastarané/odstránené odkazy | Z preloženého textu nevyvodzovať podporu SDK | PONECHAŤ bez zmien; znovu vygenerovať z dotknutých anglických zdrojov |

V tomto úvodnom inventári nie sú potvrdené žiadne ukážky LEGACY s nepodporovaným SDK.
Nepridávajte falošný banner LEGACY pre SDK schopné moderných funkcií len preto, že spustenie zlyhá
na tomto počítači. Chýbajúca podpora funkcie patrí do tabuľky nedostatkov.

## Prehľad odstránení

Vrstva 2 odstraňuje z podkladu vrstvy 1 nasledujúce súbory. Cesty nižšie sú
historické záznamy, nie odkazy na súbory, ktoré už neexistujú. Chránená lekcia
„Čo sa zmenilo“ a vygenerované preklady zostávajú nezmenené.

| Skutočne odstránená alebo ponechaná oblasť | Dôvod | Čo ju nahrádza |
| --- | --- | --- |
| ODSTRÁNIŤ `03-GettingStarted/02-client/client_example_rust.rs` | Zastaraný životný cyklus; duplikuje spustiteľného moderného klienta Rust a nemá samostatný manifest/ani testovací vstupný bod; odkazuje na neexistujúci sprievodný server | [Moderné riešenie Rust](../03-GettingStarted/02-client/solution/rust/README.md); lekcia o klientovi tento odkaz zachováva a pridáva poznámku o náhrade |
| ODSTRÁNIŤ `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Prenos MRTR je moderný, ale Sampling zostáva zastaraný; porovnanie s priamym poskytovateľom duplikuje existujúci výklad generovania | [Klienti modelu s priamym poskytovateľom](../03-GettingStarted/03-llm-client/README.md), [priame generovanie](../05-AdvancedTopics/mcp-sampling/README.md), a [vyžiadanie cez MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ODSTRÁNIŤ `03-GettingStarted/14-sampling/solution/README.md` a `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Priradenie produktu opakuje tú istú zastaranú funkciu a závisí od odstráneného pomocného nástroja poskytovateľa | [Náhradná poznámka v lekcii](../03-GettingStarted/14-sampling/README.md); žiadne duplicitné priradenie ani nefunkčný odkaz na budúcu ukážku |
| ODSTRÁNIŤ časti návodu a úryvky z `03-GettingStarted/14-sampling/README.md` | Starý text nesprávne tvrdil, že MRTR robí Sampling aktuálnym | Krátka náhradná poznámka na existujúcej trase, s priamym poskytovateľom/aktuálnym vyžiadaním a normatívnymi odkazmi na zastaranie/v protokole zmien |
| ODSTRÁNIŤ `03-GettingStarted/tests/python/test_sampling.py`; nahradiť iba kontroly ochrany nezávislé od konkrétnych funkcií | Katalóg špecifický pre ukážku/kontroly poskytovateľa už nemajú priradenú ukážku; odstránenie nesúvisiacich kontrol pokračovania by znížilo pokrytie | [Testovacia pomôcka na vyžiadanie](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regresné testy MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), a existujúce [testy priameho poskytovateľa](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` zachováva väzbu na overený predmet |
| Samostatné Roots/Názvy priečinkov lekcií Sampling v Module 05 | Nie sú kandidátmi na odstránenie: obsah už učí explicitný kontext/priame API | Ponechať aktuálne náhrady a spresniť poznámky o zastaraní |
| Nástroj aplikácie Apps s názvom `ping` | Nie je to odstránené RPC jadra; bežné `tools/call` názvy určuje aplikácia | Ponechať funkcie Apps; upraviť alebo premenovať iba v prípade potreby, aby sa predišlo zámene |

Celkovo bolo odstránených 15 súborov: výpis Rust, 13 súborov s kódom/dokumentácie
pre lekciu 14 a testovací súbor Sampling. Trasa lekcie zostáva krátkou poznámkou.
Verzie SDK sa nezmenili; odstránenie dvoch zastaraných manifestov nie je aktualizácia verzie.

Opravy prichádzajúcich navigačných odkazov zahŕňajú koreňovú stránku `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, lekcie o klientovi a pokročilom serveri, Apps
navigáciu, dokumentáciu spoločných testov Python a aktuálny `changelog.md`
vstupný bod. Odkazy na audit v historickom protokole zmien/zostávajú ako história, nie ako aktívne
odkazy alebo pokyny. `.github/samples.json` už neregistruje žiadnu z
odstránených ukážok, kontroly úryvkov dokumentácie už neočakávajú bloky Python
v náhradnej poznámke a regresné testy výberu CI odmietajú vyradené koreňové cesty.

Integrita pokračovania, uplynutie platnosti, väzba na žiadosť/a volajúceho a identické opakovanie
zostávajú pokryté prostredníctvom vyžiadania v skutočnom SDK. Testovacia pomôcka nie je
nová ukážka nedostatku, produkčný systém schvaľovania ani náhrada za vrstvu 3.

## Mapa učebných osnov

Jazyky označujú spustiteľný zdrojový kód alebo predvádzané úryvky, nie preklady.
Modul 03 bežne podporuje Python, TypeScript, C#, Java a Rust; jeho kalkulačka JavaScript
je tiež plnohodnotným príkladom. Modul 05 pozostáva prevažne z Pythonu a Java
OAuth a Python/C# pre hosťovaných agentov. Chýbajúce jazyky nižšie neznamenajú zlyhanie SDK.

| Modul/lekcia | Koncepty | Jazyky alebo forma |
| --- | --- | --- |
| 00 Úvod; slovník pojmov | Hostitelia, klienti, servery, terminológia | Koncepčné |
| 01 Základné koncepty; čo sa zmenilo | Nástroje/zdroje/výzvy, metadáta, vyhľadávanie, historické rozdiely | Python, JavaScript, C#, úryvky Java; diagramy migrácie |
| 02 Zabezpečenie; bezpečnostné opatrenia; osvedčené postupy a rýchla referenčná príručka | Hranice autorizácie, vkladanie pokynov, dôvera, rozsahy | Koncepty, ukážka CIMD v TypeScript |
| 02 Azure Content Safety a sprievodca implementáciou | Hranica bezpečnostnej funkcie poskytovateľa | Koncepty prepojené s praktickými ukážkami |
| 03.01 Prvý server | Nástroje a prenosy | Python, TypeScript, C#, Java, Rust |
| 03.02 Klient | Vyhľadávanie, výpis nástrojov/volanie | Python, TypeScript, C#, Java, Rust |
| 03.03 Klient LLM | Priama integrácia poskytovateľa riadená klientom | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konfigurácia hostiteľa | JSON a odkazy na spustiteľné servery |
| 03.05 Stdio | Prenos lokálnym procesom, disciplína stderr | Python, TypeScript, C# |
| 03.06 Streamovanie HTTP | Bezstavové HTTP, priebeh viazaný na požiadavku | Python, C#, Java, Rust |
| 03.07 Sada nástrojov | Hostiteľ/experimenty s modelmi | Zadanie v Pythone a pokyny pre hostiteľa |
| 03.08 Testovanie | Overenia prenosu a simulované poskytovatele | Spoločné sady Python, Node, C#, Java, Rust |
| 03.09 Nasadenie | Bezstavové nasadenie a autorizácia | Koncepčné |
| 03.10 Pokročilé | Nízkoúrovňové nástroje a overovanie | Python, TypeScript |
| 03.11 Jednoduché overovanie | Bearer/prístupové tokeny JWT, rozsahy | Python, TypeScript |
| 03.12 Hostitelia | Konfigurácia špecifická pre hostiteľa | JSON a pokyny |
| 03.13 Inspector | Vyhľadávanie a spúšťanie nástrojov, ladenie | Príkazy Inspector |
| 03.14 Poznámka o náhrade Sampling | Odkazy na priameho poskytovateľa a vyžiadanie; zastaraný návod bol odstránený vo vrstve 2 | Iba referencia; bez spustiteľnej ukážky Sampling |
| 03.15 Apps | Zdroj UI, nástroje, hostiteľ v sandboxe | Iba TypeScript |
| 03.16 Foundry Toolbox | Nástroje externého toolboxu | Python; vyžaduje cloud |
| 03.17 Bezstavové jadro | Vyhľadávanie, metadáta, explicitné rukoväte, poslucháče s cyklickým rozdeľovaním, súkromné nápovedy vyrovnávacej pamäte | Python, TypeScript, C# |
| 03.18 Vstup s viacerými kolami | Vyžiadanie, rozhodnutia používateľa, chránený stav, ID opakovania, limity prehrávania | Python, TypeScript, C# |
| 03 Kalkulačky | Implementácie nástrojov, chyby, moderné kontroly prenosu | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktická implementácia; stránkovanie | Nástroje/zdroje/výzvy, bezpečnosť obsahu, nasadenie, stránkovanie | Python, TypeScript, JavaScript, C#, Java; stránkovanie v Pythone |
| 05.01 Integrácia | Hranice poskytovateľov | Spoločný Python |
| 05.02 Multimodalita | Typovaný obrázok/zvuk/textový obsah | Spoločný Python |
| 05.03 OAuth | Moderný MCP chránený cez OAuth | Java/Spring AI |
| 05.04 Explicitný kontext | Povolené argumenty, URI zdrojov, expirovateľné rukoväte | Spoločný Python |
| 05.05 Smerovanie | Smerovanie aplikácie; pokyny k hlavičkám | Spoločný Python; bez spustiteľnej brány hlavičiek |
| 05.06 Priame generovanie | Priame API poskytovateľa, rozpočty, spracovanie zlyhaní | Spoločný Python |
| 05.07 Škálovanie | Repliky a stav aplikácie | Koncepcia; bez spustiteľného príkladu s round-robin |
| 05.08 Zabezpečenie | Autorizácia pre každú operáciu | Odkazy a odporúčania pre Python |
| 05.09 Vyhľadávanie na webe | Nástroje založené na poskytovateľovi | Python |
| 05.10 Streamovanie v reálnom čase | Obmedzený priebeh/zrušenie | Zdieľaný Python; bez spustiteľného príkladu odberu |
| 05.11 Vyhľadávanie v reálnom čase | Dopyty zohľadňujúce kontext | Zdieľaný Python |
| 05.12 Entra | Identita a autorizácia | Odporúčania; hranica cloudu |
| 05.13 Integrácia agenta Foundry | Most MCP a izolácia poskytovateľov | Python/poznámkový blok |
| 05.14 Inžinierstvo kontextu | Rozpočty kontextu a vyhľadávanie | Zdieľaný Python |
| 05.15 Vlastný transport | Fronta v procese prenášajúca skutočné správy MCP | Python |
| 05.16 Funkcie protokolu | Zisťovanie, vyžiadanie MRTR, priebeh, rady týkajúce sa vyrovnávacej pamäte | Zdieľaný Python |
| 05.17 Protivní agenti | Zdieľané nástroje, protichodné úlohy uvažovania | Zdieľaný Python |
| 05.18 Hostovaný agent | Zisťovanie súpravy nástrojov, schvaľovanie, vyhľadávanie nástrojov | Python, C#; vyžaduje sa cloud |
| 06 Komunita | Návrh príspevkov a ohraničené nástroje CSV | Python |
| 07 Včasné prijatie; servery Microsoft | Kompromisy scenárov a hranice/služieb | Scenáre Pythonu a koncepčné odporúčania |
| 08 Osvedčené postupy; postranné vozidlá spoľahlivosti | Validácia, opakovania, idempotencia, zrušenie | Python |
| 09 Register prípadových štúdií | Produkčné vzory a upozornenia | Koncepcia |
| 09 Azure DevOps/YouTube | Externá automatizácia a schvaľovanie zápisu | Koncepcia/externé |
| 09 API Management | Brána API na nástroj | Externé/odporúčania pre cloud |
| 09 Docs MCP, scenáre 1 – 3 | Vyhľadávanie, študijné plány, integrácia editora | Python a konfigurácia hostiteľa |
| 09 Publora | Vzdialené publikovanie a autorizácia | Odporúčania pre externú službu |
| 09 Cestovné agentúry | Orchestrácia agentov | Odporúčania pre externú ukážku |
| 10 Laboratórium 1 | Modely a hostitelia | Konfigurácia súpravy nástrojov |
| 10 Laboratórium 2 | Nástroje prehliadača a klient modelu | Python |
| 10 Laboratórium 3 | Server počasia a Inspector | Python |
| 10 Laboratórium 4 | Autorizované GitHub/Automatizácia VS Code | Python |
| 11.00 Úvod | Integrácia databázy | Zdieľané maloobchodné riešenie v Pythone |
| 11.01 Architektúra | Úložisko/hranice poskytovateľov | Zdieľané maloobchodné riešenie v Pythone |
| 11.02 Zabezpečenie | Autorizácia predajní a viacerých nájomníkov | Zdieľané maloobchodné riešenie v Pythone |
| 11.03 Nastavenie | Závislosti a lokálne služby | Python, SQL, kontajnery |
| 11.04 Databáza | Schéma, zabezpečenie riadkov, vektory | SQL |
| 11.05 Server MCP | Moderný životný cyklus a MRTR | Python |
| 11.06 Nástroje | Ohraničené maloobchodné dopyty | Python |
| 11.07 Sémantické vyhľadávanie | Hranica vkladania a vyhľadávanie | Python, PostgreSQL/pgvector |
| 11.08 Testovanie | Integrácia protokolu a databázy | Python |
| 11.09 VS Code | Konfigurácia lokálneho hostiteľa | JSON |
| 11.10 Nasadenie | Chránená vzdialená hranica | Odporúčania; lokálna ukážka používa stdio |
| 11.11 Monitorovanie | Protokoly aplikácie a metriky | Python; protokolovanie protokolu vyžaduje migráciu |
| 11.12 Osvedčené postupy | Autorizácia, spracovanie zlyhaní, prevádzka | Zdieľané riešenie v Pythone |
| 12 Nástroje; 12.01 Aplikácia Copilot | Nastavenie hostiteľa a schvaľovanie nástrojov | Konfigurácia a odporúčania |

## Analýza nedostatkov

P1 je základný server/správnosť klienta a nahradenie odstráneného výučbového obsahu.
P2 zahŕňa voliteľné rozšírenia, prevádzkovú hĺbku a podporu ďalších jazykov.
P3 predstavuje doplnkovú pedagogiku. Navrhované cesty nie sú odkazmi, kým nebudú existovať.
Vyhľadávanie zdrojov v celom úložisku nenašlo žiadny výslovne spustiteľný `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ani schému JSON `2020-12` cvičenie.
Implicitná podpora SDK nie je to isté ako lekcia, ktorá túto funkciu precvičuje.

| koncept | je momentálne pokrytý? (kde) | medzera | navrhovaná ukážka | cieľový modul | jazyky | priorita (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Bezstavové požiadavky a explicitné identifikátory | [03.17](../03-GettingStarted/17-stateless-core/README.md), pridané vo vrstve 3 | Uzavreté pre tri jazyky; distribuované uchovávanie stavu je mimo rozsahu | Zdieľané úložisko aplikácie, explicitný identifikátor košíka, dva poslucháče, bez afinity | 03 | Python, TypeScript, C# | P1 |
| Zisťovanie a výber verzie | [03.17](../03-GettingStarted/17-stateless-core/README.md), pridané vo vrstve 3 | Uzavreté pre tri jazyky; presné verzie Pythonu sú overené v CI | Skutočné zisťovanie STDIO, chyby nepodporovanej úvodnej verzie, obnovenie HTTP, klienti SDK iba pre modernú verziu | 03 | Python, TypeScript, C# | P1 |
| Vyžiadanie MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), pridané vo vrstve 3 | Uzavreté pre tri jazyky; presné verzie Pythonu sú overené v CI | Necitlivý používateľský vstup, prijatie/odmietnutie/zrušenie, chránený stav, presná ozvena a nové ID | 03 | Python, TypeScript, C# | P1 |
| Náhrada Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), pridané vo vrstve 3 | Uzavreté pre tri jazyky | Kľúče dokumentov zo zoznamu povolených položiek ako bežné argumenty; bez ľubovoľných ciest alebo možnosti Roots | 03 | Python, TypeScript, C# | P1 |
| Náhrada Sampling | Priami klienti poskytovateľov v 03.03; generovanie v 05.06; [poznámka o náhrade](../03-GettingStarted/14-sampling/README.md) | Uzavreté opätovným použitím a novými odkazmi na používateľský vstup naprieč jazykmi/kontextové odkazy | Žiadna duplicitná ukážka obsahu Sampling; MRTR neruší zastaranie Sampling | 03 a 05 | Existujúci klienti Python, TypeScript, C#, Java, Rust | P1 |
| Odbery zmien | Text v lekciách/o streamovaní | Žiadny spustiteľný voliteľný stream, potvrdenie, označovanie oznámení ani čistenie pri odpojení | `mcp-subscriptions` | 05 | Python, TypeScript, C# po overení zdrojov | P2 |
| Rozšírenie Tasks | Text lekcie základných konceptov a migrácie | Žiadny spustiteľný trvalý životný cyklus úlohy:/získať/aktualizovať/zrušiť | `mcp-tasks` s explicitným vyjednaním rozšírenia a terminálnymi chybami | 05 | Python, TypeScript, C# po overení zdrojov; potvrdená medzera v rozšíreniach moderného klienta Java 2.2 | P2 |
| Aplikácie MCP | Spustiteľný server TypeScript/hostiteľ v 03.15 | Python/C# parita a matica hostiteľov | Rozšíriť existujúcu lekciu, nie vytvárať ďalšiu kópiu v TypeScripte | 03.15 | Python, C# iba po overení rozhraní API SDK rozšírenia | P2 |
| Rozsah vyrovnávacej pamäte a smerovacie hlavičky | [03.17](../03-GettingStarted/17-stateless-core/README.md) kontroly brány a prenosu | Konzistentnosť hlavičiek/Súkromné rady s TTL nula sú pokryté; izolácia zásahov do vyrovnávacej pamäte je stále odložená | Bez implementácie vyrovnávacej pamäte ani tvrdenia o otestovanom opätovnom použití jej obsahu | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry a stderr | Zapisovače do stderr a text o monitorovaní | Žiadne cvičenie šírenia kontextu trasovania; maloobchodné riešenie stále vydáva zastarané protokolové záznamy | `mcp-observability`, explicitný `_meta` kontext a zachytávanie stderr | 05 | Python, TypeScript, C# po overení zdrojov | P2 |
| Posilnenie autorizácie | Ukážka CIMD v TypeScripte a testy vydavateľa | Parita ďalších jazykov; nemožno predpokladať, že externá autorizačná služba bola otestovaná | Rozšíriť existujúcu lekciu autorizácie namiesto jej duplikovania | 02 | Python, C# po overení podpory SDK pre autorizáciu | P2 |
| Úplná podpora JSON Schema 2020-12 | Bežné generované schémy | Žiadna zameraná ukážka `$defs`/`$ref`/kompozície a výstupu, ktorý nie je objektom | `mcp-json-schema` s lokálnym riešením odkazov a obmedzeniami validácie | 05 | Python, TypeScript, C# po overení zdrojov | P2 |
| Pred/po migrácii | Chránená lekcia 01 o tom, čo sa zmenilo | Žiadny spustiteľný rozdiel migrácie vedľa seba | Pridať komentovaný rozdiel do existujúcej lekcie po overení príkladov náhrady | 01 | Najprv Python; neobnovovať zastarané odporúčania | P3 |

## Plán overenia a dôkazy

**Inventarizácia dokončená:** úplná kontrola sledovaných súborov, manifestov SDK, mapy tém v angličtine,
porovnanie s oficiálnou špecifikáciou a kontroly podpory v poznámkach k vydaniu.
**Dôkazy o vykonaní vrstvy 1:** zaznamenané v
[Výsledky vrstvy 1](#layer-1-outcomes-migration-pr). Ukážky, ktoré vrstva 1 nezmenila,
neboli znovu spustené a predchádzajúce tvrdenia o testovaní úložiska nie sú aktuálnymi
dôkazmi.

Počiatočné preskúmanie prostredia našlo iba spúšťač Pythonu z Windows Store, žiadne príkazy
Node/npm/Java/Maven/Rust v PATH a spúšťač .NET bez nainštalovaného
nahláseného SDK. Pokus o inventarizáciu Pythonu nespustil proces Pythonu a
bol zastavený; dokončená inventarizácia namiesto toho použila PowerShell/pre .NET.
Po konkrétnych zlyhaniach spôsobených chýbajúcimi nástrojmi skúste izolované zriadenie nástrojov bez
zmeny zdieľaných nastavení počítača. Nepripisujte nedostupnosť prostredia
sandboxu ani nesprávne neoznačujte ukážku ako LEGACY.

Pre každý zmenený alebo/nový záznam ukážky: presná verzia SDK/a prostredia, príkaz zostavenia/a testovania,
návratový kód, chyby verzie protokolu, metadáta požiadavky,/rady týkajúce sa `resultType`vyrovnávacej pamäte,
jej sprístupnené funkcie a výsledok Inspector 2.17.0. Pri upozorneniach na zastaranie test zlyhá.
V prípade surového HTTP overte povinné hlavičky a neprítomnosť stavu relácie protokolu.
Hranice poskytovateľov mockujte iba v testoch; kontroly živých poskytovateľov vykazujte osobitne.
Ukončite každý proces spustený na účely overenia.

Spustite kontrolu cieľov odkazov a fragmentov v angličtine aj prekladoch
a odlíšte existujúce chyby v prekladoch od regresií. Súbory prekladov
nemožno opravovať ručne. Dostupnosť externých odkazov je samostatná sieťová
kontrola; syntaktická kontrola Markdownu pomocou grep-u nie je kontrolou odkazov.
Netvrďte, že neexistujú nefunkčné odkazy, pokiaľ niektorá kategória zostáva neskontrolovaná alebo neúspešná.

## Výsledky vrstvy 1 (PR migrácie)

Dátum: 2026-12-04. Vetva `leestott-migrate-samples-mcp-2026-07-28`.

### Vykonané zmeny

| Cesta | Zmena | Dôvod |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` protokoly `sales_summary row_count=<n>` prostredníctvom Pythonu `logging` (stderr) namiesto `ctx.session.send_log_message` | Možnosť protokolu Logging je od 2026-07-28 zastaraná; pomocná funkcia SDK vyvolala `MCPDeprecationWarning` (4 upozornenia pri základnom spustení) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Volania `logging.basicConfig(level=logging.INFO)` v vstupnom bode testovacieho servera | Zviditeľniť riadok stderr v teste prenosu |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` prípravok zachytáva stderr; `test_wire_mrtr_and_stderr_logging` overuje, že neexistuje `notifications/message` aj pri `io.modelcontextprotocol/logLevel: info`, overuje riadok stderr a potvrdzuje, že opakovanie neodosiela oznámenie protokolu o zázname | Nahrádza overenie, že dorazí oznámenie protokolu o zázname |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Text lekcie teraz uvádza, že prevádzkové záznamy sa zapisujú do stderr a oznámenia protokolu o zázname sa nevydávajú; `08-Testing` zobrazuje príkaz `-W error` pytest | Zachovať konzistentnosť anglických lekcií s kódom |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Aktualizované riadky a podsekcia „opätovné overenie 2026-12-04“ | Zaznamenať odchýlku a dôkazy |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` uvádza 2026-07-28 (bolo 2025-11-25) | Zastarané označenie; kód už používal `serveStdio` s `legacy: "reject"` |
| `changelog.md` | Nová položka „4. decembra 2026“ | Konvencia úložiska pre významné zmeny |

### Aktualizácie verzií SDK

Žiadne. Všetky manifesty už zodpovedajú cieľovým verziám uvedeným v AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 s adaptérom Node 2.1.2, C# 2.4.0 na net10.0, SDK Java
2.2.0 so Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Minimálne podporované verzie v tabuľke SDK
vyššie sa uvádzajú samostatne a nič nebolo vrátené na staršiu verziu.

### Overené vstupné body (statická kontrola, zmena nie je potrebná)

| Oblasť | Dôkaz | Výsledok |
| --- | --- | --- |
| TypeScript/klienti JavaScriptu | `versionNegotiation` pripnutí na 2026-07-28 | Moderné; bez zmeny |
| TypeScript/servery stdio JavaScriptu | `serveStdio(..., { legacy: "reject" })` | Moderné; bez zmeny |
| TypeScript/servery HTTP JavaScriptu | `createMcpHandler` transport na požiadavku | Moderné; bez zmeny |
| C# | Každý klient nastavuje `McpClientOptions { ProtocolVersion = "2026-07-28" }`; servery HTTP používajú `WithHttpTransport(o => o.Stateless = true)` | Moderné; bez zmeny |
| Java | Každý import je `io.modelcontextprotocol.modern.*`; servery Spring AI vyberajú `MODERN` | Moderné; bez zmeny |
| Servery stdio v Rust (`01-first-server/solution/rust`, `samples/rust`) | Volajú `.serve(stdio())` ale prepíšu `supported_protocol_versions()` na `[V_2026_07_28]` iba. V rmcp 3.12.1 `serve_server_with_ct_inner` odpovedá `server/discover`, prijíma prvú požiadavku s úplným vloženým `_meta`a odmieta `initialize` pretože `negotiate_protocol_version` nenájde žiadnu verziu s nadviazaním spojenia. Upozornenie v inventarizácii `serve()` sa vzťahuje na stranu klienta. | Moderné podľa kontroly zdrojového kódu; **NEOVERENÉ vykonaním** (nebolo zriadené prostredie Rust; nebol zmenený žiadny súbor Rust) |
| Python `docs_client.py` | Predvolené je `PROTOCOL_VERSION` so skutočným `send_discover`; `--legacy-server` je voliteľné pre explicitný externý endpoint, vypíše upozornenie na stderr a pre pribalenú ukážku sa odmietne | Zámerná možnosť kompatibility; bez zmeny |
| Python `ClientSession(*streams)` v `05-AdvancedTopics/samples/queue_transport.py` | Spustené s `python -W error`: zisťovanie uvádza 2026-07-28, `tools/list` a `tools/call` úspešne skončia s kódom ukončenia 0 | Moderné; bez zmeny |
| Osirelé `client_example_rust.rs`, priečinky vzoriek lekcie 14 | Nedotknuté | Patria do vrstvy odstránenia |

### Dôkazy o validácii

Hostiteľské runtime prostredia boli pripravené v izolovanom priečinku relácie; nebolo zmenené žiadne zdieľané
prostredie. Python 3.13.17 (oficiálny balík NuGet), Node 26.14.0
(overené pomocou SHA-256 oproti oficiálnemu balíku `SHASUMS256.txt`) a npm 11.21.3.

| Kontrola | Príkaz (z uvedeného priečinka) | Výsledok |
| --- | --- | --- |
| Základný stav Labs pred opravou | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` v `11-MCPServerHandsOnLabs/solution` | 39 úspešných, 1 preskočený, 4 `MCPDeprecationWarning` z `server.py:99` |
| Filter zachytí starý kód | Rovnaký príkaz so starým `server.py` obnoveným | 4 zlyhali |
| Labs po oprave | Rovnaký príkaz | 39 úspešných, 1 preskočený, bez upozornení (záverečné spustenie 2026-12-04 16:42 UTC) |
| Inštalácia a kompilácia Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Žiadne nefunkčné požiadavky; kód ukončenia 0 |
| Zostavenie TypeScript stdio | `npm ci` potom `npm run build` v `03-GettingStarted/05-stdio-server/solution/typescript` | Kód ukončenia 0 |
| Drôtový test TypeScript stdio | Surové JSON-RPC cez stdio | `server/discover` vracia `resultType: "complete"` s `supportedVersions: ["2026-07-28"]`; `tools/list` a `tools/call` úspešne skončia; `ping` a `initialize` vrátia -32601; stdout obsahuje iba JSON-RPC |
| Inspector pre TypeScript stdio | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` a `tools/call` | Úspešné |
| Ukážka prenosu frontu | `python -W error queue_transport.py` v `05-AdvancedTopics/samples` | Kód ukončenia 0 |
| Lint Markdownu | `markdownlint-cli2` na 7 zmenených súboroch Markdown v porovnaní so základnou verziou | 351 nálezov pred aj po zmene; žiadne nové nálezy (všetky už existovali, najmä MD013/MD022/MD032 v starých `changelog.md` záznamoch) |
| Lokálne odkazy a fragmenty | Skript nad 7 zmenenými súbormi Markdown | Skontrolovaných 80 lokálnych odkazov, 0 chýbajúcich, 0 neplatných fragmentov |

### NEOVERENÉ položky a blokátory

- **Databázové testy Labs.** Jeden test sa preskočí, pretože `TEST_DATABASE_URL` nie je nastavené. Nebolo dostupné živé PostgreSQL/ani pgvector.
- **Lokálna `httpx2` verzia.** `requirements-test.txt` pripína verziu 2.17.0; jediný dostupný index (je zastaraný proxy server balíkov Microsoft) končí pri verzii 2.16.2 a `files.pythonhosted.org` z tohto hostiteľa zlyháva pri nadväzovaní TLS spojenia. Lokálna testovacia sada Labs sa spustila s verziou 2.16.2. Nepoužili sa žiadne príznaky na obídenie TLS ani globálne inštalácie. **Aktualizácia upstream CI oznámená koordinátorom:** [úloha Linux Labs vrstvy 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) nainštalovala presnú verziu `mcp==2.3.0` a `httpx2==2.17.0`; `python -m pytest -q` vrátila výsledok `39 passed, 1 skipped in 3.00s` na `2026-12-04T16:51:34.6614726Z`. Tým sa vyriešilo spúšťanie Labs offline s presnou verziou v CI, nie obmedzenie lokálneho zrkadla.
- **Inspector pre server Labs.** Pre túto zmenu sa nespúšťal znova; predchádzajúce zaznamenané spustenie je uvedené v `VALIDATION.md`. Drôtový test stdio overuje rovnaké správanie.
- **Webový režim Inspector.** Inspector 2.17.0 predvolene používa éru staršieho protokolu, takže jednorazové spustenia CLI voči serverom podporujúcim iba moderný protokol sa odmietnu, pokiaľ sa neodovzdá `--protocol-era modern` . Existujúce `npm run inspector` skripty a súbory README sa nezmenili; používatelia vyberú modernú éru v používateľskom rozhraní. Zaznamenané iba ako pozorovanie.
- **Pripnutie verzie TypeScript stdio.** `serveStdio` pripína spojenie k verzii prvého požiadavku. Neplatný `protocolVersion` ako prvý požiadavok vráti -32022, ale iná verzia po platnom prvom požiadavku sa neodmietne. Zodpovedá to poznámke o migrácii TypeScript SDK 2.4.0 a nejde o chybu ukážky.
- **Vrstvou 1 sa nespúšťali:** ukážky Java, C# a Rust (nebol pripravený JDK,/Maven, .NET SDK ani nástrojový reťazec Rust a žiadny z týchto kódov sa nezmenil), spolu s testovacími sadami ukážok, ktorých sa vrstva 1 nedotkla. Nepovažujte to za medzery v podpore ani za stav LEGACY.
- **Základný stav odkazov v repozitári (nahlásený koordinátorom).** Skontrolovalo sa 8 375 sledovaných súborov Markdown a 36 470 kandidátov na lokálne ciele, pričom sa odfiltrovalo 56 falošne pozitívnych výsledkov v inline kóde. Chýbajúce lokálne ciele: angličtina 0, vygenerované preklady 2 413 (napríklad `translations/ar/01-CoreConcepts/README.md:71` do `./mcp-2026-07-28-release-candidate.md`, a `translations/ar/02-Security/README.md:492` do `./mcp-security-best-practices-2025.md`). Tieto odkazy existovali už pred touto prácou a nemožno ich upravovať ručne. Externé odkazy HTTP (54 630 výskytov) a 973 odkazov s fragmentmi sa nekontrolovalo, preto sa netvrdí, že „v celom repozitári nie sú žiadne nefunkčné odkazy“.

### Klasifikované výnimky grep

Zámerne sa nevytvára grep, ktorý by nenašiel ani jednu zhodu. Zostávajúce výskyty mimo
chránenej migračnej lekcie sú:

- Negatívne tvrdenia, že `Mcp-Session-Id` chýba: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, a testy Java a Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, ktorý potvrdzuje, že `ping` a `logging/setLevel` sa odmietajú.
- Historický alebo vysvetľujúci `2025-11-25` text v `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` a `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lekcia 14 `sampling_callback` a `03-GettingStarted/tests/python/test_sampling.py` boli prítomné vo vrstve 1; obe sa odstraňujú vo vrstve 2.
- Všetok `translations/` obsah, ktorý sa generuje znova namiesto úpravy.

### Anglické súbory, ktorých preklady treba znova vygenerovať

Prekladá sa iba Markdown. `translations/` sa nezmenil.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Zmeny mimo Markdownu (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) a táto pracovná správa nevyžadujú opätovné generovanie.

## Výsledky vrstvy 2 (PR na odstránenie)

Dátum: 2026-12-04. Vetva `leestott-mcp-invalid-sample-removals`.
Základ: `leestott-migrate-samples-mcp-2026-07-28` na
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Záznam [o odstránení](#removal-ledger) uvádza každé skutočné odstránenie a jeho
náhradu. Žiadna aktualizácia SDK, nová ukážka učebného programu ani ručná úprava prekladu.

### Dôkazy o validácii odstránení

Lokálne runtime prostredie: izolovaný CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, a httpx2 **2.16.2**.
Verzia poskytovateľa je diagnostická náhrada, nie verzia
OpenAI 3.61.0 pripnutá v repozitári; pozri obmedzenie nižšie. Žiadny manifest sa nevrátil na staršiu verziu.
Node 26.14.0 spúšťa priamo cachovaný spúšťač Inspector 2.17.0, pričom
`MCP_CATALOG_PATH` je obmedzené na artefakty relácie, nie na domovský priečinok používateľa.
Všetky nižšie uvedené príkazy sa spúšťajú z koreňového priečinka repozitára, ak nie je uvedené inak.

| Kontrola | Príkaz alebo dôkaz | Výsledok |
| --- | --- | --- |
| Cielené nadväzujúce/regresné testy autentifikácie | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 úspešných za 4,20 s; bez upozornení |
| Zachovaná testovacia sada Pythonu pre modul 03 | Rovnaké príznaky upozornení s `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 úspešných za 39,72 s; skutočné stdio SDK/HTTP, hranica priameho poskytovateľa simulovaná, bez upozornení |
| Zber testov, závislosti, syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 zhromaždených; žiadne nefunkčné požiadavky; kód ukončenia 0 |
| Výber testovacej sady a register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 úspešných; vybratých 30 spustiteľných koreňových priečinkov testovacích sád; žiadny koreňový priečinok vyradenej ukážky |
| Existujúca aktuálna náhrada MRTR | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Kód ukončenia 0; `Protocol: 2026-07-28 complete`, sedem nástrojov, výsledky zdroja/a výzvy, `beginner brief about weather`, tri pozorovania |
| Inspector, testovacia prípravka | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; opakovať s `--method tools/call --tool-name list_records` | Vypíše `record` a `list_records`; vráti prázdny zoznam, `isError: false`; kód ukončenia 0 |
| Inspector, zachovaný server MRTR | Rovnaký `tools/list` príkaz s `05-AdvancedTopics/samples/advanced_server.py` | Sedem aktuálnych nástrojov; kód ukončenia 0. Interaktívne vyžiadanie otestoval klient SDK/testov, nie toto volanie CLI |
| Všetky lokálne anglické odkazy a kotvy | Iba na čítanie `md_link_audit.py --english` z relácie vrstvy 1, so správou JSON v tejto relácii | 177 anglických súborov Markdown, 1 696 lokálnych odkazov, 0 chýbajúcich cieľov, 0 neplatných fragmentov; 1 061 externých odkazov sa nenačítalo |
| Lokálne ciele v celom repozitári | Vložený/referenčný audit PowerShell koordinátora po príprave odstránení | 8 372 súborov Markdown, 36 370 kandidátov na lokálne ciele, v angličtine 0 chýbajúcich; vo vygenerovaných prekladoch 2 468 chýbajúcich |
| Chránené súbory a odstránenia | `git diff --cached --exit-code` pre preklady, preložené obrázky, lekciu o zmenách a obe náhradné lekcie modulu 05; kontroly existencie súborového systému pre všetky odstránené cesty | Chránený obsah nezmenený; odstránené ciele chýbajú |

Zachované pokrytie: priebežné `input_required` a dokončené výsledky, zisťovanie,
tipy pre vyrovnávaciu pamäť, chyby nepodporovanej verzie, chýbajúca schopnosť vyžiadania,
pozmenený/exspirovaný stav, zmenené argumenty, opätovné použitie s nesprávnym nástrojom, autentifikovaná
väzba na predmet, prijatý/odmietnutý/zrušený vstup a totožné opakovanie.
Surové opakovania autorizácie teraz používajú nové ID JSON-RPC. Existujúce negatívne
tvrdenia na úrovni protokolu o odstránených hlavičkách/metód zostávajú zachované.

### Zostávajúce obmedzenia odstránení

- **Lint Markdownu neprešiel čisto.** Predvolený `markdownlint-cli2` v desiatich
  zmenených súboroch Markdown hlási 757 nálezov oproti 747 v základnej verzii vrstvy 1
  Iba MD013 (dĺžka riadka 80 stĺpcov) sa vyskytuje na pridaných riadkoch, najmä v
  požadovaných inventárnych/tabuľkách s dôkazmi; žiadne nové zlyhania pravidiel nesúvisiacich s dĺžkou.
  Repozitár odporúča primeranú dĺžku, nie pevný limit. Existujúce
  formátovanie sa v rámci tejto vrstvy odstraňovania neprepisovalo.
- **Presná lokálna súprava závislostí: NEOVERENÉ.** Nakonfigurovaný proxy server balíkov
  má OpenAI iba do verzie 3.60.0, takže inštalácia nezmenenej
  `openai==3.61.0` požiadavky zlyhá. Priame pripojenie k PyPI zlyhá pri nadväzovaní TLS spojenia na
  `files.pythonhosted.org`. Testovacie spustenie so 47 testami používa diagnostickú verziu OpenAI 3.60.0;
  nepotvrdzuje presnú verziu poskytovateľa. Nepoužilo sa nezabezpečené obídenie TLS,
  zmena nastavenia zdieľaného počítača ani zmena verzie pripnutej v repozitári.
- **Vygenerované preklady treba znova vytvoriť.** 2 468 chýbajúcich lokálnych
  cieľov tvorí základných 2 413 plus **55 nových zastaraných odkazov**:
  `translations/<language>/03-GettingStarted/02-client/README.md` stále odkazuje
  na `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Anglický zdrojový kód klienta teraz odkazuje na spustiteľné riešenie. Znova vygenerujte
  všetkých 55 náprotivkov namiesto ručných úprav alebo ponechania nepravého kódu ako náhrady.
- **Rozsah kontroly odkazov.** Regulárny audit celého repozitára nenačítava svojich 54 491
  kandidátov na externé odkazy ani neoveruje svojich 981 kandidátov s fragmentmi.
  Samostatný anglický audit overuje lokálne fragmenty Markdownu, nie všetky
  preložené kotvy ani úplne vykreslenú lokalitu. Počty kandidátov sa líšia od
  počtov v úvodnom audite, pretože falošne pozitívne výsledky v inline kóde sa filtrujú skôr.
  Ide o nulový počet nefunkčných lokálnych odkazov v angličtine, nie o nulu v celom repozitári.
- **Runtime prostredia nezmenených ukážok.** Rust, Java a C# sa lokálne nespúšťali;
  príslušné SDK nie je nainštalované a ich zdrojový kód sa nezmenil.
  Volania živého poskytovateľa a autorizácia v cloude zostávajú **NEOVERENÉ** bez
  prihlasovacích údajov. Nová prípravka slúži iba na testovanie; nejde o novú lekciu pripravenú na nasadenie.
- **Doslovné tvrdenie, že grep nič nenájde, sa zámerne neuvádza.** Odstránené názvy funkcií
  sa zachovali v negatívnych testoch, historických záznamoch, vysvetleniach ukončenia podpory,
  chránenej lekcii What's Changed, nemenných prekladoch a názve nástroja
  Apps. Aktívne implementácie vzorkovania v lekcii 14 boli odstránené; názvy
  neboli zakryté s cieľom umelo dosiahnuť nulový počet zhôd.

### Anglické zdroje na opätovné generovanie vrstvy 2

Opätovne vygenerujte tieto zmenené anglické zdroje v nižšie uvedených
vygenerovaných jazykoch; neupravujte ručne preložené súbory:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Zosúlaďte alebo odstráňte zastarané vygenerované náprotivky týchto odstránených zdrojov
prostredníctvom pracovného postupu pre preklady:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Táto pracovná správa a konfiguračný súbor/fixture a/testovacie súbory Markdown
nevyžadujú opätovné generovanie prekladov. Existujúce vygenerované odkazy môžu zostať zastarané
až do spustenia tohto pracovného postupu; v tomto PR sa netvári, že sú opravené.

### Žiadosť o vyčistenie prekladov: zablokovaná

V následnej požiadavke sa žiadalo odstránenie zastaraných prekladov. Kontrola sledovaných ciest
našla **165 skutočne osirelých preložených súborov**: tri odstránené anglické cesty README
majú náprotivky vo všetkých 55 vygenerovaných jazykoch.
Všetkých 55 preložených koreňových súborov README pre lekciu 14 má anglický zdroj (teraz
náhradnú poznámku), rovnako ako 55 klientskych lekcií obsahujúcich zastarané odkazy na Rust
. Týchto 110 súborov treba znovu vygenerovať, nie odstrániť celé.

Zdokumentovaný pracovný postup Co-op Translator v tejto vetve nie je k dispozícii:
`.github/workflows/` obsahuje iba `samples-ci.yml`. Aktuálny zoznam pracovných postupov v repozitári
neobsahuje ani pracovný postup na vyčistenie prekladov. V dôsledku toho/nebolo možné spustiť automatické vyčistenie. Nepoužili sa žiadne ručné úpravy
vygenerovaných súborov ani obchádzka pomocou skriptu na ich odstraňovanie.
Správcovia repozitára musia obnoviť schválený proces prekladov, aby zosúladili
165 osirelých súborov a znovu vygenerovali dotknuté zdroje; toto PR netvrdí, že sa tak stalo.
Vrstvu 3

## Výsledky (PR s funkciami)

Dátum: 2026-12-04. Nové ukážky používajú existujúce verzie cieľových závislostí v repozitári, nie
ich znižovanie na minimálne verzie pri prvotnej podpore. Vygenerované preklady sa neupravujú.

### Ukážka bezstavového jadra

Pridaná [03.17](../03-GettingStarted/17-stateless-core/README.md) v jazykoch Python,
TypeScript a C# so servermi a klientmi SDK. Dva nezávislé HTTP listenery
zdieľajú ohraničené úložisko v procese; tretí listener preposiela požiadavky cyklicky.
Tým sa overujú handles zdieľané medzi listenermi, nie trvalé úložisko v samostatných procesoch.
Všetky listenery počúvajú iba na loopback rozhraní. Verejné prihlasovacie údaje určené na výučbu nie sú skutočným
overením totožnosti a `clientInfo` nikdy neposkytuje vlastníka.

| Implementácia | Nové verzie | Dôkazy o zostavení/a spustení | Inspector 2.17.0, moderný STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Päť testov prešlo v Python 3.13.17 s `-W error`; lokálny httpx2 mal verziu 2.16.2, preto je overenie HTTP s presnou verziou **NEOVERENÉ** | `tools/list` a `tools/call create_basket` prešlo v rovnakom diagnostickom prostredí |
| TypeScript | modulárny klient/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; päť testov prešlo v Node 26.14.0 | `tools/list` a `tools/call create_basket` prešlo |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | Zostavenie s SDK 10.0.404: nula upozornení/chýb; päť testov prešlo | `tools/list` a `tools/call create_basket` prešlo |

Príkazy sú v súbore README každého jazyka. Spoločný testovací ovládač zo štandardnej knižnice
spúšťa skutočné implementácie SDK a zaznamenáva skutočnú HTTP komunikáciu klientov
SDK. Overuje vyhľadávanie, metadáta v každej požiadavke, zodpovedajúce smerovacie
hlavičky, `complete`, súkromné/tipy pre zoznam nástrojov s nulovou TTL a stabilné poradie nástrojov,
nepodporovanú verziu (`-32022`), chýbajúce metadáta (`-32602`), nesúlad
pomenovanej hlavičky (`-32020`), pokračovanie medzi replikami, zamietnutie nesprávneho vlastníka, nepovolené
kľúče dokumentov, idempotentné pridávania a odmietnutie na hranici lokálneho HTTP.
Nové procesy STDIO samostatne overujú odmietnutie verzie pri otvorení.

Kontrola odhalila chybu v bráne TypeScript, ktorú zakrývala normalizácia hlavičiek v testovacom záznamníku.
Priame segmentované požiadavky reprodukovali chybu HTTP 500 pred opravou.
Brána teraz odstraňuje prichádzajúcu `Transfer-Encoding` hlavičku
spolu s `Content-Length` pred preposlaním jej vyrovnávacej pamäte s telom pomocou `fetch`.
Spoločný test medzi replikami odosiela skutočné segmentované požiadavky na vytvorenie a pokračovanie
priamo cez všetky tri brány, bez záznamníka.

Obnovenie presne pripnutých závislostí Pythonu zlyhalo cez nakonfigurovaný proxy server, pretože končí
pri httpx2 2.16.2. Zabezpečený opakovaný pokus cez PyPI našiel verziu 2.17.0, no zlyhalo TLS
spojenie s files.pythonhosted.org. Verzie sa neznížili a overovanie TLS
sa nevypínalo. Následne prešlo CI s presne pripnutými verziami, ako je zaznamenané nižšie. Protokoly vypínania C v Inspectore# zahŕňajú
zrušenie jeho automatického odberu; príkazy skončia s kódom nula.
Nejde o upozornenie na ukončenie podpory ani o lekciu s testovanými odbermi.

### Ukážka s viacerými výmenami

Pridaná [03.18](../03-GettingStarted/18-multi-round-trip/README.md) v rovnakých troch
jazykoch s rovnakými verziami SDK/a prostredia. Nástroj iba na čítanie `preview_note` žiada
o nezáväznú voľbu štýlu. Python a/TypeScript zobrazujú explicitné opakovania požiadaviek;
C# používa obslužnú funkciu vstupu v SDK. Všetci klienti čakajú na rozhodnutie.

| Implementácia | Ochrana stavu a spracovanie oprávnení | Dôkazy o zostavení/a spustení | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, náhodný kľúč, väzba na volajúceho/požiadavky, TTL desať minút; explicitná brána oprávnenia formulára | Päť testov prešlo s `-W error`; lokálna verzia httpx2 2.16.2 znamená, že presné overenie verzie 2.17.0 je **NEOVERENÉ** | Vyhľadávanie v modernom STDIO a `tools/list` prešlo |
| TypeScript | podpísaný kodek SDK, náhodný kľúč, väzba na volajúceho/metódu, overená téma nástroja/a TTL; SDK kontroluje každú novú požiadavku na vstup | Zostavenie prešlo; päť testov prešlo | Vyhľadávanie v modernom STDIO a `tools/list` prešlo |
| C# | Dočasná časovo obmedzená ochrana údajov, väzba na volajúceho/metódu/a/tému nástroja; explicitná výnimka pre oprávnenie | Zostavenie: nula upozornení/chýb; päť testov prešlo | Vyhľadávanie v modernom STDIO a `tools/list` prešlo |

Pokrytie zahŕňa surové `input_required` a `complete` výsledky, chýbajúce oprávnenie formulára/iba s URL,
opätovnú kontrolu oprávnenia pri ďalšej výzve, prijatie,/odmietnutie/zrušenie, neplatný
štýl, chýbajúcu odpoveď, zmenený stav, uplynutie platnosti, iného volajúceho/alebo tému a
bezpečné opakovanie prehratia ukážky iba na čítanie. Testujú sa skutoční klienti SDK cez
STDIO aj HTTP vrátane odmietnutia a/zrušenia/nerozpoznaného vstupu. Zaznamenaná HTTP
komunikácia dokazuje nové ID pri opakovaní, presnú ozvenu stavu, nezmenené argumenty,
`inputResponses`, oprávnenia formulára, metadáta a smerovacie hlavičky.
Spustenia Inspectora overujú iba vyhľadávanie, **nie** interaktívne dokončenie.

Python a C# odmietajú chýbajúce oprávnenie formulára pri každom volaní nástroja. TypeScript
kontroluje novú požiadavku na vstup; úplný výsledok po už existujúcej odpovedi
nevyžaduje ďalšiu kontrolu oprávnenia vstupu. Žiadny jazyk nepovažuje integritu stavu za
vynútenie jednorazového použitia. Tokeny TypeScriptu sú podpísané, nie šifrované. Všetky kľúče
sú lokálne pre proces; netvrdí sa, že sa testovala produkčná identita, trvalé úložisko nonce, distribuovaná
služba kľúčov ani externý poskytovateľ.

### Zostávajúce nedostatky a hranice overenia

- Implementácia P1 a zhoda v primárnych jazykoch sú zabezpečené. Presné spúšťanie závislostí Pythonu
  zostáva blokované miestnym prostredím, nejde o nedostatok SDK;
  následne prešlo Linux CI s presne pripnutými verziami pre obe nové ukážky Pythonu.
  Linux CI vrstvy 2 samostatne nainštalovalo mcp 2.3.0 a prešlo 47 spoločných testov
  ([spustenie 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  nejde o dôkaz pre tieto nové ukážky ani pre httpx2 2.17.0.
- Odbery P2, Tasks, šírenie OpenTelemetry, pokročilé skúšky JSON Schema,
  izolácia zásahov do vyrovnávacej pamäte a ďalšie jazykové verzie overovania totožnosti/Apps sú odložené.
  Príklady TypeScriptu Apps/a CIMD sa neduplikujú.
  Obmedzenie rozšírenia moderného klienta v Java 2.2 zostáva samostatne
  potvrdeným nedostatkom v poznámkach k vydaniu; nevyvodzovali sa žiadne nové tvrdenia o nepodporovaných SDK.
- Obe skupiny sú zaregistrované v existujúcom mechanizme CI pre ukážky. Zmeny spoločného
  ovládača vyberajú všetkých šesť ukážok; testy konkrétnej lekcie vyberajú
  zodpovedajúce tri jazykové varianty. Sada testov výberu prešla 53 testami.
- Všetkých osem nových súborov README prešlo kontrolou markdownlint-cli2 0.24.2 s vypnutým MD013,
  pretože tento repozitár nevyžaduje pevný limit dĺžky riadka. Dokumentácia závislostí je
  `node_modules` vylúčená.
- Anglické lokálne ciele a fragmenty nadpisov sa kontrolujú oddelene od
  externých URL a vygenerovaných prekladov. Audit zdrojov pripravených na potvrdenie skontroloval
  185 anglických súborov a 1 748 lokálnych odkazov: žiadne chýbajúce ciele ani nesprávne
  fragmenty; 1 087 externých odkazov sa nenačítavalo. Dostupnosť externých HTTP odkazov a
  oprava vygenerovaných prekladov zostávajú **NEOVERENÉ** ; naďalej platí blokovanie vyčistenia vrstvy 2.
  Netvrdí sa, že v celom repozitári nie sú žiadne nefunkčné odkazy.
- Opakovaná kontrola vzorov sledovaných súborov naďalej nachádza historické vysvetlenia,
  negatívne testy, existujúci obsah z dôvodu kompatibility a vygenerované preklady.
  Nové servery neimplementujú odstránené operácie; tvrdenia o ich neprítomnosti v
  spoločnom ovládači sú zámerné. Historický inventár sa nevymazal s cieľom
  umelo vytvoriť doslovne nulový počet zhôd.

### Následné riešenie bezpečnosti

Pri triedení otvorených problémov sa nenašiel žiadny bežný otvorený problém nahlasujúci bezpečnostnú chybu.
Upozornenia Dependabot 1599/a 1601 identifikujú `python-dotenv==1.2.1` v riešeniach klienta modelu Python
a obmedzeného overovania totožnosti. Samostatné potvrdenie pripína obe závislosti na 1.2.2,
prvé opravené vydanie pre
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Šesť cielených testov klienta modelu a/overovania totožnosti prešlo pri upozorneniach považovaných za chyby.
Tieto ukážky načítavajú súbory dotenv; nepoužívajú zasiahnuté API na prepisovanie z bezpečnostného upozornenia,
preto sa netvrdí, že sú ukážky zneužiteľné.

Aktuálne kontroly GitHubu hlásia, že upozornenia 1599/a 1601 sú stále otvorené, kým sa táto oprava nedostane do predvolenej
vetvy a nevykoná sa nové skenovanie. Upozornenia 1602/a 1603 sú teraz opravené po tom, ako sa odstránenie v lekcii 14
dostalo do main; 1310 je už opravené. Žiadne upozornenia neboli zrušené ručne.

Záverečné obnovenie npm odhalilo aj dve tranzitívne `cross-spawn` upozornenia v
oboch nových súboroch zámku TypeScriptu: kritické
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
a závažné [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Obe sa týkajú vyriešenej verzie 7.0.6 a sú opravené vo verzii 7.1.0. Klienti ukážok
spúšťajú pevne určené spustiteľné súbory namiesto prijímania ľubovoľných príkazov;
zistenie v závislosti neznamená, že sa preukázalo zneužitie ukážky.

Nakonfigurovanému zrkadlu npm chýba verzia 7.1.0 a priame TLS spojenie s registrom npm zlyhalo.
Podľa existujúcej konvencie lekcie 3.05 teraz oba nové manifesty prepíšu závislosť
`cross-spawn` na archív vydania 7.1.0 z upstreamu s nemenným potvrdením
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Anotovaný tag vydania bol overený
cez GitHub; podpis tagu nebol overený pomocou GPG. npm vygenerovalo záznamy v súbore zámku a
kontrolné súčty SHA-512 a `npm ci` overilo archív. `npm ls cross-spawn`
V každej ukážke sa teraz uvádza iba verzia 7.1.0. Obe zostavenia a všetkých desať testov TypeScriptu
opäť prešlo. Verzie SDK MCP sa nezmenili.

Následný `npm audit --json` pokus zlyhal s HTTP 429 na nakonfigurovanom proxy serveri auditu.
Po dosiahnutí tohto limitu požiadaviek sa duplicitný audit druhej ukážky
nespúšťal. Preto je nové úplné spustenie npm audit **NEOVERENÉ**, a netvrdí sa, že neexistujú žiadne zraniteľnosti;
konkrétne rozsahy oboch upozornení a opravená verzia z upstreamu boli
nezávisle overené pomocou GitHubu.

### Dôkazy z CI po otvorení PR s funkciami

[Spustenie 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
sa úspešne dokončilo pri revízii `271314b463f09e460101b68ab10130c1373491f5`,
pred samostatnou následnou aktualizáciou cross-spawn. Všetkých šesť nových úloh ukážok prešlo.
Úloha Pythonu bezstavovej ukážky `145239511138` nainštalovala `httpx2==2.17.0` a prešlo v nej
päť testov za 5.978s; úloha MRTR `145239511018` nainštalovala rovnakú presnú verziu a
prešlo v nej päť testov za 9.536s. Tým sa potvrdzuje spúšťanie s presnou verziou pre tieto
nezmenené zdroje Pythonu bez zatajovania obmedzenia miestneho zrkadla.
Spoločná úloha Pythonu `145239515462` nainštalovala dotenv 1.2.2 a prešlo v nej 47 testov.
Následné zmeny TypeScriptu týkajúce sa iba závislostí sa znova zostavili a otestovali
lokálne; tento skorší beh CI nie je dôkazom pre ich konečné súbory zámku.

### Anglické zdroje na opätovné generovanie vrstvy 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

pracovná správa a kód/konfigurácie/testovacie súbory nevyžadujú preklad.
Vrstva odstraňovania už bola zlúčená cez PR 1353; PR pre túto funkciu smeruje do vetvy main
bez prebaseovania alebo opätovného zahrnutia týchto odstránení.

## Oddelenie PR a opätovné generovanie prekladov

1. `chore(samples): migrate to MCP spec 2026-07-28`: tento súpis, zostávajúce
   migrácie, závislé testy/dokumentácia a skutočné dôkazy o overení.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: odstránenia v schválenom rozsahu
   odstránenia, poznámky k náhradám, odkazy a registrácie testovacích súborov; uveďte dôvody.
3. `feat(samples): add MCP 2026-07-28 samples`: najprv vzorky P1, jeden commit na
   novú vzorku, spustiteľná jazyková parita a potom P2, len ak je podporovaná a overená.

Každé PR musí obsahovať príslušné tabuľky, skutočné zmeny verzií (vrátane
„žiadne“, ak sa už verzie pripnutých závislostí zhodujú), dôkazy o vykonaní, nevyriešené nedostatky a
presné anglické súbory, pre ktoré treba opätovne vygenerovať preklady.
Neskoršie PR závisia od predchádzajúcej vrstvy; nezlučujte nový obsah skôr, než bude
vrstva odstraňovania skontrolovaná. Nezlučujte žiadne PR automaticky.

Skutočný zoznam anglických zdrojových súborov pre vrstvu 1 nájdete v časti
[Výsledky vrstvy 1](#english-files-needing-translation-regeneration); zoznam vrstvy 2 nájdete v časti
zoznam [Výsledky vrstvy 2](#english-sources-for-layer-2-regeneration).
Vrstva 3 musí pridať vlastný `git diff --name-only` zoznam. Zodpovedajúce vygenerované
jazyky sú: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Opätovné generovanie môže byť potrebné aj pre anglické migrácie, ktoré predchádzajú tejto snímke:
2 896 zodpovedajúcich prekladov stále obsahuje terminológiu protokolu. Toto číslo je
upozornenie v súpise, nie dôkaz, že všetky tieto preklady sú nesprávne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->