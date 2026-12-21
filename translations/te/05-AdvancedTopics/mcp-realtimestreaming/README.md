# MCP ద్వారా రియల్‌టైమ్ డేటాను ప్రాసెస్ చేయండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

అమలు చేయగల ఉదాహరణలు Python **3.13.17** మరియు `mcp` **2.3.0** ను
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**దశ 5 · అధునాతన · అంచనా సమయం 60–120 నిమిషాలు**, సెటప్, డౌన్‌లోడ్‌లు,
మరియు క్లౌడ్ ప్రొవిజనింగ్ మినహా. పూర్తి చేయండి [మాడ్యూల్ 09](../../09-CaseStudy/README.md)
మరియు సిద్ధం చేయండి [స్థానిక పరీక్షా వాతావరణాన్ని](../README.md#run-and-validate).
బ్రోకర్ అనేది అప్లికేషన్‌ల మధ్య ఈవెంట్‌లను స్వీకరించి పంపిణీ చేసే సేవ.
Pulsar సబ్‌స్క్రిప్షన్ వినియోగదారులు సందేశాలను ఎలా పంచుకుని, వాటిని ఎలా అంగీకరించాలో నిర్వచిస్తుంది.
సర్వర్-సెంట్ ఈవెంట్‌లు (SSE) సర్వర్ HTTP ద్వారా ఈవెంట్‌లను పంపే ఒక పద్ధతి.

## అభ్యాస లక్ష్యాలు

- బ్రోకర్ డేటా స్ట్రీమింగ్‌ను MCP ప్రతిస్పందన స్ట్రీమింగ్ నుంచి వేరు చేయండి.
- అభ్యర్థన-పరిధి పురోగతితో పరిమిత ఈవెంట్ బ్యాచ్‌ను ప్రాసెస్ చేయండి.
- బ్యాక్‌ప్రెషర్, రద్దు, క్రమం, రీప్లే విధానాలను వర్తింపజేయండి.
- టాస్క్ హ్యాండిల్, సబ్‌స్క్రిప్షన్, అభ్యర్థన పురోగతి మధ్య ఎంచుకుని,
  వాటిలో ప్రతి దాని వైఫల్యం నుంచి కోలుకోండి.
- Kafka/Pulsar ఇంటిగ్రేషన్‌ను పరస్పర అనుకూల MCP ఎండ్‌పాయింట్ వెనుక రూపొందించండి.

## ఉదాహరణను అమలు చేయండి

ఇక్కడ ప్రారంభించండి `stream_observations` లో
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). ఇది 1-10
కృత్రిమ పరిశీలనలను ప్రాసెస్ చేసి, ప్రతి దాని తర్వాత పురోగతిని నివేదించి, చివరగా
నిర్మిత ఫలితాన్ని ఇస్తుంది. కృత్రిమ విలువలు స్పష్టంగా పేర్కొన్న పరీక్షా డేటా; అవి
బ్రోకర్ విఫలమైనప్పుడు ఉత్పత్తి వ్యవస్థకు ప్రత్యామ్నాయం కావు.

దీని నుంచి `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

పరీక్ష అధికారిక SDK ద్వారా కాల్ చేసి, పరిశీలనల క్రమాన్ని, మూడు పురోగతి
నవీకరణలను నిర్ధారిస్తుంది; తుది `resultType: "complete"`.
క్లయింట్ అవుట్‌పుట్‌లో, మూడు పరిశీలనలు మరియు
క్రమ సంఖ్య విలువలు `0`, `1`మరియు `2`తో కూడిన ఫలితాన్ని చూడండి. Python దిగుమతి విఫలమైతే,
దీనిలోని వాతావరణాన్ని సక్రియం చేయండి [మాడ్యూల్ సెటప్](../README.md#run-and-validate).
ఈ [క్యూ అడాప్టర్](../../../../05-AdvancedTopics/samples/queue_transport.py) పరిమిత
ఒక-సందేశ క్యూ‌లు, నిర్ణీత రవాణా శుభ్రపరిచే విధానాన్ని ప్రదర్శిస్తుంది.

## మూడు వేర్వేరు స్ట్రీమ్‌లు

| స్ట్రీమ్ | ఉద్దేశ్యం | జీవితకాలం |
| --- | --- | --- |
| బ్రోకర్ టాపిక్ | శాశ్వత ఈవెంట్‌లు, చెక్‌పాయింట్‌లు | MCPపై ఆధారపడదు |
| టూల్ ప్రతిస్పందన/పురోగతి | ఒక ఆపరేషన్‌కు సంబంధించిన పనిని నివేదించండి | ఆ అభ్యర్థన |
| `subscriptions/listen` | ఎంచుకుని ప్రారంభించే మార్పు నోటిఫికేషన్‌లు | ఒక POST స్ట్రీమ్ |

యాదృచ్ఛిక టెలిమెట్రీని MCP వనరు-మార్పు నోటిఫికేషన్‌లుగా పంపకండి లేదా
సాధారణ బ్రోకర్ సబ్‌స్క్రిప్షన్‌లా టూల్ అభ్యర్థనను నిరవధికంగా తెరిచి ఉంచకండి. అప్లికేషన్‌కు తగిన పరిమిత
క్వెరీలు, స్నాప్‌షాట్‌లు లేదా సర్వర్ సృష్టించిన కర్సర్ హ్యాండిల్‌లను అందించండి.
హ్యాండిల్‌ల గడువు ముగియాలి, వాటిని రద్దు చేయగలగాలి; ప్రతి వినియోగంలోనూ అనుమతి తనిఖీ చేయాలి.

MCPలో అన్ని కనెక్షన్‌లకు ఉమ్మడిగా ఉండే ప్రారంభీకరణ లేదా ప్రోటోకాల్ సెషన్ ఉండదు. విచ్ఛిన్నమైన
ప్రతిస్పందన స్ట్రీమ్‌లో దాని ప్రస్తుత అభ్యర్థన పోతుంది; ప్రస్తుత Streamable HTTP
SSE ఈవెంట్ IDల ద్వారా పునఃప్రారంభించదు లేదా `Last-Event-ID`చేయదు. అప్లికేషన్ కర్సర్ ఉద్దేశపూర్వక రీప్లేకు
మద్దతు ఇవ్వవచ్చు, కానీ అది రవాణా పునఃప్రారంభ సామర్థ్యం కాదు.

## తర్వాత మళ్లీ అడగండి, మారినప్పుడు నాకు చెప్పండి, లేదా పని ఎలా సాగుతోందో చెప్పండి

క్లయింట్ ప్రత్యుత్తరం కోసం వేచి ఉండలేనప్పుడు, అది మూడు
ప్రశ్నల్లో ఒకటి అడుగుతోంది. MCP 2026-07-28 ప్రతి ప్రశ్నకు వేర్వేరు విధానంతో సమాధానమిస్తుంది; వాటిలో ప్రతి
ఒక్కటి వేర్వేరు రీతిలో విఫలమవుతుంది. “స్ట్రీమింగ్” అనే పదాన్ని బట్టి కాకుండా, మీరు అడిగే ప్రశ్నను బట్టి ఎంచుకోండి:
ఇలా:

| నమూనా | MCP విధానం | ఉపయోగించే స్ట్రీమ్ | ప్రారంభించేది ఎవరు | విఫలమైనప్పుడు ఏమవుతుంది | క్లయింట్ తర్వాత ఏమి చేస్తుంది | ప్రయోగశాల |
| --- | --- | --- | --- | --- | --- | --- |
| **తర్వాత మళ్లీ అడగండి** | Tasks ఎక్స్‌టెన్షన్, `io.modelcontextprotocol/tasks`. ఇది బీటా ఎక్స్‌టెన్షన్; మీరు దాన్ని ఎంచుకుని ప్రారంభించాలి, ఇది కోర్ ప్రోటోకాల్‌లో భాగం కాదు. ఒక కాల్ టాస్క్ హ్యాండిల్‌ను అందిస్తుంది; తర్వాత మీరు `tasks/get`, `tasks/update`, మరియు `tasks/cancel`. | ఏ స్ట్రీమ్‌నూ తెరిచి ఉంచదు. ప్రతి పోలింగ్ తనదైన ప్రతిస్పందనతో కూడిన చిన్న అభ్యర్థన. | క్లయింట్ ఎక్స్‌టెన్షన్‌ను ప్రకటిస్తుంది. ప్రతి అభ్యర్థనకు హ్యాండిల్‌ను ఇవ్వాలా వద్దా అని సర్వర్ నిర్ణయిస్తుంది. | మరొక కాలర్‌ది `tasks/get` పొందుతుంది `-32602`. ఒక `tasks/cancel` టాస్క్ ఇంకా `working`. | స్థితికి చేరకముందే అంగీకరించబడుతుంది. `pollIntervalMs` టాస్క్ IDని శాశ్వత నిల్వలో ఉంచి, టాస్క్ తుది స్థితికి చేరే వరకు | [వద్ద పోలింగ్ చేయండి.](../mcp-tasks/README.md#run-the-lab) |
| **Tasks ప్రయోగశాల** | కేటలాగ్ మారినప్పుడు నాకు చెప్పండి `subscriptions/listen`కోర్ `toolsListChanged` , వంటి ఫిల్టర్‌లతో `resourceSubscriptions`లేదా | , ఒక అంగీకారం, సబ్‌స్క్రిప్షన్ IDతో గుర్తించిన నోటిఫికేషన్‌లు. | వినడానికి చేసిన అభ్యర్థనకు చెందిన దీర్ఘకాలిక ప్రతిస్పందన స్ట్రీమ్. | క్లయింట్ కోరుకునే నోటిఫికేషన్ రకాలను పేర్కొనడం ద్వారా క్లయింట్ ప్రారంభిస్తుంది. `subscriptions/listen` ప్రతిస్పందనతో ముగుస్తుంది. అది ఆఫ్‌లైన్‌లో ఉన్నప్పుడు జరిగిన మార్పు మళ్లీ అందించబడదు. | కొత్త అభ్యర్థన IDతో మళ్లీ వినడం ప్రారంభించి, కొత్త అంగీకారం కోసం వేచి ఉండి, ఆపై మీకు అవసరమైనదాన్ని మళ్లీ చదవండి. | [సబ్‌స్క్రిప్షన్‌ల ప్రయోగశాల](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **ఈ అభ్యర్థన ఎలా సాగుతోందో చెప్పండి** | కోర్ `notifications/progress`, దీనికి సరిపోలేది `progressToken` అభ్యర్థన పంపినది `_meta`. | ఆ ఒక్క అభ్యర్థనకు చెందిన ప్రతిస్పందన స్ట్రీమ్. | ని పంపడం ద్వారా క్లయింట్ ప్రారంభిస్తుంది `progressToken`. నివేదించాలా వద్దా అని సర్వర్ నిర్ణయిస్తుంది. | 2లో 2 పురోగతి చేరిన తర్వాత ప్రత్యుత్తరం పోతుంది. స్ట్రీమ్‌ను పునఃప్రారంభించేది లేదా ప్రత్యుత్తరాన్ని మళ్లీ అందించేది ఏదీ లేదు. | ఫలితం తెలుసుకోవడానికి మళ్లీ చదవండి, లేదా కొత్త అభ్యర్థన IDతో కొత్త అభ్యర్థన పంపండి. రైట్ ఆపరేషన్‌కు ఆపరేషన్ కీని పంపండి. | [సబ్‌స్క్రిప్షన్‌ల ప్రయోగశాల, కాల్ స్ట్రీమ్](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

వాటిని కలిపి ఉపయోగించవచ్చు. సబ్‌స్క్రిప్షన్‌ల ప్రయోగశాల ఒక వినికిడి స్ట్రీమ్‌ను తెరిచి ఉంచుతుంది
అదే సమయంలో పురోగతిని నివేదించే టూల్‌ను కాల్ చేస్తుంది; క్లయింట్ ఆ రెండింటిని
వేరు చేయడానికి `subscriptionId` మరియు `progressToken`.

### ట్రేస్‌లను పట్టుకుని తనిఖీ చేయండి

క్రింద ఉన్న ప్రతి వైఫల్య ట్రేస్, ప్రయోగశాలల స్వంత సర్వర్ కోడ్‌ను నిజంగా అమలు చేయడం ద్వారా వచ్చింది;
చేతితో రాసిన ఉదాహరణ కాదు. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) దీన్ని అమలు చేసి
ప్రతి సందర్భాన్ని ప్రత్యేక Python ప్రాసెస్‌లో నడిపి, ప్రతి సందేశాన్ని రికార్డ్ చేసి,
ఒక వైఫల్యాన్ని చొప్పిస్తుంది. దీన్ని `05-AdvancedTopics/mcp-realtimestreaming/traces`నుంచి అమలు చేయండి:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` రెండు ప్రయోగశాలలను మళ్లీ నడిపి, కొత్త క్యాప్చర్‌ను సేవ్ చేసిన
పరీక్షా డేటాతో పోలుస్తుంది. ఇది `Checked 3 fixtures: a fresh capture of each lab matches.`
దీనిని లేకుండా అమలు చేయండి `--check` ప్రయోగశాల మారిన తర్వాత పరీక్షా డేటాను మళ్లీ రాయడానికి.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) సేవ్ చేసిన పరీక్షా డేటాను మాత్రమే చదువుతుంది, కాబట్టి దీనికి
నెట్‌వర్క్ అవసరం లేదు. ఇది `Ran 19 tests` మరియు `OK`తో ముగుస్తుంది; ప్రతి పరీక్షకు అది తనిఖీ చేసే అంశాన్ని తెలియజేసే పేరు ఉంటుంది, ఉదాహరణకు
ఇలా:
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ప్రతి భాగాన్ని ఒక్కో సందేశానికి ఒక పంక్తిగా సంక్షిప్తం చేశారు:

- `->` క్లయింట్ నుంచి సర్వర్‌కు వెళ్తుంది, `<-` సర్వర్ నుంచి క్లయింట్‌కు వెళ్తుంది, మరియు `XX` అనేది పరీక్ష రిలే వదిలేసిన సర్వర్
  సందేశం.
- `#` పంక్తులు క్లయింట్ యాప్ చూసినది లేదా ప్రయోగశాల చేసిన చర్యను చూపుతాయి.
- ఈ భాగాల్లో `jsonrpc`, ప్రతి అభ్యర్థనకు సంబంధించిన `_meta` (ప్రోటోకాల్ వెర్షన్,
  క్లయింట్ సమాచారం, సామర్థ్యాలు), క్యాష్ సూచనలు, TTLలు, టాస్క్ టైమ్‌స్టాంప్‌లు,
  `isError: false`, కంటెంట్ `type`, అలాగే వనరు యొక్క `uri` మరియు `mimeType` చదివిన ఫలితాల్లోని
  వాటిని వదిలివేశారు. అలాగే `server/discover` మార్పిడి ప్రక్రియలను కూడా వదిలివేశారు. వీటిలో `tools/list`
  మరియు సబ్‌స్క్రిప్షన్ ID ఉంటాయి. పరీక్షా డేటాలో `progressToken` ప్రతి సందేశం ఉంటుంది;
  ప్రతి భాగంలోని ప్రతి పంక్తిని వాటితో సరిపోల్చి తనిఖీ చేస్తుంది. `test_readme_excerpts_come_from_the_fixtures`
  వాటితో

### వైఫల్య ట్రేస్: తర్వాత మళ్లీ అడగండి

మూలం: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
దీని నుంచి సేకరించబడింది [Python Tasks ప్రయోగశాల](../mcp-tasks/solution/python/README.md)
మెమరీలోని Streamable HTTP ద్వారా. ప్రతి `->` మరియు `<-` జత ఒక POST, దాని
HTTP ప్రతిస్పందన. Alice మరియు Bob వేర్వేరు క్లయింట్లు; వారివారి బేరర్
టోకెన్‌లు ఉంటాయి, కాబట్టి ప్రతి ఒక్కరి అభ్యర్థన ID 1 నుంచి ప్రారంభమవుతుంది; `server/discover`. `<taskId>`
యాదృచ్ఛిక టాస్క్ IDని భర్తీ చేస్తుంది, అందువల్ల పరీక్షా డేటాలో ఎప్పుడూ `Authorization`
హెడర్ రికార్డ్ కాదు.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**ఇది చూపేది:** టాస్క్ హ్యాండిల్ అనేది ప్రామాణీకరణ ఆధారం కాదు; రద్దు
అంగీకారం అంటే పని పూర్తయినట్లు కాదు. Bobకు అనుమతి నిరాకరించబడుతుంది, Alice టాస్క్
అలాగే `working` ఉంటుంది; తర్వాతి పోలింగ్‌లో `cancelled`.

చూపిస్తుంది. ఒక `tasks/get` ప్రత్యుత్తరంలో, `resultType: "complete"` ప్రత్యుత్తరాన్నే వివరిస్తుంది,
మరియు `status` టాస్క్‌ను వివరిస్తుంది. ఈ నియమాలు
[Tasks స్పెసిఫికేషన్](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [టాస్క్ రద్దు](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “విజయవంతమైతే, సర్వర్ అభ్యర్థనను ఖాళీ **ఫలితంతో** అంగీకరించాలి.” టాస్క్‌కి కనిపించే స్థితి
  ఇలా "**ఉండవచ్చు** లేదా ఏదైనా `working` (ఇతర ముగింపు కాని స్థితిలో
  అంగీకారం తర్వాత కూడా.” “రద్దు అనేది) సహకారపూర్వకమైనది.
  **అభ్యర్థన ఉద్దేశాన్ని తెలియజేస్తుంది; దాన్ని**: ఎప్పుడు, ఎలా అమలు చేయాలో సర్వర్ నిర్ణయిస్తుంది.”
  ”
- [భద్రతా అంశాలు](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “సర్వర్‌లు **ప్రతి** టాస్క్‌కు సంబంధించిన అభ్యర్థనపైనా క్లయింట్‌కు టాస్క్‌ను యాక్సెస్ చేసే
  అనుమతి ఉందని నిర్ధారించడానికి ప్రామాణీకరణ, అనుమతి తనిఖీలు
  తప్పనిసరిగా చేయాలి.”
- [టాస్క్ పోలింగ్](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “క్లయింట్లు **క్రాష్ లేదా రీస్టార్ట్ తర్వాత పోలింగ్‌ను** మళ్లీ కొనసాగించేందుకు, టాస్క్ IDలను శాశ్వత నిల్వలో
  భద్రపరచాలి.”

చెల్లని లేదా ఉనికిలో లేని `taskId`కోసం, స్పెసిఫికేషన్‌లోని
[ప్రోటోకాల్ లోపాలు](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
“సర్వర్‌లు **ఈ లోపాన్ని** తప్పనిసరిగా తిరిగి ఇవ్వాలి” అని చెబుతాయి; దీని అర్థం `tasks/get`.” `-32602`మరొక కాలర్‌కు చెందిన టాస్క్ విషయంలో ఏ లోపం ఇవ్వాలో
స్పెసిఫికేషన్ నిర్వచించలేదు. అదే
`-32602` తిరిగి ఇవ్వడం ప్రయోగశాల యొక్క
[విధానం](../mcp-tasks/README.md#practice-in-this-lab); దీని వల్ల కాలర్‌కు మరొకరి టాస్క్ ఉందో లేదో
తెలియదు. క్లయింట్
ను అమలు చేసిన తర్వాత పోలింగ్ ఆపవచ్చని కూడా స్పెసిఫికేషన్ అనుమతిస్తుంది. ఫలితం మీకు ముఖ్యం అయితే, `tasks/cancel`పోలింగ్ కొనసాగించండి: పని
గా ముగిసే అవకాశం ఉంది `completed`.

### వైఫల్య ట్రేస్: కేటలాగ్ మారినప్పుడు నాకు చెప్పండి

మూలం:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
దీని నుంచి సేకరించబడింది [సబ్‌స్క్రిప్షన్‌ల ప్రయోగశాల](../../03-GettingStarted/19-subscriptions/README.md)
అధికారిక SDK యొక్క మెమరీలోని స్ట్రీమ్‌ల ద్వారా; వీటిలో stdioలోని సందేశాలే ఉంటాయి.
stdio. `A`, `writer`, మరియు `B` ఒకే సర్వర్‌కు మూడు క్లయింట్ కనెక్షన్‌లు,
ఒక బోర్డు ఉంటాయి. అభ్యర్థన IDలు SDKవే; ఏదీ దాచలేదు.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**ఇది చూపేది:** కొత్త వినికిడి స్ట్రీమ్‌కు కొత్త ID, కొత్త
అంగీకారం వస్తాయి; కానీ అది కోల్పోయిన మార్పు రాదు. క్లయింట్
`Missed during disconnect` బోర్డును మళ్లీ చదవడం ద్వారానే తెలుసుకుంటుంది; అది
రివిజన్ 0 నుంచి రివిజన్ 1కి మారింది.

ఈ నియమాలు
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
పేజీ నుంచి వచ్చాయి:

- [అంగీకారం](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “సర్వర్ **తప్పనిసరిగా** పంపాలి `notifications/subscriptions/acknowledged` సబ్‌స్క్రిప్షన్ IDను కలిగిన మొదటి సందేశంగా
  దీనిలో `_meta` .”
  `io.modelcontextprotocol/subscriptionId`".
- [సజావుగా ముగింపు](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  పూర్తి ఫలితం లేకుండానే రవాణా ముగిస్తే, అది
  అనూహ్యమైన డిస్‌కనెక్షన్‌ను సూచిస్తుంది; క్లయింట్ దాన్ని **గా** మళ్లీ కనెక్ట్ కావడానికి ప్రేరణగా
  పరిగణించవచ్చు.” stdioలో, “క్లయింట్ **తప్పనిసరిగా** మళ్లీ పంపాలి `subscriptions/listen` ద్వారా
  సబ్‌స్క్రిప్షన్‌లను పునఃస్థాపించాలి — సర్వర్ కనెక్షన్‌ల మధ్య సబ్‌స్క్రిప్షన్ స్థితిని
  నిల్వ చేయదు.”

కొత్త స్ట్రీమ్‌లో కోల్పోయిన మార్పు మళ్లీ రాదు; అందువల్ల కొత్త అంగీకారం తర్వాత
మళ్లీ చదవడం ద్వారా క్లయింట్ తాజా స్థితికి చేరుతుంది. ఈ ప్రయోగశాల ఒక
వనరు నవీకరణలకు సబ్‌స్క్రైబ్ అవుతుంది. `toolsListChanged`, `promptsListChanged`, మరియు
`resourcesListChanged` ఫిల్టర్‌లు అదే వినికిడి స్ట్రీమ్, అంగీకారం,
పునరుద్ధరణను ఉపయోగిస్తాయి; కానీ ఈ ట్రేస్ వాటిని పరీక్షించదు.

### వైఫల్య ట్రేస్: ఈ అభ్యర్థన ఎలా సాగుతోందో చెప్పండి

మూలం: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
సబ్‌స్క్రిప్షన్‌ల ప్రయోగశాల నుంచి సేకరించబడింది; ఇందులోని `import_tasks` మరియు `add_task` టూల్‌లు
అదే మెమరీలోని స్ట్రీమ్‌లపై ఉన్నాయి. కనెక్షన్ `C` ఇప్పటికే వినికిడి స్ట்ரீమ్‌ను
`listen-1` తెరిచి ఉంచింది. రిలే రెండు ప్రత్యుత్తరాలను వదిలేస్తుంది: `import_tasks` తర్వాతి ఫలితాన్ని,
రెండు పురోగతి నోటిఫికేషన్‌లు వచ్చిన తర్వాత; అలాగే కీతో పంపిన `add_task`ప్రత్యుత్తరాన్ని. SDK యొక్క
ఒక-సెకను గడువు ముగిసినప్పుడు `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**ఇది చూపేది:** పురోగతి 2లో 2కి చేరింది, కానీ ప్రత్యుత్తరం ఎప్పుడూ రాలేదు; అందువల్ల
పురోగతి పని జరుగుతోందని క్లయింట్‌కు తెలిపింది, అది ఎలా ముగిసిందో కాదు. క్లయింట్
చదవడం ద్వారా దిగుమతి ఫలితాన్ని తెలుసుకుని, వ్రాతను కొత్త అభ్యర్థనగా మళ్లీ ప్రయత్నిస్తుంది
(ID 4, 3 కాదు) అదే ఆపరేషన్ కీతో దాన్ని సర్వర్
రెండుసార్లు వర్తింపజేయదు.

ఈ నియమాలు స్పెసిఫికేషన్‌లో ఉన్నాయి:

- [మార్పుల చిట్టా, ప్రధాన మార్పు 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “అభ్యర్థన పరిధిలోని నోటిఫికేషన్‌లు, ఉదాహరణకు `notifications/progress` మరియు
  `notifications/message` అనేవి, సంబంధిత అభ్యర్థన యొక్క ప్రతిస్పందన స్ట్రీమ్‌లో ప్రవహిస్తూనే ఉంటాయి;
  వాటికి సంబంధించిన అభ్యర్థనలోనే, దానికి బదులుగా `subscriptions/listen` స్ట్రీమ్‌లో కాదు.”
- [మార్పుల చిట్టా, ప్రధాన మార్పు 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “ప్రతిస్పందన స్ట్రీమ్ తెగిపోతే, మధ్యలో ఉన్న అభ్యర్థన పోతుంది; క్లయింట్లు **తప్పనిసరిగా**
  కొత్త అభ్యర్థన IDతో దాన్ని కొత్త అభ్యర్థనగా మళ్లీ పంపాలి.”
- [పురోగతి](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  “పురోగతి నోటిఫికేషన్‌లు **తప్పనిసరిగా** పూర్తయిన తర్వాత ఆగిపోవాలి.”
- [రద్దు](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdioలో, “క్లయింట్ **తప్పనిసరిగా** ఒక `notifications/cancelled`
  అభ్యర్థన IDని సూచించే నోటిఫికేషన్‌ను పంపాలి.” Streamable HTTPలో, “
  SSE ప్రతిస్పందన స్ట్రీమ్‌ను మూసివేయడమే రద్దు సంకేతం.”

stdioలో మాదిరిగానే, ఈ మెమరీలోని స్ట్రీమ్‌లలో వినే నవీకరణ మరియు పురోగతి
ఒకే ఛానెల్‌ను పంచుకుంటాయి; `subscriptionId` మరియు `progressToken` వాటిని వేరు చేస్తాయి. Streamable HTTPలో,
పురోగతి `tools/call` POSTకు చెందిన SSE
ప్రతిస్పందన స్ట్రీమ్‌లో ప్రయాణించేది. `-32001` ఇది Python SDKలోని టైమ్‌అవుట్ కోడ్; స్పెసిఫికేషన్ లోపం కాదు:
మార్పుల చిట్టా `-32000` ను `-32019` అమలు చేసే విధానానికే వదిలేస్తుంది. ఈ
`operation_key` వాదన ప్రయోగశాల ఇంజినీరింగ్ పద్ధతి గురించి, ప్రోటోకాల్
లక్షణం గురించి కాదు; చూడండి [విశ్వసనీయత సైడ్‌కార్లు](../../08-BestPractices/reliability-sidecars/README.md).

## ఒక టూల్ వెనుక Kafka లేదా Pulsar‌ను కనెక్ట్ చేయండి

ప్రామాణిక MCP సర్వర్‌ను పబ్లిక్ ఇంటర్‌ఫేస్‌గా ఉంచి, అంతర్గతంగా ఒక బ్రోకర్
కన్స్యూమర్‌ను ఉపయోగించండి. Kafka కోసం topic/partition అనుమతులు, కన్స్యూమర్-గ్రూప్ యాజమాన్యం, ఆఫ్‌సెట్ కమిట్‌లు, నకిలీ ఈవెంట్‌ల నిర్వహణను నిర్వచించండి. Pulsar కోసం,
సబ్‌స్క్రిప్షన్ రకం, అంగీకారాలు, ప్రతికూల అంగీకారాలు మరియు
రీడెలివరీ విధానాన్ని నిర్వచించండి. అనుమతించిన జాబితాను తప్పించుకోవడానికి మోడల్ అందించిన topic లేదా subscription‌ను ఉపయోగించవద్దు.
అనుమతించిన జాబితా.
అనుమతించిన జాబితా.

అంతర్గత క్యూ‌లకు పరిమితి విధించి, అపరిమిత మెమరీని ఉపయోగించకుండా బ్యాక్‌ప్రెషర్‌ను వినియోగించండి.
గడువులు, రద్దును ముందుకు పంపించి, లైఫ్‌సైకిల్ శుభ్రపరిచే సమయంలో కన్స్యూమర్‌లను మూసివేయండి.
సందేశం అందినట్లు అంగీకరించడాన్ని విజయవంతమైన ప్రాసెసింగ్ నుంచి వేరుగా ఉంచండి.
మీ అప్లికేషన్ ఇన్వేరియంట్ నెరవేరిన తర్వాతే సురక్షితమైన చెక్‌పాయింట్‌ను నమోదు చేయండి.
MCP గానీ బ్రోకర్ గానీ సైడ్ ఎఫెక్ట్‌ను స్వయంచాలకంగా ఖచ్చితంగా ఒక్కసారే జరిగేలా చేయవు.

IoT కోసం, ఈవెంట్ సమయాన్ని ఉపయోగించి ఆలస్యంగా వచ్చే రీడింగ్‌లను అనుమతించండి. ఆర్థిక లేదా కార్యకలాపాల
నిర్ణయాల విషయంలో, తక్కువ లేటెన్సీని ఖచ్చితత్వంతో సమానంగా చూడవద్దు; పాత డేటా,
క్రమం తప్పిన ఈవెంట్‌ల విధానాలను నిర్వచించండి. విశ్లేషణ కోసం, మళ్లీ ప్లే చేసే/బ్యాక్‌ఫిల్ పనిభారాలను
ఇంటరాక్టివ్ అభ్యర్థనల నుంచి వేరుచేసి, ఉమ్మడి కోటాలను కాపాడండి.

## పరీక్షలు మరియు ఆధారాల పరిమితులు

పరిమిత టూల్ ఇంటర్‌ఫేస్‌ను అలాగే ఉంచి, సింథటిక్ పరిశీలన ప్రొడ్యూసర్ స్థానంలో మీరు నియంత్రించే బ్రోకర్‌ను పెట్టండి.
నకిలీ, క్రమం తప్పిన ఈవెంట్‌లు, కన్స్యూమర్ వైఫల్యం, గడువు ముగిసిన కర్సర్, రద్దు, అంతర్గత క్యూ నిండిపోవడం వంటి వాటిని పరీక్షించండి.
అభ్యర్థన లేటెన్సీతో పాటు, ఈవెంట్ మొదలైనప్పటి నుంచి గడిచిన సమయాన్ని కొలవండి.
అభ్యర్థన లేటెన్సీతో పాటు, ఈవెంట్ మొదలైనప్పటి నుంచి గడిచిన సమయాన్ని కొలవండి.

స్థానిక ఉదాహరణ MCP సరిహద్దును పరీక్షిస్తుంది; ఇది ప్రత్యక్ష
Kafka/లేదా Pulsar కనెక్టివిటీ, స్థిరమైన రీప్లే, క్లౌడ్ డిప్లాయ్‌మెంట్, నిర్గమ రేటు లేదా
పూర్తిస్థాయి ఈవెంట్-ప్రాసెసింగ్ ప్లాట్‌ఫారమ్‌ను నిరూపించదు. వీటిని ఏర్పాటు చేసిన బ్రోకర్‌లతో పరీక్షించండి.

వైఫల్య ట్రేస్‌లు మెమరీలోని ట్రాన్స్‌పోర్ట్‌లను, నకిలీ గడియారాన్ని ఉపయోగిస్తాయి. అవి
నిజమైన నెట్‌వర్క్ అంతరాయాన్ని, Streamable HTTP ప్రతిస్పందన స్ట్రీమ్‌లో పురోగతి మధ్యలో తెగిపోవడాన్ని,
లేదా C# Tasks ల్యాబ్‌ను చూపించవు.

## పరిశీలించి పునశ్చరణ చేయండి

ఒక టూల్ కాల్‌లోని పురోగతి స్ట్రీమ్ స్థిరమైన బ్రోకర్ సబ్‌స్క్రిప్షనా?
కాదు. అది ఆ అభ్యర్థనకే చెందుతుంది; స్థిరమైన రీప్లే, చెక్‌పాయింట్‌లు వేరే
అప్లికేషన్, బ్రోకర్ బాధ్యతలు. స్థానిక ఉదాహరణ పరిమిత
సింథటిక్ బ్యాచ్‌ను ప్రాసెస్ చేస్తుంది, ప్రత్యక్ష ఈవెంట్‌లను కాదు.

సర్వర్ మీ `tasks/cancel`ను అంగీకరించింది. పని ఆగిపోయిందా?
తప్పనిసరిగా కాదు. రద్దు సహకార పద్ధతిలో జరుగుతుంది కాబట్టి, ఫలితం
ముఖ్యమైతే ప్రశ్నించడం కొనసాగించండి. మీ వినే స్ట్రీమ్ తెగిపోతే, మళ్లీ వినడం ప్రారంభించి మళ్లీ చదవండి: కొత్త
స్ట్రీమ్‌లో మీరు మిస్సైనవి మళ్లీ రావు.

## తర్వాత ఏమిటి

**మునుపటి:** [వెబ్ శోధన](../web-search-mcp/README.md) ·
**తదుపరి:** [నిజ-సమయ వెబ్ శోధన](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->