# ఉత్పత్తి-సిద్ధత లోటు సంక్షిప్త నివేదిక: అమలు నివేదిక

ఈ పాఠం లక్ష్యంగా తీసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**నివేదిక తేదీ:** 2026-12-05.
**సంక్షిప్త నివేదిక:** "ప్రారంభకుల కోసం MCP: ప్రస్తుత కోర్సు ఉత్పత్తి వినియోగానికి సరిపోని అంశాలు",
దీనిని పరిశీలించినది `063e064` స్థిరమైన 2026-07-28 సవరణతో పోల్చి.
**బ్రాంచ్ ఆధారం:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**పరిధి:** మాడ్యూల్‌లు 00–12, రూట్ పత్రాలు, CIలోని ఆంగ్ల మూలాలు. కింద ఉన్న ఏ ఫైల్‌నూ
`translations/` లేదా `translated_images/` సవరించలేదు.

> [!NOTE]
> ఈ నివేదిక, ఇక్కడ విభేదించే రెండు చోట్ల
> [2026-07-28 వలస జాబితా](mcp-2026-07-28-migration.md) లోని
> లోటులపై ఉన్న ప్రకటనలను అధిగమిస్తుంది. ఆ జాబితాను తేదీతో కూడిన ఆడిట్ చరిత్రగా యథాతథంగా ఉంచాం.

## ఫలితాలను ఎలా చదవాలి

**లోటుగా ఉన్న క్లయింట్/సర్వర్ గేట్ ఇప్పుడు అమలులో ఉంది.** ప్రణాళికతో సరిపోలిక
డిసెంబర్ 5న చేసిన పరిశీలనలో, అసలు గేట్ సర్వర్లనే పరీక్షించిందని తెలిసింది. తదుపరి చర్యలో
అవసరమైన 32 అప్‌స్ట్రీమ్ క్లయింట్ దృశ్యాలన్నింటినీ, ఒక నెగటివ్ క్లయింట్‌నూ జతచేసి,
ఆధారాలను నిల్వ ఉంచాం. 36 మ్యాట్రిక్స్ వరుసలు, కింద పేర్కొన్న బోధనా/ఫిక్చర్
ప్రమాణాల ప్రకారం OK; ఇవి ఉత్పత్తి-సిద్ధత ధృవీకరణ కాదు. ఐదు ప్రామాణిక
సర్వర్ వైఫల్యాలు సరిచేశాం; **29 మాత్రం స్పష్టంగా అమలు చేయనివిగా
పాఠ పరిధిలో**.

- **పరీక్షించబడింది** అంటే, చెక్-ఇన్ చేసిన పరీక్ష ఆ ప్రవర్తనను పరీక్షించి, కింది
  పరిసరంలో ఉత్తీర్ణమైంది.
- **బోధించబడింది** అంటే, పాఠంలో నియమాన్ని వివరిస్తారు, కానీ కోర్సు నమూనాలో దానికి
  అమలు చేయదగిన ఉపరితలం లేదు. కారణం పేర్కొనబడింది.
- **ధృవీకరించబడలేదు** అంటే, కారణంతో పాటు అమలు చేయని చెక్.
- లోటు మ్యాట్రిక్స్‌లోని OK స్థితి, సంక్షిప్త నివేదిక సిఫారసు చేసిన చర్య
  చేపట్టి, దాని ఫిక్చర్ లేదా పరీక్ష ఉత్తీర్ణమైందని సూచిస్తుంది. కోర్సులోని ప్రతి
  అమలునూ ఇది ధృవీకరించదు.

## పరిసరం

| సాధనం | ఉపయోగించిన సంచిక | రిపాజిటరీ లక్ష్యం |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (బిల్డ్ యంత్రంలో అందుబాటులో లేదు; ఖచ్చితమైన ప్యాచ్‌పై ధృవీకరించబడలేదు) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| అప్‌స్ట్రీమ్ అనుగుణత | `@modelcontextprotocol/conformance@0.2.0-alpha.12` వద్ద `c37eec8` | చూడండి [అనుగుణత పిన్](#open-decisions-and-defaults) |

స్థానికంగా చేసిన అన్ని అమలు Windows 11లో జరిగాయి. ప్యాకేజీ పునరుద్ధరణలు అంతర్గత మిర్రర్‌ను ఉపయోగించాయి; కాబట్టి
పబ్లిక్ npm లేదా PyPI పునరుద్ధరణ ధృవీకరించబడలేదు.

పైన పేర్కొన్న స్థానిక పరిసరం, వీటికి భిన్నమైనది:
[గమనించిన GitHub Actions అమలులు](#observed-github-actions).
[తేదీతో కూడిన రిమోట్ పరిశీలనలు](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
అదే Python క్లయింట్‌ను, ఆధారాలు లేదా టూల్ కాల్స్ లేకుండా ఉపయోగించాయి.

## విభాగం 10 పునరుత్పత్తి

| కమాండ్ | ఫలితం |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 పరీక్షలు OK; localhost/127.0.0.1 Origin ఆమోదం, బాహ్య-Origin తిరస్కరణతో సహా |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 పరీక్షలు OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 ఉత్తీర్ణం |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 ఉత్తీర్ణం |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 ఉత్తీర్ణం |

రిమోట్ పరిశీలన మార్పుల తర్వాత, డిసెంబర్ 5న ఈ ఐదు కమాండ్‌లనూ మళ్లీ అమలు చేశాం.
loopback-Origin మార్పు తర్వాత, 3.17 ప్రోటోకాల్ పరీక్షలతో పాటు రెండు అప్‌స్ట్రీమ్
సర్వర్ అమలులనూ మళ్లీ అమలు చేశాం: పాఠ సర్వర్‌లో 29 తెలిసిన, 0 అనూహ్య, 0 పాత
ఆధార పరీక్షలు ఉన్నాయి; రిఫరెన్స్ ఫిక్చర్ అన్ని 37 అవసరమైన దృశ్యాల్లో
ఆధారరహితంగా ఉత్తీర్ణమైంది. విస్తరించిన వలస సూట్ విడిగా **25 పరీక్షలు,
21 ఉపపరీక్షలు**; ఉత్తీర్ణమైంది; దాని ఐదు పరిశీలన పరీక్షలు loopback లేదా నిలిపి ఉంచిన ఫ్రేమ్‌లనే ఉపయోగిస్తాయి.

3.18 HTTP readiness probe, మొదటి చల్లని అమలులో ఇక గడువు ముగియదు. ఈ సవరణ
ఇక్కడ ఉంది [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ఏ assertionనూ బలహీనపరచలేదు.

### నమూనా CI, భాషా సూట్‌లు

నమూనా రన్నర్ [`samples_ci.py`](../../../.github/scripts/samples_ci.py)తో నడుస్తుంది; నియంత్రించేది
దీని ద్వారా [`samples.json`](../../../.github/samples.json). దాని యూనిట్ పరీక్షలు ఉత్తీర్ణమయ్యాయి (55 OK;
రిమోట్ క్యాప్చర్ మారినప్పుడు ఆఫ్‌లైన్ వలస సూట్‌ను ఎంచుకోవడం కూడా ఇందులో ఉంది).
ఇవి ఒక్కో సూట్ ఫలితాలు మాత్రమే; కోర్సు మొత్తం ఉత్తీర్ణత శాతం కాదు.

| పర్యావరణం | ఫలితం | అమలు చేయలేదు, ఎందుకంటే |
| --- | --- | --- |
| npm (TypeScript) | ఉత్తీర్ణం | ఏమీ లేదు |
| pip (Python) | ఉత్తీర్ణం | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ధృవీకరించబడలేదు (దీనికి AI Toolkit హోస్ట్ అవసరం). మాడ్యూల్ 05 సూట్ కమాండ్ ఉత్తీర్ణమైంది (33 ఉత్తీర్ణం), కానీ మిర్రర్ వెనుకబడి ఉండటంతో దాని CI ఇన్‌స్టాల్ ధృవీకరించబడలేదు `openai==3.61.0`, ఇది అప్‌స్ట్రీమ్ Dependabot పిన్ |
| NuGet (.NET) | ఉత్తీర్ణం | ఏమీ లేదు |
| Maven (Java) | ఉత్తీర్ణం | ఏమీ లేదు |
| Cargo (Rust) | ఉత్తీర్ణం | `03-llm-client` మరియు `06-http-streaming` HTTP సర్వర్‌కు C కంపైలర్ అవసరం `ring`/`aws-lc-sys`; ఈ యంత్రంలో ధృవీకరించబడలేదు |
| అప్‌స్ట్రీమ్ అనుగుణత | తదుపరి స్థానిక అమలులు: అవసరమైన 32 క్లయింట్ దృశ్యాలు ఉత్తీర్ణమయ్యాయి (402 తనిఖీలు); అవసరమైన 37 ఫిక్చర్-సర్వర్ దృశ్యాలు ఉత్తీర్ణమయ్యాయి; రెండు నెగటివ్ నియంత్రణలు ఆశించినట్లుగానే విఫలమయ్యాయి; ప్రామాణిక సర్వర్‌లో 29 తెలిసిన, 0 అనూహ్య, 0 పాత వైఫల్యాలు ఉన్నాయి | మునుపటి GitHub Actions `def2bac38` సర్వర్లనే కవర్ చేసింది; 34 ప్రామాణిక వైఫల్యాలు ఉన్నాయి; ఇది తదుపరి చర్యకు ధృవీకరణ కాదు |

సాదా `pytest` లోని `05-AdvancedTopics` ల్యాబ్ ఫోల్డర్లను సేకరించడానికి ఉపయోగించేది
పునరావృతంగా, అక్కడ `client.py` మరియు `server.py` పేర్లు ఒకదానితో ఒకటి ఢీకొంటాయి.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ఇప్పుడు దాని పరిధిని పరిమితం చేస్తుంది
మాడ్యూల్ సూట్‌కే; ఇది CI కమాండ్‌తో సరిపోతుంది. ల్యాబ్‌లకు వాటి స్వంత
`unittest` కమాండ్‌లు ఉన్నాయి.

### గమనించిన GitHub Actions

ఆ [అనుగుణత అమలు](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
విజయవంతంగా పూర్తయింది: **2026-12-05న 01:58:02 UTCకి** దీనికోసం
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. దాని లాగ్‌లలో ఇవి కనిపిస్తాయి:

- ప్రామాణిక సర్వర్: ఆధారంగా గుర్తించిన 34 తెలిసిన వైఫల్యాలు, 0 అనూహ్య, 0 పాతవి.
- ఫిక్చర్ సర్వర్: అవసరమైన తనిఖీల్లో వైఫల్యాలు లేవు.
- నెగటివ్ ఫిక్చర్: ఖచ్చితంగా ఆశించిన మూడు సంచిక తనిఖీల వద్ద exit 1.

ఆ [నమూనా CI అమలు](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
అదే సవరణ కోసం విజయవంతంగా పూర్తయింది: **2026-12-05న 02:08:12 UTCకి**:
మొత్తం **58 జాబ్‌లు** విజయవంతమయ్యాయి (ఎంపికతో పాటు 57 నమూనా జాబ్‌లు). ఇందులో ఇవి ఉన్నాయి:
TypeScript ఆత్ పరీక్షలు, వైర్ డ్రైవర్‌లు, Python/.NET కాంట్రాక్ట్‌లు, Java/Rust సూట్‌లు.
వర్క్‌ఫ్లో నడిచింది `ubuntu-24.04`; కొత్త ఆఫ్‌లైన్ రిమోట్-పరిశీలన పరీక్షలతో సహా, పాఠం 3.20లోని ఐదు భాషా జాబ్‌లు
ఉత్తీర్ణమయ్యాయి. ఇవి వర్క్‌ఫ్లో-జాబ్
ఫలితాలు మాత్రమే; కోర్సు మొత్తంలోని పరీక్షా సందర్భాల ఉత్తీర్ణత శాతం కాదు.

ఈ అమలులు, ఇంతకుముందు ఉన్న ఆధారాలను అధిగమిస్తాయి: `da9ffd081`, నివేదికలోని
మునుపటి Linux ధృవీకరణ పెండింగ్ హెచ్చరికతో సహా. ఇవి పేర్కొన్న సవరణకే ఆధారం;
క్యూలో ఉన్న జాబ్ గానీ, పాత సవరణ ఉత్తీర్ణత గానీ కొత్త కమిట్‌ను ధృవీకరించదు.

### అనుగుణత తదుపరి చర్య, డిసెంబర్ 5

కొత్త [క్లయింట్ గేట్](../.github/conformance/README.md#sdk-client-and-negative-client)
లో వైఫల్యాల ఆధార జాబితా లేదు. అవసరమైన 32 దృశ్యాలన్నీ ఉత్తీర్ణమయ్యాయి;
ఇష్యూయర్-నెగటివ్ సందర్భాలు, స్కోప్ విస్తరణ, మెటాడేటా, హెడర్ ప్రతిబింబం, MRTR సహా.
మరో ఏడు సమాచారాత్మక దృశ్యాలకు ఈ
డ్రైవర్ స్పష్టంగా మద్దతు ఇవ్వదు; వాటి అప్‌స్ట్రీమ్ వైఫల్యాలను విడిగా నిల్వ చేశాం.

మెటాడేటా లేని క్లయింట్ ఖచ్చితంగా
`request-metadata:sep-2575-client-populates-meta`మాత్రమే విఫలమవుతుంది. ఏడు రన్నర్ పరీక్షలు
ఫలితాలు లేకపోవడం, అనూహ్య ఉత్తీర్ణతలు, తప్పు వైఫల్యాలను కవర్ చేస్తాయి. రెండు నిజమైన గేట్‌వే పరీక్షలు
సరిచేసిన సబ్‌స్క్రిప్షన్ స్ట్రీమ్, ఐడెంటిటీ మెటాడేటాను కవర్ చేస్తాయి. §10లోని ఐదు
కమాండ్‌లలోనూ మార్పుల తర్వాత నమోదు చేసిన ఉత్తీర్ణత సంఖ్యలు యథాతథంగా ఉన్నాయి.

బఫర్ చేసిన listen
ప్రతిస్పందనలను సరిచేసి, రెప్లికా సంచిక మెటాడేటాను జతచేసి, 3.17 HTTP భాషా పోర్ట్‌లలో
loopback మాత్రమే అనుమతించే Originsను స్వీకరించిన తర్వాత, ప్రామాణిక ఆధారాల సంఖ్య 34 నుంచి 29కి తగ్గింది.
మిగిలిన ప్రతి అంశానికీ ఈ లేబుల్ ఉంది: `not implemented in lesson scope`;
రెండు-టూల్ బాస్కెట్ నమూనా ఆ అప్‌స్ట్రీమ్ ఫిక్చర్ సామర్థ్యాలను అందించదు.
ఇదికి విడిగా, పూర్తి రిఫరెన్స్ ఫిక్చర్ ఆధార జాబితా లేకుండానే అవసరమైన 37 సర్వర్ దృశ్యాలన్నింటిలో ఉత్తీర్ణమైంది.
ఆ ఫిక్చర్ ఫలితం, పాఠ నమూనాకు ధృవీకరణ కాదు.

పిన్ చేసిన `json-schema-ref-no-deref` క్లయింట్ మాక్‌కు స్పష్టంగా
ఎంచుకున్న పాత lifecycle అవసరం. దాని ఉత్తీర్ణత సురక్షితమైన `$ref` నిర్వహణను నిరూపిస్తుంది; జూలై వైర్
మద్దతును కాదు. ఇతర వైర్ ఆధారాలతో పాటు ఆ మినహాయింపునూ డ్రైవర్ నమోదు చేస్తుంది.

## నవీకరించిన లోటు మ్యాట్రిక్స్

ప్రతి వరుసలో ఆ ప్రాంతానికి సంక్షిప్త నివేదికలోని పదజాలం అలాగే ఉంచాం. నివేదికలోని పంక్తి సంఖ్యలు
ఆడిట్ చేసిన కమిట్‌ను సూచిస్తాయి.

| స్పెక్ ప్రాంతం | మునుపు | ఇప్పుడు | ఆధారం | మిగిలినది లేదా అడ్డంకి |
| --- | --- | --- | --- | --- |
| ఆధునిక అభ్యర్థన ఎన్వలప్, సంచిక లోపాలు | OK | OK | ఇందులో వ్యాఖ్యలతో ఉన్న ఎన్వలప్ [మొదటి సర్వర్](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) తనిఖీలతో `-32022` సహా `supported`/`requested` | ఏమీ లేదు |
| క్లయింట్ ముందుగా కనుగొనాలా? | తప్పు | OK | [ఇన్‌స్పెక్టర్](../03-GettingStarted/13-mcp-inspector/README.md) ఇప్పుడు "ఈ క్లయింట్ ముందుగా కనుగొంటుంది" అని చెబుతూ, సరైన రెండు మొదటి అభ్యర్థనలను చూపిస్తుంది; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) పంపుతుంది `tools/list` ఐదు భాషల్లో మొదటి ఆధునిక అభ్యర్థనగా | ఏమీ లేదు |
| ఐడెంటిటీ ఫీల్డ్‌లు, ఆథెంటికేషన్ మధ్య తేడా | అసంగతం | OK | [సెక్యూరిటీ](../02-Security/README.md) మరియు [కోర్ కాన్సెప్ట్స్](../01-CoreConcepts/README.md) ఏకీభవిస్తున్నాయి: ఐడెంటిటీ అనేది SHOULD, నమూనా సంప్రదాయం. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | ఏమీ లేదు |
| Stdio అనుకూలత, fallback | పరిమితమైనది | OK | స్థిరపరచిన పీర్‌లు [పాఠం 3.20లో](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 పరీక్షలు; రిమోట్ పరిశీలన రక్షణలతో సహా) అలాగే TypeScript, C#, Rust, Java పోర్ట్‌లు. అనుమతి లోపాలను fallback నుంచి వేరుగా ఉంచాం | రిమోట్ పరిశీలనలు హోస్ట్ చేసిన జూలై మద్దతును ధృవీకరించవు |
| సెషన్‌లు లేవు; సర్వర్ ఇచ్చిన హ్యాండిల్‌లు | OK | OK | இதில் உள்ள "క్లెయిమ్ టికెట్" పదప్రయోగం [3.17](../03-GettingStarted/17-stateless-core/README.md); కాలర్ A యొక్క హ్యాండిల్‌ను కాలర్ Bకి నిరాకరించారు [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ఏమీ లేదు |
| అవసరమైన HTTP హెడర్‌లు, పాత GET | OK | OK | నెగటివ్ హెడర్ సందర్భాలు మళ్లీ ఉపయోగించినవి [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), సహా `test_tools_list_without_mcp_name_passes` | ఏమీ లేదు |
| అనుకూల పారామీటర్ ప్రతిబింబం, గేట్‌వే విధానం | పరిమితమైనది | OK | [గేట్‌వే ల్యాబ్](../05-AdvancedTopics/mcp-gateway-policy/README.md): రహస్యంకాని వ్యాఖ్యలతో `region`, చెల్లుబాటు అయ్యే/చెల్లని వ్యాఖ్యలు, బాడీ సరిపోలకపోవడం; Python (44 పరీక్షలు) మరియు [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ఐచ్ఛిక APIM విధానాన్ని ప్రత్యక్ష గేట్‌వేపై అమలు చేయలేదు (ధృవీకరించబడలేదు; చెల్లింపు వనరులు లేవు) |
| SSE ప్రతిస్పందన పడిపోవడం, మళ్లీ ప్రయత్నాలు | పరిమితమైనది | OK | గేట్‌వేలో ప్రతిస్పందన పడిపోయే పరీక్షలు (కొత్త అభ్యర్థన IDతో రైట్ మళ్లీ జరగదు); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [రియల్‌టైమ్ ట్రేస్‌లు](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | రియల్‌టైమ్ ట్రేస్‌లు మెమరీలోని ట్రాన్స్‌పోర్ట్‌లను ఉపయోగిస్తాయి |
| సబ్‌స్క్రిప్షన్‌లు, అభ్యర్థన నోటిఫికేషన్‌ల మధ్య తేడా | పరిమితమైనది | OK | [పాఠం 3.19](../03-GettingStarted/19-subscriptions/README.md): అక్, ఫిల్టర్, సబ్‌స్క్రిప్షన్ ID, నిలిపివేత, మళ్లీ వినడం, `test_graceful_close_then_relisten_and_refetch`; [వైర్ రికార్డర్](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python మాత్రమే |
| క్యాష్ ఫీల్డ్‌లు, స్థిరమైన టూల్స్ క్రమం | OK | OK | 3.17 తనిఖీలు; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | ఏమీ లేదు |
| ప్రైవేట్ క్యాష్, పేజినేషన్, ప్రాంప్ట్-క్యాష్ ఆర్థికత | పరిమితమైనది | OK | [క్యాషింగ్ ల్యాబ్](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: చల్లని/వెచ్చని/గడువు ముగిసిన లెక్కలు, వేర్వేరు కర్సర్‌లు, కాలర్ మార్పు, ఒక `listChanged` చెల్లుబాటును రద్దు చేయడం; MRTR ఎప్పుడూ క్యాష్ చేయబడదు; ప్రాంప్ట్-ప్రిఫిక్స్ స్థిరత్వాన్ని విడిగా కొలిచారు); [TypeScript పోర్ట్](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | ప్రొవైడర్ క్యాష్ హిట్‌లుగా కాకుండా, ప్రాంప్ట్-ప్రిఫిక్స్ స్థిరత్వాన్ని బైట్‌లలో కొలుస్తారు |
| వనరు మరియు రిజర్వ్ చేసిన లోపాలు | సరే | సరే | లోపాల శీఘ్ర సూచిక [2026-07-28 గైడ్‌లోని](../01-CoreConcepts/mcp-2026-07-28.md) వీటిని కవర్ చేస్తుంది: `-32021`, పాత సర్వర్ `-32002` మరియు రిజర్వ్ చేసిన పరిధి | ఏదీ లేదు |
| తొలగించిన పద్ధతులు మరియు నిలిపివేతకు గురైన Logging | సరే | సరే | సూచన కార్డులోని లాగ్-స్థాయి గమనిక; `ping` మరియు `logging/setLevel` తిరిగి ఇవ్వడం `404` తో `-32601` లో [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ఏదీ లేదు |
| MCP హాప్‌లో ట్రేస్ ప్రచారం | పాక్షికం | సరే | W3C `traceparent`/`tracestate`/`baggage` గేట్‌వే పరీక్షల్లోని assertions; రెండు ప్రక్రియల మధ్య పరస్పర సంబంధం కలిగిన ట్రేస్‌లు [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ఎగుమతిదారు బ్యాకెండ్ ఏదీ అమలులో లేదు |
| MRTR మరియు `resultType` | సరే | సరే | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) తెలియని విలువను తిరస్కరిస్తుంది; "లేనిదంటే పూర్తయింది" అనే అర్థాన్ని మునుపటి పీర్‌లకు మాత్రమే వర్తింపజేస్తుంది | ఏదీ లేదు |
| URL-మోడ్ ఎలిసిటేషన్ | పాక్షికం | సరే | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ఖచ్చితమైన గమ్యస్థానం, సమ్మతి, ముందస్తు పొందడం లేదు, ఫ్రేమ్‌లలో రహస్య సమాచారం లేదు, ఫలితం కోసం మళ్లీ ప్రయత్నం, లేదు `elicitation/complete`; Java సమానత్వం [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | బ్రౌజర్ ఏదీ ప్రారంభించబడదు; గమ్యస్థానం loopback ఫిక్చర్ |
| Roots/అనుకూలత భావనలుగా Sampling | సరే | సరే | [3.14](../03-GettingStarted/14-sampling/README.md) దాని URL మరియు దారి మళ్లింపును అలాగే ఉంచుతుంది; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) స్పష్టమైన ఆర్గ్యుమెంట్‌లతో మొదలవుతుంది; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) "నేరుగా ఒక మోడల్‌ను కాల్ చేయండి" | ఏదీ లేదు |
| సాధారణ ఎక్స్‌టెన్షన్ చర్చలు | పాక్షికం | సరే | లో ఎక్స్‌టెన్షన్‌తో మరియు అది లేకుండా ఒకే అభ్యర్థన [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) మరియు [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA మద్దతు లేనప్పుడు ఉపయోగించే ప్రత్యామ్నాయం | ఏదీ లేదు |
| ఎక్స్‌టెన్షన్ విడుదల విధానం | పాతది | సరే | Experimental, Beta మరియు Stable; అలాగే ప్యాకేజీ, వైర్, హోస్ట్ మద్దతు మధ్య తేడా [2026-07-28 గైడ్‌లో](../01-CoreConcepts/mcp-2026-07-28.md) | ఏదీ లేదు |
| Async Tasks | పాక్షికం | సరే | [Tasks ప్రయోగశాల](../05-AdvancedTopics/mcp-tasks/README.md): ఐచ్ఛికంగా ప్రారంభించడం, తక్షణం వర్సెస్ టాస్క్, పునఃప్రారంభం, జిట్టర్‌తో పోలింగ్, `tasks/update`, తుది ఫలితం, రద్దు ఉద్దేశం, తప్పు కాలర్; Python (21 పరీక్షలు) మరియు C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks స్పెసిఫికేషన్ ఇక్కడ స్థిరపరచబడింది `ext-tasks@cc9aaac`; TypeScript లేదా Rust Tasks ప్రయోగశాల లేదు |
| MCP Apps | సరే | సరే | లో UI లేని హోస్ట్‌తో పోలిక [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ఏదీ లేదు |
| ఎంటర్‌ప్రైజ్ నిర్వహిత ఆథ్ మరియు M2M ఎక్స్‌టెన్షన్ | లేదు | సరే | [ఎంటర్‌ప్రైజ్ ఐచ్ఛిక అంశం](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ఏడు HTTP ట్రాన్స్క్రిప్ట్‌లు, Python (33 పరీక్షలు) మరియు TypeScript (13); మూడు వేర్వేరు ప్రేక్షక వర్గాలు, తప్పు ప్రేక్షక వర్గాన్ని తిరస్కరించడం మరియు మద్దతు లేనప్పుడు ప్రత్యామ్నాయం | స్థానిక ఇష్యూయర్‌లు మాత్రమే: నిజమైన Entra మరియు Okta, SAML assertions, అలాగే ఫిక్చర్‌లోని `server/discover` ధృవీకరించబడలేదు |
| Skills, Server Cards, Events | లేదు | సరే | [పోలిక పేజీ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) దశ మరియు తేదీతో; లో ఒక పరిమిత ఐచ్ఛిక అంశం [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 పరీక్షలు); లో కార్డ్ మరియు skill తనిఖీలు [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills హోస్ట్ వైపు మాత్రమే పరీక్షించబడతాయి |
| OAuth, resource metadata, CIMD/DCR | సరే | సరే | లో నమోదు క్రమం పేర్కొనబడింది [భద్రత](../02-Security/README.md); DCR ప్రత్యామ్నాయ పరీక్ష అలాగే ఉంచబడింది | ఏదీ లేదు |
| RFC 9207 మిక్స్-అప్ తనిఖీలు | సరే | సరే | పాఠం ఈ `flow.test.ts` కేసును అనుసంధానించి, మూడు ఇష్యూయర్‌లను పేర్కొంటుంది | ఏదీ లేదు |
| Scopes మరియు స్టెప్-అప్ | పాక్షికం | సరే | Scopes సమ్మేళనం, పరిమిత మళ్లీ ప్రయత్నాలు, నిరాకరణలో ఇప్పటికే ఉన్న యాక్సెస్ అలాగే ఉంటుంది: గేట్‌వే స్టెప్-అప్ పరీక్షలు | PKCE బ్రౌజర్ ఫ్లో లేదు (ధృవీకరించబడలేదు) |
| రిఫ్రెష్ టోకెన్‌లు మరియు పాత్-ఆధారిత ఇష్యూయర్ గుర్తింపు | పాక్షికం | సరే | ఎంటర్‌ప్రైజ్ పరీక్షల్లో పాత్ ఉన్న ఇష్యూయర్ గుర్తింపు క్రమం, అలాగే తిరస్కరించిన రిఫ్రెష్ టోకెన్; ఈ రెండింటిలో ఏదీ యాక్సెస్‌ను విస్తరించదు | ఏదీ లేదు |
| టోకెన్ పాస్‌త్రూ, డిప్యూటీ, SSRF, హ్యాండిల్ దొంగతనం | సరే | సరే | ఆధునిక ఎండ్‌పాయింట్‌ల కోసం "State-handle hijacking" [భద్రత](../02-Security/README.md) | ఏదీ లేదు |
| టూల్ విషప్రయోగం, చొప్పించిన టూల్ అవుట్‌పుట్, సరఫరా గొలుసు | పాక్షికం | సరే | ఆఫ్‌లైన్ గేట్ ఇక్కడ [కనుగొనడం-వర్సెస్-నమ్మకం](../06-CommunityContributions/discover-vs-trust/README.md): వివరణ మారితే కొత్త ఆమోదం తప్పనిసరి, అవుట్‌పుట్ డేటాగానే ఉంటుంది; టూల్-రూపకల్పన తనిఖీలు | ఏదీ లేదు |
| రిజిస్ట్రీ/గుర్తింపు/ప్రచురణ | పాక్షికం | సరే | స్థానిక స్కీమాకు `server.json` పిన్ చేసిన స్కీమాతో ధృవీకరించబడింది; ప్యాకేజీ గుర్తింపు మరియు నేమ్‌స్పేస్ సరిపోల్చబడ్డాయి; పబ్లిక్ సమర్పణ లేదు | ఏదీ లేదు |
| Inspector, కాంట్రాక్ట్‌లు మరియు రిగ్రెషన్ | పాక్షికం | సరే | [`conformance.yml`](../../../.github/workflows/conformance.yml) ఇప్పుడు ప్రతి SDK క్లయింట్‌కు అవసరమైన 32 సన్నివేశాలు, ప్రతి ఫిక్చర్-సర్వర్‌కు అవసరమైన 37 సన్నివేశాలు, భద్రపరిచిన వైర్ రికార్డ్‌లు, అలాగే రెండు పాత్రలకూ ఖచ్చితమైన-వైఫల్య నెగటివ్ నియంత్రణలు ఉన్నాయి; [తదుపరి ఫలితాలు](#conformance-follow-up-december-5) | కానానికల్ సర్వర్‌లో 29 తనిఖీలు ఈ లేబుల్‌తో ఉన్నాయి `not implemented in lesson scope`; ఫిక్చర్‌లో విజయవంతమైన ఫలితం దానికి ధృవీకరణ కాదు. ఒక అప్‌స్ట్రీమ్ క్లయింట్ మాక్ స్పష్టంగా పాతది; ఏడు సమాచార సన్నివేశాలకు ఈ డ్రైవర్ మద్దతు ఇవ్వదు. Inspector 2.17.0 ఇంకా ధృవీకరించబడలేదు |
| స్కేల్-అవుట్, సర్వర్‌లెస్ మరియు ఖర్చు/జాప్యం | పాక్షికం | సరే | [రెండు-రెప్లికా ప్రయోగశాల](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): వేర్వేరు ప్రక్రియలు, భాగస్వామ్య స్టోర్, తిరిగి ఉపయోగించిన రెప్లికా, జాప్యం మరియు పరస్పర సంబంధం కలిగిన ట్రేస్‌లు (7 పరీక్షలు) | ACA డిప్లాయ్‌మెంట్ ఐచ్ఛిక అంశం; అమలు చేయలేదు (ధృవీకరించబడలేదు; చెల్లింపు) |
| టూల్ రూపకల్పన మరియు నిర్మిత ఫలితాలు | పాక్షికం | సరే | [టూల్ రూపకల్పన](../08-BestPractices/tool-design/README.md) (37 పరీక్షలు): అరే మరియు స్కేలర్ అవుట్‌పుట్‌లు, స్కీమా వైఫల్యం, పరిమిత కాంపోజిషన్, స్థానికంగా మాత్రమే `$ref` | మోడల్ టూల్ ఎంపిక ప్రత్యక్ష మోడల్ కాకుండా డిటర్మినిస్టిక్ స్టబ్‌ను ఉపయోగిస్తుంది |
| ఖాళీ పేజినేషన్ కర్సర్ | సరే | సరే | ఖాళీ మరియు ఇవ్వని కర్సర్‌లను వేర్వేరుగా పరీక్షించారు [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ఏదీ లేదు |
| భాషల మధ్య మైగ్రేషన్ | అసంగతం | సరే | ఒక [భాగస్వామ్య వైర్ ట్రాన్స్క్రిప్ట్](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [కార్డ్‌లు](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ప్రతి భాషకు; [సామర్థ్య మ్యాట్రిక్స్](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) తో [తేదీతో కూడిన Learn క్యాప్చర్‌లు](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) మరియు మద్దతు లేని ఆధునిక ప్రోబ్‌ను ఆశించిన ఫలితంగా పేర్కొనడం | Go మరియు Ruby సూచన గమనికలు మాత్రమే; Foundry హోస్ట్ చేసిన రివిజన్‌లు ఇంకా ధృవీకరించబడలేదు |
| కంట్రిబ్యూటర్ మార్గదర్శకం మరియు ఆధారాల తాజాదనం | పాతది | సరే | [AGENTS.md](../AGENTS.md) 00–12, C# 2.4.1 వరుస మరియు స్పష్టమైన అధిగమింపు నియమాన్ని ఉపయోగిస్తుంది | ఏదీ లేదు |

## నియమబద్ధ చెక్‌లిస్ట్ కవరేజ్

| చెక్‌లిస్ట్ అంశం | పాఠం | పరీక్ష | ఫలితం |
| --- | --- | --- | --- |
| M1 సెషన్‌లు లేవు; హ్యాండిల్‌లు అధీకరణ కావు | [3.17](../03-GettingStarted/17-stateless-core/README.md), [భద్రత](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (కాలర్ B, కాలర్ A హ్యాండిల్‌కు నిరాకరించబడింది); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | పరీక్షించబడింది |
| M2 initialize లేదు; ప్రతి అభ్యర్థనకు `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [మొదటి సర్వర్](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | పరీక్షించబడింది |
| M3 `server/discover`; stdio ప్రోబ్ నియమాలు | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) మరియు పోర్ట్‌లు | పరీక్షించబడింది |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | పరీక్షించబడింది (Python) |
| M5 లేదు `ping`/`logging/setLevel`; ప్రతి అభ్యర్థనకు `logLevel` | [2026-07-28 గైడ్](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | పరీక్షించబడింది |
| M6 Tasks ఐచ్ఛికంగా ప్రారంభించడం; పొందడం/నవీకరించడం/రద్దు చేయడం | [Tasks ప్రయోగశాల](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | పరీక్షించబడింది |
| M7 MRTR `input_required`, కొత్త ID, అపారదర్శక పరిమిత స్థితి | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | పరీక్షించబడింది |
| M8 `resultType`; తెలియనివి తిరస్కరించబడతాయి; లేనిది పాత పీర్‌లకు మాత్రమే | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | పరీక్షించబడింది |
| M9 SSE పునఃప్రారంభం లేదు; కొత్త ID; యాప్-స్థాయి రీప్లే భద్రత | [గేట్‌వే ప్రయోగశాల](../05-AdvancedTopics/mcp-gateway-policy/README.md), [సైడ్‌కార్‌లు](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | పరీక్షించబడింది |
| m1 ఎక్స్‌టెన్షన్ చర్చలు | [Tasks ప్రయోగశాల](../05-AdvancedTopics/mcp-tasks/README.md), [Beta ఐచ్ఛిక అంశం](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | పరీక్షించబడింది |
| m2 లోని W3C ట్రేస్ కీలు `_meta` | [గేట్‌వే ప్రయోగశాల](../05-AdvancedTopics/mcp-gateway-policy/README.md), [రెండు రెప్లికాలు](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | పరీక్షించబడింది |
| m3 డిటర్మినిస్టిక్ `tools/list` క్రమం | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | పరీక్షించబడింది |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ఆధారాలు కావు | [గేట్‌వే ప్రయోగశాల](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | పరీక్షించబడింది |
| m5 `ttlMs`/`cacheScope`; ప్రైవేట్ కాష్‌లు; TTL అనేది పోలింగ్ కాదు | [కాషింగ్ ప్రయోగశాల](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | పరీక్షించబడింది |
| m6 వనరు లేదు `-32602`; పాతదాన్ని అంగీకరించడం `-32002` | [2026-07-28 గైడ్](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` పరీక్షించబడింది; అంగీకరించడం `-32002` బోధించబడుతుంది (పాత వనరు-సర్వర్ ఫిక్చర్ లేదు) |
| m7 RFC 9207 `iss` | [భద్రత](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; ఎంటర్‌ప్రైజ్ పరీక్షలు | పరీక్షించబడింది |
| m8 DCR `application_type` | [భద్రత](../02-Security/README.md), [ఎంటర్‌ప్రైజ్ ట్రాన్స్క్రిప్ట్ 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR పరీక్ష; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | పరీక్షించబడింది |
| m9 ఇష్యూయర్ ఆధారంగా కీలు కేటాయించిన ఆధారాలు | [భద్రత](../02-Security/README.md) | `flow.test.ts`; ఎంటర్‌ప్రైజ్ Python మరియు TypeScript పరీక్షలు | పరీక్షించబడింది |
| m10 JSON Schema 2020-12; ఏదైనా JSON విలువ; నెట్‌వర్క్ లేదు `$ref`; పరిమిత సమ్మేళనం | [సాధన రూపకల్పన](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 అవుట్‌పుట్-స్కీమా పరీక్షలు | పరీక్షించబడింది |
| m11 లేదు `elicitation/complete`; సున్నితమైన ఇన్‌పుట్ కోసం URL మోడ్ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | పరీక్షించబడింది |
| m12 లోపాల కేటాయింపు | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` గేట్‌వే, `-32021` పనులు, `-32022` 3.17 | పరీక్షించబడింది; "ఎప్పుడూ విడుదల చేయవద్దు `-32002` లేదా `-32042`" అని బోధిస్తారు |
| D1 Roots, నమూనా ఎంపిక, ప్రోటోకాల్ లాగింగ్ | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ప్రత్యామ్నాయాలు పరీక్షించబడ్డాయి: లో స్పష్టమైన హ్యాండిల్ నిరాకరణ `test_advanced.py`; ప్రతి అభ్యర్థనకు `logLevel` లో [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ప్రత్యామ్నాయాలు పరీక్షించబడ్డాయి; 2027-07-28 అర్హత తేదీని బోధిస్తారు, తీసివేతకు హామీగా కాదు |
| D2 పాత HTTP+SSE | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | పాత బేర్ `404` లో `05-AdvancedTopics/tests/conftest.py` | పరీక్షించబడింది |
| D3 నమూనా ఎంపిక `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ఏదీ లేదు | బోధించేది: ప్రస్తుత నమూనా ఏదీ Sampling పంపదు |
| D4 DCR అనుకూలత కోసం మాత్రమే | [భద్రత](../02-Security/README.md) | DCR ఫాల్‌బ్యాక్ పరీక్ష కొనసాగించబడింది | పరీక్షించబడింది |
| PR 2710 సంఖ్యా పరిమితులు | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | ఏదీ లేదు | బోధించేది: రన్‌టైమ్ ఉపరితలం లేని స్కీమా జనరేటర్ పరిష్కారం |
| SEP-2596 జీవితచక్రం, SEP-1850 ప్రక్రియ | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md) | ఏదీ లేదు | RPCలుగా కాకుండా ప్రక్రియగా బోధిస్తారు |
| SEP-2207 రిఫ్రెష్ టోకెన్లు | [ఎంటర్‌ప్రైజ్ ఐచ్చికం](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | రిఫ్రెష్ టోకెన్ పరీక్ష తిరస్కరించబడింది | పరీక్షించబడింది |
| SEP-2350 స్కోప్ సమీకరణ | [గేట్‌వే ల్యాబ్](../05-AdvancedTopics/mcp-gateway-policy/README.md) | స్టెప్-అప్ పరీక్షలు | పరీక్షించబడింది |
| SEP-2351 AS మెటాడేటా క్రమం | [ఎంటర్‌ప్రైజ్ ఐచ్చికం](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | పాత్‌ఫుల్ ఇష్యూయర్ పరీక్ష | పరీక్షించబడింది |
| PR 2463 జాబితా = అధీకృత సమితి; ఖాళీగా ఉండవచ్చు | [2026-07-28 మార్గదర్శిని](../01-CoreConcepts/mcp-2026-07-28.md), [క్యాషింగ్ ల్యాబ్](../04-PracticalImplementation/caching/README.md) | లో కాలర్ మార్పు `test_caching.py` | బోధిస్తారు; ప్రతి కాలర్ జాబితాపై పరీక్షలు జరుగుతాయి, ఖాళీ అధీకృత జాబితాపై కాదు |
| పేజినేషన్: ఖాళీ కర్సర్, ఒక స్కోప్, జిట్టర్/బ్యాక్‌ఆఫ్ | [పేజినేషన్](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | పరీక్షించబడింది |
| రద్దు మరియు HTTP ఫ్రేమింగ్ | [ప్రోటోకాల్ లక్షణాలు](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ఖాళీ) | పరీక్షించబడింది |
| SSE కీప్-అలైవ్‌లు, `X-Accel-Buffering: no` | [ప్రోటోకాల్ లక్షణాలు](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | పరీక్షించబడింది |
| stdio జీవితకాలం, షట్‌డౌన్, అభ్యర్థన-ID ప్రత్యేకత | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [రియల్‌టైమ్](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-మూసివేత పరీక్షలు; లో అభ్యర్థన-ID పరీక్ష [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | పరీక్షించబడింది |
| ఫారమ్‌లలో రహస్యాలు లేవు; Roots అమలు చేయవు; completions 100కు పరిమితం | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ఫ్రేమ్‌లో రహస్యాల పరీక్షలు లో `test_url_mode.py` | ఫారమ్‌లు పరీక్షించబడ్డాయి; 100 పరిమితి బోధించబడుతుంది (ఏ కోర్సు నమూనా కూడా completion‌ను అమలు చేయదు) |
| SEP-2484 ఒక SEP గేట్ | [Conformance README](../.github/conformance/README.md) | ఏదీ లేదు | బోధించబడింది |
| విస్తరణ: Apps (స్థిరం) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ఇప్పటికే ఉన్న Apps హోస్ట్ ప్రాజెక్ట్ | UI లేని హోస్ట్‌తో పోల్చి బోధించారు |
| విస్తరణ: EMA, Client Credentials (స్థిరం) | [ఎంటర్‌ప్రైజ్ ఐచ్చికం](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | పరీక్షించబడింది (స్థానిక ఇష్యూయర్‌లు) |
| విస్తరణ: Tasks (బీటా) | [Tasks ల్యాబ్](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` టాస్క్ ID; cancel అనేది completion కాదు | పరీక్షించబడింది |
| విస్తరణ: Skills, Server Cards, Events (బీటా) | [పోలిక పేజీ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | పరీక్షించబడింది (ఐచ్చికం) |
| విస్తరణ: Experimental | [పోలిక పేజీ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ఏదీ లేదు | బోధించేది: పునర్విమర్శలను స్థిరపరచండి; ఐచ్చికాలు మాత్రమే |

## మార్పుల సారాంశం

| సంక్షిప్త విభాగం | అంశం | ఏమి మారింది | ఫైళ్లు | పరీక్షలు | ఫలితం |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | లోటు 1: ప్రైవేట్ క్యాషింగ్ | రెండు ప్రిన్సిపల్‌ల క్యాష్ క్లయింట్; ఒక `listChanged` చెల్లుబాటు రద్దు; MRTR ఎప్పుడూ క్యాష్ చేయబడదు | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ఉత్తీర్ణం |
| §1, §6.2 | లోటు 2: వినడం మరియు తిరిగి పొందడం | రెండు క్యాప్చర్ చేసిన స్ట్రీమ్‌లు, మళ్లీ వినడం, ఆపరేషన్ కీతో పాఠం 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ఉత్తీర్ణం |
| §1, §6.3 | లోటు 3: స్థిరమైన Tasks | Python, Cలో Tasks ల్యాబ్# (2.4.1 Tasks ప్యాకేజీ) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ఉత్తీర్ణం |
| §1, §6.5 | లోటు 4: గేట్‌వే | `x-mcp-header` మిరరింగ్, ప్రామాణీకరించిన విధానం, స్టెప్-అప్, W3C ట్రేస్ | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | ఉత్తీర్ణం |
| §1, §6.7 | లోటు 5: మైగ్రేషన్ గేట్ | ఐదు భాషల్లో స్థిరపరిచిన పీర్‌లతో పాఠం 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | ఉత్తీర్ణం |
| §2 | SDK మైగ్రేషన్ కార్డులు | TypeScript, Python, C#, Rust, Java కార్డులు; Go/Ruby సూచన నోట్; స్థాయి, టూలింగ్ నోట్లు | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | పాఠం 3.20 సూట్‌లు | ఉత్తీర్ణం |
| §2, §4 | C# 2.4.1 | రిగ్రెషన్ రన్‌ల తర్వాత పిన్‌లు 2.4.0 నుంచి మార్చబడ్డాయి; Tasks ప్యాకేజీ జోడించబడింది | `.csproj` మాడ్యూల్స్ 03–05లోని ఫైళ్లు | NuGet సూట్‌లు | ఉత్తీర్ణం |
| §3 | లోటు మ్యాట్రిక్స్ వరుసలు | మిగిలిన గమనికలతో సహా మొత్తం 36 వరుసలు ఇప్పుడు సరే | చూడండి [లోటు మ్యాట్రిక్స్](#updated-gap-matrix) | జాబితా ప్రకారం | ఉత్తీర్ణం |
| §4 | 3.18 సంసిద్ధత ప్రోబ్ | ప్రోబ్ నిజమైన ప్రతిస్పందన కోసం వేచి ఉంటుంది; ఏ ధృవీకరణా బలహీనపరచలేదు | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 రన్ | ఉత్తీర్ణం |
| §4 | Java, Rust సమానత్వం | కోర్-మాత్రమే Java 3.17/3.18 ఫిక్చర్‌లు, Java 3.20 పాత-పీర్ పోర్ట్; Discover ఎంపికతో Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven, Cargo సూట్‌లు | ఉత్తీర్ణం |
| §4 | హోస్ట్ చేసిన సేవలపై గమనికలు | హోస్ట్ చేసిన ఎండ్‌పాయింట్ పునర్విమర్శ ధృవీకరించబడలేదని Foundry పేజీలు పేర్కొంటాయి | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ఏదీ లేదు (వచనం) | పూర్తయింది |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | పాత నావిగేషన్ లేబుళ్లు తొలగించబడ్డాయి, URLలు అలాగే ఉంచబడ్డాయి; జీవితచక్ర వాక్యాలు తిరిగి రాయబడ్డాయి | పాఠం READMEలు | ఏదీ లేదు (వచనం) | పూర్తయింది |
| §5 | రియల్‌టైమ్, సైడ్‌కార్‌లు | "తర్వాత మళ్లీ అడుగు", "మారినప్పుడు నాకు చెప్పు", "ఎలా జరుగుతుందో చెప్పు"—పక్కపక్కన, ఒక్కో వైఫల్య ట్రేస్‌తో | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ఉత్తీర్ణం |
| §6.4 | URL-మోడ్ సమ్మతి | ఫారమ్ వర్సెస్ URL మోడ్, ఖచ్చితమైన గమ్యం, సమ్మతి, ప్రీఫెచ్ లేదు, ఫలితం కోసం మళ్లీ ప్రయత్నించడం | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ఉత్తీర్ణం |
| §6.6 | Discover అనేది నమ్మకం కాదు | Registry, Server Cards, `server/discover` మరియు `tools/list` పోల్చబడ్డాయి; స్థానిక `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ఉత్తీర్ణం |
| §6.8 | ఎంటర్‌ప్రైజ్ ఐచ్చికం | వినియోగదారు డెలిగేషన్, M2M, EMA ID-JAG, మూడు ఆడియెన్స్‌లు, ఫాల్‌బ్యాక్ | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | ఉత్తీర్ణం |
| §6.9 | రెండు ప్రతిరూపాలు | వేర్వేరు ప్రాసెస్‌లు, షేర్డ్ స్టోర్, తిరిగి ఉపయోగించిన ప్రతిరూపం, లేటెన్సీ, ట్రేస్‌లు | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ఉత్తీర్ణం; ACA ధృవీకరించబడలేదు |
| §3 | సాధన రూపకల్పన | నిర్మిత ఫలితాలు, స్కీమా భద్రత | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ఉత్తీర్ణం |
| §3 | బీటా విస్తరణలు | దశ-లేబుల్ పోలిక, ఒక Events ఐచ్చికం | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ఉత్తీర్ణం |
| §3, §7 | Conformance గేట్ | పిన్ చేసిన క్లయింట్, సర్వర్ సూట్‌లు; ప్రతికూల నియంత్రణలు; స్ట్రీమింగ్/గుర్తింపు/కానానికల్ సర్వర్‌లో మూలం సరిదిద్దడం | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [గేట్‌వే](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 క్లయింట్ సన్నివేశాలు, 37 ఫిక్చర్-సర్వర్ సన్నివేశాలు, రెండు ప్రతికూల నియంత్రణలు, గేట్‌వే రిగ్రెషన్ పరీక్షలు | ఫిక్చర్ విజయవంతంగా పాస్ అవుతుంది; పాఠ నమూనాలో స్పష్టంగా పరిధి నిర్దేశించిన 29 బేస్‌లైన్ తనిఖీలు అలాగే ఉంటాయి |
| §7 తరువాత | తేదీతో కూడిన రిమోట్ పరిశీలనలు | జూలైలో తిరస్కరించబడిన discovery ప్రోబ్, స్వతంత్రంగా ఎంచుకున్న పాత కనెక్షన్ 2025-06-18తో చర్చలు జరిపినట్లు క్యాప్చర్ చేశారు; ఆధారాలు లేదా టూల్ కాల్‌లు లేవు | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ఐదు `RemoteObservationTests` 25-పరీక్షల మైగ్రేషన్ సూట్‌లో; స్థానిక పీర్‌లు, ఉంచిన ఫ్రేమ్‌లు మాత్రమే | ఉత్తీర్ణం; జూలైలో రిమోట్ మద్దతు ఉందని ఎలాంటి వాదన లేదు |
| §8 | కవరేజ్ | ప్రతి చెక్‌లిస్ట్ అంశానికి మ్యాపింగ్ ఉంది | చూడండి [కవరేజ్](#coverage-of-the-normative-checklist) | జాబితా ప్రకారం | పూర్తయింది |
| §0.7 | సహకారుల మార్గదర్శనం | 00–12 పరిధి, తేదీతో SDK పట్టిక, అధిగమింపు నియమం | [AGENTS.md](../AGENTS.md), [మార్పుల చిట్టా](../changelog.md) | ఏదీ లేదు (వచనం) | పూర్తయింది |
| §10 | సేకరణ పరిష్కారం | సాదా `pytest` మాడ్యూల్ 05లో ఉంటే మాడ్యూల్ సూట్ మాత్రమే నడుస్తుంది | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 విజయవంతమయ్యాయి | ఉత్తీర్ణం |

## పూర్తయినవిగా భావించే రోడ్‌మ్యాప్ నిర్వచనాలు

| దశ | పూర్తయినదానికి నిర్వచనం | స్థితి |
| --- | --- | --- |
| ఇప్పుడు | నేర్చుకునే మార్గంలో సార్వత్రిక హ్యాండ్‌షేక్ లేదా మొదటి-కాల్ వాదన లేదు | సాధించబడింది: Inspector, క్లయింట్ పాఠాలు తిరిగి రాయబడ్డాయి; షేర్డ్ ట్రాన్స్‌క్రిప్ట్ పంపుతుంది `tools/list` మొదటి |
| ఇప్పుడు | కీలు ప్రిన్సిపల్‌ల మధ్య పంచబడితే క్యాష్ పరీక్ష విఫలమవుతుంది | సాధించబడింది: `test_caching.py` విభజన, కాలర్-మార్పు పరీక్షలు |
| ఇప్పుడు | CI ఖచ్చితమైన అప్‌స్ట్రీమ్ వెర్షన్, పునర్విమర్శ, సన్నివేశాన్ని పేర్కొంటుంది; ప్రతికూల ఫిక్చర్ జాబ్‌ను విఫలం చేస్తుంది | సాధించబడింది: `conformance.yml` వెర్షన్, పునర్విమర్శ, అవసరాల సమితిని పిన్ చేస్తుంది; `broken_server.py` విఫలమవుతుంది `sep-2575`. [GitHub Actions ఆధారం](#observed-github-actions) పేర్కొన్న పునర్విమర్శలో |
| ప్రస్తుతం | .NET ప్యాచ్ మూల్యాంకనం పూర్తయింది | పూర్తయింది: 2.4.1 సమీక్షించి, పిన్‌లను నవీకరించారు |
| తదుపరి | రెండు వేర్వేరు స్ట్రీమ్‌లు సంగ్రహించబడ్డాయి | పూర్తయింది: 3.19 వైర్ రికార్డర్ |
| తదుపరి | క్లయింట్ పునఃప్రారంభమైనా ఒక టాస్క్ కొనసాగుతుంది; opt-in లేకపోతే Tasks ఉపయోగించబడవు | పూర్తయింది: `test_tasks.py` |
| తదుపరి | హెడర్/బాడీ స్థిరత్వం, గుర్తింపు ధృవీకరించబడ్డాయి | పూర్తయింది: గేట్‌వే పరీక్షలు |
| తదుపరి | ఏ పరీక్షకూ ప్రొడక్షన్ క్రెడెన్షియల్స్ అవసరం లేదు | పూర్తయింది: స్థానిక ఇష్యూయర్‌లు, లూప్‌బ్యాక్ పీర్‌లు, స్థిరీకరించిన డేటా మాత్రమే |
| తర్వాత | ప్రతి సెల్‌కు ఆధారాలతో కూడిన సామర్థ్యాల మ్యాట్రిక్స్ లేదా UNVERIFIED కారణం | పూర్తయింది: [సామర్థ్యాల మ్యాట్రిక్స్](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| తర్వాత | తేదీతో కూడిన రిమోట్ పరిశీలనలు | పబ్లిక్ Learn ఎండ్‌పాయింట్‌కు పూర్తయింది: [UTC తేదీతో కూడిన ఫ్రేమ్‌లు, పునరుత్పత్తి](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ఆశించిన మద్దతులేని జూలై ప్రోబ్‌ను 2025-06-18 కేటలాగ్‌ నుంచి వేరుచేయండి. Foundry, ఇంటరాక్టివ్ హోస్ట్‌లు ఇంకా UNVERIFIED‌గానే ఉన్నాయి |
| తర్వాత | ప్రచురణ తర్వాత Beta ఎక్స్‌టెన్షన్‌లను, మార్చి 2027 లక్ష్యాన్ని మళ్లీ తనిఖీ చేయండి | బ్రీఫ్ కోరినట్లుగా, ట్యాగ్ చేసిన స్థిరమైన రివిజన్ వచ్చే వరకు వాయిదా వేశారు |

### అమలుకు సంబంధించిన ఆమోదాన్ని సమన్వయం చేశారు

Now దశలోని సర్వర్ స్మోక్ గేట్ §3 సిఫార్సు మొత్తాన్ని కవర్ చేయలేదు. ఈ
తదుపరి పనిలో సందర్భాన్ని గుర్తించే SDK క్లయింట్, అవసరమైన మొత్తం 32 క్లయింట్
సన్నివేశాలు, ప్రత్యేక క్లయింట్ CI జాబ్, భద్రపరిచిన ఫలితాలు ఉన్నాయి. అయితే
[అనుసరణ పరిమితులు](../.github/conformance/README.md#read-the-results-with-care)
పూర్తి-ఫిక్చర్ కవరేజీని ప్రామాణిక బాస్కెట్ సర్వర్ నుంచి ఇంకా వేరుగా ఉంచుతున్నాయి; అలాగే
మద్దతులేని సమాచారాత్మక సన్నివేశాలను తప్పనిసరి వైఫల్యాల నుంచి వేరుచేస్తున్నాయి.

గతంలో తెరిచి ఉన్న అమలు అంశాలను వాటి కమిట్‌లు, అమలు ఆధారాలతో సరిపోల్చి పరిష్కరించారు.
వినియోగదారు అభ్యర్థన మేరకు అనువాదాల ట్రాకింగ్‌ను మినహాయించారు,
ఎందుకంటే అనువాదాలు ఆటోమేటిక్‌గా రూపొందించబడతాయి.

## పరిష్కరించాల్సిన నిర్ణయాలు, డిఫాల్ట్‌లు

నిర్వాహకులు ఈ డిఫాల్ట్‌లను నిర్ధారించాలి.

1. **తప్పనిసరి ఇంటరాపరబిలిటీ గేట్:** Python మరియు TypeScript. ప్రామాణిక
   అనుసరణ లక్ష్యం lesson 3.17 Python సర్వర్.
2. **హామీ ఇచ్చిన ఎక్స్‌టెన్షన్‌లు:** Apps (స్థిరమైనవి) మరియు Tasks (Beta). మిగతావన్నీ
   ఐచ్ఛికాలు.
3. **చెల్లింపు క్లౌడ్ డిప్లాయ్‌మెంట్:** మూల్యాంకన ఫలితం కాదు; ఐచ్ఛిక ఎంపిక మాత్రమే.
4. **ప్రతి సెల్‌కూ హామీ లేదు:** Java ఎక్స్‌టెన్షన్ పరిమితులు, హోస్ట్ చేసిన రెండు
   హెచ్చరికలు, Go మాడ్యూల్ లేకపోవడం సామర్థ్యాల మ్యాట్రిక్స్‌లో పేర్కొనబడ్డాయి.
5. **అనుసరణ పిన్:** బ్రీఫ్‌లో v0.1.16 పేర్కొనబడింది; అది జూలై
   అవసరాల సమూహానికి ముందున్నది. గేట్ పిన్ చేస్తుంది `0.2.0-alpha.12` వద్ద `c37eec8` తో
   `--requirements 2026-07-28`. జూలై సమూహాన్ని కలిగి ఉన్న మొదటి స్థిర విడుదలతో దీన్ని
   భర్తీ చేయండి.

### నిర్వాహకుల గమనికలు

- TypeScript, C# మరియు Rust `Auto` వీటికి తిరిగి వెళ్తాయి `initialize` stdio తర్వాత
  `-32010`. ల్యాబ్‌లు ఆ వెనుకడుగును అడ్డుకుంటాయి; ఈ రక్షణ సాధన మాత్రమే,
  స్పెక్ నియమం కాదు. ఇంకా upstream ఇష్యూ దాఖలు చేయలేదు.
- కొన్ని lockfileల `resolved` URLల్లో అంతర్గత npm ప్రాక్సీ కనిపిస్తుంది.
- Aspire, Foundry నమూనాలు ఇంకా పాత MCP ప్యాకేజీలను పరోక్షంగా పొందుతున్నాయి.
- `openai==3.61.0` (upstream Dependabot పిన్) బిల్డ్ మెషీన్‌
  మిర్రర్‌లో లేదు; మాడ్యూల్ 05 CI ఇన్‌స్టాల్‌ను స్థానికంగా పునరుత్పత్తి చేయలేకపోయాం.
- markdownlint (డిఫాల్ట్ నియమాలు) బేస్
  కమిట్‌తో పోలిస్తే లైన్ పొడవు (MD013, ఇప్పటికే ఉన్న బేస్‌లైన్) మరియు ఒక MD034 తప్ప కొత్త నియమ ఉల్లంఘనలు చూపలేదు; అది
  `08-BestPractices/tool-design/README.md`లో ఉంది. ఆ ఒంటరి ఇమెయిల్‌ను ఉద్దేశపూర్వకంగానే అలాగే ఉంచాం:
  `test_lesson_readme_lists_every_fixture_request` READMEలో ప్రతి ఫిక్చర్ అభ్యర్థన
  యథాతథంగా ఉందో లేదో తనిఖీ చేస్తుంది.

## ధృవీకరించని అంశాలు

| అంశం | కారణం |
| --- | --- |
| Python 3.13.17తో స్థానిక Windows రన్‌లు | స్థానికంగా 3.13.14 మాత్రమే అందుబాటులో ఉంది; పరిశీలించిన Linux వర్క్‌ఫ్లో 3.13.17 కోసం కాన్ఫిగర్ చేయబడింది |
| పబ్లిక్ npm, PyPI రీస్టోర్‌లు | రీస్టోర్‌లకు అంతర్గత మిర్రర్‌ను ఉపయోగించారు |
| క్లయింట్ గేట్‌లోని సమాచారాత్మక సన్నివేశాలు | అమలు చేయని ఏడు ఎక్స్‌టెన్షన్/విడుదల తర్వాతి కేసులను జూలైకి స్కోరు చేయకుండా, మద్దతులేనివిగా ఉంచారు. తప్పనిసరి సన్నివేశాలు పరీక్షించబడ్డాయి |
| Inspector 2.17.0 | ఇంటరాక్టివ్ బ్రౌజర్ సెషన్ అవసరం |
| APIM పాలసీ | అమలు చేయలేదు; దీనికి చెల్లింపు గేట్‌వే అవసరం |
| ACA రెండు-రెప్లికా డిప్లాయ్‌మెంట్ | ఐచ్ఛిక చెల్లింపు ఎంపిక |
| నిజమైన Entra లేదా Okta, SAML, PKCE బ్రౌజర్ ఫ్లో | రూపకల్పన ప్రకారమే స్థానిక ఇష్యూయర్‌లు మాత్రమే |
| C కంపైలర్ అవసరమైన స్థానిక Windows Rust నమూనాలు | స్థానిక మెషీన్‌లో కంపైలర్ లేదు; పేర్కొన్న రివిజన్‌లో వాటి నమూనా CI జాబ్‌లు Linuxలో విజయవంతమయ్యాయి |
| మాడ్యూల్ 10 AI Toolkit హోస్ట్ ఇంటిగ్రేషన్ | దాని ఆఫ్‌లైన్ నమూనా CI జాబ్ విజయవంతమైంది; అయితే అది నిజమైన AI Toolkit హోస్ట్‌ను పరీక్షించదు |
| Foundry హోస్ట్ చేసిన రివిజన్‌లు, ఇంటరాక్టివ్ హోస్ట్ ఇంటరాపరబిలిటీ | తేదీతో కూడిన రిమోట్ పరిశీలన పబ్లిక్ Learn ఎండ్‌పాయింట్, Python SDK క్లయింట్‌ను మాత్రమే కవర్ చేస్తుంది; టెనెంట్ ఎండ్‌పాయింట్, నిజమైన క్రెడెన్షియల్, Inspector లేదా VS Code ఉపయోగించలేదు |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` నిజమైన పీర్ నుంచి | సూట్ నేరుగా SDKను ఉపయోగిస్తుంది; ఈ లోపాలను పంపే స్థిరీకరించిన పీర్ లేదు, కాబట్టి వాటిని పరీక్షించడానికి స్టబ్ ట్రాన్స్‌పోర్ట్ ఉపయోగిస్తారు |
| దాటి ఉన్న Tasks స్పెక్ `ext-tasks@cc9aaac` | Beta ఎక్స్‌టెన్షన్ మారవచ్చు |
| TypeScript లేదా Rust Tasks; Rust 3.18; Python కాని సబ్‌స్క్రిప్షన్‌లు | బ్రీఫ్‌లోని తప్పనిసరి భాషల పరిధికి వెలుపల |

## అనువాదాల తదుపరి పని

వినియోగదారు అభ్యర్థన మేరకు మినహాయించబడింది: అనువాదాలు ఆటోమేటిక్‌గా రూపొందించబడతాయి.
అనువదించిన ఫైల్‌లు లేదా అనువాద కాన్ఫిగరేషన్‌లో ఎలాంటి మార్పులూ చేయలేదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->