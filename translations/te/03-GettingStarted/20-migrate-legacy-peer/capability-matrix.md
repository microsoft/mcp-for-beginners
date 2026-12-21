# సామర్థ్యాల మ్యాట్రిక్స్: ప్రతి భాష ఏమి నిరూపిస్తుంది

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ పేజీ చూపిస్తుంది, ఏ MCP `2026-07-28` ప్రవర్తనలను ఈ కోర్సు ప్రతి
భాషలో ఎలా నిరూపిస్తుందో. ప్రతి గడిలో ఈ వర్గాల్లో ఒకటి ఉంటుంది:

- **పరీక్షించబడింది**: నమూనా CIలో ఒక పరీక్ష ఈ ప్రవర్తనను అమలు చేసి, సరైన కారణంతో విఫలమవుతుంది. ఆ గడిలో పరీక్ష పేరు ఉంటుంది.
  ఆ పరీక్ష పేరు ఉంటుంది.
- **మద్దతు లేదని ఆశించబడింది**: నిర్దిష్ట SDK ఈ ఫీచర్‌ను అందించదు. ఇది
  తెలిసిన పరిమితి, వైఫల్యం కాదు.
- **నిర్మించలేదు**: ఈ జతకు కోర్సులో నమూనా లేదు. ఆ గడిలో
  కారణం ఉంటుంది.
- **ధృవీకరించలేదు**: నమూనా లేదా స్నిపెట్ ఉంది, కానీ ఈ రిపాజిటరీలోని ఏ పరీక్షా ఈ ప్రవర్తనను
  అమలు చేయదు. ఆ గడిలో కారణం ఉంటుంది.

Go సూచన కాలమ్ మాత్రమే. కోర్సులో Go ట్రాక్ లేదు, కాబట్టి Go గడులకు
మూల్యాంకనం చేయలేదు. చూడండి [Go మరియు Ruby సూచన గమనికలు](cards/reference-go-ruby.md).

2026-12-05న, వీటిలోని నిర్దిష్ట వెర్షన్‌లతో చివరిసారిగా తనిఖీ చేయబడింది [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adapter 2.1.2తో TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, మరియు Rust `rmcp` 3.12.1. అన్ని “పరీక్షించబడింది” గడులు స్థానిక నమూనా CI
పరుగు పరీక్షలో 2026-12-04 మరియు 2026-12-05 తేదీల్లో ఉత్తీర్ణమయ్యాయి.

> [!IMPORTANT]
> ఈ మ్యాట్రిక్స్ ప్రతి గడికి హామీ ఇవ్వదు. Java 2.2.0 యొక్క ఆధునిక APIలో Tasks
> మద్దతు లేదు, హోస్ట్ చేసిన రెండు Foundry ఎండ్‌పాయింట్‌లు వైర్ రివిజన్‌కు ధృవీకరణ ఇవ్వవు, అలాగే
> కోర్సులో Go మాడ్యూల్ లేదు. ఈ పేజీని ట్యాగ్ చేసిన స్థిరమైన
> MCP రివిజన్ ఆధారంగా మాత్రమే మళ్లీ బేస్‌లైన్ చేయండి.

## కోర్ ప్రోటోకాల్

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| అన్ని భాషల్లో ఒకేలా ఉండే తొమ్మిది-దశల వైర్ ట్రాన్స్క్రిప్ట్: డిస్కవరీ, `_meta`, `-32022`, `tools/list` మొదటి ఆధునిక అభ్యర్థనగా, ఐడెంటిటీ ఐచ్ఛికం | పరీక్షించబడింది: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) దీనితో `solution/python` | పరీక్షించబడింది: `npm test` అమలవుతుంది `test_transcript.py` దీనితో `solution/typescript` | పరీక్షించబడింది: `test_transcript.py` దీనితో `solution/dotnet` | పరీక్షించబడింది: `test_transcript.py` దీనితో `solution/java` | పరీక్షించబడింది: `test_transcript.py` దీనితో `solution/rust` | సూచన కోసం మాత్రమే |
| రెప్లికాల మధ్య కాలర్‌కు కట్టుబడి ఉండే స్టేట్‌లెస్ హ్యాండిళ్లు (M1) | పరీక్షించబడింది: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | అదే స్క్రిప్ట్ ద్వారా పరీక్షించబడింది `npm test` | అదే స్క్రిప్ట్‌తో పరీక్షించబడింది `solution/dotnet` | పరీక్షించబడింది: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | పరీక్షించబడింది: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | సూచన కోసం మాత్రమే |
| stdioలో ప్రతి అభ్యర్థనకు వెర్షన్ తనిఖీ (M2) | పరీక్షించబడింది: `17 test_protocol.py` | పరీక్షించబడింది, లేబుల్ చేసిన ప్రత్యామ్నాయ విధానంతో: SDK 2.4.0 `serveStdio` మొదటి అభ్యర్థనను మాత్రమే తనిఖీ చేస్తుంది. చూడండి [TypeScript కార్డ్](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | పరీక్షించబడింది: `17 test_protocol.py` | పరీక్షించబడింది: `17 test_protocol.py` | పరీక్షించబడింది: `17 test_protocol.py` | సూచన కోసం మాత్రమే |
| SDK క్లయింట్ వెర్షన్‌ను స్థిరంగా నిర్దేశిస్తుంది (`ProtocolVersion`, శూన్యంగా ఉండగల నిర్మిత అవుట్‌పుట్, వ్యాఖ్యానించిన కంటెంట్) | పరీక్షించబడింది: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | పరీక్షించబడింది: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | పరీక్షించబడింది: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | ధృవీకరించలేదు: Java కార్డ్ ఆధునిక క్లయింట్‌ను చూపిస్తుంది, కానీ సర్వర్ మరియు URL క్లయింట్‌లకే పరీక్షలున్నాయి | పరీక్షించబడింది: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | సూచన కోసం మాత్రమే |
| పాత-పీర్‌కు ఫాల్‌బ్యాక్, నిశ్శబ్ద డౌన్‌గ్రేడ్ నివారణ, మద్దతు లేనిది వర్సెస్ విఫలమైనది (పాఠం 3.20) | పరీక్షించబడింది: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), తేదీతో కూడిన రిమోట్-ఆధారాల తనిఖీలతో కలిపి 25 పరీక్షలు | పరీక్షించబడింది: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` కేసులు; అనుమతి లోపం కూడా ఉంది, అది ఎప్పటికీ డౌన్‌గ్రేడ్ చేయదు; అలాగే తప్పు `structuredContent` | పరీక్షించబడింది: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 తనిఖీలు; SDK stdio `-32010` ప్రోబ్ లోపం వచ్చినప్పుడు ఫాల్‌బ్యాక్ అవుతుంది, అందుకే ల్యాబ్ ర్యాపర్ దాన్ని నిరాకరిస్తుంది | పరీక్షించబడింది: [`solution/java`](solution/java/README.md), SDK 2.2.0 ఆధునిక APIపై 19 JUnit పరీక్షలు; ఆటోమేటిక్ ఫాల్‌బ్యాక్ లేదు, కాబట్టి డౌన్‌గ్రేడ్ స్పష్టంగా ఎంచుకోవాలి, కఠినమైన క్లయింట్ స్పష్టంగా విఫలమవుతుంది | పరీక్షించబడింది: [`solution/rust`](solution/rust/README.md), 13 `cargo test` కేసులు; `Discover` నిరాకరిస్తుంది `-32010`, `Auto` ఫాల్‌బ్యాక్ అవుతుంది | సూచన కోసం మాత్రమే |
| అప్‌స్ట్రీమ్ అనుగుణ్యత, `0.2.0-alpha.12` వద్ద `c37eec8` | రెండు పాత్రల కోసం SDK క్లయింట్‌కు అవసరమైన 32 సందర్భాలు, ప్రతికూల నియంత్రణలు పరీక్షించబడ్డాయి [`conformance.yml`](../../../../.github/workflows/conformance.yml). సూచన ఫిక్చర్ 37/అవసరమైన సర్వర్ సందర్భాలను బేస్‌లైన్ లేకుండా ఉత్తీర్ణమవుతుంది; ఇది కానానికల్ బాస్కెట్ సర్వర్‌కు ధృవీకరణ కాదు, దానిలో “లేబుల్ చేసిన” 29 తనిఖీలు అలాగే ఉన్నాయి `not implemented in lesson scope`. [ఒక క్లయింట్ హార్నెస్ మాక్‌ను స్పష్టంగా పాతదిగా గుర్తించారు](../../.github/conformance/README.md#sdk-client-and-negative-client) | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే కానానికల్ భాష | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే కానానికల్ భాష | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే కానానికల్ భాష | నిర్మించలేదు: రూపకల్పన ప్రకారం ఒకే కానానికల్ భాష | సూచన కోసం మాత్రమే |

## పరస్పర చర్య నమూనాలు

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, కొత్త అభ్యర్థన ID, అపారదర్శకంగా కట్టుబడి ఉండే స్థితి (M7) | పరీక్షించబడింది: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | పరీక్షించబడింది: `npm test` అమలవుతుంది `18 test_protocol.py` | పరీక్షించబడింది: `18 test_protocol.py` దీనితో `solution/dotnet` | నిర్మించలేదు: Java 3.18 నమూనా URL-మోడ్ క్లయింట్ మాత్రమే | నిర్మించలేదు: Rust 3.18 నమూనా లేదు; [Rust కార్డ్](cards/rust.md) MRTRకు అనుగుణమైన ప్రతిస్పందన రకాలను పేర్కొంటుంది | సూచన కోసం మాత్రమే |
| తెలియనిది `resultType` తిరస్కరించబడుతుంది; అంతకు ముందు ఉన్న పీర్‌లకు మాత్రమే గైర్హాజరు అంటే పూర్తయిందని అర్థం (M8) | పరీక్షించబడింది: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | నిర్మించలేదు | నిర్మించలేదు | పరీక్షించబడింది: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) ఒకదాన్ని మళ్లీ రాస్తుంది `resultType` | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| URL-మోడ్ ఎలిసిటేషన్: ఖచ్చితమైన గమ్యం, సమ్మతి, ముందస్తు ఫెచ్ లేదు, ఫలితం కోసం మళ్లీ ప్రయత్నించడం (m11) | పరీక్షించబడింది: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | నిర్మించలేదు | నిర్మించలేదు | పరీక్షించబడింది (క్లయింట్ సమానత్వం): `UrlClientTest` మరియు `parity_check.py` | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| `subscriptions/listen`: అంగీకారం, ఫిల్టర్, మళ్లీ వినడం, మళ్లీ ప్లే చేయకపోవడం; కాల్ స్ట్రీమ్‌లో ప్రోగ్రెస్ (M4, M9) | పరీక్షించబడింది: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | నిర్మించలేదు: సంక్షిప్త వివరణ TS లేదా Python కోరుతుంది | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| అధికారీకరణ సందర్భాల మధ్య ప్రైవేట్ కాష్; `listChanged` ఒక్కసారి చెల్లనిదిగా చేస్తుంది (m5) | పరీక్షించబడింది: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | పరీక్షించబడింది: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |

## విస్తరణలు

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (స్థిరమైనది) టెక్స్ట్ ప్రత్యామ్నాయంతో | నిర్మించలేదు | పరీక్షించబడింది: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| Tasks (బీటా): ఐచ్ఛికంగా ప్రారంభించడం, పోలింగ్, `tasks/update`, రద్దు, కాలర్ బైండింగ్, పునఃప్రారంభం (M6) | పరీక్షించబడింది: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | నిర్మించలేదు | పరీక్షించబడింది: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) దీనితో `ModelContextProtocol.Extensions.Tasks` | మద్దతు లేదని ఆశించబడింది: Java SDK 2.2.0 ఆధునిక APIలో Tasks లేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| విస్తరణ ఉన్నా లేకున్నా దాని గురించి చర్చించడం (m1) | పరీక్షించబడింది: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | నిర్మించలేదు | పరీక్షించబడింది: `SelfTest.cs` | మద్దతు లేదని ఆశించబడింది: Javaలో విస్తరణను పరీక్షించే ఏదీ లేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| ఈవెంట్‌లు (బీటా) ఐచ్ఛికం | పరీక్షించబడింది: `test_events.py` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| ఎంటర్‌ప్రైజ్-మేనేజ్డ్ ఆథరైజేషన్ మరియు క్లయింట్ క్రెడెన్షియల్స్ (స్థిరమైనది) | పరీక్షించబడింది: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | పరీక్షించబడింది: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), కోర్ ఒప్పందం మాత్రమే | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |

## ట్రాన్స్‌పోర్ట్, గేట్‌వే, మరియు ఆథరైజేషన్

| ప్రవర్తన | Python | TypeScript | C# | Java | Rust | Go (సూచన) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` బాడీతో సరిపోలాలి; `400` దీనితో `-32020` (m4) | పరీక్షించబడింది: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | పరీక్షించబడింది: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| ప్రొజెక్ట్ చేసిన హెడర్‌లు ఎప్పుడూ అధికారం ఇవ్వవు; స్కోప్ నిరాకరణ మరియు అదనపు ప్రమాణీకరణ | పరీక్షించబడింది: `test_gateway.py` | పరీక్షించబడింది: `gateway.test.ts` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| హాప్ అంతటా W3C ట్రేస్ కాంటెక్స్ట్ (m2) | పరీక్షించబడింది: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | పరీక్షించబడింది: `gateway.test.ts` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| RFC 9207 `iss` టోకెన్ అభ్యర్థనకు ముందు తనిఖీ (m7) | పరీక్షించబడింది: `test_gateway.py` అదనపు ప్రమాణీకరణ పరీక్షలు; `test_enterprise_auth.py` | పరీక్షించబడింది: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |
| ముందుగా CIMD, అనుకూలత కోసం DCRను ప్రత్యామ్నాయంగా ఉపయోగించడం (D4, m8) | పరీక్షించబడింది: `test_enterprise_auth.py` రిజిస్ట్రేషన్ పరీక్షలు | పరీక్షించబడింది: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | నిర్మించలేదు | నిర్మించలేదు | నిర్మించలేదు | సూచన కోసం మాత్రమే |

## రిమోట్ పరిశీలనలు

న **2026-12-05న 01:47 UTCకి**, Python `mcp==2.3.0` పబ్లిక్ Microsoft
Learn ఎండ్‌పాయింట్‌ను పరిశీలించింది. ఈ [తేదీతో కూడిన క్యాప్చర్‌లు మరియు పునరుత్పత్తి విధానం](remote-observations/README.md)
ఆధునిక ప్రోబ్ విఫలమైనదాన్ని, స్పష్టంగా ఎంచుకున్న లెగసీ కనెక్షన్ నుంచి వేరు చేస్తాయి.

| రిమోట్ ప్రవర్తన | ఆధారం మరియు స్థితి |
| --- | --- |
| జూలై `server/discover` | మద్దతు లేదని పరిశీలనలో తేలింది: HTTP 200లో `-32601`ఉంది. కఠినమైన క్లయింట్ డౌన్‌గ్రేడ్‌ను నిరాకరించింది; జూలై మద్దతు నిర్ధారించబడలేదు. |
| లెగసీ ప్రారంభీకరణ మరియు కాటలాగ్ జాబితా | పరిశీలనలో తేలింది: వేరొక కనెక్షన్ చర్చించి ఒప్పందానికి వచ్చింది **2025-06-18** మరియు మూడు పబ్లిక్ టూల్‌లను జాబితా చేసింది. ఏ టూల్‌నూ పిలవలేదు. |
| ఆథరైజేషన్, సబ్‌స్క్రిప్షన్‌లు, విస్తరణలు మరియు టూల్ అమలు | ధృవీకరించలేదు: మెటాడేటా మాత్రమే; ప్రకటించిన సామర్థ్యాలను పరీక్షించలేదు. |
| హోస్ట్ చేసిన Foundry Toolbox ఎండ్‌పాయింట్‌లు | ధృవీకరించలేదు: ప్రాజెక్ట్ ఎండ్‌పాయింట్ లేదా క్రెడెన్షియల్స్ ఉపయోగించలేదు. [3.16](../16-foundry-toolbox/README.md) మరియు [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) వాటి పరిమితులు అలాగే ఉన్నాయి; CIలో వాటి క్లయింట్‌లు స్థానిక ఫిక్చర్‌లను ఉపయోగిస్తాయి. |
| Inspector, VS Code మరియు ఇతర ఇంటరాక్టివ్ హోస్ట్‌లు | ఈ పరిశీలన ద్వారా ధృవీకరించలేదు: ఇది ఆ హోస్ట్‌లకు బదులుగా Python SDK క్లయింట్‌ను ఉపయోగిస్తుంది. |

స్థానిక `RemoteObservationTests` ఈ క్యాప్చర్‌లను సంప్రదించకుండానే తనిఖీ చేస్తుంది
Microsoft Learn, జూలైలో లేదని నిరూపించని ప్రతికూల నిర్ధారణతో సహా
మద్దతు. హోస్ట్ చేసిన ఎండ్‌పాయింట్ దాని SDK లేదా ఈ స్నాప్‌షాట్‌లతో సంబంధం లేకుండా మారవచ్చు; ఒక పరిశీలనను ప్రోటోకాల్ హామీగా చూపవద్దు.
మద్దతు. హోస్ట్ చేసిన ఎండ్‌పాయింట్ దాని SDK లేదా ఈ స్నాప్‌షాట్‌లతో సంబంధం లేకుండా మారవచ్చు; ఒక పరిశీలనను ప్రోటోకాల్ హామీగా చూపవద్దు.

## ఈ పేజీని ఎలా నవీకరించాలి

1. నమూనా CI అమలు చేసే పరీక్షతో లేదా స్పష్టంగా పేర్కొన్న
   ధృవీకరించబడలేదు అనే కారణంతో మాత్రమే సెల్‌ను జోడించండి లేదా మార్చండి.
2. మీరు తనిఖీ చేసిన తేదీని, SDK పిన్‌లను నమోదు చేయండి.
3. ఒక SDK ఫీచర్‌ను జోడిస్తే **మద్దతు లేదని ఆశించబడింది**, సెల్‌ను మార్చండి
   పరీక్ష విజయవంతమైన తర్వాత మాత్రమే.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->