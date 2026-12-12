# బహుళ రౌండ్-ట్రిప్ వినియోగదారు ఇన్‌పుట్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

అసలు టూల్ అభ్యర్థనను తెరిచి ఉంచకుండా, నోట్ శైలిని ఎంచుకోమని వినియోగదారుని అడగడం
తెరిచి ఉంచకుండా. సర్వర్ తిరిగి ఇస్తుంది `input_required`; క్లయింట్ నిర్ణయాన్ని పొందుతుంది, ఆపై
కొత్త అభ్యర్థన IDతో మళ్లీ ప్రయత్నిస్తుంది. ఈ టూల్ కేవలం వచనాన్ని ప్రివ్యూ చేస్తుంది: ఇది
మోడల్‌ను పిలవదు, ఫైల్‌ను సేవ్ చేయదు లేదా వాస్తవ ప్రపంచంలో చర్య తీసుకోదు.

## అభ్యాస లక్ష్యాలు

- ప్రతి అభ్యర్థనలోని క్లయింట్ సామర్థ్యాల్లో ఫారమ్ ఎలిసిటేషన్‌ను ప్రకటించండి.
- గుర్తించండి `input_required`, `inputRequests`, మరియు రక్షిత `requestState`.
- స్థితిని మార్చకుండా తిరిగి పంపండి `inputResponses` మరియు కొత్త JSON-RPC IDతో.
- ఆమోదం, తిరస్కరణ, రద్దు, తప్పుగా రూపొందిన సమాధానాలు, గడువు ముగిసిన స్థితిని నిర్వహించండి.
- రిప్లే నిరోధాన్ని హామీ ఇవ్వకుండా లేదా వినియోగదారు ఇన్‌పుట్‌ను అధికారంగా పరిగణించకుండా, కొనసాగింపును దాని అభ్యర్థికీ ఆర్గ్యుమెంట్లకీ కట్టుబరచండి
  నివారణ లేదా వినియోగదారు ఇన్‌పుట్‌ను అధికారంగా పరిగణించడం.
- మీ క్లయింట్‌కు తెలియని `resultType` దానిని ఇలా పరిగణించే బదులు తిరస్కరించండి
  పూర్తయినదిగా.
- URL-mode ఎలిసిటేషన్‌తో రహస్యాన్ని సేకరించండి: ఖచ్చితమైన గమ్యస్థానాన్ని చూపించి, సమ్మతి అడిగి, ముందుగానే ఎప్పుడూ పొందవద్దు, ఫలితం కోసం అసలు అభ్యర్థననే మళ్లీ ప్రయత్నించండి.
  సమ్మతి అడిగి, ముందుగా ఎప్పుడూ పొందవద్దు, ఫలితం కోసం అసలు అభ్యర్థననే మళ్లీ ప్రయత్నించండి.

## పూర్వావసరాలు

పూర్తి చేయండి [క్లయింట్ పాఠాన్ని](../02-client/README.md) మరియు
[స్టేట్‌లెస్ అభ్యర్థనలు](../17-stateless-core/README.md). ఒక అమలును ఎంచుకోండి:

| భాష | రన్‌టైమ్ | స్థిరపరచిన SDK | సూచనలు |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python పరిష్కారం](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript పరిష్కారం](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` మరియు ASP.NET Core integration 2.4.1 | [C# పరిష్కారం](solution/dotnet/README.md) |

క్లౌడ్ వనరులు లేదా మోడల్ ఆధారాలు అవసరం లేదు. ఇవి రిపోజిటరీలోని
లక్ష్య వెర్షన్‌లు; మద్దతు ఇచ్చే అత్యంత పాత విడుదలలు కావు. చూడండి
[మద్దతు కనిష్ఠ వెర్షన్‌ల పట్టిక](../../working/mcp-2026-07-28-migration.md#sdk-support).
Javaలో URL-mode క్లయింట్ మాత్రమే ఉంది; చూడండి
[సామ్య వ్యాయామం (Java)](#parity-exercise-java). Rust ఇక్కడ అమలు చేయబడలేదు;
అది లేకపోవడం SDK ఫీచర్ పరిమితికి ఆధారం కాదు.

## మార్పిడిని నడిపి గమనించండి

మీ భాషకు సంబంధించిన READMEని అనుసరించండి. క్లయింట్ డిఫాల్ట్‌గా నిజమైన STDIO సర్వర్‌ను ప్రారంభిస్తుంది.
HTTP కోసం, సర్వర్‌ను దీనితో ప్రారంభించండి `--http`, ఆపై క్లయింట్‌కు పంపండి
`--url http://127.0.0.1:8018/mcp` .

| దశ | వాస్తవ ప్రవర్తన |
| --- | --- |
| ఇన్‌పుట్‌కు ముందు | క్లయింట్ పిలుస్తుంది `preview_note` దీనితో `topic: "MCP"` మరియు ఫారమ్-ఎలిసిటేషన్ సామర్థ్య మెటాడేటాతో. |
| ఇన్‌పుట్ అవసరం | సర్వర్ ఆ అభ్యర్థనను దీనితో పూర్తి చేస్తుంది `resultType: "input_required"`, ఒక `style` ఇన్‌పుట్ అభ్యర్థన; దాని మెథడ్ `elicitation/create`అని ఉంటుంది, అలాగే రక్షిత కొనసాగింపు స్థితి ఉంటుంది. |
| వినియోగదారు నిర్ణయం | క్లయింట్ అడుగుతుంది `brief`, `detailed`, `decline`, లేదా `cancel`. గుర్తించని ఇన్‌పుట్ ఆమోదం కాదు. సర్వర్ నుంచి క్లయింట్‌కు ఎలాంటి అభ్యర్థన పంపబడదు. |
| మళ్లీ ప్రయత్నం | క్లయింట్ అదే ఆర్గ్యుమెంట్లతో, కొత్త JSON-RPC IDతో, ఖచ్చితమైన `requestState`మరియు `inputResponses.style`తో అదే టూల్‌ను పిలుస్తుంది. అవసరమైన మెటాడేటా అంతా మళ్లీ పంపబడుతుంది. |
| పూర్తి | సర్వర్ స్థితిని, సమాధానాన్ని ధృవీకరించి, తిరిగి ఇస్తుంది `resultType: "complete"`ఆమోదం `brief` ఇస్తుంది `brief note about MCP`; తిరస్కరణ/రద్దు చేస్తే నోట్ లేని ఎర్రర్ ఫలితం వస్తుంది. |

Python, TypeScriptలు రెండు కాల్‌లను స్పష్టంగా చూపిస్తాయి. C# తన SDK యొక్క
ఎలిసిటేషన్ హ్యాండ్లర్, ఆటోమేటిక్ మళ్లీ ప్రయత్నాన్ని ఉపయోగిస్తుంది; వైర్ పరీక్షలు దాని కొత్త IDని,
మార్పులేని స్థితిని, ఆర్గ్యుమెంట్లను, ఇన్‌పుట్ ప్రతిస్పందనను ఊహించకుండా ధృవీకరిస్తాయి.

ఆ సామర్థ్యం లేకుండా ఫారమ్ ఇన్‌పుట్ కోరితే తిరిగి వస్తుంది `-32021`. Python మరియు C#
ప్రతి టూల్ కాల్‌లో దాన్ని స్పష్టంగా తనిఖీ చేస్తాయి. TypeScript ఎలిసిటేషన్ సహాయకం తనిఖీ చేస్తుంది
ఇన్‌పుట్ అభ్యర్థనను తిరిగి ఇచ్చేటప్పుడు, సమాధానం లేనందున మళ్లీ అడిగినా కూడా.
ఇప్పటికే పూర్తయిన ప్రివ్యూను తిరిగి ఇవ్వడానికి ఎలిసిటేషన్ అవసరం లేదు. ఈ మూడు
SDK క్లయింట్లు తమ మళ్లీ ప్రయత్నాల్లోనూ ఫారమ్ సామర్థ్యాన్ని ప్రకటిస్తూనే ఉంటాయి.

### తనిఖీ చేయండి `resultType` చర్య తీసుకునే ముందు

ది [ప్రాథమిక ప్రోటోకాల్](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
ఫలితాల కోసం మూడు నియమాలను నిర్దేశిస్తుంది:

- ఫలితంలో **తప్పనిసరిగా** ఇది ఉండాలి `resultType`. revision 2026-07-28లోని సర్వర్
  దీన్ని వదిలేస్తే, అది చెల్లని ఫలితాన్ని పంపినట్లే.
- క్లయింట్‌కు తెలియని `resultType` విలువను **తప్పనిసరిగా** చెల్లనిదిగా పరిగణించాలి. మద్దతు ఉన్న సమితిలో ప్రధాన విలువలు,
  మరియు `complete` ఉన్నాయి
  `input_required`, అలాగే ప్రకటించిన ఎక్స్‌టెన్షన్‌ల విలువలు
  సామర్థ్యాల ద్వారా. ఈ క్లయింట్ ఏవీ ప్రకటించదు.
- క్లయింట్లు **తప్పనిసరిగా** లేని దాన్ని `resultType` గా పరిగణించాలి `complete` కేవలం
  మునుపటి ప్రోటోకాల్ రివిజన్‌లలోని సర్వర్‌లతో వెనుకబడిన అనుకూలత కోసం; అవి
  ఈ ఫీల్డ్‌ను పంపవు.

2026-07-28లోని `resultType` కనెక్షన్‌లో
వంటి తెలియని స్ట్రింగ్‌ను అంగీకరిస్తుంది `"mystery"`. Python
క్లయింట్లు ఆ లోటును చిన్న `known()` తనిఖీతో పూడుస్తాయి; అది ఫలితాన్ని ముద్రించే బదులు ఎర్రర్‌ను లేవనెత్తుతుంది
. `test_result_type.py` నిజమైన సర్వర్‌పై రెండు సందర్భాలనూ నిరూపిస్తుంది.
నిజమైన సర్వర్‌పై రెండు సందర్భాలనూ నిరూపిస్తుంది.

## కొనసాగింపు స్థితిని రక్షించండి

> [!WARNING]
> HTTP మోడ్‌లో బోధన కోసం పబ్లిక్ ఐడెంటిటీలు ఉపయోగిస్తారు `Bearer local-alice` మరియు
> `Bearer local-bob`. ఇవి ప్రొడక్షన్ ధృవీకరణకు పనికిరావు: మరో స్థానిక
> వినియోగదారు వీరిలో ఎవరిదైనా వేషం వేయవచ్చు. లిసనర్‌లు loopback చిరునామాకు మాత్రమే బైండ్ అవుతాయి, Host‌ను పరిమితం చేస్తాయి,
> బ్రౌజర్ Origin హెడర్‌లను తిరస్కరిస్తాయి. వీటిని బయటకు బహిర్గతం చేయవద్దు లేదా టన్నెల్ చేయవద్దు.

సర్వర్ ఈ స్థానిక సరిహద్దులోనే గుర్తింపును నిర్ణయిస్తుంది; ఎప్పుడూ `clientInfo`
లేదా టూల్ ఆర్గ్యుమెంట్ నుంచి కాదు. STDIO ప్రాసెస్ సరిహద్దును ఉపయోగిస్తుంది, కాగా `local-process`.
ప్రొడక్షన్ డిప్లాయ్‌మెంట్‌లకు స్వతంత్రంగా ధృవీకరించిన ఆధారాలు, ప్రతి కాల్‌కూ
అధికార తనిఖీ అవసరం.

| అమలు | స్థితి రక్షణ |
| --- | --- |
| Python | `RequestStateSecurity` యాదృచ్ఛిక ప్రాసెస్-స్థానిక కీ, గడువు, SDK అభ్యర్థన బైండింగ్, కాలర్-బైండింగ్ కాల్‌బ్యాక్‌తో. |
| TypeScript | `createRequestStateCodec` యాదృచ్ఛిక కీ, గడువుతో; సంతకం చేసిన మెథడ్/కాలర్ బైండింగ్‌తో పాటు, రీట్రైలో తనిఖీ చేసే రక్షిత టూల్/టాపిక్ విలువలతో. టోకెన్ సంతకం చేయబడుతుంది, **గుప్తీకరించబడదు**. |
| C# | ASP.NET Core తాత్కాలిక, కాలపరిమిత డేటా రక్షణ; రక్షిత కాలర్, మెథడ్, టూల్, టాపిక్‌లను రీట్రైలో తనిఖీ చేస్తుంది. వినియోగదారు ప్రొఫైల్‌లో కీలు రాయబడవు. |

స్థితి పది నిమిషాల తర్వాత గడువు ముగుస్తుంది. పరీక్షలు `SAMPLE_STATE_TTL_SECONDS=1` ని
దీర్ఘ నిరీక్షణ లేకుండా గడువు ముగియడాన్ని పరీక్షించడానికి ఉపయోగిస్తాయి. అన్ని అమలుల్లోనూ రీస్టార్ట్
తర్వాత కీలు పోతాయి. నిజమైన బహుళ-ఇన్‌స్టాన్స్ డిప్లాయ్‌మెంట్‌కు సురక్షితంగా పంచుకున్న కీలు,
స్థిరమైన గుర్తింపు సరిహద్దు అవసరం.

టోకెన్‌లను క్లయింట్‌లకు అర్థంకాని విధంగా ఉంచండి; వాటిలో రహస్యాలను పెట్టవద్దు. సమగ్రత,
గడువు ఉన్నంత మాత్రాన టోకెన్ ఒక్కసారి మాత్రమే వాడబడుతుందని కాదు. పరీక్ష ఉద్దేశపూర్వకంగా చెల్లుబాటయ్యే
కొనసాగింపును మళ్లీ ఉపయోగించి, అదే హానిలేని ప్రివ్యూను పొందుతుంది. స్థితిని మార్చే టూల్‌కు
శాశ్వతమైన కాలర్-బౌండ్ ఐడెంపోటెన్సీ లేదా లావాదేవీ నాన్స్ వినియోగం అవసరం.
ఇన్‌పుట్ ధృవీకరణ, వినియోగదారు సమ్మతి అధికార తనిఖీకి ప్రత్యామ్నాయం కావు.

## ప్రవర్తనను ధృవీకరించండి

ప్రతి భాష తన నిజమైన SDK సర్వర్‌పై అదే ఐదు పరీక్షలను నడుపుతుంది. అవి
రెండు ట్రాన్స్‌పోర్ట్‌లు, నిజమైన SDK క్లయింట్లు, ప్రకటించిన సామర్థ్యాలు, ఆమోదం/తిరస్కరణ/
రద్దు, చెల్లని శైలులు, లేని సమాధానాలు, ట్యాంపరింగ్, కాలర్/టాపిక్ మార్పులు,
గడువు ముగియడం, సురక్షిత రీప్లేను కవర్ చేస్తాయి. ఫార్వార్డింగ్ HTTP రికార్డర్ SDK క్లయింట్ కొత్త
రీట్రై IDని, స్థితిని ఖచ్చితంగా తిరిగి పంపడాన్ని తనిఖీ చేస్తుంది. పరీక్షలు నిర్ణీత సమాధానాలను
పరీక్ష కోసం ప్రారంభించిన క్లయింట్‌కే ఇస్తాయి; సాధారణ క్లయింట్ వినియోగదారు ఎంపిక కోసం వేచి ఉంటుంది.

ప్రతి సర్వర్‌ను కనుగొని, జాబితా చేయడానికి Inspector 2.18.0ను ఆధునిక మోడ్‌లో ఉపయోగించండి `preview_note`.
Inspector 2.17.0తో నమోదు చేసిన പരിശോധനలో **టూల్ కనుగొనడం మాత్రమే జరిగింది**, ఇంటరాక్టివ్ MRTR పూర్తి కాలేదు
పూర్తి ఇన్‌పుట్ మార్పిడి కోసం SDK క్లయింట్ లేదా పరీక్షలను ఉపయోగించండి.

నిజమైన `server/discover`
అభ్యర్థనకు సర్వర్ సమాధానం ఇచ్చిన తర్వాతే HTTP పరీక్షలు ప్రారంభమవుతాయి. భాగస్వామ్య `readiness.py` సహాయకం గరిష్ఠంగా 20
సెకన్ల పాటు బ్యాక్‌ఆఫ్‌తో మళ్లీ ప్రయత్నించి, చివరి ఎర్రర్‌తో విఫలమవుతుంది; అందువల్ల నెమ్మదైన మెషీన్ తప్పుడు
విఫలతకు కారణం కాదు. సర్వర్‌లు తమ URLను ముద్రించే ముందే వినడం ప్రారంభిస్తాయి.

## ఆధారాలను బహిర్గతం చేయకుండా బ్రౌజర్‌లో అడగండి

ఫారమ్ అనేది రిసెప్షనిస్ట్ అడిగిన ప్రశ్నకు బిగ్గరగా సమాధానం చెప్పినట్లే: రిసెప్షనిస్ట్
మీ సమాధానం విని దాన్ని ముందుకు పంపిస్తారు. URL మోడ్‌లో రిసెప్షనిస్ట్ మిమ్మల్ని
బ్యాంకుకు చెందిన ప్రైవేట్ గదికి చూపించినట్లుంటుంది. మీరు ఆ
గదిలో PIN టైప్ చేస్తారు; రిసెప్షనిస్ట్ దాన్ని ఎప్పటికీ వినరు. మీరు తిరిగొచ్చాక,
రిసెప్షనిస్ట్ మళ్లీ బ్యాంకును అడుగుతారు; మీరు పూర్తి చేశారో లేదో బ్యాంకు చెబుతుంది.

ఈ ల్యాబ్‌లో రిసెప్షనిస్ట్ MCP క్లయింట్, ప్రైవేట్ గది సర్వర్ హోస్ట్ చేసే చిన్న పేజీ
— `127.0.0.1`—మళ్లీ అడగడం అసలు టూల్ కాల్‌ను
మళ్లీ ప్రయత్నించడమే. ఆ `demo_forecast` టూల్‌కు కల్పిత సూచనను తిరిగి ఇవ్వడానికి కల్పిత API కీ అవసరం
. ఆ కీ క్లయింట్‌కు, దాని లాగ్‌లకు లేదా మోడల్‌కు ఎప్పుడూ చేరదు.
ఈ భాగం Pythonలో మాత్రమే అమలైంది.

### ఫಾರమ్ మోడ్ లేదా URL మోడ్ ఎంచుకోండి

| | ఫಾರమ్ మోడ్ (`preview_note`) | URL మోడ్ (`demo_forecast`) |
| --- | --- | --- |
| సర్వర్ పంపేది | `mode: "form"`, `message`, మరియు `requestedSchema` | `mode: "url"`, `message`, మరియు `url`; ఫీల్డ్‌లు లేవు |
| వ్యక్తి సమాధానం ఇస్తారు | క్లయింట్ స్వంత UIలో | సర్వర్ పేజీలో, బ్రౌజర్‌లో |
| క్లయింట్ తిరిగి పంపేది | `accept` దీనితో `content`, `decline`, లేదా `cancel` | `accept` (సమ్మతి మాత్రమే), `decline`, లేదా `cancel`; కంటెంట్ లేదు |
| సమాధానాన్ని ఎవరు చూస్తారు | క్లయింట్, ఆపై సర్వర్ | సర్వర్ మాత్రమే |
| దీన్ని ఉపయోగించాల్సింది | నోట్ శైలి వంటి సున్నితంకాని ఎంపికలకు | పాస్‌వర్డ్‌లు, API కీలు, యాక్సెస్ టోకెన్‌లు, చెల్లింపు ఆధారాలకు |
| క్లయింట్ ఎంపిక | `elicitation.form` (ఖాళీ `elicitation` ఆబ్జెక్ట్ కూడా ఫారమ్ అని అర్థం) | `elicitation.url` |

> [!IMPORTANT]
> సర్వర్‌లు **చేయకూడదు** పాస్‌వర్డ్‌లు, API కీలు, యాక్సెస్
> టోకెన్‌లు లేదా చెల్లింపు ఆధారాలు கேட்க ఫారమ్ మోడ్‌ను ఉపయోగించకూడదు; மேலும் **తప్పనిసరిగా** వాటికి URL మోడ్‌ను ఉపయోగించాలి
> ([ఎலிசಿಟేషన్: వినియోగదారు పరస్పర చర్య నమూనా](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> డెమో అయినా ఫారమ్‌కు పాస్‌వర్డ్ ఫీల్డ్‌ను ఎప్పుడూ జోడించవద్దు.

### మార్పిడిని అనుసరించండి

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **ఎంపికను ప్రకటించండి.** క్లయింట్ ప్రకటిస్తుంది
   `{"elicitation": {"form": {}, "url": {}}}` ప్రతి అభ్యర్థనలోని
   `_meta["io.modelcontextprotocol/clientCapabilities"]`లో. సర్వర్‌లు **చేయకూడదు**
   క్లయింట్ మద్దతివ్వని మోడ్‌ను పంపకూడదు
   ([సామర్థ్యాలు](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   అది లేకపోతే `url`సర్వర్ ఎర్రర్‌ను తిరిగి ఇస్తుంది `-32021` తో
   `data.requiredCapabilities` లింక్‌ను సృష్టించదు. ఫారమ్ ప్రత్యామ్నాయం ఉండదు,
   ఎందుకంటే రహస్యానికి ఫారమ్ మోడ్ ఉపయోగించలేం. మీరు ఏదైనా
   పాస్ చేసినప్పుడు Python SDK రెండు మోడ్‌లనూ ప్రకటిస్తుంది `elicitation_callback`కాబట్టి `url_client.py` రద్దు చేస్తుంది
   తాను చూపించని ఫారమ్ అభ్యర్థనలను.
2. **గుర్తింపును అస్పష్టంగా ఉంచండి.** లింక్ చివర యాదృచ్ఛిక 32-అక్షరాల ID ఉంటుంది. అందులో
   వినియోగదారు పేరు, నగరం లేదా కీ ఏదీ ఉండదు. సర్వర్ యజమాని, గడువును తన
   మెమరీలో ఉంచి, అదే IDని `requestState`లో పెడుతుంది; అది `MCPServer` సీల్ చేస్తుంది, అందువల్ల
   క్లయింట్ దాన్ని చదవలేడు లేదా మార్చలేడు.
3. **సమ్మతి అడగండి.** క్లయింట్ ఏ సర్వర్ అడుగుతోందో, కారణాన్ని,
   పూర్తి URLని, హైలైట్ చేసిన హోస్ట్‌ను చూపిస్తుంది; అలాగే Punycode, కలగలిపిన
   వచనం, `@`ముందు, HTTPS కాని పేజీల గురించి హెచ్చరికలు చూపిస్తుంది. కేవలం `open` మాత్రమే బ్రౌజర్‌ను తెరుస్తుంది; మరే ఇతర
   సమాధానమైనా రద్దు అవుతుంది. క్లయింట్ URLను లేదా దాని మెటాడేటాను ఎప్పుడూ పొందదు.
4. **బయట వేరుగా పూర్తి చేయండి.** అభ్యర్థనను ప్రారంభించిన అదే వ్యక్తి నుంచే పేజీ కీని అంగీకరిస్తుంది
   తన స్వంత మూలం నుంచే, ఒక్కసారి మాత్రమే.
5. **ఫలితం కోసం మళ్లీ ప్రయత్నించండి.** `accept` అంటే “నేను సమ్మతించాను”; “నేను పూర్తి చేశాను” అని కాదు.
   క్లయింట్ అసలు `tools/call` ను కొత్త JSON-RPC IDతో మళ్లీ ప్రయత్నిస్తుంది;
   అదే ఆర్గ్యుమెంట్లు, ఖచ్చితమైన `requestState`మరియు `inputResponses.connect`.
   సర్వర్ తన స్వంత నిల్వను తనిఖీ చేస్తుంది. పేజీ ఇంకా పూర్తి కాకపోతే, సర్వర్
   మరొక `input_required` అదే లింక్‌తో తిరిగి ఇస్తుంది; క్లయింట్
   మళ్లీ సమ్మతి అడగదు
   ([URL-mode అభ్యర్థనలు](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 తొలగించింది `notifications/elicitation/complete` మరియు
`elicitationId` ఫీల్డ్‌ను. అసలు
అభ్యర్థనను మళ్లీ ప్రయత్నించడం ద్వారా క్లయింట్ ఫలితాన్ని తెలుసుకుంటుంది; మళ్లీ ప్రయత్నాలను గుర్తించాల్సిన సర్వర్‌లు తమ స్వంత ఐడెంటిఫయర్‌ను ఇందులో పెడతాయి
`requestState` ([changelog item 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
పూర్తి అయినట్లు తెలిపే నోటిఫికేషన్ కోసం వేచి ఉండవద్దు.

### URL-mode ప్రయోగశాలను అమలు చేయండి

లో `solution/python`, దీనిలోని వాతావరణం
[Python పరిష్కారం](solution/python/README.md) సక్రియంగా ఉన్నప్పుడు:

```powershell
python -W error url_client.py
```

టైప్ చేయండి `open`. మీ డిఫాల్ట్ బ్రౌజర్ పేజీని తెరుస్తుంది. ఈ పేరుతో సైన్ ఇన్ చేయండి `local-process`,
ఇలాంటి కల్పిత కీని నమోదు చేయండి `demo-key-12345` (8-64 అక్షరాలు, అంకెలు, హైఫన్‌లు లేదా
అండర్‌స్కోర్‌లు), ఆపై ఎంచుకోండి **కనెక్ట్ చేయండి**. టెర్మినల్‌కు తిరిగి వెళ్లి Enter నొక్కండి.
ప్రతి అమలులో పోర్ట్, లింక్ ID మారుతాయి:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

మీరు పని పూర్తి కాకముందే Enter నొక్కితే, రెండో
`input_required` లైన్ కనిపిస్తుంది మరియు `The server says the browser step isn't finished yet.`
మళ్లీ అమలు చేసి టైప్ చేయండి `decline` స్పష్టమైన విజయవంతం కాని ఫలితాన్ని చూడటానికి:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

ఉపయోగించండి `--no-browser` బ్రౌజర్‌ను తెరవడానికి బదులుగా URLను ముద్రించడానికి. HTTP కోసం,
అమలు చేయండి `python -W error url_server.py --http` ఒక టెర్మినల్‌లో, మరియు
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` మరొకదానిలో.
క్లయింట్ పంపేది `Bearer local-alice`, కాబట్టి పేజీలో ఈ పేరుతో సైన్ ఇన్ చేయండి `local-alice`.
ఈ బోధనా సైన్-ఇన్‌లు బహిరంగమైనవి; నిజమైన పేజీ దాని స్వంత సైన్-ఇన్‌ను ఉపయోగిస్తుంది, ఉదాహరణకు
OpenID Connect సెషన్.

### ప్రయోగశాల భద్రతా నియమాలను ఎలా పాటిస్తుంది

అన్ని నియమాలు
[వివరణ కోరే పేజీ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
నుండి వచ్చాయి; వేరుగా పేర్కొన్నవి మినహా.

| నియమం | బలం | ఈ ప్రయోగశాలలో |
| --- | --- | --- |
| సమాచారాన్ని ఏ సర్వర్ కోరుతోందో చూపించండి | క్లయింట్ **తప్పనిసరి** | ప్రాంప్ట్‌లో సర్వర్ పేరు, దాని రవాణా విధానం పేర్కొనబడతాయి. |
| స్పష్టమైన తిరస్కరణ, రద్దు ఎంపికలను అందించండి | క్లయింట్ **తప్పనిసరి** | `decline` మరియు `cancel` ప్రాంప్ట్ వద్ద; `cancel` వేచి ఉన్నప్పుడు. |
| URL లేదా దాని మెటాడేటాను ముందుగా పొందవద్దు | క్లయింట్ **చేయకూడదు** | క్లయింట్ పేజీకి ఎప్పుడూ కనెక్ట్ కాదు; ప్రతి పేజీ అభ్యర్థనను పరీక్షలు లెక్కిస్తాయి. |
| స్పష్టమైన సమ్మతి లేకుండా URLను తెరవవద్దు | క్లయింట్ **చేయకూడదు** | మాత్రమే `open` బ్రౌజర్‌ను ప్రారంభిస్తుంది. |
| సమ్మతికి ముందు పూర్తి URLను చూపించండి | క్లయింట్ **తప్పనిసరి** | `Full URL:` లైన్, ASCII కాని అక్షరాలను ఎస్కేప్ చేసి చూపిస్తుంది. |
| డొమైన్‌ను హైలైట్ చేయండి; Punycode గురించి హెచ్చరించండి | క్లయింట్ **చేయాలి** | `Destination: >>> host <<<` మరియు హెచ్చరికలు. |
| క్లయింట్, మోడల్ కంటెంట్‌ను లేదా ఇన్‌పుట్‌ను చూడలేని విధంగా URLను తెరవండి | క్లయింట్ **తప్పనిసరి** | సిస్టమ్ బ్రౌజర్ దాన్ని తెరుస్తుంది; క్లయింట్ పేజీని ఎప్పుడూ చదవదు. |
| URLలో తుది వినియోగదారు డేటా లేదా ముందస్తు ప్రమాణీకరణతో లభించే ప్రాప్యత ఉండకూడదు | సర్వర్ **ఉండకూడదు** | లింక్‌లో యాదృచ్ఛిక ID మాత్రమే ఉంటుంది; పేజీకి ఇంకా సైన్ ఇన్ అవసరం. |
| దశను పూర్తి చేసే వినియోగదారే దాన్ని ప్రారంభించిన వినియోగదారు అయి ఉండాలి | సర్వర్ **తప్పనిసరి** | పేజీలోని సైన్-ఇన్, లింక్‌ను సృష్టించిన కాలర్‌తో సరిపోవాలి. |
| వివరణ కోరడాన్ని క్లయింట్, వినియోగదారు గుర్తింపుతో అనుసంధానించండి | సర్వర్ **తప్పనిసరి** | లింక్, సీల్ చేసిన `requestState` కాలర్‌తో అనుసంధానించబడి ఉంటాయి. |
| ఆధారాలు క్లయింట్ ద్వారా వెళ్లవు; సర్వర్ వాటిని క్లయింట్‌కు పంపదు | **తప్పనిసరి** ([OAuth ప్రవాహాల విభాగం](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | కీ సర్వర్‌పైనే ఉందని మాత్రమే టూల్ ఫలితం చెబుతుంది. |
| తిరస్కరణ, రద్దును నిర్వహించండి | సర్వర్ **తప్పనిసరి** | సర్వర్ లింక్‌ను తొలగించి, లోప ఫలితాన్ని పంపుతుంది. |
| అభివృద్ధి వెలుపల HTTPS ఉపయోగించండి | సర్వర్ **ఉపయోగించడం మంచిది** | ఈ ప్రయోగశాలకే Loopback HTTP పరిమితం. |

ఈ ఎంపికలు అభ్యాసం కోసం మాత్రమే; ప్రోటోకాల్ నియమాలు కావు: ప్రతి లింక్ ఒక్కసారి మాత్రమే పనిచేస్తుంది, అలాగే
పది నిమిషాల తర్వాత అభ్యర్థన స్థితితో పాటు గడువు ముగుస్తుంది; పేజీ తనిఖీ చేసేది `Host`
మరియు `Origin` మరియు పంపేది `no-store` అలాగే కఠినమైన Content Security Policyని.
URL mode మూడవ పక్ష సేవకు కనెక్ట్ అవుతుంది; ఇది MCP సర్వర్‌లో సైన్-ఇన్ కాదు.
సర్వర్‌లు **ఆధారపడకూడదు** తమ వినియోగదారులను ప్రమాణీకరించడానికి URL modeపై.

### URL modeను ధృవీకరించండి

లో `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

ఆశించవలసింది `Ran 27 tests` మరియు `OK`. ఇంజెక్ట్ చేసిన
కాల్‌బ్యాక్‌ల ద్వారా పరీక్షలు వినియోగదారు తరఫున సమాధానమిస్తాయి; స్థానిక HTTP క్లయింట్‌తో బ్రౌజర్‌లా పనిచేస్తాయి, అందువల్ల నిజమైన బ్రౌజర్ ఏదీ
తెరుచుకోదు.

| ఏది నిరూపించబడింది | లోని పరీక్షలు `test_url_mode.py` ప్రత్యేకంగా పేర్కొన్నవి మినహా |
| --- | --- |
| స్థానికంగా స్పష్టమైన అనుమతి | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| ఖచ్చితమైన గమ్యం, సమ్మతి | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| ముందస్తు పొందడం లేదు | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| అస్పష్టమైన అనుసంధానం | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| రహస్యం క్లయింట్‌కు చేరదు | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| ఫలితాన్ని మళ్లీ ప్రయత్నించండి; లేదు `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| ఫారమ్ లేదా URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| తిరస్కరణ స్పష్టమైన విజయవంతం కాని ఫలితం | `test_decline_discards_the_link_and_a_replay_starts_over` |
| ప్రారంభించిన, ముగించినవారు ఒకే వినియోగదారు | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| తెలియని `resultType` చెల్లదు | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### సమానత్వ సాధన (Java)

URL-mode క్లయింట్‌ను Java SDK యొక్క ఆధునిక APIకి మార్చండి
(`io.modelcontextprotocol.modern`). పూర్తిచేసిన సమాధానం ఇక్కడ ఉంది:
[Java URL-mode క్లయింట్](solution/java/README.md). ఇది క్లయింట్ మాత్రమే; ఇది మాట్లాడేది
Pythonతో `url_server.py`.

1. ప్రకటించండి `elicitation.url` ప్రతి అభ్యర్థనలోని క్లయింట్ సామర్థ్యాలలో.
2. టూల్ తిరిగి ఇచ్చినప్పుడు `input_required` URL-mode అభ్యర్థనతో, ముద్రించండి
   సర్వర్ పేరు, పూర్తి URL, హోస్ట్‌ను; ఆపై చదవండి `open`, `decline`, లేదా
   `cancel`.
3. URLను తెరవండి, అయితే `open`తర్వాత మాత్రమే, `java.awt.Desktop.browse` లేదా దాన్ని
   ముద్రించడం ద్వారా. క్లయింట్ నుంచి దానికి ఎలాంటి HTTP అభ్యర్థనను పంపవద్దు.
4. అసలు దాన్ని మళ్లీ ప్రయత్నించండి `tools/call` కొత్త అభ్యర్థన IDతో, అదే
   ఆర్గ్యుమెంట్లు, ఖచ్చితమైన `requestState`, మరియు `inputResponses.connect`.
5. ఏదైనా `resultType` కాకుండా `complete` లేదా `input_required`.
6. దాన్ని సూచించేలా చేయండి `url_server.py --http` అదే
   `complete:` మరియు `error: decline:` లైన్‌లను Python క్లయింట్‌లాగే ముద్రిస్తుందో తనిఖీ చేయండి.

పూర్తిచేసిన సమాధానంలో 4 JUnit పరీక్షలు ఉన్నాయి, అలాగే `parity_check.py` 6 సందర్భాలను అమలు చేస్తుంది
ఇవి Java, Python ట్రాన్స్‌క్రిప్ట్‌లను లైన్ వారీగా పోలుస్తాయి. ఇంకా ఒక లోటు ఉంది:
Java SDK 2.2.0, `resultType` లేని ఫలితాన్ని `complete`గా అంగీకరిస్తుంది;
2026-07-28 సర్వర్ నుంచైనా, సమానత్వ పరీక్షలో అది నమోదు చేయబడింది. నిజమైన బ్రౌజర్‌ను తెరవడం
**ధృవీకరించబడలేదు**; ఆటోమేటెడ్ తనిఖీలు ఉపయోగించేది `--no-browser`.

## ఇది దేనికి బదులవుతుంది

వివరణ కోరడం ప్రస్తుత
[MRTR నమూనాను ఉపయోగిస్తుంది](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
ఇది పాతబడిన Sampling లేదా Roots పేలోడ్‌లను సిఫార్సు చేయబడిన APIలుగా మార్చదు.
మోడల్ జనరేషన్ కోసం, ఇప్పటికే ఉన్న
[నేరుగా ప్రొవైడర్‌ను ఉపయోగించే క్లయింట్‌లను](../03-llm-client/README.md) లేదా
[మోడల్‌ను నేరుగా పిలవండి (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
సందర్భం కోసం, ఉపయోగించండి [అనుమతించిన డాక్యుమెంట్ ఆర్గ్యుమెంట్‌లు](../17-stateless-core/README.md).
చూడండి [పాఠం 3.14 ఎక్కడికి మార్చిందో](../14-sampling/README.md) మరియు
[పాతబడిన రిజిస్ట్రీ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## మూలాల ప్రామాణికత

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  మరియు `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR మార్గదర్శి](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  మరియు `packages/server/src/server/requestStateCodec.ts`
  ([మూలం](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  మరియు `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([మూలం](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL mode ఇన్‌స్టాల్ చేసిన `mcp==2.3.0` రకాలను `ElicitRequestURLParams` ఉపయోగిస్తుంది
  `InputRequiredResult` (`mcp_types/_types.py`). క్లయింట్ సామర్థ్యం వస్తుంది
  నుండి `ClientSession` (`mcp/client/session.py`), ఇది ఫారమ్, URL
  మోడ్‌లను కలిపి ప్రకటిస్తుంది, ఎప్పుడైతే `elicitation_callback` సెట్ చేయబడితే.
- స్పెసిఫికేషన్: [వివరణ కోరడం](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [బహుళ రౌండ్-ట్రిప్ అభ్యర్థనలు (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` నియమాలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  మరియు [మార్పుల జాబితా](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

నమోదు చేసిన అమలులు, పరిమితులు ఇక్కడ ఉన్నాయి: [మైగ్రేషన్ నివేదిక](../../working/mcp-2026-07-28-migration.md).
తిరిగి వెళ్లండి [మాడ్యూల్ అభ్యాస మార్గానికి](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->