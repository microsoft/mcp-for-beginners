# Inventár migrácie MCP 2026-07-28

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Dátum inventára:** 2026-12-04.
**Základná verzia:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stav:** inventár s migráciou na vrstve 1, odstránením na vrstve 2 a výsledkami ukážok na vrstve 3;
nejde o potvrdenie dokončenia v celom repozitári.
Výsledky (migrácie) vrstvy 1 sú zaznamenané v časti
[Výsledky vrstvy 1](#layer-1-outcomes-migration-pr). Skutočné odstránenia sú zaznamenané
v [registri odstránení](#removal-ledger) a
[Výsledky vrstvy 2](#layer-2-outcomes-removal-pr). Nové spustiteľné príklady a
zostávajúce nedostatky sú zaznamenané v časti [Výsledky vrstvy 3](#layer-3-outcomes-feature-pr).

## Rozsah a metodika

Pred úpravou ktoréhokoľvek súboru v repozitári sa vymenovalo všetkých 13 887 sledovaných ciest.
V textových súboroch vrátane všetkých sledovaných prekladov sa vyhľadávali výrazy týkajúce sa požadovanej
verzie, životného cyklu, Roots, Sampling, Logging, prenosu, úloh a priebehu
vzoriek. Manifesty závislostí sa inventarizovali nezávisle od výskytu kľúčových slov.
Inventár odhalil 77 manifestov, 160 anglických položiek lekcií/ukážkových README alebo modulov
vo formáte Markdown, 156 anglických súborov zodpovedajúcich starým alebo novým výrazom protokolu a
2 896 zodpovedajúcich preložených súborov v 55 jazykových adresároch.
Ide o počty súborov, nie o počty nefunkčných ukážok.

Vyhľadávanie zahŕňalo `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, úložiská relácií,
smerovanie podľa trvalého priradenia, `roots/list`, `list_roots`, `listRoots`, spätné volania pre roots/zmenové
oznámenia, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, odbery zdrojov, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, ako aj priebeh od klienta k serveru.
Súbor rozšírení zahŕňal aj zápisníky, skripty, manifesty a súbory zámkov.

Väčšina ukážok bola portovaná už v predchádzajúcich zmenách. Výskyt slova nie je
dôkazom používania starého správania na úrovni prenosu. Napríklad negatívne testy overujú, že odstránená
hlavička chýba; lekcia Apps obsahuje bežný nástroj s názvom `ping`; a Java
používa `initialize` na generovanie kľúča. Nič z toho nie je udržiavacie spojenie protokolu.

## Autoritatívne zdroje a rozdiely oproti požiadavke

Pred klasifikáciou ukážok si prečítajte:

- [Záverečný zoznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Register zastaraných funkcií](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Článok o kandidátovi na vydanie](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Zastarané funkcie Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Existujúca lekcia o migrácii](../01-CoreConcepts/mcp-2026-07-28.md)
- [Záverečné pravidlá verzovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Záverečné pravidlá MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Rozšírenie Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Požadovaná skupina funkcií | Overený stav a dôsledky pre implementáciu |
| --- | --- |
| Nadviazanie spojenia, hlavička relácie protokolu, udržiavacie spojenie protokolu | Odstránené z moderného jadra; zachovajte negatívne testy a zámernú dokumentáciu kompatibility, nie aktívne odporúčané používanie. |
| Možnosti Roots, Sampling a Logging | Zastarané, nie odstránené; najskoršie možné odstránenie je revízia z 2027-07-28 alebo neskoršia. Nezavádzajte ich v nových príkladoch. |
| Náhrada za Sampling | Normatívny register odporúča priame rozhrania API poskytovateľov. MRTR mení spôsob doručovania stále zastaraného obsahu Sampling; nemení Sampling na aktívnu, nezastaranú funkciu. Uprednostňujte existujúce príklady s priamym poskytovateľom. |
| Elicitation | Používajte MRTR. Konečné `inputRequests` hodnoty obsahujú `method` a `params`; nekopírujte zastaraný formát z článku o kandidátovi na vydanie `type`/`schema` . |
| Náhrada za Roots | Používajte explicitné argumenty nástrojov, URI zdrojov alebo konfiguráciu servera. Vložená požiadavka Roots je podporou kompatibility, nie preferovaným novým návrhom. |
| Metadáta požiadavky | Verzia protokolu a možnosti klienta sú povinné; identita klienta sa ODPORÚČA, ale NIE JE POVINNÁ. V týchto príkladoch odosielajte identitu. Nejde o overenie totožnosti. |
| Zisťovanie a smerovanie HTTP | Implementujte zisťovanie; metódu a verziu protokolu zrkadlite v hlavičkách HTTP. `Mcp-Name` sa vzťahuje na pomenované operácie, nie bez rozdielu na každé RPC. |
| Výsledky a nápovedy vyrovnávacej pamäte | Bežné výsledky jadra používajú `complete`; MRTR používa `input_required`. Dokončené zisťovanie, ktoré možno ukladať do vyrovnávacej pamäte,/zoznam/výsledky čítania vyžadujú `ttlMs` a `cacheScope`; nie každý výsledok možno ukladať do vyrovnávacej pamäte. |
| Úlohy | Rozšírenie zavádza `resultType: "task"`. Zachovajte ho namiesto toho, aby ste všetky odpovede nútili používať `complete`. Použite get/update/cancel; odstránené operácie výsledkov list/nie sú náhradou. |
| Oznámenia a streamovanie | Pri zmenách používajte odbery odpovedí POST, ktoré si klient výslovne aktivoval. Priebeh sa posiela zo servera klientovi a je viazaný na požiadavku. Samostatný GET ani prehratie udalostí/po obnovení pripojenia. |
| Záznamy | Uprednostňujte zaznamenávanie cez jazykové nástroje do stderr a OpenTelemetry. Zaznamenávanie protokolom na úrovni požiadavky zostáva zastaraným správaním na zaistenie kompatibility, nie novým príkladom pozorovateľnosti. |
| Autorizácia a schémy | Pred uplatnením kódu overte prítomnosť vydavateľa; viažte poverenia na vydavateľa; uprednostňujte CIMD/pred registráciou cez DCR. Používajte skutočnú podporu JSON Schema 2020-12 vrátane lokálnych odkazov a obmedzenej validácie. |
| Audit doslovných nulových výskytov | Nie je zlučiteľné so zachovaním prekladov, požadovanej historickej správy o migrácii/a upozornení, negatívnych testov a platných vložených obsahov pre kompatibilitu. Uveďte surové zhody a klasifikujte každú výnimku; nemažte užitočné testy ani neupravujte históriu s cieľom dosiahnuť nulu. |

Tvrdenie registra zastaraných funkcií, že žiadne funkcie neboli odstránené, *podľa
zásad životného cyklu* nepopiera spätne nekompatibilné odstránenia v zozname zmien.
Rozhodujúca je záverečná špecifikácia, nie historický článok o kandidátovi na vydanie.

## Podpora SDK

Poznámky k vydaniu sa overovali namiesto odvodzovania podpory protokolu z hlavnej
verzie. Minimálna podporovaná verzia a testovaný/cieľ uzamknutý v repozitári sú dve odlišné veci.
Ponechajte súčasné ciele vyžadované súborom [AGENTS.md](../AGENTS.md), namiesto
zníženia verzie už migrovaných ukážok na prvé vydanie s podporou.
Žiadna ukážka nie je LEGACY len preto, že chýba lokálny kompilátor alebo zrkadlo balíkov.

| SDK | Prvá stabilná podpora doložená poznámkami k vydaniu | Existujúci cieľ repozitára | Upozornenia |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Použite `MCPServer` a moderný `Client`; skontrolujte skutočný prenos pri zisťovaní. |
| TypeScript/modulárne SDK pre JavaScript | [jadro 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) a zodpovedajúce modulárne balíky | 2.4.0; adaptér Node 2.1.2 | Starý monolitický/zastaraný adaptér nie je cieľom. Verzie adaptérov balíkov sú nezávislé. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Overte zisťovanie/vyjednávanie pri každej požiadavke, nielen odkazy na balíky. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Použite `io.modelcontextprotocol.modern`. V poznámkach k vydaniu je výslovne uvedené, že moderné rozšírenia klienta zatiaľ nie sú podporované. |
| Spring AI | [overené vydanie s podporou 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Explicitné `MODERN` je prítomné v konfiguráciách servera. Najskoršie vydanie s podporou nebolo nezávisle overené. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` samotné stále používa starý životný cyklus; použite explicitný životný cyklus zisťovania. |
| Inspector | [aktuálna stabilná verzia 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Toto vydanie obsahuje opravy zabezpečenia. Nenahrádzajte ho staršou predvolenou verziou zo zrkadla. |

## Inventár ukážok a rozhodnutia

Cesty so zloženými zátvorkami označujú súrodenecké priečinky, nie ďalšie nepreskúmané projekty.
`ok` znamená, že v statickom inventári sa nenašlo aktívne zakázané používanie; vykonanie
zostáva **NEOVERENÉ** až do zaznamenania nižšie. Podporovaná verzia SDK neznamená
tvrdenie, že je implementované každé voliteľné rozšírenie. Spoločné testovacie manifesty dedia SDK svojej nadradenej ukážky; príklady používajúce iba cloudové SDK nie sú SDK servera MCP.
Spoločné testovacie manifesty dedia SDK svojej nadradenej ukážky; príklady používajúce iba cloudové SDK nie sú SDK servera MCP.

| súbor/priečinok | lekcia | jazyk/SDK | použité funkcie | stav (odstránené/zastarané/v poriadku) | podporuje SDK verziu 2026-07-28? (ÁNO/NIE + verzia) | rozhodnutie (MIGROVAŤ / ODSTRÁNIŤ / LEGACY / PONECHAŤ) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Zabezpečenie | modulárne SDK pre TypeScript | Moderné HTTP, CIMD, kontroly vydavateľa, explicitná kompatibilita DCR | v poriadku | ÁNO, 2.4.0 | PONECHAŤ |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Prvý server | C#, Spring AI, Python, Rust, TypeScript | Zisťovanie, nástroje, stdio/HTTP, metadáta | v poriadku | ÁNO, 2.4.0 / 2.1.0 s Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PONECHAŤ |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Moderné zisťovanie a volania kalkulačky | v poriadku | ÁNO, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PONECHAŤ |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Zoznamy klientov | C#, Java, Python, TypeScript | Moderné príklady klientov pokryté sadami testov | v poriadku | ÁNO, cieľ uzamyká nadradená sada | PONECHAŤ |
| `03-GettingStarted/02-client/client_example_rust.rs` | Osirelý zoznam klientov | Rust | Zastaraný `serve()` a neexistujúca cesta k súrodeneckej kalkulačke | odstránené | ÁNO, rmcp 3.12.1 podporuje náhradu | ODSTRÁNIŤ: dokončené vo vrstve 2; duplicitné voči spustiteľnému riešeniu v Ruste |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Klient modelu | C#, Java, Python, Rust, TypeScript | Priama integrácia poskytovateľa a odosielanie nástrojov | v poriadku | ÁNO, nadradené manifesty používajú aktuálne ciele | PONECHAŤ |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfigurácia hostiteľa | Spustenie lokálnej kalkulačky | v poriadku | ÁNO, odkazované moderné servery; podpora hostiteľa je samostatná | PONECHAŤ |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Moderný lokálny prenos | v poriadku | ÁNO, 2.4.0 / 2.3.0 | PONECHAŤ |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Aktuálny modulárny server, ale zastaraný opis balíka | v poriadku | ÁNO, 2.4.0 | MIGROVAŤ: opraviť označenie špecifikácie a overiť spustiteľný súbor. **Dokončené vo vrstve 1:** `package.json` opis teraz uvádza 2026-07-28; overené zostavenie, surový prenos stdio a Inspector 2.17.0 (pozri výsledky) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Priebeh viazaný na požiadavku a bezstavové volania | v poriadku | ÁNO, 2.4.0 / 2.3.0 | PONECHAŤ |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Moderný klient, MODERN server, priebeh | v poriadku | ÁNO, 2.2.0 / Spring AI 2.1.0 | PONECHAŤ |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Explicitné zisťovanie, bezstavové HTTP | v poriadku | ÁNO, 3.12.1 | PONECHAŤ |
| `03-GettingStarted/07-aitk/solution` | Zadanie s toolkitom | Zoznam v Pythone | Nástroj kalkulačky na odmocninu | v poriadku | ÁNO, odkazované riešenie Python 2.3.0 | PONECHAŤ |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Pokročilý server | Python/TypeScript | Schémy a nízkoúrovňové obslužné rutiny nástrojov | v poriadku | ÁNO, 2.3.0 / 2.4.0 | PONECHAŤ |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokálna autentifikácia bearer | Python/TypeScript | Chránený moderný koncový bod | v poriadku | ÁNO, 2.3.0 / 2.4.0 | PONECHAŤ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratórium JWT | Knižnice JWT, bez SDK MCP | Cvičenia na overenie tokenov | v poriadku | ÁNO prostredníctvom sprievodných moderných ukážok autentifikácie; bez samostatnej závislosti od MCP | PONECHAŤ |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autentifikácia s obmedzeným rozsahom | Python/TypeScript | Prístupové tokeny JWT a moderné nástroje | v poriadku | ÁNO, 2.3.0 / 2.4.0 | PONECHAŤ |
| `03-GettingStarted/14-sampling/code/python` | Požiadavky modelu riadené klientom | Python | Vkladanie zastaraného Sampling cez MRTR, spätné volanie poskytovateľa, porovnanie s priamym LLM | zastarané | ÁNO, 2.3.0; nejde o výnimku pre nepodporované SDK | ODSTRÁNIŤ: dokončené vo vrstve 2; prepojené náhrady s priamym poskytovateľom a elicitation |
| `03-GettingStarted/14-sampling/solution/python` | Priradenie opisu produktu | Python | Rovnaký zastaraný payload Sampling cez MRTR | zastaraný | Y, 2.3.0 | ODSTRÁNIŤ: vykonané vo vrstve 2; užitočné poznatky zachované v náhradnej poznámke |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | zdroje používateľského rozhrania, izolovaný hostiteľ, volania nástrojov aplikácie | v poriadku | Y, core 2.4.0; ext-apps 2.0.4 | PONECHAŤ; rozlišovať názov nástroja aplikácie od odstráneného RPC jadra |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Spúšťač aplikácií | obal npm | Spustiť podradený projekt | v poriadku | Y cez manifest podradeného projektu | PONECHAŤ |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK poskytovateľa | Vyhľadávanie nástrojov Toolboxu v externej službe | v poriadku | Y, MCP 2.3.0; živá služba neoverená | PONECHAŤ |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulačky | Všetkých šesť hlavných jazykov | Nástroje, vyhľadávanie, moderné prenosy | v poriadku | Y, aktuálne cieľové verzie | PONECHAŤ |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Zdieľané kontroly | C#, Node, Python | Pozitívne správanie moderných verzií a negatívne kontroly odstránených metód | v poriadku | Y, verzie určené vzorovou aplikáciou | MIGROVAŤ iba testy naviazané na zmenené/odstránené ukážky; zachovať negatívne kontroly |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktické nasadenie | C#/Aspire | Moderné HTTP a predvolené nastavenia služieb | v poriadku | Y, MCP 2.4.0; infraštruktúrne projekty nemajú závislosť od MCP | PONECHAŤ |
| `04-PracticalImplementation/samples/java/containerapp` | Bezpečnosť obsahu | Java/LangChain4j | Moderné volania nástrojov a externý poskytovateľ bezpečnostných funkcií | v poriadku | Y, nakonfigurovaný moderný klient; poskytovateľ vyžaduje prihlasovacie údaje | PONECHAŤ |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktické servery | JavaScript, TypeScript, Python | Moderné nástroje/zdroje/výzvy | v poriadku | Y, 2.4.0 / 2.3.0 | PONECHAŤ |
| `04-PracticalImplementation/pagination` | Stránkovanie | Python | Obmedzený výpis a kurzory | v poriadku | Y, zdieľaná sada testov Pythonu 2.3.0 | PONECHAŤ |
| `05-AdvancedTopics/samples` a koreňový súbor requirements | Zdieľaná pokročilá sada testov | Python | Explicitné deskriptory, vyžiadanie cez MRTR, priebeh, priamy poskytovateľ, prenos cez front | v poriadku | Y, 2.3.0 | PONECHAŤ; pokrytie ďalších jazykov rozšíriť samostatne |
| `05-AdvancedTopics/mcp-root-contexts` | Explicitný kontext | Zdieľaná sada testov Pythonu | Explicitné argumenty/zdroje a autorizované deskriptory, nie funkcia Roots | v poriadku | Y, 2.3.0 | PONECHAŤ: užitočná náhrada je k dispozícii |
| `05-AdvancedTopics/mcp-sampling` | Priame generovanie cez poskytovateľa | Zdieľaná sada testov Pythonu | Responses API poskytovateľa, nie protokol Sampling | v poriadku | Y, 2.3.0 | PONECHAŤ: náhrada odporúčaná registrom |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERNÝ chránený server | v poriadku | Y, 2.2.0 / 2.1.0 | PONECHAŤ |
| `05-AdvancedTopics/web-search-mcp` | Vyhľadávanie na webe | Zdieľaná sada testov Pythonu | Nástroje vyhľadávania a priame volania poskytovateľa | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrácia agentov | Python/notebook | Lokálny mostík MCP a hranica cloudu | v poriadku | Y, zdieľaná verzia 2.3.0; živá služba neoverená | PONECHAŤ |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hosťovaný agent | Poskytovateľ/SDK agentov | Schválenie externého Toolboxu a vyhľadávanie nástrojov | v poriadku | Bez priameho SDK servera MCP; externý protokol neoverený | PONECHAŤ, výslovne zachovať poznámky o obmedzeniach verzie služby |
| `06-CommunityContributions/samples/python` | Príspevok CSV | Python | Moderné nástroje a obmedzený vstup CSV | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenáre včasného prijatia | Python | Moderné nástroje a testy izolované od poskytovateľa | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `08-BestPractices/samples/python` | Osvedčené postupy | Python | Overovanie nástrojov, obmedzené správanie, moderné metadáta | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `08-BestPractices/reliability-sidecars/python` | Bočný modul spoľahlivosti | Python, bez závislosti od MCP | Opakovanie na úrovni aplikácie a idempotencia | v poriadku | Bez SDK drôtového protokolu; použiteľné spolu s modernými servermi | PONECHAŤ |
| `09-CaseStudy/docs-mcp/solution/python` | Načítavanie dokumentácie | Python | Moderné nástroje dokumentácie a študijné plány | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentácia editora | Konfigurácia hostiteľa | Externý server vo VS Code | v poriadku | Externý hostiteľ/správanie servera neoverené | PONECHAŤ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` a koreňový pyproject | Laboratóriá pracovných postupov | Python | Prehliadač/počasie/Nástroje GitHubu, vyhľadávanie, explicitné schválenia | v poriadku | Y, 2.3.0 | PONECHAŤ |
| `11-MCPServerHandsOnLabs/solution` a requirements-test | Databáza/Laboratóriá RAG | Python | Moderné nástroje, MRTR, zastarané volanie protokolového zaznamenávania | zastaraný | Y, 2.3.0 | MIGROVAŤ zápis do stderr a aktualizovať závislé kontroly/dokumenty. **Hotové vo vrstve 1:** `sales_summary` záznamy do stderr cez `logging`; test drôtového protokolu, súbory README piatich laboratórií a `VALIDATION.md` aktualizované (výsledky nájdete v) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Anglický výukový text | Učebné osnovy | Dokumentácia a vložené úryvky kódu | Aktuálne vysvetlenia a historické odkazy na/zastaranie | v poriadku | Pri úryvkoch kódu použiť tabuľku SDK určujúcu vlastníctvo | MIGROVAŤ zvyšné odporúčania/iba navigačné prvky; zachovať presné upozornenia |
| `01-CoreConcepts/mcp-2026-07-28.md` | Čo sa zmenilo | Historické porovnanie | Zámerné príklady pred zmenou/a po nej na úrovni drôtového protokolu | v poriadku | Nie je to spustiteľná zastaraná ukážka | PONECHAŤ; nikdy neodstraňovať |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historické podklady | Dokumentácia | Predchádzajúce revízie a zaznamenané obmedzenia | v poriadku | Nie sú to spustiteľné ukážky | ZACHOVAŤ históriu; doplniť aktuálne výsledky |
| `translations/**`, `translated_images/**` | Vygenerované učebné materiály | Vygenerované kópie | Staršie odkazy na protokol vrátane anglických lekcií, ktoré už boli odstránené | zastarané/odstránené odkazy | Z preloženého textu nevyvodzovať podporu SDK | PONECHAŤ bez zmien; znovu vygenerovať z dotknutých anglických zdrojov |

V tomto počiatočnom inventári nie sú potvrdené žiadne zastarané ukážky LEGACY s nepodporovaným SDK.
Nepridávajte falošný banner LEGACY k SDK schopnému používať moderné funkcie len preto, že spustenie zlyhalo
na tomto počítači. Chýbajúca podpora funkcie patrí do tabuľky nedostatkov.

## Zoznam odstránení

Vrstva 2 odstráni z nasledujúcich súborov základ vytvorený vo vrstve 1. Nižšie uvedené cesty sú
historické záznamy, nie odkazy na súbory, ktoré už neexistujú. Chránená lekcia
o zmenách a vygenerované preklady zostávajú nezmenené.

| Skutočne odstránená alebo zachovaná oblasť | Dôvod | Čo ju nahrádza |
| --- | --- | --- |
| ODSTRÁNIŤ `03-GettingStarted/02-client/client_example_rust.rs` | Zastaraný životný cyklus; duplikuje spustiteľného moderného klienta Rust a nemá vlastný manifest/ani testovaciu položku; odkazuje na neexistujúci susedný server | [Moderné riešenie Rust](../03-GettingStarted/02-client/solution/rust/README.md); lekcia o klientovi tento odkaz zachováva a pridáva poznámku o náhrade |
| ODSTRÁNIŤ `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Prenos MRTR je moderný, ale Sampling je stále zastaraný; porovnanie s priamym poskytovateľom duplikuje existujúce vysvetlenie generovania | [Modeloví klienti s priamym poskytovateľom](../03-GettingStarted/03-llm-client/README.md), [priame generovanie](../05-AdvancedTopics/mcp-sampling/README.md), a [vyžiadanie cez MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ODSTRÁNIŤ `03-GettingStarted/14-sampling/solution/README.md` a `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Priradenie produktu opakuje tú istú zastaranú funkciu a závisí od odstráneného pomocného prvku poskytovateľa | [Poznámka o náhrade v lekcii](../03-GettingStarted/14-sampling/README.md); žiadne duplicitné priradenie ani nefunkčný odkaz na budúcu ukážku |
| ODSTRÁNIŤ časti tutoriálu a úryvky z `03-GettingStarted/14-sampling/README.md` | Starý text nesprávne tvrdil, že MRTR robí Sampling aktuálnym | Krátka náhradná poznámka na existujúcej adrese so zmienkami o priamom poskytovateľovi/aktuálne vyžiadanie a normatívne zastaranie/odkazy na zoznam zmien |
| ODSTRÁNIŤ `03-GettingStarted/tests/python/test_sampling.py`; nahradiť iba kontroly ochrany nezávislé od konkrétnej funkcie | Katalóg špecifický pre ukážku/kontroly poskytovateľa už nemajú priradenú ukážku; odstránenie nesúvislej ochrany pokračovania by znížilo pokrytie | [Testovacia pomôcka na vyžiadanie](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [regresné testy MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), a existujúce [testy priameho poskytovateľa](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` zachováva väzbu na overenú identitu používateľa |
| Samostatná funkcia Roots/Názvy priečinkov lekcií Sampling v module 05 | Nie sú kandidátmi na odstránenie: obsah už vysvetľuje explicitný kontext/priame rozhrania API | Zachovať aktuálne náhrady a spresniť poznámky o zastaraní |
| Nástroj aplikácie Apps s názvom `ping` | Nie je to odstránené RPC jadra; bežné `tools/call` názvy definujú aplikácie | Zachovať funkčnosť Apps; objasniť alebo premenovať len v prípade potreby, aby sa predišlo zámene |

Celkovo bolo odstránených 15 súborov: výpis Rust, 13 súborov kódu/a dokumentácie lekcie 14
a testovací súbor Sampling. Cesta lekcie zostáva ako krátka poznámka.
Verzie SDK sa nezmenili; odstránenie dvoch zastaraných manifestov nie je zmena verzie.

Opravy prichádzajúcich navigačných odkazov sa týkajú koreňovej stránky `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, lekcií o klientoch a pokročilých serveroch, Apps
navigácie, dokumentácie zdieľaných testov Pythonu a aktuálnej položky `changelog.md`
vstupu. Odkazy na audit/v zozname zmien zostávajú ako história, nie ako aktívne
odkazy ani pokyny. `.github/samples.json` už neregistruje ani jednu
odstránenú ukážku, kontroly úryvkov v dokumentácii už nevyžadujú bloky Pythonu
v náhradnej poznámke a regresné testy výberu CI odmietajú vyradené koreňové cesty.

Integrita pokračovania, vypršanie platnosti, väzba na žiadosť/a volajúceho a identické opakovanie
sú naďalej pokryté skutočným vyžiadaním cez SDK. Testovacia pomôcka nie je
novou ukážkou nedostatku, produkčným systémom schvaľovania ani náhradou za vrstvu 3.

## Mapa učebných osnov

Jazyky označujú spustiteľný zdrojový kód alebo predvedené úryvky, nie preklady.
Modul 03 bežne podporuje Python, TypeScript, C#, Java a Rust; jeho kalkulačka JavaScript
je tiež plnohodnotným príkladom. Modul 05 pozostáva prevažne z Pythonu a Java
OAuth a Pythonu/C# pre hosťovaných agentov. Nižšie uvedené chýbajúce jazyky neznamenajú zlyhanie SDK.

| Modul/lekcia | Pojmy | Jazyky alebo forma |
| --- | --- | --- |
| 00 Úvod; glosár | Hostitelia, klienti, servery, terminológia | Koncepčné |
| 01 Základné pojmy; čo sa zmenilo | Nástroje/zdroje/výzvy, metadáta, vyhľadávanie, historické rozdiely | Python, JavaScript, C#, úryvky Java; diagramy migrácie |
| 02 Zabezpečenie; bezpečnostné opatrenia; osvedčené postupy a rýchla referenčná príručka | Hranice autorizácie, vloženie výzvy, dôvera, rozsahy | Pojmy, ukážka CIMD v TypeScripte |
| 02 Azure Content Safety a implementačná príručka | Hranica bezpečnostných funkcií poskytovateľa | Pojmy prepojené s praktickými ukážkami |
| 03.01 Prvý server | Nástroje a prenosy | Python, TypeScript, C#, Java, Rust |
| 03.02 Klient | Vyhľadávanie, výpis nástrojov/volanie | Python, TypeScript, C#, Java, Rust |
| 03.03 Klient LLM | Priama integrácia poskytovateľa riadená klientom | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konfigurácia hostiteľa | JSON a odkazy na spustiteľné servery |
| 03.05 Stdio | Prenos lokálnym procesom, disciplína pri používaní stderr | Python, TypeScript, C# |
| 03.06 Streamovanie HTTP | Bezstavové HTTP, priebeh obmedzený na požiadavku | Python, C#, Java, Rust |
| 03.07 Sada nástrojov | Hostiteľ/experimenty s modelmi | Priradenie v Pythone a pokyny pre hostiteľa |
| 03.08 Testovanie | Kontroly drôtového protokolu a makety poskytovateľa | Zdieľané sady testov Pythonu, Node, C#, Java, Rust |
| 03.09 Nasadenie | Bezstavové nasadenie a autorizácia | Koncepčné |
| 03.10 Pokročilé témy | Nízkoúrovňové nástroje a overovanie | Python, TypeScript |
| 03.11 Jednoduché overovanie | Bearer/prístupové tokeny JWT, rozsahy | Python, TypeScript |
| 03.12 Hostitelia | Konfigurácia špecifická pre hostiteľa | JSON a pokyny |
| 03.13 Inspector | Vyhľadávanie nástrojov, spúšťanie, ladenie | Príkazy Inspector |
| 03.14 Poznámka o náhrade Sampling | Odkazy na priameho poskytovateľa a vyžiadanie; zastaraný tutoriál odstránený vo vrstve 2 | Iba referencia; bez spustiteľnej ukážky Sampling |
| 03.15 Apps | Zdroj používateľského rozhrania, nástroje, izolovaný hostiteľ | Iba TypeScript |
| 03.16 Foundry Toolbox | Nástroje externého Toolboxu | Python; vyžaduje sa cloud |
| 03.17 Bezstavové jadro | Vyhľadávanie, metadáta, explicitné deskriptory, poslucháče s cyklickým prideľovaním, súkromné rady o vyrovnávacej pamäti | Python, TypeScript, C# |
| 03.18 Viackrokový vstup | Vyžiadanie, rozhodnutia používateľa, chránený stav, ID opakovania, limity prehrávania | Python, TypeScript, C# |
| 03 Kalkulačky | Implementácie nástrojov, chyby, moderné kontroly drôtového protokolu | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktická implementácia; stránkovanie | Nástroje/zdroje/výzvy, bezpečnosť obsahu, nasadenie, stránkovanie | Python, TypeScript, JavaScript, C#, Java; stránkovanie v Pythone |
| 05.01 Integrácia | Hranice poskytovateľov | Zdieľaný Python |
| 05.02 Multimodálne funkcie | Typovaný obrazový/zvukový/textový obsah | Zdieľaný Python |
| 05.03 OAuth | Moderné MCP chránené pomocou OAuth | Java/Spring AI |
| 05.04 Explicitný kontext | Povolené argumenty, URI zdrojov, expirovateľné deskriptory | Zdieľaný Python |
| 05.05 Smerovanie | Smerovanie aplikácie; pokyny k hlavičkám | Zdieľaný Python; bez spustiteľnej brány hlavičiek |
| 05.06 Priame generovanie | Priame API poskytovateľa, rozpočty, spracovanie zlyhaní | Zdieľaný Python |
| 05.07 Škálovanie | Repliky a stav aplikácie | Konceptuálne; bez spustiteľného príkladu round-robin |
| 05.08 Zabezpečenie | Autorizácia pre jednotlivé operácie | Odkazy a odporúčania pre Python |
| 05.09 Vyhľadávanie na webe | Nástroje využívajúce poskytovateľa | Python |
| 05.10 Streamovanie v reálnom čase | Obmedzený priebeh/zrušenie | Zdieľaný Python; bez spustiteľného príkladu odberu |
| 05.11 Vyhľadávanie v reálnom čase | Dopyty zohľadňujúce kontext | Zdieľaný Python |
| 05.12 Entra | Identita a autorizácia | Odporúčania; hranice cloudu |
| 05.13 Integrácia agenta Foundry | Most MCP a izolácia poskytovateľov | Python/notebook |
| 05.14 Inžinierstvo kontextu | Rozpočty kontextu a načítavanie | Zdieľaný Python |
| 05.15 Vlastný transport | Front v rámci procesu prenášajúci skutočné správy MCP | Python |
| 05.16 Funkcie protokolu | Zisťovanie, vyžiadanie údajov MRTR, priebeh, rady o vyrovnávacej pamäti | Zdieľané riešenie v Pythone |
| 05.17 Protivnícki agenti | Zdieľané nástroje, protichodné úlohy uvažovania | Zdieľaný Python |
| 05.18 Hostovaný agent | Zisťovanie nástrojov Toolbox, schvaľovanie, vyhľadávanie nástrojov | Python, C#; vyžaduje sa cloud |
| 06 Komunita | Návrh príspevkov a obmedzené nástroje CSV | Python |
| 07 Skoré prijatie; servery Microsoft | Kompromisy scenárov a hranice hostiteľskej/služby | Scenáre v Pythone a koncepčné odporúčania |
| 08 Osvedčené postupy; vedľajšie komponenty na zvýšenie spoľahlivosti | Validácia, opakovanie pokusov, idempotencia, zrušenie | Python |
| 09 Register prípadových štúdií | Vzory z produkcie a upozornenia | Konceptuálne |
| 09 Azure DevOps/YouTube | Externá automatizácia a schvaľovanie zápisov | Konceptuálne/externé |
| 09 API Management | Brána API na nástroje | Externé/odporúčania pre cloud |
| 09 Docs MCP, scenáre 1 – 3 | Načítavanie, študijné plány, integrácia editora | Python a konfigurácia hostiteľa |
| 09 Publora | Vzdialené publikovanie a autorizácia | Odporúčania pre externú službu |
| 09 Cestovné agentúry | Orchestrácia agentov | Odporúčania k externým ukážkam |
| 10 Laboratórium 1 | Modely a hostitelia | Konfigurácia súpravy nástrojov |
| 10 Laboratórium 2 | Nástroje prehliadača a klient modelu | Python |
| 10 Laboratórium 3 | Weather server a Inspector | Python |
| 10 Laboratórium 4 | Autorizovaný GitHub/Automatizácia VS Code | Python |
| 11.00 Úvod | Integrácia databázy | Zdieľané maloobchodné riešenie v Pythone |
| 11.01 Architektúra | Repozitár/hranice poskytovateľov | Zdieľané maloobchodné riešenie v Pythone |
| 11.02 Zabezpečenie | Autorizácia predajní a nájomníctvo | Zdieľané maloobchodné riešenie v Pythone |
| 11.03 Nastavenie | Závislosti a lokálne služby | Python, SQL, kontajnery |
| 11.04 Databáza | Schéma, zabezpečenie riadkov, vektory | SQL |
| 11.05 Server MCP | Moderný životný cyklus a MRTR | Python |
| 11.06 Nástroje | Obmedzené maloobchodné dopyty | Python |
| 11.07 Sémantické vyhľadávanie | Hranica vkladania a načítavanie | Python, PostgreSQL/pgvector |
| 11.08 Testovanie | Integrácia protokolu a databázy | Python |
| 11.09 VS Code | Konfigurácia lokálneho hostiteľa | JSON |
| 11.10 Nasadenie | Chránená vzdialená hranica | Odporúčania; lokálna ukážka používa stdio |
| 11.11 Monitorovanie | Denníky a metriky aplikácie | Python; protokolové zaznamenávanie vyžaduje migráciu |
| 11.12 Osvedčené postupy | Autorizácia, spracovanie zlyhaní, prevádzka | Zdieľané riešenie v Pythone |
| 12 Nástroje; 12.01 Aplikácia Copilot | Nastavenie hostiteľa a schvaľovanie nástrojov | Konfigurácia a odporúčania |

## Analýza nedostatkov

P1 predstavuje jadro servera/správnosť klienta a náhradu odstráneného učebného materiálu.
P2 predstavuje voliteľné rozšírenia, prevádzkovú hĺbku a dodatočnú paritu jazykov.
P3 predstavuje doplnkovú pedagogiku. Navrhované cesty nie sú odkazmi, kým nebudú vytvorené.
Vyhľadávanie v celom zdrojovom kóde repozitára nenašlo žiadny výslovný spustiteľný `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ani schému JSON `2020-12` cvičenie.
Implicitná podpora v SDK nie je to isté ako lekcia, ktorá túto funkciu precvičuje.

| koncepcia | je momentálne pokrytá? (kde) | medzera | navrhovaná ukážka | cieľový modul | jazyky | priorita (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Bezstavové požiadavky a explicitné identifikátory | [03.17](../03-GettingStarted/17-stateless-core/README.md), doplnené vo vrstve 3 | Uzavreté pre tri jazyky; distribuovaná perzistencia nie je zahrnutá | Zdieľané úložisko aplikácie, explicitný identifikátor košíka, dvaja poslucháči, bez afinity | 03 | Python, TypeScript, C# | P1 |
| Zisťovanie a výber verzie | [03.17](../03-GettingStarted/17-stateless-core/README.md), doplnené vo vrstve 3 | Uzavreté pre tri jazyky; presné verzie Pythonu overené v CI | Skutočné zisťovanie cez STDIO, chyby nepodporovanej úvodnej verzie, obnova HTTP, moderní klienti SDK בלבד | 03 | Python, TypeScript, C# | P1 |
| Vyžiadanie údajov MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), doplnené vo vrstve 3 | Uzavreté pre tri jazyky; presné verzie Pythonu overené v CI | Neutajovaný vstup používateľa, prijatie/odmietnutie/zrušenie, chránený stav, presná odozva a nové ID | 03 | Python, TypeScript, C# | P1 |
| Náhrada Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), doplnené vo vrstve 3 | Uzavreté pre tri jazyky | Kľúče dokumentov zo zoznamu povolených ako bežné argumenty; bez ľubovoľných ciest alebo možnosti Roots | 03 | Python, TypeScript, C# | P1 |
| Náhrada Sampling | Priami klienti poskytovateľov v 03.03; generovanie v 05.06; [poznámka o náhrade](../03-GettingStarted/14-sampling/README.md) | Uzavreté opätovným použitím a novými odkazmi na používateľský vstup naprieč jazykmi/kontextové odkazy | Žiadna duplicitná ukážka obsahu Sampling; MRTR neodstraňuje zastaranosť Sampling | 03 a 05 | Existujúci klienti v Pythone, TypeScripte, C#, Jave, Ruste | P1 |
| Odbery zmien | Próza v lekciách/protokolu a streamovania | Bez spustiteľného odberu so súhlasom, potvrdenia, označovania oznámení, čistenia po odpojení | `mcp-subscriptions` | 05 | Python, TypeScript, C# po overení zdrojového kódu | P2 |
| Rozšírenie Tasks | Próza v lekciách základných pojmov a migrácie | Bez spustiteľného trvalého životného cyklu úloh/získanie/aktualizácia/zrušenie | `mcp-tasks` s explicitným vyjednávaním o rozšírení a terminálnymi chybami | 05 | Python, TypeScript, C# po overení zdrojového kódu; potvrdená medzera rozšírenia moderného klienta Java 2.2 | P2 |
| Aplikácie MCP | Spustiteľný server TypeScript/hostiteľ v 03.15 | Python/C# parita a matica hostiteľov | Rozšíriť existujúcu lekciu, nie vytvárať ďalšiu kópiu v TypeScripte | 03.15 | Python, C# iba po overení rozhraní API rozšírenia SDK | P2 |
| Rozsah vyrovnávacej pamäte a smerovacie hlavičky | [03.17](../03-GettingStarted/17-stateless-core/README.md) kontroly brány a prenosu | Konzistentnosť hlavičiek/pokryté sú súkromné rady s nulovým TTL; izolácia pri zásahu vyrovnávacej pamäte sa odkladá | Žiadna implementácia vyrovnávacej pamäte ani tvrdenie o otestovanom opätovnom použití záznamov | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry a stderr | Zapisovače stderr a próza o monitorovaní | Bez cvičenia šírenia kontextu stopy; maloobchodné riešenie stále vydáva zastarané protokolové denníky | `mcp-observability`, explicitný `_meta` kontext a zachytávanie stderr | 05 | Python, TypeScript, C# po overení zdrojového kódu | P2 |
| Posilnenie autorizácie | Ukážka CIMD v TypeScripte a testy vydavateľa | Dodatočná parita jazykov; nemožno predpokladať, že externá autorizačná služba bola otestovaná | Rozšíriť existujúcu lekciu o autorizácii namiesto jej duplikovania | 02 | Python, C# po overení podpory autorizačného SDK | P2 |
| Úplná podpora JSON Schema 2020-12 | Bežné generované schémy | Bez cielenej ukážky `$defs`/`$ref`/kompozície a výstupu, ktorý nie je objektom | `mcp-json-schema` s lokálnym rozlišovaním odkazov a limitmi validácie | 05 | Python, TypeScript, C# po overení zdrojového kódu | P2 |
| Pred/po migrácii | Chránená lekcia 01 o zmenách | Bez spustiteľného porovnania migrácie vedľa seba | Po overení náhradných ukážok doplniť do existujúcej lekcie komentovaný rozdiel | 01 | Najprv Python; neobnovovať zastarané odporúčania | P3 |

## Plán overenia a dôkazy

**Inventarizácia dokončená:** úplná kontrola sledovaných súborov, manifestov SDK, mapy tém v angličtine,
porovnanie s oficiálnou špecifikáciou a kontroly podpory v poznámkach k vydaniam.
**Dôkazy o vykonaní vrstvy 1:** zaznamenané v
[Výsledky vrstvy 1](#layer-1-outcomes-migration-pr). Ukážky, ktoré vrstva 1
nezmenila, neboli znovu spustené a predchádzajúce tvrdenia o testoch repozitára nie sú čerstvými
dôkazmi.

Počiatočné zisťovanie prostredia našlo iba spúšťač Pythonu z Windows Store, žiadne príkazy
Node/npm/Java/Maven/Rust v PATH a spúšťač .NET bez nainštalovanej
hlásenej súpravy SDK. Pokus o inventarizáciu Pythonu nespustil proces Pythonu a
bol zastavený; dokončená inventarizácia použila PowerShell/namiesto .NET.
Po konkrétnych zlyhaniach pre chýbajúce nástroje skúste ich izolované zabezpečenie bez
menenia nastavení zdieľaného počítača. Nedostupný runtime nepripisujte
sandboxu ani neoznačujte ukážku nesprávne ako LEGACY.

Pri každej zmene/alebo novej ukážke zaznamenajte: presnú verziu SDK/runtime, príkaz na zostavenie/a testovanie,
kód ukončenia, chyby verzie/protokolu, metadáta požiadavky, `resultType`, rady o vyrovnávacej pamäti,
sprístupnené funkcie a výsledok Inspector 2.17.0. Pri upozorneniach na zastaranie test zlyhá.
Pri priamom HTTP overte požadované hlavičky a neprítomnosť stavu relácie protokolu.
Hranice poskytovateľov simulujte iba v testoch; kontroly so živým poskytovateľom vykazujte osobitne.
Ukončite každý proces spustený na účely overenia.

Spustite lokálnu kontrolu cieľov odkazov a fragmentov v angličtine aj prekladoch,
pričom predchádzajúce chyby v prekladoch oddeľte od regresií. Súbory
prekladov nemožno opravovať ručne. Dostupnosť externých odkazov je samostatná sieťová
kontrola; grep Markdownu kontrolujúci iba syntax nie je kontrolou odkazov.
Netvrďte, že neexistujú nefunkčné odkazy, pokiaľ niektorá kategória nebola skontrolovaná alebo stále zlyháva.

## Výsledky vrstvy 1 (PR migrácie)

Dátum: 2026-12-04. Vetva `leestott-migrate-samples-mcp-2026-07-28`.

### Vykonané zmeny

| Cesta | Zmena | Dôvod |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` denníky `sales_summary row_count=<n>` cez Python `logging` (stderr) namiesto `ctx.session.send_log_message` | Možnosť protokolu Logging je od 2026-07-28 zastaraná; pomocná funkcia SDK vyvolala `MCPDeprecationWarning` (pri základnom behu 4 upozornenia) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Volania `logging.basicConfig(level=logging.INFO)` vo vstupnom bode testovacieho servera | Sprístupniť riadok stderr v teste prenosu |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` prípravok zachytáva stderr; `test_wire_mrtr_and_stderr_logging` overuje, že sa nevyskytuje `notifications/message` aj pri `io.modelcontextprotocol/logLevel: info`, overuje riadok stderr a overuje, že pri opakovaní sa neodosiela oznámenie denníka | Nahrádza overenie, že dorazí oznámenie denníka protokolu |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Text lekcie teraz uvádza, že prevádzkové denníky sa zapisujú do stderr a oznámenia denníka protokolu sa nevydávajú; `08-Testing` zobrazuje príkaz `-W error` pytest | Zachovať súlad anglických lekcií s kódom |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Aktualizované riadky a podsekcia „opätovná validácia 2026-12-04“ | Zaznamenať odchýlku a dôkazy |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` uvádza 2026-07-28 (bolo 2025-11-25) | Zastaraný štítok; kód už používal `serveStdio` s `legacy: "reject"` |
| `changelog.md` | Nová položka „4. december 2026“ | Konvencia repozitára pre významné zmeny |

### Aktualizácie verzií SDK

Žiadne. Všetky manifesty už zodpovedajú cieľovým verziám pripnutým v AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 s adaptérom Node 2.1.2, C# 2.4.0 na net10.0, Java SDK
2.2.0 so Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Minimálne podporované verzie v
tabuľke SDK vyššie sa uvádzajú samostatne a nič sa nevrátilo na staršiu verziu.

### Overené vstupné body (statická kontrola, zmena nie je potrebná)

| Oblasť | Dôkazy | Výsledok |
| --- | --- | --- |
| TypeScript/klienti JavaScriptu | `versionNegotiation` pripnuté na 2026-07-28 | Moderné; bez zmeny |
| TypeScript/servery stdio v JavaScripte | `serveStdio(..., { legacy: "reject" })` | Moderné; bez zmeny |
| TypeScript/servery HTTP v JavaScripte | `createMcpHandler` transport na požiadavku | Moderné; bez zmeny |
| C# | Každý klient nastavuje `McpClientOptions { ProtocolVersion = "2026-07-28" }`; servery HTTP používajú `WithHttpTransport(o => o.Stateless = true)` | Moderné; bez zmeny |
| Java | Každý import používa `io.modelcontextprotocol.modern.*`; servery Spring AI vyberajú `MODERN` | Moderné; bez zmeny |
| Servery stdio v Ruste (`01-first-server/solution/rust`, `samples/rust`) | Volajú `.serve(stdio())` ale prepisujú `supported_protocol_versions()` na `[V_2026_07_28]` iba. V rmcp 3.12.1 `serve_server_with_ct_inner` odpovedá `server/discover`, prijíma prvú požiadavku s úplným obsahom vloženým priamo `_meta`a odmieta `initialize` pretože `negotiate_protocol_version` nenájde žiadnu verziu s nadviazaním spojenia. Upozornenie v inventarizácii `serve()` sa týka strany klienta. | Podľa zdrojového kódu moderné; **NEOVERENÉ vykonaním** (nebola zabezpečená súprava nástrojov Rust; žiadny súbor Rust sa nezmenil) |
| Python `docs_client.py` | Predvolené je `PROTOCOL_VERSION` so skutočným `send_discover`; `--legacy-server` je voliteľné pre explicitný externý koncový bod, vypíše oznámenie na stderr a pre pribalenú ukážku je odmietnuté | Zámerná možnosť kompatibility; bez zmien |
| Python `ClientSession(*streams)` v `05-AdvancedTopics/samples/queue_transport.py` | Spustené s `python -W error`: zisťovanie uvádza 2026-07-28, `tools/list` a `tools/call` úspešne, ukončenie 0 | Moderné; bez zmien |
| Osirelé `client_example_rust.rs`, priečinky lekcie-14 Sampling | Nedotknuté | Patria do vrstvy odstraňovania |

### Dôkazy o overení

Hostiteľské prostredia boli pripravené v izolovanom priečinku relácie; žiadne zdieľané
prostredie sa nezmenilo. Python 3.13.17 (oficiálny balík NuGet), Node 26.14.0
(Overenie SHA-256 oproti oficiálnemu `SHASUMS256.txt`) a npm 11.21.3.

| Kontrola | Príkaz (z uvedeného adresára) | Výsledok |
| --- | --- | --- |
| Základný stav Labs pred opravou | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` v `11-MCPServerHandsOnLabs/solution` | 39 úspešných, 1 preskočený, 4 `MCPDeprecationWarning` z `server.py:99` |
| Filter zachytáva starý kód | Ten istý príkaz so starým `server.py` obnoveným | 4 zlyhali |
| Labs po oprave | Ten istý príkaz | 39 úspešných, 1 preskočený, bez upozornení (záverečné spustenie 2026-12-04 16:42 UTC) |
| Inštalácia a kompilácia Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Žiadne nefunkčné požiadavky; ukončenie 0 |
| Zostavenie stdio TypeScriptu | `npm ci` potom `npm run build` v `03-GettingStarted/05-stdio-server/solution/typescript` | Ukončenie 0 |
| Prenos cez stdio v TypeScripte | Surové JSON-RPC cez stdio | `server/discover` vracia `resultType: "complete"` s `supportedVersions: ["2026-07-28"]`; `tools/list` a `tools/call` úspešne; `ping` a `initialize` vracajú -32601; stdout obsahuje iba JSON-RPC |
| Inspector stdio v TypeScripte | CLI nástroj Inspector 2.17.0, `--protocol-era modern`, `tools/list` a `tools/call` | Úspešné |
| Ukážka prenosu frontu | `python -W error queue_transport.py` v `05-AdvancedTopics/samples` | Ukončenie 0 |
| Lint Markdownu | `markdownlint-cli2` na 7 zmenených súboroch Markdownu v porovnaní so základným stavom | 351 nálezov pred aj po; žiadne nové nálezy (všetky už existovali, najmä MD013/MD022/MD032 v starých `changelog.md` záznamoch) |
| Miestne odkazy a fragmenty | Skript nad 7 zmenenými súbormi Markdownu | Skontrolovaných 80 miestnych odkazov, 0 chýbajúcich, 0 chybných fragmentov |

### NEOVERENÉ položky a prekážky

- **Databázové testy Labs.** Jeden test sa preskočí, pretože `TEST_DATABASE_URL` nie je nastavený. Nebol k dispozícii živý PostgreSQL/ani pgvector.
- **Miestny `httpx2` pevný odkaz.** `requirements-test.txt` je pripnutý na 2.17.0; jediný dostupný index (je zastaraný proxy server balíkov Microsoftu) dosahuje najviac verziu 2.16.2 a `files.pythonhosted.org` z tohto hostiteľa zlyháva pri TLS handshake. Miestna testovacia sada Labs sa spustila s verziou 2.16.2. Nepoužili sa žiadne príznaky na obídenie TLS ani globálne inštalácie. **Aktualizáciu CI v upstream repozitári oznámil koordinátor:** [úloha Labs pre Linux na vrstve 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) nainštalovala presnú verziu `mcp==2.3.0` a `httpx2==2.17.0`; `python -m pytest -q` vrátila výsledok `39 passed, 1 skipped in 3.00s` pri `2026-12-04T16:51:34.6614726Z`. Tým sa v CI vyriešilo spúšťanie Labs offline s presne pripnutou verziou, nie obmedzenie miestneho zrkadla.
- **Inspector pre server Labs.** Pre túto zmenu sa nespúšťal znova; predchádzajúce zaznamenané spustenie je uvedené v `VALIDATION.md`. Test prenosu stdio overuje rovnaké správanie.
- **Webový režim Inspectora.** Inspector 2.17.0 predvolene používa éru starého protokolu, preto sa jednorazové spustenia CLI proti serverom podporujúcim iba moderný protokol odmietajú, pokiaľ sa neodovzdá `--protocol-era modern` . Existujúce `npm run inspector` skripty a súbory README sa nezmenili; používatelia vyberajú modernú éru v používateľskom rozhraní. Zaznamenané iba ako pozorovanie.
- **Pripnutie verzie stdio v TypeScripte.** `serveStdio` pripína pripojenie k verzii prvého požiadavku. Neplatná `protocolVersion` ako prvý požiadavok vráti -32022, ale iná verzia po platnom prvom požiadavku sa neodmieta. To zodpovedá poznámke o migrácii TypeScript SDK 2.4.0 a nejde o chybu ukážky.
- **Na vrstve 1 sa nespúšťalo:** Java, C# a ukážky v Rust (nebol pripravený JDK/Maven, .NET SDK ani reťazec nástrojov Rust a žiadny z týchto kódov sa nezmenil), ani testovacie sady ukážok, ktorých sa vrstva 1 nedotkla. Nepovažujte ich za nedostatky podpory ani za stav LEGACY.
- **Základný stav odkazov v repozitári (oznámil koordinátor).** Skontrolovalo sa 8 375 sledovaných súborov Markdownu a 36 470 kandidátov na miestne ciele; odfiltrovalo sa 56 falošne pozitívnych výsledkov v inline kóde. Chýbajúce miestne ciele: anglické 0, vygenerované preklady 2 413 (napríklad `translations/ar/01-CoreConcepts/README.md:71` do `./mcp-2026-07-28-release-candidate.md`, a `translations/ar/02-Security/README.md:492` do `./mcp-security-best-practices-2025.md`). Tieto odkazy pochádzajú spred tejto práce a nemožno ich upravovať ručne. Externé odkazy HTTP (54 630 výskytov) a 973 odkazov s fragmentmi sa nekontrolovalo, preto sa netvrdí, že v celom repozitári nie sú žiadne nefunkčné odkazy.

### Klasifikované výnimky grep

Zámerne sa nevytvára výstup grep s doslova nulovým počtom zhôd. Zostávajúce výskyty mimo
chránenej migračnej lekcie sú:

- Negatívne tvrdenia, že `Mcp-Session-Id` chýba: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, a testy v Jave a Ruste.
- `05-AdvancedTopics/tests/test_advanced.py:195`, ktorý tvrdí, že `ping` a `logging/setLevel` sa odmietajú.
- Historický alebo vysvetľujúci `2025-11-25` text v `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` a `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lekcia 14 `sampling_callback` a `03-GettingStarted/tests/python/test_sampling.py` sa nachádzali na vrstve 1; obe sa odstránia vo vrstve 2.
- Všetok `translations/` obsah, ktorý sa znova generuje, nie upravuje.

### Anglické súbory, ktorých preklady treba znova vygenerovať

Prekladá sa iba Markdown. `translations/` sa nezmenil.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Zmeny v súboroch, ktoré nie sú Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) a túto pracovnú správu netreba znova generovať.

## Výsledky vrstvy 2 (PR na odstránenie)

Dátum: 2026-12-04. Vetva `leestott-mcp-invalid-sample-removals`.
Základ: `leestott-migrate-samples-mcp-2026-07-28` pri
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Register [odstránení](#removal-ledger) zaznamenáva každé skutočné odstránenie a jeho
náhradu. Žiadna aktualizácia SDK, nová ukážka učebného plánu ani ručná úprava prekladov.

### Dôkazy o overení odstránení

Miestne prostredie: izolovaný CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, a httpx2 **2.16.2**.
Verzia poskytovateľa je diagnostická náhrada, nie verzia
OpenAI 3.61.0 pripnutá v repozitári; pozri obmedzenie nižšie. Žiadny manifest nebol znížený na staršiu verziu.
Node 26.14.0 priamo spúšťa uložený v cache spúšťač Inspectora 2.17.0, pričom
`MCP_CATALOG_PATH` je obmedzené na artefakty relácie, nie na domovský priečinok používateľa.
Všetky nižšie uvedené príkazy sa spúšťajú z koreňového adresára repozitára, ak nie je uvedené inak.

| Kontrola | Príkaz alebo dôkaz | Výsledok |
| --- | --- | --- |
| Cielené pokračovacie testy/regresií overovania | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 úspešných za 4,20 s; bez upozornení |
| Zostávajúca testovacia sada Pythonu pre modul 03 | Rovnaké príznaky upozornení s `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 úspešných za 39,72 s; skutočné stdio SDK/HTTP, hranica priameho poskytovateľa simulovaná, bez upozornení |
| Zhromažďovanie testov, závislosti, syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 zhromaždených; žiadne nefunkčné požiadavky; ukončenie 0 |
| Výber testovacej sady a register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 úspešných; vybraných 30 spustiteľných koreňov testovacích sád; žiadny vyradený koreň ukážky |
| Existujúca aktuálna náhrada MRTR | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Ukončenie 0; `Protocol: 2026-07-28 complete`, sedem nástrojov, výsledky zdroja/a výsledky výziev `beginner brief about weather`, tri pozorovania |
| Inspector, testovacia pomôcka | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; zopakujte s `--method tools/call --tool-name list_records` | Uvádza `record` a `list_records`; vracia prázdny zoznam, `isError: false`; ukončenie 0 |
| Inspector, zostávajúci server MRTR | Rovnaký `tools/list` príkaz s `05-AdvancedTopics/samples/advanced_server.py` | Sedem aktuálnych nástrojov; ukončenie 0. Interaktívne vyžiadanie vstupu otestovali testy klienta SDK,/nie toto volanie CLI |
| Všetky miestne anglické odkazy a kotvy | Iba na čítanie `md_link_audit.py --english` z relácie vrstvy 1, s JSON správou v tejto relácii | 177 anglických súborov Markdownu, 1 696 miestnych odkazov, 0 chýbajúcich cieľov, 0 chybných fragmentov; 1 061 externých odkazov nebolo načítaných |
| Miestne ciele v celom repozitári | Vložený odkaz koordinátora/referenčný audit PowerShellu po príprave odstránení | 8 372 súborov Markdownu, 36 370 kandidátov na miestne ciele, v angličtine 0 chýbajúcich; v prekladoch 2 468 chýbajúcich |
| Chránené súbory a odstránenia | `git diff --cached --exit-code` pre preklady, preložené obrázky, lekciu „Čo sa zmenilo“ a obe náhradné lekcie modulu 05; kontroly existencie súborov pre všetky odstránené cesty | Chránený obsah nezmenený; odstránené ciele už neexistujú |

Zachované pokrytie: priebežné `input_required` a dokončené výsledky, zisťovanie,
indície z vyrovnávacej pamäte, chyby nepodporovanej verzie, chýbajúca podpora vyžiadania vstupu,
sfalšovaný/expirovaný stav, zmenené argumenty, opätovné použitie nesprávneho nástroja, overené
naviazanie na predmet, prijatý/odmietnutý/zrušený vstup a identické opakovanie.
Surové opakovania autorizácie teraz používajú nové ID JSON-RPC. Existujúce negatívne
tvrdenia o prenose týkajúce sa odstránených hlavičiek/a metód zostávajú zachované.

### Zostávajúce obmedzenia odstránení

- **Lint Markdownu neprešiel bez nálezov.** Predvolené `markdownlint-cli2` pre desať
  zmenených súborov Markdownu uvádza 757 nálezov oproti 747 v základnom stave vrstvy 1
  Iba MD013 (dĺžka riadka 80 stĺpcov) sa vyskytuje na pridaných riadkoch, najmä v
  požadovaných inventárnych/tabuľkách dôkazov; žiadne nové zlyhania pravidiel nesúvisiacich s dĺžkou.
  Repozitár požaduje primeranú dĺžku, nie pevný limit. Existujúce
  formátovanie sa v rámci tejto vrstvy odstraňovania neprepisovalo.
- **Presná miestna sada závislostí: NEOVERENÉ.** Nakonfigurovaný proxy server balíkov
  má OpenAI iba do verzie 3.60.0, takže inštalácia nezmenenej
  `openai==3.61.0` požiadavky zlyháva. Priame pripojenie k PyPI zlyháva pri TLS handshake na
  `files.pythonhosted.org`. Testovacie spustenie so 47 testami používa diagnostickú verziu OpenAI 3.60.0;
  nepotvrdzuje presne pripnutú verziu poskytovateľa. Nepoužilo sa nezabezpečené obídenie TLS,
  zmena nastavení zdieľaného počítača ani zmena pripnutej verzie v repozitári.
- **Vygenerované preklady treba znova vytvoriť.** 2 468 chýbajúcich miestnych
  cieľov zahŕňa základných 2 413 cieľov a **55 nových zastaraných odkazov**:
  `translations/<language>/03-GettingStarted/02-client/README.md` stále odkazuje
  na `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Zdrojový kód anglického klienta teraz odkazuje na spustiteľné riešenie. Znova vygenerujte
  všetkých 55 zodpovedajúcich prekladov namiesto ručných úprav alebo ponechania nefunkčnej náhradnej ukážky kódu.
- **Rozsah odkazov.** Regulárny audit celého repozitára nenačítava 54 491 kandidátov
  na externé odkazy ani neoveruje 981 kandidátov s fragmentmi.
  Samostatný anglický audit overuje miestne fragmenty Markdownu, nie všetky
  preložené kotvy ani celý vygenerovaný web. Počty kandidátov sa líšia od
  počtov v počiatočnom audite, pretože falošne pozitívne zhody v inline kóde sa filtrujú skôr.
  Ide o nulový počet nefunkčných miestnych odkazov v angličtine, nie o nulový počet v celom repozitári.
- **Nezmenené prostredia ukážok.** Rust, Java a C# sa miestne nespúšťali;
  príslušné SDK nie sú nainštalované a ich zdrojový kód sa nezmenil.
  Volania živého poskytovateľa a cloudová autorizácia zostávajú **NEOVERENÉ** bez
  prihlasovacích údajov. Nová pomôcka slúži iba na testovanie, nejde o nasaditeľnú novú lekciu.
- **Doslovné nulové výsledky grep sa zámerne netvrdia.** Odstránené názvy funkcií
  sa zachovali v negatívnych testoch, historických záznamoch, vysvetleniach o ukončení podpory,
  chránenej lekcii „What's changed“, nemenných prekladoch a názve nástroja
  Apps. Aktívne implementácie lekcie 14 pre Sampling boli odstránené; názvy
  neboli zakryté s cieľom umelo dosiahnuť nulový počet zhôd.

### Anglické zdrojové súbory na opätovné generovanie vrstvy 2

Znovu vygenerujte tieto zmenené anglické zdroje v uvedených nižšie
generovaných jazykoch; neupravujte preložené súbory ručne:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Prostredníctvom pracovného postupu pre preklady zosúlaďte alebo odstráňte zastarané vygenerované náprotivky týchto odstránených zdrojov
pomocou pracovného postupu pre preklady:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Táto pracovná správa a konfiguračné súbory/nastavení/testov, ktoré nie sú vo formáte Markdown,
nevyžadujú opätovné generovanie prekladov. Existujúce vygenerované odkazy môžu zostať zastarané
až do spustenia tohto pracovného postupu; v tomto PR sa netvári, že sú opravené.

### Žiadosť o vyčistenie prekladov: zablokované

Následná požiadavka žiadala odstránenie zastaraných prekladov. Kontrola sledovaných ciest
zistila **165 skutočne osirelých preložených súborov**: tri odstránené anglické cesty README
vyššie majú náprotivky vo všetkých 55 generovaných jazykoch.
55 preložených koreňových súborov README lekcie 14 má stále anglický zdroj (teraz
náhradná poznámka), rovnako ako 55 klientskych lekcií obsahujúcich zastarané odkazy na Rust
Tieto súbory treba znovu vygenerovať, nie odstrániť v celom rozsahu.

Zdokumentovaný pracovný postup Co-op Translator na tejto vetve chýba:
`.github/workflows/` obsahuje iba `samples-ci.yml`. Aktívny zoznam pracovných postupov v repozitári
tiež neobsahuje pracovný postup na vyčistenie prekladov. Preto sa/automatické vyčistenie nepodarilo spustiť. Neboli vykonané žiadne ručné úpravy
vygenerovaných súborov ani použitá náhradná skriptová metóda na ich odstránenie.
Správcovia repozitára musia obnoviť schválený proces prekladov, aby zosúladili
165 osirelých súborov a znovu vygenerovali dotknuté zdroje; toto PR netvrdí, že sa to stalo.
a znovu vygenerovať dotknuté zdroje; toto PR netvrdí, že sa to stalo.

## Výsledky vrstvy 3 (PR s funkciou)

Dátum: 2026-12-04. Nové ukážky používajú existujúce cieľové verzie v repozitári, nie
minimálne verzie prvej podpory. Generované preklady sa neupravujú.

### Bezstavová základná ukážka

Pridané [03.17](../03-GettingStarted/17-stateless-core/README.md) s Python,
TypeScriptom a klientmi servera a SDK v jazyku C. Dve nezávislé HTTP poslucháče# zdieľajú ohraničené úložisko v procese; tretí poslucháč presmerúva požiadavky round-robin.
Tým sa overujú handly naprieč poslucháčmi, nie trvalé úložisko v samostatných procesoch.
Všetky poslucháče sú dostupné iba cez loopback. Verejné učebné prihlasovacie údaje nie sú skutočným
overením identity a
nikdy neposkytuje vlastníka. `clientInfo` nikdy neposkytuje vlastníka.

| Implementácia | Nové pripnuté verzie | Dôkazy o zostavení/a spustení | Inspector 2.17.0, moderný STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Päť testov prešlo v Pythone 3.13.17 s `-W error`; lokálne bol použitý httpx2 2.16.2, preto je validácia HTTP s presnou verziou **NEOVERENÁ** | `tools/list` a `tools/call create_basket` prešla v tom istom diagnostickom prostredí |
| TypeScript | modulárny klient/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; päť testov prešlo v Node 26.14.0 | `tools/list` a `tools/call create_basket` prešlo |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | zostavenie SDK 10.0.404: nula upozornení/chýb; päť testov prešlo | `tools/list` a `tools/call create_basket` prešlo |

Príkazy sú v README každého jazyka. Spoločný testovací ovládač zo štandardnej knižnice
spúšťa skutočné implementácie SDK a zaznamenáva skutočnú HTTP
prevádzku klientov SDK. Overuje zisťovanie, metadáta pri každej požiadavke, zhodné smerovacie
hlavičky, `complete`, súkromné/tipy zoznamu nástrojov s nulovým TTL a stabilné poradie nástrojov,
nepodporovanú verziu (`-32022`), chýbajúce metadáta (`-32602`), nesúlad
pomenovanej hlavičky (`-32020`), pokračovanie naprieč replikami, zamietnutie nesprávneho vlastníka, nepovolené
kľúče dokumentov, idempotentné pridávanie a odmietnutie na hranici lokálneho HTTP.
Nové procesy STDIO samostatne overujú odmietnutie verzie pri otvorení.

Pri kontrole sa zistila chyba brány TypeScriptu, ktorú zakrývala normalizácia
hlavičiek v testovacom záznamníku. Priame segmentované požiadavky pred opravou vrátili HTTP 500.
Brána teraz odstraňuje prichádzajúcu `Transfer-Encoding` hlavičku
spolu s `Content-Length` pred preposlaním jej vyrovnávacej pamäte pomocou `fetch`.
Spoločný test naprieč replikami odosiela skutočné segmentované požiadavky na vytvorenie a pokračovanie
priamo cez všetky tri brány, bez záznamníka.

Obnovenie presnej verzie Pythonu zlyhalo cez nakonfigurovaný proxy server, pretože končí pri
httpx2 2.16.2. Zabezpečený opakovaný pokus cez PyPI našiel verziu 2.17.0, ale zlyhal pri TLS
handshake so súborom files.pythonhosted.org. Verzie sa neznížili a overenie TLS
sa nevypínalo. Následne prešlo CI s presnými verziami, ako je zaznamenané nižšie. Protokoly ukončovania C v nástroji Inspector# obsahujú
zrušenie jeho automatického odberu; príkazy končia s nulovým kódom.
Nejde o upozornenie na ukončenie podpory ani o lekciu otestovanú s odbermi.

### Ukážka s viacerými kolami

Pridaná [03.18](../03-GettingStarted/18-multi-round-trip/README.md) v tých istých troch
jazykoch a s rovnakými verziami SDK/a runtime. Iba na čítanie `preview_note` nástroj
požaduje nezáväznú voľbu štýlu. Python/a TypeScript zobrazujú explicitné opakovanie pokusov;
C# používa obslužnú funkciu vstupu SDK. Všetci klienti čakajú na rozhodnutie.

| Implementácia | Ochrana stavu a spracovanie oprávnení | Dôkazy o zostavení/a spustení | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, náhodný kľúč, väzba na volajúceho/požiadavky, TTL desať minút; explicitná kontrola oprávnenia formulára | Päť testov prešlo s `-W error`; lokálna verzia httpx2 2.16.2 znamená, že validácia presnej verzie 2.17.0 je **NEOVERENÁ** | Moderné zisťovanie STDIO a `tools/list` prešlo |
| TypeScript | podpísaný kodek SDK, náhodný kľúč, väzba na volajúceho/a metódu, kontrolovaná téma nástroja/a TTL; SDK kontroluje každú novú požiadavku na vstup | Zostavenie prešlo; päť testov prešlo | Moderné zisťovanie STDIO a `tools/list` prešlo |
| C# | Dočasná ochrana údajov s časovým limitom, väzba na volajúceho/a metódu/a nástroj/a tému; explicitná výnimka oprávnenia | Zostavenie: nula upozornení/a chýb; päť testov prešlo | Moderné zisťovanie STDIO a `tools/list` prešlo |

Pokrytie zahŕňa surové `input_required` a `complete` výsledky, chýbajúce/oprávnenie formulára iba cez URL, opakované kontroly oprávnenia, prijatie
a odmietnutie/a zrušenie, neplatný/štýl, chýbajúcu odpoveď, upravený stav, uplynutie platnosti, iného volajúceho
alebo tému a/bezpečné opakovanie náhľadu iba na čítanie. Testujú sa skutoční klienti SDK cez
STDIO a HTTP vrátane odmietnutia,
zrušenia/a nerozpoznaného vstupu. Zaznamenaná HTTP/prevádzka dokazuje nové ID pri opakovaných pokusoch, presnú odozvu stavu, nezmenené argumenty,
oprávnenia formulára, metadáta a smerovacie hlavičky.
`inputResponses`oprávnenia formulára, metadáta a smerovacie hlavičky.
Spustenia nástroja Inspector potvrdzujú iba zisťovanie, **nie** interaktívne dokončenie.

Python a C# odmietajú chýbajúce oprávnenie formulára pri každom volaní nástroja. TypeScript
kontroluje novú požiadavku na vstup; úplný výsledok po existujúcej odpovedi nevyžaduje
ďalšiu kontrolu oprávnenia vstupu. Žiadny jazyk nepovažuje integritu stavu za
vynútenie jednorazového použitia. Tokeny TypeScriptu sú podpísané, nie šifrované. Všetky kľúče
sú lokálne pre proces; netvrdí sa, že boli testované produkčná identita, trvalé úložisko nonce, distribuovaná
služba kľúčov ani externý poskytovateľ.

### Zostávajúce nedostatky a hranice validácie

- Implementácia P1 a zhoda v primárnych jazykoch sú zabezpečené. Presné závislosti Pythonu
  sa nedajú spustiť pre miestnu prekážku prostredia, nie pre nedostatok v SDK;
  následne prešlo linuxové CI s presnými verziami pre obe nové ukážky Pythonu.
  Linuxové CI vrstvy 2 samostatne nainštalovalo mcp 2.3.0 a úspešne spustilo 47 spoločných testov
  ([spustenie 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  čo však nie je dôkazom pre tieto nové ukážky ani httpx2 2.17.0.
- Odbery P2, Tasks, šírenie OpenTelemetry, pokročilé cvičenia so schémou JSON
  Schema, izolácia pri zásahu do vyrovnávacej pamäte a ďalšie aplikácie/a zhoda jazykov pri overovaní identity
  sa odkladajú. Existujúce aplikácie TypeScriptu/a príklady CIMD v C sa neduplikujú.
  Obmedzenie rozšírenia moderného klienta Java 2.2 naďalej predstavuje samostatne
  zistený nedostatok v poznámkach k vydaniu; nevyvodzovali sa žiadne nové tvrdenia o nepodporovaných SDK.
- Obe skupiny sú zaregistrované v existujúcom mechanizme CI ukážok. Zmeny spoločného
  ovládača vyberajú všetkých šesť ukážok; testy špecifické pre lekciu vyberajú
  príslušné tri jazykové varianty. Sada testov výberu prešla 53 testami.
- Všetkých osem nových súborov README prešlo kontrolou markdownlint-cli2 0.24.2 s vypnutým MD013,
  pretože tento repozitár nevyžaduje pevný limit dĺžky riadka. Dokumentácia závislostí
  `node_modules` je vylúčená.
- Lokálne ciele v anglických zdrojoch a fragmenty nadpisov sa kontrolujú oddelene od
  externých URL a generovaných prekladov. Audit zdrojov v staging oblasti skontroloval
  185 anglických súborov a 1 748 lokálnych odkazov: žiadne chýbajúce ciele ani nesprávne
  fragmenty; 1 087 externých odkazov sa nenačítalo. Dostupnosť externých odkazov cez HTTP a
  oprava generovaných prekladov zostávajú **NEOVERENÉ** ; naďalej platí prekážka čistenia vrstvy 2.
  Netvrdí sa, že v celom repozitári nie sú nefunkčné odkazy.
- Opakovaný audit vzorov sledovaných súborov stále nachádza historické vysvetlenia,
  negatívne testy, existujúci obsah kvôli kompatibilite a generované preklady.
  Nové servery neimplementujú odstránené operácie; tvrdenia o ich neprítomnosti v
  spoločnom ovládači sú zámerné. Historický inventár sa nevymazáva s cieľom
  umelo dosiahnuť doslovne nulový počet zhôd.

### Následné bezpečnostné opatrenia

Triedenie otvorených problémov nenašlo žiadny bežný otvorený problém, ktorý by nahlasoval bezpečnostnú chybu.
Upozornenia Dependabot 1599/a 1601 identifikujú `python-dotenv==1.2.1` v riešeniach klienta modelu Python
a obmedzeného overovania identity. V samostatnom commite sa obe pripnú na verziu 1.2.2,
prvé opravené vydanie pre
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Šesť cielených testov klienta modelu/a overovania identity prešlo s upozorneniami považovanými za chyby.
Tieto ukážky načítavajú súbory dotenv; nepoužívali sa dotknuté API na prepisovanie uvedené v odporúčaní,
preto sa netvrdí, že ukážky sú zneužiteľné.

Aktívne kontroly GitHubu hlásia, že 1599/a 1601 sú stále otvorené, kým sa táto oprava nedostane do predvolenej
vetvy a opätovne sa neskontroluje. Upozornenia 1602/a 1603 sú teraz vyriešené po tom, čo sa odstránenie lekcie 14 dostalo do main;
1310 je už vyriešené. Žiadne upozornenia neboli ručne označené ako zamietnuté.

Záverečné obnovenie npm tiež odhalilo dve tranzitívne `cross-spawn` upozornenia v
oboch nových súboroch zámku TypeScriptu: kritické
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
a závažné [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Obe sa týkajú vyriešenej verzie 7.0.6 a sú opravené vo verzii 7.1.0. Klienti ukážok
spúšťajú opravené spustiteľné súbory namiesto prijímania ľubovoľných príkazov;
zistenie týkajúce sa závislosti nie je tvrdením o preukázanom zneužití ukážky.

V nakonfigurovanom zrkadle npm chýba verzia 7.1.0 a priame TLS spojenie s registrom npm zlyhalo.
Podľa existujúcej konvencie lekcie 3.05 sa v oboch nových manifestoch teraz prepisuje
`cross-spawn` verzia na archív upstream vydania 7.1.0 s nemenným commitom
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Anotovaná značka vydania bola overená
cez GitHub; značka nebola overená pomocou GPG. npm vygenerovalo záznamy zámku a
hodnoty integrity SHA-512 a `npm ci` overilo archív. `npm ls cross-spawn`
uvádza v každej ukážke iba verziu 7.1.0. Obe zostavenia a všetkých desať testov TypeScriptu
opäť prešli. Pripnuté verzie MCP SDK sa nezmenili.

Následný `npm audit --json` pokus zlyhal s HTTP 429 na nakonfigurovanom proxy serveri auditu.
Duplicitný audit druhej ukážky sa po dosiahnutí limitu požiadaviek
nespustil. Preto je nové úplné spustenie npm audit **NEOVERENÉ**, a netvrdí sa, že neexistujú žiadne zraniteľnosti;
konkrétne rozsahy dotknutých odporúčaní a opravená verzia upstreamu boli
nezávisle overené cez GitHub.

### Dôkazy CI po otvorení PR s funkciou

[Spustenie 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
sa úspešne dokončilo pri revízii `271314b463f09e460101b68ab10130c1373491f5`,
pred samostatným následným riešením cross-spawn. Všetkých šesť nových úloh ukážok prešlo.
Úloha bezstavovej ukážky Pythonu `145239511138` nainštalovala závislosti `httpx2==2.17.0` a úspešne spustila
päť testov za 5.978s; úloha MRTR `145239511018` nainštalovala rovnakú presnú verziu a
úspešne spustila päť testov za 9.536s. Tým sa potvrdilo spustenie s presnými verziami pre tieto
nezmenené zdroje Pythonu bez zakrývania obmedzenia lokálneho zrkadla.
Spoločná úloha Pythonu `145239515462` nainštalovala dotenv 1.2.2 a úspešne spustila 47 testov.
Následné zmeny TypeScriptu týkajúce sa iba závislostí sa zostavili a otestovali
znova lokálne; toto skoršie spustenie CI nie je dôkazom pre ich konečné súbory zámku.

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

Pracovná správa a kód/konfigurácia/testovacie súbory nevyžadujú preklad.
Vrstva odstraňovania už bola zlúčená prostredníctvom PR 1353; PR s touto funkciou smeruje do main
bez rebaseovania ani opätovného zahrnutia týchto odstránení.

## Oddelenie PR a opätovné generovanie prekladov

1. `chore(samples): migrate to MCP spec 2026-07-28`: tento súpis, zvyškové
   migrácie, závislé testy/dokumentácia a skutočné dôkazy o validácii.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: odstránenia v schválenom rozsahu
   poznámky o náhradách, odkazy a registrácie testovacích súborov; uveďte dôvody.
3. `feat(samples): add MCP 2026-07-28 samples`: najprv vzorky P1, jeden commit na
   novú vzorku, spustiteľná jazyková parita a potom P2, len ak je podporované a overené.

Každé PR musí obsahovať príslušné tabuľky, skutočné zmeny verzií (vrátane
„žiadne“, ak sa pripnuté verzie už zhodujú), dôkazy o vykonaní, nevyriešené medzery a
presné anglické súbory, ktoré vyžadujú opätovné vygenerovanie prekladov.
Neskoršie PR závisia od predchádzajúcej vrstvy; nepridávajte nový obsah, kým nebude
vrstva odstraňovania skontrolovaná. Žiadne PR nezlučujte automaticky.

Skutočný zoznam anglických zdrojových súborov pre vrstvu 1 sa nachádza v časti
[Výsledky vrstvy 1](#english-files-needing-translation-regeneration); zoznam vrstvy 2 je v časti
zoznam [Výsledky vrstvy 2](#english-sources-for-layer-2-regeneration).
Vrstva 3 musí pridať vlastný `git diff --name-only` zoznam. Zodpovedajúce vygenerované
jazyky sú: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Opätovné generovanie môže byť potrebné aj pre anglické migrácie, ktoré predchádzajú tejto snímke stavu:
2 896 zodpovedajúcich prekladov stále obsahuje terminológiu protokolu. Toto číslo je
upozornením v súpise, nie dôkazom, že všetky tieto preklady sú nesprávne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->