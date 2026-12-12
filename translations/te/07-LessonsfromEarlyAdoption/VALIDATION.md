# మాడ్యూల్ 07 ధృవీకరణ ఆధారాలు

**తనిఖీ చేసిన తేదీ:** 2026-12-03. **పరిధి:** ఇంగ్లీష్ మూలం మరియు కొత్త స్థానిక Python
నమూనా `07-LessonsfromEarlyAdoption` మాత్రమే. ఈ రికార్డు ధృవీకరించదు
ఇతర మాడ్యూల్‌లు, అనువదించిన కాపీలు, బాహ్య సర్వర్‌లు లేదా ఉత్పత్తి అమరికలను.

## ఫలితం

ప్రత్యామ్నాయ Python సర్వర్ మరియు క్లయింట్ అధికారిక
`mcp==2.3.0` ప్యాకేజీకి వ్యతిరేకంగా నడుస్తాయి. **తొమ్మిది సమీకరణ పరీక్షలు విజయవంతమయ్యాయి** పునరుద్ధరించిన తర్వాత
పిన్ చేసిన ప్రత్యక్ష డిపెండెన్సీలను కొత్త వాతావరణంలో. అవి నిజమైన
stdio సబ్‌ప్రాసెస్‌లు మరియు ముడి ఆధునిక అభ్యర్థనలను పరీక్షిస్తాయి; మాక్ చేసిన SDKను కాదు.

మూడు వ్యాపార సందర్భాలు ఉదాహరణలు మాత్రమే. ఇంతకుముందు పేర్కొన్న కస్టమర్
ఫలితాలు, అనుసరణ హామీలకు
వ్యాసాలలో ఆధారాలు లేవు; వాటిని తొలగించాం. నిజమైన కస్టమర్ ఫలితాలు ఇంకా **ధృవీకరించబడలేదు**.

## కనుగొన్న అంశాలు, ప్రత్యామ్నాయాలకు ఆధారాలు

క్రింది మూల లింకులు సమీక్షించిన బేస్‌లైన్‌కు పిన్ చేయబడ్డాయి,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`మారుతూ ఉండే బ్రాంచ్‌కు కాదు.

| కనుగొన్న అంశం | మూల ఆధారం | పరిష్కారం మరియు ఆధారం |
| --- | --- | --- |
| 07-01: మూలాధారంలేని దత్తతదారులు, సంఖ్యాపరమైన ఫలితాలు | [మద్దతు ఫలితం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ఖర్చు 30% తగ్గిందని, స్థిరత్వం 45% మెరుగైందని వాదిస్తుంది; [ఆర్థిక ఫలితం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) నియోజనాలు 40% వేగవంతమయ్యాయని వాదిస్తుంది. ఈ సంఖ్యలకు అధ్యయనం, కస్టమర్ గుర్తింపు, డేటాసెట్ లేదా కొలత పద్ధతి ఏదీ జతచేయలేదు. | **ధృవీకరించబడలేదు**, కొలిచిన ఫలితాలు కావు. [README.md](README.md) ఇప్పుడు కల్పిత సందర్భాలను గుర్తించి, వాటి రంగానికి సంబంధించిన పాఠాలను ఉంచి, ఫలితాలను ఎలా కొలవవచ్చో వివరిస్తుంది. ప్రత్యామ్నాయ పనితీరు గణాంకాలు ఏవీ పేర్కొనలేదు. |
| 07-02: Python భాగం అమలు చేయగల అధికారిక SDK ఉదాహరణ కాదు | [మూల దిగుమతులు, హ్యాండ్లర్‌లు](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) వాడుతాయి `modelcontextprotocol.create_server`, `ServerConfig`, అలాగే నిర్వచించని అప్లికేషన్ హ్యాండ్లర్‌లను. స్వచ్ఛమైన అధికారిక SDK వాతావరణంలో, `find_spec("modelcontextprotocol")` దిగుమతి చేసినప్పుడు `None`; `mcp.server.mcpserver.MCPServer` విజయవంతమయ్యాయి. | వీటితో భర్తీ చేశారు [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) మరియు [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), వీటికి ఆధారం [అధికారిక నమోదు ఉదాహరణ](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), అలాగే నిజమైన stdio పరీక్షలు. |
| 07-03: ఆరోగ్య సంరక్షణ భాగం, అనుసరణ హామీకి అమలు చేయగల ఆధారం లేదు | [మూల C# భాగం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) వాడుతుంది `MCPHostClient`, `EncryptionLevel.Medical`, అలాగే `HIPAACompliantAuthProvider` ప్యాకేజీ/లేని ప్రాజెక్ట్ అమలును; అయినప్పటికీ పూర్తి HIPAA అనుసరణ ఉందని వాదిస్తుంది. | అమలు చేసి పరీక్షించిన కృత్రిమ ఆరోగ్య సంరక్షణ సూచన సాధనంతో భర్తీ చేశారు. వైద్యపరమైన ఉపయోగకరత, అనుసరణ ఇంకా **ధృవీకరించబడలేదు**; వైద్యపరమైన లేదా చట్టపరమైన మూల్యాంకనం జరగలేదు. తొలగించిన భాగాన్ని కంపైల్ చేశామని వాదించడం లేదు. |
| 07-04: ఆర్థిక భాగానికి అమలు చేయగల రూపకల్పన లేదు | [మూల Java భాగం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) సూచిస్తుంది `org.mcp`, `SOCCompliantAccessControl`, అలాగే సోర్స్ లేదా బిల్డ్ మానిఫెస్ట్ లేని అప్లికేషన్-నిర్దిష్ట ప్రొవైడర్‌లను. | MCP ద్వారా పరిమిత దశాంశ గణనతో భర్తీ చేశారు. తెలిసిన ఫలితం, శూన్యం/నష్ట పరిమితులు, గరిష్ఠ ఎక్స్‌పోజర్, అర సెంట్ రౌండింగ్, చెల్లని ఇన్‌పుట్‌లను పరీక్షలు కవర్ చేస్తాయి. పాత భాగం Java కంపైలేషన్ **ధృవీకరించబడలేదు**; ఈ మాడ్యూల్‌లో పూర్తి Java ప్రాజెక్ట్ లేదు. |
| 07-05: పునర్నిర్మించిన Playwright, Azure ఉదాహరణలు ప్రచురణకర్త అమలు చేయగల రూపాలు కావు | [మూల బ్రౌజర్ కోడ్](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) వాడుతుంది `createServer` నుండి `modelcontextprotocol`; [Azure విభాగం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) నిర్వహిత హోస్టింగ్‌ను, ఒక `mcp.microsoft.com/v1` అనుకూల వనరును అమలు లేకుండానే చూపిస్తుంది. | ప్రచురణకర్త సోర్స్ లింకులు, స్పష్టమైన ప్రయోగ పరిమితులతో భర్తీ చేశారు. ఈ [Playwright సోర్స్](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) దాని వాస్తవ ప్యాకేజీని గుర్తిస్తుంది. ఈ [Azure సోర్స్](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) సేవా సాధనాలను రిమోట్ హోస్టింగ్‌ నుంచి వేరు చేస్తుంది. బాహ్య అమలుల్లో దేనినీ నడిపి పరీక్షించలేదు. |
| 07-06: సెటప్ సూచనల్లో సరిపోని ప్యాకేజీలు, పాత హోస్ట్ మార్గదర్శకం ఉన్నాయి | [మూల విక్రేత మార్గదర్శకం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code కాన్ఫిగరేషన్‌ను దీనికి పంపుతుంది `settings.json`; 278, 319, 338 పంక్తుల్లో పాత MarkItDown, Playwright, Dev Box ప్యాకేజీ పేర్లు పొందుపరిచారు. | [సవరించిన మార్గదర్శకం](microsoft-mcp-servers.md) ప్రస్తుత హోస్ట్ మార్గదర్శకం, పిన్ చేసిన ప్రచురణకర్త ఆధారాలకు లింక్ చేస్తుంది. సరైన డాక్యుమెంట్ గుర్తింపులు Python `markitdown-mcp`, npm `@playwright/mcp`మరియు డైరెక్టరీలో జాబితా చేసిన `@microsoft/devbox-mcp`లు. ఇన్‌స్టాలేషన్ ఇంకా **ధృవీకరించబడలేదు**; పిన్ చేయని ఒక-క్లిక్ ఆదేశాలను నిశ్శబ్దంగా ప్రత్యామ్నాయాలతో మార్చకుండా తొలగించారు. |
| 07-07: పాత Foundry ఆదేశం ప్రస్తుత సేవకు మార్గదర్శకం కాదు | [మూల Foundry సెటప్](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) ప్రయోగాత్మక Git-ఆధారిత అమలును ఇన్‌స్టాల్ చేస్తుంది. | ఆ [ప్రచురణకర్త నోటీసు](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ఆ సమాచారం పాతదని స్పష్టంగా పేర్కొని, రిమోట్ ప్రివ్యూకు దారి చూపుతుంది. మార్గదర్శకం ఇప్పుడు ఆ తేడాను అలాగే ఉంచుతుంది. ప్రివ్యూ అందుబాటు, ప్రోటోకాల్ మద్దతు ఇంకా **ధృవీకరించబడలేదు**. |
| 07-08: బాహ్య సర్వర్ వివరణలు అనుకూలత, ఫలితాలను అతిశయంగా చెబుతున్నాయి | [మూల అవలోకనం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) కొలతలు లేకుండానే వాస్తవ ప్రపంచ ప్రభావం ఉందని వాదిస్తుంది; [బ్రౌజర్ ఉదంతం](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) అమలు చేయగల కళాఖండం లేకుండానే, రూపొందించిన పరీక్ష మొదటి ప్రయత్నంలోనే ఉత్తీర్ణమైందని వాదిస్తుంది. | ప్రతి బాహ్య అనుసంధానానికి ఇప్పుడు స్పష్టమైన **ధృవీకరించబడని** ప్రోటోకాల్/అమలు పరిమితి ఉంది. సోర్స్ వివరణలు అన్వేషణ ఫలితాలు, భద్రతా ధృవీకరణలు లేదా కొలిచిన ఉత్పాదకత ఆధారాలు కావు. అందుబాటులో లేని SQL బ్లాగ్ ఆపాదన, ఆధారంలేని ఉదంతాలను తొలగించారు. |

ఇవి డాక్యుమెంటేషన్, నమూనా పునరుత్పాదకతకు సంబంధించిన కనుగొన్న అంశాలు. ఈ రికార్డు
ప్రైవేట్ దుర్బలత సమాచారాన్ని ప్రచురించదు; సమగ్ర
భద్రతా మూల్యాంకనం చేశామని కూడా వాదించదు.

## మూలాలు, సంస్కరణ తనిఖీలు

ఈ [తాజా స్పెసిఫికేషన్ URL](https://modelcontextprotocol.io/specification/latest)
ఈ సమీక్షలో `2026-07-28.md` కు దారి మళ్లింది. ఈ
[సంస్కరణల వారీ మార్పుల జాబితా](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
స్టేట్‌లెస్ అభ్యర్థనలు, అన్వేషణ, ఫలిత మెటాడేటా, కాష్ ఫీల్డ్‌లు,
పరీక్షలు ఉపయోగించిన ఎర్రర్ కోడ్ మార్పులను నిర్వచిస్తుంది.

అధికారిక Python SDK ట్యాగ్ `v2.3.0` GitHub Git reference API ద్వారా పరిష్కరించబడింది
ఈ కమిట్‌కు `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ఇన్‌స్టాల్ చేసిన ప్యాకేజీ తెలిపిన సంస్కరణ `2.3.0`. నమోదు, ప్రాంప్ట్,
అన్వేషణ, దత్తత సోర్స్ లింకులు [నమూనా READMEలో ఉన్నాయి](samples/python/README.md).
రంగానికి సంబంధించిన ఫిక్చర్‌లు, సూత్రం అసలు బోధనా కోడ్.

బాహ్య సామర్థ్యాల వివరణలను ఈ ప్రచురణకర్త మూలాలతో సరిపోల్చి తనిఖీ చేశారు:

| ప్రచురణకర్త రిపాజిటరీ | సమీక్షించిన రివిజన్ | మూలం |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [డైరెక్టరీ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) మరియు [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [వాడుక నిలిపివేత నోటీసు](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL, Microsoft 365 Agents Toolkit వివరణలు
వాటి అమలులను పరిశీలించినట్టు కాకుండా, Microsoft డైరెక్టరీకి ఆపాదించబడ్డాయి.
పది బాహ్య అనుసంధానాల్లో దేనినైనా నడిపి చూశామని వాదించడం లేదు.

## స్థానిక తనిఖీలను మళ్లీ అమలు చేయండి

రిపాజిటరీ మూల డైరెక్టరీ నుంచి PowerShellలో:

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

నమోదు చేసిన అమలులో, వర్చువల్ వాతావరణాన్ని రిపాజిటరీలో కమిట్ చేయకుండా
సెషన్ ఆర్టిఫాక్ట్ నిల్వలో ఉంచారు. ఆదేశాలు ఆ
వాతావరణంలోని Python ఎక్జిక్యూటబుల్‌కు పూర్తి మార్గాన్ని ఉపయోగించాయి; పై సాపేక్ష మార్గ రూపం
దానికి సమానమైన కంట్రిబ్యూటర్ కార్యప్రవాహం.

| తనిఖీ | గమనించిన ఫలితం |
| --- | --- |
| రన్‌టైమ్ | Windows x64, CPython `3.13.17` |
| కొత్త డిపెండెన్సీల పునరుద్ధరణ | నిష్క్రమణ కోడ్ 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | నిష్క్రమణ కోడ్ 0; `No broken requirements found.` |
| Python కంపైలేషన్ | నిష్క్రమణ కోడ్ 0 |
| Pytest | నిష్క్రమణ కోడ్ 0; `9 passed` |
| డాక్యుమెంట్ చేసిన క్లయింట్ | నిష్క్రమణ కోడ్ 0; గమనించిన ఫీల్డ్‌లు క్రింద |
| Markdown లింట్ | నిష్క్రమణ కోడ్ 0; CLI `0.24.2`, ఇంజిన్ `0.42.2` |

గమనించిన క్లయింట్ ఫీల్డ్‌లు (భాగం; పూర్తి అవుట్‌పుట్ కాదు):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ఈ [సమీకరణ పరీక్షలు](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) నిర్ధారించేవి:

- కాషింగ్ నిలిపివేసి సర్వర్ నుంచి వాస్తవ అన్వేషణ; ఆ తర్వాత టైప్ చేసిన
  సామర్థ్య తనిఖీలు, సాధనాలు, వనరులు, ప్రాంప్ట్‌లు.
- రెండు మద్దతు అంశాలు, మానవ సమీక్ష గుర్తులు, స్థిర ఆరోగ్య సంరక్షణ ఫిక్చర్,
  మరియు `"12.00"` ఆశించిన నష్ట ఫలితం.
- శూన్య/నుంచి పూర్తి నష్టం పరిమితులు, గరిష్ఠ
  ఎక్స్‌పోజర్, అర సెంట్ వద్ద హాఫ్-అప్ రౌండింగ్‌తో సహా ఐదు ఆర్థిక పరిమితి సందర్భాలు.
- తెలియని వాటికి స్పష్టమైన ఎర్రర్‌లు/లేని ఫిక్చర్ ఆర్గ్యుమెంట్‌లు, పద్నాలుగు చెల్లని
  ఆర్థిక విలువలు; వీటిలో పరిమితి లేని, ప్రతికూల, పరిధి దాటిన,
  అధిక ఖచ్చితత్వం, తప్పు రకం, శాస్త్రీయ సంకేతనం, చివరలో న్యూలైన్ ఉన్న ఇన్‌పుట్‌లు ఉన్నాయి.
- లేని వనరుకు JSON-RPC `-32602`.
- పూర్తి డాక్యుమెంట్ చేసిన క్లయింట్‌ను వేరే ప్రాసెస్‌గా నడపడం.
- ప్రారంభీకరణ **లేకుండానే ముడి stdio అన్వేషణ, జాబితాలు**, అవసరమైన ఫలిత
  మరియు కాష్ ఫీల్డ్‌లు, సర్వర్ గుర్తింపు మెటాడేటా, మద్దతు లేని సంస్కరణ `-32022`.

ముడి అభ్యర్థనలు హై-లెవల్ క్లయింట్ సీరియలైజేషన్‌పై ఆధారపడవు.
ఇది సమగ్ర ప్రోటోకాల్ అనుగుణత పరీక్ష కాదు.

## స్వతంత్ర Inspector CLI తనిఖీ

2026-12-03న, అధికారిక Inspector CLI తెలిపిన సంస్కరణ `2.17.0` మరియు
కొత్త సర్వర్ సాధనాలను **ఆధునిక** మోడ్‌లో విజయవంతంగా జాబితా చేసి పిలిచింది.
చదవడానికి మాత్రమే అనుమతించిన సోర్స్ చెక్‌అవుట్‌ను దీనితో ధృవీకరించారు
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js తెలిపినది `v26.14.0`. ఇది ఆ **సోర్స్ నుంచి నిర్మించిన CLIకి ఆధారం;**,
ప్రచురిత npm ప్యాకేజీకి, బ్రౌజర్ UIకి లేదా Inspector ట్రీ ఆడిట్‌కు కాదు.

రెండు ఆహ్వానాలూ సున్నా నిష్క్రమణ కోడ్‌తో ముగిశాయి. `tools/list` మూడు సాధనాలను ఇచ్చింది:
`lookup_support_article`, `get_training_case`, మరియు `estimate_demo_expected_loss`.
పిలిచినప్పుడు `estimate_demo_expected_loss` ఇచ్చింది `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, మరియు `formula_version="demo-el-v1"`.

క్రింది ఆదేశాలు పైన పేర్కొన్న అదే Python వాతావరణాన్ని ఉపయోగిస్తాయి. దీన్ని సెట్ చేయండి `$node` కు
Node ఎక్జిక్యూటబుల్‌ను, `$inspector` ను సోర్స్ బిల్డ్‌లోని
`clients\cli\build\index.js`కు, మరియు `$artifacts` ఉన్న ప్రైవేట్ తాత్కాలిక
డైరెక్టరీకి `inspector-client.json` తో `{}`. కాన్ఫిగరేషన్, స్థితి ఆ తాత్కాలిక డైరెక్టరీలోనే ఉంటాయి
మరొక వినియోగదారుడి Inspector కాన్ఫిగరేషన్‌లో కాదు.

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
కీ/విలువ బలవంతపు రకం మార్పుపై ఆధారపడదు. ప్రతి ఆదేశం తన సొంత stdio సర్వర్ ప్రాసెస్‌ను ప్రారంభిస్తుంది.
నమోదు చేసిన అమలులో పూర్తి ఫలిత JSON ఫైళ్లతో పాటు వాటికి సంబంధించిన
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, మరియు
`module07-inspector-loss.stderr.log` సెషన్ ఆర్టిఫాక్ట్ నిల్వలో ఉంచారు. పార్స్ చేసిన
ఫలితాల్లో సరిగ్గా మూడు సాధనాలు, విజయవంతమైన కృత్రిమ
ఆశించిన నష్టం ఫలితం ఉన్నాయో తనిఖీ చేశారు: `"12.00"`.

ఇది స్థానిక సర్వర్‌కు మాత్రమే మరో క్లయింట్ ఆధారాన్ని జోడిస్తుంది. ఇది
బాహ్య అనుసంధానాలు, HTTP, UI కార్యప్రవాహాలు లేదా పూర్తి ప్రోటోకాల్ అనుగుణతను ధృవీకరించదు.

## పరిమితులు, కొనసాగుతున్న ధృవీకరణ

**ధృవీకరించబడలేదు:** HTTP రవాణా, హెడర్‌లు, రిమోట్ OAuth/అధికారీకరణ, క్లౌడ్
నియోజనం, బ్రౌజర్ కార్యప్రవాహాలు, EHR/డేటాబేస్ అనుసంధానాలు, ప్రొవైడర్ కాల్‌లు,
వైద్యపరమైన ప్రభావశీలత, రిస్క్ మోడల్ చెల్లుబాటు, అనుసరణ, బాహ్య సర్వర్
రివిజన్‌లు, Windows-యేతర అమలు, CPython కాకుండా ఇతర రన్‌టైమ్
`3.13.17`సంస్కరణలు. స్థానిక ఫిక్చర్ పరీక్షలకు వీటిలో ఏదీ అవసరం కాలేదు లేదా పరీక్షించబడలేదు.

డిపెండెన్సీలకు ప్రత్యక్ష సంస్కరణ పిన్‌లు ఉన్నాయి; పూర్తి ట్రాన్సిటివ్ లాక్‌ఫైల్ లేదు.
భవిష్యత్తులో ప్యాకేజీలు అందుబాటులో ఉండటం, కొత్త స్వచ్ఛమైన పునరుద్ధరణలకు కొత్త ఆధారాలు కావాలి.
ఈ తనిఖీలు విజయవంతం కావడం భవిష్యత్తులోనూ తాజాదనం లేదా భద్రత ఉంటుందని నిరూపించదు.

ధృవీకరణ ఒప్పందంలో ఇవి ఉన్నాయి: `requirements-test.txt`, pytest
పై ఆదేశం, డాక్యుమెంట్ చేసిన క్లయింట్ ఆదేశం. వీటిని
సమన్వయించే రూట్-CI యజమానికి అందించారు; ఈ మాడ్యూల్-మాత్రపు మార్పు రూట్ వర్క్‌ఫ్లోలను సవరించదు
లేదా ఆ వర్క్‌ఫ్లోలు నడిచాయని వాదించదు.

సాధారణ స్వయంచాలక పునఃఅనువాదం అవసరమయ్యే ఇంగ్లీష్ మార్పులు:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, మరియు
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
క్రింది ఫైళ్లలో `translations/` లేదా `translated_images/` ఎలాంటి మార్పులూ చేయలేదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->