# Imbentaryo ng paglilipat ng MCP 2026-07-28

Tinutukoy ng araling ito ang [detalye ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Petsa ng imbentaryo:** 2026-12-04.
**Batayan:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Katayuan:** imbentaryo na may paglilipat sa layer 1, pag-aalis sa layer 2, at mga kinalabasan ng sample sa layer 3;
hindi ito sertipikasyon ng pagkumpleto sa buong repositoryo.
Ang mga kinalabasan sa Layer 1 (paglilipat) ay nakatala sa
[Mga kinalabasan sa Layer 1](#layer-1-outcomes-migration-pr). Nakatala ang mga aktuwal na pagbura
sa [talaan ng pag-aalis](#removal-ledger) at
[Mga kinalabasan sa Layer 2](#layer-2-outcomes-removal-pr). Nakatala ang mga bagong halimbawang maaaring patakbuhin at
ang mga natitirang kakulangan sa [Mga kinalabasan sa Layer 3](#layer-3-outcomes-feature-pr).

## Saklaw at pamamaraan

Bago baguhin ang anumang file sa repositoryo, inilista ang lahat ng 13,887 sinusubaybayang path.
Hinanap sa mga text file, kabilang ang bawat sinusubaybayang salin, ang mga hinihinging
pattern ng bersyon, lifecycle, Roots, Sampling, Logging, transport, Tasks, at progress.
Hiwalay na inimbentaryo ang mga dependency manifest nang hindi ibinatay sa mga tugma sa keyword.
Natuklasan sa imbentaryo ang 77 manifest, 160 English na aralin/sample README o module
Markdown entry, 156 English na file na tumutugma sa luma o bagong termino ng protocol, at
2,896 tumutugmang isinaling file sa 55 direktoryo ng wika.
Bilang ng file ang mga ito, hindi bilang ng mga sirang sample.

Kabilang sa mga paghahanap ang `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, mga session store,
malagkit na routing, `roots/list`, `list_roots`, `listRoots`, mga callback ng roots/pagbabago
mga notification, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, mga subscription sa resource, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, at progress mula client papunta sa server.
Kasama rin sa mga uri ng file ang mga notebook, script, manifest, at lockfile.

Karamihan sa mga sample ay nailipat na sa mga naunang pagbabago. Hindi
patunay ng lumang gawi ng wire ang salitang tumugma. Halimbawa, tinitiyak ng mga negatibong
test na wala ang inalis na header; may ordinaryong tool na pinangalanang `ping`ang araling Apps; at gumagamit ang Java
ng `initialize` para sa isang key generator. Wala sa mga ito ang protocol keep-alive.

## Mga makapangyarihang sanggunian at pagkakaiba sa kahilingan

Basahin bago uriin ang mga sample:

- [Panghuling changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registry ng mga deprecated na feature](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blog ng release candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Mga deprecation ng Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Umiiral na aralin sa paglilipat](../01-CoreConcepts/mcp-2026-07-28.md)
- [Panghuling tuntunin sa paglalagay ng bersyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Panghuling tuntunin ng MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Extension ng Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Pangkat ng hinihinging feature | Napatunayang katayuan at bunga sa implementasyon |
| --- | --- |
| Handshake, header ng protocol session, protocol keep-alive | Inalis sa modernong core; panatilihin ang mga negatibong test at sadyang dokumentasyon para sa compatibility, hindi ang aktibong inirerekomendang paggamit. |
| Mga kakayahan ng Roots, Sampling, Logging | Deprecated, hindi inalis; ang pinakamaagang posibleng pag-aalis ay sa rebisyon sa o pagkaraan ng 2027-07-28. Huwag isama ang mga ito sa mga bagong halimbawa. |
| Kapalit ng Sampling | Inirerekomenda ng normatibong registry ang direktang API ng provider. Binabago ng MRTR ang paghahatid ng payload ng Sampling na deprecated pa rin; hindi nito ginagawang aktibo at hindi na deprecated na feature ang Sampling. Mas piliin ang umiiral na mga halimbawa ng direktang provider. |
| Elicitation | Gamitin ang MRTR. Ang panghuling `inputRequests` halaga ay naglalaman ng `method` at `params`; huwag kopyahin ang lipas na `type`/`schema` anyo mula sa blog ng RC. |
| Kapalit ng Roots | Gumamit ng tahasang mga argumento ng tool, URI ng resource, o configuration ng server. Suporta ito para sa compatibility, hindi ang gustong bagong disenyo, kapag naka-embed ang kahilingan ng Roots. |
| Metadata ng kahilingan | Kailangan ang bersyon ng protocol at mga kakayahan ng client; SHOULD ang pagkakakilanlan ng client, hindi MUST. Ipadala ang pagkakakilanlan sa mga halimbawang ito. Hindi ito pagpapatunay ng pagkakakilanlan. |
| Discovery at pagruruta ng HTTP | Ipatupad ang discovery; itugma ang method at bersyon ng protocol sa mga header ng HTTP. `Mcp-Name` Para ito sa mga pinangalanang operasyon, hindi basta-basta sa bawat RPC. |
| Mga resulta at pahiwatig ng cache | Gumagamit ang mga karaniwang resulta ng core ng `complete`; gumagamit naman ang MRTR ng `input_required`. Nangangailangan ang mga nakumpletong resulta ng discovery na maaaring i-cache ng/list/at read ng `ttlMs` at `cacheScope`; hindi maaaring i-cache ang bawat resulta. |
| Tasks | Ipinapakilala ng extension ang `resultType: "task"`. Panatilihin ito sa halip na piliting gawing `complete`ang bawat tugon. Kunin gamit ang/i-update gamit ang/kanselahin gamit ang; hindi kapalit ang mga inalis na operasyon ng resulta ng list/. |
| Mga notification at streaming | Gumamit ng mga subscription para sa pagbabago sa tugon ng POST na pinili nang mag-opt in. Mula server papunta sa client ang progress at nakatali ito sa kahilingan. Walang hiwalay na GET o pagpapatuloy ng muling pag-play ng event/. |
| Mga log | Mas piliin ang pag-log ng wika sa stderr at OpenTelemetry. Gawi ito para sa compatibility na deprecated pa rin ang pag-log ng protocol sa bawat kahilingan, hindi bagong halimbawa ng observability. |
| Awtorisasyon at mga schema | Patunayan ang issuer kung naroroon bago kunin ang code; iugnay ang mga credential sa issuer; mas piliin ang CIMD/na paunang pagpaparehistro kaysa DCR. Gumamit ng aktuwal na suporta sa JSON Schema 2020-12, kabilang ang mga lokal na reference at may hangganang validation. |
| Audit ng literal na serong tugma | Hindi ito tugma sa mga isinaling tekstong dapat panatilihin, sa hinihinging makasaysayang ulat ng paglilipat/mga callout, negatibong test, at wastong naka-embed na payload para sa compatibility. Iulat ang mga hilaw na tugma at uriin ang bawat eksepsyon; huwag magtanggal ng kapaki-pakinabang na test o baguhin ang kasaysayan para lamang makagawa ng sero. |

Ang pahayag ng deprecated registry na walang feature na inalis *sa ilalim ng
patakaran sa lifecycle* ay hindi nagpapawalang-bisa sa mga breaking removal sa changelog.
Ang pinal na detalye, hindi ang makasaysayang blog ng release candidate, ang masusunod.

## Suporta ng SDK

Sinuri ang mga tala ng release sa halip na ipalagay ang suporta sa protocol batay sa major
na bersyon. Magkahiwalay ang pinakamababang bersyong may suporta at ang naka-pin na/target na sinusubukan ng repositoryo.
Panatilihin ang kasalukuyang mga target na hinihingi ng [AGENTS.md](../AGENTS.md), sa halip na
ibalik sa unang release na may suporta ang mga sample na nailipat na.
Hindi LEGACY ang sample dahil lamang nawawala ang lokal na compiler o package mirror.

| SDK | Unang matatag na suportang pinagtibay ng ebidensiya mula sa release | Umiiral na target ng repositoryo | Mga paalala |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Gamitin ang `MCPServer` at makabagong `Client`; suriin ang aktuwal na trapiko ng discovery. |
| TypeScript/Modular na SDK ng JavaScript | [core 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) at mga katugmang modular package | 2.4.0; Node adapter 2.1.2 | Ang lumang monolitikong/legacy adapter ay hindi ang target. May magkakahiwalay na bersyon ang mga package ng adapter. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Tiyakin ang discovery/ng negosasyon sa bawat kahilingan, hindi lamang ng mga pagtukoy sa package. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Gamitin ang `io.modelcontextprotocol.modern`. Tahasang sinasabi sa mga tala ng release na hindi pa sinusuportahan ang mga modernong extension ng client. |
| Spring AI | [Napatunayang release na may suporta: 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Tahasang `MODERN` ang nakasaad sa mga configuration ng server. Hindi hiwalay na naitatag ang pinakamaagang release na may suporta. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` pa lamang ay pumipili pa rin ng legacy lifecycle; gumamit ng tahasang discovery lifecycle. |
| Inspector | [Kasalukuyang stable na 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | May kasamang mga pag-aayos sa seguridad ang release. Huwag ipalit ang mas lumang default ng mirror. |

## Imbentaryo at mga pasya para sa mga sample

Ang mga path na may brace ay naglilista ng magkakapatid na folder, hindi ng mga karagdagang proyektong hindi nasuri.
`ok` ay nangangahulugang walang natukoy na aktibong ipinagbabawal na paggamit sa static na imbentaryo; hindi pa
beripikado ang pagpapatakbo **HINDI BERIPIKADO** hanggang maidokumento sa ibaba. Hindi nangangahulugan ang suportadong bersyon ng SDK na
naipapatupad ang bawat opsyonal na extension. Namamana ng mga pinagsasaluhang test manifest
ang SDK ng sample na nagmamay-ari sa mga ito; hindi SDK ng MCP server ang mga halimbawang cloud SDK lamang.

| file/folder | aralin | wika/SDK | mga ginamit na feature | katayuan (inalis/deprecated/ayos) | sinusuportahan ba ng SDK ang 2026-07-28? (Oo/Hindi + bersyon) | pasya (ILIPAT / ALISIN / LEGACY / PANATILIHIN) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Seguridad | Modular na SDK ng TypeScript | Modernong HTTP, CIMD, mga pagsusuri sa issuer, tahasang compatibility ng DCR | ayos | Oo, 2.4.0 | PANATILIHIN |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Unang server | C#, Spring AI, Python, Rust, TypeScript | Discovery, tools, stdio/HTTP, metadata | ayos | Oo, 2.4.0 / 2.1.0 kasama ang Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PANATILIHIN |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Makabagong discovery at mga tawag sa calculator | ayos | Oo, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PANATILIHIN |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Mga listahan ng client | C#, Java, Python, TypeScript | Saklaw ng mga suite ang mga modernong halimbawa ng client | ayos | Oo, naka-pin sa suite na nagmamay-ari rito | PANATILIHIN |
| `03-GettingStarted/02-client/client_example_rust.rs` | Naiwang listahan ng client | Rust | Luma `serve()` at walang umiiral na kapatid na path ng calculator | inalis | Oo, sinusuportahan ng rmcp 3.12.1 ang kapalit | ALISIN: nagawa na sa layer 2; kapareho ng napapatakbong solusyon sa Rust |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Client ng modelo | C#, Java, Python, Rust, TypeScript | Direktang integrasyon sa provider at pagpapadala sa tool | ayos | Oo, gumagamit ng kasalukuyang target ang mga manifest na nagmamay-ari rito | PANATILIHIN |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configuration ng host | Ilunsad ang lokal na calculator | ayos | Oo, mga modernong server ang tinutukoy; hiwalay ang suporta ng host | PANATILIHIN |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Makabagong lokal na transport | ayos | Oo, 2.4.0 / 2.3.0 | PANATILIHIN |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Kasalukuyang modular na server ngunit lipas na paglalarawan ng package | ayos | Oo, 2.4.0 | ILIPAT: itama ang label ng detalye at tiyakin ang executable. **Natapos sa layer 1:** `package.json` nagsasaad na ngayon ang paglalarawan ng 2026-07-28; napatunayan ang build, hilaw na stdio wire, at Inspector 2.17.0 (tingnan ang mga kinalabasan) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Progress na nakatali sa kahilingan at mga stateless na tawag | ayos | Oo, 2.4.0 / 2.3.0 | PANATILIHIN |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Modernong client, MODERN na server, progress | ayos | Oo, 2.2.0 / Spring AI 2.1.0 | PANATILIHIN |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Tahasang discovery, stateless na HTTP | ayos | Oo, 3.12.1 | PANATILIHIN |
| `03-GettingStarted/07-aitk/solution` | Takdang-aralin sa toolkit | Listahan ng Python | Tool ng square root ng calculator | ayos | Oo, tinutukoy ang solusyon sa Python 2.3.0 | PANATILIHIN |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Advanced na server | Python/TypeScript | Mga schema at handler ng tool na mababa ang antas | ayos | Oo, 2.3.0 / 2.4.0 | PANATILIHIN |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokal na bearer auth | Python/TypeScript | Pinoprotektahang modernong endpoint | ayos | Oo, 2.3.0 / 2.4.0 | PANATILIHIN |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT lab | Mga library ng JWT, walang MCP SDK | Mga pagsasanay sa pagpapatunay ng token | ayos | Oo, sa pamamagitan ng kalakip na mga modernong auth sample; walang nakahiwalay na dependency sa MCP | PANATILIHIN |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | May saklaw na pagpapatunay | Python/TypeScript | Mga JWT access token at makabagong tool | ayos | Oo, 2.3.0 / 2.4.0 | PANATILIHIN |
| `03-GettingStarted/14-sampling/code/python` | Mga kahilingan sa modelo na pag-aari ng client | Python | Pag-embed ng MRTR sa deprecated na Sampling, callback ng provider, paghahambing sa direktang LLM | deprecated | Oo, 2.3.0; hindi ito eksepsyon dahil sa hindi suportadong SDK | ALISIN: nagawa na sa layer 2; nakaugnay ang mga kapalit na direktang provider at elicitation |
| `03-GettingStarted/14-sampling/solution/python` | Pagtatalaga ng paglalarawan ng produkto | Python | Parehong deprecated na payload ng Sampling sa pamamagitan ng MRTR | deprecated | Y, 2.3.0 | ALISIN: nagawa na sa layer 2; napanatili ang mga kapaki-pakinabang na aral sa kapalit na tala |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Mga UI resource, naka-sandbox na host, mga tawag sa tool ng app | ok | Y, core 2.4.0; ext-apps 2.0.4 | PANATILIHIN; ibukod ang pangalan ng tool ng application sa inalis na core RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Launcher ng Apps | npm wrapper | Ilunsad ang child project | ok | Y sa pamamagitan ng manifest ng child | PANATILIHIN |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | Pagtuklas ng Toolbox laban sa panlabas na serbisyo | ok | Y, MCP 2.3.0; hindi na-verify ang live na serbisyo | PANATILIHIN |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Mga calculator | Lahat ng anim na pangunahing wika | Mga tool, pagtuklas, makabagong transport | ok | Y, kasalukuyang target na mga pin | PANATILIHIN |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Mga shared na pagsusuri | C#, Node, Python | Positibong makabagong asal at mga negatibong assertion para sa inalis na method | ok | Y, mga pin ng may-ari ng sample | ILIPAT lamang ang mga pagsusuring nakatali sa binagong/mga inalis na sample; panatilihin ang mga negatibong assertion |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktikal na deployment | C#/Aspire | Makabagong HTTP at mga default ng serbisyo | ok | Y, MCP 2.4.0; walang dependency sa MCP ang mga proyektong pang-imprastraktura | PANATILIHIN |
| `04-PracticalImplementation/samples/java/containerapp` | Kaligtasan ng content | Java/LangChain4j | Makabagong mga tawag sa tool at panlabas na provider ng kaligtasan | ok | Y, naka-configure ang makabagong client; kailangan ng kredensyal ang provider | PANATILIHIN |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Mga praktikal na server | JavaScript, TypeScript, Python | Makabagong mga tool/mga resource/mga prompt | ok | Y, 2.4.0 / 2.3.0 | PANATILIHIN |
| `04-PracticalImplementation/pagination` | Pagination | Python | May hangganang paglista at mga cursor | ok | Y, shared Python 2.3.0 suite | PANATILIHIN |
| `05-AdvancedTopics/samples` at root requirements | Shared na advanced na suite | Python | Mga tahasang handle, MRTR elicitation, progreso, direktang provider, queue transport | ok | Y, 2.3.0 | PANATILIHIN; hiwalay na dagdagan ang saklaw ng mga wika |
| `05-AdvancedTopics/mcp-root-contexts` | Tahasang konteksto | Shared na Python suite | Mga tahasang argumento/mga resource at awtorisadong handle, hindi kakayahang Roots | ok | Y, 2.3.0 | PANATILIHIN: isa na itong kapaki-pakinabang na kapalit |
| `05-AdvancedTopics/mcp-sampling` | Pagbuo sa pamamagitan ng direktang provider | Shared na Python suite | Provider Responses API, hindi protocol Sampling | ok | Y, 2.3.0 | PANATILIHIN: kapalit na inirerekomenda ng registry |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MAKABAGONG server na protektado | ok | Y, 2.2.0 / 2.1.0 | PANATILIHIN |
| `05-AdvancedTopics/web-search-mcp` | Paghahanap sa web | Shared na Python suite | Mga tool sa paghahanap at direktang tawag sa provider | ok | Y, 2.3.0 | PANATILIHIN |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrasyon ng agent | Python/notebook | Lokal na MCP bridge at hangganan ng cloud | ok | Y, shared na 2.3.0 pin; hindi na-verify ang live na serbisyo | PANATILIHIN |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Naka-host na agent | Provider/mga agent SDK | Pag-apruba sa panlabas na toolbox at paghahanap ng tool | ok | Walang direktang MCP server SDK; hindi na-verify ang panlabas na protocol | PANATILIHIN, tahasang panatilihin ang mga paalala tungkol sa bersyon ng serbisyo |
| `06-CommunityContributions/samples/python` | Kontribusyon sa CSV | Python | Makabagong mga tool at may hangganang CSV input | ok | Y, 2.3.0 | PANATILIHIN |
| `07-LessonsfromEarlyAdoption/samples/python` | Mga senaryo ng maagang paggamit | Python | Makabagong mga tool at mga test na nakahiwalay sa provider | ok | Y, 2.3.0 | PANATILIHIN |
| `08-BestPractices/samples/python` | Mga pinakamahuhusay na kasanayan | Python | Pagpapatunay ng tool, may hangganang asal, makabagong metadata | ok | Y, 2.3.0 | PANATILIHIN |
| `08-BestPractices/reliability-sidecars/python` | Reliability sidecar | Python, walang dependency sa MCP | Mga retry at idempotency sa antas ng application | ok | Walang wire SDK; magagamit katabi ng mga makabagong server | PANATILIHIN |
| `09-CaseStudy/docs-mcp/solution/python` | Pagkuha ng dokumentasyon | Python | Makabagong mga tool sa dokumentasyon at mga plano sa pag-aaral | ok | Y, 2.3.0 | PANATILIHIN |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentasyon ng editor | Konpigurasyon ng host | Panlabas na server sa VS Code | ok | Panlabas na host/hindi na-verify ang asal ng server | PANATILIHIN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` at root pyproject | Mga lab sa workflow | Python | Browser/panahon/Mga GitHub tool, pagtuklas, tahasang pag-apruba | ok | Y, 2.3.0 | PANATILIHIN |
| `11-MCPServerHandsOnLabs/solution` at requirements-test | Database/Mga RAG lab | Python | Makabagong mga tool, MRTR, deprecated na protocol logging call | deprecated | Y, 2.3.0 | ILIPAT ang paglalabas ng log sa stderr at i-update ang mga nakadependeng pagsusuri/docs. **Natapos sa layer 1:** `sales_summary` mga log sa stderr sa pamamagitan ng `logging`; wire test, limang README ng lab at `VALIDATION.md` na-update (tingnan ang mga resulta) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Tekstong panturo sa Ingles | Kurikulum | Dokumentasyon at mga inline na snippet | Mga kasalukuyang paliwanag at makasaysayang/sanggunian sa deprecation | ok | Ilapat sa mga snippet ang talahanayan ng SDK na may-ari | ILIPAT ang natitirang mga rekomendasyon/nabigasyon lamang; panatilihin ang mga tumpak na babala |
| `01-CoreConcepts/mcp-2026-07-28.md` | Ano ang nagbago | Makasaysayang paghahambing | Mga sinadyang halimbawang bago/at pagkatapos ng wire | ok | Hindi ito executable na legacy sample | PANATILIHIN; huwag kailanman tanggalin |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Makasaysayang ebidensiya | Dokumentasyon | Mga naunang rebisyon at naitalang limitasyon | ok | Hindi mga sample na maaaring patakbuhin | PANATILIHIN ang kasaysayan; idagdag ang mga kasalukuyang resulta |
| `translations/**`, `translated_images/**` | Nabuong kurikulum | Mga nabuong kopya | Mga lumang pagtukoy sa protocol, kabilang ang mga araling Ingles na naalis na | deprecated/mga inalis na sanggunian | Huwag maghinuha ng suporta ng SDK mula sa isinaling prose | PANATILIHIN nang hindi binabago; buuing muli mula sa mga apektadong source sa Ingles |

Walang nakumpirmang LEGACY sample na may hindi sinusuportahang SDK sa paunang imbentaryong ito.
Huwag magdagdag ng maling legacy banner sa isang SDK na may makabagong kakayahan dahil pumapalya ang pagpapatakbo
sa makinang ito. Sa talahanayan ng mga kakulangan dapat ilagay ang kawalan ng suporta sa feature.

## Talaan ng mga inalis

Inaalis ng Layer 2 ang mga sumusunod na file mula sa batayan ng layer 1. Ang mga path sa ibaba ay
mga makasaysayang tala, hindi mga link sa mga file na wala na. Hindi binago ang protektadong aralin na
“ano ang nagbago” at ang mga nabuong salin.

| Aktuwal na inalis o pinanatiling bahagi | Dahilan | Kapalit nito |
| --- | --- | --- |
| TANGGALIN `03-GettingStarted/02-client/client_example_rust.rs` | Legacy lifecycle; inuulit nito ang executable at makabagong Rust client at wala itong hiwalay na manifest/entry ng test; tumutukoy ito sa kapatid na server na wala naman | [Makabagong Rust solution](../03-GettingStarted/02-client/solution/rust/README.md); pinananatili ng aralin sa client ang link na iyon at nagdaragdag ng kapalit na tala |
| TANGGALIN `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Makabago ang MRTR transport ngunit deprecated pa rin ang Sampling; inuulit ng paghahambing sa direktang provider ang dati nang pagtuturo tungkol sa pagbuo | [Mga model client na direktang gumagamit ng provider](../03-GettingStarted/03-llm-client/README.md), [direktang pagbuo](../05-AdvancedTopics/mcp-sampling/README.md), at [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| TANGGALIN `03-GettingStarted/14-sampling/solution/README.md` at `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | inuulit ng pagtatalaga ng produkto ang parehong deprecated na kakayahan at nakadepende ito sa inalis na helper ng provider | [Tala ng kapalit sa aralin](../03-GettingStarted/14-sampling/README.md); walang dobleng pagtatalaga o sirang link sa sample sa hinaharap |
| ALISIN ang mga seksyon at snippet ng tutorial mula sa `03-GettingStarted/14-sampling/README.md` | Maling ipinakita ng lumang teksto na ginagawang kasalukuyan ng MRTR ang Sampling | Maikling kapalit na tala sa kasalukuyang ruta, na may direktang provider,/kasalukuyang elicitation at mga link sa normatibong deprecation/at changelog |
| TANGGALIN `03-GettingStarted/tests/python/test_sampling.py`; palitan lamang ang mga pagsusuri sa proteksiyong hindi nakadepende sa kakayahan | Catalog na partikular sa sample/wala nang may-ari na sample ang mga pagsusuri sa provider; magdudulot ng pag-urong sa saklaw ang pagtanggal sa walang-kaugnayang proteksiyon sa pagpapatuloy | [Elicitation fixture para lamang sa test](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Mga MRTR regression](../../../03-GettingStarted/tests/python/test_mrtr.py), at mga dati nang [test ng direktang provider](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` pinananatili ang pag-uugnay sa authenticated subject |
| Mga standalone na Roots/Mga pangalan ng folder ng aralin sa Sampling sa Module 05 | Hindi kandidato para sa pag-alis: itinuturo na ng content ang tahasang konteksto/mga direktang API | Panatilihin ang mga kasalukuyang kapalit at linawin ang mga tala sa deprecation |
| Pangalan ng tool ng application sa Apps na `ping` | hindi inalis na core RPC; karaniwan ay `tools/call` itinatakda ng application ang mga pangalan | Panatilihin ang functionality ng Apps; linawin o palitan lamang ang pangalan kung kailangan upang maiwasan ang kalituhan |

Kabuuang 15 file ang inalis: ang listing ng Rust, 13 file ng code/at dokumentasyon
para sa lesson 14, at ang Sampling test file. Nananatiling maikling tala ang ruta ng aralin.
Walang binagong bersyon ng SDK; hindi pagtaas ng bersyon ang pag-aalis sa dalawang lipas na manifest.

Inaayos ng mga papasok na pag-aayos sa nabigasyon ang root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, ang client at mga aralin sa advanced na server, Apps
nabigasyon, dokumentasyon para sa shared na Python test, at ang kasalukuyang `changelog.md`
entry. Makasaysayan lamang ang mga pagbanggit sa audit path ng changelog/bilang kasaysayan, hindi aktibong
mga link o tagubilin. `.github/samples.json` hindi na nirerehistro ang alinman sa
mga inalis na sample, hindi na inaasahan ng mga pagsusuri sa snippet ng dokumentasyon ang mga Python fence
sa kapalit na tala, at tinatanggihan ng mga regression sa pagpili ng CI ang mga retiradong root.

Patuloy na saklaw ang integridad, pag-expire, pag-uugnay sa/tumawag, at magkaparehong replay
sa pamamagitan ng tunay na SDK elicitation. Hindi ito bagong sample ng kakulangan, sistema ng pag-apruba sa produksyon, o kapalit ng layer 3 ang fixture para lamang sa test.
Hindi ito bagong sample ng kakulangan, sistema ng pag-apruba sa produksyon, o kapalit ng layer 3.

## Mapa ng kurikulum

Tumutukoy ang mga wika sa executable na source o ipinakitang mga snippet, hindi sa mga salin.
Karaniwang sumusuporta ang Module 03 sa Python, TypeScript, C#, Java, at Rust; isa ring pangunahing halimbawa ang calculator sa JavaScript. Ang Module 05 ay pangunahing gumagamit ng Python at Java
OAuth at Python
mga naka-host na agent sa/C# . Hindi nangangahulugang palya ang SDK ang mga pagkukulang sa wika sa ibaba.

| Module/aralin | Mga konsepto | Mga wika o anyo |
| --- | --- | --- |
| 00 Panimula; glosaryo | Mga host, client, server, terminolohiya | Konseptuwal |
| 01 Mga pangunahing konsepto; ano ang nagbago | Mga tool/mga resource/mga prompt, metadata, pagtuklas, makasaysayang diff | Python, JavaScript, C#, mga snippet sa Java; mga diagram ng paglipat |
| 02 Seguridad; mga kontrol sa seguridad; mga pahina ng pinakamahuhusay na kasanayan at mabilisang sanggunian | Mga hangganan ng awtorisasyon, prompt injection, tiwala, mga scope | Mga konsepto, TypeScript CIMD sample |
| 02 Azure Content Safety at gabay sa implementasyon | Hangganan ng kaligtasan ng provider | Mga konseptong nakaugnay sa mga praktikal na sample |
| 03.01 Unang server | Mga tool at transport | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Pagtuklas, paglista ng tool/pagtawag | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM client | Direktang integrasyon ng provider na pag-aari ng client | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konpigurasyon ng host | JSON at mga link sa executable na server |
| 03.05 Stdio | Transport ng lokal na proseso, wastong paggamit ng stderr | Python, TypeScript, C# |
| 03.06 HTTP streaming | Stateless na HTTP, progreso na nakasaklaw sa request | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/mga eksperimento sa model | Takdang-aralin sa Python at gabay para sa host |
| 03.08 Pagsubok | Mga wire assertion at mock ng provider | Mga shared na suite sa Python, Node, C#, Java, Rust |
| 03.09 Deployment | Stateless na deployment at awtorisasyon | Konseptuwal |
| 03.10 Advanced | Mga low-level na tool at pagpapatunay | Python, TypeScript |
| 03.11 Simpleng authentication | Bearer/Mga JWT access token, scope | Python, TypeScript |
| 03.12 Mga host | Konpigurasyong partikular sa host | JSON at gabay |
| 03.13 Inspector | Pagtuklas ng tool, pagpapatakbo, pag-debug | Mga command ng Inspector |
| 03.14 Tala ng kapalit sa Sampling | Mga pointer sa direktang provider at elicitation; inalis ang deprecated na tutorial sa layer 2 | Sanggunian lamang; walang executable na Sampling demo |
| 03.15 Apps | UI resource, mga tool, naka-sandbox na host | TypeScript lamang |
| 03.16 Foundry Toolbox | Mga tool ng panlabas na toolbox | Python; kailangan ang cloud |
| 03.17 Stateless na core | Pagtuklas, metadata, tahasang handle, mga round-robin listener, pribadong cache hint | Python, TypeScript, C# |
| 03.18 Input na maraming round trip | Elicitation, mga pasya ng user, protektadong state, mga retry ID, mga limitasyon sa replay | Python, TypeScript, C# |
| 03 Mga calculator | Mga implementasyon ng tool, error, makabagong wire check | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktikal na implementasyon; pagination | Mga tool/mga resource/mga prompt, kaligtasan ng content, deployment, paging | Python, TypeScript, JavaScript, C#, Java; paging sa Python |
| 05.01 Integrasyon | Mga hangganan ng provider | Shared na Python |
| 05.02 Multimodal | Naka-type na larawan/audio/text content | Shared na Python |
| 05.03 OAuth | Makabagong MCP na protektado ng OAuth | Java/Spring AI |
| 05.04 Tahasang konteksto | Mga pinapahintulutang argumento, mga URI ng resource, mga nag-e-expire na handle | Shared na Python |
| 05.05 Routing | Routing ng application; gabay sa header | Shared na Python; walang executable na header gateway |
| 05.06 Direktang pagbuo | Direktang provider API, mga budget, paghawak sa pagkabigo | Shared na Python |
| 05.07 Pag-scale | Mga replica at estado ng application | Konseptuwal; walang maisasagawang halimbawa ng round-robin |
| 05.08 Seguridad | Pagpapahintulot sa bawat operasyon | Mga link at gabay sa Python |
| 05.09 Paghahanap sa web | Mga tool na sinusuportahan ng provider | Python |
| 05.10 Real-time na streaming | May hangganang pag-usad/pagkansela | Ibinabahaging Python; walang maisasagawang halimbawa ng subscription |
| 05.11 Real-time na paghahanap | Mga query na may kamalayan sa konteksto | Ibinabahaging Python |
| 05.12 Entra | Pagkakakilanlan at pagpapahintulot | Gabay; hangganan ng cloud |
| 05.13 Integrasyon ng Foundry agent | MCP bridge at paghihiwalay ng provider | Python/notebook |
| 05.14 Inhinyeriya ng konteksto | Mga badyet sa konteksto at pagkuha ng impormasyon | Ibinabahaging Python |
| 05.15 Pasadyang transport | Queue na nasa proseso na nagdadala ng aktuwal na mga mensahe ng MCP | Python |
| 05.16 Mga feature ng protocol | Pagtuklas, elicitation ng MRTR, pag-usad, mga pahiwatig sa cache | Ibinabahaging Python |
| 05.17 Mga adversarial agent | Mga ibinahaging tool, magkasalungat na papel sa pangangatwiran | Ibinabahaging Python |
| 05.18 Naka-host na agent | Pagtuklas ng toolbox, mga pag-apruba, paghahanap ng tool | Python, C#; kailangan ng cloud |
| 06 Komunidad | Disenyo ng kontribusyon at mga CSV tool na may hangganan | Python |
| 07 Maagang paggamit; mga server ng Microsoft | Mga pagtitimbang ng senaryo at mga hangganan ng host/ng serbisyo | Mga senaryo sa Python at gabay na konseptuwal |
| 08 Pinakamahuhusay na kagawian; mga sidecar para sa pagiging maaasahan | Pagpapatunay, mga retry, idempotency, pagkansela | Python |
| 09 Talaan ng mga case study | Mga pattern sa production at mga paalala | Konseptuwal |
| 09 Azure DevOps/YouTube | Panlabas na automation at pag-apruba sa pagsulat | Konseptuwal/panlabas |
| 09 API Management | Gateway mula API tungo sa tool | Panlabas/gabay sa cloud |
| 09 Docs MCP, mga senaryo 1–3 | Pagkuha ng impormasyon, mga plano sa pag-aaral, integrasyon sa editor | Python at configuration ng host |
| 09 Publora | Malayuang paglalathala at pagpapahintulot | Gabay sa panlabas na serbisyo |
| 09 Mga travel agent | Orkestrasyon ng agent | Gabay sa panlabas na sample |
| 10 Lab 1 | Mga modelo at host | Configuration ng toolkit |
| 10 Lab 2 | Mga tool ng browser at client ng modelo | Python |
| 10 Lab 3 | Weather server at Inspector | Python |
| 10 Lab 4 | Pinahintulutang GitHub/Automation sa VS Code | Python |
| 11.00 Panimula | Integrasyon sa database | Ibinahaging retail solution sa Python |
| 11.01 Arkitektura | Repository/mga hangganan ng provider | Ibinahaging retail solution sa Python |
| 11.02 Seguridad | Pagpapahintulot sa tindahan at multi-tenancy | Ibinahaging retail solution sa Python |
| 11.03 Pagse-set up | Mga dependency at lokal na serbisyo | Python, SQL, mga container |
| 11.04 Database | Schema, seguridad sa row, mga vector | SQL |
| 11.05 MCP server | Makabagong lifecycle at MRTR | Python |
| 11.06 Mga tool | Mga retail query na may hangganan | Python |
| 11.07 Paghahanap na semantiko | Hangganan ng embedding at pagkuha ng impormasyon | Python, PostgreSQL/pgvector |
| 11.08 Pagsubok | Integrasyon ng protocol at database | Python |
| 11.09 VS Code | Configuration ng lokal na host | JSON |
| 11.10 Pag-deploy | Protektadong malayuang hangganan | Gabay; stdio ang lokal na sample |
| 11.11 Pagsubaybay | Mga log at sukatan ng application | Python; kailangang ilipat ang pag-log ng protocol |
| 11.12 Pinakamahuhusay na kagawian | Pagpapahintulot, paghawak ng pagkabigo, mga operasyon | Ibinahaging solution sa Python |
| 12 Mga tool; 12.01 Copilot app | Pagse-set up ng host at pag-apruba sa tool | Configuration at gabay |

## Pagsusuri ng mga kakulangan

Ang P1 ay tungkol sa kawastuhan ng pangunahing server-client at pagpapalit sa inalis na pagtuturo./at pagpapalit sa inalis na pagtuturo.
Ang P2 ay mga opsyonal na extension, lalim ng pagpapatakbo, at dagdag na pagkakapantay-pantay ng mga wika.
Ang P3 ay pandagdag na pagtuturo. Hindi mga link ang mga iminungkahing landas hangga't hindi pa umiiral ang mga ito.
Walang nahanap sa paghahanap sa buong source ng repository ng tahasang maisasagawang `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, o JSON Schema `2020-12` ehersisyo.
Hindi katumbas ng araling nagsasagawa ng feature ang di-tuwirang suporta ng SDK.

| konsepto | kasalukuyang saklaw? (saan) | kakulangan | iminungkahing sample | target na module | mga wika | prayoridad (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Mga stateless na kahilingan at tahasang mga handle | [03.17](../03-GettingStarted/17-stateless-core/README.md), idinagdag sa layer 3 | Nalutas para sa tatlong wika; hindi saklaw ang distributed persistence | Ibinahaging application store, tahasang basket handle, dalawang listener, walang affinity | 03 | Python, TypeScript, C# | P1 |
| Pagtuklas at pagpili ng bersyon | [03.17](../03-GettingStarted/17-stateless-core/README.md), idinagdag sa layer 3 | Nalutas para sa tatlong wika; napatunayan sa CI ang eksaktong mga pin ng Python | Tunay na pagtuklas sa STDIO, mga error sa hindi suportadong pambungad na bersyon, pagbawi sa HTTP, mga SDK client na moderno lamang | 03 | Python, TypeScript, C# | P1 |
| Elicitation ng MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), idinagdag sa layer 3 | Nalutas para sa tatlong wika; napatunayan sa CI ang eksaktong mga pin ng Python | Hindi sensitibong input ng user, pagtanggap/pagtanggi/pagkansela, protektadong estado, eksaktong echo at mga bagong ID | 03 | Python, TypeScript, C# | P1 |
| Pagpapalit sa Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), idinagdag sa layer 3 | Nalutas para sa tatlong wika | Mga key ng dokumentong nasa allowlist bilang mga karaniwang argumento; walang arbitraryong path o kakayahan ng Roots | 03 | Python, TypeScript, C# | P1 |
| Pagpapalit sa Sampling | Mga direktang provider client sa 03.03; pagbuo sa 05.06; [tala tungkol sa pagpapalit](../03-GettingStarted/14-sampling/README.md) | Nalutas sa pamamagitan ng muling paggamit at mga bagong link sa konteksto ng input ng user/ng konteksto | Walang dobleng sample ng payload ng Sampling; hindi muling ginagawang hindi deprecated ng MRTR ang Sampling | 03 at 05 | Mga kasalukuyang client sa Python, TypeScript, C#, Java, Rust | P1 |
| Mga subscription sa pagbabago | Prosa sa mga aralin sa protocol/at streaming | Walang maisasagawang opt-in stream, pagkilala sa pagtanggap, pag-tag ng notification, paglilinis sa pagkakadiskonekta | `mcp-subscriptions` | 05 | Python, TypeScript, C# pagkatapos mapatunayan ang source | P2 |
| Extension ng Tasks | Prosa sa mga aralin tungkol sa mga pangunahing konsepto at paglipat | Walang maisasagawang durable task/pagkuha/pag-update/lifecycle ng pagkansela | `mcp-tasks` na may tahasang negosasyon sa extension at mga terminal error | 05 | Python, TypeScript, C# pagkatapos mapatunayan ang source; nakumpirma ang kakulangan ng extension sa modern client ng Java 2.2 | P2 |
| MCP Apps | Maisasagawang TypeScript server/host sa 03.15 | Python/C# pagkakapantay-pantay at matrix ng host | Palawakin ang kasalukuyang aralin, huwag gumawa ng isa pang kopyang TypeScript | 03.15 | Python, C# kung mapatotohanan lamang ang mga API ng extension SDK | P2 |
| Saklaw ng cache at mga routing header | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway at mga pagsusuri sa wire | Pagkakapare-pareho ng header/saklaw na ang mga pribadong pahiwatig na zero-TTL; ipinagpapaliban pa ang paghihiwalay ng cache-hit | Walang implementasyon ng cache o pahayag na nasubukan ang muling paggamit ng cache | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry at stderr | Mga logger na stderr at prosa tungkol sa pagsubaybay | Walang ehersisyo sa pagpapasa ng trace context; naglalabas pa rin ng deprecated na mga log ng protocol ang retail | `mcp-observability`, tahasan `_meta` konteksto kasama ang pagkuha ng stderr | 05 | Python, TypeScript, C# pagkatapos mapatunayan ang source | P2 |
| Pagpapatibay ng pagpapahintulot | TypeScript CIMD sample at mga pagsusuri sa issuer | Dagdag na pagkakapantay-pantay ng mga wika; hindi maaaring ipagpalagay na nasubukan ang panlabas na serbisyo ng pagpapatotoo | Palawakin ang kasalukuyang aralin sa pagpapatotoo sa halip na ulitin ito | 02 | Python, C# pagkatapos mapatunayan ang suporta ng auth SDK | P2 |
| Buong JSON Schema 2020-12 | Mga ordinaryong nabuong schema | Walang nakatuong `$defs`/`$ref`/pagpapakita ng komposisyon at output na hindi object | `mcp-json-schema` na may lokal lamang na resolusyon ng sanggunian at mga hangganan sa pagpapatunay | 05 | Python, TypeScript, C# pagkatapos mapatunayan ang source | P2 |
| Bago/pagkatapos ng paglipat | Protektadong aralin sa 01 tungkol sa mga pagbabago | Walang maisasagawang paghahambing ng diff bago at pagkatapos | Magdagdag ng nilagyang paliwanag na diff sa kasalukuyang aralin pagkatapos mapatunayan ang mga halimbawang pamalit | 01 | Python muna; huwag ibalik ang mga lumang rekomendasyon | P3 |

## Plano ng beripikasyon at ebidensiya

**Nakumpleto ang imbentaryo:** buong pag-scan sa mga sinusubaybayang file, mga manifest ng SDK, mapa ng mga paksa sa English,
paghahambing sa opisyal na espesipikasyon, at mga pagsusuri sa suporta ayon sa tala ng release.
**Ebidensiya ng pagsasagawa ng layer 1:** naitala sa
[Mga resulta ng layer 1](#layer-1-outcomes-migration-pr). Hindi muling pinatakbo ang mga sample na hindi binago ng layer 1,
at hindi bagong ebidensiya ang mga dating pahayag tungkol sa pagsusuri ng repositoryo
.

Sa paunang pagtuklas sa kapaligiran, isang Python launcher lang mula sa Windows Store ang nakita; walang
Node/npm/Java/Maven/mga command ng Rust sa PATH, at may .NET launcher na walang naka-install na
SDK. Hindi nagsimula ang pagtatangkang mag-imbentaryo sa Python ng Python process
at itinigil ito; ginamit sa nakumpletong imbentaryo ang PowerShell/ng .NET.
Subukan ang hiwalay na paglalaan ng tool pagkatapos makaranas ng tiyak na pagkabigo dahil sa nawawalang tool, nang hindi
binabago ang mga setting ng makina para sa lahat. Huwag sisihin ang hindi magagamit na runtime sa isang
sandbox o maling tawaging LEGACY ang sample.

Para sa bawat binago o/bagong sample, itala ang: eksaktong SDK/runtime, build/command ng test,
exit code, mga error sa bersyon ng/protocol, metadata ng kahilingan, `resultType`, mga pahiwatig sa cache,
mga inilalantad nitong feature, at resulta sa Inspector 2.17.0. Ituring na pagkabigo ang mga babala ng deprecation.
Para sa raw HTTP, patunayan ang mga kinakailangang header at kawalan ng estado ng protocol session.
Mga hangganan lang ng provider ang i-mock sa mga test; hiwalay na iulat ang mga pagsusuri sa aktuwal na provider.
Linisin ang bawat prosesong sinimulan para sa beripikasyon.

Patakbuhin ang pagpapatunay ng mga lokal na target ng link at fragment sa English at mga salin,
at ihiwalay ang mga dati nang pagkabigo sa salin sa mga regression. Hindi maaaring ayusin nang mano-mano ang mga file ng
salin. Hiwalay na pagsusuri sa network ang pagkakaroon ng panlabas na link; hindi tagasuri ng link ang grep sa Markdown na syntax lang ang sinusuri.
Ang grep ng Markdown para lang sa syntax ay hindi tagasuri ng link.
Huwag sabihing walang sirang link habang may kategoryang hindi pa nasusuri o nabibigo.

## Mga resulta ng layer 1 (PR ng paglipat)

Petsa: 2026-12-04. Sangay `leestott-migrate-samples-mcp-2026-07-28`.

### Mga pagbabagong ginawa

| Path | Pagbabago | Dahilan |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` mga log `sales_summary row_count=<n>` sa pamamagitan ng Python `logging` (stderr) sa halip na `ctx.session.send_log_message` | Deprecated na ang kakayahang Logging ng protocol noong 2026-07-28; naglabas ng 4 na babala ang helper ng SDK sa baseline run `MCPDeprecationWarning` (4 na babala sa baseline run) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Mga tawag `logging.basicConfig(level=logging.INFO)` sa entry point ng test server | Gawing nakikita ang linya ng stderr sa wire test |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` Kinukuha ng fixture ang stderr; `test_wire_mrtr_and_stderr_logging` pinatutunayan na walang `notifications/message` kahit na may `io.modelcontextprotocol/logLevel: info`, pinatutunayan ang linya ng stderr, at pinatutunayan na walang ipinapadalang log notification ang retry | Pinapalitan ang pahayag na dumarating ang notification ng log ng protocol |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Sinasabi na ngayon ng teksto ng aralin na sa stderr inilalagay ang mga log ng operator at hindi inilalabas ang mga notification ng log ng protocol; `08-Testing` nagpapakita ng `-W error` command ng pytest | Panatilihing pare-pareho ang mga araling English at ang code |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Mga na-update na row at isang subseksiyong “muling pagpapatunay noong 2026-12-04” | Itala ang pagkakaiba at ebidensiya |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` nakasaad na 2026-07-28 (ay 2025-11-25) | Lipas na label; ginagamit na ng code ang `serveStdio` kasama ang `legacy: "reject"` |
| `changelog.md` | Bagong entry na “Disyembre 4, 2026” | Pamantayan ng repositoryo para sa mahahalagang pagbabago |

### Mga pag-upgrade ng bersyon ng SDK

Wala. Tumutugma na ang bawat manifest sa mga target na pin ng AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 na may Node adapter 2.1.2, C# 2.4.0 sa net10.0, Java SDK
2.2.0 na may Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Hiwalay na iniulat ang mga minimum na suportadong bersyon sa talahanayan ng SDK sa itaas at walang ibinaba ang bersyon.
Hiwalay na iniulat ang mga minimum na suportadong bersyon sa talahanayan ng SDK sa itaas at walang ibinaba ang bersyon.

### Napatunayan ang mga entry point (static na pagsusuri, walang kailangang baguhin)

| Bahagi | Ebidensiya | Resulta |
| --- | --- | --- |
| TypeScript/Mga JavaScript client | `versionNegotiation` naka-pin sa 2026-07-28 | Moderno; walang pagbabago |
| TypeScript/Mga JavaScript stdio server | `serveStdio(..., { legacy: "reject" })` | Moderno; walang pagbabago |
| TypeScript/Mga JavaScript HTTP server | `createMcpHandler` transport sa bawat kahilingan | Moderno; walang pagbabago |
| C# | Itinatakda ng bawat client ang `McpClientOptions { ProtocolVersion = "2026-07-28" }`; gumagamit ang mga HTTP server ng `WithHttpTransport(o => o.Stateless = true)` | Moderno; walang pagbabago |
| Java | Ang bawat import ay `io.modelcontextprotocol.modern.*`; pinipili ng mga Spring AI server ang `MODERN` | Moderno; walang pagbabago |
| Mga Rust stdio server (`01-first-server/solution/rust`, `samples/rust`) | Tinatawag nila ang `.serve(stdio())` ngunit pinapalitan ang `supported_protocol_versions()` ng `[V_2026_07_28]` lamang. Sa rmcp 3.12.1 `serve_server_with_ct_inner` sumasagot `server/discover`, tinatanggap ang unang kahilingan na may kumpletong inline `_meta`, at tinatanggihan ang `initialize` dahil `negotiate_protocol_version` walang nakikitang bersyon na may handshake. Para sa panig ng client ang babala sa imbentaryo tungkol sa `serve()` ay para sa panig ng client. | Moderno batay sa pagbasa ng source; **HINDI NAPATUNAYAN sa pamamagitan ng pagsasagawa** (walang naitalagang Rust toolchain; walang binagong Rust file) |
| Python `docs_client.py` | Ang default ay `PROTOCOL_VERSION` na may aktuwal na `send_discover`; `--legacy-server` kusang-loob itong pinapagana para sa tahasang external endpoint, nagpapakita ng paunawa sa stderr, at tinatanggihan para sa naka-bundle na demo | Sadyang compatibility option; walang pagbabago |
| Python `ClientSession(*streams)` sa `05-AdvancedTopics/samples/queue_transport.py` | Pinatakbo gamit ang `python -W error`: nakatuklas ang discovery ng 2026-07-28, `tools/list` at `tools/call` nagtagumpay, exit 0 | Moderno; walang pagbabago |
| Naiwang `client_example_rust.rs`, mga folder ng sampling sa lesson-14 | Hindi ginalaw | Bahagi ng layer ng pag-aalis |

### Ebidensiya ng validation

Inilaan ang mga host runtime sa isang nakahiwalay na session folder; walang nakabahaging
environment ang binago. Python 3.13.17 (opisyal na NuGet package), Node 26.14.0
(Na-verify ang SHA-256 laban sa opisyal na `SHASUMS256.txt`) at npm 11.21.3.

| Pagsusuri | Command (mula sa tinukoy na direktoryo) | Resulta |
| --- | --- | --- |
| Baseline ng Labs bago ang pag-aayos | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` sa `11-MCPServerHandsOnLabs/solution` | 39 pumasa, 1 nilaktawan, 4 `MCPDeprecationWarning` mula sa `server.py:99` |
| Nasasala ng filter ang lumang code | Kaparehong command gamit ang lumang `server.py` ibinalik | 4 nabigo |
| Labs pagkatapos ng pag-aayos | Kaparehong command | 39 pumasa, 1 nilaktawan, walang babala (huling pagtakbo: 2026-12-04 16:42 UTC) |
| Pag-install at pag-compile ng Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Walang sirang requirement; exit 0 |
| TypeScript stdio build | `npm ci` pagkatapos ay `npm run build` sa `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio wire | Raw JSON-RPC sa stdio | `server/discover` nagbabalik `resultType: "complete"` kasama ang `supportedVersions: ["2026-07-28"]`; `tools/list` at `tools/call` nagtagumpay; `ping` at `initialize` nagbabalik ng -32601; purong JSON-RPC ang stdout |
| TypeScript stdio Inspector | CLI ng Inspector 2.17.0, `--protocol-era modern`, `tools/list` at `tools/call` | Nagtagumpay |
| Halimbawa ng Queue transport | `python -W error queue_transport.py` sa `05-AdvancedTopics/samples` | Exit 0 |
| Markdown lint | `markdownlint-cli2` sa 7 binagong Markdown file, inihambing sa base | 351 ang mga finding bago at pagkatapos; walang bagong finding (lahat ay dati nang umiiral, pangunahin ang MD013/MD022/MD032 sa mga lumang `changelog.md` entry) |
| Mga lokal na link at fragment | Script sa 7 binagong Markdown file | 80 lokal na link ang sinuri, 0 nawawala, 0 maling fragment |

### MGA HINDI NA-VERIFY na item at mga hadlang

- **Mga database test ng Labs.** Nilaktawan ang isang test dahil `TEST_DATABASE_URL` ay hindi nakatakda. Walang live na PostgreSQL/o pgvector na magagamit.
- **Lokal na `httpx2` pin.** `requirements-test.txt` nagse-set ng 2.17.0; ang tanging naaabot na index ay (isang lumang Microsoft package proxy) na hanggang 2.16.2 lamang at `files.pythonhosted.org` nabibigo sa TLS handshake mula sa host na ito. Gumamit ang lokal na labs suite ng 2.16.2. Walang ginamit na TLS-bypass flag o global na install. **Iniulat ng coordinator ang upstream CI update:** [Linux labs job ng layer 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) nag-install ng eksaktong `mcp==2.3.0` at `httpx2==2.17.0`; `python -m pytest -q` nagbalik ng `39 passed, 1 skipped in 3.00s` sa `2026-12-04T16:51:34.6614726Z`. Nalulutas nito ang pagpapatakbo ng labs nang offline gamit ang eksaktong pin sa CI, hindi ang limitasyon ng lokal na mirror.
- **Inspector para sa labs server.** Hindi muling pinatakbo para sa pagbabagong ito; nasa `VALIDATION.md`ang naunang naitalang pagtakbo. Sinusubok ng stdio wire test ang kaparehong gawi.
- **Inspector web mode.** Ginagamit ng Inspector 2.17.0 bilang default ang legacy protocol era, kaya tinatanggihan ang mga ad-hoc na CLI run laban sa mga server na modernong protocol lamang ang sinusuportahan maliban kung `--protocol-era modern` ang ipinasa. Hindi binago ang mga umiiral na `npm run inspector` script at README; pinipili ng mga user ang modernong era sa UI. Itinala lamang bilang obserbasyon.
- **Pag-pin ng TypeScript stdio version.** `serveStdio` ikinakandado ang koneksyon sa version ng unang request. Kapag hindi wasto ang `protocolVersion` bilang unang request, nagbabalik ito ng -32022, pero hindi tinatanggihan ang ibang version pagkatapos ng wastong unang request. Tugma ito sa tala ng migration ng TypeScript SDK 2.4.0 at hindi depekto sa halimbawa.
- **Hindi isinagawa sa layer 1:** mga sample ng Java, C# at Rust (walang JDK/na Maven, .NET SDK, o Rust toolchain na inilaan, at wala sa code na iyon ang binago), pati ang mga sample suite na hindi ginalaw ng layer 1. Huwag ituring ang mga ito bilang kakulangan sa suporta o katayuang LEGACY.
- **Baseline ng mga link sa repository (iniulat ng coordinator).** Sinuri ang 8,375 sinusubaybayang Markdown file at 36,470 kandidato ng lokal na target, at sinala ang 56 na maling positibo mula sa inline code. Mga nawawalang lokal na target: English 0, mga nabuong salin 2,413 (halimbawa `translations/ar/01-CoreConcepts/README.md:71` sa `./mcp-2026-07-28-release-candidate.md`, at `translations/ar/02-Security/README.md:492` sa `./mcp-security-best-practices-2025.md`). Nauna pa ang mga ito sa gawaing ito at hindi maaaring baguhin nang mano-mano. Hindi sinuri ang mga external HTTP link (54,630 na paglitaw) at 973 link na may fragment, kaya hindi sinasabing “walang sirang link” sa buong repository.

### Mga inuri na pagbubukod sa grep

Sadyang hindi gumawa ng literal na grep na walang tumutugmang resulta. Ang mga natitirang pagtama sa labas ng
pinoprotektahang lesson ng migration ay:

- Mga negatibong assertion na wala ang `Mcp-Session-Id` : `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, at ang mga test ng Java at Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, na nag-aassert na tinatanggihan ang `ping` at `logging/setLevel` .
- Makasaysayan o nagpapaliwanag na `2025-11-25` teksto sa `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` at `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` at `03-GettingStarted/tests/python/test_sampling.py` ay naroon sa layer 1; kapwa inalis sa layer 2.
- Lahat ng `translations/` content, na muling ginagawa sa halip na ine-edit.

### Mga English file na kailangang muling buuin ang salin

Markdown lamang ang isinasalin. `translations/` ay hindi binago.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Mga pagbabagong hindi Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) at ang ulat na ito tungkol sa gawain ay hindi kailangang buuing muli.

## Mga kinalabasan ng Layer 2 (PR ng pag-aalis)

Petsa: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` sa
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Ang [talaan ng mga inalis](#removal-ledger) ay nagtatala ng bawat aktuwal na pagbura at ng kapalit nito
. Walang pag-upgrade ng SDK, bagong sample sa kurikulum, o manu-manong pag-edit ng salin.

### Ebidensiya ng validation para sa mga inalis

Lokal na runtime: nakahiwalay na CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, at httpx2 **2.16.2**.
Ang bersyon ng provider ay diagnostic na pamalit, hindi ang
OpenAI 3.61.0 pin ng repository; tingnan ang limitasyon sa ibaba. Walang manifest na ibinaba ang bersyon.
Pinapatakbo ng Node 26.14.0 nang direkta ang naka-cache na launcher ng Inspector 2.17.0, na may
`MCP_CATALOG_PATH` nakalaan sa mga artifact ng session sa halip na sa home folder ng user.
Pinapatakbo ang lahat ng command sa ibaba mula sa root ng repository maliban kung iba ang nakasaad.

| Pagsusuri | Command o ebidensiya | Resulta |
| --- | --- | --- |
| Pagpapatuloy na nakatuon sa target/mga regression sa auth | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 pumasa sa loob ng 4.20s; walang babala |
| Umiiral na Python suite ng Module 03 | Kaparehong mga flag ng babala na may `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 pumasa sa loob ng 39.72s; totoong SDK stdio/HTTP, naka-mock ang hangganan ng direct-provider, walang babala |
| Pagkolekta, mga dependency, syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 ang nakolekta; walang sirang requirement; exit 0 |
| Pagpili ng suite at registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 pumasa; napili ang 30 na ugat ng executable suite; walang ugat ng inalis na sample |
| Umiiral na kasalukuyang kapalit ng MRTR | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0; `Protocol: 2026-07-28 complete`, pitong tool, resource/mga resulta ng prompt, `beginner brief about weather`, tatlong obserbasyon |
| Inspector, fixture na para lamang sa test | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ulitin gamit ang `--method tools/call --tool-name list_records` | Naglilista ng `record` at `list_records`; nagbabalik ng walang lamang listahan, `isError: false`; exit 0 |
| Inspector, umiiral na MRTR server | Kaparehong `tools/list` command na may `05-AdvancedTopics/samples/advanced_server.py` | Pitong kasalukuyang tool; exit 0. Sinubukan ng mga test ng SDK client ang interactive elicitation/, hindi ng CLI call na ito |
| Lahat ng lokal na link at anchor sa English | Read-only `md_link_audit.py --english` mula sa layer 1 session, na may JSON report sa session na ito | 177 English Markdown file, 1,696 lokal na link, 0 nawawalang target, 0 maling fragment; hindi kinuha ang 1,061 external link |
| Mga lokal na target sa buong repository | Inline/reference PowerShell audit ng coordinator, matapos i-stage ang mga pagbura | 8,372 Markdown file, 36,370 kandidato ng lokal na destinasyon, 0 nawawala sa English; 2,468 nawawala sa mga nabuong salin |
| Mga pinoprotektahang file at pagbura | `git diff --cached --exit-code` para sa mga salin, isinaling larawan, lesson na “ano ang nagbago,” at dalawang kapalit na lesson ng Module 05; pagsusuri kung umiiral sa filesystem ang lahat ng binurang path | Hindi binagong pinoprotektahang content; wala na ang mga binurang target |

Napanatili ang saklaw: mga pansamantalang `input_required` at nakumpletong resulta, discovery,
mga pahiwatig ng cache, mga error sa hindi suportadong bersyon, kawalan ng kakayahan para sa elicitation,
binagong/nag-expire na state, binagong argumento, maling paggamit muli ng tool, na-authenticate na
pagkakatali ng subject, tinanggap na/tinanggihan/nakanselang input, at magkaparehong replay.
Gumagamit na ngayon ng mga bagong JSON-RPC ID ang mga raw authorization retry. Nananatili ang mga umiiral na negatibong
wire assertion para sa mga inalis na header/at method.

### Mga natitirang limitasyon sa mga pag-aalis

- **Hindi malinis ang Markdown lint.** Ang default na `markdownlint-cli2` sa sampung
  binagong Markdown file ay nag-uulat ng 757 finding kumpara sa 747 sa baseline ng layer 1
  . MD013 lamang (haba ng linya na 80 kolum) ang lumilitaw sa mga idinagdag na linya, pangunahin sa
  mga kinakailangang talahanayan ng imbentaryo/ng ebidensiya; walang bagong paglabag sa tuntunin maliban sa haba.
  Humihiling ang repository ng makatwirang haba, hindi mahigpit na limitasyon. Hindi muling inayos ang umiiral na
  pag-format bilang bahagi ng layer ng pag-aalis na ito.
- **Eksaktong lokal na hanay ng dependency: HINDI NA-VERIFY.** Ang naka-configure na package proxy
  ay OpenAI hanggang 3.60.0 lamang, kaya nabibigo ang pag-install ng hindi binagong
  `openai==3.61.0` requirement. Nabibigo ang direktang PyPI sa TLS handshake papunta sa
  `files.pythonhosted.org`. Gumagamit ang 47-test na pagtakbo ng diagnostic na OpenAI 3.60.0;
  hindi nito pinatutunayan ang eksaktong pin ng provider. Walang ginamit na hindi ligtas na TLS override, pagbabago sa setting ng nakabahaging makina,
  o pagbabago sa pin ng repository.
- **Kailangang muling buuin ang mga nabuong salin.** Ang 2,468 nawawalang lokal na
  target ay binubuo ng 2,413 target mula sa baseline at **55 bagong lumang link**:
  `translations/<language>/03-GettingStarted/02-client/README.md` na nagli-link pa rin
  sa `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  . Nakaturo na ngayon ang English client source sa maisasagawang solusyon. Muling buuin ang
  lahat ng 55 katumbas sa halip na mano-manong i-edit o panatilihin ang huwad na code shim.
- **Saklaw ng mga link.** Hindi kinukuha ng regex audit sa buong repository ang 54,491
  kandidato ng external link o bine-verify ang 981 kandidatong may fragment.
  Bine-verify ng hiwalay na English audit ang mga lokal na Markdown fragment, hindi ang lahat ng
  isinaling anchor o ang buong na-render na site. Nagkakaiba ang bilang ng kandidato sa
  paunang audit dahil mas maagang sinasala ang mga maling positibo mula sa inline code.
  Ito ay walang sirang lokal na reference sa English, hindi kawalan ng sirang link sa buong repository.
- **Mga runtime ng sample na hindi binago.** Hindi lokal na pinatakbo ang Rust, Java, at C;# walang kaukulang SDK na naka-install
  at hindi binago ang kanilang source.
  Nananatiling HINDI NA-VERIFY ang mga live na tawag sa provider at cloud authorization **HINDI NA-VERIFY** kung walang
  mga credential. Para lamang sa test ang bagong fixture, hindi ito bagong lesson na maaaring i-deploy.
- **Hindi sinasadyang hindi inaangkin ang literal na zero-grep.** Mga inalis na salita para sa feature
  ay nananatili sa mga negatibong pagsubok, makasaysayang tala, mga paliwanag sa paghinto ng suporta,
  sa protektadong araling what's-changed, mga hindi nababagong salin, at pangalan ng tool
  ng Apps. Inalis ang mga aktibong implementasyon ng Sampling sa aralin 14; hindi itinago ang mga pangalan
  para lamang makagawa ng zero count.

### Mga English source para sa muling pagbuo ng layer 2

Muling buuin ang mga binagong English source na ito sa mga nabuong wika sa
ibaba; huwag mano-manong baguhin ang mga isinaling file:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Itugma o alisin sa pamamagitan ng workflow ng pagsasalin ang mga lipas nang nabuong katumbas ng mga tinanggal na source
sa pamamagitan ng workflow ng pagsasalin:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Hindi kailangang isalin muli ang ulat na ito at ang hindi-Markdown na fixture/configuration/at mga test file
Maaaring manatiling lipas ang mga kasalukuyang nabuong link
hanggang tumakbo ang workflow na iyon; hindi ipinapanggap sa PR na ito na naayos na ang mga ito.

### Kahilingan sa paglilinis ng pagsasalin: naharang

Hiniling sa follow-up na tanggalin ang mga lipas na salin. Sa pagsusuri sa mga sinusubaybayang path
natuklasan ang **165 talagang naulilang isinaling file**: bawat isa sa tatlong tinanggal na English path ng README
sa itaas ay may katumbas sa lahat ng 55 nabuong wika.
May English source na ngayon ang 55 isinaling root README ng aralin 14 (na
kapalit na tala), gayundin ang 55 aralin ng client na may mga lipas na Rust
link. Kailangang buuing muli ang 110 file na ito, hindi tanggalin nang buo.

Wala sa branch na ito ang dokumentadong workflow ng Co-op Translator:
`.github/workflows/` naglalaman lamang ng `samples-ci.yml`. Wala rin sa kasalukuyang
listahan ng workflow ng repository ang workflow sa paglilinis ng pagsasalin. Dahil dito,/hindi
naisagawa ang awtomatikong paglilinis. Walang ginawang mano-manong pagbabago sa mga nabuong file o
pansamantalang solusyon gamit ang script ng pagtanggal. Kailangang ibalik ng mga maintainer ng repository
ang inaprubahang proseso ng pagsasalin upang maitugma ang 165 naulilang file at
mabuo muli ang mga apektadong source; hindi inaangkin ng PR na ito na nangyari na iyon.

## Mga kinalabasan ng layer 3 (feature PR)

Petsa: 2026-12-04. Ginagamit ng mga bagong sample ang mga kasalukuyang target pin ng repository sa halip
na mag-downgrade sa mga minimum na bersyon noong unang suportado. Walang binagong nabuong salin.

### Stateless na pangunahing sample

Idinagdag ang [03.17](../03-GettingStarted/17-stateless-core/README.md) server at SDK client gamit ang Python,
TypeScript, at C.# Dalawang magkakahiwalay na HTTP listener ang
gumagamit ng iisang bounded na in-process store; ipinapasa naman ng ikatlong listener ang mga kahilingan nang round-robin.
Pinatutunayan nito ang mga handle sa pagitan ng listener, hindi ang matibay na imbakan sa magkakahiwalay na proseso.
Loopback lamang ang lahat ng listener. Hindi tunay na
authentication ang mga pampublikong kredensyal para sa pagtuturo, at hindi kailanman `clientInfo` ibinibigay ng ang may-ari.

| Implementasyon | Mga bagong pin | Build/ebidensiya sa pagpapatakbo | Inspector 2.17.0, makabagong STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Naipasa ang limang pagsubok sa Python 3.13.17 gamit ang `-W error`; 2.16.2 ang lokal na httpx2, kaya **HINDI NAPATUNAYAN** | `tools/list` ang eksaktong-pin na HTTP validation `tools/call create_basket` at naipasa sa parehong diagnostic na kapaligiran |
| TypeScript | modular na client/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; naipasa ang limang pagsubok sa Node 26.14.0 | `tools/list` at `tools/call create_basket` naipasa |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 build: walang babala/o error; naipasa ang limang pagsubok | `tools/list` at `tools/call create_basket` naipasa |

Nasa README ng bawat wika ang mga command. Isinasagawa ng karaniwang test driver na gumagamit ng standard library
ang mga aktuwal na implementasyon ng SDK at itinatala ang aktuwal na HTTP
traffic ng SDK client. Sinusuri nito ang pagtuklas, metadata sa bawat kahilingan, pagtutugma ng mga routing
header, `complete`, pribadong/pahiwatig sa listahan ng tool na zero-TTL, matatag na pagkakasunod-sunod ng mga tool,
hindi sinusuportahang bersyon (`-32022`), nawawalang metadata (`-32602`), hindi pagtutugma ng pinangalanang header
hindi pagtutugma (`-32020`), pagtanggi sa maling may-ari, hindi pinapayagang
mga document key, mga idempotent na pagdaragdag, at pagtanggi sa lokal na hangganan ng HTTP.
Hiwalay na sinusubok ng mga bagong STDIO process ang pagtanggi sa hindi sinusuportahang pambungad na bersyon.

Natukoy sa pagsusuri ang isang bug sa TypeScript gateway na natakpan ng normalization ng header ng test recorder.
Nagresulta sa HTTP 500 ang mga direktang chunked na kahilingan bago ang pag-aayos. Inaalis na ngayon ng gateway ang papasok na
header `Transfer-Encoding` kasama ng
bago ipasa ang naka-buffer nitong body gamit ang `Content-Length` . `fetch`.
Nagpapadala ang pinagsasaluhang cross-replica test ng mga aktuwal na chunked na kahilingan sa paggawa at pagpapatuloy
nang direkta sa tatlong gateway, nang hindi ginagamit ang recorder.

Nabigo ang pag-restore ng eksaktong pin ng Python laban sa naka-configure na proxy dahil huminto ito
sa httpx2 2.16.2. Nakakita ang isang ligtas na muling pagsubok sa PyPI ng 2.17.0 ngunit nabigo ang TLS
handshake papunta sa files.pythonhosted.org. Hindi ibinaba ang mga pin at hindi rin
in-off ang beripikasyon ng TLS. Naipasa kalaunan ang eksaktong-pin na CI, gaya ng nakatala sa ibaba. Kasama sa mga shutdown log ng Inspector na C# ang mga tala
ng pagkansela sa awtomatikong subscription nito; zero ang exit code ng mga command.
Hindi ito babala ng paghinto ng suporta o aralin sa subscriptions na sinubukan.

### Sample na may maraming round trip

Idinagdag ang [03.18](../03-GettingStarted/18-multi-round-trip/README.md) sa parehong tatlong
wika gamit ang parehong mga SDK/runtime pin. Ang read-only na `preview_note` tool
ay humihiling ng hindi sensitibong pagpili ng estilo. Hayagang inuulit ng Python/at TypeScript ang mga kahilingan;
samantalang# ginagamit ng C ang input handler ng SDK. Naghihintay ang lahat ng client ng desisyon.

| Implementasyon | Proteksiyon ng estado at paghawak ng capability | Build/ebidensiya sa pagpapatakbo | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, random na key, binding ng tumatawag/sa kahilingan, TTL na sampung minuto; tahasang gate para sa form-capability | Naipasa ang limang pagsubok gamit ang `-W error`; dahil 2.16.2 ang lokal na httpx2, **HINDI NAPATUNAYAN** | ang eksaktong validation para sa 2.17.0 `tools/list` at naipasa |
| TypeScript | signed codec ng SDK, random na key, binding ng tumatawag/sa method, sinusuring tool/topic, TTL; sinusuri ng SDK ang bawat bagong input request | Naipasa ang build; naipasa ang limang pagsubok | at `tools/list` naipasa ang modernong pagtuklas sa STDIO |
| C# | Pansamantala at may limitasyon sa oras na proteksiyon ng datos, binding ng tumatawag/sa method/at tool/topic; tahasang exception para sa capability | Build: walang babala/o error; naipasa ang limang pagsubok | at `tools/list` naipasa ang modernong pagtuklas sa STDIO |

Kasama sa coverage ang mga raw `input_required` at `complete` resulta, nawawalang/URL-only na
form capability, muling pagsusuri ng capability sa pag-prompt, pagtanggap/pagtanggi/pagkansela, di-wastong
estilo, nawawalang sagot, binagong estado, pag-expire, ibang tumatawag/topic, at
ligtas na muling pag-play ng read-only na preview. Sinusubukan ang aktuwal na mga SDK client sa
STDIO at HTTP, kasama ang pagtanggi/pagkansela/at hindi nakilalang input. Pinatutunayan ng naitalang HTTP
traffic ang mga bagong retry ID, eksaktong pag-echo ng estado, hindi binagong mga argumento,
`inputResponses`mga form capability, metadata, at mga routing header.
Pagtuklas lamang ang ipinapakita ng mga Inspector run, **hindi ang** interaktibong pagkumpleto.

Tinatanggihan ng Python at C# ang nawawalang form capability sa bawat tawag sa tool. Sinusuri ng TypeScript
ang bagong input request; hindi na kailangan ng isa pang pagsusuri sa input capability ang kumpletong resulta pagkatapos ng naunang sagot
. Walang wikang itinuturing na single-use enforcement ang integridad ng estado. Nilalagdaan ang mga token ng TypeScript, hindi ine-encrypt. Lokal sa proseso ang lahat ng key; walang sinasabing nasubukang production identity, matibay na nonce store, distributed
key service, o panlabas na provider.
lahat ng key
ay lokal sa proseso; walang production identity, matibay na nonce store, distributed key service, o panlabas na provider na sinasabing nasubukan.

### Mga natitirang kakulangan at hangganan ng validation

- Nasa lugar ang P1 implementation at pagkakapare-pareho sa pangunahing wika. Nananatiling hadlang sa lokal na kapaligiran ang pagpapatakbo ng eksaktong
  dependency ng Python, hindi kakulangan sa SDK;
  naipasa kalaunan ng eksaktong-pin na Linux CI ang dalawang bagong Python sample.
  Hiwalay na nag-install ang Linux CI ng layer 2 ng mcp 2.3.0 at naipasa nito ang 47 pinagsasaluhang pagsubok
  ([na pinatakbo ng 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  hindi ito ebidensiya para sa mga bagong sample na ito o sa httpx2 2.17.0.
- Hindi pa kasama ang P2 subscriptions, Tasks, pagpapasa ng OpenTelemetry, mga advanced na pagsubok sa JSON Schema,
  paghihiwalay ng cache-hit, at karagdagang pagkakapantay ng wika para sa authentication ng Apps/ay ipinagpaliban.
  Hindi inulit ang mga kasalukuyang TypeScript Apps/at C CIMD example.
  Nananatiling hiwalay na natukoy na kakulangan sa release note ang limitasyon sa modernong client extension ng Java 2.2;
  walang hininuha na bagong pahayag tungkol sa hindi suportadong SDK.
- Nakatala ang dalawang pamilya sa kasalukuyang mekanismo ng sample CI. Pinipili ng mga pagbabago sa pinagsasaluhang
  driver ang lahat ng anim na sample; pinipili ng mga test na partikular sa aralin ang
  kaukulang tatlong variant ng wika. Naipasa ng selector suite ang 53 pagsubok.
- Naipasa ng lahat ng walong bagong README ang markdownlint-cli2 0.24.2 nang naka-disable ang MD013
  dahil walang ipinapataw na mahigpit na limitasyon sa haba ng linya ang repository na ito. Hindi kasama ang dokumentasyon ng mga dependency.
  `node_modules` hindi kasama.
- Hiwalay na sinusuri ang mga lokal na target sa English at mga fragment ng heading mula sa
  mga panlabas na URL at nabuong salin. Sinuri ng audit ng mga naka-stage na source
  ang 185 English file at 1,748 lokal na link: walang nawawalang target at walang maling
  fragment; hindi kinuha ang 1,087 panlabas na link. Hindi pa napatunayan ang availability ng panlabas na HTTP at
  ang pagkukumpuni sa mga nabuong salin **HINDI NAPATUNAYAN** dito; nananatili ang hadlang sa paglilinis ng layer 2
  . Walang inaangking zero-broken-link sa buong repository.
- Nakikita pa rin sa paulit-ulit na audit ng pattern ng mga sinusubaybayang file ang mga makasaysayang paliwanag,
  negatibong pagsubok, kasalukuyang nilalaman para sa compatibility, at mga nabuong salin.
  Hindi ipinapatupad ng mga bagong server ang mga inalis na operasyon; sinadya ang mga assertion ng kawalan sa
  pinagsasaluhang driver. Hindi binubura ang makasaysayang talaan upang
  gumawa ng literal na zero-match na resulta.

### Follow-up sa seguridad

Walang natukoy sa pag-uuri ng mga bukas na isyu na karaniwang bukas na isyung nag-uulat ng depekto sa seguridad.
Tinutukoy ng mga alerto ng Dependabot na 1599/at 1601 ang `python-dotenv==1.2.1` sa Python
model-client at mga solusyon sa scoped-auth. Sa hiwalay na commit, naka-pin ang dalawa sa 1.2.2,
ang unang patched release para sa
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Naipasa ang anim na nakatuong pagsubok sa model-client/at auth nang itinuturing na error ang mga babala.
Naglo-load ang mga sample ng dotenv file; hindi nakita ang paggamit sa mga apektadong rewrite API ng advisory,
kaya hindi inaangkin na maaaring pagsamantalahan ang mga sample.

Iniulat ng mga live na pagsusuri sa GitHub na bukas pa ang 1599/at 1601 hanggang makarating ang pag-aayos na ito sa default
branch at muling ma-scan. Naayos na ngayon ang mga alertong 1602/at 1603 matapos makarating sa main ang
pag-aalis sa aralin 14; naayos na rin ang 1310. Walang alertong mano-manong isinara.

Nakita rin sa huling npm restore ang dalawang transitive na `cross-spawn` advisory sa
dalawang bagong TypeScript lockfile: kritikal na
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
at mataas na [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Parehong naaapektuhan ang resolved na 7.0.6 at inaayos ito sa 7.1.0. Naglulunsad ang mga sample client
ng mga executable na nakapirmi sa halip na tumanggap ng arbitraryong command;
hindi nangangahulugan ang natuklasang dependency na napatunayang maaaring samantalahin ang sample.

Wala sa naka-configure na npm mirror ang 7.1.0 at nabigo ang direktang TLS sa npm registry.
Alinsunod sa umiiral na kombensiyon ng aralin 3.05, ino-override na ngayon ng dalawang bagong manifest
`cross-spawn` ang dependency gamit ang upstream release archive na 7.1.0 sa hindi nababagong commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Sinuri ang naka-annotate na release tag
sa pamamagitan ng GitHub; hindi beripikado sa GPG ang tag nito. Binuo ng npm ang mga lock entry at
mga SHA-512 integrity value, at `npm ci` naberipika ang archive. `npm ls cross-spawn`
7.1.0 lamang ang iniulat sa bawat sample. Muling naipasa ang parehong build at lahat ng sampung pagsubok sa TypeScript.
Hindi binago ang mga pin ng MCP SDK.

Nabigo ang kasunod na `npm audit --json` dahil sa HTTP 429 sa naka-configure na audit
proxy. Hindi na sinubukan ang duplicate na audit ng ikalawang sample matapos maabot ang rate
limit. Samakatuwid, HINDI NAPATUNAYAN ang isang bagong buong npm audit **HINDI NAPATUNAYAN**, at hindi ito
pahayag na walang kahinaan; hiwalay na bineripika sa GitHub ang dalawang partikular na saklaw ng advisory at ang patched na upstream na bersyon
.

### Ebidensiya ng CI matapos buksan ang feature PR

[Run 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
matagumpay na natapos sa revision `271314b463f09e460101b68ab10130c1373491f5`,
bago ang hiwalay na follow-up sa cross-spawn. Naipasa ng lahat ng anim na bagong sample job ang mga pagsubok.
Ang stateless na Python job `145239511138` ay nag-install ng `httpx2==2.17.0` at naipasa ang
limang pagsubok sa loob ng 5.978s; nag-install ang MRTR job `145239511018` ng parehong eksaktong pin at
naipasa ang limang pagsubok sa loob ng 9.536s. Nilulutas nito ang pagpapatakbo ng eksaktong pin para sa mga
hindi binagong Python source na iyon nang hindi itinatago ang limitasyon ng lokal na mirror.
Ang pinagsasaluhang Python job `145239515462` ay nag-install ng dotenv 1.2.2 at naipasa ang 47 pagsubok.
Muling binuo at sinubukan nang lokal ang kasunod na mga pagbabago sa TypeScript na dependency lamang;
hindi ebidensiya para sa mga huling lockfile nito ang naunang CI run na ito.

### Mga English source para sa muling pagbuo ng layer 3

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

Ang gumaganang ulat at code/configuration/na mga test file ay hindi kailangang isalin.
Nai-merge na ang removal layer sa pamamagitan ng PR 1353; ang feature PR ay nakatuon sa main
nang walang rebase o muling pagsama sa mga tinanggal na iyon.

## Paghihiwalay ng mga PR at muling pagbuo ng mga salin

1. `chore(samples): migrate to MCP spec 2026-07-28`: ang imbentaryong ito, mga natitirang
   migration, mga kaugnay na test/dokumentasyon, at aktuwal na ebidensiya ng pagpapatunay.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: mga pagtanggal na saklaw na naaprubahan
   mga tala ng pagpapalit, link, at pagpaparehistro ng suite; isa-isahin ang mga dahilan.
3. `feat(samples): add MCP 2026-07-28 samples`: mga sample ng P1 muna, isang commit sa bawat
   bagong sample, pagkakapantay-pantay ng mga wikang maaaring patakbuhin, saka lamang ang P2 kung sinusuportahan at napatunayan.

Dapat isama sa bawat PR ang mga kaugnay nitong talahanayan, ang aktuwal na pagbabago sa bersyon (kabilang ang
“wala” kung tugma na ang mga naka-pin na bersyon), ebidensiya ng pagpapatupad, mga hindi pa nalulutas na puwang, at ang
eksaktong mga English file na kailangang muling gawan ng mga salin.
Nakadepende ang mga susunod na PR sa naunang layer; huwag magdagdag ng bagong nilalaman hangga't hindi
nasusuri ang removal layer. Huwag awtomatikong i-merge ang anumang PR.

Nasa ilalim ng
[Mga kinalabasan ng Layer 1](#english-files-needing-translation-regeneration)ang aktuwal na listahan ng mga English source ng Layer 1; nasa ilalim ng
ang listahan ng [Mga kinalabasan ng Layer 2](#english-sources-for-layer-2-regeneration).
Dapat idagdag ng Layer 3 ang sarili nitong `git diff --name-only` listahan. Ang mga katugmang nabuong
wika ay: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Maaaring kailanganin ding muling buuin ang mga salin para sa mga English migration na nauna sa snapshot na ito:
May 2,896 katugmang salin pa ring naglalaman ng terminolohiya ng protocol. Ang bilang na iyon ay
palatandaan lamang sa imbentaryo, hindi patunay na mali ang lahat ng saling iyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->