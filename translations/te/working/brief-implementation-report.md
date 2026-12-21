# ఉత్పత్తి లోటుపై సంక్షిప్త నివేదిక: అమలు నివేదిక

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**నివేదిక తేదీ:** 2026-12-05.
**సంక్షిప్త వివరణ:** "MCP for Beginners: where the current course stops short of production",
ఆడిట్ చేసినది `063e064` స్థిరమైన 2026-07-28 సంస్కరణతో పోల్చి.
**బ్రాంచ్ ఆధారం:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**పరిధి:** మాడ్యూల్స్ 00–12, మూల పత్రాలు, CIలోని ఆంగ్ల మూలాలు. కింది ఏ ఫైలూ
`translations/` లేదా `translated_images/` సవరించలేదు.

> [!NOTE]
> ఈ నివేదికలో, విభేదించే చోట
> [2026-07-28 వలస జాబితా](mcp-2026-07-28-migration.md) లోని
> లోటు ప్రకటనలకు బదులుగా ఈ నివేదిక వర్తిస్తుంది. ఆ జాబితాను తేదీతో కూడిన ఆడిట్ చరిత్రగా మార్చకుండా ఉంచాం.

## ఫలితాలను ఎలా చదవాలి

**క్లయింట్/సర్వర్ గేట్ ఇప్పుడు అమలు చేయబడింది.** ప్రణాళిక సరిపోలిక
డిసెంబర్ 5న చేసిన సమీక్షలో అసలు గేట్ సర్వర్‌లనే పరీక్షించిందని తెలిసింది. తదుపరి పని
అప్‌స్ట్రీమ్‌లో అవసరమైన మొత్తం 32 క్లయింట్ సన్నివేశాలను, ఒక నెగటివ్ క్లయింట్‌నూ జోడించింది; వాటికి
ఆధారాలు భద్రపరిచాం. బోధనా/ఫిక్చర్
ప్రమాణాల ప్రకారం మ్యాట్రిక్స్‌లోని 36 వరుసలూ OK; ఇది ఉత్పత్తి-సిద్ధత ధృవీకరణ కాదు. ఐదు ప్రామాణిక
సర్వర్ వైఫల్యాలను సరిచేశాం; **29 ఇంకా స్పష్టంగా
పాఠ పరిధిలో అమలు చేయనివిగా**.

- **పరీక్షించబడింది** అంటే చెక్-ఇన్ చేసిన పరీక్ష ఆ ప్రవర్తనను పరీక్షించి, కింది
  పరిసరంలో విజయవంతమైంది.
- **బోధించబడింది** అంటే పాఠం నియమాన్ని వివరిస్తుంది, కానీ కోర్సు నమూనాలో దానికి
  అమలు చేయగల ఉపరితలం లేదు. కారణం పేర్కొనబడింది.
- **ధృవీకరించబడలేదు** అంటే కారణంతో సహా అమలు చేయని చెక్.
- లోటు మ్యాట్రిక్స్‌లోని OK స్థితి అంటే సంక్షిప్త వివరణలో సిఫారసు చేసిన చర్య
  చేపట్టబడిందనీ, దాని ఫిక్చర్ లేదా పరీక్ష విజయవంతమైందనీ అర్థం. కోర్సులోని ప్రతి
  అమలుకూ ధృవీకరణ అని దీని అర్థం కాదు.

## పరిసరం

| సాధనం | ఉపయోగించిన సంస్కరణ | రిపాజిటరీ లక్ష్యం |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (బిల్డ్ మెషీన్‌లో అందుబాటులో లేదు; ఖచ్చితమైన ప్యాచ్‌పై ధృవీకరించబడలేదు) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| అప్‌స్ట్రీమ్ అనుగుణత | `@modelcontextprotocol/conformance@0.2.0-alpha.12` వద్ద `c37eec8` | చూడండి [అనుగుణత పిన్](#open-decisions-and-defaults) |

అన్ని స్థానిక రన్‌లు Windows 11లో జరిగాయి. ప్యాకేజీ రీస్టోర్‌లకు అంతర్గత మిర్రర్‌ను ఉపయోగించాం; అందువల్ల
పబ్లిక్ npm లేదా PyPI రీస్టోర్ ధృవీకరించబడలేదు.

పైన పేర్కొన్న స్థానిక పరిసరం, వీటికి భిన్నమైనది
[గమనించిన GitHub Actions రన్‌లు](#observed-github-actions)లో. ఆ
[తేదీతో కూడిన రిమోట్ పరిశీలనలు](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ఆధారాలు లేదా టూల్ కాల్‌లు లేని అదే Python క్లయింట్‌ను ఉపయోగించాయి.

## విభాగం 10 పునరుత్పత్తి

| కమాండ్ | ఫలితం |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | localhost సహా 5 పరీక్షలు OK/127.0.0.1 Origin ఆమోదం, బాహ్య-Origin తిరస్కరణ |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 పరీక్షలు OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 విజయవంతం |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 విజయవంతం |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 విజయవంతం |

రిమోట్-పరిశీలన మార్పుల తర్వాత డిసెంబర్ 5న ఈ ఐదు కమాండ్‌లన్నీ మళ్లీ నడిపాం.
లూప్‌బ్యాక్-Origin మార్పు తర్వాత, 3.17 ప్రోటోకాల్ పరీక్షలతో పాటు రెండు అప్‌స్ట్రీమ్
సర్వర్ రన్‌లనూ మళ్లీ నడిపాం: పాఠ సర్వర్‌కు తెలిసినవి 29, అనూహ్యమైనవి 0, పాతవిగా మిగిలిన బేస్‌లైన్ చెక్‌లు 0;
రిఫరెన్స్ ఫిక్చర్ బేస్‌లైన్ లేకుండా అవసరమైన మొత్తం 37 సన్నివేశాల్లో ఉత్తీర్ణమైంది. విస్తరించిన వలస
పరీక్షా సమూహం విడిగా ఉత్తీర్ణమైంది: **25 పరీక్షలు,
21 ఉపపరీక్షలు**; അതിന്റെ ఐదు పరిశీలన పరీక్షలు లూప్‌బ్యాక్ లేదా నిల్వ చేసిన ఫ్రేమ్‌లనే ఉపయోగిస్తాయి.

3.18 HTTP సిద్ధత ప్రోబ్ చల్లని మొదటి రన్‌లో ఇక టైమ్‌అవుట్ కాదు. ఈ సవరణ
లో ఉంది [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ఏ అసర్షన్‌నూ బలహీనపరచలేదు.

### నమూనా CI మరియు భాషా పరీక్షా సమూహాలు

నమూనా రన్నర్ [`samples_ci.py`](../../../.github/scripts/samples_ci.py); దీన్ని నడిపేది
ద్వారా [`samples.json`](../../../.github/samples.json)దాని యూనిట్ పరీక్షలు ఉత్తీర్ణమయ్యాయి (55 OK,
రిమోట్ క్యాప్చర్ మారినప్పుడు ఆఫ్‌లైన్ వలస పరీక్షా సమూహాన్ని ఎంచుకోవడం సహా).
ఇవి ప్రతి పరీక్షా సమూహానికి సంబంధించిన ఫలితాలు; మొత్తం కోర్సు ఉత్తీర్ణత శాతం కాదు.

| పర్యావరణ వ్యవస్థ | ఫలితం | అమలు చేయలేదు, కారణం |
| --- | --- | --- |
| npm (TypeScript) | ఉత్తీర్ణం | ఏదీ లేదు |
| pip (Python) | ఉత్తీర్ణం | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ధృవీకరించబడలేదు (AI Toolkit హోస్ట్ అవసరం). Module 05 పరీక్షా సమూహం కమాండ్ ఉత్తీర్ణమవుతుంది (33 ఉత్తీర్ణం), కానీ మిర్రర్ వెనుకబడినందున దాని CI ఇన్‌స్టాల్ ధృవీకరించబడలేదు `openai==3.61.0`, అప్‌స్ట్రీమ్ Dependabot పిన్ |
| NuGet (.NET) | ఉత్తీర్ణం | ఏదీ లేదు |
| Maven (Java) | ఉత్తీర్ణం | ఏదీ లేదు |
| Cargo (Rust) | ఉత్తీర్ణం | `03-llm-client` మరియు `06-http-streaming` HTTP సర్వర్‌కు C కంపైలర్ అవసరం `ring`/`aws-lc-sys`; ఈ మెషీన్‌లో ధృవీకరించబడలేదు |
| అప్‌స్ట్రీమ్ అనుగుణత | తదుపరి స్థానిక రన్‌లు: అవసరమైన 32 క్లయింట్ సన్నివేశాలు ఉత్తీర్ణం (402 చెక్‌లు); అవసరమైన 37 ఫిక్చర్-సర్వర్ సన్నివేశాలు ఉత్తీర్ణం; రెండు నెగటివ్ నియంత్రణలు ఊహించినట్లుగానే విఫలమయ్యాయి; ప్రామాణిక సర్వర్‌లో తెలిసినవి 29, అనూహ్యమైనవి 0, పాత వైఫల్యాలు 0 | ఇంతకు ముందు నడిచిన GitHub Actions `def2bac38` సర్వర్‌లనే కవర్ చేశాయి; 34 ప్రామాణిక వైఫల్యాలున్నాయి; అవి తదుపరి పనిని ధృవీకరించవు |

సాదా `pytest` ను `05-AdvancedTopics` ల్యాబ్ ఫోల్డర్‌లను సేకరించడానికి ఉపయోగించేవారు
పునరావృతంగా, అక్కడ `client.py` మరియు `server.py` పేర్లు ఢీకొంటాయి.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ఇప్పుడు దాని పరిధిని పరిమితం చేస్తుంది
మాడ్యూల్ పరీక్షా సమూహానికి; ఇది CI కమాండ్‌తో సరిపోతుంది. ల్యాబ్‌లకు వాటి స్వంత
`unittest` కమాండ్‌లు ఉన్నాయి.

### గమనించిన GitHub Actions

ఆ [అనుగుణత రన్](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
విజయవంతంగా పూర్తయింది **2026-12-05 01:58:02 UTCన** కోసం
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. దాని లాగ్‌లు చూపించేది:

- ప్రామాణిక సర్వర్: బేస్‌లైన్‌లో తెలిసిన వైఫల్యాలు 34, అనూహ్యమైనవి 0, పాతవి 0.
- ఫిక్చర్ సర్వర్: అవసరమైన చెక్‌లలో వైఫల్యాలేవీ లేవు.
- నెగటివ్ ఫిక్చర్: ఖచ్చితంగా ఊహించిన మూడు వెర్షన్ చెక్‌ల వద్ద exit 1.

ఆ [నమూనా CI రన్](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
అదే రివిజన్‌కు సంబంధించినది విజయవంతంగా పూర్తయింది **2026-12-05 02:08:12 UTCన**:
మొత్తం **58 జాబ్‌లు** విజయవంతమయ్యాయి (ఎంపికతో పాటు 57 నమూనా జాబ్‌లు). ఇందులో ఇవి ఉన్నాయి:
TypeScript ఆత్ పరీక్షలు, వైర్ డ్రైవర్‌లు, Python/.NET కాంట్రాక్ట్‌లు, Java/Rust పరీక్షా సమూహాలు.
వర్క్‌ఫ్లో నడిచింది `ubuntu-24.04`; కొత్త ఆఫ్‌లైన్ రిమోట్-పరిశీలన పరీక్షలతో సహా, ఐదు పాఠం 3.20 భాషా జాబ్‌లు
విజయవంతమయ్యాయి. ఇవి వర్క్‌ఫ్లో జాబ్‌ల ఫలితాలు;
మొత్తం కోర్సు పరీక్షా-సందర్భాల ఉత్తీర్ణత శాతం కాదు.

ఈ రన్‌లు మునుపటి ఆధారాలకు బదులుగా వర్తిస్తాయి `da9ffd081`, నివేదికలోని
గతంలో ఉన్న Linux ధృవీకరణ పెండింగ్‌లో ఉందనే హెచ్చరికతో సహా. ఇవి పేర్కొన్న రివిజన్‌కే ధృవీకరణ;
క్యూలో ఉన్న జాబ్ లేదా మునుపటి రివిజన్ ఉత్తీర్ణత, కొత్త కమిట్‌కు ధృవీకరణ కాదు.

### అనుగుణత తదుపరి పని, డిసెంబర్ 5

కొత్త [క్లయింట్ గేట్](../.github/conformance/README.md#sdk-client-and-negative-client)
లో వైఫల్యాల బేస్‌లైన్ లేదు. అవసరమైన 32 సన్నివేశాలన్నీ ఉత్తీర్ణమయ్యాయి; వీటిలో
issuer-negative సందర్భాలు, scope step-up, metadata, header mirroring, MRTR ఉన్నాయి.
అదనపు ఏడు సమాచారాత్మక సన్నివేశాలకు ఈ డ్రైవర్ స్పష్టంగా మద్దతు ఇవ్వదు; వాటి
అప్‌స్ట్రీమ్ వైఫల్యాలను విడిగా భద్రపరిచాం.

metadata లేని క్లయింట్ కేవలం
`request-metadata:sep-2575-client-populates-meta`వద్దే విఫలమవుతుంది. ఫలితాలు లేని స్థితి, ఊహించని ఉత్తీర్ణతలు, తప్పు వైఫల్యాలను ఏడు రన్నర్ పరీక్షలు కవర్ చేస్తాయి.
రెండు నిజమైన గేట్‌వే పరీక్షలు సరిచేసిన subscription stream, identity metadataలను
కవర్ చేస్తాయి. మార్పుల తర్వాత §10లోని ఐదు కమాండ్‌లన్నీ వాటి నమోదిత ఉత్తీర్ణత సంఖ్యలను కొనసాగించాయి.
మార్పుల తర్వాత కూడా నమోదైన ఉత్తీర్ణతల సంఖ్య అలాగే ఉంది.

buffered listen ప్రతిస్పందనలను సరిచేయడం, replica version metadata జోడించడం, 3.17 HTTP భాషా పోర్ట్‌లలో
లూప్‌బ్యాక్-మాత్రమే Originsను అనుమతించడం వల్ల ప్రామాణిక బేస్‌లైన్ 34 నుంచి 29కి తగ్గింది.
3.17 HTTP భాషా పోర్ట్‌లలో లూప్‌బ్యాక్-మాత్రమే Originsను అనుమతించారు.
మిగిలిన ప్రతి అంశానికీ ఇలా లేబుల్ ఇచ్చాం `not implemented in lesson scope`;
రెండు-టూల్ బాస్కెట్ నమూనా ఆ అప్‌స్ట్రీమ్ ఫిక్చర్ సామర్థ్యాలను అందించదు.
విడిగా, పూర్తి రిఫరెన్స్ ఫిక్చర్ బేస్‌లైన్ లేకుండా అవసరమైన 37 సర్వర్ సన్నివేశాలన్నింటిలో ఉత్తీర్ణమైంది.
ఆ ఫిక్చర్ ఫలితం పాఠ నమూనాకు ధృవీకరణ కాదు.

పిన్ చేసిన `json-schema-ref-no-deref` క్లయింట్ మాక్‌కు స్పష్టంగా
ఎంచుకున్న పాత lifecycle అవసరం. దాని ఉత్తీర్ణత సురక్షితమైన `$ref` నిర్వహణను నిరూపిస్తుంది; జూలై వైర్
మద్దతును కాదు. డ్రైవర్ ఈ మినహాయింపును ఇతర వైర్ ఆధారాలతో పాటు నమోదు చేస్తుంది.

## నవీకరించిన లోటు మ్యాట్రిక్స్

ప్రతి వరుసలో ఆ విభాగానికి సంక్షిప్త వివరణలో ఉన్న పదప్రయోగాన్నే ఉంచాం. సంక్షిప్త వివరణలోని పంక్తి సంఖ్యలు
ఆడిట్ చేసిన కమిట్‌ను సూచిస్తాయి.

| స్పెక్ విభాగం | ముందు | ఇప్పుడు | ఆధారం | మిగిలినది లేదా అడ్డంకి |
| --- | --- | --- | --- | --- |
| ఆధునిక అభ్యర్థన ఎన్వలప్, సంస్కరణ లోపాలు | OK | OK | వ్యాఖ్యలతో కూడిన ఎన్వలప్ [మొదటి సర్వర్](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) చెక్‌లతో `-32022` సహా `supported`/`requested` | ఏదీ లేదు |
| క్లయింట్ ముందుగా కనుగొనాలా? | తప్పు | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ఇప్పుడు "ఈ క్లయింట్ ముందుగా కనుగొంటుంది" అని చెబుతుంది; చెల్లుబాటు అయ్యే రెండు మొదటి అభ్యర్థనలను చూపిస్తుంది; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) పంపుతుంది `tools/list` ఐదు భాషల్లో మొదటి ఆధునిక అభ్యర్థనగా | ఏదీ లేదు |
| గుర్తింపు ఫీల్డ్‌లు వర్సెస్ ప్రామాణీకరణ | అసంగతం | OK | [Security](../02-Security/README.md) మరియు [Core Concepts](../01-CoreConcepts/README.md) ఒప్పుకుంటున్నాయి: గుర్తింపు అనేది SHOULD, నమూనా సంప్రదాయం. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | ఏదీ లేదు |
| Stdio అనుకూలత, fallback | ఉపరితలం | OK | లో నిల్వ చేసిన peers [పాఠం 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 పరీక్షలు, రిమోట్-పరిశీలన రక్షణలతో సహా) తో పాటు TypeScript, C#, Rust, Java పోర్ట్‌లు. Permission లోపాలను fallback నుంచి వేరుగా ఉంచారు | రిమోట్ పరిశీలనలు హోస్ట్ చేసిన జూలై మద్దతును ధృవీకరించవు |
| సెషన్‌లు లేవు; సర్వర్ జారీ చేసిన హ్యాండిల్‌లు | OK | OK | లో "Claim ticket" పదప్రయోగం [3.17](../03-GettingStarted/17-stateless-core/README.md); caller A యొక్క హ్యాండిల్‌ను caller Bకి నిరాకరించారు [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ఏదీ లేదు |
| అవసరమైన HTTP హెడర్‌లు, పాత GET | OK | OK | లో మళ్లీ ఉపయోగించిన నెగటివ్ హెడర్ సందర్భాలు [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), సహా `test_tools_list_without_mcp_name_passes` | ఏదీ లేదు |
| కస్టమ్ పారామీటర్ మిరరింగ్, గేట్‌వే విధానం | ఉపరితలం | OK | [గేట్‌వే ల్యాబ్](../05-AdvancedTopics/mcp-gateway-policy/README.md): రహస్యంకాని వాటికి వ్యాఖ్యలు జోడించారు `region`, చెల్లుబాటు అయ్యే/చెల్లని వ్యాఖ్యలు, బాడీ సరిపోలకపోవడం; Python (44 పరీక్షలు) మరియు [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ఐచ్ఛిక APIM విధానాన్ని ప్రత్యక్ష గేట్‌వేపై వర్తింపజేయలేదు (ధృవీకరించబడలేదు; చెల్లింపు వనరులు లేవు) |
| SSE ప్రతిస్పందన పడిపోవడం, మళ్లీ ప్రయత్నాలు | ఉపరితలం | OK | గేట్‌వేలో ప్రతిస్పందన పడిపోయే పరీక్షలు (కొత్త అభ్యర్థన IDతో రైట్ మళ్లీ జరగదు); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [రియల్‌టైమ్ ట్రేస్‌లు](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | రియల్‌టైమ్ ట్రేస్‌లలో ఇన్-మెమరీ ట్రాన్స్‌పోర్ట్‌లు ఉపయోగిస్తారు |
| Subscriptions వర్సెస్ అభ్యర్థన నోటిఫికేషన్‌లు | ఉపరితలం | OK | [పాఠం 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, subscription ID, sever చేసి మళ్లీ listen చేయడం, `test_graceful_close_then_relisten_and_refetch`; [వైర్ రికార్డర్](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python మాత్రమే |
| క్యాష్ ఫీల్డ్‌లు, స్థిరమైన tools క్రమం | OK | OK | 3.17 చెక్‌లు; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | ఏదీ లేదు |
| ప్రైవేట్ క్యాష్, పేజినేషన్, prompt-cache ఆర్థికత | ఉపరితలం | OK | [క్యాషింగ్ ల్యాబ్](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: cold/warm/expired లెక్కలు, వేర్వేరు కర్సర్‌లు, caller మార్పు, ఒక `listChanged` ఇన్వాలిడేషన్; MRTR ఎప్పుడూ క్యాష్ చేయబడదు; prompt-prefix స్థిరత్వాన్ని విడిగా కొలుస్తారు); [TypeScript పోర్ట్](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix స్థిరత్వాన్ని provider cache hitsలో కాకుండా బైట్‌లలో కొలుస్తారు |
| వనరులు మరియు రిజర్వ్ చేయబడిన లోపాలు | OK | OK | లోపాల శీఘ్ర సూచన [2026-07-28 గైడ్‌లో](../01-CoreConcepts/mcp-2026-07-28.md) కవర్ చేస్తుంది `-32021`, పాత-సర్వర్ `-32002` మరియు రిజర్వ్ చేయబడిన పరిధిని | ఏదీ లేదు |
| తొలగించిన పద్ధతులు మరియు నిలిపివేయబడిన Logging | OK | OK | సూచన కార్డులో లాగ్-స్థాయి గమనిక; `ping` మరియు `logging/setLevel` తిరిగి ఇవ్వండి `404` తో `-32601` లో [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ఏదీ లేదు |
| MCP హాప్‌లో ట్రేస్ ప్రచారం | లోతులేని | OK | W3C `traceparent`/`tracestate`/`baggage` గేట్‌వే పరీక్షల్లో ధృవీకరణలు; రెండు ప్రక్రియల్లో పరస్పర సంబంధం కలిగిన ట్రేస్‌లు [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ఎగుమతిదారు బ్యాకెండ్ ఏదీ అమలు చేయబడదు |
| MRTR మరియు `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) తెలియని విలువను తిరస్కరిస్తుంది; “లేనిది అంటే పూర్తిగా ఉంది” అనేది మునుపటి పీర్‌లకే వర్తిస్తుంది | ఏదీ లేదు |
| URL-మోడ్ ఎలిసిటేషన్ | లోతులేని | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ఖచ్చితమైన గమ్యస్థానం, సమ్మతి, ముందస్తు పొందిక లేదు, ఫ్రేమ్‌లలో రహస్యాలు లేవు, ఫలితం కోసం మళ్లీ ప్రయత్నించడం, `elicitation/complete`; Java సమానత్వం [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | బ్రౌజర్ ఏదీ ప్రారంభించబడదు; గమ్యస్థానం లూప్‌బ్యాక్ ఫిక్చర్ |
| Roots/సామీప్లింగ్‌ను అనుకూలత భావనలుగా | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) దాని URL మరియు దారి మళ్లింపును అలాగే ఉంచుతుంది; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) స్పష్టమైన ఆర్గ్యుమెంట్‌లతో ప్రారంభమవుతుంది; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “మోడల్‌ను నేరుగా కాల్ చేయండి” | ఏదీ లేదు |
| సాధారణ ఎక్స్‌టెన్షన్ చర్చలు | లోతులేని | OK | లో ఎక్స్‌టెన్షన్‌తో మరియు లేకుండా ఒకే అభ్యర్థన [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) మరియు [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA మద్దతు-లేని ప్రత్యామ్నాయం | ఏదీ లేదు |
| ఎక్స్‌టెన్షన్ విడుదల విధానం | పాతది | OK | ప్రయోగాత్మకం, బీటా మరియు స్థిరం; అలాగే ప్యాకేజ్, వైర్, హోస్ట్ మద్దతు మధ్య తేడాలు [2026-07-28 గైడ్‌లో](../01-CoreConcepts/mcp-2026-07-28.md) | ఏదీ లేదు |
| అసింక్ టాస్క్‌లు | లోతులేని | OK | [టాస్క్‌ల ప్రయోగశాల](../05-AdvancedTopics/mcp-tasks/README.md): స్వచ్ఛందంగా ప్రారంభించడం, తక్షణం వర్సెస్ టాస్క్, పునఃప్రారంభం, జిట్టర్‌తో పోలింగ్, `tasks/update`, తుది ఫలితం, రద్దు ఉద్దేశం, తప్పు కాలర్; Python (21 పరీక్షలు) మరియు C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | టాస్క్‌ల స్పెసిఫికేషన్ ఇక్కడ పిన్ చేయబడింది `ext-tasks@cc9aaac`; TypeScript లేదా Rust టాస్క్‌ల ప్రయోగశాల లేదు |
| MCP యాప్‌లు | OK | OK | లో UI లేని హోస్ట్‌తో పోలిక [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ఏదీ లేదు |
| ఎంటర్‌ప్రైజ్ నిర్వహిత ప్రామాణీకరణ మరియు M2M ఎక్స్‌టెన్షన్ | లేదు | OK | [ఎంటర్‌ప్రైజ్ ఐచ్ఛిక అంశం](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ఏడు HTTP ట్రాన్స్‌క్రిప్ట్‌లు, Python (33 పరీక్షలు) మరియు TypeScript (13); మూడు వేర్వేరు ప్రేక్షక వర్గాలు, తప్పు ప్రేక్షకుడిని తిరస్కరించడం మరియు మద్దతు లేనప్పుడు ప్రత్యామ్నాయం | స్థానిక ఇష్యూయర్‌లు మాత్రమే: నిజమైన Entra మరియు Okta, SAML అసర్షన్‌లు మరియు ఫిక్చర్‌లోని `server/discover` ధృవీకరించబడలేదు |
| స్కిల్స్, సర్వర్ కార్డ్‌లు, ఈవెంట్‌లు | లేదు | OK | [పోలిక పేజీ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) దశ మరియు తేదీతో; ఇందులో ఒక పరిమిత ఐచ్ఛిక అంశం [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 పరీక్షలు); కార్డ్ మరియు స్కిల్ తనిఖీలు [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | స్కిల్స్ హోస్ట్ వైపు మాత్రమే పరీక్షించబడతాయి |
| OAuth, వనరుల మెటాడేటా, CIMD/DCR | OK | OK | నమోదు క్రమం ఇందులో పేర్కొనబడింది [భద్రత](../02-Security/README.md); DCR ప్రత్యామ్నాయ పరీక్షను అలాగే ఉంచారు | ఏదీ లేదు |
| RFC 9207 మిక్స్-అప్ తనిఖీలు | OK | OK | పాఠం దీనికి లింక్ చేస్తుంది `flow.test.ts` కేసును, మూడు ఇష్యూయర్‌ల పేర్లను పేర్కొంటుంది | ఏదీ లేదు |
| స్కోప్‌లు మరియు అధిక స్థాయి ప్రాప్యత | లోతులేని | OK | స్కోప్‌ల కలయిక, పరిమిత మళ్లీ ప్రయత్నాలు, నిరాకరణలో ఉన్న ప్రాప్యత అలాగే ఉంటుంది: గేట్‌వే అధిక-స్థాయి ప్రాప్యత పరీక్షలు | PKCE బ్రౌజర్ ప్రవాహం లేదు (ధృవీకరించబడలేదు) |
| రిఫ్రెష్ టోకెన్‌లు మరియు పాత్-ఆధారిత ఇష్యూయర్ గుర్తింపు | లోతులేని | OK | ఎంటర్‌ప్రైజ్ పరీక్షల్లో పాత్ ఉన్న ఇష్యూయర్ గుర్తింపు క్రమం మరియు తిరస్కరించిన రిఫ్రెష్ టోకెన్; ఏదీ ప్రాప్యతను విస్తరించదు | ఏదీ లేదు |
| టోకెన్ పాస్‌త్రూ, డిప్యూటీ, SSRF, హ్యాండిల్ దొంగతనం | OK | OK | ఆధునిక ఎండ్‌పాయింట్‌ల కోసం “స్టేట్-హ్యాండిల్ హైజాకింగ్” [భద్రత](../02-Security/README.md) | ఏదీ లేదు |
| టూల్ విషపూరితం, చొప్పించిన టూల్ అవుట్‌పుట్, సరఫరా గొలుసు | లోతులేని | OK | ఆఫ్‌లైన్ గేట్ ఇక్కడ ఉంది [కనుగొనడం-వర్సెస్-విశ్వసించడం](../06-CommunityContributions/discover-vs-trust/README.md): మారిన వివరణకు కొత్త ఆమోదం అవసరం, అవుట్‌పుట్ డేటాగానే ఉంటుంది; టూల్-రూపకల్పన తనిఖీలు | ఏదీ లేదు |
| రిజిస్ట్రీ/గుర్తింపు/ప్రచురణ | లోతులేని | OK | స్థానిక `server.json` పిన్ చేసిన స్కీమాకు అనుగుణంగా ధృవీకరించబడింది; ప్యాకేజ్ గుర్తింపు మరియు నేమ్‌స్పేస్ సరిపోల్చబడ్డాయి; పబ్లిక్ సమర్పణ లేదు | ఏదీ లేదు |
| ఇన్‌స్పెక్టర్, కాంట్రాక్ట్‌లు మరియు రిగ్రెషన్ | లోతులేని | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) ఇప్పుడు SDK క్లయింట్‌కు అవసరమైన 32 సందర్భాలు మరియు ఫిక్చర్ సర్వర్‌కు అవసరమైన 37 సందర్భాలు, నిల్వ చేసిన వైర్ రికార్డ్‌లు, రెండు పాత్రలకూ ఖచ్చితమైన వైఫల్యానికి సంబంధించిన ప్రతికూల నియంత్రణలు ఉన్నాయి; [తదుపరి ఫలితాలు](#conformance-follow-up-december-5) | కానానికల్ సర్వర్ 29 తనిఖీలను ఈ లేబుల్‌తో కొనసాగిస్తుంది `not implemented in lesson scope`; ఫిక్చర్‌కు వచ్చిన స్వచ్ఛమైన ఫలితం దానికి ధృవీకరణ ఇవ్వదు. అప్‌స్ట్రీమ్ క్లయింట్ మాక్‌లో ఒకటి స్పష్టంగా పాతది; ఈ డ్రైవర్ మద్దతు ఇవ్వని సమాచారాత్మక సందర్భాలు ఏడు ఉన్నాయి. Inspector 2.17.0 ఇప్పటికీ ధృవీకరించబడలేదు |
| స్కేల్-అవుట్, సర్వర్‌లెస్ మరియు ఖర్చు/లేటెన్సీ | లోతులేని | OK | [రెండు-రెప్లికా ప్రయోగశాల](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): వేర్వేరు ప్రక్రియలు, షేర్డ్ స్టోర్, రీసైకిల్ చేసిన రెప్లికా, లేటెన్సీ మరియు పరస్పర సంబంధం ఉన్న ట్రేస్‌లు (7 పరీక్షలు) | ACA డిప్లాయ్‌మెంట్ ఐచ్ఛిక అంశం; అమలు చేయలేదు (ధృవీకరించబడలేదు; చెల్లింపు) |
| టూల్ రూపకల్పన మరియు నిర్మిత ఫలితాలు | లోతులేని | OK | [టూల్ రూపకల్పన](../08-BestPractices/tool-design/README.md) (37 పరీక్షలు): అర్రే మరియు స్కేలర్ అవుట్‌పుట్‌లు, స్కీమా వైఫల్యం, పరిమిత కూర్పు, స్థానికంగా మాత్రమే `$ref` | మోడల్ టూల్ ఎంపిక ప్రత్యక్ష మోడల్‌ను కాక, నిర్ణీత స్టబ్‌ను ఉపయోగిస్తుంది |
| ఖాళీ పేజినేషన్ కర్సర్ | OK | OK | ఖాళీ మరియు ఇవ్వని కర్సర్‌లను వేరువేరుగా పరీక్షించారు [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ఏదీ లేదు |
| భాషల మధ్య మైగ్రేషన్ | అస్థిరమైనది | OK | ఒక [షేర్డ్ వైర్ ట్రాన్స్‌క్రిప్ట్](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [కార్డ్‌లు](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ప్రతి భాషకు; [సామర్థ్య మ్యాట్రిక్స్](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) తో [తేదీతో ఉన్న Learn క్యాప్చర్‌లు](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) మరియు మద్దతు లేదని ఆశించిన ఆధునిక ప్రోబ్ | Go మరియు Ruby కేవలం సూచన గమనికలు మాత్రమే; Foundry హోస్ట్ చేసిన రివిజన్‌లు ఇప్పటికీ ధృవీకరించబడలేదు |
| సహకారుల మార్గదర్శకం మరియు ఆధారాల తాజాదనం | పాతది | OK | [AGENTS.md](../AGENTS.md) 00–12, C# 2.4.1 వరుస మరియు స్పష్టమైన అధిగమింపు నియమాన్ని ఉపయోగిస్తుంది | ఏదీ లేదు |

## నియమబద్ధమైన తనిఖీ జాబితా కవరేజ్

| తనిఖీ జాబితా అంశం | పాఠం | పరీక్ష | ఫలితం |
| --- | --- | --- | --- |
| M1 సెషన్‌లు లేవు; హ్యాండిల్‌లు ప్రామాణీకరణ కావు | [3.17](../03-GettingStarted/17-stateless-core/README.md), [భద్రత](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (కాలర్ B, కాలర్ A యొక్క హ్యాండిల్‌తో తిరస్కరించబడ్డారు); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | పరీక్షించబడింది |
| M2 initialize లేదు; ప్రతి అభ్యర్థనకు `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [మొదటి సర్వర్](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | పరీక్షించబడింది |
| M3 `server/discover`; stdio ప్రోబ్ నియమాలు | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) మరియు పోర్ట్‌లు | పరీక్షించబడింది |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | పరీక్షించబడింది (Python) |
| M5 లేదు `ping`/`logging/setLevel`; ప్రతి అభ్యర్థనకు `logLevel` | [2026-07-28 గైడ్](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | పరీక్షించబడింది |
| M6 టాస్క్‌లు స్వచ్ఛందం; పొందండి/నవీకరణ/రద్దు | [టాస్క్‌ల ప్రయోగశాల](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | పరీక్షించబడింది |
| M7 MRTR `input_required`, కొత్త ID, అపారదర్శకమైన పరిమిత స్థితి | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | పరీక్షించబడింది |
| M8 `resultType`; తెలియనిది తిరస్కరించబడుతుంది; పాత పీర్‌లకే లేనిది వర్తిస్తుంది | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | పరీక్షించబడింది |
| M9 SSE పునఃప్రారంభం లేదు; కొత్త ID; యాప్-స్థాయి రీప్లే భద్రత | [గేట్‌వే ప్రయోగశాల](../05-AdvancedTopics/mcp-gateway-policy/README.md), [సైడ్‌కార్‌లు](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | పరీక్షించబడింది |
| m1 ఎక్స్‌టెన్షన్ చర్చలు | [టాస్క్‌ల ప్రయోగశాల](../05-AdvancedTopics/mcp-tasks/README.md), [బీటా ఐచ్ఛిక అంశం](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | పరీక్షించబడింది |
| m2 W3C ట్రేస్ కీలు ఇందులో `_meta` | [గేట్‌వే ప్రయోగశాల](../05-AdvancedTopics/mcp-gateway-policy/README.md), [రెండు రెప్లికాలు](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | పరీక్షించబడింది |
| m3 నిర్ణీత `tools/list` క్రమం | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | పరీక్షించబడింది |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ఆధారాలు కావు | [గేట్‌వే ప్రయోగశాల](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | పరీక్షించబడింది |
| m5 `ttlMs`/`cacheScope`; ప్రైవేట్ కాష్‌లు; TTL అనేది పోలింగ్ కాదు | [క్యాషింగ్ ప్రయోగశాల](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | పరీక్షించబడింది |
| m6 వనరు లేదు `-32602`; పాతదాన్ని అంగీకరించండి `-32002` | [2026-07-28 గైడ్](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` పరీక్షించబడింది; అంగీకరించడం `-32002` బోధించబడుతుంది (పాత వనరు సర్వర్ ఫిక్చర్ లేదు) |
| m7 RFC 9207 `iss` | [భద్రత](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; ఎంటర్‌ప్రైజ్ పరీక్షలు | పరీక్షించబడింది |
| m8 DCR `application_type` | [భద్రత](../02-Security/README.md), [ఎంటర్‌ప్రైజ్ ట్రాన్స్‌క్రిప్ట్ 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR పరీక్ష; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | పరీక్షించబడింది |
| m9 ఇష్యూయర్ ఆధారంగా కీలకీకరించిన క్రెడెన్షియల్‌లు | [భద్రత](../02-Security/README.md) | `flow.test.ts`; ఎంటర్‌ప్రైజ్ Python మరియు TypeScript పరీక్షలు | పరీక్షించబడింది |
| m10 JSON Schema 2020-12; ఏ JSON విలువైనా; నెట్‌వర్క్ లేదు `$ref`; పరిమిత కూర్పు | [సాధన రూపకల్పన](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 అవుట్‌పుట్-స్కీమా పరీక్షలు | పరీక్షించబడింది |
| m11 లేదు `elicitation/complete`; సున్నితమైన ఇన్‌పుట్ కోసం URL మోడ్ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | పరీక్షించబడింది |
| m12 లోపాల కేటాయింపు | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` గేట్‌వే, `-32021` Tasks, `-32022` 3.17 | పరీక్షించబడింది; “ఎప్పుడూ పంపవద్దు `-32002` లేదా `-32042`” అని బోధించబడుతుంది |
| D1 మూలాలు, నమూనా సేకరణ, ప్రోటోకాల్ లాగింగ్ | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | పునఃస్థాపనల పరీక్షలు జరిగాయి: స్పష్టమైన హ్యాండిల్ నిరాకరణ `test_advanced.py`లో; ప్రతి అభ్యర్థనకు `logLevel` లో [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | పునఃస్థాపనలు పరీక్షించబడ్డాయి; 2027-07-28 అర్హత తేదీ బోధించబడుతుంది, తొలగింపు హామీ కాదు |
| D2 పాత HTTP+SSE | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | పాత బేర్ `404` లో `05-AdvancedTopics/tests/conftest.py` | పరీక్షించబడింది |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ఏదీ లేదు | బోధించబడింది: ప్రస్తుతం ఏ నమూనా కూడా Sampling‌ను పంపదు |
| D4 DCR అనుకూలత కోసమే | [భద్రత](../02-Security/README.md) | DCR ఫాల్‌బ్యాక్ పరీక్ష ఉంచబడింది | పరీక్షించబడింది |
| PR 2710 సంఖ్యా పరిమితులు | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | ఏదీ లేదు | రన్‌టైమ్‌లో కనిపించే మార్పులేని స్కీమా జనరేటర్ పరిష్కారంగా బోధించబడింది |
| SEP-2596 జీవితచక్రం, SEP-1850 ప్రక్రియ | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | ఏదీ లేదు | RPCలుగా కాకుండా ప్రక్రియగా బోధించబడింది |
| SEP-2207 రిఫ్రెష్ టోకెన్లు | [ఎంటర్‌ప్రైజ్ ఐచ్ఛికాంశం](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | రిఫ్రెష్ టోకెన్ పరీక్ష నిరాకరించబడింది | పరీక్షించబడింది |
| SEP-2350 స్కోప్ కూడిక | [గేట్‌వే ల్యాబ్](../05-AdvancedTopics/mcp-gateway-policy/README.md) | అధిక-స్థాయి అనుమతి పరీక్షలు | పరీక్షించబడింది |
| SEP-2351 AS మెటాడేటా క్రమం | [ఎంటర్‌ప్రైజ్ ఐచ్ఛికాంశం](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | పాత్‌తో కూడిన ఇష్యూయర్ పరీక్ష | పరీక్షించబడింది |
| PR 2463 జాబితా = అధీకృత సమితి; ఖాళీగా ఉండవచ్చు | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md), [క్యాషింగ్ ల్యాబ్](../04-PracticalImplementation/caching/README.md) | లో కాలర్ మార్పు `test_caching.py` | బోధించబడింది; ప్రతి కాలర్‌కు సంబంధించిన జాబితాలు పరీక్షించబడతాయి, ఖాళీ అధీకృత జాబితా మాత్రం కాదు |
| పేజినేషన్: ఖాళీ కర్సర్, ఒక స్కోప్, జిట్టర్/బ్యాక్‌ఆఫ్ | [పేజినేషన్](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | పరీక్షించబడింది |
| రద్దు మరియు HTTP ఫ్రేమింగ్ | [ప్రోటోకాల్ ఫీచర్లు](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ఖాళీ) | పరీక్షించబడింది |
| SSE కీప్-అలైవ్‌లు, `X-Accel-Buffering: no` | [ప్రోటోకాల్ ఫీచర్లు](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | పరీక్షించబడింది |
| stdio జీవితకాలం, షట్‌డౌన్, అభ్యర్థన-ID ప్రత్యేకత | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [రియల్‌టైమ్](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin మూసివేత పరీక్షలు; అభ్యర్థన-ID పరీక్ష [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | పరీక్షించబడింది |
| ఫారమ్‌లలో రహస్యాలు ఉండవు; Roots అమలును నిర్బంధించవు; completions గరిష్ఠంగా 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ఫ్రేమ్‌లో రహస్యాల పరీక్షలు `test_url_mode.py` | ఫారమ్‌లు పరీక్షించబడ్డాయి; 100 పరిమితి బోధించబడుతుంది (ఏ కోర్సు నమూనాలోనూ completion అమలు చేయబడలేదు) |
| SEP-2484 ఒక SEP గేట్ | [Conformance README](../.github/conformance/README.md) | ఏదీ లేదు | బోధించబడింది |
| విస్తరణ: Apps (స్థిరమైనది) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ఇప్పటికే ఉన్న Apps హోస్ట్ ప్రాజెక్ట్ | UI లేని హోస్ట్‌తో పోల్చి బోధించబడింది |
| విస్తరణ: EMA, Client Credentials (స్థిరమైనది) | [ఎంటర్‌ప్రైజ్ ఐచ్ఛికాంశం](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | పరీక్షించబడింది (స్థానిక ఇష్యూయర్‌లు) |
| విస్తరణ: Tasks (బీటా) | [Tasks ల్యాబ్](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` టాస్క్ ID; cancel అనేది completion కాదు | పరీక్షించబడింది |
| విస్తరణ: Skills, Server Cards, Events (బీటా) | [పోలిక పేజీ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | పరీక్షించబడింది (ఐచ్ఛికాంశం) |
| విస్తరణ: ప్రయోగాత్మకం | [పోలిక పేజీ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ఏదీ లేదు | బోధించబడింది: రివిజన్‌లను స్థిరపరచాలి; ఐచ్ఛికాంశాలకే పరిమితం |

## మార్పుల సారాంశం

| సంక్షిప్త విభాగం | అంశం | ఏమి మారింది | ఫైళ్లు | పరీక్షలు | ఫలితం |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | లోపం 1: ప్రైవేట్ క్యాషింగ్ | రెండు ప్రిన్సిపాల్‌ల క్యాష్ క్లయింట్; ఒక `listChanged` చెల్లుబాటు రద్దు; MRTR ఎప్పుడూ క్యాష్ చేయబడదు | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ఉత్తీర్ణం |
| §1, §6.2 | లోపం 2: వినడం, తిరిగి పొందడం | పట్టుబడిన రెండు స్ట్రీమ్‌లు, మళ్లీ వినడం, ఆపరేషన్ కీతో కూడిన పాఠం 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ఉత్తీర్ణం |
| §1, §6.3 | లోపం 3: స్థిరమైన Tasks | Python, C భాషల్లో Tasks ల్యాబ్# (2.4.1 Tasks ప్యాకేజ్) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ఉత్తీర్ణం |
| §1, §6.5 | లోపం 4: గేట్‌వే | `x-mcp-header` మిరరింగ్, ప్రామాణీకరించిన విధానం, అధిక-స్థాయి అనుమతి, W3C ట్రేస్ | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | ఉత్తీర్ణం |
| §1, §6.7 | లోపం 5: మైగ్రేషన్ గేట్ | ఐదు భాషల్లో స్థిరపరచిన పీర్‌లతో పాఠం 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | ఉత్తీర్ణం |
| §2 | SDK మైగ్రేషన్ కార్డులు | TypeScript, Python, C#, Rust, Java కార్డులు; Go/Ruby సూచన గమనిక; శ్రేణి, టూలింగ్ గమనికలు | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | పాఠం 3.20 సూట్‌లు | ఉత్తీర్ణం |
| §2, §4 | C# 2.4.1 | రిగ్రెషన్ రన్‌ల తర్వాత పిన్‌లు 2.4.0 నుంచి మార్చబడ్డాయి; Tasks ప్యాకేజ్ జోడించబడింది | `.csproj` మాడ్యూల్‌లు 03–05 కింద ఉన్న ఫైళ్లు | NuGet సూట్‌లు | ఉత్తీర్ణం |
| §3 | లోపాల మ్యాట్రిక్స్ వరుసలు | మిగిలిన గమనికలతో సహా మొత్తం 36 వరుసలు ఇప్పుడు సరైన స్థితిలో ఉన్నాయి | చూడండి [లోపాల మ్యాట్రిక్స్](#updated-gap-matrix) | జాబితా ప్రకారం | ఉత్తీర్ణం |
| §4 | 3.18 సిద్ధత ప్రోబ్ | ప్రోబ్ నిజమైన ప్రతిస్పందన కోసం వేచి ఉంటుంది; ఎలాంటి అసర్షన్‌ను బలహీనపరచలేదు | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 రన్ | ఉత్తీర్ణం |
| §4 | Java, Rust సమానత్వం | కోర్ మాత్రమే కలిగిన Java 3.17/3.18 ఫిక్చర్‌లు, Java 3.20 పాత-పీర్ పోర్ట్; Discover ఎంపికతో Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven, Cargo సూట్‌లు | ఉత్తీర్ణం |
| §4 | హోస్ట్ చేసిన సేవల పరిమితులు | హోస్ట్ చేసిన ఎండ్‌పాయింట్ రివిజన్ ధృవీకరించబడలేదని Foundry పేజీలు పేర్కొంటాయి | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ఏదీ లేదు (వచనం) | పూర్తయింది |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | పాత నావిగేషన్ లేబుల్‌లు తొలగించబడ్డాయి, URLలు అలాగే ఉంచబడ్డాయి; జీవితచక్ర వాక్యాలు తిరిగి రాయబడ్డాయి | పాఠం READMEలు | ఏదీ లేదు (వచనం) | పూర్తయింది |
| §5 | రియల్‌టైమ్, సైడ్‌కార్‌లు | “తర్వాత మళ్లీ అడుగు”, “మారినప్పుడు నాకు చెప్పు”, “ఎలా సాగుతోందో చెప్పు” పక్కపక్కన; ఒక్కో దానికి ఒక వైఫల్య ట్రేస్ | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ఉత్తీర్ణం |
| §6.4 | URL-మోడ్ సమ్మతి | ఫారమ్ వర్సెస్ URL మోడ్, ఖచ్చితమైన గమ్యస్థానం, సమ్మతి, ముందస్తు పొందడం లేదు, ఫలితం కోసం మళ్లీ ప్రయత్నించడం | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ఉత్తీర్ణం |
| §6.6 | Discover అనేది నమ్మకం కాదు | Registry, Server Cards, `server/discover` మరియు `tools/list` పోల్చబడ్డాయి; స్థానిక `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ఉత్తీర్ణం |
| §6.8 | ఎంటర్‌ప్రైజ్ ఐచ్ఛికాంశం | వినియోగదారు ప్రతినిధిత్వం, M2M, EMA ID-JAG, మూడు ఆడియెన్స్‌లు, ఫాల్‌బ్యాక్ | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | ఉత్తీర్ణం |
| §6.9 | రెండు ప్రతిరూపాలు | వేర్వేరు ప్రాసెస్‌లు, భాగస్వామ్య స్టోర్, తిరిగి వినియోగించిన ప్రతిరూపం, లేటెన్సీ, ట్రేస్‌లు | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ఉత్తీర్ణం; ACA ధృవీకరించబడలేదు |
| §3 | సాధన రూపకల్పన | నిర్మిత ఫలితాలు, స్కీమా భద్రత | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ఉత్తీర్ణం |
| §3 | బీటా విస్తరణలు | దశ-లేబుల్‌తో పోలిక, ఒక Events ఐచ్ఛికాంశం | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ఉత్తీర్ణం |
| §3, §7 | కన్ఫార్మెన్స్ గేట్ | పిన్ చేసిన క్లయింట్, సర్వర్ సూట్‌లు; నెగటివ్ కంట్రోల్‌లు; స్ట్రీమింగ్/గుర్తింపు/కేనానికల్ సర్వర్‌లో మూలాన్ని సరిచేయడం | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [గేట్‌వే](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 క్లయింట్ సందర్భాలు, 37 ఫిక్చర్-సర్వర్ సందర్భాలు, రెండు నెగటివ్ కంట్రోల్‌లు, గేట్‌వే రిగ్రెషన్ పరీక్షలు | ఫిక్చర్ విజయవంతంగా పూర్తవుతుంది; పాఠ నమూనాలో స్పష్టంగా పరిధి నిర్దేశించిన 29 ప్రాథమిక తనిఖీలు అలాగే ఉంటాయి |
| §7 తర్వాత | తేదీతో కూడిన రిమోట్ పరిశీలనలు | జూలైలో తిరస్కరించబడిన discovery ప్రోబ్‌ను, స్వతంత్రంగా ఎంచుకున్న పాత కనెక్షన్ 2025-06-18ను ఒప్పందం చేసుకున్నదాన్ని రికార్డ్ చేసింది; ఆధారాలు లేదా టూల్ కాల్‌లు లేవు | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ఐదు `RemoteObservationTests` 25-పరీక్షల మైగ్రేషన్ సూట్‌లో; స్థానిక పీర్‌లు, నిల్వ చేసిన ఫ్రేమ్‌లు మాత్రమే | ఉత్తీర్ణం; జూలైలో రిమోట్ మద్దతు ఉందని ఎలాంటి వాదన లేదు |
| §8 | కవరేజ్ | ప్రతి చెక్‌లిస్ట్ అంశానికి మ్యాపింగ్ ఉంది | చూడండి [కవరేజ్](#coverage-of-the-normative-checklist) | జాబితా ప్రకారం | పూర్తయింది |
| §0.7 | కాంట్రిబ్యూటర్ మార్గదర్శకం | 00–12 పరిధి, తేదీతో కూడిన SDK పట్టిక, భర్తీ నియమం | [AGENTS.md](../AGENTS.md), [మార్పుల చరిత్ర](../changelog.md) | ఏదీ లేదు (వచనం) | పూర్తయింది |
| §10 | కలెక్షన్ పరిష్కారం | బేర్ `pytest` మాడ్యూల్ 05లో ఉంటే మాడ్యూల్ సూట్ మాత్రమే నడుస్తుంది | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 విజయవంతం | ఉత్తీర్ణం |

## పూర్తయినదానికి రోడ్‌మ్యాప్ నిర్వచనాలు

| దశ | పూర్తయినదానికి నిర్వచనం | స్థితి |
| --- | --- | --- |
| ఇప్పుడు | అభ్యాసకుడి మార్గంలో సార్వత్రిక హ్యాండ్‌షేక్ లేదా మొదటి-కాల్ వాదన లేదు | పూర్తయింది: Inspector, క్లయింట్ పాఠాలు తిరిగి రాయబడ్డాయి; భాగస్వామ్య ట్రాన్స్‌క్రిప్ట్ పంపుతుంది `tools/list` మొదటి |
| ఇప్పుడు | కీలు ప్రిన్సిపాల్‌ల మధ్య దాటితే క్యాష్ పరీక్ష విఫలమవుతుంది | పూర్తయింది: `test_caching.py` విభజన, కాలర్-మార్పు పరీక్షలు |
| ఇప్పుడు | CI ఖచ్చితమైన అప్‌స్ట్రీమ్ వెర్షన్, రివిజన్, సందర్భాన్ని పేర్కొంటుంది; నెగటివ్ ఫిక్చర్ జాబ్ విఫలమయ్యేలా చేస్తుంది | పూర్తయింది: `conformance.yml` వెర్షన్, రివిజన్, అవసరాల సమితిని పిన్ చేస్తుంది; `broken_server.py` విఫలమవుతుంది `sep-2575`. [GitHub Actions ఆధారం](#observed-github-actions) పేర్కొన్న రివిజన్ వద్ద |
| ప్రస్తుతం | .NET ప్యాచ్ మూల్యాంకనం చేయబడింది | పూర్తయింది: 2.4.1 సమీక్షించబడింది, పిన్‌లు నవీకరించబడ్డాయి |
| తదుపరి | రెండు వేర్వేరు స్ట్రీమ్‌లు రికార్డ్ చేయబడ్డాయి | పూర్తయింది: 3.19 వైర్ రికార్డర్ |
| తదుపరి | క్లయింట్ రీస్టార్ట్ అయినా ఒక టాస్క్ కొనసాగుతుంది; opt-in లేకుండా Tasks ఉపయోగించబడవు | పూర్తయింది: `test_tasks.py` |
| తదుపరి | హెడర్/బాడీ స్థిరత్వం మరియు గుర్తింపు ధృవీకరించబడ్డాయి | పూర్తయింది: గేట్‌వే పరీక్షలు |
| తదుపరి | ఏ పరీక్షకూ ప్రొడక్షన్ ఆధారాలు అవసరం లేదు | పూర్తయింది: స్థానిక ఇష్యూయర్‌లు, లూప్‌బ్యాక్ పీర్‌లు, ఫ్రీజ్ చేసిన డేటా మాత్రమే |
| తర్వాత | ప్రతి సెల్‌కు ఆధారాలతో కూడిన సామర్థ్యాల మ్యాట్రిక్స్ లేదా UNVERIFIED కారణం | పూర్తయింది: [సామర్థ్యాల మ్యాట్రిక్స్](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| తర్వాత | తేదీతో కూడిన రిమోట్ పరిశీలనలు | పబ్లిక్ Learn ఎండ్‌పాయింట్‌కు పూర్తయింది: [UTC తేదీతో కూడిన ఫ్రేమ్‌లు మరియు పునరుత్పత్తి](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ఆశించిన మద్దతులేని జూలై ప్రోబ్‌ను 2025-06-18 కేటలాగ్‌ నుంచి వేరు చేయండి. Foundry మరియు ఇంటరాక్టివ్ హోస్ట్‌లు ఇప్పటికీ UNVERIFIED |
| తర్వాత | ప్రచురణ తర్వాత Beta ఎక్స్‌టెన్షన్‌లను, మార్చి 2027 లక్ష్యాన్ని మళ్లీ తనిఖీ చేయండి | బ్రీఫ్ కోరినట్లుగా, ట్యాగ్ చేసిన స్థిరమైన రివిజన్ అందుబాటులోకి వచ్చే వరకు వాయిదా వేయబడింది |

### సమన్వయపరిచిన అమలు ఆమోదం

Now-దశ సర్వర్ స్మోక్ గేట్ §3 సిఫార్సు మొత్తాన్ని కవర్ చేయలేదు. ఈ
తదుపరి చర్య సందర్భాన్ని పరిగణించే SDK క్లయింట్‌ను, అవసరమైన మొత్తం 32 క్లయింట్
సన్నివేశాలను, ప్రత్యేక క్లయింట్ CI జాబ్‌ను, భద్రపరిచిన ఫలితాలను అందిస్తుంది. ఈ
[అనుగుణత పరిమితులు](../.github/conformance/README.md#read-the-results-with-care)
ఇప్పటికీ పూర్తి ఫిక్చర్ కవరేజీని ప్రామాణిక బాస్కెట్ సర్వర్ నుంచి, అలాగే
మద్దతులేని సమాచార సన్నివేశాలను తప్పనిసరి వైఫల్యాల నుంచి వేరుగా ఉంచుతున్నాయి.

గతంలో తెరిచి ఉన్న అమలు అంశాలు వాటి కమిట్‌లు
మరియు అమలు ఆధారాలతో సరిపోల్చి సమన్వయపరచబడ్డాయి. వినియోగదారు అభ్యర్థన మేరకు అనువాదాల ట్రాకింగ్‌ను మినహాయించాం,
ఎందుకంటే అనువాదాలు ఆటోమేటిక్‌గా రూపొందించబడతాయి.

## పరిష్కరించని నిర్ణయాలు మరియు డిఫాల్ట్‌లు

నిర్వాహకులు ఈ డిఫాల్ట్‌లను నిర్ధారించాలి.

1. **తప్పనిసరి ఇంటర్‌ఆపరబిలిటీ గేట్:** Python మరియు TypeScript. ప్రామాణిక
   అనుగుణత లక్ష్యం lesson 3.17 Python సర్వర్.
2. **హామీ ఇచ్చిన ఎక్స్‌టెన్షన్‌లు:** Apps (స్థిరం) మరియు Tasks (బీటా). మిగతావన్నీ
   ఐచ్ఛికం.
3. **చెల్లింపు క్లౌడ్ డిప్లాయ్‌మెంట్:** ఐచ్ఛికం; మూల్యాంకనం చేసే ఫలితం కాదు.
4. **ప్రతి సెల్‌కూ హామీ లేదు:** Java ఎక్స్‌టెన్షన్ పరిమితులు, హోస్ట్ చేసిన రెండు
   మినహాయింపులు, Go మాడ్యూల్ లేకపోవడం—ఇవన్నీ సామర్థ్యాల మ్యాట్రిక్స్‌లో పేర్కొన్నాయి.
5. **అనుగుణత పిన్:** బ్రీఫ్‌లో v0.1.16 పేర్కొనబడింది; అది జూలై
   అవసరాల సమితికి ముందున్నది. గేట్ పిన్ చేస్తుంది `0.2.0-alpha.12` వద్ద `c37eec8` తో
   `--requirements 2026-07-28`. జూలై అవసరాల సమితిని కలిగి ఉన్న మొదటి స్థిర విడుదలతో దాన్ని భర్తీ చేయండి.
   జూలై సమితిని కలిగి ఉంటుంది.

### నిర్వాహకుల గమనికలు

- TypeScript, C# మరియు Rust `Auto` కి తిరిగి వెళ్తాయి `initialize` stdio తర్వాత
  `-32010`. ల్యాబ్‌లు ఆ డౌన్‌గ్రేడ్‌ను నిరోధిస్తాయి; ఈ రక్షణ సాధనలో భాగం,
  స్పెక్ నియమం కాదు. ఇంకా అప్‌స్ట్రీమ్ ఇష్యూ ఏదీ ఫైల్ చేయలేదు.
- కొన్ని lockfileలలో అంతర్గత npm ప్రాక్సీ `resolved` URLలలో కనిపిస్తుంది.
- Aspire మరియు Foundry నమూనాలు ఇప్పటికీ పాత MCP ప్యాకేజీలను ట్రాన్సిటివ్‌గా పొందుతున్నాయి.
- `openai==3.61.0` (అప్‌స్ట్రీమ్ Dependabot పిన్) బిల్డ్ మెషీన్‌కి ఉన్న
  మిర్రర్‌లో లేదు; మాడ్యూల్ 05 యొక్క CI ఇన్‌స్టాల్‌ను స్థానికంగా పునరుత్పత్తి చేయలేకపోయాం.
- markdownlint (డిఫాల్ట్ నియమాలు) బేస్
  కమిట్‌తో పోలిస్తే లైన్ పొడవు (MD013—ఇప్పటికే ఉన్న బేస్‌లైన్) మరియు ఒక MD034,
  `08-BestPractices/tool-design/README.md`లో తప్ప కొత్త నియమ ఉల్లంఘనలు ఏవీ చూపడం లేదు. ఆ ఒంటరి ఇమెయిల్‌ను ఉద్దేశపూర్వకంగా అలాగే ఉంచాం:
  `test_lesson_readme_lists_every_fixture_request` READMEలో ప్రతి ఫిక్చర్ అభ్యర్థన
  యథాతథంగా ఉందో తనిఖీ చేస్తుంది.

## UNVERIFIED అంశాలు

| అంశం | కారణం |
| --- | --- |
| Python 3.13.17తో స్థానిక Windows అమలులు | స్థానికంగా 3.13.14 మాత్రమే అందుబాటులో ఉంది; గమనించిన Linux వర్క్‌ఫ్లో 3.13.17 కోసం కాన్ఫిగర్ చేయబడింది |
| పబ్లిక్ npm మరియు PyPI రీస్టోర్‌లు | రీస్టోర్‌లకు అంతర్గత మిర్రర్ ఉపయోగించారు |
| క్లయింట్ గేట్‌లోని సమాచార సన్నివేశాలు | అమలు చేయని ఏడు ఎక్స్‌టెన్షన్/విడుదల తర్వాతి కేసులను మద్దతు లేనివిగా ఉంచారు; జూలై స్కోరింగ్‌లో చేర్చలేదు. తప్పనిసరి సన్నివేశాలను పరీక్షిస్తారు |
| Inspector 2.17.0 | ఇంటరాక్టివ్ బ్రౌజర్ సెషన్ అవసరం |
| APIM పాలసీ | అమలు చేయలేదు; దీనికి చెల్లింపు గేట్‌వే అవసరం |
| ACA రెండు-రెప్లికా డిప్లాయ్‌మెంట్ | ఐచ్ఛిక చెల్లింపు ఎంపిక |
| నిజమైన Entra లేదా Okta, SAML, PKCE బ్రౌజర్ ఫ్లో | రూపకల్పన ప్రకారం స్థానిక ఇష్యూయర్‌లు మాత్రమే |
| C కంపైలర్ అవసరమయ్యే స్థానిక Windows Rust నమూనాలు | స్థానిక మెషీన్‌లో కంపైలర్ లేదు; పేర్కొన్న రివిజన్‌లో వాటి నమూనా CI జాబ్‌లు Linuxలో విజయవంతమయ్యాయి |
| మాడ్యూల్ 10 AI Toolkit హోస్ట్ ఇంటిగ్రేషన్ | దాని ఆఫ్‌లైన్ నమూనా CI జాబ్ విజయవంతమైంది; అది నిజమైన AI Toolkit హోస్ట్‌ను పరీక్షించదు |
| Foundry హోస్ట్ చేసిన రివిజన్‌లు మరియు ఇంటరాక్టివ్-హోస్ట్ ఇంటర్‌ఆపరబిలిటీ | తేదీతో కూడిన రిమోట్ పరిశీలన పబ్లిక్ Learn ఎండ్‌పాయింట్‌ను, Python SDK క్లయింట్‌ను మాత్రమే కవర్ చేస్తుంది; టెనెంట్ ఎండ్‌పాయింట్, నిజమైన ఆధారం, Inspector లేదా VS Code ఉపయోగించలేదు |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` నిజమైన పీర్ నుంచి | సూట్ నేరుగా SDKని ఉపయోగిస్తుంది; ఆ లోపాలను పంపే ఫ్రీజ్ చేసిన పీర్ లేదు, కాబట్టి వాటిని స్టబ్ ట్రాన్స్‌పోర్ట్ కవర్ చేస్తుంది |
| దీనికి మించిన Tasks స్పెక్ `ext-tasks@cc9aaac` | Beta ఎక్స్‌టెన్షన్ మారవచ్చు |
| TypeScript లేదా Rust Tasks; Rust 3.18; Python కాని సబ్‌స్క్రిప్షన్‌లు | బ్రీఫ్‌లో అవసరమైన భాషల పరిధికి వెలుపల |

## అనువాదాల తదుపరి చర్య

వినియోగదారు అభ్యర్థన మేరకు మినహాయించాం: అనువాదాలు ఆటోమేటిక్‌గా రూపొందించబడతాయి.
అనువదించిన ఫైళ్లు లేదా అనువాద కాన్ఫిగరేషన్‌లో ఎలాంటి మార్పులు చేయలేదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->