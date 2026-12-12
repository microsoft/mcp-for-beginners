# సామర్థ్యాల పట్టిక: ప్రతి భాష ఏది నిరూపిస్తుంది

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ పేజీ ఏ MCP `2026-07-28` ప్రవర్తనలను ఈ కోర్సు ప్రతి
భాషలో ఎలా నిరూపిస్తుందో చూపిస్తుంది. ప్రతి గడిలో ఇవి ఉంటాయి:

- **పరీక్షించబడింది**: నమూనా CIలో ఒక పరీక్ష ఆ ప్రవర్తనను పరీక్షించి, సరైన
  కారణంతో విఫలమవుతుంది. గడిలో పరీక్ష పేరు ఉంటుంది.
- **మద్దతు లేదని అంచనా**: పిన్ చేసిన SDKలో ఆ ఫీచర్ లేదు. ఇది
  తెలిసిన పరిమితి, వైఫల్యం కాదు.
- **నిర్మించలేదు**: ఈ జతకు కోర్సులో నమూనా లేదు. గడిలో
  కారణం ఉంటుంది.
- **ధృవీకరించబడలేదు**: నమూనా లేదా స్నిప్పెట్ ఉంది, కానీ ఈ రిపాజిటరీలోని ఏ పరీక్షా
  ఆ ప్రవర్తనను అమలు చేయదు. గడిలో కారణం ఉంటుంది.

Go కేవలం సూచన కాలమ్ మాత్రమే. కోర్సులో Go ట్రాక్ లేదు, కాబట్టి Go గడిని
మూల్యాంకనం చేయలేదు. చూడండి: [Go మరియు Ruby సూచన గమనికలు](cards/reference-go-ruby.md).

చివరిగా 2026-12-05న, [AGENTS.md](../../AGENTS.md):
లోని పిన్‌లతో పోల్చి తనిఖీ చేయబడింది: `mcp` 2.3.0, Node adapter 2.1.2తో TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, మరియు Rust `rmcp` 3.12.1. అన్ని “పరీక్షించబడింది” గడులు స్థానిక నమూనా CI
పరుగులో 2026-12-04 మరియు 2026-12-05 తేదీల్లో ఉత్తీర్ణమయ్యాయి.

> [!IMPORTANT]
> ఈ పట్టిక ప్రతి గడికి హామీ ఇవ్వదు. Java 2.2.0 ఆధునిక APIలో Tasks
> మద్దతు లేదు, రెండు హోస్ట్ చేసిన Foundry ఎండ్‌పాయింట్లు వైర్ రివిజన్‌ను ధృవీకరించవు, అలాగే
> కోర్సులో Go మాడ్యూల్ లేదు. ఈ పేజీని ట్యాగ్ చేసిన స్థిరమైన
> MCP రివిజన్ ఆధారంగానే మళ్లీ ప్రమాణీకరించండి.

## కోర్ ప్రోటోకాల్

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| తొమ్మిది దశల ఉమ్మడి వైర్ ట్రాన్స్‌క్రిప్ట్: కనుగొనడం, `_meta`, `-32022`, `tools/list` మొదటి ఆధునిక అభ్యర్థనగా, ఐచ్ఛిక గుర్తింపు | పరీక్షించబడింది: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) దీనితో `solution/python` | పరీక్షించబడింది: `npm test` నడుస్తుంది `test_transcript.py` దీనితో `solution/typescript` | పరీక్షించబడింది: `test_transcript.py` దీనితో `solution/dotnet` | పరీక్షించబడింది: `test_transcript.py` దీనితో `solution/java` | పరీక్షించబడింది: `test_transcript.py` దీనితో `solution/rust` | సూచన మాత్రమే |
| ప్రతిరూపాలన్నింటిలో పిలిచినవారికి కట్టుబడి ఉండే స్థితిలేని హ్యాండిల్స్ (M1) | పరీక్షించబడింది: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | అదే స్క్రిప్ట్ ద్వారా పరీక్షించబడింది `npm test` | అదే స్క్రిప్ట్‌తో పరీక్షించబడింది `solution/dotnet` | పరీక్షించబడింది: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | పరీక్షించబడింది: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | సూచన మాత్రమే |
| stdioపై ప్రతి అభ్యర్థనకు సంస్కరణ తనిఖీ (M2) | పరీక్షించబడింది: `17 test_protocol.py` | పరీక్షించబడింది, లేబుల్ చేసిన ప్రత్యామ్నాయ పద్ధతితో: SDK 2.4.0 `serveStdio` మొదటి అభ్యర్థనను మాత్రమే తనిఖీ చేస్తుంది. చూడండి: [TypeScript కార్డ్](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | పరీక్షించబడింది: `17 test_protocol.py` | పరీక్షించబడింది: `17 test_protocol.py` | పరీక్షించబడింది: `17 test_protocol.py` | సూచన మాత్రమే |
| SDK క్లయింట్ రివిజన్‌ను పిన్ చేస్తుంది (`ProtocolVersion`, null కావచ్చే నిర్మిత అవుట్‌పుట్, వ్యాఖ్యానించిన కంటెంట్) | పరీక్షించబడింది: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | పరీక్షించబడింది: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | పరీక్షించబడింది: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | ధృవీకరించబడలేదు: Java కార్డ్ ఆధునిక క్లయింట్‌ను చూపిస్తుంది, కానీ సర్వర్ మరియు URL క్లయింట్‌కే పరీక్షలు ఉన్నాయి | పరీక్షించబడింది: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | సూచన మాత్రమే |
| పాత పీర్‌కు ఫాల్‌బ్యాక్, నిశ్శబ్ద డౌన్‌గ్రేడ్ నిరోధం, మద్దతు లేనిది వర్సెస్ విఫలమైనది (పాఠం 3.20) | పరీక్షించబడింది: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), తేదీ ఉన్న రిమోట్ ఆధార తనిఖీలతో సహా 25 పరీక్షలు | పరీక్షించబడింది: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` కేసులు; అనుమతి లోపం వచ్చినా డౌన్‌గ్రేడ్ ఎప్పుడూ జరగదు, అలాగే తప్పు `structuredContent` | పరీక్షించబడింది: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 తనిఖీలు; SDK stdio `-32010` ప్రోబ్ లోపంలో ఫాల్‌బ్యాక్ అవుతుంది, కాబట్టి ల్యాబ్ ర్యాపర్ దాన్ని తిరస్కరిస్తుంది | పరీక్షించబడింది: [`solution/java`](solution/java/README.md), SDK 2.2.0 ఆధునిక APIపై 19 JUnit పరీక్షలు; ఆటోమేటిక్ ఫాల్‌బ్యాక్ లేదు, కాబట్టి డౌన్‌గ్రేడ్‌ను స్పష్టంగా ఎంచుకోవాలి; కఠినమైన క్లయింట్ స్పష్టమైన లోపాన్ని చూపిస్తుంది | పరీక్షించబడింది: [`solution/rust`](solution/rust/README.md), 13 `cargo test` కేసులు; `Discover` తిరస్కరిస్తుంది `-32010`, `Auto` ఫాల్‌బ్యాక్ అవుతుంది | సూచన మాత్రమే |
| అప్‌స్ట్రీమ్ అనుగుణత, `0.2.0-alpha.12` వద్ద `c37eec8` | రెండు పాత్రలకూ అవసరమైన 32 SDK క్లయింట్ సందర్భాలు, ప్రతికూల నియంత్రణలతో పరీక్షించబడింది [`conformance.yml`](../../../../.github/workflows/conformance.yml). సూచన ఫిక్చర్ 37/బేస్‌లైన్ లేకుండా అవసరమైన 37 సర్వర్ సందర్భాల్లో ఉత్తీర్ణమైంది; దీనితో 29 తనిఖీలు లేబుల్‌గా ఉంచుకున్న ప్రామాణిక బాస్కెట్ సర్వర్ ధృవీకరించబడదు `not implemented in lesson scope`. [ఒక క్లయింట్ హార్నెస్ మాక్ స్పష్టంగా పాతది](../../.github/conformance/README.md#sdk-client-and-negative-client) | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే ప్రామాణిక భాష | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే ప్రామాణిక భాష | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే ప్రామాణిక భాష | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే ప్రామాణిక భాష | సూచన మాత్రమే |

## పరస్పర చర్య నమూనాలు

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, కొత్త అభ్యర్థన ID, అపారదర్శకంగా కట్టుబడిన స్థితి (M7) | పరీక్షించబడింది: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | పరీక్షించబడింది: `npm test` నడుస్తుంది `18 test_protocol.py` | పరీక్షించబడింది: `18 test_protocol.py` దీనితో `solution/dotnet` | నిర్మించలేదు: Java 3.18 నమూనా URL-mode క్లయింట్ మాత్రమే | నిర్మించలేదు: Rust 3.18 నమూనా లేదు; [Rust కార్డ్](cards/rust.md) MRTR-అవగాహన గల ప్రతిస్పందన రకాలను పేర్కొంటుంది | సూచన మాత్రమే |
| తెలియనిది `resultType` తిరస్కరించబడింది; అంతకుముందు వచ్చిన పీర్‌లకే లేనిదంటే పూర్తి అని అర్థం (M8) | పరీక్షించబడింది: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | నిర్మించలేదు | నిర్మించలేదు | పరీక్షించబడింది: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) ఒకదాన్ని తిరిగి రాస్తుంది `resultType` | నిర్మించలేదు | సూచన మాత్రమే |
| URL-mode elicitation: ఖచ్చితమైన గమ్యం, సమ్మతి, ముందస్తు పొందడం లేదు, ఫలితానికి మళ్లీ ప్రయత్నించడం (m11) | పరీక్షించబడింది: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | నిర్మించలేదు | నిర్మించలేదు | పరీక్షించబడింది (క్లయింట్ సమానత్వం): `UrlClientTest` మరియు `parity_check.py` | నిర్మించలేదు | సూచన మాత్రమే |
| `subscriptions/listen`: ack, ఫిల్టర్, మళ్లీ వినడం, మళ్లీ ప్లే చేయడం లేదు; కాల్ స్ట్రీమ్‌లో పురోగతి (M4, M9) | పరీక్షించబడింది: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | నిర్మించలేదు: సంక్షిప్త వివరణ TS లేదా Python కోరుతుంది | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |
| అధికారీకరణ సందర్భాల మధ్య ప్రైవేట్ క్యాష్; `listChanged` ఒక్కసారి చెల్లనిదిగా చేస్తుంది (m5) | పరీక్షించబడింది: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | పరీక్షించబడింది: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |

## విస్తరణలు

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (స్థిరమైనది) టెక్స్ట్ ఫాల్‌బ్యాక్‌తో | నిర్మించలేదు | పరీక్షించబడింది: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |
| Tasks (బీటా): ఐచ్ఛికం, పోల్ చేయడం, `tasks/update`, రద్దు, పిలిచినవారికి బైండింగ్, పునఃప్రారంభం (M6) | పరీక్షించబడింది: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | నిర్మించలేదు | పరీక్షించబడింది: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) తో `ModelContextProtocol.Extensions.Tasks` | మద్దతు లేదని అంచనా: Java SDK 2.2.0 ఆధునిక APIలో Tasks | నిర్మించలేదు | సూచన మాత్రమే |
| విస్తరణతోనూ విస్తరణ లేకుండానూ విస్తరణ చర్చించడం (m1) | పరీక్షించబడింది: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | నిర్మించలేదు | పరీక్షించబడింది: `SelfTest.cs` | మద్దతు లేదని అంచనా: Java విస్తరణను పరీక్షించే ఏదీ లేదు | నిర్మించలేదు | సూచన మాత్రమే |
| ఈవెంట్‌లు (బీటా) ఐచ్ఛికం | పరీక్షించబడింది: `test_events.py` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |
| ఎంటర్‌ప్రైజ్-నిర్వహిత అధికారీకరణ మరియు క్లయింట్ ఆధారాలు (స్థిరమైనది) | పరీక్షించబడింది: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | పరీక్షించబడింది: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), కోర్ ఒప్పందం మాత్రమే | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |

## రవాణా, గేట్‌వే మరియు అధికారీకరణ

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` బాడీకి సరిపోలాలి; `400` తో `-32020` (m4) | పరీక్షించబడింది: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | పరీక్షించబడింది: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |
| ప్రొజెక్ట్ చేసిన హెడర్‌లు ఎప్పుడూ అధికారీకరించవు; స్కోప్ నిరాకరణ మరియు అదనపు ధృవీకరణ | పరీక్షించబడింది: `test_gateway.py` | పరీక్షించబడింది: `gateway.test.ts` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |
| హాప్ అంతటా W3C trace context (m2) | పరీక్షించబడింది: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | పరీక్షించబడింది: `gateway.test.ts` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |
| RFC 9207 `iss` టోకెన్ అభ్యర్థనకు ముందు తనిఖీ (m7) | పరీక్షించబడింది: `test_gateway.py` అదనపు ధృవీకరణ పరీక్షలు; `test_enterprise_auth.py` | పరీక్షించబడింది: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |
| ముందుగా CIMD, అనుకూలత కోసం DCR ఫాల్‌బ్యాక్‌గా (D4, m8) | పరీక్షించబడింది: `test_enterprise_auth.py` నమోదు పరీక్షలు | పరీక్షించబడింది: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన మాత్రమే |

## రిమోట్ పరిశీలనలు

నాడు **2026-12-05న 01:47 UTC**, Python `mcp==2.3.0` పబ్లిక్ Microsoft‌ను పరిశీలించింది
Learn ఎండ్‌పాయింట్. ఈ [తేదీతో కూడిన క్యాప్చర్‌లు మరియు పునరుత్పత్తి విధానం](remote-observations/README.md)
ఆధునిక ప్రోబ్ విఫలమైనదానిని, స్పష్టంగా ఎంచుకున్న పాత కనెక్షన్‌ నుంచి వేరుగా చూపిస్తాయి.

| రిమోట్ ప్రవర్తన | ఆధారం మరియు స్థితి |
| --- | --- |
| జూలై `server/discover` | మద్దతు లేదని పరిశీలనలో తేలింది: HTTP 200లో `-32601`ఉంది. కఠినమైన క్లయింట్ డౌన్‌గ్రేడ్‌ను తిరస్కరించింది; జూలైలో మద్దతు ఉందని నిర్ధారించబడలేదు. |
| పాత తరహా ప్రారంభీకరణ మరియు కేటలాగ్ జాబితా | పరిశీలనలో తేలింది: వేరొక కనెక్షన్‌లో **2025-06-18** చర్చలు జరిగి, మూడు పబ్లిక్ టూల్స్ జాబితా అయ్యాయి. ఏ టూల్‌నూ పిలవలేదు. |
| అధికారీకరణ, సబ్‌స్క్రిప్షన్‌లు, విస్తరణలు మరియు టూల్ అమలు | ధృవీకరించబడలేదు: మెటాడేటా మాత్రమే; ప్రకటించిన సామర్థ్యాలను ఉపయోగించి పరీక్షించలేదు. |
| Foundry Toolbox హోస్ట్ చేసిన ఎండ్‌పాయింట్లు | ధృవీకరించబడలేదు: ప్రాజెక్ట్ ఎండ్‌పాయింట్ లేదా ఆధారాలు ఉపయోగించలేదు. [3.16](../16-foundry-toolbox/README.md) మరియు [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) వాటి పరిమితులను కొనసాగిస్తాయి; CIలో వాటి క్లయింట్లు స్థానిక ఫిక్చర్‌లను ఉపయోగిస్తాయి. |
| Inspector, VS Code మరియు ఇతర ఇంటరాక్టివ్ హోస్ట్‌లు | ఈ పరిశీలన ద్వారా ధృవీకరించబడలేదు: ఇది ఆ హోస్ట్‌లను కాకుండా Python SDK క్లయింట్‌ను ఉపయోగిస్తుంది. |

స్థానిక `RemoteObservationTests` ఈ క్యాప్చర్‌లను సంప్రదించకుండానే తనిఖీ చేస్తుంది
Microsoft Learn, జూలైకి
మద్దతును నిరూపించని ప్రతికూల వాదనతో సహా. హోస్ట్ చేయబడిన ఎండ్‌పాయింట్ దాని SDK లేదా ఈ
స్నాప్‌షాట్‌లకు స్వతంత్రంగా మారవచ్చు; ఒక పరిశీలనను ప్రోటోకాల్ హామీగా పరిగణించవద్దు.

## ఈ పేజీని ఎలా నవీకరించాలి

1. నమూనా CI అమలు చేసే పరీక్షతో లేదా స్పష్టంగా పేర్కొన్న
   ధృవీకరించబడని కారణంతో మాత్రమే సెల్‌ను జోడించండి లేదా మార్చండి.
2. మీరు తనిఖీ చేసిన తేదీని, SDK సంస్కరణ పిన్‌లను నమోదు చేయండి.
3. ఒక SDKలో ఇంతకు ముందు **మద్దతు ఉండదని భావించబడిన**, ఫీచర్‌ను సెల్‌లో చేర్చండి
   పరీక్ష విజయవంతమైన తర్వాత మాత్రమే.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->