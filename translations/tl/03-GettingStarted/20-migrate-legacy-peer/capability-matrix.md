# Matriz ng kakayahan: ano ang napapatunayan ng bawat wika

Itinatarget ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ipinapakita ng pahinang ito kung aling `2026-07-28` gawi ng MCP ang napapatunayan ng kursong ito sa bawat
wika, at kung paano. Isa sa mga sumusunod ang bawat cell:

- **Nasubukan**: sinusubok ng isang test sa sample CI ang gawi at pumapalya ito sa
  tamang dahilan. Nakasaad sa cell ang pangalan ng test.
- **Inaasahang hindi suportado**: hindi iniaalok ng naka-pin na SDK ang feature. Isa itong
  kilalang limitasyon, hindi kabiguan.
- **Hindi ginawa**: walang sample ang kurso para sa pares na ito. Nakasaad sa cell ang
  dahilan.
- **HINDI NAPATUNAYAN**: may sample o snippet, pero walang test sa repositoryong ito na
  nagpapatakbo sa gawi. Nakasaad sa cell ang dahilan.

Sanggunian lamang ang kolum ng Go. Walang track para sa Go ang kurso, kaya walang cell ng Go ang
sinusuri. Tingnan ang mga tala ng [sanggunian para sa Go at Ruby](cards/reference-go-ruby.md).

Huling sinuri noong 2026-12-05 batay sa mga naka-pin sa [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 na may Node adapter 2.1.2, C# 2.4.1, Java
2.2.0, at Rust `rmcp` 3.12.1. Pumasa ang lahat ng cell na “Nasubukan” sa lokal na sample CI
na isinagawa noong 2026-12-04 at 2026-12-05.

> [!IMPORTANT]
> Hindi ginagarantiyahan ng matrikong ito ang bawat cell. Walang suporta sa Tasks ang modern API ng Java 2.2.0,
> hindi nagpapatunay ng wire revision ang dalawang hosted Foundry endpoint, at walang Go module ang
> kurso. I-baseline muli ang pahinang ito batay lamang sa isang stable na
> rebisyon ng MCP na may tag.

## Pangunahing protocol

| Gawi | Python | TypeScript | C# | Java | Rust | Go (sanggunian) |
| --- | --- | --- | --- | --- | --- | --- |
| Siyam-na-hakbang na wire transcript na pinagsasaluhan: pagtuklas, `_meta`, `-32022`, `tools/list` bilang unang modernong kahilingan, opsyonal ang identity | Nasubukan: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) laban sa `solution/python` | Nasubukan: `npm test` tumatakbo `test_transcript.py` laban sa `solution/typescript` | Nasubukan: `test_transcript.py` laban sa `solution/dotnet` | Nasubukan: `test_transcript.py` laban sa `solution/java` | Nasubukan: `test_transcript.py` laban sa `solution/rust` | Sanggunian lamang |
| Mga stateless handle na nakatali sa tumatawag sa iba't ibang replica (M1) | Nasubukan: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Nasubukan: parehong script sa pamamagitan ng `npm test` | Nasubukan: parehong script laban sa `solution/dotnet` | Nasubukan: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Nasubukan: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Sanggunian lamang |
| Pagsusuri ng bersyon sa bawat kahilingan sa stdio (M2) | Nasubukan: `17 test_protocol.py` | Nasubukan, na may may-label na solusyong pansamantala: SDK 2.4.0 `serveStdio` unang kahilingan lamang ang sinusuri. Tingnan ang [card ng TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Nasubukan: `17 test_protocol.py` | Nasubukan: `17 test_protocol.py` | Nasubukan: `17 test_protocol.py` | Sanggunian lamang |
| Naka-pin sa rebisyon ang SDK client (`ProtocolVersion`, null na structured output, may anotasyong nilalaman) | Nasubukan: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Nasubukan: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Nasubukan: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | HINDI NAPATUNAYAN: ipinapakita ng Java card ang modernong client, pero server at URL client lamang ang may mga test | Nasubukan: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Sanggunian lamang |
| Fallback para sa lumang peer, pananggalang sa tahimik na pagbaba ng bersyon, hindi suportado kumpara sa pumalya (aralin 3.20) | Nasubukan: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 test kasama ang mga pagsusuri sa malayuang ebidensiyang may petsa | Nasubukan: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` kaso, kabilang ang error sa pahintulot na hindi kailanman nagdudulot ng pagbaba ng bersyon at maling `structuredContent` | Nasubukan: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 pagsusuri; nagfa-fallback ang SDK kapag may error sa pagsubok sa stdio, `-32010` kaya tinatanggihan ito ng lab wrapper | Nasubukan: [`solution/java`](solution/java/README.md), 19 JUnit test sa modern API ng SDK 2.2.0; walang awtomatikong fallback, kaya tahasang kailangang piliin ang pagbaba ng bersyon at malakas na nag-uulat ng error ang mahigpit na client | Nasubukan: [`solution/rust`](solution/rust/README.md), 13 `cargo test` kaso; `Discover` tumatanggi `-32010`, `Auto` nagfa-fallback | Sanggunian lamang |
| Pagsunod sa pamantayan ng upstream, `0.2.0-alpha.12` sa `c37eec8` | Nasubukan: 32 kinakailangang sitwasyon ng SDK client at mga negatibong kontrol para sa dalawang papel sa [`conformance.yml`](../../../../.github/workflows/conformance.yml). Pumapasa ang reference fixture sa 37/kinakailangang sitwasyon ng server nang walang baseline; hindi nito pinatutunayan ang canonical basket server, na nagpapanatili ng 29 pagsusuring may label na `not implemented in lesson scope`. [Tahasan na legacy ang isang mock sa client harness](../../.github/conformance/README.md#sdk-client-and-negative-client) | Hindi ginawa: iisang canonical na wika ayon sa disenyo | Hindi ginawa: iisang canonical na wika ayon sa disenyo | Hindi ginawa: iisang canonical na wika ayon sa disenyo | Hindi ginawa: iisang canonical na wika ayon sa disenyo | Sanggunian lamang |

## Mga pattern ng interaksiyon

| Gawi | Python | TypeScript | C# | Java | Rust | Go (sanggunian) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, bagong request ID, opaque na nakataling state (M7) | Nasubukan: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Nasubukan: `npm test` tumatakbo `18 test_protocol.py` | Nasubukan: `18 test_protocol.py` laban sa `solution/dotnet` | Hindi ginawa: client na nasa URL mode lamang ang Java 3.18 sample | Hindi ginawa: walang Rust 3.18 sample; inilalarawan ng [Rust card](cards/rust.md) ang mga uri ng tugon na nakaaalam sa MRTR | Sanggunian lamang |
| Hindi kilala `resultType` tinatanggihan; nangangahulugan lamang ang kawalan nito na kumpleto ito para sa mga naunang peer (M8) | Nasubukan: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Hindi ginawa | Hindi ginawa | Nasubukan: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) muling isinusulat ang isa `resultType` | Hindi ginawa | Sanggunian lamang |
| Elicitation sa URL mode: eksaktong destinasyon, pahintulot, walang paunang pagkuha, muling pagsubok para sa resulta (m11) | Nasubukan: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Hindi ginawa | Hindi ginawa | Nasubukan (pagkakatugma ng client): `UrlClientTest` at `parity_check.py` | Hindi ginawa | Sanggunian lamang |
| `subscriptions/listen`: pagkilala, filter, muling pakikinig, walang replay; progreso sa stream ng tawag (M4, M9) | Nasubukan: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Hindi ginawa: TS o Python ang hinihingi ng maikling paglalarawan | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |
| Pribadong cache sa iba't ibang konteksto ng awtorisasyon; `listChanged` isang beses lang binabago ang validity (m5) | Nasubukan: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Nasubukan: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |

## Mga extension

| Gawi | Python | TypeScript | C# | Java | Rust | Go (sanggunian) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stable) na may fallback na teksto | Hindi ginawa | Nasubukan: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |
| Tasks (Beta): opsyonal na pag-opt in, poll, `tasks/update`, kanselahin, pagtali sa tumatawag, muling pagsisimula (M6) | Nasubukan: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Hindi ginawa | Nasubukan: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) gamit ang `ModelContextProtocol.Extensions.Tasks` | Inaasahang hindi suportado: walang Tasks ang modern API ng Java SDK 2.2.0 | Hindi ginawa | Sanggunian lamang |
| Pakikipagnegosasyon sa extension mayroon man o wala ito (m1) | Nasubukan: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Hindi ginawa | Nasubukan: `SelfTest.cs` | Inaasahang hindi suportado: walang Java extension na sumusubok | Hindi ginawa | Sanggunian lamang |
| Mga event (Beta) opsyonal | Nasubukan: `test_events.py` | Hindi ginawa | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |
| Awtorisasyong Pinamamahalaan ng Enterprise at mga kredensyal ng client (Stable) | Nasubukan: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Nasubukan: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), pangunahing kontrata lamang | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |

## Transport, gateway, at awtorisasyon

| Gawi | Python | TypeScript | C# | Java | Rust | Go (sanggunian) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` tumugma sa body; `400` gamit ang `-32020` (m4) | Nasubukan: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Nasubukan: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |
| Hindi nagbibigay ng awtorisasyon ang mga projected header; pagtanggi sa scope at step-up | Nasubukan: `test_gateway.py` | Nasubukan: `gateway.test.ts` | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |
| Konteksto ng trace ng W3C sa buong hop (m2) | Nasubukan: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nasubukan: `gateway.test.ts` | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |
| RFC 9207 `iss` pagsusuri bago ang kahilingan ng token (m7) | Nasubukan: `test_gateway.py` mga step-up test; `test_enterprise_auth.py` | Nasubukan: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |
| CIMD muna, DCR bilang fallback para sa pagiging tugma (D4, m8) | Nasubukan: `test_enterprise_auth.py` mga test sa pagpaparehistro | Nasubukan: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Hindi ginawa | Hindi ginawa | Hindi ginawa | Sanggunian lamang |

## Mga malayuang obserbasyon

Noong **2026-12-05 nang 01:47 UTC**, Python `mcp==2.3.0` naobserbahan ang pampublikong endpoint ng Microsoft
Learn. Inihihiwalay ng [mga nakuhang datos na may petsa at hakbang sa muling paggawa](remote-observations/README.md)
ang pumalyang modernong probe mula sa legacy na koneksiyong tahasang pinili.

| Malayuang gawi | Ebidensiya at katayuan |
| --- | --- |
| Hulyo `server/discover` | Naobserbahang hindi suportado: may dalang `-32601`. Tinanggihan ng mahigpit na client ang pagbaba ng bersyon; hindi napatunayan ang suporta noong Hulyo. |
| Pagsisimula at paglilista ng katalogo sa legacy na paraan | Naobserbahan: nakipagnegosasyon ang hiwalay na koneksiyon sa **2025-06-18** at naglista ng tatlong pampublikong tool. Walang tinawag na tool. |
| Awtorisasyon, subscription, extension, at pagpapatakbo ng tool | HINDI NAPATUNAYAN: metadata lamang; hindi sinubukan ang mga ipinahayag na kakayahan. |
| Mga hosted endpoint ng Foundry Toolbox | HINDI NAPATUNAYAN: walang ginamit na project endpoint o kredensyal. [3.16](../16-foundry-toolbox/README.md) at [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) ay may mga paalala pa rin; gumagamit ang mga client nito ng mga lokal na fixture sa CI. |
| Inspector, VS Code, at iba pang interactive host | HINDI NAPATUNAYAN ng obserbasyong ito: ginagamit nito ang Python SDK client, hindi ang mga host na iyon. |

Sinusuri ng lokal na `RemoteObservationTests` ang mga nakuhang datos na ito nang hindi kumokonekta sa
Microsoft Learn, kasama ang isang negatibong pahayag na hindi rin nagpapatunay sa suporta noong Hulyo
. Maaaring magbago nang hiwalay ang isang naka-host na endpoint sa SDK nito o sa mga
snapshot na ito; huwag ituring na garantiya ng protocol ang isang obserbasyon.

## Paano i-update ang pahinang ito

1. Magdagdag o magbago lang ng cell kapag may pagsubok na pinapatakbo ng sample CI, o may nakasaad na
   dahilan kung bakit HINDI BERIPIKADO.
2. Itala ang petsa at ang mga SDK pin na sinuri mo.
3. Kung magdagdag ng feature ang isang SDK na **Inaasahang hindi suportado**, baguhin ang cell
   pagkatapos lang pumasa ang isang pagsubok.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->