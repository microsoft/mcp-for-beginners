# మాడ్యూల్ 07 ధృవీకరణ ఆధారాలు

**తనిఖీ చేసిన తేదీ:** 2026-12-03. **పరిధి:** ఆంగ్ల మూలం మరియు కొత్త స్థానిక Python
నమూనాను `07-LessonsfromEarlyAdoption` మాత్రమే. ఈ రికార్డు ధృవీకరించేది
ఇతర మాడ్యూళ్లు, అనువదించిన కాపీలు, బాహ్య సర్వర్లు లేదా ప్రొడక్షన్ డిప్లాయ్‌మెంట్‌లను కాదు.

## ఫలితం

మార్పిడి చేసిన Python సర్వర్ మరియు క్లయింట్ అధికారిక
`mcp==2.3.0` ప్యాకేజీకి వ్యతిరేకంగా నడుస్తాయి. **తొమ్మిది ఇంటిగ్రేషన్ పరీక్షలు విజయవంతమయ్యాయి** ని పునరుద్ధరించిన తర్వాత
కొత్త వాతావరణంలో పిన్ చేసిన ప్రత్యక్ష డిపెండెన్సీలు. ఇవి నిజమైన
stdio సబ్‌ప్రాసెస్‌లు మరియు ముడి ఆధునిక అభ్యర్థనలను పరీక్షిస్తాయి; మాక్ చేసిన SDKను కాదు.

మూడు వ్యాపార దృశ్యాలు ఉదాహరణలు మాత్రమే. గతంలో పేర్కొన్న కస్టమర్
ఫలితాలు, అనుసరణ హామీలకు వ్యాసాల్లో ఆధారాలు లేవు; అందువల్ల వాటిని
తొలగించాం. నిజమైన కస్టమర్ ఫలితాలు ఇంకా **ధృవీకరించబడలేదు**.

## కనుగొన్న అంశాలు, ప్రత్యామ్నాయాలకు ఆధారాలు

క్రింద ఉన్న మూల లింక్‌లు సమీక్షించిన బేస్‌లైన్‌కు పిన్ చేయబడ్డాయి,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`మారుతూ ఉండే బ్రాంచ్‌కు కాదు.

| కనుగొన్న అంశం | మూల ఆధారం | పరిష్కారం మరియు ఆధారం |
| --- | --- | --- |
| 07-01: ఆధారం లేని వినియోగదారులు, సంఖ్యాత్మక ఫలితాలు | [మద్దతు ఫలితం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ఖర్చు 30% తగ్గిందని, స్థిరత్వం 45% మెరుగైందని చెప్పే [ఆర్థిక ఫలితం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) డిప్లాయ్‌మెంట్‌లు 40% వేగవంతమయ్యాయని చెబుతుంది. ఆ సంఖ్యలకు అధ్యయనం, కస్టమర్ ఆపాదింపు, డేటాసెట్ లేదా కొలత విధానం ఏదీ ఇవ్వలేదు. | **ధృవీకరించబడలేదు**, కొలిచిన ఫలితాలు కావు. [README.md](README.md) ఇప్పుడు కల్పిత దృశ్యాలను గుర్తించి, వాటి రంగానికి సంబంధించిన పాఠాలను అలాగే ఉంచి, ఫలితాలను ఎలా కొలవవచ్చో వివరిస్తుంది. ప్రత్యామ్నాయ పనితీరు గణాంకాలు ఏవీ పేర్కొనలేదు. |
| 07-02: Python కోడ్ భాగం అధికారిక SDK ఉదాహరణగా నడవదు | [మూల దిగుమతులు, హ్యాండ్లర్లు](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ను ఉపయోగిస్తాయి `modelcontextprotocol.create_server`, `ServerConfig`, ఇంకా నిర్వచించని అప్లికేషన్ హ్యాండ్లర్లు ఉన్నాయి. శుభ్రమైన అధికారిక SDK వాతావరణంలో, `find_spec("modelcontextprotocol")` ను `None`; `mcp.server.mcpserver.MCPServer` విజయవంతంగా దిగుమతి చేసుకున్నారు. | వీటితో భర్తీ చేశారు: [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) మరియు [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), ఇవి ఆధారపడినవి [అధికారిక రిజిస్ట్రేషన్ ఉదాహరణపై](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), అలాగే నిజమైన stdio పరీక్షలపై. |
| 07-03: ఆరోగ్య సంరక్షణ కోడ్ భాగం, అనుసరణ హామీకి నడపగల ఆధారం లేదు | [మూల C# కోడ్ భాగం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ఉపయోగిస్తుంది `MCPHostClient`, `EncryptionLevel.Medical`, అలాగే `HIPAACompliantAuthProvider` ప్యాకేజీ/ప్రాజెక్ట్ అమలు లేకుండానే, HIPAA పూర్తి అనుసరణ ఉందని చెబుతుంది. | నడిపి పరీక్షించిన కృత్రిమ ఆరోగ్య-సూచన సాధనంతో భర్తీ చేశారు. వైద్యపరమైన ఉపయోగకరత, అనుసరణ ఇంకా **ధృవీకరించబడలేదు**; వైద్య లేదా న్యాయపరమైన అంచనా జరగలేదు. తొలగించిన కోడ్ భాగాన్ని కంపైల్ చేశామని చెప్పడం లేదు. |
| 07-04: ఆర్థిక కోడ్ భాగానికి నడపగల అమలు లేదు | [మూల Java కోడ్ భాగం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) సూచిస్తుంది `org.mcp`, `SOCCompliantAccessControl`, అలాగే సోర్స్ లేదా బిల్డ్ మానిఫెస్ట్ లేని అప్లికేషన్-నిర్దిష్ట ప్రొవైడర్‌లను. | MCP ద్వారా పరిమిత దశాంశ అంకగణితంతో భర్తీ చేశారు. పరీక్షల్లో తెలిసిన ఫలితం, సున్నా/మరియు పూర్తి సంభావ్యతలు, గరిష్ఠ ఎక్స్‌పోజర్, అర-సెంట్ రౌండింగ్, చెల్లని ఇన్‌పుట్ ఉన్నాయి. పాత కోడ్ భాగం యొక్క Java కంపైలేషన్ **ధృవీకరించబడలేదు**; ఈ మాడ్యూల్‌లో పూర్తి Java ప్రాజెక్ట్ ఏదీ లేదు. |
| 07-05: పునర్నిర్మించిన Playwright, Azure ఉదాహరణలు ప్రచురణకర్త అమలు రూపంలో నడవవు | [మూల బ్రౌజర్ కోడ్](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ఉపయోగిస్తుంది `createServer` నుండి `modelcontextprotocol`; [Azure విభాగం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) నిర్వహిత హోస్టింగ్‌ను, ఒక `mcp.microsoft.com/v1` కస్టమ్ రిసోర్స్‌ను అమలు లేకుండా వివరిస్తుంది. | ప్రచురణకర్త మూల లింక్‌లు, స్పష్టమైన ప్రయోగ పరిమితులతో భర్తీ చేశారు. ఈ [Playwright మూలం](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) దాని వాస్తవ ప్యాకేజీని గుర్తిస్తుంది. ఈ [Azure మూలం](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) సర్వీస్ సాధనాలను రిమోట్ హోస్టింగ్‌ నుంచి వేరు చేస్తుంది. బాహ్య అమలుల్లో ఏదీ నడిపి పరీక్షించలేదు. |
| 07-06: సెటప్ సూచనల్లో సరిపోని ప్యాకేజీలు, పాత హోస్ట్ మార్గదర్శకత్వం ఉన్నాయి | [మూల విక్రేత మార్గదర్శిని](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code కాన్ఫిగరేషన్‌ను `settings.json`కు పంపుతుంది; 278, 319, 338వ పంక్తుల్లో పాత MarkItDown, Playwright, Dev Box ప్యాకేజీ పేర్లు ఉన్నాయి. | [సవరించిన మార్గదర్శిని](microsoft-mcp-servers.md) ప్రస్తుత హోస్ట్ మార్గదర్శకత్వం, పిన్ చేసిన ప్రచురణకర్త ఆధారాలకు లింక్ చేస్తుంది. పత్రబద్ధం చేసిన సరైన గుర్తింపులు Python `markitdown-mcp`, npm `@playwright/mcp`మరియు డైరెక్టరీలో జాబితా చేసిన `@microsoft/devbox-mcp`లు. ఇన్‌స్టాలేషన్ ఇంకా **ధృవీకరించబడలేదు**; పిన్ చేయని ఒక-క్లిక్ ఆదేశాలను మౌనంగా ప్రత్యామ్నాయాలతో మార్చకుండా తొలగించారు. |
| 07-07: పాత Foundry ఆదేశం ప్రస్తుత సేవకు మార్గదర్శకత్వం కాదు | [మూల Foundry సెటప్](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) ప్రయోగాత్మక Git-ఆధారిత అమలును ఇన్‌స్టాల్ చేస్తుంది. | ఆ [ప్రచురణకర్త ప్రకటన](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ఆ సమాచారం పాతదని స్పష్టంగా పేర్కొని, రిమోట్ ప్రివ్యూకు పాఠకులను పంపుతుంది. మార్గదర్శిని ఇప్పుడు ఆ తేడాను అలాగే ఉంచుతుంది. ప్రివ్యూ అందుబాటు, ప్రోటోకాల్ మద్దతు ఇంకా **ధృవీకరించబడలేదు**. |
| 07-08: బాహ్య సర్వర్ వివరణలు అనుకూలత, ఫలితాలను అతిశయోక్తి చేస్తాయి | [మూల అవలోకనం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) కొలతలు లేకుండానే నిజ ప్రపంచ ప్రభావాన్ని చెబుతుంది; [బ్రౌజర్ ఉదంతం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) నడపగల ఆర్టిఫాక్ట్ లేకుండా, రూపొందించిన పరీక్ష మొదటి ప్రయత్నంలోనే ఉత్తీర్ణమైందని చెబుతుంది. | ప్రతి బాహ్య ఇంటిగ్రేషన్‌కూ ఇప్పుడు స్పష్టమైన **ధృవీకరించబడలేదు** ప్రోటోకాల్/అమలు పరిమితి ఉంది. మూల వివరణలు అనేవి కనుగొన్న ఫలితాలు, భద్రతా ధృవపత్రాలు లేదా కొలిచిన ఉత్పాదకత ఆధారాలు కావు. అందుబాటులో లేని SQL బ్లాగ్ ఆపాదింపు, ఆధారం లేని ఉదంతాలను తొలగించారు. |

ఇవి డాక్యుమెంటేషన్, నమూనా పునరుత్పాదకతకు సంబంధించిన కనుగొన్న అంశాలు. ఈ రికార్డు
ప్రైవేట్ దుర్బలత సమాచారాన్ని ప్రచురించదు లేదా సమగ్ర
భద్రతా అంచనా చేశామని చెప్పదు.

## మూలాలు, వెర్షన్ తనిఖీలు

ఈ [తాజా స్పెసిఫికేషన్ URL](https://modelcontextprotocol.io/specification/latest)
ఈ సమీక్ష సమయంలో దారిమళ్లింది `2026-07-28.md` కు. ఈ
[వెర్షన్‌తో కూడిన చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
స్టేట్‌లెస్ అభ్యర్థనలు, డిస్కవరీ, ఫలిత మెటాడేటా, కాష్ ఫీల్డ్‌లు,
పరీక్షల్లో ఉపయోగించిన ఎర్రర్-కోడ్ మార్పులను నిర్వచిస్తుంది.

అధికారిక Python SDK ట్యాగ్ `v2.3.0` GitHub Git Reference API ద్వారా
ఈ కమిట్‌కు పరిష్కరించబడింది: `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ఇన్‌స్టాల్ చేసిన ప్యాకేజీ ఈ వెర్షన్‌ను తెలిపింది: `2.3.0`. రిజిస్ట్రేషన్, ప్రాంప్ట్,
డిస్కవరీ, వినియోగ మూల లింక్‌లు [నమూనా READMEలో ఉన్నాయి](samples/python/README.md).
డొమైన్ ఫిక్చర్‌లు, సూత్రం అసలు బోధనా కోడ్.

బాహ్య సామర్థ్యాల వివరణలను ఈ ప్రచురణకర్త మూలాలతో తనిఖీ చేశారు:

| ప్రచురణకర్త రిపాజిటరీ | సమీక్షించిన రివిజన్ | మూలం |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) మరియు [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [వాడుక నిలిపివేత ప్రకటన](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL, Microsoft 365 Agents Toolkit వివరణలు
వాటి అమలులను పరిశీలించినవిగా కాకుండా Microsoft డైరెక్టరీకి ఆపాదించబడ్డాయి.
పది బాహ్య ఇంటిగ్రేషన్‌లలో ఏదైనా నడిపామని చెప్పడం లేదు.

## స్థానిక తనిఖీలను మళ్లీ అమలు చేయండి

PowerShellలో రిపాజిటరీ మూల డైరెక్టరీ నుంచి:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

నమోదు చేసిన రన్‌లో, వర్చువల్ ఎన్విరాన్‌మెంట్‌ను రిపాజిటరీలో కమిట్ చేయకుండా
సెషన్ ఆర్టిఫాక్ట్ నిల్వలో ఉంచారు. ఆదేశాలు ఆ
వాతావరణంలోని సంపూర్ణ Python ఎగ్జిక్యూటబుల్‌ను ఉపయోగించాయి; పైన ఉన్న
సాపేక్ష-పాత్ రూపం దానికి సమానమైన కంట్రిబ్యూటర్ వర్క్‌ఫ్లో.

| తనిఖీ | గమనించిన ఫలితం |
| --- | --- |
| రన్‌టైమ్ | Windows x64, CPython `3.13.17` |
| కొత్త డిపెండెన్సీల పునరుద్ధరణ | ఎగ్జిట్ 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ఎగ్జిట్ 0; `No broken requirements found.` |
| Python కంపైలేషన్ | ఎగ్జిట్ 0 |
| Pytest | ఎగ్జిట్ 0; `9 passed` |
| పత్రబద్ధం చేసిన క్లయింట్ | ఎగ్జిట్ 0; గమనించిన ఫీల్డ్‌లు క్రింద |
| Markdown లింట్ | ఎగ్జిట్ 0; CLI `0.24.2`, ఇంజిన్ `0.42.2` |

గమనించిన క్లయింట్ ఫీల్డ్‌లు (పూర్తి అవుట్‌పుట్ కాదు; ఒక):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ఉదాహరణ [ఇంటిగ్రేషన్ పరీక్షలు](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) వీటిని నిర్ధారిస్తాయి:

- కాషింగ్ నిలిపి, సర్వర్ నుంచి నిజమైన డిస్కవరీ; ఆ తర్వాత టైప్ చేసిన
  సామర్థ్య తనిఖీలు, సాధనాలు, రిసోర్స్‌లు, ప్రాంప్ట్‌లు.
- రెండు మద్దతు అంశాలు, మానవ సమీక్ష గుర్తులు, స్థిర ఆరోగ్య సంరక్షణ ఫిక్చర్,
  మరియు `"12.00"` ఆశించిన నష్ట ఫలితం.
- సున్నాతో సహా ఐదు ఆర్థిక సరిహద్దు కేసులు,/పూర్తి నష్టం పరిమితులు, గరిష్ఠ
  ఎక్స్‌పోజర్, అర సెంట్ వద్ద హాఫ్-రౌండ్-అప్ ప్రవర్తన.
- తెలియని వాటికి స్పష్టమైన ఎర్రర్‌లు/ఫిక్చర్ ఆర్గ్యుమెంట్‌లు లేకపోవడం, అలాగే పద్నాలుగు చెల్లని
  ఆర్థిక విలువలు; వీటిలో పరిమితి లేని, ప్రతికూల, పరిధికి వెలుపలి,
  అధిక ఖచ్చితత్వం, తప్పు రకం, శాస్త్రీయ సంకేతనం, చివరన న్యూలైన్ ఉన్న ఇన్‌పుట్‌లు ఉన్నాయి.
- రిసోర్స్ లేనప్పుడు JSON-RPC `-32602`.
- పూర్తి పత్రబద్ధ క్లయింట్‌ను ప్రత్యేక ప్రాసెస్‌గా నడపడం.
- ప్రారంభీకరణ లేకుండానే ముడి stdio డిస్కవరీ, జాబితాలు **చేయకుండా**, అవసరమైన ఫలిత
  మరియు కాష్ ఫీల్డ్‌లు, సర్వర్ గుర్తింపు మెటాడేటా, మద్దతు లేని వెర్షన్ `-32022`.

ముడి అభ్యర్థనలు హై-లెవల్ క్లయింట్ సీరియలైజేషన్‌పై ఆధారపడవు.
ఇది సమగ్ర ప్రోటోకాల్ అనుగుణత పరీక్ష కాదు.

## స్వతంత్ర Inspector CLI తనిఖీ

2026-12-03న, అధికారిక Inspector CLI ఈ వెర్షన్‌ను తెలిపింది: `2.17.0` మరియు
కొత్త సర్వర్ సాధనాలను విజయవంతంగా జాబితా చేసి పిలిచింది **ఆధునిక** మోడ్‌లో.
చదవడానికి మాత్రమే ఉన్న సోర్స్ చెక్‌అవుట్ ఈ వద్ద ఉందని ధృవీకరించారు:
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ఈ వెర్షన్‌ను తెలిపింది: `v26.14.0`. ఇది ఆ **సోర్స్ నుంచి బిల్డ్ చేసిన CLIకు ఆధారం;**,
ప్రచురిత npm ప్యాకేజీకి, బ్రౌజర్ UIకి లేదా Inspector ట్రీ ఆడిట్‌కు కాదు.

రెండు ఇన్వొకేషన్‌లూ సున్నా ఎగ్జిట్ కోడ్‌తో ముగిశాయి. `tools/list` మూడు సాధనాలను ఇచ్చింది:
`lookup_support_article`, `get_training_case`, మరియు `estimate_demo_expected_loss`.
పిలిచినప్పుడు `estimate_demo_expected_loss` ఇవి ఇచ్చింది: `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, మరియు `formula_version="demo-el-v1"`.

క్రింది ఆదేశాలు పైన పేర్కొన్న అదే Python వాతావరణాన్ని ఉపయోగిస్తాయి. దీన్ని సెట్ చేయండి `$node` కు
Node ఎగ్జిక్యూటబుల్‌ను, `$inspector` ను సోర్స్ బిల్డ్‌లోని
`clients\cli\build\index.js`కు, మరియు `$artifacts` ఇప్పటికే ఉన్న ప్రైవేట్ తాత్కాలిక
డైరెక్టరీకి; అందులో `inspector-client.json` ఉంటుంది `{}`. కాన్ఫిగరేషన్, స్థితి ఆ
తాత్కాలిక డైరెక్టరీలోనే ఉంటాయి; మరొకరి Inspector కాన్ఫిగరేషన్‌లో కాదు.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` దశాంశ ఇన్‌పుట్‌లను స్ట్రింగ్‌లుగా ఉంచుతుంది;
కీ/విలువల బలవంతపు మార్పిడిపై ఆధారపడదు. ప్రతి ఆదేశం తన స్వంత stdio సర్వర్ ప్రాసెస్‌ను ప్రారంభిస్తుంది.
నమోదు చేసిన రన్‌లో, పూర్తి ఫలిత JSON ఫైళ్లతో పాటు సంబంధిత
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, మరియు
`module07-inspector-loss.stderr.log` సెషన్ ఆర్టిఫాక్ట్ నిల్వలో ఉంచారు. పార್ಸ್ చేసిన
ఫలితాల్లో ఖచ్చితంగా మూడు సాధనాలు, విజయవంతమైన కృత్రిమ
ఆశించిన నష్టం ఫలితం ఉన్నాయని తనిఖీ చేశారు: `"12.00"`.

ఇది స్థానిక సర్వర్‌కే క్రాస్-క్లయింట్ ఆధారాన్ని జోడిస్తుంది. ఇది
బాహ్య ఇంటిగ్రేషన్‌లు, HTTP, UI వర్క్‌ఫ్లోలు లేదా పూర్తి ప్రోటోకాల్ అనుగుణతను ధృవీకరించదు.

## పరిమితులు, కొనసాగుతున్న ధృవీకరణ

**ధృవీకరించబడలేదు:** HTTP ట్రాన్స్‌పోర్ట్, హెడర్‌లు, రిమోట్ OAuth/ఆథరైజేషన్, క్లౌడ్
డిప్లాయ్‌మెంట్, బ్రౌజర్ వర్క్‌ఫ్లోలు, EHR/డేటాబేస్ ఇంటిగ్రేషన్‌లు, ప్రొవైడర్ కాల్‌లు,
వైద్య ప్రభావశీలత, రిస్క్-మోడల్ చెల్లుబాటు, అనుసరణ, బాహ్య సర్వర్
రివిజన్‌లు, Windows కాని వాతావరణంలో అమలు, CPython కాకుండా ఇతర రన్‌టైమ్
`3.13.17`లు. స్థానిక ఫిక్చర్ పరీక్షలకు వీటిలో ఏదీ అవసరం కాలేదు లేదా పరీక్షించబడలేదు.

డిపెండెన్సీలకు నిర్దిష్ట వెర్షన్‌లను నేరుగా పిన్ చేశారు; ఇది పూర్తి ట్రాన్సిటివ్ లాక్‌ఫైల్ కాదు.
భవిష్యత్తులో ప్యాకేజీలు అందుబాటులో ఉండటం, కొత్త వాతావరణంలో వాటిని పునరుద్ధరించడం కోసం కొత్త ఆధారాలు అవసరం.
ఈ తనిఖీలు విజయవంతం కావడం వల్ల భవిష్యత్తులో అవి తాజాగా లేదా సురక్షితంగా ఉంటాయని నిరూపించదు.

ధృవీకరణ ఒప్పందంలో ఇవి ఉన్నాయి: `requirements-test.txt`, పై pytest
ఆదేశం, పత్రబద్ధం చేసిన క్లయింట్ ఆదేశం. వీటిని
సమన్వయ root-CI యజమానికి అందించారు; ఈ మాడ్యూల్‌కే పరిమితమైన మార్పు root వర్క్‌ఫ్లోలను సవరించదు
లేదా ఆ వర్క్‌ఫ్లోలు నడిచాయని చెప్పదు.

సాధారణ ఆటోమేటెడ్ పునరనువాదం అవసరమయ్యే ఆంగ్ల మార్పులు:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, మరియు
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
కింద ఉన్న ఫైళ్లలో ఏవీ `translations/` లేదా `translated_images/` మార్చలేదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->