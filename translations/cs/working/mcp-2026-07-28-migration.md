# Inventář migrace MCP 2026-07-28

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Datum inventáře:** 2026-12-04.
**Výchozí stav:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stav:** inventář s výsledky migrace vrstvy 1, odstranění vrstvy 2 a ukázkami vrstvy 3;
nejde o potvrzení dokončení v celém repozitáři.
Výsledky vrstvy 1 (migrace) jsou zaznamenány v
[Výsledky vrstvy 1](#layer-1-outcomes-migration-pr). Skutečná odstranění jsou zaznamenána
v [protokolu odstranění](#removal-ledger) a
[Výsledky vrstvy 2](#layer-2-outcomes-removal-pr). Nové spustitelné příklady a
zbývající nedostatky jsou zaznamenány v [Výsledky vrstvy 3](#layer-3-outcomes-feature-pr).

## Rozsah a metodika

Před úpravou jakéhokoli souboru v repozitáři bylo vypsáno všech 13 887 sledovaných cest.
V textových souborech, včetně všech sledovaných překladů, se hledaly požadované
vzory týkající se verzí, životního cyklu, Roots, Sampling, Logging, transportu, Tasks a průběhu
. Manifesty závislostí byly zmapovány nezávisle na výskytu klíčových slov.
Inventář nalezl 77 manifestů, 160 anglických souborů README se vzorky/nebo modulů
ve formátu Markdown, 156 anglických souborů odpovídajících starým či novým termínům protokolu a
2 896 odpovídajících přeložených souborů v 55 jazykových adresářích.
Jde o počty souborů, nikoli o počty nefunkčních ukázek.

Hledání zahrnovalo `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, úložiště relací,
směrování podle přilnavosti, `roots/list`, `list_roots`, `listRoots`, zpětná volání Roots/a oznámení
změn, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, odběry zdrojů `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`a průběh od klienta k serveru.
Sada rozšíření zahrnovala také notebooky, skripty, manifesty a soubory zámků.

Většina ukázek již byla převedena v dřívějších změnách. Výskyt shodného slova není
důkazem použití zastaralého chování na úrovni protokolu. Například negativní testy ověřují, že odstraněná
hlavička chybí; lekce Apps obsahuje běžný nástroj nazvaný `ping`; a Java
používá `initialize` pro generátor klíčů. Nic z toho není udržovací spojení protokolu.

## Autoritativní zdroje a rozdíly oproti požadavku

Před klasifikací ukázek si přečtěte:

- [Konečný seznam změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registr zastaralých funkcí](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blog o kandidátovi na vydání](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Zastaralé funkce Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Stávající lekce migrace](../01-CoreConcepts/mcp-2026-07-28.md)
- [Konečná pravidla verzování](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Konečná pravidla MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Rozšíření Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Požadovaná skupina funkcí | Ověřený stav a důsledky pro implementaci |
| --- | --- |
| Navázání spojení, hlavička relace protokolu, udržovací spojení protokolu | Odstraněno z moderního jádra; zachovejte negativní testy a záměrnou dokumentaci kompatibility, nikoli aktivní doporučené použití. |
| Možnosti Roots, Sampling a Logging | Zastaralé, nikoli odstraněné; nejdřívější možné odstranění je revize ze dne 2027-07-28 nebo pozdější. Nepřidávejte je do nových příkladů. |
| Náhrada za Sampling | Normativní registr doporučuje přímá rozhraní API poskytovatelů. MRTR mění způsob doručování datové části Sampling, která je stále zastaralá; Sampling se tím nestává aktivní, nezastaralou funkcí. Upřednostňujte stávající příklady s přímým poskytovatelem. |
| Elicitation | Použijte MRTR. Konečné `inputRequests` hodnoty obsahují `method` a `params`; nekopírujte zastaralý `type`/`schema` tvar z blogu o RC. |
| Náhrada za Roots | Používejte explicitní argumenty nástrojů, URI zdrojů nebo konfiguraci serveru. Vložená žádost Roots slouží jako podpora kompatibility, nejde o preferovaný nový návrh. |
| Metadata požadavku | Verze protokolu a možnosti klienta jsou povinné; identita klienta je doporučená, nikoli povinná. V těchto příkladech identitu odesílejte. Nejde o ověření totožnosti. |
| Zjišťování a směrování HTTP | Implementujte zjišťování; v hlavičkách HTTP zrcadlete metodu a verzi protokolu. `Mcp-Name` platí pro pojmenované operace, nikoli bez rozdílu pro každé RPC. |
| Výsledky a nápovědy mezipaměti | Běžné výsledky jádra používají `complete`; MRTR používá `input_required`. Dokončené výsledky zjišťování, které lze ukládat do mezipaměti/list/a read vyžadují `ttlMs` a `cacheScope`; do mezipaměti nelze ukládat každý výsledek. |
| Tasks | Rozšíření zavádí `resultType: "task"`. Zachovejte je, místo abyste všechny odpovědi nutili používat `complete`get/update/cancel; odstraněné operace výsledků list/nejsou náhradou. |
| Oznámení a streamování | Pro změny používejte odběry POST odpovědí s výslovným přihlášením. Průběh se posílá ze serveru klientovi a vztahuje se ke konkrétnímu požadavku. Samostatné GET ani opětovné přehrávání událostí/s obnovením sezení. |
| Protokolování | Upřednostňujte protokolování daného jazyka do stderr a OpenTelemetry. Protokolování na úrovni protokolu pro jednotlivé požadavky zůstává zastaralým chováním kvůli kompatibilitě, nejde o nový příklad sledovatelnosti. |
| Autorizace a schémata | Před uplatněním kódu ověřte přítomnost vydavatele; přihlašovací údaje navážte na vydavatele; upřednostňujte CIMD/registraci před DCR. Používejte skutečnou podporu JSON Schema 2020-12 včetně místních odkazů a omezeného ověřování. |
| Audit doslovně nulového počtu shod | Neslučitelné se zachovanými překlady, požadovanými historickými zprávami o migraci/a upozorněními, negativními testy a platnými vloženými datovými částmi kvůli kompatibilitě. Uveďte surové počty shod a klasifikujte každou výjimku; nemažte užitečné testy ani nepřepisujte historii s cílem uměle dosáhnout nuly. |

Tvrzení registru zastaralých funkcí, že nebyly odstraněny žádné funkce, *podle
zásad životního cyklu* nepopírá zásadní odstranění uvedená v seznamu změn.
Rozhodující je konečná specifikace, nikoli historický blog o kandidátovi na vydání.

## Podpora SDK

Byly ověřeny poznámky k vydání, nikoli odvozena podpora protokolu z hlavní
verze. Minimální podporovaná verze a testovaná/verze připnutá v repozitáři jsou dvě různé věci.
Zachovejte aktuální cílové verze požadované souborem [AGENTS.md](../AGENTS.md), místo abyste
vraceli již migrované ukázky na první verzi s podporou.
Žádná ukázka není LEGACY jen proto, že chybí místní kompilátor nebo zrcadlo balíčků.

| SDK | První stabilní verze s podporou doloženou poznámkami k vydání | Stávající cíl repozitáře | Poznámky |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Používejte `MCPServer` a moderní `Client`; zkontrolujte skutečný provoz při zjišťování. |
| TypeScript/modulární SDK JavaScriptu | [jádro 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) a odpovídající modulární balíčky | 2.4.0; adaptér Node 2.1.2 | Starý monolitický/zastaralý adaptér není cílem. Verze adaptérů jsou u jednotlivých balíčků nezávislé. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Ověřte zjišťování/a vyjednávání pro každý požadavek, nejen odkazy na balíčky. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Používejte `io.modelcontextprotocol.modern`. Poznámky k vydání výslovně uvádějí, že moderní rozšíření klienta zatím nejsou podporována. |
| Spring AI | [ověřená podporovaná verze 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Výslovné `MODERN` je přítomno v konfiguracích serveru. Nejstarší podporovaná verze nebyla nezávisle ověřena. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` samo o sobě stále vybírá zastaralý životní cyklus; použijte explicitní životní cyklus zjišťování. |
| Inspector | [aktuální stabilní verze 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Toto vydání obsahuje opravy zabezpečení. Nenahrazujte ho starším výchozím nastavením zrcadla. |

## Inventář ukázek a rozhodnutí

Cesty se složenými závorkami vyjmenovávají sousední složky, nikoli další nezkoumané projekty.
`ok` znamená, že ve statickém inventáři nebylo zjištěno aktivní zakázané použití; spuštění
zůstává **NEOVĚŘENO** až do zaznamenání níže. Podporovaná verze SDK neznamená
tvrzení, že jsou implementována všechna volitelná rozšíření. Sdílené testovací manifesty dědí
SDK své nadřazené ukázky; příklady používající pouze cloudové SDK nejsou SDK serveru MCP.

| soubor/složka | lekce | jazyk/SDK | použité funkce | stav (odstraněno/zastaralé/v pořádku) | podporuje SDK 2026-07-28? (A/N + verze) | rozhodnutí (MIGROVAT / ODSTRANIT / LEGACY / ZACHOVAT) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Zabezpečení | modulární SDK TypeScriptu | Moderní HTTP, CIMD, kontroly vydavatele, explicitní kompatibilita DCR | v pořádku | A, 2.4.0 | ZACHOVAT |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | První server | C#, Spring AI, Python, Rust, TypeScript | Zjišťování, nástroje, stdio/HTTP, metadata | v pořádku | A, 2.4.0 / 2.1.0 s Javou 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ZACHOVAT |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Moderní zjišťování a volání kalkulačky | v pořádku | A, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ZACHOVAT |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Výpisy klientů | C#, Java, Python, TypeScript | Moderní příklady klientů pokryté sadami testů | v pořádku | A, cílová verze připnutá v příslušné sadě | ZACHOVAT |
| `03-GettingStarted/02-client/client_example_rust.rs` | Osamocený výpis klientů | Rust | Zastaralý `serve()` a neexistující cesta k sousední kalkulačce | odstraněno | A, rmcp 3.12.1 podporuje náhradu | ODSTRANIT: hotovo ve vrstvě 2; duplicitní spustitelné řešení v Rustu |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Klient modelu | C#, Java, Python, Rust, TypeScript | Přímá integrace poskytovatele a předávání nástrojům | v pořádku | A, aktuální cílové verze v manifestech vlastnících ukázku | ZACHOVAT |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfigurace hostitele | Spuštění místní kalkulačky | v pořádku | A, odkazuje na moderní servery; podpora hostitele je samostatná | ZACHOVAT |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Moderní místní transport | v pořádku | A, 2.4.0 / 2.3.0 | ZACHOVAT |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Aktuální modulární server, ale zastaralý popis balíčku | v pořádku | A, 2.4.0 | MIGROVAT: opravit označení specifikace a ověřit spustitelný soubor. **Hotovo ve vrstvě 1:** `package.json` popis nyní uvádí 2026-07-28; ověřeny sestavení, surový přenos stdio a Inspector 2.17.0 (viz výsledky) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Průběh vázaný na požadavek a bezstavová volání | v pořádku | A, 2.4.0 / 2.3.0 | ZACHOVAT |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Moderní klient, moderní server, průběh | v pořádku | A, 2.2.0 / Spring AI 2.1.0 | ZACHOVAT |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Explicitní zjišťování, bezstavové HTTP | v pořádku | A, 3.12.1 | ZACHOVAT |
| `03-GettingStarted/07-aitk/solution` | Zadání sady nástrojů | Výpis v Pythonu | Nástroj kalkulačky pro druhou odmocninu | v pořádku | A, odkazované řešení v Pythonu 2.3.0 | ZACHOVAT |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Pokročilý server | Python/TypeScript | Schémata a nízkoúrovňové obslužné rutiny nástrojů | v pořádku | A, 2.3.0 / 2.4.0 | ZACHOVAT |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Místní ověřování pomocí bearer tokenu | Python/TypeScript | Chráněný moderní koncový bod | v pořádku | A, 2.3.0 / 2.4.0 | ZACHOVAT |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratoř JWT | Knihovny JWT, bez SDK MCP | Cvičení na ověřování tokenů | v pořádku | A prostřednictvím doprovodných moderních ukázek ověřování; žádná samostatná závislost MCP | ZACHOVAT |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Ověřování s omezeným rozsahem | Python/TypeScript | Přístupové tokeny JWT a moderní nástroje | v pořádku | A, 2.3.0 / 2.4.0 | ZACHOVAT |
| `03-GettingStarted/14-sampling/code/python` | Požadavky na model spravované klientem | Python | Vložení zastaralého Sampling pomocí MRTR, zpětné volání poskytovatele, srovnání s přímým LLM | zastaralé | A, 2.3.0; nejde o výjimku kvůli nepodporovanému SDK | ODSTRANIT: hotovo ve vrstvě 2; odkazy na náhrady s přímým poskytovatelem a elicitation |
| `03-GettingStarted/14-sampling/solution/python` | Přiřazení popisu produktu | Python | Stejná zastaralá datová část Sampling přes MRTR | zastaralé | Ano, 2.3.0 | ODSTRANIT: hotovo ve vrstvě 2; užitečné poznatky zachovány v náhradní poznámce |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI zdroje, izolovaný hostitel, volání nástrojů aplikace | v pořádku | Ano, core 2.4.0; ext-apps 2.0.4 | ZACHOVAT; odlišit název nástroje aplikace od odstraněného RPC core |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Spouštěč Apps | obal npm | Spustit podřízený projekt | v pořádku | Ano, prostřednictvím manifestu podřízeného projektu | ZACHOVAT |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK poskytovatele | Vyhledávání v Toolboxu u externí služby | v pořádku | Ano, MCP 2.3.0; živá služba neověřena | ZACHOVAT |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulačky | Všech šest hlavních jazyků | Nástroje, vyhledávání, moderní přenosy | v pořádku | Ano, připnuté aktuální cílové verze | ZACHOVAT |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Sdílené kontroly | C#, Node, Python | Pozitivní testy moderního chování a negativní aserce odstraněných metod | v pořádku | Ano, verze určuje příslušný ukázkový projekt | MIGROVAT pouze testy navázané na změněné/odstraněné ukázky; zachovat negativní aserce |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktické nasazení | C#/Aspire | Moderní HTTP a výchozí nastavení služeb | v pořádku | Ano, MCP 2.4.0; infrastrukturní projekty nemají závislost na MCP | ZACHOVAT |
| `04-PracticalImplementation/samples/java/containerapp` | Bezpečnost obsahu | Java/LangChain4j | Moderní volání nástrojů a externí poskytovatel bezpečnostních služeb | v pořádku | Ano, moderní klient je nakonfigurován; poskytovatel vyžaduje přihlašovací údaje | ZACHOVAT |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktické servery | JavaScript, TypeScript, Python | Moderní nástroje/zdroje/prompty | v pořádku | Ano, 2.4.0 / 2.3.0 | ZACHOVAT |
| `04-PracticalImplementation/pagination` | Stránkování | Python | Omezený výpis a kurzory | v pořádku | Ano, sdílená sada Python 2.3.0 | ZACHOVAT |
| `05-AdvancedTopics/samples` a kořenový requirements | Sdílená pokročilá sada | Python | Explicitní handly, vyvolání MRTR, průběh, přímý poskytovatel, frontový přenos | v pořádku | Ano, 2.3.0 | ZACHOVAT; pokrytí dalších jazyků rozšířit samostatně |
| `05-AdvancedTopics/mcp-root-contexts` | Explicitní kontext | Sdílená sada Python | Explicitní argumenty/zdroje a autorizované handly, nikoli schopnost Roots | v pořádku | Ano, 2.3.0 | ZACHOVAT: již jde o užitečnou náhradu |
| `05-AdvancedTopics/mcp-sampling` | Generování přes přímého poskytovatele | Sdílená sada Python | API Responses poskytovatele, nikoli protokol Sampling | v pořádku | Ano, 2.3.0 | ZACHOVAT: náhrada doporučená registrem |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Moderní zabezpečený server | v pořádku | Ano, 2.2.0 / 2.1.0 | ZACHOVAT |
| `05-AdvancedTopics/web-search-mcp` | Vyhledávání na webu | Sdílená sada Python | Nástroje pro vyhledávání a přímá volání poskytovatele | v pořádku | Ano, 2.3.0 | ZACHOVAT |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrace agenta | Python/notebook | Místní most MCP a hranice cloudu | v pořádku | Ano, sdílená verze 2.3.0; živá služba neověřena | ZACHOVAT |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hostovaný agent | Poskytovatel/SDK agentů | Schválení externího Toolboxu a vyhledávání nástrojů | v pořádku | Bez přímého SDK serveru MCP; externí protokol neověřen | ZACHOVAT, výslovně ponechat upozornění na verzi služby |
| `06-CommunityContributions/samples/python` | Příspěvek CSV | Python | Moderní nástroje a omezený vstup CSV | v pořádku | Ano, 2.3.0 | ZACHOVAT |
| `07-LessonsfromEarlyAdoption/samples/python` | Scénáře raného přijetí | Python | Moderní nástroje a testy izolované od poskytovatele | v pořádku | Ano, 2.3.0 | ZACHOVAT |
| `08-BestPractices/samples/python` | Osvědčené postupy | Python | Ověřování nástrojů, omezené chování, moderní metadata | v pořádku | Ano, 2.3.0 | ZACHOVAT |
| `08-BestPractices/reliability-sidecars/python` | Boční komponenta spolehlivosti | Python, bez závislosti na MCP | Opakování na úrovni aplikace a idempotence | v pořádku | Bez SDK pro přenosový protokol; lze používat spolu s moderními servery | ZACHOVAT |
| `09-CaseStudy/docs-mcp/solution/python` | Načítání dokumentace | Python | Moderní nástroje pro dokumentaci a studijní plány | v pořádku | Ano, 2.3.0 | ZACHOVAT |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentace editoru | Konfigurace hostitele | Externí server ve VS Code | v pořádku | Externí hostitel/chování serveru neověřeno | ZACHOVAT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` a kořenový pyproject | Praktická cvičení k pracovním postupům | Python | Prohlížeč/počasí/Nástroje GitHubu, vyhledávání, výslovná schválení | v pořádku | Ano, 2.3.0 | ZACHOVAT |
| `11-MCPServerHandsOnLabs/solution` a requirements-test | Databáze/Praktická cvičení RAG | Python | Moderní nástroje, MRTR, zastaralé volání protokolového logování | zastaralé | Ano, 2.3.0 | MIGROVAT výstup logů na stderr a aktualizovat závislé kontroly/dokumentace **Hotovo ve vrstvě 1:** `sales_summary` protokoly na stderr přes `logging`; test přenosu, pět souborů README praktických cvičení a `VALIDATION.md` aktualizované (viz výsledky) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Anglický výukový text | Učební plán | Dokumentace a vložené úryvky kódu | Současná vysvětlení a historické/zmínky o zastarání | v pořádku | U úryvků kódu použít tabulku SDK příslušného projektu | MIGROVAT zbývající doporučení/pouze navigaci; zachovat přesná varování |
| `01-CoreConcepts/mcp-2026-07-28.md` | Co se změnilo | Historické srovnání | Záměrné příklady před změnou/a po změně přenosového protokolu | v pořádku | Nejde o spustitelnou zastaralou ukázku | ZACHOVAT; nikdy nemazat |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historické doklady | Dokumentace | Starší revize a zaznamenaná omezení | v pořádku | Nejde o spustitelné ukázky | ZACHOVAT historii; doplnit aktuální výsledky |
| `translations/**`, `translated_images/**` | Vygenerovaný učební plán | Vygenerované kopie | Starší zmínky o protokolu, včetně již odstraněných anglických lekcí | zastaralé/odstraněné zmínky | Z přeloženého textu nevyvozovat podporu SDK | Ponechat beze změny; znovu vygenerovat z dotčených anglických zdrojů |

V této počáteční inventuře nejsou potvrzeny žádné nepodporované ukázky SDK označené jako LEGACY.
Nepřidávejte falešný banner LEGACY k SDK s moderní podporou jen proto, že spuštění selhává
na tomto počítači. Chybějící podpora funkcí patří do tabulky mezer.

## Evidence odstranění

Vrstva 2 odstraňuje z výchozího obsahu vrstvy 1 následující soubory. Níže uvedené cesty jsou
historické záznamy, nikoli odkazy na soubory, které již neexistují. Chráněná
lekce o změnách a vygenerované překlady zůstávají beze změny.

| Skutečně odstraněná nebo zachovaná oblast | Důvod | Čím se nahrazuje |
| --- | --- | --- |
| ODSTRANIT `03-GettingStarted/02-client/client_example_rust.rs` | Zastaralý životní cyklus; duplikuje spustitelného moderního klienta Rust a nemá vlastní manifest/ani testovací vstupní bod; odkazuje na neexistující sousední server | [Moderní řešení Rust](../03-GettingStarted/02-client/solution/rust/README.md); lekce o klientovi tento odkaz zachovává a doplňuje poznámku o náhradě |
| ODSTRANIT `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Přenos MRTR je moderní, ale Sampling zůstává zastaralý; srovnání s přímým poskytovatelem duplikuje stávající výuku generování | [Klienti modelů s přímým poskytovatelem](../03-GettingStarted/03-llm-client/README.md), [přímé generování](../05-AdvancedTopics/mcp-sampling/README.md), a [vyvolání MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ODSTRANIT `03-GettingStarted/14-sampling/solution/README.md` a `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Zadání produktu opakuje stejnou zastaralou schopnost a závisí na odstraněném pomocném nástroji poskytovatele | [Poznámka o náhradě v lekci](../03-GettingStarted/14-sampling/README.md); žádné duplicitní zadání ani nefunkční odkaz na budoucí ukázku |
| ODSTRANIT části tutoriálu a úryvky kódu z `03-GettingStarted/14-sampling/README.md` | Starý text nesprávně tvrdil, že MRTR činí Sampling aktuálním | Krátká náhradní poznámka na stávající cestě, s odkazy na přímého poskytovatele/aktuální vyvolání a normativní zastarání/v protokolu změn |
| ODSTRANIT `03-GettingStarted/tests/python/test_sampling.py`; nahradit pouze kontroly ochrany nezávislé na konkrétní schopnosti | Katalog specifický pro ukázku/kontroly poskytovatele již nemají odpovídající ukázku; odstranění nesouvisející ochrany pokračování by snížilo pokrytí | [Testovací přípravek pouze pro vyvolání](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regresní testy MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), a stávající [testy přímého poskytovatele](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` zachovávají vazbu na ověřenou identitu subjektu |
| Samostatné Roots/Názvy složek lekcí Sampling v modulu 05 | Nejde o kandidáty na odstranění: obsah již učí používání explicitního kontextu/přímá API | Zachovat aktuální náhrady a upřesnit poznámky o zastarání |
| Aplikační nástroj Apps pojmenovaný `ping` | Nejde o odstraněné RPC core; běžné `tools/call` názvy definují aplikace | Zachovat funkčnost Apps; upřesnit nebo přejmenovat pouze v případě potřeby, aby se předešlo záměně |

Celkem odstraněno 15 souborů: výpis Rust, 13 souborů kódu a/dokumentace
lekce 14 a testovací soubor Sampling. Trasa lekce zůstává krátkou poznámkou.
Žádné verze SDK se nezměnily; odstranění dvou zastaralých manifestů není zvýšením verze.

Opravy příchozí navigace pokrývají kořenovou stránku `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, lekce o klientovi a pokročilém serveru, Apps
navigaci, dokumentaci sdílených testů Python a aktuální `changelog.md`
vstupní bod. Zmínky o historické revizi protokolu změn/zůstávají jako historie, nikoli jako aktivní
odkazy nebo pokyny. `.github/samples.json` již neregistruje ani jednu
odstraněnou ukázku; kontroly úryvků dokumentace již nevyžadují bloky Python
v náhradní poznámce a regresní testy výběru CI odmítají vyřazené kořenové cesty.

Integrita pokračování, vypršení platnosti, vazba na/volajícího požadavku a totožné opakované přehrání
zůstávají pokryty prostřednictvím skutečného vyvolání SDK. Testovací přípravek není
novou ukázkou mezery, produkčním systémem schvalování ani náhradou za vrstvu 3.

## Mapa učebního plánu

Jazyky označují spustitelný zdrojový kód nebo předvedené úryvky, nikoli překlady.
Modul 03 běžně podporuje Python, TypeScript, C#, Java a Rust; jeho kalkulačka v JavaScriptu
je také plnohodnotným příkladem. Modul 05 je převážně v Pythonu a zahrnuje Javu pro
OAuth a Python pro/C# hostované agenty. Níže uvedené chybějící jazyky neznamenají selhání SDK.

| Modul/lekce | Témata | Jazyky nebo forma |
| --- | --- | --- |
| 00 Úvod; slovníček | Hostitelé, klienti, servery, terminologie | Koncepční obsah |
| 01 Základní koncepty; co se změnilo | Nástroje/zdroje/prompty, metadata, vyhledávání, historické rozdíly | Python, JavaScript, C#, ukázky Java; diagramy migrace |
| 02 Zabezpečení; bezpečnostní opatření; osvědčené postupy a rychlé odkazy | Hranice autorizace, injektáž promptů, důvěra, rozsahy | Koncepční obsah, ukázka CIMD v TypeScriptu |
| 02 Azure Content Safety a průvodce implementací | Hranice bezpečnosti poskytovatele | Koncepční obsah propojený s praktickými ukázkami |
| 03.01 První server | Nástroje a přenosy | Python, TypeScript, C#, Java, Rust |
| 03.02 Klient | Vyhledávání, výpis nástrojů/volání | Python, TypeScript, C#, Java, Rust |
| 03.03 Klient LLM | Přímá integrace poskytovatele spravovaná klientem | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konfigurace hostitele | JSON a odkazy na spustitelné servery |
| 03.05 Stdio | Přenos místním procesem, správné používání stderr | Python, TypeScript, C# |
| 03.06 HTTP streaming | Bezstavové HTTP, průběh vázaný na požadavek | Python, C#, Java, Rust |
| 03.07 Toolkit | Experimenty hostitele/s modelem | Zadání v Pythonu a pokyny pro hostitele |
| 03.08 Testování | Aserce přenosového protokolu a zástupné implementace poskytovatele | Sdílené sady Python, Node, C#, Java, Rust |
| 03.09 Nasazení | Bezstavové nasazení a autorizace | Koncepční obsah |
| 03.10 Pokročilé | Nízkoúrovňové nástroje a ověřování | Python, TypeScript |
| 03.11 Jednoduchá autentizace | Přístupové tokeny/Bearer JWT, rozsahy | Python, TypeScript |
| 03.12 Hostitelé | Konfigurace specifická pro hostitele | JSON a pokyny |
| 03.13 Inspector | Vyhledávání nástrojů, spouštění, ladění | Příkazy Inspectoru |
| 03.14 Poznámka k náhradě Sampling | Odkazy na přímého poskytovatele a vyvolání; zastaralý tutoriál odstraněn ve vrstvě 2 | Pouze referenční informace; bez spustitelné ukázky Sampling |
| 03.15 Apps | UI zdroj, nástroje, izolovaný hostitel | Pouze TypeScript |
| 03.16 Foundry Toolbox | Nástroje externího Toolboxu | Python; vyžaduje cloud |
| 03.17 Bezstavové jádro | Vyhledávání, metadata, explicitní handly, round-robin posluchače, soukromé nápovědy pro mezipaměť | Python, TypeScript, C# |
| 03.18 Vstup s více zpátečními cestami | Vyvolání, rozhodnutí uživatele, chráněný stav, ID opakování, limity opakovaného přehrání | Python, TypeScript, C# |
| 03 Kalkulačky | Implementace nástrojů, chyby, moderní kontroly přenosového protokolu | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktická implementace; stránkování | Nástroje/zdroje/prompty, bezpečnost obsahu, nasazení, stránkování | Python, TypeScript, JavaScript, C#, Java; stránkování v Pythonu |
| 05.01 Integrace | Hranice poskytovatele | Sdílený Python |
| 05.02 Multimodální obsah | Typovaný obrázek/zvuk/textový obsah | Sdílený Python |
| 05.03 OAuth | Moderní MCP chráněné pomocí OAuth | Java/Spring AI |
| 05.04 Explicitní kontext | Povolené argumenty, URI zdrojů, handly s omezenou platností | Sdílený Python |
| 05.05 Směrování | Směrování na úrovni aplikace; pokyny k hlavičkám | Sdílený Python; bez spustitelné brány hlaviček |
| 05.06 Přímé generování | Přímé API poskytovatele, rozpočty, zpracování selhání | Sdílený Python |
| 05.07 Škálování | Repliky a stav aplikace | Koncepční; bez spustitelného příkladu s round-robin |
| 05.08 Zabezpečení | Autorizace pro jednotlivé operace | Odkazy a pokyny pro Python |
| 05.09 Vyhledávání na webu | Nástroje využívající poskytovatele | Python |
| 05.10 Streamování v reálném čase | Omezený průběh/zrušení | Sdílený Python; bez spustitelného příkladu přihlášení k odběru |
| 05.11 Vyhledávání v reálném čase | Dotazy zohledňující kontext | Sdílený Python |
| 05.12 Entra | Identita a autorizace | Pokyny; hranice cloudu |
| 05.13 Integrace agenta Foundry | Most MCP a izolace poskytovatele | Python/notebook |
| 05.14 Inženýrství kontextu | Rozpočty kontextu a načítání | Sdílený Python |
| 05.15 Vlastní přenos | Fronta v procesu přenášející skutečné zprávy MCP | Python |
| 05.16 Funkce protokolu | Zjišťování, vyžádání MRTR, průběh, nápovědy mezipaměti | Sdílený Python |
| 05.17 Protivní agenti | Sdílené nástroje, protichůdné role uvažování | Sdílený Python |
| 05.18 Hostovaný agent | Zjišťování nástrojů, schvalování, vyhledávání nástrojů | Python, C#; vyžaduje cloud |
| 06 Komunita | Návrh příspěvků a omezené nástroje CSV | Python |
| 07 Rané přijetí; servery Microsoft | Kompromisy scénářů a hranice/služeb | Scénáře v Pythonu a koncepční pokyny |
| 08 Osvědčené postupy; doprovodné prvky spolehlivosti | Ověřování, opakování pokusů, idempotence, zrušení | Python |
| 09 Rejstřík případových studií | Produkční vzory a upozornění | Koncepční |
| 09 Azure DevOps/YouTube | Externí automatizace a schválení zápisu | Koncepční/externí |
| 09 API Management | Brána API na nástroje | Externí/pokyny ke cloudu |
| 09 Docs MCP, scénáře 1–3 | Načítání, studijní plány, integrace editoru | Python a konfigurace hostitele |
| 09 Publora | Vzdálené publikování a autorizace | Pokyny k externí službě |
| 09 Cestovní agenti | Orchestrace agentů | Pokyny k externímu příkladu |
| 10 Laboratoř 1 | Modely a hostitelé | Konfigurace sady nástrojů |
| 10 Laboratoř 2 | Nástroje prohlížeče a klient modelu | Python |
| 10 Laboratoř 3 | Server počasí a Inspector | Python |
| 10 Laboratoř 4 | Autorizovaný GitHub/Automatizace VS Code | Python |
| 11.00 Úvod | Integrace databáze | Sdílené řešení maloobchodu v Pythonu |
| 11.01 Architektura | Úložiště/hranice poskytovatelů | Sdílené řešení maloobchodu v Pythonu |
| 11.02 Zabezpečení | Autorizace prodejen a víceklientské prostředí | Sdílené řešení maloobchodu v Pythonu |
| 11.03 Nastavení | Závislosti a místní služby | Python, SQL, kontejnery |
| 11.04 Databáze | Schéma, zabezpečení řádků, vektory | SQL |
| 11.05 Server MCP | Moderní životní cyklus a MRTR | Python |
| 11.06 Nástroje | Omezené maloobchodní dotazy | Python |
| 11.07 Sémantické vyhledávání | Hranice vkládání a načítání | Python, PostgreSQL/pgvector |
| 11.08 Testování | Integrace protokolu a databáze | Python |
| 11.09 VS Code | Konfigurace místního hostitele | JSON |
| 11.10 Nasazení | Chráněná vzdálená hranice | Pokyny; místní ukázka používá stdio |
| 11.11 Monitorování | Protokoly a metriky aplikace | Python; protokolování protokolu vyžaduje migraci |
| 11.12 Osvědčené postupy | Autorizace, zpracování chyb, provoz | Sdílené řešení v Pythonu |
| 12 Nástroje; 12.01 Aplikace Copilot | Nastavení hostitele a schvalování nástrojů | Konfigurace a pokyny |

## Analýza nedostatků

P1 představuje základní server/správnost klienta a nahrazení odstraněné výuky.
P2 představuje volitelná rozšíření, provozní hloubku a další jazykovou paritu.
P3 představuje doplňkové pedagogické materiály. Navrhované cesty nejsou odkazy, dokud nebudou existovat.
Vyhledávání v celém úložišti nenašlo výslovně spustitelný příklad `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ani JSON Schema `2020-12` cvičení.
Implicitní podpora SDK není totéž co lekce procvičující danou funkci.

| oblast | je v současnosti pokryta? (kde) | nedostatek | navrhovaná ukázka | cílový modul | jazyky | priorita (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Bezstavové požadavky a explicitní identifikátory | [03.17](../03-GettingStarted/17-stateless-core/README.md), přidáno ve vrstvě 3 | Uzavřeno pro tři jazyky; distribuované uchovávání stavu je mimo rozsah | Sdílené úložiště aplikace, explicitní identifikátor košíku, dva posluchače, žádná afinita | 03 | Python, TypeScript, C# | P1 |
| Zjišťování a výběr verze | [03.17](../03-GettingStarted/17-stateless-core/README.md), přidáno ve vrstvě 3 | Uzavřeno pro tři jazyky; přesné verze Pythonu ověřené v CI | Skutečné zjišťování přes STDIO, chyby nepodporované otevírací verze, obnova HTTP, pouze moderní klienti SDK | 03 | Python, TypeScript, C# | P1 |
| Vyžádání MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), přidáno ve vrstvě 3 | Uzavřeno pro tři jazyky; přesné verze Pythonu ověřené v CI | Necitlivé uživatelské zadání, přijmout/odmítnout/zrušit, chráněný stav, přesná odezva a nová ID | 03 | Python, TypeScript, C# | P1 |
| Nahrazení Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), přidáno ve vrstvě 3 | Uzavřeno pro tři jazyky | Klíče dokumentů ze seznamu povolených jako běžné argumenty; žádné libovolné cesty ani schopnost Roots | 03 | Python, TypeScript, C# | P1 |
| Nahrazení Sampling | Přímí klienti poskytovatele v 03.03; generování v 05.06; [poznámka k náhradě](../03-GettingStarted/14-sampling/README.md) | Uzavřeno opětovným použitím a novými odkazy na uživatelský vstup napříč jazyky/kontextové odkazy | Žádná duplicitní ukázka datové části Sampling; MRTR neodstraňuje zastaralost Sampling | 03 a 05 | Stávající klienti Python, TypeScript, C#, Java, Rust | P1 |
| Odběry změn | Próza v protokolu/lekce o streamování | Žádný spustitelný výslovně povolený stream, potvrzení, označování oznámení, úklid po odpojení | `mcp-subscriptions` | 05 | Python, TypeScript, C# po ověření zdrojového kódu | P2 |
| Rozšíření Tasks | Text lekce o základních konceptech a migraci | Žádný spustitelný trvalý úkol/get/update/životní cyklus cancel | `mcp-tasks` s explicitním vyjednáním rozšíření a terminálními chybami | 05 | Python, TypeScript, C# po ověření zdrojového kódu; potvrzena mezera v rozšíření moderního klienta Java 2.2 | P2 |
| Aplikace MCP | Spustitelný server TypeScript/hostitel v 03.15 | Python/C# parita a matice hostitelů | Rozšiřte stávající lekci, nikoli další kopii TypeScriptu | 03.15 | Python, C# pouze pokud budou ověřena rozhraní API SDK rozšíření | P2 |
| Rozsah mezipaměti a směrovací hlavičky | [03.17](../03-GettingStarted/17-stateless-core/README.md) kontroly brány a přenosu | Konzistence hlaviček/pokryty soukromé nápovědy s nulovým TTL; izolace zásahů do mezipaměti se stále odkládá | Žádná implementace mezipaměti ani tvrzení o testovaném opětovném použití z mezipaměti | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry a stderr | Protokolovací nástroje stderr a text o monitorování | Žádné cvičení předávání kontextu trasování; maloobchodní řešení stále vydává zastaralé protokolové záznamy | `mcp-observability`, explicitní `_meta` kontext a zachytávání stderr | 05 | Python, TypeScript, C# po ověření zdrojového kódu | P2 |
| Zpevnění autorizace | Ukázka CIMD v TypeScriptu a testy vystavitele | Parita dalších jazyků; nelze předpokládat, že externí autorizační služba byla testována | Rozšiřte stávající lekci o autorizaci, místo abyste ji duplikovali | 02 | Python, C# po ověření podpory SDK pro autorizaci | P2 |
| Úplné JSON Schema 2020-12 | Běžná vygenerovaná schémata | Žádná cílená ukázka `$defs`/`$ref`/kompozice a výstupu, který není objekt | `mcp-json-schema` s místním rozlišením odkazů a limity ověřování | 05 | Python, TypeScript, C# po ověření zdrojového kódu | P2 |
| Před/po migraci | Chráněná lekce 01 o změnách | Žádný spustitelný porovnávací rozdíl migrace | Po ověření příkladů náhrad přidejte do stávající lekce komentovaný rozdíl | 01 | Nejprve Python; neobnovujte zastaralá doporučení | P3 |

## Plán ověření a důkazy

**Inventarizace dokončena:** úplná kontrola sledovaných souborů, manifestů SDK, mapy anglických témat,
porovnání s oficiální specifikací a kontrol podpory v poznámkách k vydání.
**Důkazy o provedení vrstvy 1:** zaznamenané v
[Výsledky vrstvy 1](#layer-1-outcomes-migration-pr). Ukázky, které vrstva 1
nezměnila, nebyly znovu spuštěny a předchozí tvrzení o testování úložiště nejsou novými
důkazy.

Počáteční zjišťování prostředí našlo pouze spouštěč Pythonu z Windows Store, žádné příkazy
Node/npm/Java/Maven/Rust v PATH a spouštěč .NET bez nainstalované
nahlášené sady SDK. Pokus o inventarizaci Pythonu nespustil proces Pythonu a
byl zastaven; dokončená inventarizace použila PowerShell/místo .NET.
Po konkrétních selháních způsobených chybějícími nástroji zkuste jejich izolované zajištění, aniž byste
měnili sdílená nastavení počítače. Nedostupný běhový modul nesvádějte na
sandbox a neoznačujte ukázku chybně jako LEGACY.

U každé změny/nebo nové ukázky zaznamenejte: přesnou verzi SDK/běhového prostředí, příkaz sestavení/a testu,
kód ukončení, chyby/verze protokolu, metadata požadavku, `resultType`, nápovědy mezipaměti,
zpřístupněné funkce a výsledek Inspector 2.17.0. Při upozorněních na zastaralost test selže.
U surového HTTP ověřte povinné hlavičky a nepřítomnost stavu relace protokolu.
Hranice poskytovatelů simulujte pouze v testech; kontroly živého poskytovatele vykazujte samostatně.
Ukončete každý proces spuštěný při ověřování.

Spusťte ověření cílů odkazů a fragmentů v angličtině i překladech,
a oddělte předchozí chyby překladu od regresí. Překladové soubory
nelze opravovat ručně. Dostupnost externích odkazů je samostatná síťová
kontrola; pouhé hledání syntaxe Markdownu není kontrola odkazů.
Netvrďte, že neexistují nefunkční odkazy, dokud některá kategorie zůstává nezkontrolovaná nebo nevyhovující.

## Výsledky vrstvy 1 (migračního PR)

Datum: 2026-12-04. Větev `leestott-migrate-samples-mcp-2026-07-28`.

### Provedené změny

| Cesta | Změna | Důvod |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` protokolové záznamy `sales_summary row_count=<n>` přes Python `logging` (stderr) místo `ctx.session.send_log_message` | Schopnost protokolového Logging je od 2026-07-28 zastaralá; pomocná funkce SDK vyvolala `MCPDeprecationWarning` (při základním běhu 4 upozornění) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Volání `logging.basicConfig(level=logging.INFO)` ve vstupním bodě testovacího serveru | Zajistěte pozorovatelnost řádku stderr v testu přenosu |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` přípravek zachytává stderr; `test_wire_mrtr_and_stderr_logging` ověřuje, že není `notifications/message` ani při `io.modelcontextprotocol/logLevel: info`, ověřuje řádek stderr a ověřuje, že opakovaný pokus neodesílá oznámení protokolu | Nahrazuje ověření, že dorazí oznámení protokolového záznamu |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Text lekce nyní říká, že provozní protokoly se zapisují do stderr a že oznámení protokolových záznamů se nevydávají; `08-Testing` ukazuje příkaz `-W error` pytest | Udržuje anglické lekce v souladu s kódem |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Aktualizované řádky a pododdíl „opětovné ověření 2026-12-04“ | Zaznamenává odchylku a důkazy |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` uvádí 2026-07-28 (bylo 2025-11-25) | Zastaralý štítek; kód už používal `serveStdio` s `legacy: "reject"` |
| `changelog.md` | Nový záznam „4. prosince 2026“ | Konvence úložiště pro významné změny |

### Aktualizace verzí SDK

Žádné. Všechny manifesty již odpovídají cílovým verzím připnutým v AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 s adaptérem Node 2.1.2, C# 2.4.0 na net10.0, Java SDK
2.2.0 se Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Minimální podporované verze v tabulce SDK výše jsou uvedeny samostatně a nic nebylo vráceno na nižší verzi.
Vstupní body ověřeny

### statická kontrola, změna není potřeba (Oblast)

| Důkazy | Výsledek | TypeScript |
| --- | --- | --- |
| klienti JavaScriptu/připnuti na 2026-07-28 | `versionNegotiation` Moderní; beze změny | TypeScript |
| servery stdio JavaScriptu/Moderní; beze změny | `serveStdio(..., { legacy: "reject" })` | TypeScript |
| servery HTTP JavaScriptu/přenos pro každý požadavek | `createMcpHandler` Moderní; beze změny | C |
| Každý klient nastavuje# | ; servery HTTP používají `McpClientOptions { ProtocolVersion = "2026-07-28" }`Moderní; beze změny `WithHttpTransport(o => o.Stateless = true)` | Java |
| Každý import je | ; servery Spring AI vybírají `io.modelcontextprotocol.modern.*`Moderní; beze změny `MODERN` | Servery Rust stdio |
| Volají (`01-first-server/solution/rust`, `samples/rust`) | ale přepisují `.serve(stdio())` na `supported_protocol_versions()` pouze. V rmcp 3.12.1 `[V_2026_07_28]` odpovídá `serve_server_with_ct_inner` , přijímá první požadavek s úplným vloženým `server/discover`, a odmítá `_meta`protože `initialize` nenachází žádnou verzi s navázáním spojení. Upozornění inventarizace ohledně `negotiate_protocol_version` platí pro stranu klienta. `serve()` Moderní podle kontroly zdrojového kódu; | NEOVĚŘENO spuštěním **nebyl zajištěn nástrojový řetězec Rust; žádný soubor Rust nebyl změněn** (no Rust toolchain provisioned; no Rust file changed) |
| Python `docs_client.py` | Výchozí je `PROTOCOL_VERSION` se skutečným `send_discover`; `--legacy-server` je volitelné a vyžaduje explicitní externí koncový bod, vypisuje upozornění na stderr a je odmítnuto pro přibalenou ukázku | Záměrná možnost z důvodu kompatibility; beze změny |
| Python `ClientSession(*streams)` v `05-AdvancedTopics/samples/queue_transport.py` | Spuštěno s `python -W error`: zjišťování uvádí 2026-07-28, `tools/list` a `tools/call` proběhnou úspěšně, návratový kód 0 | Moderní; beze změny |
| Osamocená `client_example_rust.rs`, složky vzorkování lesson-14 | Nedotčeno | Patří do vrstvy odstraňování |

### Důkazy o ověření

Hostitelská běhová prostředí byla zřízena v izolované složce relace; nebylo změněno žádné sdílené
prostředí. Python 3.13.17 (oficiální balíček NuGet), Node 26.14.0
(Ověřeno pomocí SHA-256 oproti oficiálnímu `SHASUMS256.txt`) a npm 11.21.3.

| Kontrola | Příkaz (z uvedeného adresáře) | Výsledek |
| --- | --- | --- |
| Základní stav Labs před opravou | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` v `11-MCPServerHandsOnLabs/solution` | 39 úspěšných, 1 přeskočený, 4 `MCPDeprecationWarning` z `server.py:99` |
| Filtr zachytí starý kód | Stejný příkaz se starým `server.py` obnoveným | 4 selhání |
| Labs po opravě | Stejný příkaz | 39 úspěšných, 1 přeskočený, žádná upozornění (závěrečný běh 2026-12-04 16:42 UTC) |
| Instalace Labs a kompilace (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Žádné nefunkční požadavky; návratový kód 0 |
| Sestavení stdio TypeScriptu | `npm ci` poté `npm run build` v `03-GettingStarted/05-stdio-server/solution/typescript` | Návratový kód 0 |
| Wire test stdio TypeScriptu | Přímé JSON-RPC přes stdio | `server/discover` vrací `resultType: "complete"` s `supportedVersions: ["2026-07-28"]`; `tools/list` a `tools/call` proběhnou úspěšně; `ping` a `initialize` vracejí -32601; stdout obsahuje pouze JSON-RPC |
| Inspector stdio TypeScriptu | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` a `tools/call` | Proběhne úspěšně |
| Ukázka přenosu fronty | `python -W error queue_transport.py` v `05-AdvancedTopics/samples` | Návratový kód 0 |
| Kontrola Markdownu | `markdownlint-cli2` na 7 změněných souborech Markdownu ve srovnání se základní verzí | 351 nálezů před i po; žádné nové nálezy (všechny existovaly už dříve, hlavně MD013/MD022/MD032 ve starých `changelog.md` záznamech) |
| Místní odkazy a fragmenty | Skript nad 7 změněnými soubory Markdownu | Zkontrolováno 80 místních odkazů, 0 chybějících, 0 chybných fragmentů |

### NEOVĚŘENÉ položky a blokátory

- **Databázové testy Labs.** Jeden test je přeskočen, protože `TEST_DATABASE_URL` není nastaveno. Nebyla k dispozici živá instance PostgreSQL/ani pgvector.
- **Místní `httpx2` připnutí verze.** `requirements-test.txt` připíná verzi 2.17.0; jediný dosažitelný index (zastaralá proxy serveru Microsoft pro balíčky) končí u verze 2.16.2 a `files.pythonhosted.org` z tohoto hostitele selže při navazování TLS spojení. Místní sada Labs byla spuštěna s verzí 2.16.2. Nebyly použity příznaky obcházející TLS ani globální instalace. **Aktualizace upstream CI nahlášená koordinátorem:** [úloha Labs pro Linux vrstvy 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) nainstalovala přesnou verzi `mcp==2.3.0` a `httpx2==2.17.0`; `python -m pytest -q` vrátila `39 passed, 1 skipped in 3.00s` na `2026-12-04T16:51:34.6614726Z`. Tím je vyřešeno spouštění Labs offline s přesnou verzí v CI, nikoli omezení místního zrcadla.
- **Inspector pro server Labs.** Pro tuto změnu nebyl znovu spuštěn; dříve zaznamenaný běh je uveden v `VALIDATION.md`. Wire test stdio ověřuje stejné chování.
- **Webový režim Inspectoru.** Inspector 2.17.0 ve výchozím nastavení používá éru staršího protokolu, takže jednorázové běhy CLI proti serverům podporujícím pouze moderní protokol jsou odmítnuty, pokud není předán parametr `--protocol-era modern` . Stávající `npm run inspector` skripty a soubory README nebyly změněny; uživatelé vybírají moderní éru v uživatelském rozhraní. Zaznamenáno pouze jako pozorování.
- **Připnutí verze stdio TypeScriptu.** `serveStdio` připíná spojení k verzi prvního požadavku. Neplatný `protocolVersion` jako první požadavek vrací -32022, ale jiná verze po platném prvním požadavku není odmítnuta. To odpovídá poznámce k migraci TypeScript SDK 2.4.0 a nejde o chybu ukázky.
- **Ve vrstvě 1 nebylo spuštěno:** ukázek Java, C# a Rust (nebylo zřízeno JDK/Maven, .NET SDK ani nástrojový řetězec Rust a žádný z těchto kódů se nezměnil), stejně jako sad ukázek, kterých se vrstva 1 nedotkla. Nepovažujte to za mezery v podpoře ani za stav LEGACY.
- **Základní stav odkazů v repozitáři (nahlášený koordinátorem).** Bylo prověřeno 8 375 sledovaných souborů Markdownu a 36 470 kandidátů na místní cíle; odfiltrováno 56 falešně pozitivních nálezů v inline kódu. Chybějící místní cíle: anglické 0, generované překlady 2 413 (například `translations/ar/01-CoreConcepts/README.md:71` do `./mcp-2026-07-28-release-candidate.md`, a `translations/ar/02-Security/README.md:492` do `./mcp-security-best-practices-2025.md`). Tyto odkazy pocházejí z doby před touto prací a nelze je upravovat ručně. Externí odkazy HTTP (54 630 výskytů) a 973 odkazů obsahujících fragment nebylo ověřeno, proto netvrdíme, že „neexistují žádné nefunkční odkazy“ v celém repozitáři.

### Klasifikované výjimky grep

Doslovné vyhledávání s nulovým počtem shod záměrně nebylo provedeno. Zbývající výskyty mimo
chráněnou migrační lekci jsou:

- Negativní tvrzení, že `Mcp-Session-Id` chybí: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, a testy v Javě a Rustu.
- `05-AdvancedTopics/tests/test_advanced.py:195`, které tvrdí, že `ping` a `logging/setLevel` jsou odmítnuty.
- Historický nebo vysvětlující `2025-11-25` text v `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` a `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lekce 14 `sampling_callback` a `03-GettingStarted/tests/python/test_sampling.py` byly přítomny ve vrstvě 1; obě jsou odstraněny ve vrstvě 2.
- Veškerý `translations/` obsah, který se znovu generuje, místo aby se upravoval.

### Anglické soubory vyžadující opětovné vygenerování překladů

Překládá se pouze Markdown. `translations/` nebyl upraven.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Změny mimo Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) a tato pracovní zpráva nevyžadují nové vygenerování.

## Výsledky vrstvy 2 (PR pro odstranění)

Datum: 2026-12-04. Větev `leestott-mcp-invalid-sample-removals`.
Základ: `leestott-migrate-samples-mcp-2026-07-28` na
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Registr [odstranění](#removal-ledger) zaznamenává každé skutečné odstranění a jeho
náhradu. Žádná aktualizace SDK, nová ukázka kurikula ani ruční úprava překladu.

### Důkazy o ověření odstranění

Místní běhové prostředí: izolovaný CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, a httpx2 **2.16.2**.
Verze poskytovatele je diagnostickou náhradou, nikoli verzí
OpenAI 3.61.0 připnutou v repozitáři; omezení viz níže. Žádný manifest nebyl vrácen na starší verzi.
Node 26.14.0 spouští přímo uložený v mezipaměti spouštěč Inspectoru 2.17.0, přičemž
`MCP_CATALOG_PATH` je omezeno na artefakty relace, nikoli na domovskou složku uživatele.
Všechny níže uvedené příkazy se spouštějí z kořenového adresáře repozitáře, pokud není uvedeno jinak.

| Kontrola | Příkaz nebo důkaz | Výsledek |
| --- | --- | --- |
| Cílené navazující testy/regresí ověřování | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 úspěšných za 4,20 s; žádná upozornění |
| Zachovaná sada Pythonu modulu 03 | Stejné příznaky upozornění s `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 úspěšných za 39,72 s; skutečné stdio SDK/HTTP, hranice přímého poskytovatele byla simulována, žádná upozornění |
| Sběr testů, závislosti, syntaxe | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 shromážděných; žádné nefunkční požadavky; návratový kód 0 |
| Výběr sady a registr | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 úspěšných; vybráno 30 spustitelných kořenových sad; žádný kořen odstraněné ukázky |
| Stávající aktuální náhrada MRTR | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Návratový kód 0; `Protocol: 2026-07-28 complete`, sedm nástrojů, výsledky zdroje/výsledky výzev, `beginner brief about weather`, tři pozorování |
| Inspector, přípravek pouze pro testy | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; opakování s `--method tools/call --tool-name list_records` | Vypisuje `record` a `list_records`; vrací prázdný seznam, `isError: false`; návratový kód 0 |
| Inspector, zachovaný server MRTR | Stejný `tools/list` příkaz s `05-AdvancedTopics/samples/advanced_server.py` | Sedm aktuálních nástrojů; návratový kód 0. Interaktivní vyžádání souhlasu ověřily testy klienta SDK/nikoli toto volání CLI |
| Všechny místní odkazy a kotvy v anglických souborech | Pouze pro čtení `md_link_audit.py --english` z relace vrstvy 1, se zprávou JSON v této relaci | 177 anglických souborů Markdownu, 1 696 místních odkazů, 0 chybějících cílů, 0 chybných fragmentů; 1 061 externích odkazů nebylo načteno |
| Místní cíle v celém repozitáři | Koordinátorův inline/referenční audit PowerShellu po přípravě odstranění | 8 372 souborů Markdownu, 36 370 kandidátů na místní cíle, anglicky 0 chybějících; v generovaných překladech 2 468 chybějících |
| Chráněné soubory a odstranění | `git diff --cached --exit-code` překladů, přeložených obrázků, lekce o změnách a obou náhradních lekcí modulu 05; kontroly existence souborů pro všechny odstraněné cesty | Chráněný obsah beze změny; odstraněné cíle nejsou přítomny |

Zachované pokrytí: průběžné `input_required` a dokončené výsledky, zjišťování,
nápovědy mezipaměti, chyby nepodporovaných verzí, chybějící schopnost vyžádání souhlasu,
pozměněný/prošlý stav, změněné argumenty, opětovné použití pro nesprávný nástroj, ověřené
vázání subjektu, přijatý/odmítnutý/zrušený vstup a totožné opakované přehrání.
Nezpracované opakované pokusy o autorizaci nyní používají nová ID JSON-RPC. Stávající negativní
wire aserce pro odstraněné hlavičky/a metody zůstávají zachovány.

### Zbývající omezení odstranění

- **Kontrola Markdownu není čistá.** Výchozí nastavení `markdownlint-cli2` u deseti
  změněných souborů Markdownu hlásí 757 nálezů oproti 747 v základní verzi vrstvy 1
  Pouze MD013 (délka řádku 80 znaků) se vyskytuje na přidaných řádcích, především v
  požadovaných inventárních/tabulkách s důkazy; žádná nová porušení pravidel kromě délky řádků.
  Repozitář požaduje přiměřenou délku, nikoli pevný limit. Stávající
  formátování nebylo v rámci této vrstvy odstraňování přepracováno.
- **Přesná místní sada závislostí: NEOVĚŘENO.** Nakonfigurovaná proxy balíčků
  má OpenAI pouze do verze 3.60.0, takže instalace nezměněného
  `openai==3.61.0` požadavku selže. Přímé připojení k PyPI selže při navazování TLS spojení s
  `files.pythonhosted.org`. Běh 47 testů používá diagnostickou verzi OpenAI 3.60.0;
  neprokazuje přesnou verzi poskytovatele. Nebylo použito žádné nezabezpečené obejití TLS,
  změna nastavení sdíleného počítače ani změna připnuté verze v repozitáři.
- **Generované překlady je třeba znovu vytvořit.** 2 468 chybějících místních
  cílů tvoří 2 413 cílů ze základního stavu plus **55 nových zastaralých odkazů**:
  `translations/<language>/03-GettingStarted/02-client/README.md` stále odkazuje
  na `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Anglický zdrojový kód klienta nyní odkazuje na spustitelné řešení. Znovu vygenerujte
  všech 55 protějšků, místo abyste je upravovali ručně nebo ponechali nepravou náhražku kódu.
- **Rozsah odkazů.** Audit regulárním výrazem v celém repozitáři nenačítá svých 54 491 kandidátů na
  externí odkazy ani neověřuje svých 981 kandidátů obsahujících fragment.
  Samostatný anglický audit ověřuje místní fragmenty Markdownu, nikoli všechny
  kotvy přeloženého obsahu ani celý vykreslený web. Počty kandidátů se liší od
  počátečního auditu, protože falešně pozitivní nálezy v inline kódu se filtrují dříve.
  Jde o nulový počet nefunkčních místních odkazů v angličtině, nikoli o nulu v celém repozitáři.
- **Běhová prostředí nezměněných ukázek.** Rust, Java a C# nebyly lokálně spuštěny;
  příslušné SDK nejsou nainstalovány a jejich zdrojový kód se nezměnil.
  Volání živého poskytovatele a autorizace v cloudu zůstávají **NEOVĚŘENÉ** bez
  přihlašovacích údajů. Nový přípravek slouží pouze k testování, nejde o novou lekci připravenou k nasazení.
- **Netvrdí se doslovný nulový počet shod grepem.** Odstraněná slova označující funkce
  zůstávají v negativních testech, historických záznamech, vysvětleních zastarání,
  chráněné lekci „What's changed“, neměnných překladech a názvu nástroje
  Apps. Aktivní implementace Sampling v lekci 14 jsou odstraněny; názvy
  nebyly zastřeny za účelem vytvoření nulového počtu shod.

### Anglické zdroje pro regeneraci vrstvy 2

Regenerujte tyto změněné anglické zdroje ve vygenerovaných jazycích uvedených
níže; neupravujte ručně přeložené soubory:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Sjednoťte nebo odstraňte zastaralé vygenerované protějšky těchto odstraněných zdrojů
prostřednictvím pracovního postupu překladu:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Tato pracovní zpráva a ne-Markdownové soubory přípravného prostředí/konfigurace/a testovací soubory nepotřebují
regenerovat překlady. Stávající vygenerované odkazy mohou zůstat zastaralé
do spuštění tohoto pracovního postupu; v tomto PR se netváříme, že byly opraveny.

### Žádost o vyčištění překladů: blokováno

V následném požadavku bylo požadováno odstranění zastaralých překladů. Kontrola sledovaných cest
našla **165 skutečně osiřelých přeložených souborů**: každá ze tří výše uvedených odstraněných cest README v angličtině
má protějšky ve všech 55 vygenerovaných jazycích.
Kořenové soubory README lekce 14 v 55 přeložených jazycích stále mají anglický zdroj (nyní
náhradní poznámku), stejně jako 55 klientských lekcí obsahujících zastaralé odkazy na Rust
. Těchto 110 souborů je třeba regenerovat, nikoli mazat jako celky.

Zdokumentovaný pracovní postup Co-op Translator na této větvi není k dispozici:
`.github/workflows/` obsahuje pouze `samples-ci.yml`. Aktivní seznam pracovních postupů v repozitáři
také neobsahuje pracovní postup pro vyčištění překladů. Proto/nebylo možné spustit automatické vyčištění. Nepoužily se žádné ruční úpravy
vygenerovaných souborů ani náhradní skript pro jejich mazání. Správci repozitáře musí obnovit
schválený překladatelský proces, aby sjednotili 165 osiřelých souborů a
regenerovali dotčené zdroje; toto PR netvrdí, že se tak stalo.
Výsledky vrstvy 3

## funkčního PR (Datum: 2026-12-04. Nové ukázky používají stávající verze závislostí připnuté v repozitáři, nikoli)

nižší minimální verze prvního vydání s podporou. Žádné vygenerované překlady nebyly upraveny.
Bezstavová základní ukázka

### Přidána

s Pythonem, [03.17](../03-GettingStarted/17-stateless-core/README.md) TypeScriptem a servery C
a klienty SDK. Dva nezávislé HTTP listenery# sdílejí omezené úložiště v rámci procesu; třetí listener předává požadavky metodou round-robin.
Tím se ověřují handly sdílené mezi listenery, nikoli trvalé úložiště v oddělených procesech.
Všechny listenery jsou dostupné pouze přes loopback. Veřejné přihlašovací údaje pro výuku nejsou skutečné
ověřování a
nikdy neposkytuje vlastníka. `clientInfo` Implementace

| Nové připnuté verze | Důkazy sestavení | a spuštění/Inspector 2.17.0, moderní STDIO | Python |
| --- | --- | --- | --- |
| mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Pět testů prošlo v Pythonu 3.13.17 s | ; místní httpx2 měl verzi 2.16.2, takže ověření HTTP s přesně připnutou verzí je `-W error`NEOVĚŘENO **a** | `tools/list` prošlo ve stejném diagnostickém prostředí `tools/call create_basket` TypeScript |
| modulární klient | server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3/; pět testů prošlo v Node 26.14.0 | `npm run build`a | `tools/list` prošlo `tools/call create_basket` C |
| ModelContextProtocol# | AspNetCore 2.4.0; net10.0 / Sestavení SDK 10.0.404: nula upozornění | chyb; pět testů prošlo/a | `tools/list` prošlo `tools/call create_basket` Příkazy jsou v README každého jazyka. Společný testovací ovladač využívající pouze standardní knihovny |

spouští skutečné implementace SDK a zaznamenává skutečný HTTP provoz klientů SDK.
Ověřuje zjišťování, metadata v každém požadavku, odpovídající směrovací
hlavičky,
, soukromé `complete`nápovědy seznamu nástrojů s TTL nula, stabilní pořadí nástrojů,/nepodporovanou verzi
, chybějící metadata (`-32022`), neshodu (`-32602`)pojmenované hlavičky
, pokračování mezi replikami, odmítnutí nesprávného vlastníka, nepovolené (`-32020`)klíče dokumentů, idempotentní přidávání a odmítnutí na hranici místního HTTP.
Nové procesy STDIO nezávisle ověřují odmítnutí verze při otevření.
Při revizi byla odhalena chyba brány TypeScriptu, kterou zakrývala normalizace hlaviček v testovacím záznamníku.

Přímé požadavky s chunked přenosem před opravou reprodukovaly HTTP 500.
Brána nyní odstraňuje příchozí
hlavičku `Transfer-Encoding` spolu s
před předáním jejího bufferovaného těla pomocí `Content-Length` Sdílený test mezi replikami odesílá skutečné požadavky na vytvoření a pokračování s chunked přenosem `fetch`.
přímo přes všechny tři brány, bez záznamníku.
Obnovení přesně připnutých verzí Pythonu selhalo vůči nakonfigurovanému proxy, protože proxy končí

u httpx2 2.16.2. Zabezpečený opakovaný pokus vůči PyPI našel verzi 2.17.0, ale selhalo navázání TLS
s files.pythonhosted.org. Připnuté verze nebyly sníženy a ověřování TLS
nebylo vypnuto. CI s přesně připnutými verzemi následně prošlo, jak je uvedeno níže. Protokoly ukončování C v Inspectoru
zahrnují zrušení automatického odběru; příkazy končí s nulovým návratovým kódem.# Nejde o upozornění na zastarání ani o lekci s testovanými odběry.
Ukázka s více koly komunikace
Přidána

### ve stejných třech

jazycích se stejnými připnutými verzemi SDK [03.18](../03-GettingStarted/18-multi-round-trip/README.md) a runtime. Nástroj pouze pro čtení
požaduje nezávadnou volbu stylu. Python/a TypeScript explicitně opakují pokusy; `preview_note` C
používá obslužnou funkci vstupu SDK. Všichni klienti čekají na rozhodnutí./Implementace
Ochrana stavu a zpracování oprávnění# Důkazy sestavení

| a spuštění | Inspector 2.17.0 | Python/SDK | , náhodný klíč, vazba na volajícího |
| --- | --- | --- | --- |
| požadavek, desetiminutové TTL; explicitní kontrola oprávnění formuláře | Pět testů prošlo s `RequestStateSecurity`; místní httpx2 2.16.2 znamená, že přesná verze 2.17.0 je/NEOVĚŘENA | Moderní zjišťování přes STDIO a `-W error`prošlo **TypeScript** | kodek SDK s podpisem, náhodný klíč, vazba na metodu volajícího `tools/list` , kontrolované téma nástroje |
| a TTL; SDK kontroluje každou novou žádost o vstup | Sestavení prošlo; prošlo pět testů/Moderní zjišťování přes STDIO a/prošlo | C | Dočasná ochrana dat s omezenou dobou platnosti, vazba na metodu volajícího `tools/list` , téma |
| nástroje# | ; výslovná výjimka pro oprávnění/Sestavení: nula upozornění/chyb; pět testů prošlo/Moderní zjišťování přes STDIO a | prošlo/Pokrytí zahrnuje nezpracované | a `tools/list` výsledky, chybějící |

oprávnění formuláře pouze s URL, kontroly oprávnění při opakovaném vyžádání, přijetí `input_required` odmítnutí `complete` zrušení, neplatný/styl, chybějící odpověď, změněný stav, vypršení platnosti, jiné téma
volajícího a/bezpečné opakované přehrání náhledu pouze pro čtení. Testují se skuteční klienti SDK přes/STDIO a HTTP, včetně odmítnutí
zrušení/nerozpoznaného vstupu. Zaznamenaný HTTP
provoz dokládá nová ID opakovaných pokusů, přesnou ozvěnu stavu, nezměněné argumenty,
, oprávnění formuláře, metadata a směrovací hlavičky./Spuštění Inspectoru dokládá pouze zjišťování,/nikoli
interaktivní dokončení.
`inputResponses`Python a C
odmítají chybějící oprávnění formuláře při každém volání nástroje. TypeScript **kontroluje novou žádost o vstup; úplný výsledek po již existující odpovědi další kontrolu oprávnění nepotřebuje.** Žádný jazyk nepovažuje integritu stavu za vynucení jednorázového použití. Tokeny TypeScriptu jsou podepsané, nikoli šifrované. Všechny klíče

jsou pouze v rámci procesu; netvrdí se, že bylo testováno produkční ověřování identity, trvalé úložiště nonce, distribuovaná# služba klíčů ani externí poskytovatel.
Zbývající nedostatky a hranice ověření
Implementace P1 a parita primárních jazyků jsou zajištěny. Přesné
spouštění závislostí Pythonu zůstává překážkou místního prostředí, nikoli nedostatkem SDK;
přesné verze v linuxovém CI pro obě nové ukázky Pythonu následně prošly.
Linuxové CI vrstvy 2 samostatně nainstalovalo mcp 2.3.0 a prošlo 47 sdílených testů

### spuštění 47383895934

- což není důkaz pro tyto nové ukázky ani pro httpx2 2.17.0.
  P2: odběry, Tasks, předávání OpenTelemetry, pokročilé testy JSON Schema,
  ověření izolace zásahů do mezipaměti a další jazyková parita ověřování
  Apps
  ([jsou odloženy. Stávající příklady TypeScriptu](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  a CIMD v C se neduplikují.
- Omezení rozšíření moderního klienta v Javě 2.2 zůstává samostatně
  zjištěným nedostatkem poznámek k vydání; nebyla odvozena žádná nová tvrzení o nepodporovaných SDK./Obě skupiny jsou zaregistrovány ve stávajícím mechanismu CI pro ukázky. Změny sdíleného
  ovladače vybírají všech šest ukázek; testy specifické pro lekci vybírají odpovídající/tři jazykové varianty. Sada testů výběru prošla 53 testy.
  Všech osm nových souborů README prošlo markdownlint-cli2 0.24.2 s vypnutým MD013,
  protože tento repozitář nestanovuje pevný limit délky řádků. Dokumentace závislostí je vyloučena.
- Cíle anglických zdrojů v místním repozitáři a fragmenty nadpisů se kontrolují samostatně od
  externích URL a vygenerovaných překladů. Audit připravených zdrojů zkontroloval
  185 anglických souborů a 1 748 místních odkazů: žádné chybějící cíle ani nesprávné
- fragmenty; 1 087 externích odkazů nebylo načteno. Dostupnost externích HTTP odkazů a
  oprava vygenerovaných překladů zůstávají
  `node_modules` NEOVĚŘENY
- ; stále platí překážka čištění vrstvy 2. Netvrdí se, že v celém repozitáři nejsou žádné nefunkční odkazy.
  Opakovaný audit vzorců ve sledovaných souborech stále nachází historická vysvětlení,
  negativní testy, stávající obsah zajišťující kompatibilitu a vygenerované překlady.
  Nové servery neimplementují odstraněné operace; tvrzení o jejich absenci ve
  sdíleném ovladači jsou záměrná. Historický inventář se nemaže za účelem **vytvoření doslovného výsledku s nulovým počtem shod.** Bezpečnostní následné kroky
  Třídění otevřených problémů nenalezlo žádný běžný otevřený problém hlásící bezpečnostní chybu.
- Upozornění Dependabotu 1599
  a 1601 identifikují zranitelnosti
  v řešeních Pythonu pro klienta modelu a omezené ověřování. Samostatný commit připíná obě verze na 1.2.2,
  první opravené vydání pro
  GHSA-mf9w-mj56-hr94

### CVE-2026-28684

Šest cílených testů ověřování klienta modelu
prošlo při nastavení upozornění jako chyb./Tyto ukázky načítají soubory dotenv; použití dotčených API pro přepis uvedených v bezpečnostním doporučení `python-dotenv==1.2.1` nebylo zjištěno, proto se netvrdí, že jsou ukázky zneužitelné.
Živé kontroly GitHubu hlásí, že upozornění 1599
a 1601 zůstávají otevřená, dokud se tato oprava nedostane do výchozí
[větve a neproběhne nové skenování. Upozornění 1602 / a 1603 jsou nyní opravená poté, co odstranění z lekce 14 dorazilo do main; 1310 je již opravené. Žádná upozornění nebyla ručně uzavřena.](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Závěrečné obnovení npm také odhalilo dvě tranzitivní/bezpečnostní upozornění v
obou nových souborech zámků TypeScriptu: kritické
GHSA-ghv9-86vm-4v8m

a závažné/GHSA-m6qr-m48x-3xhh
Obě se týkají vyřešené verze 7.0.6 a jsou opravené ve verzi 7.1.0. Klienti ukázek/spouštějí opravené spustitelné soubory, místo aby přijímali libovolné příkazy; toto
zjištění závislosti netvrdí, že byla prokázána zneužitelnost ukázek.

Nakonfigurované zrcadlo npm neobsahuje verzi 7.1.0 a přímé připojení TLS k registru npm selhalo. `cross-spawn` Podle stávající konvence lekce 3.05 nyní oba nové manifesty přepisují závislost
na archiv vydání 7.1.0 z upstreamu, dostupný na neměnném commitu
[. Označený štítek vydání byl ověřen](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
přes GitHub; jeho podpis GPG ověřen nebyl. npm vygenerovalo položky zámku a [hodnoty integrity SHA-512 a](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
ověřilo archiv.
uvádí v každé ukázce pouze verzi 7.1.0. Obě sestavení a všech deset testů TypeScriptu
znovu prošly. Připnuté verze MCP SDK se nezměnily.

Následný
pokus selhal s HTTP 429 na nakonfigurovaném proxy pro audit
`cross-spawn` . Duplicitní audit druhé ukázky nebyl po dosažení limitu požadavků spuštěn.
`515dc55a97592a3d96745b8ed47d084baff00f1f`Proto je čerstvý úplný audit npm
NEOVĚŘENÝ
a netvrdí se, že nejsou žádné zranitelnosti; konkrétní rozsahy obou upozornění a `npm ci` opravená verze z upstreamu byly nezávisle ověřeny přes GitHub. `npm ls cross-spawn`
Důkazy CI po otevření funkčního PR
Běh 47389520063

úspěšně dokončen při revizi `npm audit --json` před samostatným následným krokem pro cross-spawn. Všech šest nových úloh ukázek prošlo.
Úloha bezstavové ukázky Pythonu
nainstalovala **a prošla**, pěti testy za 5.978 s; úloha MRTR
nainstalovala stejnou přesně připnutou verzi a
prošla pěti testy za 9.536 s. Tím je vyřešeno spouštění s přesně připnutou verzí pro tyto

### nezměněné zdroje Pythonu, aniž by se zamlčelo omezení místního zrcadla.

[Sdílená úloha Pythonu](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
nainstalovala dotenv 1.2.2 a prošla 47 testy. `271314b463f09e460101b68ab10130c1373491f5`,
Následné změny TypeScriptu týkající se pouze závislostí byly znovu sestaveny a otestovány
místně; tento dřívější běh CI není důkazem pro jejich konečné soubory zámků. `145239511138` Anglické zdroje pro regeneraci vrstvy 3 `httpx2==2.17.0` x
x `145239511018` x
x
x
x `145239515462` x
x
x

### x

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

Pracovní zpráva a kód/konfigurace/testovací soubory nevyžadují překlad.
Vrstva odstranění již byla sloučena prostřednictvím PR 1353; PR s touto funkcí cílí na main
bez rebase nebo opětovného zahrnutí těchto odstranění.

## Oddělení PR a opětovné generování překladů

1. `chore(samples): migrate to MCP spec 2026-07-28`: tento soupis, zbývající
   migrace, související testy/dokumentace a skutečné důkazy o ověření.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: schválený rozsah
   odstranění, poznámky k náhradám, odkazy a registrace testovacích sad; uveďte důvody.
3. `feat(samples): add MCP 2026-07-28 samples`: nejprve vzorky P1, jeden commit na
   nový vzorek, spustitelná jazyková parita, poté P2 pouze tam, kde je podporováno a ověřeno.

Každý PR musí obsahovat příslušné tabulky, skutečné změny verzí (včetně
„žádné“, pokud již verze odpovídají), důkazy o provedení, nevyřešené nedostatky a
přesný seznam anglických souborů vyžadujících opětovné vygenerování překladů.
Následné PR závisejí na předchozí vrstvě; nepřidávejte nový obsah, než bude
vrstva odstranění zkontrolována. Neslučujte žádný PR automaticky.

Skutečný seznam anglických zdrojů vrstvy 1 je v části
[Výsledky vrstvy 1](#english-files-needing-translation-regeneration); seznam vrstvy 2 je v části
Výsledky vrstvy 2 [Výsledky vrstvy 2](#english-sources-for-layer-2-regeneration).
Vrstva 3 musí přidat vlastní `git diff --name-only` seznam. Odpovídající vygenerované
jazyky jsou: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Opětovné generování může být potřeba také u anglických migrací, které předcházejí tomuto snímku:
2 896 odpovídajících překladů stále obsahuje protokolovou terminologii. Toto číslo je
označením v soupisu, nikoli důkazem, že jsou všechny tyto překlady nesprávné.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->