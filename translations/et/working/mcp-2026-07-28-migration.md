# MCP 2026&#45;07&#45;28 migratsiooni ülevaade

See õppetund käsitleb [MCP spetsifikatsiooni 2026&#45;07&#45;28 versiooni](https://modelcontextprotocol.io/specification/2026-07-28).

**Ülevaate kuupäev:** 2026-12-04.
**Alusversioon:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Olek:** ülevaade, mis hõlmab 1&#46; kihi migratsiooni, 2&#46; kihi eemaldamisi ja 3&#46; kihi näidete tulemusi;
see ei ole kogu hoidla valmimist tõendav sertifikaat&#46;
1&#46; kihi (migratsiooni) tulemused on kirjas jaotises
[1&#46; kihi tulemused](#layer-1-outcomes-migration-pr)&#46; Tegelikud kustutamised on kirjas
eemaldamiste [registris](#removal-ledger) ja
[2&#46; kihi tulemused](#layer-2-outcomes-removal-pr)&#46; Uued käivitatavad näited ja
allesjäänud lüngad on kirjas jaotises [3&#46; kihi tulemused](#layer-3-outcomes-feature-pr).

## Ulatus ja meetod

Enne ühegi hoidla faili muutmist loendati kõik 13 887 jälgitavat asukohta&#46;
Tekstifaile, sealhulgas kõiki jälgitavaid tõlkeid, otsiti järgmiste märksõnade järgi&#58;
versioon, elutsükkel, Roots, Sampling, Logging, transport, Tasks ja edenemine
mustreid&#46; Sõltuvuste manifestid loendati märksõnaleidudest sõltumatult&#46;
Ülevaates leiti 77 manifesti, 160 ingliskeelset õppetunni/näidis&#45;README või mooduli
Markdown&#45;kirjet, 156 ingliskeelset vana või uue protokolli termineid sisaldavat faili ning
2896 vastet sisaldavat tõlgitud faili 55 keelekaustas&#46;
Need on failide, mitte katkiste näidete arvud&#46;

Otsing hõlmas `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, seansisalvestid,
püsivat marsruutimist, `roots/list`, `list_roots`, `listRoots`, juurte tagasikutseid,/muudatuste
teavitusi, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, ressursitellimusi, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`ja kliendilt serverile saadetavat edenemisteavet&#46;
Laienduste hulka kuulusid ka märkmikud, skriptid, manifestid ja lukufailid&#46;

Enamik näiteid on varasemate muudatustega juba üle viidud&#46; Märksõna esinemine ei
tõenda vana traadi taseme käitumist&#46; Näiteks kinnitavad negatiivsed testid, et eemaldatud
päis puudub; Appsi õppetunnis on tavaline tööriist nimega `ping`; Java
kasutab `initialize` võtmegeneraatorit&#46; Ükski neist pole protokolli elushoidmise sõnum&#46;

## Autoriteetsed allikad ja erinevused taotlusest

Enne näidete liigitamist lugege&#58;

- [Lõplik muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Aegunud funktsioonide register](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Väljalaskekandidaadi ajaveebipostitus](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Pythoni SDK aegumised](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Olemasolev migratsiooniõppetund](../01-CoreConcepts/mcp-2026-07-28.md)
- [Lõplikud versioonimisreeglid](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Lõplikud MRTR&#45;i reeglid](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasksi laiendus](https://modelcontextprotocol.io/extensions/tasks)

| Taotletud funktsioonirühm | Kontrollitud olek ja rakendamise tagajärg |
| --- | --- |
| Käepigistus, protokolliseansi päis, protokolli elushoidmise sõnum | Eemaldatud tänapäevasest tuumast; säilitage negatiivsed testid ja tahtlik ühilduvuse dokumentatsioon, mitte aktiivne soovituslik kasutus&#46; |
| Roots&#45;, Sampling&#45; ja Logging&#45;võimekused | Aegunud, mitte eemaldatud; varaseim võimalik eemaldamine on redaktsioonis 2027&#45;07&#45;28 või hiljem&#46; Ärge kasutage neid uutes näidetes&#46; |
| Samplingu asendus | Normatiivne register soovitab kasutada otse teenusepakkuja API&#45;sid&#46; MRTR muudab endiselt aegunud Samplingu kasuliku koormuse edastamist; see ei muuda Samplingut aktiivseks ega aegumatuks funktsiooniks&#46; Eelistage olemasolevaid otse teenusepakkuja näiteid&#46; |
| Elicitation | Kasutage MRTR&#45;i&#46; Lõplikud `inputRequests` väärtused sisaldavad `method` ja `params`; ärge kopeerige RC ajaveebi aegunud `type`/`schema` kuju&#46; |
| Rootsi asendus | Kasutage selgesõnalisi tööriista argumente, ressursi URI&#45;sid või serveri konfiguratsiooni&#46; Põimitud Roots&#45;päring on ühilduvuse tugi, mitte eelistatud uus lahendus&#46; |
| Päringu metaandmed | Protokolli versioon ja kliendi võimekused on nõutud; kliendi identiteet on SOOVITUSLIK, mitte KOHUSTUSLIK&#46; Lisage näidetesse identiteet&#46; See ei ole autentimine&#46; |
| Avastamine ja HTTP&#45;marsruutimine | Rakendage avastamine; kajastage HTTP&#45;päistes meetodit ja protokolli versiooni&#46; `Mcp-Name` kehtib nimetatud toimingutele, mitte valimatult igale RPC&#45;le&#46; |
| Tulemused ja vahemäluvihjed | Tavalised tuuma tulemused kasutavad `complete`; MRTR kasutab `input_required`&#46; Vahemällu salvestatavad lõpetatud avastamise/loendi&#45; ja/lugemistulemused nõuavad `ttlMs` ja `cacheScope`; kõiki tulemusi ei saa vahemällu salvestada&#46; |
| Tasks | Laiendus lisab `resultType: "task"`&#46; Säilitage see, selle asemel et sundida iga vastust kasutama `complete`&#46; Kasutage get/update/cancel; eemaldatud loendi/tulemuse toimingud ei ole asendused&#46; |
| Teavitused ja voogedastus | Kasutage muudatuste jaoks lubamisega POST&#45;vastuse tellimusi&#46; Edenemisteave liigub serverilt kliendile ja on päringupõhine&#46; Eraldiseisvat GET&#45;päringut ega sündmuste taasesitamist/jätkamist ei ole&#46; |
| Logid | Eelistage keelepõhist logimist stderr&#45;i ja OpenTelemetry kaudu&#46; Päringupõhine protokollilogimine on endiselt aegunud ühilduvuskäitumine, mitte uus jälgitavuse näide&#46; |
| Autoriseerimine ja skeemid | Valideerige olemasolev väljastaja enne koodi lunastamist; siduge mandaadid väljastajaga; eelistage CIMD&#45;d/DCR&#45;i eelt registreerimise asemel&#46; Kasutage tegelikku JSON Schema 2020&#45;12 tuge, sealhulgas kohalikke viiteid ja piiratud valideerimist&#46; |
| Sõnasõnalise nullvaste auditeerimine | Ei sobi kokku säilitatavate tõlgete, nõutava ajaloolise migratsiooniaruande/teabekastide, negatiivsete testide ega kehtivate põimitud ühilduvusandmetega&#46; Esitage toorvastete arv ja liigitage iga erand; ärge kustutage kasulikke teste ega kirjutage ajalugu nulli saavutamiseks ümber&#46; |

Aegunud funktsioonide registri väide, et ühtegi funktsiooni pole eemaldatud, *vastavalt
elutsükli poliitikale,* ei kummuta muudatuste logis kirjeldatud katkestavaid eemaldamisi&#46;
Kehtib lõplik spetsifikatsioon, mitte ajalooline väljalaskekandidaadi ajaveebipostitus&#46;

## SDK tugi

Protokolli tuge ei tuletatud peamise
versiooni põhjal, vaid kontrolliti väljalaskemärkmeid&#46; Toe alampiir ja hoidla testitud/fikseeritud sihtversioon on eri asjad&#46;
Säilitage praegused sihtversioonid, mida nõuab [AGENTS.md](../AGENTS.md), selle asemel et
viia juba migreeritud näited tagasi esimese toetava väljalaskeni&#46;
Ükski näide pole PÄRAND, üksnes seetõttu, et kohalik kompilaator või paketipeegel puudub&#46;

| SDK | Esimene stabiilne tugi väljalaskemärkmete põhjal | Olemasolev hoidla sihtversioon | Märkused |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Kasutage `MCPServer` ja tänapäevast `Client`; kontrollige tegelikku avastamisliiklust&#46; |
| TypeScript/JavaScripti modulaarne SDK | [core 2&#46;0&#46;0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) ja vastavad modulaarsed paketid | 2&#46;4&#46;0; Node&#39;i adapter 2&#46;1&#46;2 | Vana monoliitne/pärandadapter ei ole sihtversioon&#46; Pakettide adapteriversioonid on sõltumatud&#46; |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Kontrollige avastamist/ja päringupõhist läbirääkimist, mitte ainult paketiviiteid&#46; |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Kasutage `io.modelcontextprotocol.modern`&#46; Väljalaskemärkmetes on sõnaselgelt öeldud, et tänapäevased kliendilaiendused pole veel toetatud&#46; |
| Spring AI | [Kontrollitud toetav väljalase 2&#46;1&#46;0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Selgesõnaline `MODERN` on serveri konfiguratsioonides olemas&#46; Varaseimat toetavat väljalaset ei ole sõltumatult kindlaks tehtud&#46; |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` üksi valib endiselt pärandelutsükli; kasutage selgesõnalist avastamise elutsüklit&#46; |
| Inspector | [2&#46;17&#46;0, praegune stabiilne versioon](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Väljalase sisaldab turvaparandusi&#46; Ärge asendage seda peegli vanema vaikeversiooniga&#46; |

## Näidete ülevaade ja otsused

Looksulgudega teed tähistavad sõsarikaustu, mitte täiendavaid kontrollimata projekte&#46;
`ok` tähendab, et staatilises ülevaates ei tuvastatud keelatud aktiivset kasutust; käivitamine
on endiselt **KONTROLLIMATA** kuni see on allpool dokumenteeritud&#46; Toetav SDK versioon ei tähenda
väidet, et kõik valikulised laiendused on rakendatud&#46; Jagatud testmanifestid pärivad
oma näite SDK; ainult pilve SDK&#45;d kasutavad näited ei ole MCP serveri SDK&#45;d&#46;

| fail/kaust | õppetund | keel/SDK | kasutatavad funktsioonid | olek (eemaldatud/aegunud/korras) | kas SDK toetab versiooni 2026&#45;07&#45;28? (J/E &#43; versioon) | otsus (MIGREERI / EEMALDA / PÄRAND / SÄILITA) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Turve | TypeScripti modulaarne SDK | Tänapäevane HTTP, CIMD, väljastaja kontrollid, DCR&#45;i selgesõnaline ühilduvus | korras | J, 2&#46;4&#46;0 | SÄILITA |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Esimene server | C#, Spring AI, Python, Rust, TypeScript | Avastamine, tööriistad, stdio/HTTP, metaandmed | korras | J, 2&#46;4&#46;0 / 2&#46;1&#46;0, Java 2&#46;2&#46;0 / 2.3.0 / 3.12.1 / 2.4.0 | SÄILITA |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Tänapäevane avastamine ja kalkulaatori väljakutsed | korras | J, 2&#46;4&#46;0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | SÄILITA |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Kliendiloendid | C#, Java, Python, TypeScript | Tänapäevased kliendinäited, mida testikomplektid katavad | korras | J, omaniku testikomplekti sihtversioon | SÄILITA |
| `03-GettingStarted/02-client/client_example_rust.rs` | Orvuks jäänud kliendiloend | Rust | Pärand `serve()` ja olematu sõsarkausta kalkulaatoritee | eemaldatud | J, rmcp 3&#46;12&#46;1 toetab asendust | EEMALDA&#58; 2&#46; kihis tehtud; käivitatava Rusti lahenduse duplikaat |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Mudeliklient | C#, Java, Python, Rust, TypeScript | Otseintegratsioon teenusepakkujaga ja tööriistade suunamine | korras | J, omaniku manifestid kasutavad praeguseid sihtversioone | SÄILITA |
| `03-GettingStarted/04-vscode/solution` | VS Code | Hosti konfiguratsioon | Käivita kohalik kalkulaator | korras | J, viidatud tänapäevased serverid; hosti tugi eraldi | SÄILITA |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Tänapäevane kohalik transport | korras | J, 2&#46;4&#46;0 / 2.3.0 | SÄILITA |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Praegune modulaarne server, kuid aegunud paketik kirjeldus | korras | J, 2&#46;4&#46;0 | MIGREERI&#58; paranda spetsifikatsiooni märgend ja kontrolli käivitatavat faili&#46; **1&#46; kihis tehtud:** `package.json` kirjelduses on nüüd 2026&#45;07&#45;28; järk, toores stdio&#45;traat ja Inspector 2&#46;17&#46;0 kontrollitud (vt tulemusi) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Voogedastatav HTTP | C#, Python | Päringupõhine edenemine ja olekuta päringud | korras | J, 2&#46;4&#46;0 / 2.3.0 | SÄILITA |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Voogedastatav HTTP | Java/Spring AI | Tänapäevane klient, MODERN server, edenemisteave | korras | J, 2&#46;2&#46;0 / Spring AI 2.1.0 | SÄILITA |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Voogedastatav HTTP | Rust | Selgesõnaline avastamine, olekuta HTTP | korras | J, 3&#46;12&#46;1 | SÄILITA |
| `03-GettingStarted/07-aitk/solution` | Tööriistakomplekti ülesanne | Pythoni loend | Kalkulaatori ruutjuure tööriist | korras | J, viidatud Pythoni 2&#46;3&#46;0 lahendus | SÄILITA |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Täiustatud server | Python/TypeScript | Skeemid ja madala taseme tööriistakäitlejad | korras | J, 2&#46;3&#46;0 / 2.4.0 | SÄILITA |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Kohalik bearer&#45;autentimine | Python/TypeScript | Kaitstud tänapäevane lõpp&#45;punkt | korras | J, 2&#46;3&#46;0 / 2.4.0 | SÄILITA |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT labor | JWT teegid, MCP SDK puudub | Tokeni kontrollimise harjutused | korras | J kaasnevate tänapäevaste autentimisnäidete kaudu; eraldiseisev MCP sõltuvus puudub | SÄILITA |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Ulatuspiiranguga autentimine | Python/TypeScript | JWT juurdepääsutokenid ja tänapäevased tööriistad | korras | J, 2&#46;3&#46;0 / 2.4.0 | SÄILITA |
| `03-GettingStarted/14-sampling/code/python` | Kliendi hallatavad mudelipäringud | Python | MRTR aegunud Samplingu põimimisega, teenusepakkuja tagasikutse, võrdlus otse LLM&#45;iga | aegunud | J, 2&#46;3&#46;0; mitte erand toetamata SDK tõttu | EEMALDA&#58; 2&#46; kihis tehtud; lingitud otse teenusepakkuja ja elicitationi asendused |
| `03-GettingStarted/14-sampling/solution/python` | Tootekirjelduse määramine | Python | Sama aegunud Samplingu koormus MRTR&#45;i kaudu | aegunud | Y, 2.3.0 | EEMALDADA&#58; tehtud 2&#46; kihis; kasulikud õppetunnid säilivad asendusmärkuses |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Kasutajaliidese ressursid, liivakastis host, rakenduse tööriistakutsed | korras | Y, core 2.4.0; ext-apps 2.0.4 | SÄILITADA; eristada rakenduse tööriista nime eemaldatud core RPC&#45;st |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Appsi käivitaja | npm&#45;i ümbris | Alamprojekti käivitamine | korras | Y alammanifesti kaudu | SÄILITADA |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/pakkuja SDK | Toolboxi leidmine välise teenuse kaudu | korras | Y, MCP 2&#46;3&#46;0; reaalajas teenust pole kontrollitud | SÄILITADA |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulaatorid | Kõik kuus peamist keelt | Tööriistad, leidmine, tänapäevased transpordiviisid | korras | Y, praegused sihtversioonid fikseeritud | SÄILITADA |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Ühised kontrollid | C#, Node, Python | Tänapäevase käitumise positiivsed ja eemaldatud meetodite negatiivsed kontrollid | korras | Y, näite fikseeritud versioonid | MIGREERIDA ainult testid, mis sõltuvad muutunud/eemaldatud näidetest; säilitada negatiivsed kontrollid |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktiline juurutus | C#/Aspire | Tänapäevased HTTP&#45; ja teenuste vaikeväärtused | korras | Y, MCP 2&#46;4&#46;0; taristuprojektidel pole MCP&#45;sõltuvust | SÄILITADA |
| `04-PracticalImplementation/samples/java/containerapp` | Sisuohutus | Java/LangChain4j | Tänapäevased tööriistakutsed ja väline ohutusteenuse pakkuja | korras | Y, tänapäevane klient seadistatud; pakkuja vajab mandaate | SÄILITADA |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktilised serverid | JavaScript, TypeScript, Python | Tänapäevased tööriistad/ressursid/viibad | korras | Y, 2.4.0 / 2.3.0 | SÄILITADA |
| `04-PracticalImplementation/pagination` | Lehitsemine | Python | Piiratud loendite kuvamine ja kursorid | korras | Y, Pythoni ühine 2&#46;3&#46;0 testikomplekt | SÄILITADA |
| `05-AdvancedTopics/samples` ja juurkausta requirements | Ühine täiustatud testikomplekt | Python | Selgesõnalised käepidemed, MRTR&#45;i elicitation, edenemine, otsepakkuja, järjekorratransport | korras | Y, 2.3.0 | SÄILITADA; laiendada keelte tuge eraldi |
| `05-AdvancedTopics/mcp-root-contexts` | Selgesõnaline kontekst | Pythoni ühine testikomplekt | Selgesõnalised argumendid/ressursid ja volitatud käepidemed, mitte Rootsi võimekus | korras | Y, 2.3.0 | SÄILITADA&#58; juba kasulik asendus |
| `05-AdvancedTopics/mcp-sampling` | Otsepakkuja kaudu genereerimine | Pythoni ühine testikomplekt | Pakkuja Responses API, mitte protokolli Sampling | korras | Y, 2.3.0 | SÄILITADA&#58; registri soovitatud asendus |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | KAASAEGNE kaitstud server | korras | Y, 2.2.0 / 2.1.0 | SÄILITADA |
| `05-AdvancedTopics/web-search-mcp` | Veebiotsing | Pythoni ühine testikomplekt | Otsingutööriistad ja otsekutsed pakkujale | korras | Y, 2.3.0 | SÄILITADA |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agendi integratsioon | Python/märkmik | Kohalik MCP&#45;sild ja pilvepiir | korras | Y, ühine 2&#46;3&#46;0 versioon; reaalajas teenust pole kontrollitud | SÄILITADA |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Majutatud agent | Pakkuja/agendi SDK&#45;d | Välise Toolboxi heakskiitmine ja tööriistaotsing | korras | Otsest MCP&#45;serveri SDK&#45;d pole; välist protokolli pole kontrollitud | SÄILITADA, säilitades selgesõnaliselt teenuse versiooni puudutavad märkused |
| `06-CommunityContributions/samples/python` | CSV&#45;kaasautorlus | Python | Tänapäevased tööriistad ja piiratud CSV&#45;sisend | korras | Y, 2.3.0 | SÄILITADA |
| `07-LessonsfromEarlyAdoption/samples/python` | Varase kasutuselevõtu stsenaariumid | Python | Tänapäevased tööriistad ja pakkujast eraldatud testid | korras | Y, 2.3.0 | SÄILITADA |
| `08-BestPractices/samples/python` | Head tavad | Python | Tööriistade valideerimine, piiratud käitumine, tänapäevased metaandmed | korras | Y, 2.3.0 | SÄILITADA |
| `08-BestPractices/reliability-sidecars/python` | Töökindluse kõrvalteenus | Python, MCP&#45;sõltuvus puudub | Rakendustaseme korduskatsed ja idempotentsus | korras | Traadiprotokolli SDK&#45;d pole; kasutatav koos tänapäevaste serveritega | SÄILITADA |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentatsiooni otsing | Python | Tänapäevased dokumentatsioonitööriistad ja õppekavad | korras | Y, 2.3.0 | SÄILITADA |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Redaktori dokumentatsioon | Hosti seadistus | Väline server VS Code&#39;is | korras | Väline host/serveri käitumist pole kontrollitud | SÄILITADA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` ja juurkausta pyproject | Töövoo laborid | Python | Brauser/ilm/GitHubi tööriistad, leidmine, selgesõnalised heakskiidud | korras | Y, 2.3.0 | SÄILITADA |
| `11-MCPServerHandsOnLabs/solution` ja requirements&#45;test | Andmebaas/RAG&#45;laborid | Python | Tänapäevased tööriistad, MRTR, aegunud protokolli logimiskutse | aegunud | Y, 2.3.0 | MIGREERIDA logikirjete väljastamine stderr&#45;i ja uuendada sellest sõltuvaid kontrolle/dokumentatsiooni&#46; **Tehtud 1&#46; kihis:** `sales_summary` logid stderr&#45;i kaudu `logging`; traadiprotokolli test, viie labori README&#45;failid ja `VALIDATION.md` uuendatud (vaata tulemusi) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Ingliskeelne õppetunni tekst | Õppekava | Dokumentatsioon ja tekstisisesed koodinäited | Praegused selgitused ning ajaloolised/aegunuks märkimise viited | korras | Rakendada koodinäidetele vastava SDK tabelit | MIGREERIDA ülejäänud soovitused/ainult navigeerimine; säilitada täpsed hoiatused |
| `01-CoreConcepts/mcp-2026-07-28.md` | Mis on muutunud | Ajalooline võrdlus | Tahtlikult enne/ja pärast traadiprotokolli näiteid | korras | Pole käivitatav pärandnäide | SÄILITADA; mitte kunagi kustutada |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Ajaloolised tõendid | Dokumentatsioon | Varasemad redaktsioonid ja talletatud piirangud | korras | Pole käivitatavad näited | Säilitada ajalugu; lisada praegused tulemused |
| `translations/**`, `translated_images/**` | Genereeritud õppekava | Genereeritud koopiad | Vanemad protokolliviited, sealhulgas juba eemaldatud ingliskeelsed õppetunnid | aegunud/eemaldatud viited | Ära järelda SDK tuge tõlgitud teksti põhjal | Jätta muutmata; genereerida uuesti mõjutatud ingliskeelsetest allikatest |

Selles esmases loendis pole kinnitatud ühtegi näidet, mis kasutaks toetamata SDK&#45;d ja oleks märgitud pärandnäiteks&#46;
Ära lisa tänapäevast SDK&#45;d ekslikult pärandnäitena, kui käivitamine ebaõnnestub
selles masinas&#46; Puuduv funktsioonitugi tuleb esitada puudujääkide tabelis&#46;

## Eemaldamiste register

2&#46; kiht kustutab 1&#46; kihi aluselt järgmised failid&#46; Allolevad teed on
ajaloolised kirjed, mitte lingid failidele, mida enam pole&#46; Kaitstud
õppetund „Mis on muutunud” ja genereeritud tõlked jäävad muutmata&#46;

| Tegelikult eemaldatav või säilitatav ala | Põhjus | Mis selle asendab |
| --- | --- | --- |
| KUSTUTADA `03-GettingStarted/02-client/client_example_rust.rs` | Pärandolelutsükkel; dubleerib käivitatavat tänapäevast Rusti klienti ja sellel pole sõltumatut manifesti/testikirjet; viitab olematule kõrvutiasuvale serverile | [Tänapäevane Rusti lahendus](../03-GettingStarted/02-client/solution/rust/README.md); kliendi õppetund säilitab selle lingi ja lisab asendusmärkuse |
| KUSTUTADA `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR&#45;i transport on tänapäevane, kuid Sampling on endiselt aegunud; otsepakkuja võrdlus dubleerib olemasolevat genereerimise õpetust | [Otsepakkuja mudelikliendid](../03-GettingStarted/03-llm-client/README.md), [otsegenereerimine](../05-AdvancedTopics/mcp-sampling/README.md), ja [MRTR&#45;i elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| KUSTUTADA `03-GettingStarted/14-sampling/solution/README.md` ja `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Tooteülesanne kordab sama aegunud võimekust ja sõltub kustutatud pakkuja abifunktsioonist | [Õppetunni asendusmärkus](../03-GettingStarted/14-sampling/README.md); ei mingit dubleerivat ülesannet ega katkist linki tulevasele näitele |
| EEMALDADA õppetunni jaotised ja koodinäited asukohast `03-GettingStarted/14-sampling/README.md` | Vana tekst väitis ekslikult, et MRTR muudab Samplingu ajakohaseks | Olemasolevale URL&#45;ile lisatav lühike asendusmärkus, mis sisaldab viiteid otsepakkujale/praegusele elicitation&#39;ile ja normatiivsele aegunuks märkimise/muudatuste logile |
| KUSTUTADA `03-GettingStarted/tests/python/test_sampling.py`; asendada ainult võimekusest sõltumatud kaitse kontrollid | Näitepõhine kataloog/pakkuja kontrolle pole enam seotud ühegi näitega; sõltumatu jätkukaitse kustutamine vähendaks testikatvust | [Ainult testimiseks mõeldud elicitation&#39;i näidisandmed](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR&#45;i regressioonid](../../../03-GettingStarted/tests/python/test_mrtr.py), ja olemasolevad [otsepakkuja testid](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` säilitavad autentitud subjekti seose |
| Eraldiseisvad Rootsi/Samplingu õppetunni kaustanimed moodulis 05 | Eemaldamise kandidaadid puuduvad&#58; sisu õpetab juba selgesõnalist konteksti/otse&#45;API&#45;sid | Säilitada praegused asendused ja täpsustada aegunuks märkimise märkusi |
| Appsi rakenduse tööriista nimi `ping` | Pole eemaldatud core RPC; tavalised `tools/call` nimed määratakse rakenduses | Säilitada Appsi funktsioonid; segaduse vältimiseks täpsustada või ümber nimetada ainult vajaduse korral |

Kokku eemaldati 15 faili&#58; Rusti loend, 13 mooduli 14 koodi&#45; ja/dokumentatsioonifaili
ning Samplingu testifail&#46; Õppetunni URL jääb lühikeseks märkuseks&#46;
SDK versioone ei muudetud; kahe aegunud manifesti eemaldamine pole versiooniuuendus&#46;

Sissetuleva navigeerimise parandused hõlmavad juurfaili `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, kliendi ja täiustatud serveri õppetunde, Appsi
navigeerimist, Pythoni ühise testi dokumentatsiooni ja praegust `changelog.md`
kirjet&#46; Ajaloolise muudatuste logi/audititee mainimised jäävad ajalooks, mitte aktiivseteks
linkideks ega juhisteks&#46; `.github/samples.json` ei registreeri enam kumbagi
kustutatud näidet ning dokumentatsiooni koodinäidete kontrollid ei eelda enam Pythoni koodiplokke
asendusmärkuses; CI valikuregressioonid lükkavad aegunud juurkirjed tagasi&#46;

Jätku terviklus, aegumine, päringu/kutsuja seostamine ja identse päringu kordusesitus
on endiselt kaetud päris SDK elicitation&#39;i abil&#46; Ainult testimiseks mõeldud näidisandmestik pole
uus puudujääginäide, tootmise heakskiidusüsteem ega 3&#46; kihi asendus&#46;

## Õppekava kaart

Keeled tähistavad käivitatavat lähtekoodi või demonstreeritud koodinäiteid, mitte tõlkeid&#46;
Moodul 03 toetab tavaliselt Pythoni, TypeScripti, C#, Java ja Rusti; selle JavaScripti
kalkulaator on samuti esmaklassiline näide&#46; Moodul 05 on valdavalt Python, lisaks Java
OAuth ja Pythoni/C# majutatud agendid&#46; Allpool loetletud keelte puudumine ei tähenda SDK tõrget&#46;

| Moodul/õppetund | Mõisted | Keeled või vorm |
| --- | --- | --- |
| 00 Sissejuhatus; sõnastik | Hostid, kliendid, serverid, terminoloogia | Mõisteline |
| 01 Põhimõisted; mis on muutunud | Tööriistad/ressursid/viibad, metaandmed, leidmine, ajalooline erinevus | Python, JavaScript, C#, Java koodinäited; migratsiooniskeemid |
| 02 Turvalisus; turvakontrollid; heade tavade ja kiirviidete lehed | Autoriseerimise piirid, viipainjektsioon, usaldus, ulatused | Mõisted, TypeScripti CIMD näide |
| 02 Azure&#39;i sisuturvalisus ja rakendusjuhend | Pakkuja ohutuspiir | Praktiliste näidetega seotud mõisted |
| 03&#46;01 Esimene server | Tööriistad ja transpordiviisid | Python, TypeScript, C#, Java, Rust |
| 03&#46;02 Klient | Leidmine, tööriistade loetlemine/väljakutsumine | Python, TypeScript, C#, Java, Rust |
| 03&#46;03 LLM&#45;klient | Kliendi hallatav otseintegratsioon pakkujaga | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Hosti seadistus | JSON ja viited käivitatavatele serveritele |
| 03.05 Stdio | Kohaliku protsessi transport, stderr&#45;i kasutamise kord | Python, TypeScript, C# |
| 03&#46;06 HTTP voogedastus | Olekuta HTTP, päringupõhine edenemine | Python, C#, Java, Rust |
| 03&#46;07 Tööriistakomplekt | Hosti/mudelikatsed | Pythoni ülesanne ja hosti juhised |
| 03&#46;08 Testimine | Traadiprotokolli väited ja pakkuja asendused | Pythoni, Node&#39;i ja C ühised#Java ja Rusti testikomplektid |
| 03&#46;09 Juurutus | Olekuta juurutus ja autoriseerimine | Mõisteline |
| 03&#46;10 Täiustatud | Madala taseme tööriistad ja valideerimine | Python, TypeScript |
| 03&#46;11 Lihtne autentimine | Bearer/JWT&#45;pääsutõendid, ulatused | Python, TypeScript |
| 03&#46;12 Hostid | Hostipõhine seadistus | JSON ja juhised |
| 03.13 Inspector | Tööriistade leidmine, käivitamine, silumine | Inspectori käsud |
| 03&#46;14 Samplingu asendusmärkus | Viited otsepakkujale ja elicitation&#39;ile; aegunud õppetund eemaldati 2&#46; kihis | Ainult viitematerjal; käivitatavat Samplingu demot pole |
| 03.15 Apps | Kasutajaliidese ressurss, tööriistad, liivakastis host | Ainult TypeScript |
| 03.16 Foundry Toolbox | Välise Toolboxi tööriistad | Python; pilv on vajalik |
| 03&#46;17 Olekuta tuum | Leidmine, metaandmed, selgesõnalised käepidemed, ringjaotusega kuulajad, privaatsed vahemälu vihjed | Python, TypeScript, C# |
| 03&#46;18 Mitme edasi&#45;tagasi päringuga sisend | Elicitation, kasutaja otsused, kaitstud olek, korduskatsete ID&#45;d, kordusesituse piirangud | Python, TypeScript, C# |
| 03 Kalkulaatorid | Tööriistade teostused, vead, tänapäevased traadiprotokolli kontrollid | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktiline teostus; lehitsemine | Tööriistad/ressursid/viibad, sisuturvalisus, juurutus, lehekülgede laadimine | Python, TypeScript, JavaScript, C#, Java; lehekülgede laadimine Pythonis |
| 05&#46;01 Integratsioon | Pakkujate piirid | Ühine Python |
| 05&#46;02 Multimodaalne | Tüübitud pilt/heli/tekstisisu | Ühine Python |
| 05.03 OAuth | OAuthiga kaitstud tänapäevane MCP | Java/Spring AI |
| 05&#46;04 Selgesõnaline kontekst | Lubatud argumentide loendid, ressursi URI&#45;d, aeguva kehtivusega käepidemed | Ühine Python |
| 05&#46;05 Marsruutimine | Rakenduse marsruutimine; päiste juhised | Ühine Python; käivitatavat päiseväravat pole |
| 05&#46;06 Otsegenereerimine | Pakkuja otse&#45;API, eelarved, tõrgete käsitlemine | Ühine Python |
| 05.07 Skaleerimine | Replikad ja rakenduse olek | Kontseptuaalne; käivitatavat ringjaotuse näidet pole |
| 05.08 Turve | Toimingupõhine autoriseerimine | Pythoni lingid ja juhised |
| 05.09 Veebiotsing | Teenusepakkuja pakutavad tööriistad | Python |
| 05.10 Reaalajas voogedastus | Piiratud progress/tühistamine | Jagatud Python; käivitatavat tellimisnäidet pole |
| 05.11 Reaalajas otsing | Kontekstitundlikud päringud | Jagatud Python |
| 05.12 Entra | Identiteet ja autoriseerimine | Juhised; pilvepiir |
| 05.13 Foundry agendi integreerimine | MCP-sild ja teenusepakkujate eraldamine | Python/märkmik |
| 05.14 Konteksti kujundamine | Kontekstieelarved ja teabeotsing | Jagatud Python |
| 05.15 Kohandatud transport | Protsessisisene järjekord, mis edastab tegelikke MCP-sõnumeid | Python |
| 05.16 Protokolli funktsioonid | Avastamine, MRTR-i küsimine, progress, vahemäluvihjed | Jagatud Python |
| 05.17 Vastandlikud agendid | Jagatud tööriistad, vastandlikud arutlusrollid | Jagatud Python |
| 05.18 Majutatud agent | Tööriistakasti avastamine, kinnitused, tööriistaotsing | Python, C#; vajalik on pilv |
| 06 Kogukond | Panustamise kujundus ja piiritletud CSV-tööriistad | Python |
| 07 Varajane kasutuselevõtt; Microsofti serverid | Stsenaariumide kompromissid ja majutav/teenuse piirid | Pythoni stsenaariumid ja kontseptuaalsed juhised |
| 08 Head tavad; töökindluse lisakomponendid | Valideerimine, korduskatsed, idempotentsus, tühistamine | Python |
| 09 Juhtumiuuringute register | Tootmismustrid ja tähelepanekud | Kontseptuaalne |
| 09 Azure DevOps/YouTube | Väline automatiseerimine ja kirjutamise kinnitamine | Kontseptuaalne/väline |
| 09 API Management | API-tööriista lüüs | Väline/pilvejuhised |
| 09 Docs MCP, stsenaariumid 1–3 | Teabeotsing, õppekavad, redaktoriga integreerimine | Python ja majutaja konfiguratsioon |
| 09 Publora | Kaugavaldamine ja autoriseerimine | Välise teenuse juhised |
| 09 Reisiagendid | Agentide orkestreerimine | Välise näidise juhised |
| 10 Praktiline töö 1 | Mudelid ja majutajad | Tööriistakomplekti konfiguratsioon |
| 10 Praktiline töö 2 | Brauseritööriistad ja mudeliklient | Python |
| 10 Praktiline töö 3 | Ilmaserver ja Inspector | Python |
| 10 Praktiline töö 4 | Autoriseeritud GitHub/VS Code'i automatiseerimine | Python |
| 11.00 Sissejuhatus | Andmebaasi integreerimine | Jagatud Pythoni jaemüügilahendus |
| 11.01 Arhitektuur | Hoidla/teenusepakkuja piirid | Jagatud Pythoni jaemüügilahendus |
| 11.02 Turve | Kaupluse autoriseerimine ja rentnikupõhisus | Jagatud Pythoni jaemüügilahendus |
| 11.03 Seadistamine | Sõltuvused ja kohalikud teenused | Python, SQL, konteinerid |
| 11.04 Andmebaas | Skeem, rea-taseme turve, vektorid | SQL |
| 11.05 MCP-server | Kaasaegne elutsükkel ja MRTR | Python |
| 11.06 Tööriistad | Piiritletud jaemüügipäringud | Python |
| 11.07 Semantiline otsing | Manustuste piir ja teabeotsing | Python, PostgreSQL/pgvector |
| 11.08 Testimine | Protokolli ja andmebaasi integreerimine | Python |
| 11.09 VS Code | Kohaliku majutaja konfiguratsioon | JSON |
| 11.10 Juurutamine | Kaitstud kaugpiir | Juhised; kohalik näidis kasutab stdio't |
| 11.11 Seire | Rakenduse logid ja mõõdikud | Python; protokollilogimine vajab üleviimist |
| 11.12 Head tavad | Autoriseerimine, tõrgete käsitlemine, käitamine | Jagatud Pythoni lahendus |
| 12 Tööriistad; 12.01 Copiloti rakendus | Majutaja seadistus ja tööriista kinnitamine | Konfiguratsioon ja juhised |

## Lünkade analüüs

P1 on põhiserver/kliendi korrektsus ja eemaldatud õppematerjali asendamine.
P2 hõlmab valikulisi laiendusi, operatiivset sügavust ja täiendavat keelepariteeti.
P3 on täiendav õppedidaktika. Kavandatud teed pole lingid enne nende loomist.
Kogu hoidlast lähtekoodi otsides ei leitud selgesõnalist käivitatavat `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ega JSON Schema `2020-12` harjutust.
SDK kaudne tugi ei tähenda sama mis seda funktsiooni kasutav õppetund.

| mõiste | praegu kaetud? (kus) | lünk | kavandatud näidis | sihtmoodul | keeled | prioriteet (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Olekuta päringud ja selgesõnalised käepidemed | [03.17](../03-GettingStarted/17-stateless-core/README.md), lisatud 3. kihis | Kolme keele puhul lahendatud; hajutatud püsimälu jääb käsitlusalast välja | Jagatud rakendusehoidla, selgesõnaline ostukorvi käepide, kaks kuulajat, seansiafiinsust pole | 03 | Python, TypeScript, C# | P1 |
| Avastamine ja versiooni valimine | [03.17](../03-GettingStarted/17-stateless-core/README.md), lisatud 3. kihis | Kolme keele puhul lahendatud; Pythoni täpsed versioonipiirangud on CI-s kontrollitud | Tegelik STDIO avastamine, toetamata algversiooni vead, HTTP taastumine, ainult kaasaegsed SDK-kliendid | 03 | Python, TypeScript, C# | P1 |
| MRTR-i küsimine | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), lisatud 3. kihis | Kolme keele puhul lahendatud; Pythoni täpsed versioonipiirangud on CI-s kontrollitud | Mittetundlik kasutajasisend, nõustumine/keeldumine/tühistamine, kaitstud olek, täpne kaja ja uued ID-d | 03 | Python, TypeScript, C# | P1 |
| Roots-i asendus | [03.17](../03-GettingStarted/17-stateless-core/README.md), lisatud 3. kihis | Kolme keele puhul lahendatud | Lubatud dokumentide võtmed tavaliste argumentidena; suvalisi radu ega Roots-võimekust pole | 03 | Python, TypeScript, C# | P1 |
| Samplingu asendus | Otsesed teenusepakkuja kliendid 03.03-s; genereerimine 05.06-s; [asendusmärkus](../03-GettingStarted/14-sampling/README.md) | Lahendatud korduskasutuse ja uute keelteülese kasutajasisendi/kontekstilinkidega | Samplingu koormuse dubleerivat näidist pole; MRTR ei muuda Samplingut taas kehtivaks | 03 ja 05 | Olemasolevad Pythoni, TypeScripti, C#, Java ja Rusti kliendid | P1 |
| Muudatuste tellimused | Protokolli kirjeldav tekst/voogedastuse õppetunnid | Käivitavat lubatud voogu, kinnitust, teavituste märgendamist ega ühenduse katkestuse puhastust pole | `mcp-subscriptions` | 05 | Python, TypeScript, C# pärast lähtekoodi kontrollimist | P2 |
| Tasks-laiendus | Põhimõistete ja migratsiooni õppetunni kirjeldav tekst | Käivitavat püsivat ülesande/hankimise/uuendamise/tühistamise elutsüklit pole | `mcp-tasks` selgesõnalise laienduse läbirääkimise ja lõppoleku vigadega | 05 | Python, TypeScript, C# pärast lähtekoodi kontrollimist; Java 2.2 kaasaegse kliendi laienduslünk kinnitatud | P2 |
| MCP Apps | Käivitatav TypeScripti server/majutaja 03.15-s | Python/C# pariteet ja majutajate maatriks | Laienda olemasolevat õppetundi, ära tee veel üht TypeScripti koopiat | 03.15 | Python, C# ainult juhul, kui laienduse SDK API-d on kontrollitud | P2 |
| Vahemälu ulatus ja marsruutimise päised | [03.17](../03-GettingStarted/17-stateless-core/README.md) lüüsi ja traadi kontrollid | Päiste järjepidevus/kaetud on privaatsed null-TTL vihjed; vahemälu tabamuse eraldatus on endiselt edasi lükatud | Vahemälu teostust ega testitud vahemälukasutuse väidet pole | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry ja stderr | Stderr-logijad ja seire kirjeldav tekst | Jälje konteksti edastamise harjutust pole; jaemüüginäidis väljastab endiselt aegunud protokollilogisid | `mcp-observability`, selgesõnaline `_meta` kontekst ja stderr'i hõive | 05 | Python, TypeScript, C# pärast lähtekoodi kontrollimist | P2 |
| Autoriseerimise tugevdamine | TypeScripti CIMD-näidis ja väljastaja testid | Täiendav keelepariteet; välise autentimisteenuse testimist ei saa eeldada | Duplikaadi asemel laienda olemasolevat autentimise õppetundi | 02 | Python, C# pärast autentimise SDK toe kontrollimist | P2 |
| Täielik JSON Schema 2020-12 | Tavapärased loodud skeemid | Fookustatud `$defs`/`$ref`/koostamise ja mitteobjektse väljundi näide puudub | `mcp-json-schema` ainult kohaliku viitelahenduse ja valideerimispiirangutega | 05 | Python, TypeScript, C# pärast lähtekoodi kontrollimist | P2 |
| Enne/pärast migratsiooni | Kaitstud 01 „Mis on muutunud” õppetund | Käivitatavat kõrvutist migratsioonierinevust pole | Lisa olemasolevasse õppetundi kommenteeritud erinevus pärast asendusnäidete tõestamist | 01 | Kõigepealt Python; ära taasta aegunud soovitusi | P3 |

## Kontrolliplaan ja tõendid

**Inventuur lõpetatud:** kogu jälgitavate failide skannimine, SDK manifestid, ingliskeelsete teemade kaart,
ametliku spetsifikatsiooni võrdlus ja väljalaskemärkmete toe kontrollid.
**1. kihi käivitustõendid:** salvestatud kohas
[1. kihi tulemused](#layer-1-outcomes-migration-pr). Näidiseid, mida 1. kiht ei
muutnud, uuesti ei käivitatud ning varasemad hoidla testiväited ei ole värsked
tõendid.

Esialgses keskkonnatuvastuses leiti ainult Windows Store'i Pythoni käivitaja, PATH-ist puudusid
Node/npm/Java/Maven/Rusti käsud ning .NET-i käivitaja ei teatanud ühestki installitud
SDK-st. Pythoni inventuurikatse ei käivitanud Pythoni protsessi ja
peatati; lõpetatud inventuuris kasutati PowerShelli/.NET-i asemel.
Proovi tööriistu eraldi ette valmistada pärast konkreetseid puuduvate tööriistade tõrkeid, muutmata
ühiseid masina sätteid. Ära süüdista puuduva käitusaja eest
liivakasti ega nimeta näidist ekslikult LEGACY-ks.

Iga muudetud/uue näidise kohta salvesta täpsed SDK/käituskeskkond, ehituse/testikäsk,
väljumiskood, protokolli/versioonivead, päringu metaandmed, `resultType`, vahemäluvihjed,
selle pakutavad funktsioonid ja Inspector 2.17.0 tulemus. Aegunud kasutuse hoiatuste korral loe kontroll ebaõnnestunuks.
Toore HTTP puhul kontrolli nõutavaid päiseid ja protokolli seansioleku puudumist.
Teeselda teenusepakkuja piire ainult testides; esita reaalajas teenusepakkuja kontrollid eraldi.
Korista ära kõik kontrollimiseks käivitatud protsessid.

Käivita kohalike linkide sihtmärkide ja fragmentide valideerimine inglise keeles ja tõlgetes,
eristades varasemad tõlkevead regressioonidest. Tõlkefaile
ei tohi käsitsi parandada. Välislinkide kättesaadavus on eraldi võrgukontroll;
ainult süntaksit kontrolliv Markdowni grep ei ole lingikontrollija.
Ära väida, et katkiseid linke pole, kui mõni kategooria on kontrollimata või ebaõnnestub.

## 1. kihi tulemused (migratsiooni PR)

Kuupäev: 2026-12-04. Haru `leestott-migrate-samples-mcp-2026-07-28`.

### Tehtud muudatused

| Tee | Muudatus | Põhjus |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logid `sales_summary row_count=<n>` Pythoni kaudu `logging` (stderr-i) asemel `ctx.session.send_log_message` | Protokolli Logging-võimekus on alates 2026-07-28 aegunud; SDK abifunktsioon tekitas lähteolukorra käivitamisel `MCPDeprecationWarning` (4 hoiatust) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Kutsed `logging.basicConfig(level=logging.INFO)` testserveri sisenemispunktis | Muuda stderr-rida traaditestis jälgitavaks |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fikstuur hõivab stderr-i; `test_wire_mrtr_and_stderr_logging` kinnitab, et puudub `notifications/message` isegi koos `io.modelcontextprotocol/logLevel: info`, kinnitab stderr-rida ning kinnitab, et korduskatse ei saada logiteavitust | Asendab kinnituse, et saabub protokolli logiteavitus |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Õppetunni tekst ütleb nüüd, et operaatorilogid lähevad stderr-i ja protokolli logiteavitusi ei väljastata; `08-Testing` näitab `-W error` pytest-käsku | Hoia ingliskeelsed õppetunnid koodiga kooskõlas |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Uuendatud read koos alajaotisega „2026-12-04 kordusvalideerimine” | Dokumenteeri kõrvalekalle ja tõendid |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` ütleb 2026-07-28 (oli 2025-11-25) | Aegunud märgend; kood kasutas juba `serveStdio` koos `legacy: "reject"` |
| `changelog.md` | Uus kirje „4. detsember 2026” | Hoidla tava oluliste muudatuste dokumenteerimiseks |

### SDK versiooniuuendused

Puuduvad. Kõik manifestid vastavad juba AGENTS.md sihtversioonidele (Python `mcp`
2.3.0, TypeScript 2.4.0 koos Node adapteriga 2.1.2, C# 2.4.0 net10.0-l, Java SDK
2.2.0 koos Spring AI-ga 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Toe alampiirid
ülaltoodud SDK tabelis esitatakse eraldi ja midagi ei viidud madalamale versioonile.

### Kontrollitud sisenemispunktid (staatiline ülevaatus, muudatusi pole vaja)

| Valdkond | Tõendid | Tulemus |
| --- | --- | --- |
| TypeScripti/JavaScripti kliendid | `versionNegotiation` fikseeritud versioonile 2026-07-28 | Kaasaegne; muudatusi pole |
| TypeScripti/JavaScripti stdio-serverid | `serveStdio(..., { legacy: "reject" })` | Kaasaegne; muudatusi pole |
| TypeScripti/JavaScripti HTTP-serverid | `createMcpHandler` päringupõhine transport | Kaasaegne; muudatusi pole |
| C# | Iga klient määrab `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP-serverid kasutavad `WithHttpTransport(o => o.Stateless = true)` | Kaasaegne; muudatusi pole |
| Java | Iga import on `io.modelcontextprotocol.modern.*`; Spring AI serverid valivad `MODERN` | Kaasaegne; muudatusi pole |
| Rusti stdio-serverid (`01-first-server/solution/rust`, `samples/rust`) | Need kutsuvad `.serve(stdio())` kuid kirjutavad üle `supported_protocol_versions()` väärtuseks `[V_2026_07_28]` ainult. rmcp 3.12.1-s `serve_server_with_ct_inner` vastab `server/discover`, võtab vastu esimese päringu koos täieliku tekstisisese `_meta`ga ning lükkab tagasi `initialize` sest `negotiate_protocol_version` ei leia ühtki versiooni, millel oleks käepigistus. Inventuuri hoiatus `serve()` kehtib kliendi poole kohta. | Lähtekoodi põhjal kaasaegne; **KÄIVITAMISEGA KINNITAMATA** (Rusti tööriistaahelat ei seadistatud; ühtegi Rusti faili ei muudetud) |
| Python `docs_client.py` | Vaikimisi on `PROTOCOL_VERSION` päris `send_discover`; `--legacy-server` on lubatud ainult selgesõnaliselt määratud välise lõpp-punkti korral, kuvab stderr-is teate ja lükatakse komplektis oleva demo puhul tagasi | Tahtlik ühilduvusvalik; muudatusi pole |
| Python `ClientSession(*streams)` versiooniga `05-AdvancedTopics/samples/queue_transport.py` | Käivitati `python -W error`: avastus loetleb 2026-07-28, `tools/list` ja `tools/call` õnnestuvad, väljumiskood 0 | Kaasaegne; muudatusi pole |
| Üksik `client_example_rust.rs`, lesson-14 proovivõtukaustad | Ei puudutatud | Kuuluvad eemaldamiskihti |

### Valideerimistõendid

Hosti käituskeskkonnad paigaldati eraldatud seansikausta; ühist
keskkonda ei muudetud. Python 3.13.17 (ametlik NuGeti pakett), Node 26.14.0
(SHA-256 kontrolliti ametliku `SHASUMS256.txt`) ja npm 11.21.3 suhtes.

| Kontroll | Käsk (määratud kataloogist) | Tulemus |
| --- | --- | --- |
| Labsi lähteolukord enne parandust | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` kataloogis `11-MCPServerHandsOnLabs/solution` | 39 läbitud, 1 vahele jäetud, 4 `MCPDeprecationWarning` kataloogist `server.py:99` |
| Filter püüab kinni vana koodi | Sama käsk vana `server.py` taastatuna | 4 ebaõnnestus |
| Labs pärast parandust | Sama käsk | 39 läbitud, 1 vahele jäetud, hoiatusi pole (lõppkäivitus 2026-12-04 16:42 UTC) |
| Labsi paigaldus ja kompileerimine (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Rikutud nõudeid pole; väljumiskood 0 |
| TypeScripti stdio järk | `npm ci` seejärel `npm run build` kataloogis `03-GettingStarted/05-stdio-server/solution/typescript` | Väljumiskood 0 |
| TypeScripti stdio protokoll | Toores JSON-RPC stdio kaudu | `server/discover` tagastab `resultType: "complete"` koos `supportedVersions: ["2026-07-28"]`; `tools/list` ja `tools/call` õnnestuvad; `ping` ja `initialize` tagastavad -32601; stdout sisaldab ainult puhast JSON-RPC-d |
| TypeScripti stdio Inspector | Inspectori 2.17.0 CLI, `--protocol-era modern`, `tools/list` ja `tools/call` | Õnnestub |
| Järjekorra transpordi näidis | `python -W error queue_transport.py` kataloogis `05-AdvancedTopics/samples` | Väljumiskood 0 |
| Markdowni lintimine | `markdownlint-cli2` 7 muudetud Markdown-faili puhul võrreldes baasiga | 351 leidu enne ja pärast; uusi leide pole (kõik olid juba varem olemas, peamiselt MD013/MD022/MD032 vanades `changelog.md` kirjetes) |
| Kohalikud lingid ja fragmendid | Skript 7 muudetud Markdown-faili kohta | Kontrolliti 80 kohalikku linki, puuduvaid 0, vigaseid fragmente 0 |

### KINNITAMATA üksused ja takistused

- **Labsi andmebaasitestid.** Üks test jäetakse vahele, kuna `TEST_DATABASE_URL` pole seadistatud. Reaalajas PostgreSQL-i/pgvector polnud saadaval.
- **Kohalik `httpx2` versioonipiirang.** `requirements-test.txt` piirab versiooniks 2.17.0; ainus kättesaadav registriindeks on (aegunud Microsofti paketiproksi) mille uusim versioon on 2.16.2 ja mis `files.pythonhosted.org` ei läbi sellest hostist TLS-käepigistust. Kohalik Labsi testikomplekt käivitati versiooniga 2.16.2. TLS-i vahelejätvaid lippe ega globaalseid paigaldusi ei kasutatud. **Koordinaatori teatatud ülesvoolu CI värskendus:** [1. kihi Linuxi Labsi töö](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) paigaldas täpse versiooni `mcp==2.3.0` ja `httpx2==2.17.0`; `python -m pytest -q` tagastas tulemuse `39 passed, 1 skipped in 3.00s` asukohas `2026-12-04T16:51:34.6614726Z`. See lahendab CI-s täpse versiooniga offline-labside käivitamise, mitte kohaliku peegli piirangu.
- **Labsi serveri Inspector.** Selle muudatuse jaoks uuesti ei käivitatud; varasem salvestatud käivitus on kirjas `VALIDATION.md`. Stdio-protokolli test kontrollib sama käitumist.
- **Inspectori veebirežiim.** Inspector 2.17.0 kasutab vaikimisi pärandprotokolli ajastut, mistõttu lükatakse kaasaegsete serverite vastu tehtud ajutised CLI-käivitused tagasi, kui ei anta `--protocol-era modern` parameetrit. Olemasolevaid `npm run inspector` skripte ega README-faile ei muudetud; kasutajad valivad kasutajaliideses kaasaegse ajastu. Salvestati üksnes tähelepanekuna.
- **TypeScripti stdio versioonipiirang.** `serveStdio` seob ühenduse esimese päringu versiooniga. Vigane `protocolVersion` esimese päringuna tagastab -32022, kuid pärast kehtivat esimest päringut ei lükata teistsugust versiooni tagasi. See vastab TypeScripti SDK 2.4.0 migratsioonimärkusele ega ole näidise viga.
- **1. kihis ei käivitatud:** Java, C# ja Rusti näidised (JDK-d/Mavenit, .NET SDK-d ega Rusti tööriistaahelat ei paigaldatud ning ükski neist koodidest ei muutunud)ning näidiskomplektid, mida 1. kiht ei puudutanud. Ärge tõlgendage neid toe puudujääkide ega LEGACY-olekuna.
- **Repositooriumi linkide lähteolukord (koordinaatori aruande järgi).** uuriti 8 375 jälgitavat Markdown-faili ja 36 470 kohaliku sihtkoha kandidaati ning filtreeriti välja 56 koodisisese teksti valepositiivi. Puuduvad kohalikud sihtkohad: inglise keeles 0, loodud tõlgetes 2 413 (näiteks `translations/ar/01-CoreConcepts/README.md:71` kuni `./mcp-2026-07-28-release-candidate.md`ja `translations/ar/02-Security/README.md:492` kuni `./mcp-security-best-practices-2025.md`). Need olid olemas juba enne seda tööd ja neid ei saa käsitsi muuta. Väliseid HTTP-linke (54 630 esinemiskorda) ning 973 fragmendiga linki ei kontrollitud, seega ei väideta, et „katkiseid linke pole kogu repositooriumis“.

### Klassifitseeritud grep-erandid

Tahtlikult ei esitata grep-i, mille tulemus oleks sõnasõnaliselt null vasteid. Ülejäänud leiud väljaspool
kaitstud migratsiooniõppetundi on järgmised:

- Negatiivsed väited, et `Mcp-Session-Id` puudub: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, samuti Java ja Rusti testid.
- `05-AdvancedTopics/tests/test_advanced.py:195`, mis väidab, et `ping` ja `logging/setLevel` lükatakse tagasi.
- Ajalooline või selgitav `2025-11-25` tekst failis `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` ja `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` ja `03-GettingStarted/tests/python/test_sampling.py` olid 1. kihis olemas; mõlemad eemaldatakse 2. kihis.
- Kogu `translations/` sisu, mis luuakse uuesti, mitte ei muudeta käsitsi.

### Ingliskeelsed failid, mille tõlked tuleb uuesti luua

Tõlgitakse ainult Markdowni. `translations/` ei muudetud.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Mitte-Markdowni muudatused (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) ja see tööaruanne ei vaja uuesti loomist.

## 2. kihi tulemused (eemaldamise PR)

Kuupäev: 2026-12-04. Haru `leestott-mcp-invalid-sample-removals`.
Alus: `leestott-migrate-samples-mcp-2026-07-28` asukohas
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Fail [eemaldamisregister](#removal-ledger) dokumenteerib iga tegeliku kustutamise ja selle
asenduse. SDK-d ei uuendatud, uut õppekava näidist ega käsitsi tõlke muudatust ei lisatud.

### Eemaldamiste valideerimistõendid

Kohalik käituskeskkond: eraldatud CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, ja httpx2 **2.16.2**.
Pakkuja versioon on diagnostiline asendus, mitte repositooriumi
OpenAI 3.61.0 versioonipiirang; vaadake allpool olevat piirangut. Ühtegi manifesti ei viidud vanemale versioonile.
Node 26.14.0 käivitab vahemällu salvestatud Inspectori 2.17.0 käivitaja otse, kusjuures
`MCP_CATALOG_PATH` on piiratud seansi artefaktidega, mitte kasutaja kodukataloogiga.
Kõik alltoodud käsud käivitatakse repositooriumi juurkataloogist, kui pole öeldud teisiti.

| Kontroll | Käsk või tõend | Tulemus |
| --- | --- | --- |
| Sihtotstarbeline jätkukontroll/autentimise regressioonid | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 läbitud 4,20 sekundiga; hoiatusi pole |
| Säilinud mooduli 03 Pythoni testikomplekt | Samad hoiatuslipud koos `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 läbitud 39,72 sekundiga; päris SDK stdio/HTTP, otsepakkuja piir mock'itud, hoiatusi pole |
| Testide kogumine, sõltuvused, süntaks | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 kogutud; rikutud nõudeid pole; väljumiskood 0 |
| Testikomplekti valik ja register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 läbitud; valiti 30 käivitatavat testikomplekti juurt; eemaldatud näidiste juuri pole |
| Olemasolev praegune MRTR-i asendus | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Väljumiskood 0; `Protocol: 2026-07-28 complete`, seitse tööriista, ressursi/viiba tulemused, `beginner brief about weather`, kolm vaatlust |
| Inspector, ainult testimiseks mõeldud test-fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; korrake käsuga `--method tools/call --tool-name list_records` | Loetleb `record` ja `list_records`; tagastab tühja loendi, `isError: false`; väljumiskood 0 |
| Inspector, säilinud MRTR-server | Sama `tools/list` käsk koos `05-AdvancedTopics/samples/advanced_server.py` | Seitse praegust tööriista; väljumiskood 0. Interaktiivset päringut katsetati SDK kliendi/testides, mitte selle CLI-kutsega |
| Kõik ingliskeelsed kohalikud lingid ja ankrud | Kirjutuskaitstud audit `md_link_audit.py --english` 1. kihi seansist, JSON-aruanne selles seansis | 177 ingliskeelset Markdown-faili, 1 696 kohalikku linki, sihtkohti puudu 0, vigaseid fragmente 0; 1 061 välist linki ei laaditud |
| Kogu repositooriumi kohalikud sihtkohad | Koordinaatori tekstisisene/PowerShelli viiteaudit pärast kustutamiste lavastamist | 8 372 Markdown-faili, 36 370 kohaliku sihtkoha kandidaati, ingliskeelseid puuduvaid 0; loodud tõlgetes puudu 2 468 |
| Kaitstud failid ja kustutamised | `git diff --cached --exit-code` tõlgete, tõlgitud piltide, muudatuste ülevaate õppetunni ja mõlema mooduli 05 asendusõppetunni jaoks; kõigi kustutatud radade olemasolu kontrolliti failisüsteemist | Kaitstud sisu jäi muutmata; kustutatud sihtkohad puuduvad |

Säilitatud katvus: vahepealsed `input_required` ja lõplikud tulemused, avastus,
vahemäluvihjed, toetamata versiooni vead, elicit-võimekuse puudumine,
võltsitud/aegunud olek, muudetud argumendid, vale tööriista taaskasutus, autentitud
subjekti sidumine, aktsepteeritud/tagasi lükatud/tühistatud sisend ja identne korduskäivitus.
Toored autoriseerimise korduskatsed kasutavad nüüd uusi JSON-RPC ID-sid. Olemasolevad negatiivsed
eemaldatud päiste/protokollikinnitused jäävad alles.

### Eemaldamistega seotud allesjäänud piirangud

- **Markdowni lintimine pole puhas.** Vaikimisi `markdownlint-cli2` kümne
  muudetud Markdown-faili lintimine annab 757 leidu võrreldes 1. kihi baasi 747 leiuga.
  Lisatud ridadel esineb ainult MD013 (80 veeru rea pikkus) peamiselt
  nõutud inventari/tõenditabelites; uusi pikkusega mitteseotud reeglite rikkumisi pole.
  Repositoorium soovitab mõistlikku pikkust, mitte ranget piirangut. Olemasolevat
  vormindust ei kirjutatud eemaldamiskihi osana ümber.
- **Täpset kohalikku sõltuvuste komplekti pole KINNITATUD.** Seadistatud paketiproksis
  on OpenAI saadaval ainult versioonini 3.60.0, mistõttu muutmata
  `openai==3.61.0` nõude paigaldamine nurjub. Otse PyPI-ga ühendamisel nurjub TLS-käepigistus aadressiga
  `files.pythonhosted.org`. 47 testi käivitati diagnostilise OpenAI 3.60.0-ga;
  see ei kinnita pakkuja täpset versioonipiirangut. Ebaturvalist TLS-i tühistamist,
  ühise masina seadete muutmist ega repositooriumi versioonipiirangu muutmist ei kasutatud.
- **Loodud tõlked tuleb uuesti genereerida.** 2 468 puuduvat kohalikku
  sihtkohta sisaldavad 2 413 sihtkoha baasloendit ja **55 uut aegunud linki**:
  `translations/<language>/03-GettingStarted/02-client/README.md` viitab endiselt
  aadressile `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  . Ingliskeelne kliendi lähtekood viitab nüüd käivitatavale lahendusele. Looge uuesti
  kõik 55 vastet; ärge muutke neid käsitsi ega jätke alles vigast koodiasendust.
- **Linkide ulatus.** Kogu repositooriumi regulaaravaldiste audit ei laadi alla oma 54 491
  välise lingi kandidaati ega valideeri 981 fragmendiga kandidaati.
  Eraldi ingliskeelne audit valideerib kohalikke Markdowni fragmente, mitte kõiki
  tõlgitud ankruid ega täielikult renderdatud saiti. Kandidaatide arv erineb
  esialgse auditi omast, sest koodisisese teksti valepositiivid filtreeritakse varem välja.
  See tähendab null katkist kohalikku viidet inglise keeles, mitte nulli kogu repositooriumis.
- **Muutmata näidiste käituskeskkonnad.** Rusti, Java ja C näidiseid# kohapeal ei käivitatud;
  vastavaid SDK-sid pole paigaldatud ja nende lähtekoodi ei muudetud.
  Reaalajas pakkujakutsed ja pilve autoriseerimine jäävad **KINNITAMATA** ilma
  mandaatandmeteta. Uus fixture on mõeldud ainult testimiseks, mitte juurutatavaks uueks õppetunniks.
- **Sõnasõnalist nulli grep-tulemust ei väideta teadlikult.** Eemaldatud funktsiooni sõnad
  esinevad negatiivsetes testides, ajaloolistes kirjeldustes, aegumise selgitustes,
  kaitstud muudatuste ülevaate õppetükis, muutumatutes tõlgetes ja Appsi
  tööriista nimes. Lesson-14 aktiivsed Samplingu teostused on kustutatud; nimesid
  ei peidetud nulltulemuse kunstlikuks saavutamiseks.

### Kihi 2 uuesti genereeritavad ingliskeelsed lähtefailid

Genereerige all loetletud keeltes need muudetud ingliskeelsed lähtefailid
uuesti; ärge muutke tõlgitud faile käsitsi:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Kooskõlastage või eemaldage nende kustutatud lähtefailide aegunud genereeritud vasted
tõlketöövoo kaudu:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

See tööaruanne ja Markdowni-väline näidisandmestiku/konfiguratsiooni-/ja testifailid ei
vaja tõlgete uuesti genereerimist. Olemasolevad genereeritud lingid võivad jääda aegunuks
kuni töövoog käivitatakse; selles PR-is ei väideta, et need oleks parandatud.

### Tõlgete puhastamise taotlus: blokeeritud

Järeltegevusena paluti aegunud tõlked kustutada. Jälgitavate radade kontroll
leidis **165 tõepoolest orvuks jäänud tõlgitud faili**: kolmel kustutatud ingliskeelsel
README rajal on kõigis 55 genereeritud keeles vasted.
Kõigil 55 tõlgitud lesson-14 juur-README-l on nüüd ingliskeelne lähtefail (olemas
asendusmärkus), nagu ka kõigil 55 klienditunnil, mis sisaldavad aegunud Rusti
linke. Need 110 faili tuleb uuesti genereerida, mitte tervikuna kustutada.

Dokumenteeritud Co-op Translatori töövoogu selles harus pole:
`.github/workflows/` sisaldab ainult `samples-ci.yml`. Repositooriumi aktiivsete
töövoogude loendis pole samuti tõlgete/puhastamise töövoogu. Seetõttu
ei saanud automaatset puhastamist käivitada. Käsitsi genereeritud failide muutmist ega
kustutusskripti lahendust ei kasutatud. Repositooriumi hooldajatel tuleb taastada
heakskiidetud tõlkeprotsess, et kooskõlastada 165 orvuks jäänud faili ja
genereerida mõjutatud lähtefailid uuesti; see PR ei väida, et see oleks tehtud.

## Kihi 3 tulemused (funktsiooni PR)

Kuupäev: 2026-12-04. Uued näited kasutavad repositooriumis juba määratud sihtversioone, mitte
ei alanda versioone esimese toe piirini. Genereeritud tõlkeid ei muudeta.

### Olekuta tuuma näidis

Lisatud [03.17](../03-GettingStarted/17-stateless-core/README.md) Pythoniga,
TypeScripti ja C# serverid ning SDK kliendid. Kaks sõltumatut HTTP-kuulajat
kasutavad ühist piiratud protsessisisest salvestit; kolmas kuulaja suunab päringuid vooruvahetusega.
See tõendab kuulajatevaheliste käepidemete toimimist, mitte eraldi protsesside püsisalvestust.
Kõik kuulajad on piiratud loopback-liidesega. Avalikud õpetlikud mandaadid pole päris
autentimine ning `clientInfo` ei anna kunagi omanikku.

| Teostus | Uued versioonid | Koostamise ja käivitamise tõendid/Koostamise ja käivitamise tõendid | Inspector 2.17.0, tänapäevane STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Viis testi läbisid Python 3.13.17 kasutamisel `-W error`; kohalik httpx2 versioon oli 2.16.2, seega täpse versiooniga HTTP valideerimine on **KINNITAMATA** | `tools/list` ja `tools/call create_basket` läbis samas diagnostikakeskkonnas |
| TypeScript | modulaarne klient/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; viis testi läbisid Node 26.14.0 kasutamisel | `tools/list` ja `tools/call create_basket` läbis |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 koostamine: null hoiatust/viga; viis testi läbisid | `tools/list` ja `tools/call create_basket` läbis |

Käsud on iga keele README-failis. Ühine standardteegi testidraiver
käivitab tegelikke SDK teostusi ja salvestab tegeliku SDK kliendi HTTP
liikluse. See kontrollib teenuste avastamist, iga päringu metaandmeid, sobivaid marsruutimise
päiseid, `complete`, privaatseid/null-TTL-iga tööriistaloendi vihjeid, stabiilset tööriistade järjestust,
toetamata versiooni (`-32022`), puuduvat metaandmestikku (`-32602`), nimega päise
mittevastavust (`-32020`), koopiatevahelist jätkamist, vale omaniku keelamist, keelatud
dokumendivõtmeid, idempotentseid lisamisi ja kohaliku HTTP-piiri tagasilükkamist.
Uued STDIO protsessid kontrollivad avamisversiooni tagasilükkamist sõltumatult.

Ülevaatus tuvastas TypeScripti lüüsi vea, mida testisalvesti päiste normaliseerimine varjas.
Otsesed tükeldatud päringud tekitasid enne parandust HTTP 500 vastuse.
Lüüs eemaldab nüüd sissetuleva `Transfer-Encoding` päise
koos `Content-Length` päisega enne puhverdatud keha edastamist `fetch`.
Ühine koopiatevaheline test saadab tegelikud tükeldatud loomise- ja jätkamispäringud
otse läbi kõigi kolme lüüsi, ilma salvestita.

Pythoni täpse versiooniga sõltuvuste taastamine ebaõnnestus seadistatud puhverserveri tõttu, kuna see peatus
versioonil httpx2 2.16.2. Turvaline korduskatse PyPI vastu leidis versiooni 2.17.0, kuid TLS-i
käepigistus saidiga files.pythonhosted.org ebaõnnestus. Versioone ei alandatud ja TLS-i kontrollimist
ei keelatud. Täpse versiooniga CI läbis hiljem testid, nagu allpool kirjas. Inspectori C# sulgemislogid
sisaldavad automaatse tellimuse tühistamist; käsud lõpevad koodiga null.
See pole aegumishoiatus ega testitud tellimuste õppetund.

### Mitme edasi-tagasi päringuga näidis

Lisatud [03.18](../03-GettingStarted/18-multi-round-trip/README.md) samas kolmes
keeles samade SDK/ja käitusaja versioonidega. Ainult lugemiseks mõeldud `preview_note` tööriist
küsib mittetundlikku stiilieelistust. Python ja/TypeScript näitavad selgesõnalisi korduskatseid;
C# kasutab SDK sisendikäsitlejat. Kõik kliendid ootavad otsust.

| Teostus | Olekukaitse ja võimekuse käsitlemine | Koostamise ja käivitamise tõendid/Koostamise ja käivitamise tõendid | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, juhuslik võti, helistaja/päringu sidumine, kümneminutiline TTL; vormi võimekuse selgesõnaline kontroll | Viis testi läbisid, kasutades `-W error`; kohaliku httpx2 versiooni 2.16.2 tõttu on täpse versiooni 2.17.0 valideerimine **KINNITAMATA** | Tänapäevane STDIO avastamine ja `tools/list` läbis |
| TypeScript | SDK allkirjastatud kodek, juhuslik võti, helistaja/meetodi sidumine, kontrollitud tööriista/teema, TTL; SDK kontrollib iga uut sisendipäringut | Koostamine õnnestus; viis testi läbisid | Tänapäevane STDIO avastamine ja `tools/list` läbis |
| C# | Lühiajaline tähtajaline andmekaitse, helistaja/meetodi/tööriista/teema sidumine; selgesõnaline võimekuse erand | Koostamine: null hoiatust/viga; viis testi läbisid | Tänapäevane STDIO avastamine ja `tools/list` läbis |

Testid hõlmavad töötlemata `input_required` ja `complete` tulemusi, puuduvaid/ainult URL-iga
vormi võimekust, kordusviipade võimekuse kontrolle, nõustumist/keeldumist/tühistamist, kehtetut
stiili, puuduvat vastust, muudetud olekut, aegumist, teist helistajat/teemat ja
kirjutuskaitstud eelvaate turvalist taasesitust. Tegelikke SDK kliente testitakse üle
STDIO ja HTTP, sealhulgas keeldumise/tühistamise/ja tundmatu sisendi korral. Salvestatud HTTP
liiklus tõendab värskeid korduskatsete ID-sid, oleku täpset kajastamist, muutmata argumente,
`inputResponses`, vormi võimekusi, metaandmeid ja marsruutimispäiseid.
Inspectori käivitused tõendavad ainult avastamist, **mitte** interaktiivse toimingu lõpetamist.

Python ja C# lükkavad puuduva vormi võimekuse tagasi iga tööriistakutse puhul. TypeScript
kontrollib uut sisendipäringut; olemasolevale vastusele järgnev täielik tulemus ei
vaja uut sisendivõimekuse kontrolli. Ükski keel ei käsitle oleku terviklust
ühekordse kasutuse tagatisena. TypeScripti tokenid on allkirjastatud, mitte krüptitud. Kõik võtmed
on protsessipõhised; väidetavalt testitud pole tootmise identiteedihaldust, püsivat nonce-salvestit, hajutatud
võtmeteenust ega välist teenusepakkujat.

### Ülejäänud lüngad ja valideerimise piirid

- P1 teostus ja tugi peamistes keeltes on olemas. Pythoni täpse
  sõltuvusversiooni käivitamine on endiselt kohaliku keskkonna takistus, mitte SDK puudujääk;
  mõlema uue Pythoni näite täpse versiooniga Linuxi CI läbis hiljem testid.
  Kihi 2 Linuxi CI paigaldas eraldi mcp 2.3.0 ja läbis 47 ühist testi
  ([käivitus 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  see ei tõenda nende uute näidete ega httpx2 2.17.0 toimimist.
- P2 tellimused, Tasks, OpenTelemetry levitamine, täpsemad JSON Schema
  harjutused, vahemälu tabamuse eraldatus ja täiendav Appsi/autentimise keelepariteet
  lükatakse edasi. Olemasolevaid TypeScripti Appsi/CIMD näiteid ei dubleerita.
  Java 2.2 tänapäevase kliendi laienduse piirang jääb eraldi
  kindlaks tehtud väljalaskemärkme puudujäägiks; uusi toetamata SDK väiteid ei tuletatud.
- Mõlemad näiteperekonnad on registreeritud olemasolevas näidiste CI mehhanismis. Ühise
  draiveri muudatused valivad kõik kuus näidet; õppetükipõhised testid valivad
  vastavad kolme keele variandid. Valija testikomplekt läbib 53 testi.
- Kõigi kaheksa uue README-faili markdownlint-cli2 0.24.2 kontroll õnnestus, MD013 on keelatud,
  sest selles repositooriumis pole ranget reapiiri. Sõltuvuste
  `node_modules` dokumentatsioon on välja jäetud.
- Ingliskeelseid kohalikke sihtkohti ja pealkirjafragmentide kontrolli tehakse välistest URL-idest ja genereeritud tõlgetest eraldi. Ettevalmistatud lähtefailide audit kontrollis
  185 ingliskeelset faili ja 1748 kohalikku linki: puuduvaid sihtkohti ega vigaseid fragmente polnud;
  välist 1087 linki ei avatud. Väliste linkide HTTP-kättesaadavus ja
  genereeritud tõlgete parandamine jäävad
  siin **KINNITAMATA** ; kihi 2 puhastamise
  blokeering kehtib endiselt. Väidet, et repositooriumis pole üldse vigaseid linke, ei esitata.
- Korduv jälgitavate failide mustriaudit leiab endiselt ajaloolisi selgitusi,
  negatiivseid teste, olemasolevat ühilduvussisu ja genereeritud tõlkeid.
  Uued serverid ei rakenda eemaldatud toiminguid; ühise draiveri puudumise kontrollid on
  tahtlikud. Ajaloolist loendit ei kustutata
  sõnasõnalise nulltulemuse kunstlikuks saavutamiseks.

### Turbe järeltegevus

Avatud probleemide ülevaatuses ei leitud ühtegi tavalist avatud probleemi, mis teataks turvaveast.
Dependaboti teavitused 1599/1601 tuvastavad `python-dotenv==1.2.1` Pythoni
model-clienti ja scoped-authi lahendustes. Eraldi muudatus seob mõlemad versiooniga 1.2.2,
mis on esimene parandatud väljalase järgmiste jaoks:
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Kuus sihitud model-clienti/autentimise testi läbisid, hoiatused olid vead.
Need näited laadivad dotenv-faile; nõuandes mainitud mõjutatud ümberkirjutusliideste
kasutamist ei leitud, seega näidiste haavatavust ei väideta.

Aktiivsed GitHubi kontrollid näitavad, et 1599/1601 on endiselt avatud, kuni see parandus jõuab vaikimisi
harusse ja kontroll uuesti käivitatakse. Teavitused 1602/1603 on nüüd parandatud, sest lesson-14
eemaldamine jõudis main-harusse; 1310 on juba parandatud. Ühtegi teavitust ei suletud käsitsi.

Viimane npm-i taastamine tõi esile ka kaks transitiivset `cross-spawn` nõuannet
mõlemas uues TypeScripti lukustusfailis: kriitiline
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
ja kõrge [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Mõlemad mõjutavad lahendatud versiooni 7.0.6 ning on parandatud versioonis 7.1.0. Näidiskliendid
käivitavad parandatud käivitatavaid faile ega võta vastu suvalisi käske; sõltuvuse
leid ei tähenda, et näidise ekspluateerimist oleks tõendatud.

Seadistatud npm-i peeglist puudub versioon 7.1.0 ja otsene TLS-ühendus npm-i registriga ebaõnnestus.
Olemasoleva lesson-3.05 tava järgi kirjutavad mõlemad uued manifestid nüüd sõltuvuse üle, kasutades
`cross-spawn` muutmatu commitiga seotud ülesvoolu versiooni 7.1.0 arhiivi
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Märgistatud väljalaskesilt kontrolliti
GitHubi kaudu; sildi GPG-allkirja ei kontrollitud. npm genereeris lukustusfaili kirjed ja
SHA-512 tervikluse väärtused ning `npm ci` kontrollis arhiivi. `npm ls cross-spawn`
näitab mõlemas näites ainult versiooni 7.1.0. Mõlemad koostamised ja kõik kümme TypeScripti testi
läbisid uuesti. MCP SDK versioonid jäid muutmata.

Järgnev `npm audit --json` ebaõnnestus seadistatud auditi
puhverserveris HTTP 429 veaga. Teise näidise kordusauditit pärast selle päringupiirangu
ületamist ei proovitud. Seetõttu on uus täielik npm-i audit **KINNITAMATA**, ja väidet nullist haavatavusest
ei esitata; kaks konkreetset nõuande versioonivahemikku ja parandatud ülesvoolu versioon
kontrolliti GitHubi kaudu sõltumatult.

### CI tõendid pärast funktsiooni PR-i avamist

[Käivitus 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
lõppes edukalt revisjonil `271314b463f09e460101b68ab10130c1373491f5`,
enne eraldi cross-spawn järeltegevust. Kõigi kuue uue näidise töö läbis.
Pythoni olekuta töö `145239511138` paigaldas `httpx2==2.17.0` ja läbis
viis testi ajaga 5.978s; MRTR töö `145239511018` paigaldas sama täpse versiooni ja
läbis viis testi ajaga 9.536s. See kinnitab nende muutmata Pythoni lähtefailide täpse versiooniga käivitamise,
varjamata kohaliku peegli piirangut.
Pythoni ühine töö `145239515462` paigaldas dotenv 1.2.2 ja läbis 47 testi.
Järgnevad ainult sõltuvustega seotud TypeScripti muudatused koostati ja testiti
kohalikult uuesti; see varasem CI käivitus ei tõenda lõplike lukustusfailide toimimist.

### Kihi 3 uuesti genereeritavad ingliskeelsed lähtefailid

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

Tööaruanne ja koodi/konfiguratsiooni/testfaile pole vaja tõlkida&#46;
Eemaldamiskiht on PR 1353 kaudu juba ühendatud; funktsiooni PR on suunatud harusse main
ilma rebase&#39;ita ja neid kustutusi uuesti kaasamata&#46;

## PR&#45;ide eraldamine ja tõlgete uuesti genereerimine

1. `chore(samples): migrate to MCP spec 2026-07-28`&#58; see inventuur, allesjäänud
   migratsioonid, sõltuvad testid/dokumentatsioon ja tegelikud valideerimistõendid&#46;
2. `chore(content): remove samples invalid under MCP 2026-07-28`&#58; heakskiidetud ulatusega
   kustutamised, asendusmärkused, lingid ja testikomplekti registreeringud; loetle põhjused&#46;
3. `feat(samples): add MCP 2026-07-28 samples`&#58; kõigepealt P1 näidised, üks commit iga
   uue näidise kohta, käivitatav keelte pariteet ning seejärel P2 ainult juhul, kui see on toetatud ja kontrollitud&#46;

Iga PR peab sisaldama asjakohaseid tabeleid ja tegelikke versioonimuudatusi (sealhulgas
„puuduvad“, kui fikseeritud versioonid juba ühtivad), käivitamise tõendeid, lahendamata lünki ja
täpseid ingliskeelseid faile, mille tõlked tuleb uuesti genereerida&#46;
Hilisemad PR&#45;id sõltuvad eelmisest kihist; uut sisu ei tohi lisada enne, kui
eemaldamiskiht on üle vaadatud&#46; Ühtegi PR&#45;i ei tohi automaatselt ühendada&#46;

1&#46; kihi tegelike ingliskeelsete lähtefailide loend asub jaotises
[1&#46; kihi tulemused](#english-files-needing-translation-regeneration); 2&#46; kihi
loend asub jaotises [2&#46; kihi tulemused](#english-sources-for-layer-2-regeneration).
3&#46; kiht peab lisama oma `git diff --name-only` loendi&#46; Vastavad genereeritud
keeled on&#58; ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Samuti võib olla vaja uuesti genereerida ingliskeelsed migratsioonid, mis pärinevad sellest hetktõmmisest varasemast ajast&#58;
2896 vastavat tõlget sisaldavad endiselt protokolliterminoloogiat&#46; See arv on
inventuuri märge, mitte tõend selle kohta, et kõik need tõlked on valed&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->