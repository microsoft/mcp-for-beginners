# Orodha ya hesabu ya uhamishaji wa MCP 2026-07-28

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tarehe ya orodha:** 2026-12-04.
**Msingi:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Hali:** orodha ya hesabu yenye uhamishaji wa tabaka la 1, uondoaji wa tabaka la 2, na matokeo ya sampuli za tabaka la 3;
si cheti cha kukamilika kwa hazina nzima.
Tabaka la 1 (uhamishaji) matokeo yameandikwa katika
[Matokeo ya tabaka la 1](#layer-1-outcomes-migration-pr). Ufutaji halisi umeandikwa
katika [daftari la uondoaji](#removal-ledger) na
[Matokeo ya tabaka la 2](#layer-2-outcomes-removal-pr). Mifano mipya inayoweza kuendeshwa na
mapengo yaliyosalia yameandikwa katika [Matokeo ya tabaka la 3](#layer-3-outcomes-feature-pr).

## Wigo na mbinu

Kabla ya kuhariri faili yoyote ya hazina, njia zote 13,887 zilizofuatiliwa ziliorodheshwa.
Faili za maandishi, ikijumuisha kila tafsiri iliyofuatiliwa, zilitafutwa kwa kutumia
mifumo ya toleo, mzunguko wa maisha, Roots, Sampling, Logging, transport, Tasks, na maendeleo
Manifesti za utegemezi ziliorodheshwa kando na matokeo ya maneno muhimu.
Orodha ilipata manifesti 77, sampuli 160 za Kiingereza za somo/README au moduli
za Markdown, faili 156 za Kiingereza zinazolingana na istilahi za itifaki za zamani au mpya, na
faili 2,896 zinazolingana zilizotafsiriwa katika saraka 55 za lugha.
Hizi ni hesabu za faili, si hesabu za sampuli zilizoharibika.

Utafutaji ulijumuisha `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, hifadhi za vipindi,
uelekezaji wa kunata, `roots/list`, `list_roots`, `listRoots`, callbacks za roots/za mabadiliko
ya arifa, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, usajili wa rasilimali, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, na maendeleo kutoka mteja kwenda seva.
Seti ya viendelezi pia ilijumuisha daftari, hati, manifesti, na faili za lock.

Sampuli nyingi tayari zilihamishwa katika mabadiliko ya awali. Neno linalolingana si
uthibitisho wa tabia ya zamani ya waya. Kwa mfano, majaribio hasi yanathibitisha kuwa
kichwa kilichoondolewa hakipo; somo la Apps lina zana ya kawaida inayoitwa `ping`; na Java
hutumia `initialize` kwa jenereta ya ufunguo. Hakuna kati ya hivyo ambacho ni keep-alive ya itifaki.

## Vyanzo vinavyoaminika na tofauti na ombi

Soma kabla ya kuainisha sampuli:

- [Changelog ya mwisho](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Rejesta ya vipengele vilivyoondolewa matumizi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Makala ya blogu ya mgombea wa toleo](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Vipengele vilivyoondolewa matumizi katika SDK ya Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Somo lililopo la uhamishaji](../01-CoreConcepts/mcp-2026-07-28.md)
- [Kanuni za mwisho za matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Kanuni za mwisho za MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Kiendelezi cha Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Kundi la vipengele vilivyoombwa | Hali iliyothibitishwa na matokeo ya utekelezaji |
| --- | --- |
| Handshake, kichwa cha kipindi cha itifaki, keep-alive ya itifaki | Vimeondolewa kwenye kiini cha kisasa; hifadhi majaribio hasi na nyaraka za uoanifu za makusudi, si matumizi yanayopendekezwa kwa sasa. |
| Uwezo wa Roots, Sampling, Logging | Vimeondolewa matumizi, lakini havijaondolewa; uondoaji wa mapema zaidi unaostahili ni katika marekebisho ya tarehe 2027-07-28 au baadaye. Usivitangulize katika mifano mipya. |
| Mbadala wa Sampling | Rejesta ya kanuni inapendekeza API za mtoa huduma za moja kwa moja. MRTR hubadilisha uwasilishaji wa payload ya Sampling ambayo bado imeondolewa matumizi; haifanyi Sampling kuwa kipengele kinachotumika na kisichoondolewa matumizi. Pendelea mifano iliyopo ya mtoa huduma wa moja kwa moja. |
| Elicitation | Tumia MRTR. Thamani za mwisho `inputRequests` zina `method` na `params`; usinakili umbo la zamani lisilofaa la `type`/`schema` . |
| Mbadala wa Roots | Tumia hoja dhahiri za zana, URI za rasilimali, au usanidi wa seva. Ombi la Roots lililopachikwa ni usaidizi wa uoanifu, si muundo mpya unaopendelewa. |
| Metadata ya ombi | Toleo la itifaki na uwezo wa mteja vinahitajika; utambulisho wa mteja UNAPENDEKEZWA, si LAZIMA. Tuma utambulisho katika mifano hii. Si uthibitishaji wa utambulisho. |
| Ugunduzi na uelekezaji wa HTTP | Tekeleza ugunduzi; linganisha method na toleo la itifaki katika vichwa vya HTTP. `Mcp-Name` hutumika kwa operesheni zilizotajwa, si kiholela kwa kila RPC. |
| Matokeo na vidokezo vya akiba | Matokeo ya kawaida ya kiini hutumia `complete`; MRTR hutumia `input_required`. Matokeo ya ugunduzi yaliyokamilika yanayoweza kuwekwa akiba/ya orodha/na usomaji yanahitaji `ttlMs` na `cacheScope`; si kila matokeo yanaweza kuwekwa akiba. |
| Tasks | Kiendelezi hiki huleta `resultType: "task"`. Hifadhi hilo badala ya kulazimisha kila jibu kutumia `complete`upataji/usasishaji/ughairi; operesheni za matokeo za orodha zilizoondolewa/si mbadala. |
| Arifa na utiririshaji | Tumia usajili wa mabadiliko kwa POST-response unaohitaji kujisajili. Maendeleo hutoka seva kwenda kwa mteja na huhusu ombi mahususi. Hakuna GET ya kujitegemea wala uchezaji upya wa matukio/au uendelezaji upya. |
| Kumbukumbu | Pendelea logging ya lugha kwenda stderr na OpenTelemetry. Logging ya itifaki kwa kila ombi bado ni tabia ya uoanifu iliyoondolewa matumizi, si mfano mpya wa uangalizi. |
| Uidhinishaji na schema | Thibitisha issuer iliyopo kabla ya kukomboa msimbo; funga vitambulisho kwa issuer; pendelea CIMD/usajili wa awali badala ya DCR. Tumia usaidizi halisi wa JSON Schema 2020-12, ikijumuisha marejeleo ya ndani na uthibitishaji wenye mipaka. |
| Ukaguzi halisi wa kutolingana sifuri | Hauendani na tafsiri zilizohifadhiwa, ripoti ya kihistoria ya uhamishaji inayohitajika,/maelezo ya majaribio, majaribio hasi, na payload halali za uoanifu zilizopachikwa. Ripoti matokeo ghafi na ainisha kila hali ya kipekee; usifute majaribio yenye manufaa wala kuandika upya historia ili kutengeneza sifuri. |

Kauli ya rejesta ya vipengele vilivyoondolewa matumizi kwamba hakuna vipengele vilivyoondolewa *chini ya
sera ya mzunguko wa maisha* haibatilishi uondoaji unaovunja uoanifu katika changelog.
Vipimo vya mwisho, wala si blogu ya kihistoria ya mgombea wa toleo, ndivyo vinavyotawala.

## Usaidizi wa SDK

Maelezo ya matoleo yalikaguliwa badala ya kukisia usaidizi wa itifaki kutokana na toleo kuu
toleo. Kiwango cha chini cha usaidizi na lengo lililojaribiwa katika hazina/lililofungwa ni vitu tofauti.
Hifadhi malengo ya sasa yanayotakiwa na [AGENTS.md](../AGENTS.md), badala ya
kushusha sampuli ambazo tayari zimehamishwa hadi toleo la kwanza lenye usaidizi.
Hakuna sampuli iliyo LEGACY kwa sababu tu mkusanyaji wa ndani au kioo cha vifurushi hakipatikani.

| SDK | Usaidizi thabiti wa kwanza uliothibitishwa na ushahidi wa toleo | Lengo lililopo katika hazina | Tahadhari |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Tumia `MCPServer` na za kisasa `Client`; kagua trafiki halisi ya ugunduzi. |
| TypeScript/SDK ya JavaScript ya moduli | [kiini cha 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) na vifurushi vya moduli vinavyolingana | 2.4.0; adapta ya Node 2.1.2 | Ya zamani ya monolithic/adapta ya zamani si lengo. Vifurushi vina matoleo huru ya adapta. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Thibitisha ugunduzi/majadiliano ya kila ombi, si marejeleo ya vifurushi pekee. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Tumia `io.modelcontextprotocol.modern`. Maelezo ya toleo yanasema wazi kuwa viendelezi vya kisasa vya mteja bado havitumiki. |
| Spring AI | [toleo la 2.1.0 lililothibitishwa kuwa na usaidizi](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Dhahiri `MODERN` ipo katika usanidi wa seva. Toleo la kwanza lenye usaidizi halijathibitishwa kwa kujitegemea. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` peke yake bado huchagua mzunguko wa maisha wa zamani; tumia mzunguko dhahiri wa ugunduzi. |
| Inspector | [2.17.0 ya sasa iliyo thabiti](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Toleo hili lina marekebisho ya usalama. Usibadilishe na chaguo-msingi la kioo cha zamani. |

## Orodha ya sampuli na maamuzi

Njia zenye mabano ya uunganishi huorodhesha folda ndugu, si miradi mingine ambayo haijachunguzwa.
`ok` humaanisha kuwa hakuna matumizi yaliyokatazwa yanayotumika yaliyotambuliwa katika orodha tuli; utekelezaji
bado **HAUJATHIBITISHWA** hadi utakapoandikwa hapa chini. Toleo la SDK lenye usaidizi si
dai kwamba kila kiendelezi cha hiari kimetekelezwa. Manifesti za majaribio zinazoshirikiwa hurithi SDK ya sampuli inayomiliki; mifano inayotumia SDK ya wingu pekee si SDK za seva za MCP.
Manifesti za majaribio zinazoshirikiwa hurithi SDK ya sampuli inayomiliki; mifano inayotumia SDK ya wingu pekee si SDK za seva za MCP.

| faili/folda | somo | lugha/SDK | vipengele vilivyotumika | hali (vilivyoondolewa/vilivyoondolewa matumizi/sawa) | je, SDK inasaidia 2026-07-28? (Ndiyo/Hapana + toleo) | uamuzi (HAMISHA / ONDOA / URITHI / HIFADHI) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Usalama | SDK ya TypeScript ya moduli | HTTP ya kisasa, CIMD, ukaguzi wa issuer, uoanifu dhahiri wa DCR | sawa | Ndiyo, 2.4.0 | HIFADHI |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Seva ya kwanza | C#, Spring AI, Python, Rust, TypeScript | Ugunduzi, zana, stdio/HTTP, metadata | sawa | Ndiyo, 2.4.0 / 2.1.0 pamoja na Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | HIFADHI |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Mteja | C#, Java, Python, Rust, TypeScript | Ugunduzi wa kisasa na miito ya kikokotoo | sawa | Ndiyo, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | HIFADHI |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Orodha za wateja | C#, Java, Python, TypeScript | Mifano ya kisasa ya mteja inayoshughulikiwa na seti za majaribio | sawa | Ndiyo, seti ya majaribio inayomiliki hufunga toleo | HIFADHI |
| `03-GettingStarted/02-client/client_example_rust.rs` | Orodha ya mteja yatima | Rust | Ya zamani `serve()` na njia ya kikokotoo ya ndugu isiyokuwepo | imeondolewa | Ndiyo, rmcp 3.12.1 inasaidia mbadala | ONDOA: imekamilika katika tabaka la 2; inajirudia na suluhisho la Rust linaloweza kuendeshwa |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Mteja wa modeli | C#, Java, Python, Rust, TypeScript | Muunganisho wa moja kwa moja wa mtoa huduma na uelekezaji wa zana | sawa | Ndiyo, manifesti zinazomiliki hutumia malengo ya sasa | HIFADHI |
| `03-GettingStarted/04-vscode/solution` | VS Code | Usanidi wa mwenyeji | Washa kikokotoo cha ndani | sawa | Ndiyo, seva za kisasa zilizorejelewa; usaidizi wa mwenyeji ni tofauti | HIFADHI |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Usafirishaji wa kisasa wa ndani | sawa | Ndiyo, 2.4.0 / 2.3.0 | HIFADHI |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Seva ya sasa ya moduli lakini maelezo ya kifurushi yaliyopitwa na wakati | sawa | Ndiyo, 2.4.0 | HAMISHA: sahihisha lebo ya vipimo na uthibitishe programu inayotekelezeka. **Imekamilika katika tabaka la 1:** `package.json` maelezo sasa yanasema 2026-07-28; build, mawasiliano ghafi ya waya ya stdio na Inspector 2.17.0 vimethibitishwa (tazama matokeo) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Maendeleo yanayohusu ombi na miito isiyo na hali | sawa | Ndiyo, 2.4.0 / 2.3.0 | HIFADHI |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Mteja wa kisasa, seva ya MODERN, maendeleo | sawa | Ndiyo, 2.2.0 / Spring AI 2.1.0 | HIFADHI |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Ugunduzi dhahiri, HTTP isiyo na hali | sawa | Ndiyo, 3.12.1 | HIFADHI |
| `03-GettingStarted/07-aitk/solution` | Kazi ya toolkit | Orodha ya Python | Zana ya kupata mzizi wa mraba wa kikokotoo | sawa | Ndiyo, suluhisho la Python 2.3.0 lililorejelewa | HIFADHI |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Seva ya kina | Python/TypeScript | Schema na vidhibiti vya zana vya kiwango cha chini | sawa | Ndiyo, 2.3.0 / 2.4.0 | HIFADHI |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Uthibitishaji wa tokeni ya bearer ya ndani | Python/TypeScript | Mwisho wa kisasa uliolindwa | sawa | Ndiyo, 2.3.0 / 2.4.0 | HIFADHI |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Mafunzo ya JWT | Maktaba za JWT, hakuna SDK ya MCP | Mazoezi ya uthibitishaji wa tokeni | sawa | Ndiyo kupitia sampuli za kisasa za uthibitishaji zinazoandamana; hakuna utegemezi wa MCP wa kujitegemea | HIFADHI |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Uthibitishaji wenye wigo | Python/TypeScript | Tokeni za ufikiaji za JWT na zana za kisasa | sawa | Ndiyo, 2.3.0 / 2.4.0 | HIFADHI |
| `03-GettingStarted/14-sampling/code/python` | Maombi ya modeli yanayomilikiwa na mteja | Python | MRTR inayopachika Sampling iliyoondolewa matumizi, callback ya mtoa huduma, ulinganisho wa LLM ya moja kwa moja | imeondolewa matumizi | Ndiyo, 2.3.0; si hali ya kipekee ya SDK isiyotumika | ONDOA: imekamilika katika tabaka la 2; mbadala za mtoa huduma wa moja kwa moja na elicitation zimeunganishwa |
| `03-GettingStarted/14-sampling/solution/python` | Uwekaji wa maelezo ya bidhaa | Python | Mzigo uleule wa Sampling uliopitwa na wakati kupitia MRTR | iliyopitwa na wakati | Y, 2.3.0 | ONDOA: ilifanywa katika safu ya 2; vidokezo muhimu vya kujifunza vimehifadhiwa katika dokezo mbadala |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Rasilimali za UI, seva pangishi iliyotengwa, miito ya zana za programu | sawa | Y, core 2.4.0; ext-apps 2.0.4 | HIFADHI; tofautisha jina la zana ya programu na RPC ya core iliyoondolewa |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Kizindua cha Apps | Kifungashio cha npm | Zindua mradi tanzu | sawa | Y kupitia manifesti ya mradi tanzu | HIFADHI |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK ya mtoa huduma | Ugunduzi wa Toolbox dhidi ya huduma ya nje | sawa | Y, MCP 2.3.0; huduma ya moja kwa moja haijathibitishwa | HIFADHI |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Vikokotoo | Lugha kuu zote sita | Zana, ugunduzi, na usafiri wa kisasa | sawa | Y, matoleo lengwa ya sasa yamewekwa | HIFADHI |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Ukaguzi wa pamoja | C#, Node, Python | Tabia chanya ya kisasa na madai hasi ya mbinu iliyoondolewa | sawa | Y, matoleo ya mfano husika yamewekwa | HAMISHA majaribio yaliyounganishwa tu na/mifano iliyoondolewa; hifadhi madai hasi |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Utekelezaji wa vitendo | C#/Aspire | HTTP ya kisasa na chaguo-msingi za huduma | sawa | Y, MCP 2.4.0; miradi ya miundombinu haina utegemezi wa MCP | HIFADHI |
| `04-PracticalImplementation/samples/java/containerapp` | Usalama wa maudhui | Java/LangChain4j | Miito ya zana ya kisasa na mtoa huduma wa nje wa usalama | sawa | Y, mteja wa kisasa amesanidiwa; mtoa huduma anahitaji vitambulisho | HIFADHI |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Seva za vitendo | JavaScript, TypeScript, Python | Zana za kisasa/rasilimali/vidokezo | sawa | Y, 2.4.0 / 2.3.0 | HIFADHI |
| `04-PracticalImplementation/pagination` | Uwekaji kurasa | Python | Uorodheshaji wenye kikomo na vielekezi | sawa | Y, mkusanyiko wa majaribio ya Python 2.3.0 unaotumiwa pamoja | HIFADHI |
| `05-AdvancedTopics/samples` na requirements za mzizi | Mkusanyiko wa pamoja wa vipengele vya hali ya juu | Python | vishikio dhahiri, uombaji wa MRTR, maendeleo, mtoa huduma wa moja kwa moja, usafiri wa foleni | sawa | Y, 2.3.0 | HIFADHI; panua usaidizi wa lugha kando |
| `05-AdvancedTopics/mcp-root-contexts` | Muktadha dhahiri | Mkusanyiko wa pamoja wa Python | Hoja dhahiri/rasilimali na vishikio vilivyoidhinishwa, si uwezo wa Roots | sawa | Y, 2.3.0 | HIFADHI: tayari ni mbadala wenye manufaa |
| `05-AdvancedTopics/mcp-sampling` | Uzalishaji wa moja kwa moja kupitia mtoa huduma | Mkusanyiko wa pamoja wa Python | Provider Responses API, si Sampling ya itifaki | sawa | Y, 2.3.0 | HIFADHI: mbadala unaopendekezwa na sajili |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Seva ya kisasa iliyolindwa | sawa | Y, 2.2.0 / 2.1.0 | HIFADHI |
| `05-AdvancedTopics/web-search-mcp` | Utafutaji wa wavuti | Mkusanyiko wa pamoja wa Python | Zana za utafutaji na miito ya mtoa huduma ya moja kwa moja | sawa | Y, 2.3.0 | HIFADHI |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Muunganisho wa wakala | Python/notebook | Daraja la ndani la MCP na mpaka wa wingu | sawa | Y, toleo la pamoja la 2.3.0 limewekwa; huduma ya moja kwa moja haijathibitishwa | HIFADHI |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Wakala mwenyeji | Mtoa huduma/SDK za wakala | Uidhinishaji wa toolbox ya nje na utafutaji wa zana | sawa | Hakuna SDK ya seva ya MCP ya moja kwa moja; itifaki ya nje haijathibitishwa | HIFADHI, hifadhi wazi tahadhari kuhusu matoleo ya huduma |
| `06-CommunityContributions/samples/python` | Mchango wa CSV | Python | Zana za kisasa na ingizo la CSV lenye kikomo | sawa | Y, 2.3.0 | HIFADHI |
| `07-LessonsfromEarlyAdoption/samples/python` | Matukio ya matumizi ya awali | Python | Zana za kisasa na majaribio yaliyotengwa kwa mtoa huduma | sawa | Y, 2.3.0 | HIFADHI |
| `08-BestPractices/samples/python` | Mbinu bora | Python | Uthibitishaji wa zana, tabia yenye mipaka, metadata ya kisasa | sawa | Y, 2.3.0 | HIFADHI |
| `08-BestPractices/reliability-sidecars/python` | Sehemu saidizi ya kutegemewa | Python, hakuna utegemezi wa MCP | Majaribio ya kurudia katika kiwango cha programu na idempotency | sawa | Hakuna SDK ya mawasiliano; inaweza kutumiwa pamoja na seva za kisasa | HIFADHI |
| `09-CaseStudy/docs-mcp/solution/python` | Urejeshaji wa nyaraka | Python | Zana za kisasa za nyaraka na mipango ya kujifunza | sawa | Y, 2.3.0 | HIFADHI |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Nyaraka za kihariri | Usanidi wa host | Seva ya nje katika VS Code | sawa | Host ya nje/tabia ya seva haijathibitishwa | HIFADHI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` na pyproject ya mzizi | Maabara ya mtiririko wa kazi | Python | Kivinjari/hali ya hewa/zana za GitHub, ugunduzi, idhini dhahiri | sawa | Y, 2.3.0 | HIFADHI |
| `11-MCPServerHandsOnLabs/solution` na requirements-test | Hifadhidata/Maabara za RAG | Python | zana za kisasa, MRTR, mwito wa uwekaji kumbukumbu wa itifaki uliopitwa na wakati | iliyopitwa na wakati | Y, 2.3.0 | HAMISHA utoaji wa kumbukumbu kwenda stderr na usasishe ukaguzi tegemezi/docs. **Imekamilishwa katika safu ya 1:** `sales_summary` kumbukumbu kwenda stderr kupitia `logging`; jaribio la wire, faili tano za README za maabara na `VALIDATION.md` iliyosasishwa (tazama matokeo) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Maandishi ya somo kwa Kiingereza | Mtaala | Nyaraka na vijisehemu vya ndani | Maelezo ya sasa pamoja na marejeo ya kihistoria ya/kuacha kutumia | sawa | Tumia jedwali la SDK husika kwa vijisehemu | HAMISHA mapendekezo yaliyosalia/kwa urambazaji pekee; hifadhi maonyo sahihi |
| `01-CoreConcepts/mcp-2026-07-28.md` | Mabadiliko yaliyofanyika | Ulinganisho wa kihistoria | Mifano ya kabla ya mabadiliko iliyohifadhiwa kwa makusudi/baada ya mifano ya wire | sawa | Si mfano wa zamani unaoweza kutekelezwa | HIFADHI; usifute kamwe |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Ushahidi wa kihistoria | Nyaraka | Marekebisho ya awali na vikwazo vilivyorekodiwa | sawa | Si mifano inayoweza kuendeshwa | HIFADHI historia; ongeza matokeo ya sasa |
| `translations/**`, `translated_images/**` | Mtaala uliotengenezwa | Nakala zilizotengenezwa | Marejeo ya itifaki ya zamani, yakiwemo masomo ya Kiingereza yaliyoondolewa tayari | iliyopitwa na wakati/marejeo yaliyoondolewa | Usikisie usaidizi wa SDK kutokana na maandishi yaliyotafsiriwa | HIFADHI bila mabadiliko; tengeneza upya kutoka vyanzo vya Kiingereza vilivyoathiriwa |

Hakuna mifano ya LEGACY ya SDK isiyoungwa mkono iliyothibitishwa katika orodha hii ya awali.
Usiongeze bango la uongo la legacy kwa SDK ya kisasa kwa sababu utekelezaji unashindwa
kwenye mashine hii. Usaidizi wa vipengele usiokuwepo unapaswa kuorodheshwa katika jedwali la mapengo.

## Rejesta ya vilivyoondolewa

Safu ya 2 hufuta faili zifuatazo kutoka kwenye msingi wa safu ya 1. Njia zilizo hapa chini ni
rekodi za kihistoria, si viungo vya faili ambazo hazipo tena. Somo lililolindwa la
mabadiliko yaliyofanyika na tafsiri zilizotengenezwa hazijabadilishwa.

| Eneo lililoondolewa au lililohifadhiwa | Sababu | Kinacholichukua nafasi |
| --- | --- | --- |
| FUTA `03-GettingStarted/02-client/client_example_rust.rs` | Mzunguko wa maisha wa zamani; unarudia mteja wa Rust wa kisasa unaoweza kuendeshwa na hauna ingizo huru la manifesti/la majaribio; unarejelea seva dada isiyokuwepo | [Suluhisho la kisasa la Rust](../03-GettingStarted/02-client/solution/rust/README.md); somo la mteja huhifadhi kiungo hicho na kuongeza dokezo la mbadala |
| FUTA `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Usafiri wa MRTR ni wa kisasa lakini Sampling bado imepitwa na wakati; ulinganisho wa mtoa huduma wa moja kwa moja unarudia mafunzo yaliyopo ya uzalishaji | [Wateja wa modeli wanaotumia mtoa huduma wa moja kwa moja](../03-GettingStarted/03-llm-client/README.md), [uzalishaji wa moja kwa moja](../05-AdvancedTopics/mcp-sampling/README.md), na [uombaji wa MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| FUTA `03-GettingStarted/14-sampling/solution/README.md` na `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Kazi ya bidhaa hurudia uwezo uleule uliopitwa na wakati na inategemea msaidizi wa mtoa huduma aliyefutwa | [Dokezo la mbadala la somo](../03-GettingStarted/14-sampling/README.md); hakuna kazi inayojirudia wala kiungo cha mfano wa baadaye kilichovunjika |
| ONDOA sehemu za mafunzo na vijisehemu kutoka `03-GettingStarted/14-sampling/README.md` | Maandishi ya zamani yaliwasilisha kimakosa MRTR kana kwamba inafanya Sampling kuwa ya sasa | Dokezo fupi la mbadala katika njia iliyopo, lenye viungo vya mtoa huduma wa moja kwa moja/uombaji wa sasa na uondoaji wa matumizi unaotakiwa na kanuni/viungo vya kumbukumbu za mabadiliko |
| FUTA `03-GettingStarted/tests/python/test_sampling.py`; badilisha ukaguzi wa ulinzi usiotegemea uwezo pekee | Katalogi mahususi ya mfano/ukaguzi wa mtoa huduma hauhusiani tena na mfano wowote; kufuta ulinzi wa mwendelezo usiohusiana kungepunguza ufunikaji | [Fixture ya uombaji kwa majaribio pekee](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [marekebisho ya MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), na zilizopo [majaribio ya mtoa huduma wa moja kwa moja](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` huhifadhi uhusishaji wa mada iliyothibitishwa |
| Roots ya kujitegemea/Majina ya folda za somo la Sampling katika Module 05 | Si wagombea wa kuondolewa: maudhui tayari yanafundisha muktadha dhahiri/API za moja kwa moja | Hifadhi mbadala za sasa na fafanua maelezo ya kuacha kutumia |
| Zana ya programu ya Apps inayoitwa `ping` | Si RPC ya core iliyoondolewa; majina ya kawaida `tools/call` hufafanuliwa na programu | Hifadhi utendaji wa Apps; fafanua au badilisha jina tu ikihitajika ili kuepusha mkanganyiko |

Jumla ya faili 15 zimeondolewa: orodha ya Rust, faili 13 za msimbo na/nyaraka
za somo la 14, na faili ya majaribio ya Sampling. Njia ya somo imebaki kuwa dokezo fupi.
Hakuna matoleo ya SDK yaliyobadilishwa; kuondoa manifesti mbili zilizopitwa na wakati si ongezeko la toleo.

Marekebisho ya urambazaji wa viungo vinavyoingia yanahusu mzizi `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, masomo ya mteja na seva ya hali ya juu, Apps
urambazaji, nyaraka za majaribio ya pamoja ya Python, na ingizo la sasa la `changelog.md`
ukaguzi. Marejeo ya njia za ukaguzi wa kumbukumbu za mabadiliko/yanabaki kama historia, si
viungo au maagizo yanayotumika. `.github/samples.json` haisajili tena mfano wowote kati ya ile miwili
iliyofutwa, ukaguzi wa vijisehemu vya nyaraka hautarajii tena vizuizi vya Python
katika dokezo mbadala, na majaribio ya urejeshaji wa uteuzi wa CI hukataa mizizi iliyoondolewa.

Uendelezaji wa muktadha, muda wa kuisha, uhusishaji wa mwombaji/na uchezaji upya unaofanana
vinaendelea kufunikwa kupitia uombaji halisi wa SDK. Fixture ya majaribio pekee si
mfano mpya wa pengo, mfumo wa uzalishaji wa idhini, wala mbadala wa safu ya 3.

## Ramani ya mtaala

Lugha humaanisha msimbo wa chanzo unaoweza kuendeshwa au vijisehemu vilivyoonyeshwa, si tafsiri.
Module 03 kwa kawaida huunga mkono Python, TypeScript, C#, Java, na Rust; kikokotoo chake cha JavaScript
pia ni mfano wa msingi. Module 05 kwa kiasi kikubwa ni Python pamoja na Java
OAuth na Python/C# wakala wenyeji. Kutokuwepo kwa lugha hapa chini hakumaanishi hitilafu ya SDK.

| Moduli/somo | Dhana | Lugha au muundo |
| --- | --- | --- |
| 00 Utangulizi; faharasa | Hosts, wateja, seva, istilahi | Ya kimawazo |
| 01 Dhana kuu; mabadiliko yaliyofanyika | Zana/rasilimali/vidokezo, metadata, ugunduzi, tofauti ya kihistoria | Python, JavaScript, C#, vijisehemu vya Java; michoro ya uhamishaji |
| 02 Usalama; vidhibiti vya usalama; kurasa za mbinu bora na marejeo ya haraka | Mipaka ya idhini, udanganyifu wa maelekezo, uaminifu, wigo | Dhana, mfano wa CIMD wa TypeScript |
| 02 Azure Content Safety na mwongozo wa utekelezaji | Mpaka wa usalama wa mtoa huduma | Dhana zilizounganishwa na mifano ya vitendo |
| 03.01 Seva ya kwanza | Zana na usafiri | Python, TypeScript, C#, Java, Rust |
| 03.02 Mteja | Ugunduzi, kuorodhesha zana/kuzipiga | Python, TypeScript, C#, Java, Rust |
| 03.03 Mteja wa LLM | Muunganisho wa moja kwa moja wa mtoa huduma unaodhibitiwa na mteja | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Usanidi wa host | Viungo vya JSON na seva zinazoweza kuendeshwa |
| 03.05 Stdio | Usafiri wa mchakato wa ndani, nidhamu ya stderr | Python, TypeScript, C# |
| 03.06 Utiririshaji wa HTTP | HTTP isiyo na hali, maendeleo yanayohusu ombi | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/majaribio ya modeli | Kazi ya Python na mwongozo wa host |
| 03.08 Majaribio | Madai ya wire na mocks za mtoa huduma | Mkusanyiko wa pamoja wa Python, Node, C#, Java, Rust |
| 03.09 Uwekaji | Uwekaji usio na hali na idhini | Ya kimawazo |
| 03.10 Ya hali ya juu | Zana za kiwango cha chini na uthibitishaji | Python, TypeScript |
| 03.11 Uthibitishaji rahisi | Bearer/tokeni za ufikiaji za JWT, wigo | Python, TypeScript |
| 03.12 Hosts | Usanidi mahususi wa host | JSON na mwongozo |
| 03.13 Inspector | Ugunduzi wa zana, utekelezaji, utatuzi | Amri za Inspector |
| 03.14 Dokezo la mbadala wa Sampling | Marejeo ya mtoa huduma wa moja kwa moja na uombaji; mafunzo yaliyopitwa na wakati yaliondolewa katika safu ya 2 | Marejeo pekee; hakuna onyesho la Sampling linaloweza kuendeshwa |
| 03.15 Apps | Rasilimali ya UI, zana, host iliyotengwa | TypeScript pekee |
| 03.16 Foundry Toolbox | Zana za toolbox ya nje | Python; wingu linahitajika |
| 03.17 Core isiyo na hali | Ugunduzi, metadata, vishikio dhahiri, wasikilizaji wa mzunguko, vidokezo vya akiba binafsi | Python, TypeScript, C# |
| 03.18 Ingizo la safari nyingi za kwenda na kurudi | Uombaji, maamuzi ya mtumiaji, hali iliyolindwa, vitambulisho vya majaribio upya, vikomo vya uchezaji upya | Python, TypeScript, C# |
| 03 Vikokotoo | Utekelezaji wa zana, hitilafu, ukaguzi wa kisasa wa wire | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Utekelezaji wa vitendo; uwekaji kurasa | Zana/rasilimali/vidokezo, usalama wa maudhui, uwekaji, uwekaji kurasa | Python, TypeScript, JavaScript, C#, Java; uwekaji kurasa katika Python |
| 05.01 Muunganisho | Mipaka ya mtoa huduma | Python ya pamoja |
| 05.02 Aina nyingi za maudhui | Picha zenye aina/sauti/maudhui ya maandishi | Python ya pamoja |
| 05.03 OAuth | MCP ya kisasa iliyolindwa na OAuth | Java/Spring AI |
| 05.04 Muktadha dhahiri | Hoja zilizoidhinishwa, URI za rasilimali, vishikio vinavyoisha muda | Python ya pamoja |
| 05.05 Uelekezaji | Uelekezaji wa programu; mwongozo wa vichwa | Python ya pamoja; hakuna lango la vichwa linaloweza kuendeshwa |
| 05.06 Uzalishaji wa moja kwa moja | API ya mtoa huduma wa moja kwa moja, bajeti, udhibiti wa hitilafu | Python ya pamoja |
| 05.07 Upanuzi | Nakala na hali ya programu | Dhana; hakuna mfano wa round-robin unaoweza kuendeshwa |
| 05.08 Usalama | Uidhinishaji kwa kila operesheni | Viungo na mwongozo wa Python |
| 05.09 Utafutaji wa wavuti | Zana zinazotolewa na mtoa huduma | Python |
| 05.10 Utiririshaji wa wakati halisi | Maendeleo yenye kikomo/kughairi | Python ya pamoja; hakuna mfano wa usajili unaoweza kuendeshwa |
| 05.11 Utafutaji wa wakati halisi | Hoja zinazozingatia muktadha | Python ya pamoja |
| 05.12 Entra | Utambulisho na uidhinishaji | Mwongozo; mpaka wa wingu |
| 05.13 Muunganisho wa wakala wa Foundry | Daraja la MCP na utengaji wa watoa huduma | Python/daftari |
| 05.14 Uhandisi wa muktadha | Bajeti za muktadha na urejeshaji | Python ya pamoja |
| 05.15 Usafirishaji maalum | Foleni ya ndani ya mchakato inayobeba ujumbe halisi wa MCP | Python |
| 05.16 Vipengele vya itifaki | Ugunduzi, uombaji wa MRTR, maendeleo, vidokezo vya akiba | Python ya pamoja |
| 05.17 Mawakala pinzani | Zana za pamoja, majukumu ya hoja yanayopingana | Python ya pamoja |
| 05.18 Wakala mwenyeji | Ugunduzi wa kisanduku cha zana, idhini, utafutaji wa zana | Python, C#; wingu linahitajika |
| 06 Jumuiya | Muundo wa michango na zana za CSV zenye mipaka | Python |
| 07 Matumizi ya awali; seva za Microsoft | Mabadilishano ya hali na mwenyeji/mipaka ya huduma | Mifano ya hali za Python na mwongozo wa dhana |
| 08 Mbinu bora; vipengele saidizi vya kutegemewa | Uthibitishaji, majaribio tena, kutorudia athari, kughairi | Python |
| 09 Fahirisi ya tafiti za visa | Miundo ya uzalishaji na tahadhari | Dhana |
| 09 Azure DevOps/YouTube | Uendeshaji wa kiotomatiki wa nje na idhini ya uandishi | Dhana/ya nje |
| 09 API Management | Lango la API-kwa-zana | Nje/mwongozo wa wingu |
| 09 Docs MCP, hali 1-3 | Urejeshaji, mipango ya masomo, muunganisho wa kihariri | Python na usanidi wa mwenyeji |
| 09 Publora | Uchapishaji wa mbali na uidhinishaji | Mwongozo wa huduma ya nje |
| 09 Mawakala wa usafiri | Uratibu wa mawakala | Mwongozo wa mfano wa nje |
| 10 Maabara 1 | Miundo na wenyeji | Usanidi wa zana za zana |
| 10 Maabara 2 | Zana za kivinjari na mteja wa modeli | Python |
| 10 Maabara 3 | Seva ya hali ya hewa na Inspector | Python |
| 10 Maabara 4 | GitHub iliyoidhinishwa/Uendeshaji wa kiotomatiki wa VS Code | Python |
| 11.00 Utangulizi | Muunganisho wa hifadhidata | Suluhisho la rejareja la Python la pamoja |
| 11.01 Usanifu | Hifadhi/mipaka ya watoa huduma | Suluhisho la rejareja la Python la pamoja |
| 11.02 Usalama | Uidhinishaji wa maduka na upangaji wa wapangaji | Suluhisho la rejareja la Python la pamoja |
| 11.03 Usanidi | Mategemezi na huduma za ndani | Python, SQL, kontena |
| 11.04 Hifadhidata | Skima, usalama wa safu, vekta | SQL |
| 11.05 Seva ya MCP | Mzunguko wa maisha wa kisasa na MRTR | Python |
| 11.06 Zana | Hoja za rejareja zenye mipaka | Python |
| 11.07 Utafutaji wa kisemantiki | Mpaka wa embedding na urejeshaji | Python, PostgreSQL/pgvector |
| 11.08 Majaribio | Majaribio ya muunganisho wa itifaki na hifadhidata | Python |
| 11.09 VS Code | Usanidi wa mwenyeji wa ndani | JSON |
| 11.10 Utekelezaji | Mpaka wa mbali uliolindwa | Mwongozo; sampuli ya ndani ni stdio |
| 11.11 Ufuatiliaji | Kumbukumbu na vipimo vya programu | Python; uwekaji kumbukumbu wa itifaki unahitaji uhamishaji |
| 11.12 Mbinu bora | Uidhinishaji, kushughulikia hitilafu, uendeshaji | Suluhisho la Python la pamoja |
| 12 Zana; 12.01 Programu ya Copilot | Usanidi wa mwenyeji na idhini ya zana | Usanidi na mwongozo |

## Uchambuzi wa mapengo

P1 ni msingi wa seva/usahihi wa mteja na kubadilisha mafunzo yaliyoondolewa.
P2 ni viendelezi vya hiari, kina cha uendeshaji, na usawa wa ziada wa lugha.
P3 ni ufundishaji wa ziada. Njia zilizopendekezwa si viungo mpaka ziwepo.
Utafutaji wa chanzo katika hifadhi nzima haukupata kinachoweza kuendeshwa kwa uwazi `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, au JSON Schema `2020-12` zoezi.
Usaidizi usio wa moja kwa moja wa SDK si sawa na somo linalotumia kipengele hicho kwa vitendo.

| dhana | imefunikwa kwa sasa? (wapi) | pengo | sampuli iliyopendekezwa | moduli lengwa | lugha | kipaumbele (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Maombi yasiyo na hali na vitambulisho vya wazi | [03.17](../03-GettingStarted/17-stateless-core/README.md), yameongezwa katika tabaka la 3 | Yamekamilika kwa lugha tatu; uhifadhi uliosambazwa haujajumuishwa | Hifadhi ya programu ya pamoja, kitambulisho wazi cha kikapu, wasikilizaji wawili, hakuna utegemezi wa mshikamano | 03 | Python, TypeScript, C# | P1 |
| Ugunduzi na uteuzi wa toleo | [03.17](../03-GettingStarted/17-stateless-core/README.md), yameongezwa katika tabaka la 3 | Yamekamilika kwa lugha tatu; matoleo mahususi ya Python yamethibitishwa katika CI | Ugunduzi halisi wa STDIO, hitilafu za toleo la ufunguzi lisilotumika, urejeshaji wa HTTP, wateja wa SDK wa kisasa pekee | 03 | Python, TypeScript, C# | P1 |
| Uombaji wa MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), umeongezwa katika tabaka la 3 | Umekamilika kwa lugha tatu; matoleo mahususi ya Python yamethibitishwa katika CI | Ingizo la mtumiaji lisilo nyeti, kubali/kataa/ghairi, hali iliyolindwa, mwangwi sahihi na vitambulisho vipya | 03 | Python, TypeScript, C# | P1 |
| Ubadilishaji wa Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), umeongezwa katika tabaka la 3 | Umekamilika kwa lugha tatu | Funguo za hati zilizoidhinishwa kama hoja za kawaida; hakuna njia holela au uwezo wa Roots | 03 | Python, TypeScript, C# | P1 |
| Ubadilishaji wa Sampling | Wateja wa watoa huduma moja kwa moja katika 03.03; uzalishaji katika 05.06; [dokezo la ubadilishaji](../03-GettingStarted/14-sampling/README.md) | Umekamilika kwa kutumia tena na viungo vipya vya ingizo la mtumiaji katika lugha mbalimbali/vya muktadha | Hakuna sampuli rudufu ya payload ya Sampling; MRTR haiondoi hali ya kuacha kutumia Sampling | 03 na 05 | Wateja waliopo wa Python, TypeScript, C#, Java, Rust | P1 |
| Usajili wa mabadiliko | Maelezo katika masomo ya itifaki/ya utiririshaji | Hakuna mtiririko wa hiari unaoweza kuendeshwa, uthibitisho, uwekaji lebo wa arifa, usafishaji wa kukatika kwa muunganisho | `mcp-subscriptions` | 05 | Python, TypeScript, C# baada ya uthibitishaji wa chanzo | P2 |
| Kiendelezi cha Tasks | Maelezo ya masomo ya dhana kuu na uhamishaji | Hakuna mzunguko wa maisha wa kazi endelevu unaoweza kuendeshwa:/pata/sasisha/ghairi | `mcp-tasks` kwa majadiliano ya wazi ya kiendelezi na hitilafu za hali ya mwisho | 05 | Python, TypeScript, C# baada ya uthibitishaji wa chanzo; pengo la kiendelezi la mteja wa kisasa wa Java 2.2 limethibitishwa | P2 |
| MCP Apps | Seva ya TypeScript inayoweza kuendeshwa/mwenyeji katika 03.15 | Python/C# usawa na jedwali la wenyeji | Panua somo lililopo, si nakala nyingine ya TypeScript | 03.15 | Python, C# ikiwa tu API za SDK za kiendelezi zimethibitishwa | P2 |
| Wigo wa akiba na vichwa vya uelekezaji | [03.17](../03-GettingStarted/17-stateless-core/README.md) lango na ukaguzi wa waya | Ulinganifu wa vichwa/vidokezo vya faragha vya TTL sifuri vimefunikwa; utengaji wa akiba iliyopatikana bado umeahirishwa | Hakuna utekelezaji wa akiba wala dai la matumizi tena ya akiba lililojaribiwa | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry na stderr | Maelezo ya logger za stderr na ufuatiliaji | Hakuna zoezi la uenezaji wa muktadha wa ufuatiliaji; rejareja bado hutoa kumbukumbu za itifaki zilizopitwa na wakati | `mcp-observability`, wazi `_meta` muktadha pamoja na kunasa stderr | 05 | Python, TypeScript, C# baada ya uthibitishaji wa chanzo | P2 |
| Kuimarisha uidhinishaji | Sampuli ya CIMD ya TypeScript na majaribio ya mtoaji | Usawa wa lugha za ziada; huduma ya uthibitishaji ya nje haiwezi kudhaniwa kuwa imejaribiwa | Panua somo lililopo la uthibitishaji badala ya kulirudia | 02 | Python, C# baada ya usaidizi wa SDK ya uthibitishaji kuthibitishwa | P2 |
| JSON Schema 2020-12 kamili | Skima za kawaida zilizozalishwa | Hakuna onyesho mahususi la `$defs`/`$ref`/utungaji na matokeo yasiyo ya kitu | `mcp-json-schema` pamoja na utatuzi wa marejeo ya ndani pekee na vikomo vya uthibitishaji | 05 | Python, TypeScript, C# baada ya uthibitishaji wa chanzo | P2 |
| Kabla/baada ya uhamishaji | Somo lililolindwa la 01 kuhusu yaliyobadilika | Hakuna tofauti ya uhamishaji ya kulinganisha inayoweza kuendeshwa | Ongeza tofauti yenye maelezo kwenye somo lililopo baada ya mifano ya ubadilishaji kuthibitishwa | 01 | Python kwanza; usifufue mapendekezo ya zamani | P3 |

## Mpango wa uthibitishaji na ushahidi

**Orodha ya vitu imekamilika:** uchanganuzi kamili wa faili zinazofuatiliwa, manifesti za SDK, ramani ya mada ya Kiingereza,
ulinganisho na vipimo rasmi, na ukaguzi wa usaidizi katika madokezo ya matoleo.
**Ushahidi wa utekelezaji wa Tabaka la 1:** umerekodiwa katika
[Matokeo ya Tabaka la 1](#layer-1-outcomes-migration-pr). Sampuli ambazo Tabaka la 1 halikubadilisha
hazikuendeshwa tena, na madai ya awali ya majaribio ya hifadhi si
ushahidi mpya.

Ugunduzi wa awali wa mazingira ulipata kizindua cha Python cha Windows Store pekee, bila
Node/npm/Java/Maven/amri za Rust kwenye PATH, na kizindua cha .NET kisicho na
SDK iliyoripotiwa. Jaribio la kuorodhesha Python halikuanza mchakato wa Python na
likasitishwa; orodha iliyokamilika ilitumia PowerShell/ya .NET badala yake.
Jaribu kutoa zana katika mazingira yaliyotengwa baada ya kushindwa mahususi kwa zana, bila
kubadilisha mipangilio ya mashine inayoshirikiwa. Usilaumu runtime isiyopatikana kwa
sandbox wala kuiita sampuli LEGACY kimakosa.

Kwa kila sampuli iliyobadilishwa au/mpya, rekodi: SDK/runtime, amri ya build/na majaribio,
msimbo wa kutoka, makosa ya toleo la itifaki, metadata ya ombi,/vidokezo vya itifaki, `resultType`, vidokezo vya akiba,
vipengele inavyotoa, na matokeo ya Inspector 2.17.0. Hitilafu zikijumuisha maonyo ya kuacha kutumia.
Kwa HTTP ghafi, thibitisha vichwa vinavyohitajika na kutokuwepo kwa hali ya kipindi cha itifaki.
Mock mipaka ya watoa huduma katika majaribio pekee; ripoti ukaguzi wa watoa huduma wa moja kwa moja kando.
Safisha kila mchakato ulioanzishwa kwa ajili ya uthibitishaji.

Endesha uthibitishaji wa viungo lengwa na vipande vya maandishi katika Kiingereza na tafsiri,
ukitenganisha hitilafu za tafsiri zilizokuwepo awali na kasoro mpya. Faili za tafsiri
haziwezi kurekebishwa mwenyewe. Upatikanaji wa viungo vya nje ni ukaguzi tofauti wa
mtandao; ukaguzi wa Markdown wa sintaksia pekee si kikagua viungo.
Usidai kuwa hakuna viungo vilivyovunjika ikiwa bado kuna aina yoyote ambayo haijakaguliwa au inashindwa.

## Matokeo ya Tabaka la 1 (PR ya uhamishaji)

Tarehe: 2026-12-04. Tawi `leestott-migrate-samples-mcp-2026-07-28`.

### Mabadiliko yaliyofanywa

| Njia | Mabadiliko | Sababu |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` kumbukumbu `sales_summary row_count=<n>` kupitia Python `logging` (stderr) badala ya `ctx.session.send_log_message` | Uwezo wa Logging wa itifaki umeacha kutumika tangu 2026-07-28; msaidizi wa SDK ulileta `MCPDeprecationWarning` (maonyo 4 katika utekelezaji wa msingi) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Miito `logging.basicConfig(level=logging.INFO)` katika sehemu ya kuingiza ya seva ya majaribio | Fanya mstari wa stderr uonekane katika jaribio la waya |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture hunasa stderr; `test_wire_mrtr_and_stderr_logging` huthibitisha kutokuwepo kwa `notifications/message` hata pamoja na `io.modelcontextprotocol/logLevel: info`, huthibitisha mstari wa stderr, na huthibitisha kuwa jaribio tena halitumii arifa ya kumbukumbu | Inabadilisha uthibitisho kwamba arifa ya kumbukumbu ya itifaki imepokelewa |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Maandishi ya somo sasa yanasema kumbukumbu za waendeshaji huenda stderr na kwamba arifa za kumbukumbu za itifaki hazitolewi; `08-Testing` yanaonyesha `-W error` amri ya pytest | Dumisha ulinganifu wa masomo ya Kiingereza na msimbo |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Safu zilizosasishwa pamoja na kifungu cha "uthibitishaji upya wa 2026-12-04" | Rekodi tofauti na ushahidi |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` inasema 2026-07-28 (ilikuwa 2025-11-25) | Lebo iliyopitwa na wakati; msimbo tayari ulitumia `serveStdio` pamoja na `legacy: "reject"` |
| `changelog.md` | Ingizo jipya la "Desemba 4, 2026" | Mkataba wa hifadhi kuhusu mabadiliko muhimu |

### Maboresho ya matoleo ya SDK

Hakuna. Kila manifesti tayari inalingana na matoleo lengwa yaliyobandikwa kwenye AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 na adapta ya Node 2.1.2, C# 2.4.0 kwenye net10.0, SDK ya Java
2.2.0 pamoja na Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Viwango vya chini vya usaidizi katika jedwali la SDK hapo juu vimeripotiwa kando na hakuna kilichorejeshwa kwenye toleo la zamani.
Viwango vya chini vya usaidizi katika jedwali la SDK hapo juu vimeripotiwa kando na hakuna kilichorejeshwa kwenye toleo la zamani.

### Sehemu za kuingizia zilizothibitishwa (ukaguzi tuli, hakuna mabadiliko yanayohitajika)

| Eneo | Ushahidi | Matokeo |
| --- | --- | --- |
| TypeScript/Wateja wa JavaScript | `versionNegotiation` zimebandikwa kwenye 2026-07-28 | Ya kisasa; hakuna mabadiliko |
| TypeScript/Seva za stdio za JavaScript | `serveStdio(..., { legacy: "reject" })` | Ya kisasa; hakuna mabadiliko |
| TypeScript/Seva za HTTP za JavaScript | `createMcpHandler` usafirishaji kwa kila ombi | Ya kisasa; hakuna mabadiliko |
| C# | Kila mteja huweka `McpClientOptions { ProtocolVersion = "2026-07-28" }`; seva za HTTP hutumia `WithHttpTransport(o => o.Stateless = true)` | Ya kisasa; hakuna mabadiliko |
| Java | Kila uingizaji ni `io.modelcontextprotocol.modern.*`; seva za Spring AI huchagua `MODERN` | Ya kisasa; hakuna mabadiliko |
| Seva za stdio za Rust (`01-first-server/solution/rust`, `samples/rust`) | Huita `.serve(stdio())` lakini hubadilisha `supported_protocol_versions()` kuwa `[V_2026_07_28]` pekee. Katika rmcp 3.12.1 `serve_server_with_ct_inner` majibu `server/discover`, hukubali ombi la kwanza lenye `_meta`kamili iliyo ndani, na hukataa `initialize` kwa sababu `negotiate_protocol_version` haipati toleo lenye mazungumzo ya kuanzisha muunganisho. Tahadhari ya orodha kuhusu `serve()` inahusu upande wa mteja. | Ya kisasa kulingana na usomaji wa chanzo; **HAIJATHIBITISHWA kwa utekelezaji** (hakuna toolchain ya Rust iliyowekwa; hakuna faili ya Rust iliyobadilishwa) |
| Python `docs_client.py` | Chaguomsingi ni `PROTOCOL_VERSION` kwa `send_discover`; `--legacy-server` ni ya kuchagua kwa kituo cha mwisho cha nje kilichoainishwa wazi, huchapisha taarifa ya stderr na hukataliwa kwa onyesho lililojumuishwa | Chaguo la kimakusudi la uoanifu; hakuna mabadiliko |
| Python `ClientSession(*streams)` katika `05-AdvancedTopics/samples/queue_transport.py` | Iliendeshwa kwa `python -W error`: ugunduzi unaorodhesha 2026-07-28, `tools/list` na `tools/call` hufaulu, msimbo wa kutoka 0 | Ya kisasa; hakuna mabadiliko |
| Yatima `client_example_rust.rs`, folda za sampuli za somo-14 | Haijaguswa | Ni sehemu ya safu ya uondoaji |

### Ushahidi wa uthibitishaji

Mazingira ya uendeshaji ya seva yaliwekwa katika folda ya kipindi iliyotengwa; hakuna
mazingira ya pamoja yaliyobadilishwa. Python 3.13.17 (kifurushi rasmi cha NuGet), Node 26.14.0
(SHA-256 ilithibitishwa dhidi ya toleo rasmi `SHASUMS256.txt`) na npm 11.21.3.

| Ukaguzi | Amri (kutoka kwenye saraka iliyobainishwa) | Matokeo |
| --- | --- | --- |
| Msingi wa Labs kabla ya marekebisho | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` katika `11-MCPServerHandsOnLabs/solution` | 39 zimefaulu, 1 imerukwa, 4 `MCPDeprecationWarning` kutoka `server.py:99` |
| Kichujio kinanasa msimbo wa zamani | Amri ileile yenye msimbo wa zamani `server.py` uliorejeshwa | 4 zimeshindwa |
| Labs baada ya marekebisho | Amri ileile | 39 zimefaulu, 1 imerukwa, hakuna maonyo (utekelezaji wa mwisho 2026-12-04 16:42 UTC) |
| Usakinishaji na uundaji wa Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Hakuna mahitaji yaliyovunjika; msimbo wa kutoka 0 |
| Uundaji wa stdio wa TypeScript | `npm ci` kisha `npm run build` katika `03-GettingStarted/05-stdio-server/solution/typescript` | Msimbo wa kutoka 0 |
| Waya wa stdio wa TypeScript | JSON-RPC ghafi kupitia stdio | `server/discover` hurejesha `resultType: "complete"` kwa `supportedVersions: ["2026-07-28"]`; `tools/list` na `tools/call` hufaulu; `ping` na `initialize` hurejesha -32601; stdout ina JSON-RPC pekee |
| Inspector ya stdio ya TypeScript | CLI ya Inspector 2.17.0, `--protocol-era modern`, `tools/list` na `tools/call` | Imefaulu |
| Sampuli ya usafirishaji wa foleni | `python -W error queue_transport.py` katika `05-AdvancedTopics/samples` | Msimbo wa kutoka 0 |
| Ukaguzi wa sintaksia ya Markdown | `markdownlint-cli2` kwenye faili 7 za Markdown zilizobadilishwa, zikilinganishwa na msingi | matokeo 351 kabla na baada; hakuna matokeo mapya (yote yalikuwepo awali, hasa MD013/MD022/MD032 katika `changelog.md` maingizo) |
| Viungo vya ndani na vipande vya ukurasa | Hati kwenye faili 7 za Markdown zilizobadilishwa | viungo 80 vya ndani vimekaguliwa, 0 havipo, 0 vina vipande vibaya |

### Vipengee VISIVYOTHIBITISHWA na vizuizi

- **Majaribio ya hifadhidata ya Labs.** Jaribio moja limerukwa kwa sababu `TEST_DATABASE_URL` haijawekwa. Hakukuwa na PostgreSQL hai/au pgvector iliyopatikana.
- **Ya ndani `httpx2` imefungwa kwa toleo.** `requirements-test.txt` imefunga toleo kuwa 2.17.0; faharasa pekee iliyofikiwa (ni proksi ya kifurushi cha Microsoft iliyopitwa na wakati) inaishia kwenye 2.16.2 na `files.pythonhosted.org` imeshindwa kukamilisha makubaliano ya TLS kutoka kwa seva pangishi hii. Seti ya majaribio ya labs ya ndani iliendeshwa kwa 2.16.2. Hakuna alama za kuruka TLS wala usakinishaji wa kimataifa uliotumika. **Sasisho la CI ya upstream lililoripotiwa na mratibu:** [kazi ya Linux labs ya safu ya 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) ilisakinisha toleo halisi `mcp==2.3.0` na `httpx2==2.17.0`; `python -m pytest -q` ikarejesha `39 passed, 1 skipped in 3.00s` kwenye `2026-12-04T16:51:34.6614726Z`. Hili linatatua utekelezaji wa labs nje ya mtandao wenye toleo lililofungwa hasa katika CI, si kizuizi cha kioo cha ndani.
- **Inspector kwa seva ya labs.** Haikuendeshwa tena kwa mabadiliko haya; uendeshaji wa awali uliorekodiwa umo ndani ya `VALIDATION.md`. Jaribio la waya la stdio hufanyia majaribio tabia ileile.
- **Hali ya wavuti ya Inspector.** Inspector 2.17.0 hutumia kwa chaguomsingi enzi ya itifaki ya zamani, kwa hiyo uendeshaji wa CLI wa dharura dhidi ya seva za kisasa pekee hukataliwa isipokuwa `--protocol-era modern` ipitishwe. Zile zilizopo `npm run inspector` scripts na READMEs hazikubadilishwa; watumiaji huchagua enzi ya kisasa kwenye kiolesura. Imerekodiwa kama uchunguzi pekee.
- **Kufunga toleo la stdio la TypeScript.** `serveStdio` hufunga muunganisho kwenye toleo la ombi la kwanza. Ofa isiyo halali `protocolVersion` kama ombi la kwanza hurejesha -32022, lakini toleo tofauti baada ya ombi halali la kwanza halikataliwi. Hili linalingana na dokezo la uhamishaji la TypeScript SDK 2.4.0 na si hitilafu katika sampuli.
- **Haikutekelezwa katika safu ya 1:** Java, C# na sampuli za Rust (hakuna JDK/Maven, .NET SDK au zana za Rust zilizowekwa, na hakuna msimbo huo uliobadilishwa), pamoja na seti za majaribio ya sampuli ambazo safu ya 1 haikugusa. Usizichukulie hizi kama mapungufu ya usaidizi au hali ya LEGACY.
- **Msingi wa viungo vya hazina (uliotolewa na mratibu).** Faili 8,375 za Markdown zilizofuatiliwa na watahiniwa 36,470 wa lengwa la ndani walichunguzwa, huku chanya zisizo sahihi 56 za msimbo wa ndani zikichujwa. Malengo ya ndani yaliyokosekana: Kiingereza 0, tafsiri zilizozalishwa 2,413 (kwa mfano `translations/ar/01-CoreConcepts/README.md:71` kwa `./mcp-2026-07-28-release-candidate.md`, na `translations/ar/02-Security/README.md:492` kwa `./mcp-security-best-practices-2025.md`). Haya yalikuwepo kabla ya kazi hii na hayawezi kuhaririwa kwa mkono. Viungo vya HTTP vya nje (matukio 54,630) na viungo 973 vyenye vipande havikukaguliwa, kwa hiyo hakuna dai la hazina nzima kuwa na “viungo vilivyovunjika sifuri” linalotolewa.

### Vighairi vya grep vilivyoainishwa

Grep yenye matokeo sifuri kabisa haizalishwi kimakusudi. Matokeo yaliyosalia nje ya
somo la uhamishaji lililolindwa ni:

- Madai hasi yanayosema kuwa `Mcp-Session-Id` haipo: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, na majaribio ya Java na Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, ambayo huthibitisha kuwa `ping` na `logging/setLevel` hukataaliwa.
- Maandishi ya kihistoria au ya ufafanuzi `2025-11-25` katika `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` na `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Somo-14 `sampling_callback` na `03-GettingStarted/tests/python/test_sampling.py` yalikuwepo katika safu ya 1; yote mawili yameondolewa katika safu ya 2.
- Maudhui yote ya `translations/` , ambayo huzalishwa upya badala ya kuhaririwa.

### Faili za Kiingereza zinazohitaji uzalishaji upya wa tafsiri

Markdown pekee ndiyo hutafsiriwa. `translations/` haikubadilishwa.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Mabadiliko yasiyo ya Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) na ripoti hii ya kazi hazihitaji uzalishaji upya.

## Matokeo ya safu ya 2 (PR ya uondoaji)

Tarehe: 2026-12-04. Tawi `leestott-mcp-invalid-sample-removals`.
Msingi: `leestott-migrate-samples-mcp-2026-07-28` kwenye
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

ya [daftari la uondoaji](#removal-ledger) hurekodi kila ufutaji halisi na
badala yake. Hakuna ongezeko la SDK, sampuli mpya ya mtaala, wala uhariri wa tafsiri kwa mkono.

### Ushahidi wa uthibitishaji wa uondoaji

Mazingira ya ndani ya uendeshaji: CPython 3.13.17 iliyotengwa; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, na httpx2 **2.16.2**.
Toleo la mtoa huduma ni mbadala wa uchunguzi, si
toleo la OpenAI 3.61.0 lililofungwa kwenye hazina; tazama kizuizi hapa chini. Hakuna faili ya manifest iliyoshushwa toleo.
Node 26.14.0 huendesha moja kwa moja kizindua kilichohifadhiwa kwenye akiba cha Inspector 2.17.0, huku
`MCP_CATALOG_PATH` ikiwa imewekewa upeo wa vizalia vya kipindi badala ya folda ya nyumbani ya mtumiaji.
Amri zote zilizo hapa chini huendeshwa kutoka kwenye mzizi wa hazina isipokuwa imeelezwa vinginevyo.

| Ukaguzi | Amri au ushahidi | Matokeo |
| --- | --- | --- |
| Muendelezo uliolengwa/majaribio ya urejeshaji wa uthibitishaji | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 yamefaulu ndani ya sekunde 4.20; hakuna maonyo |
| Seti ya majaribio ya Python ya Module 03 iliyosalia | Alama zilezile za maonyo pamoja na `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 yamefaulu ndani ya sekunde 39.72; stdio halisi ya SDK/HTTP, mpaka wa mtoa huduma wa moja kwa moja umeigizwa, hakuna maonyo |
| Ukusanyaji, vitegemezi, sintaksia | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 yamekusanywa; hakuna mahitaji yaliyovunjika; msimbo wa kutoka 0 |
| Uteuzi wa seti ya majaribio na sajili | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 yamefaulu; mizizi 30 ya seti za majaribio zinazoweza kutekelezwa imechaguliwa; hakuna mzizi wa sampuli iliyoondolewa |
| Badala iliyopo ya sasa ya MRTR | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Msimbo wa kutoka 0; `Protocol: 2026-07-28 complete`, zana saba, matokeo ya rasilimali/vihamasishi, `beginner brief about weather`, uchunguzi tatu |
| Inspector, kifaa cha majaribio pekee | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; rudia kwa kutumia `--method tools/call --tool-name list_records` | Huorodhesha `record` na `list_records`; hurejesha orodha tupu, `isError: false`; msimbo wa kutoka 0 |
| Inspector, seva ya MRTR iliyosalia | ileile `tools/list` amri yenye `05-AdvancedTopics/samples/advanced_server.py` | Zana saba za sasa; msimbo wa kutoka 0. Uombaji mwingiliano ulifanyiwa majaribio na majaribio ya mteja wa SDK/si mwito huu wa CLI |
| Viungo vyote vya ndani na nanga za Kiingereza | Ya kusoma pekee `md_link_audit.py --english` kutoka kwenye kipindi cha safu ya 1, ripoti ya JSON ikiwa katika kipindi hiki | Faili 177 za Markdown za Kiingereza, viungo 1,696 vya ndani, malengo 0 yaliyokosekana, vipande 0 vibaya; viungo 1,061 vya nje havikufunguliwa |
| Malengo ya ndani ya hazina nzima | ya ndani ya mstari ya mratibu/ukaguzi wa marejeo wa PowerShell, baada ya kuweka ufutaji kwenye hatua ya maandalizi | Faili 8,372 za Markdown, watahiniwa 36,370 wa lengwa la ndani, Kiingereza: 0 zilizokosekana; tafsiri zilizozalishwa: 2,468 zilizokosekana |
| Faili zilizolindwa na ufutaji | `git diff --cached --exit-code` kwa tafsiri, picha zilizotafsiriwa, somo la kilichobadilika, na masomo yote mawili mbadala ya Module 05; ukaguzi wa kuwepo kwenye mfumo wa faili kwa njia zote zilizofutwa | Maudhui yaliyolindwa hayajabadilika; malengo yaliyofutwa hayapo |

Ufunikaji uliodumishwa: wa muda `input_required` na matokeo yaliyokamilika, ugunduzi,
vidokezo vya akiba, hitilafu za matoleo yasiyotumika, uwezo wa uombaji unaokosekana,
zilizoghushiwa/hali iliyoisha muda wake, hoja zilizobadilishwa, matumizi tena ya zana isiyo sahihi, uhalalishaji wa
ufungaji wa mada, kukubaliwa kwa/kukataliwa kwa/ingizo lililoghairiwa, na marudio yanayofanana.
Majaribio ghafi ya uidhinishaji sasa hutumia ID mpya za JSON-RPC. Madai hasi yaliyopo
ya waya kuhusu vichwa vilivyoondolewa/na mbinu yamesalia bila kubadilika.

### Vizuizi vilivyosalia vya uondoaji

- **Ukaguzi wa Markdown bado una matatizo.** Chaguomsingi `markdownlint-cli2` kwenye faili kumi za Markdown
  zilizobadilishwa huripoti matokeo 757 dhidi ya 747 katika msingi wa safu ya 1
  MD013 pekee (urefu wa mstari wa safu 80) ndiyo unaoonekana kwenye mistari iliyoongezwa, hasa
  katika majedwali ya ushahidi wa hesabu/; hakuna ukiukaji mpya wa kanuni zisizohusu urefu.
  Hazina inapendekeza urefu unaofaa, si kikomo kigumu. Uumbizaji uliopo
  haukuandikwa upya kama sehemu ya safu hii ya uondoaji.
- **Seti halisi ya vitegemezi vya ndani: HAIJATHIBITISHWA.** Proksi ya vifurushi iliyosanidiwa
  ina OpenAI hadi toleo 3.60.0 pekee, kwa hiyo kusakinisha
  `openai==3.61.0` hitaji hilo lisilobadilishwa kunashindwa. PyPI ya moja kwa moja inashindwa kukamilisha makubaliano ya TLS na
  `files.pythonhosted.org`. Uendeshaji wa majaribio 47 unatumia OpenAI 3.60.0 ya uchunguzi;
  hauthibitishi toleo halisi lililofungwa la mtoa huduma. Hakuna ubatilishaji usio salama wa TLS,
  mabadiliko ya mipangilio ya mashine ya pamoja, wala mabadiliko ya toleo lililofungwa kwenye hazina yaliyotumika.
- **Tafsiri zilizozalishwa zinahitaji kuzalishwa upya.** Malengo 2,468 ya ndani yaliyokosekana
  yanajumuisha malengo 2,413 ya msingi pamoja na **viungo 55 vipya vilivyopitwa na wakati**:
  `translations/<language>/03-GettingStarted/02-client/README.md` bado kinaelekeza
  kwenye `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Chanzo cha mteja wa Kiingereza sasa kinaelekeza kwenye suluhisho linaloweza kuendeshwa. Zalisha upya
  nakala zote 55 badala ya kuzihariri kwa mkono au kubakiza kiwakilishi cha msimbo kisicho sahihi.
- **Wigo wa viungo.** Ukaguzi wa regex wa hazina nzima haupakui watahiniwa wake 54,491 wa
  viungo vya nje wala kuthibitisha watahiniwa wake 981 wenye vipande.
  Ukaguzi tofauti wa Kiingereza huthibitisha vipande vya Markdown vya ndani, si nanga zote za
  tafsiri au tovuti nzima iliyotolewa. Idadi za watahiniwa hutofautiana na
  ukaguzi wa awali kwa sababu chanya zisizo sahihi za msimbo wa ndani huchujwa mapema.
  Hii ina maana marejeo sifuri ya ndani ya Kiingereza yaliyovunjika, si sifuri kwa hazina nzima.
- **Mazingira ya sampuli ambayo hayakubadilika.** Rust, Java, na C# hazikuendeshwa ndani ya nchi;
  hakuna SDK husika iliyosakinishwa na chanzo chake hakikubadilishwa.
  Miito hai ya mtoa huduma na uidhinishaji wa wingu bado **HAIJATHIBITISHWA** bila
  vitambulisho. Kifaa kipya ni cha majaribio pekee, si somo jipya linaloweza kutumwa.
- **Kutafuta sifuri halisi kwa grep hakudaiwi kimakusudi.** Maneno ya vipengele vilivyoondolewa
  bado yanaonekana katika majaribio hasi, rekodi za kihistoria, maelezo ya kuacha kutumia,
  somo lililolindwa la what's-changed, tafsiri zisizobadilika, na jina la zana ya
  Apps. Utekelezaji hai wa Sampling wa somo-14 umefutwa; majina
  hayakufichwa ili kutengeneza idadi ya sifuri.

### Vyanzo vya Kiingereza vya uzalishaji upya wa safu ya 2

Zalisha upya vyanzo hivi vya Kiingereza katika lugha zilizozalishwa zilizoorodheshwa
hapa chini; usihariri faili zilizotafsiriwa mwenyewe:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Sawazisha au ondoa nakala zinazozalishwa zilizopitwa na wakati za vyanzo hivi vilivyofutwa
kupitia mtiririko wa kazi wa tafsiri:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Ripoti hii ya kazi na faili za majaribio zisizo za Markdown za/usanidi/hazihitaji
kuzalishwa upya kwa tafsiri. Viungo vilivyopo vilivyozalishwa vinaweza kubaki vimepitwa na wakati
hadi mtiririko huo wa kazi utakapoendeshwa; havijaonyeshwa kana kwamba vimerekebishwa katika PR hii.

### Ombi la usafishaji wa tafsiri: limezuiwa

Ombi la ufuatiliaji lilitaka tafsiri zilizopitwa na wakati zifutwe. Ukaguzi wa njia zinazofuatiliwa
ulipata **faili 165 zilizotafsiriwa ambazo kwa kweli hazina chanzo**: njia tatu za README za Kiingereza zilizofutwa hapo juu kila moja ina nakala katika lugha zote 55 zinazozalishwa.
README 55 zilizotafsiriwa za mzizi wa somo-14 bado zina chanzo cha Kiingereza
cha somo-14 sasa kina (ambacho ni
dokezo la badala), na vilevile masomo 55 ya mteja yaliyo na viungo vya Rust vilivyopitwa na wakati
. Faili hizi 110 zinahitaji kuzalishwa upya, si kufutwa kabisa.

Mtiririko wa kazi ulioandikwa wa Co-op Translator haupo kwenye tawi hili:
`.github/workflows/` ina `samples-ci.yml`tu. Orodha hai ya mitiririko ya kazi ya hazina
pia haina mtiririko wa kazi wa usafishaji/wa tafsiri. Kwa hiyo,
usafishaji wa kiotomatiki haukuweza kuendeshwa. Hakuna uhariri wa mikono wa faili zilizozalishwa wala
mbinu ya kutumia hati ya kufuta iliyotumika. Wasimamizi wa hazina wanahitaji kurejesha
mchakato ulioidhinishwa wa tafsiri ili kusawazisha faili 165 zisizo na chanzo na
kuzalisha upya vyanzo vilivyoathiriwa; PR hii haidai kuwa hilo limetokea.

## Matokeo ya safu ya 3 (PR ya kipengele)

Tarehe: 2026-12-04. Sampuli mpya zinatumia pini lengwa zilizopo za hazina badala ya
kushusha matoleo hadi viwango vya awali vya usaidizi. Hakuna tafsiri zilizozalishwa zilizohaririwa.

### Sampuli ya msingi isiyo na hali

Imeongezwa [03.17](../03-GettingStarted/17-stateless-core/README.md) kwa kutumia Python,
TypeScript, na seva za C# na wateja wa SDK. Wasikilizaji wawili huru wa HTTP
wanashiriki hifadhi ya ndani ya mchakato yenye kikomo; msikilizaji wa tatu husambaza maombi kwa zamu.
Hii inathibitisha vishikio vya wasikilizaji tofauti, si hifadhi ya kudumu ya michakato tofauti.
Wasikilizaji wote hutumia loopback pekee. Sifa za kuingia za kufundishia za umma si
uthibitishaji halisi, na `clientInfo` haitoi mmiliki kamwe.

| Utekelezaji | Pini mpya | Ushahidi wa uundaji/na uendeshaji | Inspector 2.17.0, STDIO ya kisasa |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Majaribio matano yalifaulu kwenye Python 3.13.17 na `-W error`; httpx2 ya ndani ilikuwa 2.16.2, kwa hiyo uthibitishaji wa HTTP kwa pini halisi **HAJATHIBITISHWA** | `tools/list` na `tools/call create_basket` yalifaulu katika mazingira yale yale ya uchunguzi |
| TypeScript | mteja wa moduli/seva/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; majaribio matano yalifaulu kwenye Node 26.14.0 | `tools/list` na `tools/call create_basket` yalifaulu |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 ilijengwa: hakuna maonyo/wala makosa; majaribio matano yalifaulu | `tools/list` na `tools/call create_basket` yalifaulu |

Amri ziko katika README ya kila lugha. Kiendeshi cha kawaida cha majaribio cha maktaba sanifu
hutekeleza utekelezaji halisi wa SDK na kurekodi trafiki halisi ya HTTP ya mteja wa SDK.
Huthibitisha ugunduzi, metadata katika kila ombi, vichwa vinavyolingana vya uelekezaji,
vichwa vya `complete`, vidokezo vya orodha ya zana vya TTL sifuri vya faragha, mpangilio thabiti wa zana,/matoleo
yasiyotumika (`-32022`), metadata inayokosekana (`-32602`), kutolingana kwa
kichwa kilichopewa jina (`-32020`), mwendelezo kati ya nakala, kukataa mmiliki asiye sahihi, funguo za hati zisizoruhusiwa,
nyongeza zisizorudiwa, na kukataa mipaka ya HTTP ya ndani.
Michakato mipya ya STDIO hujaribu kukataa toleo la ufunguzi kwa kujitegemea.

Ukaguzi ulibaini hitilafu ya lango la TypeScript iliyofichwa na urekebishaji wa vichwa wa kinasa majaribio.
Maombi ya vipande yaliyotumwa moja kwa moja yalizalisha HTTP 500 kabla ya
marekebisho. Sasa lango huondoa `Transfer-Encoding` kichwa kinachoingia
pamoja na `Content-Length` kabla ya kusambaza mwili wake uliowekwa kwenye bafa kwa kutumia `fetch`.
Jaribio la pamoja la nakala mbalimbali hutuma maombi halisi ya vipande ya uundaji na mwendelezo
moja kwa moja kupitia malango yote matatu, bila kinasa.

Urejeshaji wa pini halisi ya Python ulishindwa dhidi ya seva mbadala iliyosanidiwa kwa sababu inasimama
kwenye httpx2 2.16.2. Jaribio salama tena dhidi ya PyPI lilipata 2.17.0 lakini likashindwa katika mawasiliano ya TLS
na files.pythonhosted.org. Pini hazikushushwa na uthibitishaji wa TLS
haukuzimwa. CI yenye pini halisi ilifaulu baadaye, kama ilivyorekodiwa hapa chini. Kumbukumbu za kuzima za C za Inspector# zinajumuisha
kughairiwa kwa usajili wake otomatiki; amri hutoka kwa msimbo sifuri.
Hili si onyo la kuacha kutumia wala somo la usajili lililojaribiwa.

### Sampuli ya mizunguko mingi ya mawasiliano

Imeongezwa [03.18](../03-GettingStarted/18-multi-round-trip/README.md) katika lugha hizo hizo tatu
na pini zilezile za SDK/na za mazingira ya uendeshaji. Zana ya kusoma tu `preview_note` huomba
chaguo la mtindo lisilo nyeti. Python/na TypeScript huonyesha majaribio tena waziwazi;
C# hutumia kidhibiti cha ingizo cha SDK. Wateja wote husubiri uamuzi.

| Utekelezaji | Ulinzi wa hali na ushughulikiaji wa uwezo | Ushahidi wa uundaji/na uendeshaji | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, ufunguo nasibu, uunganishaji wa ombi la mpigaji/, muda wa TTL wa dakika kumi; lango wazi la uwezo wa fomu | Majaribio matano yalifaulu kwa kutumia `-W error`; httpx2 2.16.2 ya ndani inamaanisha uthibitishaji halisi wa 2.17.0 **HAJATHIBITISHWA** | Ugunduzi wa STDIO ya kisasa na `tools/list` yalifaulu |
| TypeScript | kodeki iliyosainiwa ya SDK, ufunguo nasibu, uunganishaji wa mbinu ya mpigaji/, mada ya zana iliyokaguliwa,/TTL; SDK hukagua kila ombi jipya la ingizo | Uundaji ulifaulu; majaribio matano yalifaulu | Ugunduzi wa STDIO ya kisasa na `tools/list` yalifaulu |
| C# | Ulinzi wa data wa muda mfupi wenye kikomo cha muda, uunganishaji wa mpigaji/na mbinu/na zana/kwa mada; ubaguzi wazi wa uwezo | Uundaji: hakuna maonyo/wala makosa; majaribio matano yalifaulu | Ugunduzi wa STDIO ya kisasa na `tools/list` yalifaulu |

Ujumuishaji wa majaribio unajumuisha `input_required` data ghafi na `complete` matokeo, ukosefu wa uwezo wa fomu wa/URL pekee,
ukaguzi upya wa uwezo wa kuomba tena, kukubali/kukataa/kughairi, mtindo usio sahihi, jibu linalokosekana, hali iliyobadilishwa, muda kuisha, mpigaji tofauti
mada, na/kurudia kwa usalama kwa onyesho la awali la kusoma tu. Wateja halisi wa SDK hujaribiwa kupitia
STDIO na HTTP, ikijumuisha kukataa
kughairi/ingizo lisilotambuliwa. Trafiki ya HTTP iliyorekodiwa/inathibitisha vitambulishi vipya vya majaribio tena, mwangwi halisi wa hali, hoja zisizobadilika,
uwezo wa fomu, metadata, na vichwa vya uelekezaji.
`inputResponses`Majaribio ya Inspector yanathibitisha ugunduzi pekee,
si **kukamilika kwa mwingiliano.** Python na C

hukataa ukosefu wa uwezo wa fomu katika kila mwito wa zana. TypeScript# hukagua ombi jipya la ingizo; matokeo kamili baada ya jibu lililokuwepo
hayahitaji ukaguzi mwingine wa uwezo wa ingizo. Hakuna lugha inayochukulia uadilifu wa hali kuwa
utekelezaji wa matumizi mara moja tu. Tokeni za TypeScript zimesainiwa, hazijasimbwa kwa usimbaji fiche. Funguo zote
ni za mchakato pekee; hakuna utambulisho wa uzalishaji, hifadhi ya kudumu ya nonce, huduma ya funguo iliyosambazwa,
wala mtoa huduma wa nje anayesemwa kuwa amejaribiwa.
Mapengo yaliyosalia na mipaka ya uthibitishaji

### Utekelezaji wa P1 na uwiano katika lugha kuu upo. Utekelezaji halisi wa vitegemezi vya Python

- bado umezuiwa na mazingira ya ndani, si pengo la SDK;
  CI ya Linux yenye pini halisi kwa sampuli zote mbili mpya za Python ilifaulu baadaye.
  CI ya Linux ya safu ya 2 ilisakinisha mcp 2.3.0 tofauti na kufaulu majaribio 47 ya pamoja
  endesha 47383895934
  ([jambo ambalo si ushahidi wa sampuli hizi mpya au httpx2 2.17.0.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  P2: usajili, Tasks, uenezaji wa OpenTelemetry,
- mazoezi ya kina ya JSON Schema, utenganishaji wa matokeo ya akiba, na lugha za ziada za
  uthibitishaji wa Apps/zimeahirishwa. Mifano iliyopo ya Apps ya TypeScript
  na CIMD za/C hazijarudiwa.
  Kikomo cha kiendelezi cha mteja wa kisasa cha Java 2.2 bado ni pengo la maelezo ya toleo lililothibitishwa tofauti;
  hakuna madai mapya yaliyokisiwa kuhusu SDK zisizotumika.
- Familia zote mbili zimesajiliwa katika mfumo uliopo wa CI wa sampuli. Mabadiliko ya
  kiendeshi cha pamoja huchagua sampuli zote sita; majaribio mahususi ya somo huchagua
  lahaja tatu zinazolingana za lugha. Majaribio ya kichaguzi yanafaulu majaribio 53.
- README zote nane mpya hupita markdownlint-cli2 0.24.2 huku MD013 ikiwa imezimwa
  kwa sababu hazina hii hailazimishi kikomo cha urefu wa mstari. Nyaraka za vitegemezi
  `node_modules` hazijajumuishwa.
- Malengo ya ndani ya Kiingereza na vipande vya vichwa hukaguliwa tofauti na
  URL za nje na tafsiri zilizozalishwa. Ukaguzi wa vyanzo vilivyowekwa ulipitia
  faili 185 za Kiingereza na viungo 1,748 vya ndani: hakuna malengo yanayokosekana wala vipande vibaya;
  viungo 1,087 vya nje havikufunguliwa. Upatikanaji wa HTTP wa nje na
  urekebishaji wa tafsiri zilizozalishwa **HAVIJATHIBITISHWA** hapa; kizuizi cha usafishaji wa safu ya 2
  bado kinatumika. Hakuna dai linalotolewa kuwa viungo vyote vya hazina havijavunjika.
- Ukaguzi unaorudiwa wa mifumo ya faili zinazofuatiliwa bado hupata maelezo ya kihistoria,
  majaribio hasi, maudhui yaliyopo ya ulinganifu, na tafsiri zilizozalishwa.
  Seva mpya hazitekelezi utendakazi ulioondolewa; madai ya kutokuwepo kwenye
  kiendeshi cha pamoja yamekusudiwa. Orodha ya kihistoria haijafutwa ili
  kutengeneza matokeo halisi yasiyo na ulinganifu wowote.

### Ufuatiliaji wa usalama

Uchunguzi wa masuala yaliyo wazi haukupata suala lolote la kawaida lililo wazi linaloripoti kasoro ya usalama.
Arifa za Dependabot 1599/1601 zinabainisha `python-dotenv==1.2.1` katika mteja wa modeli wa Python
na suluhu za uthibitishaji wenye upeo. Commit tofauti inapachika pini ya zote mbili kuwa 1.2.2,
toleo la kwanza lililosahihishwa kwa
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Majaribio sita mahususi ya mteja wa modeli na/uthibitishaji yalifaulu huku maonyo yakichukuliwa kama makosa.
Sampuli hizi hupakia faili za dotenv; matumizi ya API za uandishi upya zilizoathiriwa na ushauri
hayakupatikana, kwa hiyo haidaiwi kuwa sampuli zinaweza kushambuliwa.

Ukaguzi wa moja kwa moja wa GitHub unaonyesha 1599/1601 bado ziko wazi hadi marekebisho haya yafike kwenye tawi chaguomsingi
na zikaguliwe tena. Arifa 1602/1603 sasa zimerekebishwa baada ya uondoaji wa somo-14
kufika main; 1310 tayari imerekebishwa. Hakuna arifa zilizofungwa kwa mkono.

Urejeshaji wa mwisho wa npm pia ulionyesha ushauri mbili wa `cross-spawn` vitegemezi vya mpito katika
faili zote mbili mpya za kufunga za TypeScript: muhimu
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
na wa kiwango cha juu [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Zote zinaathiri 7.0.6 iliyotatuliwa na zimesahihishwa katika 7.1.0. Wateja wa sampuli
huanzisha vitekelezi vilivyorekebishwa badala ya kupokea amri kiholela; ugunduzi wa
tegemezi si dai kwamba sampuli imethibitishwa kutumiwa vibaya.

Kioo cha npm kilichosanidiwa hakina 7.1.0 na TLS ya moja kwa moja ya sajili ya npm ilishindwa.
Kwa kufuata desturi iliyopo ya somo-3.05, manifesti zote mbili mpya sasa zinaweka override
`cross-spawn` kwa kutumia hifadhi ya toleo la juu la 7.1.0 katika commit isiyobadilika
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Tagu ya toleo yenye maelezo ilikaguliwa
kupitia GitHub; tagu yake haijathibitishwa kwa GPG. npm ilizalisha maingizo ya lock na
thamani za uadilifu za SHA-512, na `npm ci` ikathibitisha hifadhi ya toleo. `npm ls cross-spawn`
inatoa ripoti ya 7.1.0 pekee katika kila sampuli. Miundo yote miwili na majaribio yote kumi ya TypeScript
yalifaulu tena. Pini za MCP SDK hazijabadilika.

Ukaguzi uliofuata wa `npm audit --json` ulishindwa kwa HTTP 429 katika seva mbadala ya ukaguzi
iliyosanidiwa. Ukaguzi rudufu wa sampuli ya pili haukufanywa baada ya kufikiwa kwa kikomo hicho.
Kwa hiyo, ukaguzi mpya kamili wa npm audit **HAUJATHIBITISHWA**, si
dai kwamba hakuna udhaifu; safu za ushauri mahususi na toleo la juu lililosahihishwa
zilithibitishwa kivyake kupitia GitHub.

### Ushahidi wa CI baada ya kufungua PR ya kipengele

[Endesha 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
ilikamilika kwa mafanikio katika marekebisho `271314b463f09e460101b68ab10130c1373491f5`,
kabla ya ufuatiliaji tofauti wa cross-spawn. Kazi zote sita za sampuli mpya zilifaulu.
Kazi ya Python isiyo na hali `145239511138` ilisakinisha `httpx2==2.17.0` na kufaulu
majaribio matano kwa sekunde 5.978; kazi ya MRTR `145239511018` ilisakinisha pini ileile halisi na
ikafaulu majaribio matano kwa sekunde 9.536. Hili linathibitisha utekelezaji wa pini halisi kwa vyanzo hivyo vya Python
visivyobadilishwa bila kuficha kizuizi cha kioo cha ndani.
Kazi ya pamoja ya Python `145239515462` ilisakinisha dotenv 1.2.2 na kufaulu majaribio 47.
Mabadiliko yaliyofuata ya TypeScript yaliyohusu vitegemezi pekee yalijengwa upya na kujaribiwa tena
ndani; uendeshaji huu wa awali wa CI si ushahidi wa faili zao za lock za mwisho.

### Vyanzo vya Kiingereza vya uzalishaji upya wa safu ya 3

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

Ripoti ya kazi na faili za usanidi wa msimbo na majaribio/usanidi/na faili za majaribio hazihitaji kutafsiriwa.
Safu ya uondoaji tayari imeunganishwa kupitia PR 1353; PR ya kipengele inalenga main
bila kufanya rebase au kujumuisha tena ufutaji huo.

## Kutenganisha PR na kuzalisha upya tafsiri

1. `chore(samples): migrate to MCP spec 2026-07-28`: orodha hii, zilizosalia
   uhamishaji, majaribio tegemezi/nyaraka, na ushahidi halisi wa uthibitishaji.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: uondoaji wa wigo ulioidhinishwa
   maelezo ya mbadala, viungo na usajili wa suite; orodhesha sababu.
3. `feat(samples): add MCP 2026-07-28 samples`: sampuli za P1 kwanza, commit moja kwa kila
   sampuli mpya, ulinganifu wa lugha unaoweza kuendeshwa, kisha P2 tu pale inapoungwa mkono na kuthibitishwa.

Kila PR lazima ijumuishe majedwali husika, mabadiliko halisi ya matoleo (pamoja na
"hakuna" ikiwa matoleo yaliyowekwa tayari yanafanana), ushahidi wa utekelezaji, mapengo ambayo hayajatatuliwa, na
faili halisi za Kiingereza zinazohitaji kuzalishiwa upya tafsiri.
PR za baadaye hutegemea safu iliyotangulia; usiunganishe maudhui mapya kabla ya
safu ya uondoaji kukaguliwa. Usiunganishe PR yoyote kiotomatiki.

Orodha halisi ya vyanzo vya Kiingereza ya Safu ya 1 iko chini ya
[Matokeo ya Safu ya 1](#english-files-needing-translation-regeneration); ya Safu ya 2
iko chini ya [Matokeo ya Safu ya 2](#english-sources-for-layer-2-regeneration).
Safu ya 3 lazima iongeze orodha yake yenyewe `git diff --name-only` . Lugha zinazolingana zilizozalishwa ni:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Huenda pia ikahitajika kuzalisha upya tafsiri za uhamishaji wa Kiingereza zilizotangulia picha hii ya sasa:
tafsiri 2,896 zinazolingana bado zina istilahi za itifaki. Idadi hiyo ni
alama ya orodha, si uthibitisho kwamba tafsiri hizo zote si sahihi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->